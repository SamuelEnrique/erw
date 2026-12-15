"""Chain 906, session 22111: rows C906-1 and C906-2 brought to the heads after the seal's seventh relative (a path that
names another machine, on Windows). Edits each row in docs/state/landing_request_window1.md by exact replacement; fails
if a text is not there once."""
import sys

P = "docs/state/landing_request_window1.md"
EDITS = {
    "| C906-1 ": [
        ("its code and method note as of `a83fbed8f`,", "its code and method note as of `2483f572a`,"),
        ("At `a83fbed8f`, after the sixth relative below: 52 files, none frozen.",
         "At `2483f572a`, after the sixth and seventh relatives below: 61 files, none frozen."),
        ("file gains 6 tests and the sweep's 2 (shared memory).",
         "file gains 6 tests and the sweep's 2 (shared memory). Seventh (00:00 UTC, 15 December), on Windows: a path that "
         "names another machine (`\\\\host\\share`, `//host/share`, `\\\\?\\UNC\\...`, `GLOBALROOT`). A read and a listing "
         "of `\\\\127.0.0.1\\...` went through a seal to the machine's own file sharing (`runs/c906/probe_unc.py`), and "
         "judging a write to one resolved it, over the network, before refusing it. Such a path is now refused in `open`, "
         "`_winapi.CreateFile`, the path events and the listing events, read from its text before anything resolves it. "
         "Not seen, and said in the note: a stat of one (`os.stat`, `os.path.exists`: no event), and a folder of another "
         "machine already mounted. The network sweep's file gains 2 tests."),
        ("**After the sixth relative** (`a83fbed8f`): Python 3.14, 439 passed; 3.12, 427 passed; both exit 0.",
         "**After the sixth relative** (`a83fbed8f`): Python 3.14, 439 passed; 3.12, 427 passed; both exit 0. "
         "**After the seventh** (`2483f572a`): 441 and 429 passed, both exit 0; both of its tests fail without the mend "
         "(the Windows one reached 127.0.0.1's file sharing, nothing further); the readers of both documents, 245 OK."),
    ],
    "| C906-2 ": [
        ("its code and method note as of `5b12abe3d` (C906-1's sixth relative merged in, no conflict;",
         "its code and method note as of `6d3136274` (C906-1's sixth and seventh relatives merged in, no conflict;"),
        ("Against main at `5b12abe3d`: 67 files,", "Against main at `6d3136274`: 77 files,"),
        ("That suite ran at the head before C906-1's sixth relative was merged. After it (`5b12abe3d`): Python 3.14, "
         "457 passed; 3.12, 445 passed; the note's readers 236 OK (renderer run included).",
         "That suite ran at the head before C906-1's sixth and seventh relatives were merged. After them (`6d3136274`): "
         "Python 3.14, 459 passed; 3.12, 447 passed; the note's readers 236 OK (renderer run included)."),
    ],
}

t = open(P, encoding="utf-8").read()
lines = t.split("\n")
for start, edits in EDITS.items():
    idx = [i for i, l in enumerate(lines) if l.startswith(start)]
    if len(idx) != 1:
        sys.exit(f"{start}: {len(idx)} rows")
    row = lines[idx[0]]
    for old, new in edits:
        if row.count(old) != 1:
            sys.exit(f"{start}: {row.count(old)} of {old[:70]!r}")
        row = row.replace(old, new)
    lines[idx[0]] = row
    print(start, row.count("|"))
t = "\n".join(lines)
open(P, "w", encoding="utf-8", newline="").write(t)
print(t.count(chr(0x2014)), t.count(chr(0x2013)))
