"""Chain 910: split a thirty's file into two halves of fifteen (questions in order), so each is asked in the foreground within ten minutes.

    <python> runs/c910/split_halves.py <thirty.json> <out first half.json> <out second half.json>
"""
import json
import os
import sys

src, a, b = sys.argv[1:4]
for p in (a, b):
    if os.path.exists(p):
        sys.exit(f"{p} exists; not overwritten")
d = json.load(open(src, encoding="utf-8"))
q = d["questions"]
for p, part in ((a, q[:15]), (b, q[15:])):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"_about": d["_about"] + f" (half {1 if p == a else 2} of 2, asked apart)", "questions": part}, f, ensure_ascii=False, indent=1)
    print(p, len(part), part[0]["id"], "to", part[-1]["id"])
