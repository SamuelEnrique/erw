"""Mend 95 (session 26023, eye read 47, K43). STATES has no Washington (nor Alaska, which no extract names), so Avista's
"non-binding memorandum of understanding ... in the Company's Washington service territory" gave its 125 MW and 500 MW no
state. Washington is kept out of STATES, whose names every state regex reads, because the extracts use it mostly for other
things: Port Washington (Vantage's site in Wisconsin, 39 uses), Washington Parish (Louisiana, 6) and Washington, D.C.
A guarded pattern, WA_NAME, now counts as the state's name in the sentence's own states and in the text read before it
(mend 92)."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = [
    ('''# the names a filing uses for an operating company, beside EIA-861's (utility number -> words); written by hand
''',
     '''# session 26023 (mend 95): Washington the state, not Port Washington, Washington Parish or County, or Washington, D.C.
WA_NAME = re.compile(r"(?<!Port )(?<!George )(?<!Mount )\\bWashington\\b(?!\\s+(?:Parish|County|Post|Gas|Water|Street|Avenue)\\b|,?\\s*D\\.?\\s?C\\b)")
# the names a filing uses for an operating company, beside EIA-861's (utility number -> words); written by hand
'''),
    ('''Gas| Utilities| Edison)", s_st)]
    par = ul.get(slug, {})''',
     '''Gas| Utilities| Edison)", s_st)]
    sts += ["WA"] if WA_NAME.search(s_st) else []  # mend 95
    par = ul.get(slug, {})'''),
    ('''Gas| Utilities| Edison)", ctx)}
            cst |= {st for c, st in COMMISSION.items()''',
     '''Gas| Utilities| Edison)", ctx)}
            cst |= {"WA"} if WA_NAME.search(ctx) else set()  # mend 95
            cst |= {st for c, st in COMMISSION.items()'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 95 applied")
