#!/usr/bin/env python3
"""
Vendor dh_cargo_depin into every Debian package and hook it into
debian/rules so `dh_auto_configure` runs after de-pinning.

Usage: python3 common/apply-cargodepin.py [--root REPO] [glob ...]
"""
import os, re, sys, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL_SRC = os.path.join(HERE, "buildenv", "dh_cargo_depin")
LIB_SRC  = os.path.join(HERE, "buildenv", "Dh", "CargoDepin.pm")

ROOT = os.path.dirname(HERE)

DEPIN_LINE = "\tdebian/dh_cargo_depin"
TOML_DEPS = ["libtoml-perl", "libtoml-parser-perl", "libdebhelper-perl"]

def vendor_tool(pkgdir):
    deb = os.path.join(pkgdir, "debian")
    if not os.path.isdir(deb):
        return False
    shutil.copy2(TOOL_SRC, os.path.join(deb, "dh_cargo_depin"))
    os.makedirs(os.path.join(deb, "Dh"), exist_ok=True)
    shutil.copy2(LIB_SRC, os.path.join(deb, "Dh", "CargoDepin.pm"))
    return True

def inject_rules(rules_path):
    with open(rules_path) as f:
        text = f.read()
    original = text

    if re.search(r'^override_dh_auto_configure\s*:', text, re.M):
        # insert depin as first command under override_dh_auto_configure
        lines = text.splitlines()
        out = []
        i = 0
        n = len(lines)
        while i < n:
            line = lines[i]
            out.append(line)
            if re.match(r'^override_dh_auto_configure\s*:\s*$', line) or \
               re.match(r'^override_dh_auto_configure\s*:\s*(?!.*dh_cargo_depin).*$', line):
                # if recipe on same line after colon, leave; we handle next-line injection only
                if re.match(r'^override_dh_auto_configure\s*:\s*$', line):
                    if not _next_line_is_depin(lines, i + 1):
                        out.append(DEPIN_LINE)
                i += 1
                continue
            i += 1
        text = "\n".join(out)
    else:
        if not text.endswith("\n"):
            text += "\n"
        text += "\noverride_dh_auto_configure:\n" + DEPIN_LINE + \
                "\n\tdh_auto_configure --buildsystem=cargo\n"

    if text != original:
        with open(rules_path, "w") as f:
            f.write(text)
    return text != original

def _next_line_is_depin(lines, idx):
    if idx < len(lines):
        return "dh_cargo_depin" in lines[idx]
    return False

def is_cargo_package(pkgdir):
    """True if this package actually builds with the cargo buildsystem.

    Guards against applying the depin hook to non-cargo (data/theme/wallpaper)
    packages whose rules use a plain `dh $@` (no cargo buildsystem).
    """
    rules = os.path.join(pkgdir, "debian", "rules")
    if os.path.isfile(rules):
        t = open(rules, errors="replace").read()
        if re.search(r'dh\s+.*--buildsystem\s*=?\s*cargo', t):
            return True
        if re.search(r'cargo\s+(prepare-debian|install|build|fetch)', t):
            return True
    if os.path.isfile(os.path.join(pkgdir, "debian", "cargo-checksum.json")):
        return True
    control = os.path.join(pkgdir, "debian", "control")
    if os.path.isfile(control) and re.search(r'(?m)^X-Cargo-Crate:', open(control, errors="replace").read()):
        return True
    return False

def add_toml_deps(control_path):
    with open(control_path) as f:
        text = f.read()
    original = text
    for dep in TOML_DEPS:
        if re.search(r'(?<![A-Za-z0-9+\-.])' + re.escape(dep) + r'(?![A-Za-z0-9+\-.])', text):
            continue
        # append to Build-Depends (non-arch) field
        m = re.search(r'^(Build-Depends\s*:\s*)', text, re.M)
        if m:
            insert_at = m.end()
            text = text[:insert_at] + dep + ",\n " + text[insert_at:]
        else:
            m = re.search(r'^(Source\s*:\s*.*\n)', text, re.M)
            insert = (m.end() if m else 0)
            text = text[:insert] + "Build-Depends: " + dep + "\n" + text[insert:]
    if text != original:
        with open(control_path, "w") as f:
            f.write(text)
    return text != original

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    targets = []
    patterns = args or ["rust-*"]
    for pat in patterns:
        targets += glob.glob(os.path.join(ROOT, pat))
    changed = 0
    for pkgdir in sorted(set(targets)):
        if not os.path.isdir(pkgdir):
            continue
        debian = os.path.join(pkgdir, "debian")
        if not os.path.isdir(debian):
            continue
        # Only hook the depin tool for real cargo packages; leave data/theme/
        # wallpaper packages (plain `dh $@`, no cargo buildsystem) untouched.
        if not is_cargo_package(pkgdir):
            continue
        if not vendor_tool(pkgdir):
            continue
        rules = os.path.join(debian, "rules")
        control = os.path.join(debian, "control")
        r = inject_rules(rules) if os.path.isfile(rules) else False
        c = add_toml_deps(control) if os.path.isfile(control) else False
        if r or c:
            changed += 1
    print(f"packages touched: {changed}; targets scanned: {len(set(targets))}")

if __name__ == "__main__":
    main()
