"""Chain 940 (session 26005): Part A's third round. In large_load_rows.py: a tariff's or rate's own threshold in brackets
("a separate large load rate (30 MW+)"), and FirstEnergy's "contracted + pipeline" totals in its statements. In
build_table.py: a figure a document repeats (the same MW, stage, state and date words, by the same reader) is one row;
the repeats go to not_taken.csv. Each must be found exactly once. Run once.
"""
import os, sys
C925 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925")
PLAN = {
    "large_load_rows.py": [
        ('THRESH_PAREN = re.compile(r"(?:customers?|loads?|stud(?:y|ies)|facilit\\w+|users?)\\s*\\(',
         'THRESH_PAREN = re.compile(r"(?:customers?|loads?|stud(?:y|ies)|facilit\\w+|users?|rates?|tariffs?|class)\\s*\\('),
        ('    if re.search(r"\\btotal\\b[^.]{0,40}\\+[^.]{0,60}$", before, re.I):',
         '    if re.search(r"\\bcontracted\\s*(?:\\+|and|&)\\s*pipeline\\b[^.;]{0,60}$", before, re.I):  # session 26005: FirstEnergy\n'
         '        return False, "a total of two stages (the filing\'s)"  # "WV data center demand (contracted + pipeline) increased to 4.3 GW"\n'
         '    if re.search(r"\\btotal\\b[^.]{0,40}\\+[^.]{0,60}$", before, re.I):'),
    ],
    "build_table.py": [
        ('    # a "none named" row stands only where no reader found a row for the parent\n',
         '    # session 26005: a figure a document repeats (same MW, stage, state, date words and reader) is one row\n'
         '    seen_fig, kept = set(), []\n'
         '    for x in rows:\n'
         '        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_reader", "")[:40])\n'
         '        if x["status"] != "none named" and x["mw"] and k in seen_fig:\n'
         '            skipped.append(dict(slug=x["x_slug"], filed=x["event_date"], doc_url=x["source_url"],\n'
         '                                figure=f"{x[\'x_value_as_written\']} {x[\'x_unit_as_written\']}", why="a repeat of the same figure in the same document"))\n'
         '            continue\n'
         '        seen_fig.add(k)\n'
         '        kept.append(x)\n'
         '    rows = kept\n'
         '    # a "none named" row stands only where no reader found a row for the parent\n'),
    ],
}
for fn, edits in PLAN.items():
    p = os.path.join(C925, fn)
    src = open(p, encoding="utf-8").read()
    for old, new in edits:
        n = src.count(old)
        if n != 1:
            sys.exit(f"{fn}: found {n} times, nothing written: {old[:80]}")
        src = src.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(src)
    print(f"{len(edits)} mends written to {fn}")
