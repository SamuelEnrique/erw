#!/usr/bin/env python3
"""Chain 998: the third reader's copy. The course makes tasks for two readers; this makes the same for a third, by the same rule (a folder named by a hash of
the text, so that no name tells the version). reader_c.py N prints where to read and where to write; reader_c.py N keep copies the verdict beside the other two."""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
W = os.path.join(ROOT, "docs", "state", "c998", "agent", "aipower")
n = int(sys.argv[1])
text = open(os.path.join(W, f"aipower_v{n}_full.md"), encoding="utf-8").read()
desk = os.path.join(ROOT, "runs", "course_read", hashlib.sha256(f"aipower c {text}".encode("utf-8")).hexdigest()[:8])
if sys.argv[2:] == ["keep"]:
    src = open(os.path.join(desk, "verdict.md"), encoding="utf-8").read()
    open(os.path.join(W, f"aipower_v{n}_c.md"), "w", encoding="utf-8", newline="\n").write(src)
    print("kept:", src.strip().split("\n")[0])
else:
    os.makedirs(desk, exist_ok=True)
    open(os.path.join(desk, "report.md"), "w", encoding="utf-8", newline="\n").write(text)
    print(os.path.relpath(desk, ROOT).replace(os.sep, "/"))
