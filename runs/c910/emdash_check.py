"""Chain 910: the files named in a list (one path a line, relative to the folder given), read for an em dash.

    .venv\\Scripts\\python.exe runs\\c910\\emdash_check.py <folder> <list file>

Exit 1 when any file holds one. A file that is not text is said and skipped.
"""
import os
import sys

DASH = chr(0x2014)
folder, listing = sys.argv[1], sys.argv[2]
hits = files = 0
for name in open(listing, encoding="utf-8").read().split():
    p = os.path.join(folder, name)
    if not os.path.isfile(p):
        continue
    files += 1
    try:
        text = open(p, encoding="utf-8").read()
    except UnicodeDecodeError:
        print("not text, skipped:", name)
        continue
    n = text.count(DASH)
    if n:
        hits += n
        print(f"{name}: {n}")
print(f"{files} files read; em dashes: {hits}")
sys.exit(1 if hits else 0)
