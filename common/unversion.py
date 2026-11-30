#!/usr/bin/env python3
"""
Un-version versioned package names.

If a versioned `librust-NAME-VERSION-dev` package name is referenced,
point the reference at the un-versioned `librust-NAME-dev`, and rename
the kept (most recent) package's binary to `librust-NAME-dev`. Source
directory names are left unchanged. `deb.ordering` is untouched.

A `VERSION` token is a `semver`-ish suffix (`0.8`, `1`, `0.8.4`, `2.0`,
`0.31.0~beta.3`, `4+...`, `...+wasi-...`). Feature forms
(`librust-NAME-VERSION+feat-dev`) are preserved (`librust-NAME+feat-dev`).
"""
import os, re, sys, shutil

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
    v=(v or '').split('+dfsg')[0]; v=re.split(r'-\d',v,maxsplit=1)[0]
    if ':' in v: v=v.split(':',1)[1]
    parts=re.split(r'[.\-+~]',v); nums=[]
    for p in parts:
        m=re.match(r'^(\d+)',p); nums.append(int(m.group(1)) if m else 0)
        if len(nums)>=3: break
    while len(nums)<3: nums.append(0)
    return tuple(nums[:3])

def crate_key(d, src):
    return src.get('X-Cargo-Crate') or d

# match librust-NAME-VER[-feat...]-dev
VER = r'(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*))*(?:(?:\+|~)[0-9A-Za-z.\-+]+)?'
REF_RE = re.compile(r'(?<![A-Za-z0-9+\-.])librust-([A-Za-z0-9+\-.]+?)-(' + VER + r')((?:\+[A-Za-z0-9+\-.]+)?)-dev(?![A-Za-z0-9+\-.])')

def unversion_name(n):
    m = REF_RE.match(n)
    if not m: return n
    name, ver, feat = m.group(1), m.group(2), m.group(3)
    return 'librust-' + name + (feat or '') + '-dev'

def main():
    dry = '--dry-run' in sys.argv
    # read packages
    pkgs = {}
    for d in sorted(os.listdir(ROOT)):
        cpath = os.path.join(ROOT, d, 'debian', 'control')
        if not os.path.isfile(cpath): continue
        raw = open(cpath, errors='replace').read()
        paras = parse_control(raw)
        if not paras: continue
        pkgs[d] = dict(dir=d, path=cpath, raw=raw, paras=paras, src=paras[0])
    # crate groups among rust-*
    groups = {}
    for d, p in pkgs.items():
        if not d.startswith('rust-'): continue
        groups.setdefault(crate_key(d, p['src']), []).append(d)
    # keepers (most recent) per crate
    keeper_of_crate = {}
    for crate, dirs in groups.items():
        def ver(d):
            return semver(pkgs[d]['src'].get('X-Cargo-Crate-Version') or '')
        keeper = max(dirs, key=lambda d: (ver(d), d))
        keeper_of_crate[crate] = keeper
    # global versioned-name rewire map + provide map
    remap = {}
    for d, p in pkgs.items():
        for pa in p['paras'][1:]:
            name = pa.get('Package')
            if not name or not name.startswith('librust-'): continue
            un = unversion_name(name)
            if un != name:
                remap[name] = un
            # feature-provides like librust-foo-V+x-dev -> librust-foo+x-dev
            for line in pa.get('Provides','').split('\n'):
                for chunk in line.split(','):
                    chunk = chunk.strip(); m = re.match(r'^([a-zA-Z0-9][a-zA-Z0-9+\-.]*)', chunk) if chunk else None
                    if not m: continue
                    pr = m.group(1)
                    upr = unversion_name(pr)
                    if upr != pr: remap[pr] = upr
    # apply rewire to dependency fields (Build-Depends*, Depends, Recommends, Suggests, Provides, Breaks, Replaces, Conflicts)
    FIELDS = ('Build-Depends','Build-Depends-Arch','Build-Depends-Indep','Depends','Recommends','Suggests','Provides','Breaks','Replaces','Conflicts')
    keys = sorted(remap, key=len, reverse=True)
    pat = re.compile(r'(?<![A-Za-z0-9+\-.])(' + '|'.join(re.escape(k) for k in keys) + r')(?![A-Za-z0-9+\-.])') if keys else None
    changed = 0
    for d, p in pkgs.items():
        text = p['raw']
        if pat:
            newtext = pat.sub(lambda m: remap[m.group(1)], text)
        else:
            newtext = text
        # rename binary Package field for versioned librust packages -> unversioned, and add Provides alias
        lines = newtext.splitlines()
        out = []
        for line in lines:
            m = re.match(r'^Package:\s*(librust-[A-Za-z0-9+\-.]+)\s*$', line)
            if m:
                un = unversion_name(m.group(1))
                if un != m.group(1):
                    out.append('Package: ' + un)
                    out.append('Provides: ' + m.group(1))
                    continue
            out.append(line)
        newtext = '\n'.join(out) + ('\n' if newtext.endswith('\n') else '')
        if newtext != text:
            changed += 1
            if not dry:
                open(p['path'], 'w').write(newtext)
    print(f"rewire keys: {len(keys)}; packages changed: {changed}; dry={dry}")

if __name__ == '__main__':
    main()
