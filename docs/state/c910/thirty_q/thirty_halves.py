"""Chain 910 (session 23191): a thirty's two halves of fifteen for its asking, each with the set's _about. Refuses an existing file.

    <python> runs/c910/thirty_halves.py <set.json> <first half.json> <second half.json>
"""
import json
import os
import sys

src, a, b = sys.argv[1:4]
for p in (a, b):
    if os.path.exists(p):
        sys.exit(f"{p} exists; not overwritten")
d = json.load(open(src, encoding="utf-8"))
qs = d["questions"]
assert len(qs) == 30
for p, part in ((a, qs[:15]), (b, qs[15:])):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"_about": d["_about"], "questions": part}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("wrote", p, len(part), "questions:", part[0]["id"], "to", part[-1]["id"])
