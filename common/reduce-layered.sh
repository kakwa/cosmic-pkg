#!/bin/sh
# Layered reduction/build driver (Debian sid).
#
#   loop:
#     make layers                              # regenerate common/layers/, incl. layer.999 (unbuilt)
#     for pkg in $(cat common/layers/layer.999):
#         re-apply dh_cargo_depin (unpin version requirements)   [common/apply-cargodepin.py]
#         make deb_chroot PKG=$pkg
#             success        -> built
#             MISSING DEPS   -> record, CONTINUE to next package
#             BUILD FAILURE  -> dh_cargo_depin already applied; run patch hook common/patch-hooks/<pkg>.sh if present; record
#     make layers                              # re-scan output, re-loop
#   break when layer.999 is empty.
#
# Missing deps are added SPARSELY: only re-add a local rust-* provider
# (`librust-X-dev` -> rust-X) if it is neither in sid nor already packaged
# (see `common/reduce-sid.py` inverse); everything else falls back to sid apt.
set -u
DIST=${DIST:-sid}
ARCH=${ARCH:-amd64}
COW_NAME=${COW_NAME:-}
SKIP_COWBUILDER_SETUP=${SKIP_COWBUILDER_SETUP:-true}
MAX_LOOPS=${MAX_LOOPS:-10}
WORK=${WORK:-/tmp/reduce-layered}
mkdir -p "$WORK" common/patch-hooks
MISSING="$WORK/missing.deps"; FAILED="$WORK/build-failures"; BUILT="$WORK/built"
: > "$MISSING"; : > "$FAILED"; : > "$BUILT"

SID_TSV=${SID_TSV:-}   # optional sid dump for sparse re-add check
sid_has() {
    # sid_has <librust-name-dev> ; true if sid ships it
    [ -n "$SID_TSV" ] && [ -f "$SID_TSV" ] && cut -f1 "$SID_TSV" | grep -qxF "$1"
}

loop=1
while [ "$loop" -le "$MAX_LOOPS" ]; do
    make layers DIST="$DIST" ARCH="$ARCH"
    [ -f common/layers/layer.999 ] || break
    n=$(wc -l < common/layers/layer.999 | tr -d ' ')
    echo "== loop $loop: unbuilt(layer.999)=$n"
    [ "$n" -eq 0 ] && break

    for pkg in $(cat common/layers/layer.999); do
        [ -d "$pkg/debian" ] || continue
        log="$WORK/$pkg.log"
        # similar treatment: unpin version requirements + vendor dh_cargo_depin
        python3 common/apply-cargodepin.py "$pkg" >/dev/null 2>&1 || true

        if make deb_chroot DIST="$DIST" ARCH="$ARCH" PKG="$pkg" \
                SKIP_COWBUILDER_SETUP=true COW_NAME="$COW_NAME" UPDATE_REPO=true \
                >"$log" 2>&1; then
            echo "  built $pkg"; echo "$pkg" >> "$BUILT"
        elif grep -Eq 'no matching package named|failed to select a version|no package named|cannot find package|unable to locate package|Unable to locate package|not satisfied|unmet dependencies|pbuilder-satisfydepends failed' "$log"; then
            echo "  missing-deps $pkg (continue)"
            grep -oE 'no matching package named [^ ]+|no package named [^ ]+|librust-[a-zA-Z0-9+.-]*-dev' "$log" | sort -u >> "$MISSING" || true
            # sparse re-add: missing librust-X-dev not in sid and no local provider -> note (do NOT bulk re-add)
            for m in $(grep -oE 'librust-[a-zA-Z0-9+.-]*-dev' "$log" | sort -u); do
                if ! sid_has "$m" && [ ! -f "$pkg/debian/control" ] || ! grep -rqs "^Package: $m\$" --include=control .; then
                    echo "$m (from $pkg) not in sid; consider re-adding provider sparingly" >> "$WORK/sparse-readd"
                fi
            done
        else
            echo "  build-failure $pkg (dh_cargo_depin applied; patch hook if any)"
            echo "$pkg" >> "$FAILED"
            # unpin already applied; run package patch hook to adapt code if needed
            if [ -x "common/patch-hooks/$pkg.sh" ]; then sh "common/patch-hooks/$pkg.sh" || true; fi
        fi
    done
    make layers DIST="$DIST" ARCH="$ARCH" >/dev/null 2>&1 || true
    loop=$((loop + 1))
done

echo "---- summary ----"
echo "built: $(sort -u "$BUILT" | wc -l)"; sort -u "$BUILT" > "$WORK/built.final"
echo "missing-deps notes: $(wc -l < "$MISSING")"; sort -u "$MISSING" > "$WORK/missing.final"; cat "$WORK/missing.final" 2>/dev/null | head
echo "build-failures: $(sort -u "$FAILED" | wc -l)"; sort -u "$FAILED" > "$WORK/failures.final"; cat "$WORK/failures.final" 2>/dev/null | head
echo "artifacts in $WORK"
