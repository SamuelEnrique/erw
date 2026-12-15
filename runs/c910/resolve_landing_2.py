"""Chain 910, 14:06 UTC: resolve the one conflict in docs/state/landing_request_window1.md at the merge of origin/main
fa96d89a0: main rewrote its row C905-1 (the line just above this chain's rows) and this chain appended rows after it.
Main's row C905-1 is taken as main has it; this chain's own lines are kept after it; this chain's stale copy of C905-1 is
the one line dropped, and only if it is the row C905-1.

    .venv\\Scripts\\python.exe runs\\c910\\resolve_landing_2.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs", "state", "landing_request_window1.md")
b = open(P, "rb").read().replace(b"\r\n", b"\n")
lines = b.split(b"\n")
a = next(i for i, x in enumerate(lines) if x.startswith(b"<<<<<<< "))
m = next(i for i, x in enumerate(lines) if x == b"=======")
z = next(i for i, x in enumerate(lines) if x.startswith(b">>>>>>> "))
assert a < m < z and sum(1 for x in lines if x.startswith(b"<<<<<<< ")) == 1
mine, theirs = lines[a + 1:m], lines[m + 1:z]
assert mine[0].startswith(b"| C905-1 |") and theirs[0].startswith(b"| C905-1 |"), "the conflict is not the row C905-1"
assert not any(x.startswith(b"| C905-1 |") for x in mine[1:])
while theirs and theirs[-1] == b"":
    theirs.pop()
out = lines[:a] + theirs + mine[1:] + lines[z + 1:]
open(P, "wb").write(b"\n".join(out))
print("theirs", len(theirs), "line(s), then", len(mine) - 1, "of this chain's lines; markers left:",
      sum(1 for x in out if x[:7] in (b"<<<<<<<", b"=======", b">>>>>>>")))
