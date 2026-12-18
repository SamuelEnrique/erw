"""Chain 940 (session 26023), mend 115: a range written with "to" ("ranging from approximately 2.9 to 3.9 gigawatts
... 5 to 6 GW by 2035, and 6 to 9 GW by 2045", Ameren's 8-K of 28 September 2026) is said as a range, as "5-6 GW" is.
A bare number then "to" right before the figure is the range's low end, unless "from" comes before it without
"ranging" ("growing from 5 to 47 MW" is a change, not a range); a year is not a low end."""
p = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(p, encoding="utf-8").read()
EDITS = [(
"""        rl = RANGE_LOW.search(before)
""",
"""        rl = RANGE_LOW.search(before)
        if not rl:  # session 26023 (mend 115): "ranging from approximately 2.9 to 3.9 gigawatts", "5 to 6 GW by 2035"
            rt = re.search(r"(?<![\\d.,$])(\\d+(?:\\.\\d+)?)\\s+to\\s+$", before)
            if rt and not (re.search(r"\\bfrom\\s+(?:approximately\\s+|about\\s+|~\\s*)?$", before[:rt.start()], re.I) and
                           not re.search(r"\\brang\\w*\\s+from\\s+(?:approximately\\s+|about\\s+|~\\s*)?$", before[:rt.start()], re.I)):
                rl = rt
""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
