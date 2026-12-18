"""Mend 101 (session 26023, the read of figures stated twice, one with a state: runs/c940/repeat_nostate100.out).
FirstEnergy's deck of 28 July 2026: "\u25a0 Significant increase in data center demand \u27a2 ... Contracted data center demand
of 6.4 GW, ~50% increase since 1Q26; expect 1.5 GW to be contracted in the next two weeks \u25a0 Substantial Generation
opportunities to support increasing data center demand in West Virginia". The 6.4 and 1.5 GW took WV from the next
top-level bullet. In a sentence set out with \u25a0 bullets (FirstEnergy's decks), a state counts only inside the figure's own
\u25a0 section; the rest of the sentence is blanked for the state's search (its length kept)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''            s_st = s_st[:m42.start()] + " " * (m42.end() - m42.start()) + s_st[m42.end():]
    sts = [code''',
     '''            s_st = s_st[:m42.start()] + " " * (m42.end() - m42.start()) + s_st[m42.end():]
    if "\\u25a0" in s_st:  # session 26023 (mend 101): a state counts only inside the figure's own top-level bullet
        sq = [i for i, c in enumerate(s_st) if c == "\\u25a0"]
        lo = max([0] + [i for i in sq if i <= pos])
        hi = min([len(s_st)] + [i for i in sq if i > pos])
        s_st = " " * lo + s_st[lo:hi] + " " * (len(s_st) - hi)
    sts = [code'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 101 applied")
