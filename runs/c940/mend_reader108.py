"""Mend 108 (session 26023, the read of rows whose kind comes from data-center words after the figure, C940-163).
FirstEnergy's "received over ~95GWs in large load studies Cumulative Data Center Demand" (30 July 2025) and PGE's
"1.7 GW of additional incremental large load requests through 2028 and 2032 Oregon's data center legislation"
(12 May 2026) took "data centers" from words of the next item. A figure whose own words call it large load
("~95GWs in large load studies") takes no kind from data-center words more than 40 characters past them."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''        nd, dc = NONDC.search(t), DC.search(t)
        ind = list(re.finditer''',
     '''        if side == "after":  # mend 108: "~95GWs in large load studies Cumulative Data Center Demand"
            ll = re.match(r"\\s*\\+?\\s*(?:(?:of|in|for|additional|incremental|new|total|the)\\s+){0,4}large[- ]loads?\\b", t, re.I)
            d0 = DC.search(t)
            if ll and d0 and d0.start() > ll.end() + 40:
                t = t[:ll.end() + 40]
        nd, dc = NONDC.search(t), DC.search(t)
        ind = list(re.finditer'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 108 applied")
