#!/usr/bin/env python3
"""
Apply concrete package reductions: remove a redundant local `rust-*`
source package and drop it from deb.ordering.

The replacement package must already provide the same binary package name
(or be present in the target apt). We do NOT verify compilation.
"""
import os, sys, shutil, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDERING = os.path.join(ROOT, "deb.ordering")

def remove_pkg(name):
    path = os.path.join(ROOT, name)
    if not os.path.isdir(path):
        print(f"  {name}: not present, skipping"); return False
    if not os.path.isfile(os.path.join(path, "debian", "control")):
        print(f"  {name}: no debian/control, skipping"); return False
    shutil.rmtree(path)
    # drop from ordering
    if os.path.isfile(ORDERING):
        lines = open(ORDERING).read().splitlines()
        lines = [l for l in lines if l.strip() != name]
        open(ORDERING, "w").write("\n".join(lines) + "\n")
    print(f"  removed {name}")
    return True

def main():
    names = sys.argv[1:]
    if not names:
        print(__doc__); return 1
    print("removing packages:")
    n = sum(1 for x in names if remove_pkg(x))
    print(f"removed {n}; ordering updated: {ORDERING}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
