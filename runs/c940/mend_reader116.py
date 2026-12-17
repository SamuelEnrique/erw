"""Chain 940 (session 26023), mend 116: the NextEra and Dominion merger slide of 18 May 2026, in Dominion's copy, prints
its chart's values (132, 21, 51 and 60 GW) before a legend of both parents' companies ("NextEra Energy Resources
Dominion VA FPL"), with no "NextEra Energy + Dominion" words. The 132 GW is the combined companies' total and the 21 GW
FPL's (NextEra's copy gives the order). A figure of such a sentence that no company of its own is named to (the parent's)
is the combined companies' chart value: another body's. A figure named to the parent's own company (Dominion VA's
51 GW) stays its own."""
p = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(p, encoding="utf-8").read()
EDITS = [(
"""        whose = at_other or whose_of(s, a, b)
""",
"""        whose = at_other or whose_of(s, a, b)
        if not at_other and ub == "the parent" and COMBINED_LEGEND.search(s):  # session 26023 (mend 116)
            whose = "another body's, by the sentence: a chart of the combined companies (NextEra Energy Resources, Dominion VA, FPL)"
"""), (
"""YEARF = re.compile(r"\\b((?:20)\\d\\d)F\\b")
""",
"""YEARF = re.compile(r"\\b((?:20)\\d\\d)F\\b")
# session 26023 (mend 116): a chart legend naming two parents' companies together, the merger slide's
COMBINED_LEGEND = re.compile(r"\\bNextEra Energy Resources\\s+Dominion VA\\s+FPL\\b")
""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
