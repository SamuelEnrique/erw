"""Mend 74 (session 26023, eye reads 28 K24, 31 K35, 33 K31): a chart whose values come first and its labels after,
in the same order. Oncor's "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW Studied Load Energized Studied Load Energized"
(5 November 2026) gives each value the label in its place: the same filing's text says 10 GW energized and 21 GW
studied. Only when the run of values and the run of stage labels are the same length, and the labels are Oncor's two
classes ("Studied Load", "Energized")."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [(
    '''    fb = fig_bullets(s)  # session 26009
    a0 = s.find(after, pos or 0) if after else -1
''',
    '''    pv = re.search(r"((?:\\d[\\d.,]*\\s*(?:GW|MW)s?\\s+)*)$", s[:pos]) if pos is not None else None  # session 26023 (mend 74): values, then their labels in order
    nx = re.match(r"\\d[\\d.,]*\\s*(?:GW|MW)s?((?:\\s+\\d[\\d.,]*\\s*(?:GW|MW)s?)*)\\s+((?:(?:Studied Load|Energized)\\b\\s*)+)", s[pos:]) if pos is not None else None
    if nx:
        k0 = len(re.findall(r"\\d[\\d.,]*\\s*(?:GW|MW)", pv.group(1))) if pv else 0
        labs = re.findall(r"Studied Load|Energized", nx.group(2))
        n = k0 + 1 + len(re.findall(r"\\d[\\d.,]*\\s*(?:GW|MW)", nx.group(1)))
        if n >= 2 and len(labs) == n:
            lab = labs[k0]
            return ("in study" if lab == "Studied Load" else "in service"), lab, "the chart's label in its place"
    lr = re.match(r"\\s*((?:(?:Studied Load|Energized)\\b\\s*){2,})", before)
    if lr and pos is not None and re.search(r"\\d[\\d.,]*\\s*(?:GW|MW)s?\\s*$", s[:pos - len(before)]):
        before = before[lr.end():]  # the labels of the values before them, used there: not this figure's
    fb = fig_bullets(s)  # session 26009
    a0 = s.find(after, pos or 0) if after else -1
'''),
    ('''    if inherit and inherit[0] != "not stated" and not (pos is not None''',
     '''    if inherit and inherit[0] != "not stated" and inherit[2] != "the chart's label in its place" and not (pos is not None'''),  # a chart label is its own value's only
    ('''    if hits:
        h = min(hits, key=lambda h: abs(h[0] - pos)) if pos is not None else min(hits)  # the nearest
        return h[1], h[2], "the sentence"
''',
     '''    used = [(vm.start(2), vm.end(2)) for vm in re.finditer(r"((?:\\d[\\d.,]*\\s*(?:GW|MW)s?\\s+){2,})((?:(?:Studied Load|Energized)\\b\\s*){2,})", s)
            if len(re.findall(r"\\d[\\d.,]*\\s*(?:GW|MW)", vm.group(1))) == len(re.findall(r"Studied Load|Energized", vm.group(2)))]
    hits = [h for h in hits if not any(u0 <= h[0] < u1 for u0, u1 in used)]  # mend 74: labels a chart's values have taken
    if hits:
        h = min(hits, key=lambda h: abs(h[0] - pos)) if pos is not None else min(hits)  # the nearest
        return h[1], h[2], "the sentence"
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 74 applied")
