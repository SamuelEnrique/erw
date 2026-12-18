"""Mend 100 (session 26023, the read of rows with no state, runs/c940/nostate_read.out). CenterPoint's 8-K of 28 July 2026:
"submitted over 17 gigawatts of large load projects through ERCOT's Batch Zero process, of which approximately 14 gigawatts
are expected to be eligible as base load or studied load". The grid is named (ERCOT) but the row had no state: the parent
has Indiana and Texas. Of its companies in EIA-861 only CenterPoint Houston Electric is in ERCOT, and it is in Texas. The
reverse of mend 96: when the sentence names the grid and the parent's companies in that grid share exactly one state, the
row takes it ("the parent's companies in the grid named, their one state in EIA-861"). The same guards as mend 96."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''            if len(sba) == 1:
                grid, gb = sba[0], "the parent's companies in the state, their one balancing authority in EIA-861"
''',
     '''            if len(sba) == 1:
                grid, gb = sba[0], "the parent's companies in the state, their one balancing authority in EIA-861"
        if not state and grid and gb == "named in the sentence" and not at_other and not whose.startswith("another body's"):  # mend 100
            gst = [set(st) for name, al, st, ba, *_ in ops.get(slug, []) if grid in ba]
            gst = set.intersection(*gst) if gst else set()
            if len(gst) == 1 and sb == "not stated":
                state, sb = next(iter(gst)), "the parent's companies in the grid named, their one state in EIA-861"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 100 applied")
