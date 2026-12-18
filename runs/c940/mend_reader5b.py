"""Chain 940 (session 26008): two more mends of the fifth round (after runs/c940/mend_reader5.py), from the third eye
read. Each edit must match once.
    python -I runs/c940/mend_reader5b.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "c925", "large_load_rows.py")
EDITS = [
    # "NextEra Energy Resources will have over 10.5 GW serving technology and data center customers" (eye3 K44): a
    # generation developer's capacity, whatever customers it serves
    (r'''    mw, where = words
    if where == "after":''',
     r'''    if re.search(r"NextEra Energy Resources(?:'s?)?\s+(?:\w+\s+){0,4}$", before):  # session 26008
        return False, "not load: a generation developer's capacity"
    mw, where = words
    if where == "after":'''),
    # "increasing the service provided from 225 MW to 350 MW" (eye3 D15): the figure a change rises to is load when the
    # words before the earlier value are
    (r'''        if not ok and why == "no load word beside the figure" and prev_taken:''',
     r'''        if not ok and why == "no load word beside the figure" and i > 0 and judged[i - 1][1] == "an earlier value the filing compares with" \
                and re.fullmatch(r"\s*to\s*(?:approximately |about |~)?", s[figs[i - 1].end():m.start()]):
            b0 = segments(s, figs, i - 1)[0]  # session 26008: the words before "from"
            ok2, _ = is_load(measure_words(b0, after), b0, after)
            if ok2:
                ok, why, words = True, "", ("(the figure it changes to) " + measure_words(b0, after)[0], "before")
        if not ok and why == "no load word beside the figure" and prev_taken:'''),
]
s = open(P, encoding="utf-8").read()
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit not applied: {n} matches for {old[:80]!r}")
    s = s.replace(old, new)
with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print(f"{len(EDITS)} edits applied")
