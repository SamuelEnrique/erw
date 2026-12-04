"""Resolve erw-w2q's merge of origin/main in landing_request_window2.md: main's rows 19 and 20 (window 1's marks), this
window's rows 21 and 22. Line ends kept as the file has them. Run with the file path as argument."""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8", newline="").read()
CRLF = "\r\n"
cr = CRLF in s
s = s.replace(CRLF, "\n")
a, rest = s.split("<<<<<<< HEAD\n", 1)
ours, rest = rest.split("=======\n", 1)
theirs, b = rest.split(">>>>>>> origin/main\n", 1)
mine = [l for l in ours.splitlines(True) if l.startswith("| 21 |") or l.startswith("| 22 |")]
assert len(mine) == 2, mine
assert len(theirs.splitlines()) == 2
s = a + theirs + "".join(mine) + b
assert "<<<<<<<" not in s and ">>>>>>>" not in s and chr(0x2014) not in s
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", CRLF) if cr else s)
print("ok")
