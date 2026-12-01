#!/usr/bin/env python3
"""
Restore Build-Depends for `librust-*-dev` crates that were stripped by the
clean-up commits, but whose provider is still available (a kept local `rust-*`
package, or a Debian sid package).

The clean-up un-versioned most build-deps and dropped a number of them, which
broke the build for packages that still need those crates (e.g. the iced
family, which is NOT in sid and is provided by kept local packages).

For every package we look at the union of `librust-*-dev` names that have ever
appeared in its debian/control (across git history) and re-add any that are
currently missing but have a resolvable provider:

  * a kept local package  ->  librust-<crate>-dev          (un-versioned)
  * a sid apt package     ->  the sid package name as-is

Feature variants (librust-<crate>+<feat>-dev) are covered by the base
package's Provides, so only the base name is added.

Usage: python3 common/restore-deps.py [--apply]
"""
import os
import re
import sys
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SID = '/tmp/opencode/sidfull.tsv'

LIBRUST_RE = re.compile(r'librust-[A-Za-z0-9_.+~-]+')


def crate_name(dep):
    """librust-NAME[-VER][+feat]-dev -> NAME (hyphenated crate name)."""
    s = dep.strip().split()[0]
    if not s.startswith('librust-'):
        return None
    s = s[len('librust-'):]
    s = re.sub(r'-dev$', '', s)
    s = s.split('+')[0]
    parts = []
    for p in s.split('-'):
        if re.match(r'^\d', p):
            break
        parts.append(p)
    return '-'.join(parts) or None


def all_librust(text):
    return set(LIBRUST_RE.findall(text))


def build_local_providers():
    local = set()
    for d in os.listdir(ROOT):
        p = os.path.join(ROOT, d)
        if d.startswith('rust-') and os.path.isdir(p) and not os.path.islink(p):
            local.add(d[len('rust-'):])
    return local


def build_sid_map():
    """crate (hyphenated) -> sid package name (first one found)."""
    sid = {}
    if not os.path.isfile(SID):
        return sid
    for line in open(SID):
        parts = line.rstrip('\n').split('\t')
        if len(parts) < 2:
            continue
        name = parts[0]
        if not name.startswith('librust-'):
            continue
        c = crate_name(name)
        if c and c not in sid:
            sid[c] = name
    return sid


def hist_deps(pkg):
    res = subprocess.run(
        ['git', 'log', '-p', '--all', '--', f'{pkg}/debian/control'],
        capture_output=True, text=True, cwd=ROOT)
    return all_librust(res.stdout)


def find_bdep_field(lines):
    """Return (start, end) line indices of the main Build-Depends field, or None."""
    start = None
    for i, ln in enumerate(lines):
        if ln.startswith('Build-Depends:'):
            start = i
            break
    if start is None:
        return None
    end = start + 1
    while end < len(lines) and (lines[end].startswith(' ') or lines[end].startswith('\t')):
        end += 1
    return (start, end)


def existing_bdep_tokens(lines, start, end):
    blob = ' '.join(lines[start:end])
    blob = blob.split(':', 1)[1]
    toks = [t.strip() for t in blob.split(',') if t.strip()]
    return toks


def add_deps_to_control(pkg, new_deps):
    path = os.path.join(ROOT, pkg, 'debian', 'control')
    with open(path) as f:
        lines = f.readlines()
    field = find_bdep_field(lines)
    if field is None:
        return False
    start, end = field
    cur_toks = existing_bdep_tokens(lines, start, end)
    cur_crates = {crate_name(t) for t in cur_toks}
    # drop any new deps whose crate is already present (any form)
    to_add = [d for d in new_deps if crate_name(d) not in cur_crates]
    if not to_add:
        return False
    # ensure the last existing dep line ends with a comma
    last_dep_idx = start + 1
    # find the last non-empty continuation line
    j = end - 1
    while j > start and lines[j].strip() == '':
        j -= 1
    if j > start and not lines[j].rstrip('\n').endswith(','):
        lines[j] = lines[j].rstrip('\n') + ',\n'
    # insert new lines before index `end`
    insert = []
    for k, d in enumerate(to_add):
        suffix = '' if k == len(to_add) - 1 else ','
        insert.append(f'    {d}{suffix}\n')
    lines[end:end] = insert
    with open(path, 'w') as f:
        f.writelines(lines)
    return True


def main():
    apply = '--apply' in sys.argv
    local = build_local_providers()
    sid = build_sid_map()
    print(f'local providers: {len(local)}   sid crates: {len(sid)}')

    total_pkgs = 0
    total_added = 0
    for pkg in sorted(os.listdir(ROOT)):
        ctrl = os.path.join(ROOT, pkg, 'debian', 'control')
        if not (os.path.isdir(os.path.join(ROOT, pkg)) and os.path.isfile(ctrl)):
            continue
        cur_text = open(ctrl).read()
        cur = all_librust(cur_text)
        cur_crates = {crate_name(d) for d in cur}
        try:
            hist = hist_deps(pkg)
        except Exception:
            hist = set()
        missing = []
        for dep in hist - cur:
            c = crate_name(dep)
            if not c or c in cur_crates:
                continue
            if c in local:
                missing.append(f'librust-{c}-dev')
            elif c in sid:
                missing.append(sid[c])
        if not missing:
            continue
        missing = sorted(set(missing))
        total_pkgs += 1
        total_added += len(missing)
        print(f'{pkg}: +{len(missing)}')
        if apply:
            add_deps_to_control(pkg, missing)

    print(f'\npackages to touch: {total_pkgs}   deps to add: {total_added}'
          f'   {"APPLIED" if apply else "(dry run)"}')


if __name__ == '__main__':
    main()
