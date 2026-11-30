#!/usr/bin/env python3
"""
Consolidate multi-version crate packages: for every crate shipped as
more than one local `rust-*` source package, keep only the most recent
version package, remove the older ones, and rewire every `librust-*-dev`
reference in remaining `debian/control` files to the kept package.

"Most recent version only." This does NOT prove the older consumers still
compile against the newer API; it guarantees no dangling package name and
no provided-name collision. Verify with a full ordered chroot build.

Usage: python3 common/reduce-versions.py [--dry-run] [--crate NAME ...]
"""
import os, re, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDERING = os.path.join(ROOT, "deb.ordering")

def parse_control(text):
    paras=[]; cur={}; key=None
    for line in text.splitlines():
        if line.strip()=='':
            if cur: paras.append(cur); cur={}; key=None
            continue
        if line.startswith((' ','\t')):
            if key is not None: cur[key]=cur.get(key,'')+'\n'+line.strip()
            continue
        m=re.match(r'^([A-Za-z0-9\-]+):\s*(.*)$', line)
        if m: key=m.group(1); cur[key]=m.group(2)
    if cur: paras.append(cur)
    return paras

def semver(v):
    v=(v or '').split('+dfsg')[0]; v=re.split(r'-\d',v,maxsplit=1)[0]
    if ':' in v: v=v.split(':',1)[1]
    parts=re.split(r'[.\-+~]',v); nums=[]
    for p in parts:
        m=re.match(r'^(\d+)',p); nums.append(int(m.group(1)) if m else 0)
        if len(nums)>=3: break
    while len(nums)<3: nums.append(0)
    return tuple(nums[:3])

def base_of(pkgname):
    # librust-<base>-dev  or librust-<base>+feat-dev -> librust-<base>
    n=pkgname
    if n.endswith('-dev'): n=n[:-4]
    n=n.split('+',1)[0]
    return n

def read_pkg(d):
    cpath=os.path.join(ROOT,d,'debian','control')
    if not os.path.isfile(cpath): return None
    paras=parse_control(open(cpath,errors='replace').read())
    if not paras: return None
    src=paras[0]
    provided=set(); primary=None; binaries=[]
    for p in paras[1:]:
        name=p.get('Package')
        if not name: continue
        binaries.append(name)
        if primary is None: primary=name; provided.add(name)
        else: provided.add(name)
        for line in p.get('Provides','').split('\n'):
            for chunk in line.split(','):
                chunk=chunk.strip(); m=re.match(r'^([a-zA-Z0-9][a-zA-Z0-9+\-.]*)',chunk) if chunk else None
                if m: provided.add(m.group(1))
    crate=src.get('X-Cargo-Crate') or d
    ver=src.get('X-Cargo-Crate-Version') or ''
    return dict(dir=d,crate=crate,ver=ver,provided=provided,primary=primary,binaries=binaries,path=cpath)

def main():
    dry='--dry-run' in sys.argv
    only=set()
    args=sys.argv[1:]
    for i,a in enumerate(args):
        if a=='--crate' and i+1<len(args): only.add(args[i+1])
    pkgs=[p for d in sorted(os.listdir(ROOT)) for p in [read_pkg(d)] if p]
    rust=[p for p in pkgs if p['dir'].startswith('rust-')]
    groups={}
    for p in rust: groups.setdefault(p['crate'],[]).append(p)
    removed=[]; rewire=[]; kept=[]
    for crate,group in sorted(groups.items()):
        if len(group)<2: continue
        if only and crate not in only: continue
        group.sort(key=lambda p:(semver(p['ver']), p['dir']))
        keeper=group[-1]; kept.append(keeper['dir'])
        kbase=base_of(keeper['primary']) if keeper['primary'] else None
        for p in group[:-1]:
            removed.append(p['dir'])
            pbase=base_of(p['primary']) if p['primary'] else None
            for prov in p['provided']:
                if not prov.startswith('librust-'): continue
                # remap provided name onto keeper base, preserving +feature and suffix
                rest=prov[len(pbase):] if pbase and prov.startswith(pbase) else ''
                rewire.append((prov, (kbase+rest) if kbase else prov, p['dir']))
    print(f"crate groups multi-version: {sum(1 for g in groups.values() if len(g)>1)}; removing {len(removed)}; rewiring {len(rewire)} names")
    for d in removed: print("  REMOVE", d)
    if dry:
        for old,new,_ in rewire: print("  REWIRE", old, "->", new)
        return
    # rewire consumers in remaining controls (word-boundary exact match)
    remap={old:new for old,new,_ in rewire if old!=new}
    if remap:
        keys=sorted(remap, key=len, reverse=True)
        pat=re.compile(r'(?<![A-Za-z0-9+\-.])(' + '|'.join(re.escape(k) for k in keys) + r')(?![A-Za-z0-9+\-.])')
        for p in pkgs:
            if p['dir'] in removed: continue
            path=p['path']
            text=open(path,errors='replace').read()
            newtext=pat.sub(lambda m: remap[m.group(1)], text)
            if newtext!=text:
                with open(path,'w') as f: f.write(newtext)
    # remove packages
    for d in removed:
        path=os.path.join(ROOT,d)
        if os.path.isdir(path): shutil.rmtree(path)
    # update ordering
    if os.path.isfile(ORDERING):
        lines=open(ORDERING).read().splitlines()
        rs=set(removed)
        lines=[l for l in lines if l.strip() not in rs]
        open(ORDERING,'w').write("\n".join(lines)+"\n")
    print(f"removed {len(removed)}; rewired consumers; ordering updated")

if __name__=='__main__':
    main()
