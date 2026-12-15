"""Chain 910: resolve the one conflict in docs/state/landing_request_window1.md (both sides appended at the end of the file):
main's section first, as it stands on main, then this chain's rows. Nothing of either side is dropped.

    .venv\\Scripts\\python.exe runs\\c910\\resolve_landing.py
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
while theirs and theirs[-1] == b"":
    theirs.pop()
while mine and mine[0] == b"":
    mine.pop(0)
out = lines[:a] + theirs + [b""] + mine + lines[z + 1:]
open(P, "wb").write(b"\n".join(out))
print("mine", len(mine), "lines after theirs", len(theirs), "lines; markers left:", sum(1 for x in out if x[:7] in (b"<<<<<<<", b"=======", b">>>>>>>")))
