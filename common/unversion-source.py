#!/usr/bin/env python3
"""Rename versioned `rust-NAME-VERSION` source packages to `rust-NAME`
(when no un-versioned `rust-NAME` already exists), update `Source:` in
debian/control + debian/changelog, and rewrite `deb.ordering`.
Binary package names are unaffected here (see common/unversion.py)."""
import os, re, sys, shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDERING=os.path.join(ROOT,'deb.ordering')
VERRE=re.compile(r'^(.+?)-(\d+(?:\.\d+)*(?:(?:\+|~)[0-9A-Za-z.\-+]+)?)$')
def main():
    dry='--dry-run' in sys.argv
    existing=set(os.listdir(ROOT))
    renames={}
    for d in sorted(list(existing)):
        if not d.startswith('rust-'): continue
        m=VERRE.match(d)
        if not m: continue
        target=m.group(1)
        if not target.startswith('rust-'): continue
        if target in existing or target in renames.values(): 
            print(f"  skip {d}: {target} already exists"); continue
        if target in renames: continue
        renames[d]=target
    print(f"renaming {len(renames)} source packages; dry={dry}")
    for old,new in sorted(renames.items()): print(f"  {old} -> {new}")
    if dry: return
    for old,new in renames.items():
        shutil.move(os.path.join(ROOT,old), os.path.join(ROOT,new))
        for fn in ('debian/control','debian/changelog'):
            p=os.path.join(ROOT,new,fn)
            if os.path.isfile(p):
                s=open(p,errors='replace').read()
                s=re.sub(r'(?m)^(Source:\s*)'+re.escape(old)+r'\b', lambda mm: mm.group(1)+new, s)
                s=re.sub(r'(?m)^'+re.escape(old)+r'\s*\(', new+' (', s)
                open(p,'w').write(s)
    if os.path.isfile(ORDERING):
        lines=open(ORDERING).read().splitlines()
        lines=[renames.get(l.strip(), l) for l in lines]
        open(ORDERING,'w').write("\n".join(lines)+"\n")
if __name__=='__main__': main()
