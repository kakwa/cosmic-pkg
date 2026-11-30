#!/usr/bin/env python3
"""
Scan this repo's Debian packages and the configured apt archive(s) and
report which local `rust-*` source packages could be dropped in favour of
an already-available package, in a slightly off version.

This tool does NOT delete anything. It produces a ranked candidate list.

Ranking (best first):
  * provided-name collision inside this repo (we already ship it twice)
  * exact semver match in apt for the same binary package name
  * same semver-major (+ minor for 0.x) in apt for the same binary name
    ("slightly off"); relies on dh_cargo_depin to strip version pins
  * same crate shipped twice inside this repo at a compatible version

Caveat: actual compilation against the chosen replacement must be
verified with a full ordered chroot build (`make deb_chroot`).
"""
import os, re, subprocess, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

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
    v=(v or '')
    v=v.split('+dfsg')[0]
    v=re.split(r'-\d', v, maxsplit=1)[0]
    if ':' in v: v=v.split(':',1)[1]
    parts=re.split(r'[.\-+~]', v); nums=[]
    for p in parts:
        m=re.match(r'^(\d+)', p); nums.append(int(m.group(1)) if m else 0)
        if len(nums)>=3: break
    while len(nums)<3: nums.append(0)
    return tuple(nums[:3])

def apt_candidate(name):
    try:
        out=subprocess.run(['apt-cache','policy',name],capture_output=True,text=True,timeout=20).stdout
    except Exception:
        return None
    m=re.search(r'Candidate:\s*(\S+)', out)
    return m.group(1) if m and m.group(1)!='(none)' else None

def main():
    pkgs=[]
    for d in sorted(os.listdir(ROOT)):
        cpath=os.path.join(ROOT,d,'debian','control')
        if not os.path.isfile(cpath): continue
        paras=parse_control(open(cpath,errors='replace').read())
        if not paras: continue
        src=paras[0]; provided=set(); binaries=[]
        for p in paras[1:]:
            name=p.get('Package')
            if not name: continue
            binaries.append(name); provided.add(name)
            for line in p.get('Provides','').split('\n'):
                for chunk in line.split(','):
                    chunk=chunk.strip()
                    m=re.match(r'^([a-zA-Z0-9][a-zA-Z0-9+\-.]*)', chunk) if chunk else None
                    if m: provided.add(m.group(1))
        crate=src.get('X-Cargo-Crate') or d
        ver=src.get('X-Cargo-Crate-Version') or ''
        pkgs.append(dict(dir=d,crate=crate,ver=ver,provided=provided,binaries=binaries,
                         rust=d.startswith('rust-')))
    # in-repo providers
    providers={}
    for p in pkgs:
        for pr in p['provided']: providers.setdefault(pr,[]).append(p['dir'])

    report=dict(collisions=[], apt_exact=[], apt_slight=[], repo_duplicate=[])
    # 1) provided-name collisions inside repo
    for name,dirs in sorted(providers.items()):
        if len(set(dirs))>1:
            report['collisions'].append(dict(name=name, dirs=sorted(set(dirs))))
    # 2) rust packages removable in favour of apt / repo duplicate
    crate_groups={}
    for p in pkgs:
        if p['rust']: crate_groups.setdefault(p['crate'],[]).append(p)
    for p in pkgs:
        if not p['rust']: continue
        for bname in p['binaries']:
            if not bname.startswith('librust-'): continue
            apt=apt_candidate(bname)
            if apt:
                ours=semver(p['ver']); theirs=semver(apt)
                rec=dict(dir=p['dir'], name=bname, ours=p['ver'], apt=apt)
                if ours==theirs: report['apt_exact'].append(rec)
                elif ours[0]==theirs[0] and (ours[0]!=0 or ours[1]==theirs[1]):
                    report['apt_slight'].append(rec)
            break
    for crate,group in sorted(crate_groups.items()):
        if len(group)>1:
            # same crate packaged twice; find shared provided name to pick keeper
            byver=sorted(group, key=lambda p: semver(p['ver']))
            report['repo_duplicate'].append(dict(crate=crate,
                packages=[dict(dir=p['dir'],ver=p['ver']) for p in byver]))
    json.dump(report, sys.stdout, indent=1)
    sys.stdout.write("\n")

if __name__=='__main__':
    main()
