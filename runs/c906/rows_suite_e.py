"""Chain 906, session 22111: rows C906-1 and C906-2 after the whole suite on C906-2's head fad08e4c2 (both seal mends in
it) and the method note's line naming the network-path test. Edits each row in docs/state/landing_request_window1.md by
exact replacement; fails if a text is not there once."""
import sys

P = "docs/state/landing_request_window1.md"
SUITE = ("**The whole suite** on C906-2's head `fad08e4c2` (both seal mends in it; `scripts/suite_gate.py` in window 2's "
         "folder, 00:05 to 00:25 UTC 15 December): 18 failing of 13371. Seventeen are the ones main itself fails in that "
         "folder (its site setup). The eighteenth, `test_session408` (`/digest/[date]`), fails on main itself since 00:00 "
         "UTC 15 December, on every machine: the newest Digest (12 November) left `check-values.mjs`'s 33-day window, so "
         "the route has no address. Chain 910 mends the test (find C910-F10, `ddd464098` on "
         "`wip/c910-research-land-no8`); this branch does not touch it.")
EDITS = {
    "| C906-1 ": [
        ("its code and method note as of `2483f572a`,", "its code and method note as of `0e5bd3753` (code as of `2483f572a`),"),
        ("The whole suite was run on C906-2, which holds this branch (row C906-2).",
         "The whole suite was run on C906-2, which holds this branch (row C906-2): " + SUITE),
    ],
    "| C906-2 ": [
        ("its code and method note as of `6d3136274` (C906-1's sixth and seventh relatives merged in, no conflict;",
         "its code and method note as of `11888dd7b` (C906-1's sixth and seventh relatives merged in, no conflict;"),
        ("Against main at `6d3136274`: 77 files,", "Against main at `11888dd7b`: 77 files,"),
        ("That suite ran at the head before C906-1's sixth and seventh relatives were merged. After them (`6d3136274`): ",
         "That suite ran at the head before C906-1's sixth and seventh relatives were merged. " + SUITE + " Before it "
         "(`6d3136274`): "),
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
