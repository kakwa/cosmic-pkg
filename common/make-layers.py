#!/usr/bin/env python3
"""
Scan a built-package repo directory (default out/deb.sid.amd64/raw),
group the `.deb`s by build minute (HH:MM, mtime), and emit numbered
layer files `layer.001`, `layer.002`, ... . Each layer lists the source
package directory names (the dirs containing packaging), one per line.

Intended use per layer:
    $(MAKE) deb_chroot DIST=sid PKG=$(shell cat layer.NNN)

Usage: python3 common/make-layers.py [RAW_DIR] [OUT_DIR] [--prefix NAME]
"""
import os, re, sys, time, subprocess

def deb_package(deb):
    try:
        out=subprocess.run(['dpkg-deb','-f',deb,'Package'],capture_output=True,text=True,timeout=15).stdout.strip()
        return out or None
    except Exception:
        return None

def load_packages_index(raw):
    """Package -> Source from a dpkg `Packages` file (or rescan)."""
    pkg2src={}
    pfile=os.path.join(raw,'Packages')
    if os.path.isfile(pfile):
        pkg=None; src=None
        for line in open(pfile, errors='replace'):
            if line.startswith('Package: '): pkg=line.split(':',1)[1].strip(); src=None
            elif line.startswith('Source: '): src=line.split(':',1)[1].strip().split(' (')[0].split()[0]
            elif line.strip()=='':
                if pkg: pkg2src[pkg]=src or pkg
                pkg=None; src=None
        if pkg: pkg2src[pkg]=src or pkg
    return pkg2src

def source_of_deb(deb, pkg2src, known_dirs):
    pkg=deb_package(deb)
    if not pkg: return None
    # 1) Packages index
    if pkg in pkg2src and pkg2src[pkg]: return pkg2src[pkg]
    # 2) repo directory named exactly
    if pkg in known_dirs: return pkg
    # 3) librust-<name>-dev -> rust-<name>
    m=re.match(r'^librust-(.+)-dev$', pkg)
    if m:
        cand='rust-'+m.group(1)
        if cand in known_dirs: return cand
        base=m.group(1).split('+',1)[0]
        if 'rust-'+base in known_dirs: return 'rust-'+base
    return pkg2src.get(pkg) or pkg

def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prefix='layer'
    for a in sys.argv[1:]:
        if a.startswith('--prefix='): prefix=a.split('=',1)[1]
    raw=args[0] if len(args)>0 else 'out/deb.sid.amd64/raw'
    # default output: common/layers/
    outdir=args[1] if len(args)>1 else os.path.join(root, 'common', 'layers')
    if not os.path.isdir(raw):
        print(f"no such directory: {raw}", file=sys.stderr); return 1
    known_dirs=set(d for d in os.listdir(root) if os.path.isdir(os.path.join(root,d)))
    pkg2src=load_packages_index(raw)
    # gather
    debs=[os.path.join(raw,f) for f in os.listdir(raw) if f.endswith('.deb')]
    groups={}  # HH:MM -> set(source_dir)
    for deb in debs:
        st=os.stat(deb); minute=time.strftime('%Y-%m-%d %H:%M', time.localtime(st.st_mtime))
        src=source_of_deb(deb, pkg2src, known_dirs)
        groups.setdefault(minute, set()).add(src)
    # order layers chronologically by minute; sources sorted
    os.makedirs(outdir, exist_ok=True)
    minutes=sorted(groups)
    # remove stale layer files
    for f in os.listdir(outdir):
        if re.match(r'^'+re.escape(prefix)+r'\.\d+$', f): os.remove(os.path.join(outdir,f))
    n=0
    built_sources=set()
    for minute in minutes:
        n+=1
        layer=os.path.join(outdir, f"{prefix}.{n:03d}")
        with open(layer,'w') as fh:
            for src in sorted(groups[minute]):
                fh.write(src+"\n")
                built_sources.add(src)
    # unbuilt packages -> layer.999
    # source packages = any dir with debian/control, excluding common/out/buildenv etc.
    def is_source_pkg(d):
        if d in ('common','out','.git','builddir','cache','src-out'): return False
        return os.path.isfile(os.path.join(root, d, 'debian', 'control'))
    unbuilt=sorted(d for d in known_dirs if is_source_pkg(d) and d not in built_sources)
    layer999=os.path.join(outdir, f"{prefix}.999")
    with open(layer999,'w') as fh:
        for src in unbuilt:
            fh.write(src+"\n")
    print(f"scanned {len(debs)} .deb in {raw}; {len(minutes)} layers written to {outdir} (prefix {prefix}); "
          f"time range {minutes[0] if minutes else '-'}..{minutes[-1] if minutes else '-'}")
    print(f"unbuilt packages -> {layer999}: {len(unbuilt)}; total source packages: {len(unbuilt)+len(built_sources)}")
    return 0

if __name__=='__main__': raise SystemExit(main())
