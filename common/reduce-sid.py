#!/usr/bin/env python3
"""
Drop local `rust-*` packages whose provided `librust-*-dev` name is
already shipped by the target distro (Debian sid) apt, rewiring nothing
(package names are un-versioned + already match). Reads a sid package
dump TSV: name<TAB>version<TAB>source.

Usage: python3 common/reduce-sid.py SID_TSV [--dry-run]
"""
import os, re, sys, shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDERING=os.path.join(ROOT,'deb.ordering')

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

def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    dry='--dry-run' in sys.argv
    if not args: print(__doc__); return 1
    sid_bin={}
    for line in open(args[0]):
        p=line.rstrip('\n').split('\t')
        if len(p)>=2: sid_bin[p[0]]=p[1]
    sid_src=set(p[2] for p in (l.rstrip('\n').split('\t') for l in open(args[0])) if len(p)>=3)
    to_drop=[]; total=0
    for d in sorted(os.listdir(ROOT)):
        if not d.startswith('rust-'): continue
        cpath=os.path.join(ROOT,d,'debian','control')
        if not os.path.isfile(cpath): continue
        paras=parse_control(open(cpath,errors='replace').read())
        if not paras: continue
        total+=1
        prov=set()
        for p in paras[1:]:
            name=p.get('Package')
            if not name: continue
            for x in [name]+[c.strip() for line in p.get('Provides','').split('\n') for c in line.split(',')]:
                m=re.match(r'^([a-zA-Z0-9][a-zA-Z0-9+\-.]*)',x)
                if m: prov.add(m.group(1))
        libr=[p for p in prov if p.startswith('librust-')]
        # drop if sid ships any of our librust-*-dev names OR sid has same source name
        if any(b in sid_bin for b in libr) or d in sid_src:
            to_drop.append(d)
    print(f"rust-* total={total}; dropping {len(to_drop)} sid-present packages; dry={dry}")
    if dry:
        print('\n'.join('  '+d for d in to_drop)); return 0
    for d in to_drop:
        shutil.rmtree(os.path.join(ROOT,d))
    if os.path.isfile(ORDERING):
        ds=set(to_drop); lines=open(ORDERING).read().splitlines()
        lines=[l for l in lines if l.strip() not in ds]
        open(ORDERING,'w').write("\n".join(lines)+"\n")
    print(f"removed {len(to_drop)}; ordering updated")
    return 0

if __name__=='__main__': raise SystemExit(main())
