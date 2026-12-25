#!/usr/bin/env python3
"""Chain 1007: main's own warehouse/held_public.py run over THIS worktree's docs/, which is a sparse checkout with no warehouse/ folder.

    <venv python> docs/state/c1007/held.py               every file of docs/ the check reads, in three parts side by side
    <venv python> docs/state/c1007/held.py --part 0/1    the same in one piece

The script, its metadata and the live set list are taken from origin/main with `git show` into a folder outside the repository; the public
files are read from this worktree; the held tables are read from the main checkout's warehouse/output (this laptop holds few of them, so
the check here is weaker than on the data machine). A find is made file by file, so the parts together say what one piece says; the parts'
counts of files are added and held to the whole list's. Exit code: the largest of the parts' own (0 nothing new, 1 held data found, 2 bad input).
"""

import importlib.util
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
MAIN = os.path.abspath(os.path.join(TREE, "..", "erw"))
BASE = os.path.join(tempfile.gettempdir(), "c1007_held")
PARTS = 3
FILES = ["warehouse/held_public.py", "warehouse/metadata/coverage.csv", "warehouse/metadata/license_status.csv", "warehouse/metadata/paused_sources.csv",
         "warehouse/metadata/held_public_known.csv", "warehouse/supabase/live_set.yaml", "warehouse/supabase/load.py"]


def fetch():
    sha = subprocess.run(["git", "rev-parse", "origin/main"], cwd=TREE, capture_output=True, check=True, text=True).stdout.strip()
    mark = os.path.join(BASE, "sha.txt")
    if os.path.exists(mark) and open(mark, encoding="utf-8").read() == sha:
        return
    for f in FILES:
        out = os.path.join(BASE, *f.split("/"))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "wb") as g:
            g.write(subprocess.run(["git", "show", f"origin/main:{f}"], cwd=TREE, capture_output=True, check=True).stdout)
    with open(mark, "w", encoding="utf-8") as g:
        g.write(sha)


def module():
    spec = importlib.util.spec_from_file_location("held_public", os.path.join(BASE, "warehouse", "held_public.py"))
    hp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hp)
    return hp


def share(paths, i, n):
    """Part i of n: the files dealt out by size, the largest first, each to the lightest part."""
    load, mine = [0] * n, []
    for size, p in sorted(((os.path.getsize(os.path.join(TREE, *p.split("/"))), p) for p in paths), reverse=True):
        k = load.index(min(load))
        load[k] += size + 2000
        if k == i:
            mine.append(p)
    return sorted(mine)


def one(part):
    i, n = (int(x) for x in part.split("/"))
    hp = module()
    files, texts = hp.public_files, hp.texts_of
    mine = share(list(files(TREE, ["docs/"])), i, n)
    print(f"part {i}: {len(mine)} files handed", flush=True)
    hp.public_files = lambda root=None, only=None: iter(mine)
    hp.texts_of = lambda root, path: texts(TREE, path)
    return hp.main(["--only", "docs/", "--tables", os.path.join(MAIN, "warehouse", "output")])


def main():
    if sys.argv[1:2] == ["--part"]:
        return one(sys.argv[2])
    fetch()
    whole = len(list(module().public_files(TREE, ["docs/"])))
    runs = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "--part", f"{i}/{PARTS}"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
            for i in range(PARTS)]
    worst, read = 0, 0
    for r in runs:
        out = r.communicate()[0]
        print(out.strip())
        worst = max(worst, abs(r.returncode))
        got = re.search(r"part \d+: (\d+) files handed", out)
        read += int(got.group(1)) if got else 0
    print(f"held.py: {read} files handed out in {PARTS} parts, {whole} in docs/; exit {worst if read == whole else 2}")
    return worst if read == whole else 2


if __name__ == "__main__":
    sys.exit(main())
