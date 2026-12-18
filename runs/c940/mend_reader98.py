"""Mend 98 (session 26023, after mend 97). Oncor's "Active Requests Load" table of 5 November 2025 gives "Oil + Gas 101 4 GW"
and "Other 27 4 GW": two rows of the table with the same value. The repeat rule (same document, MW, stage, state, date
words, period and reader: one row) left "Other"'s 4 GW out as a repeat of "Oil + Gas"'s.

Two changes. In that table, "Other" right before a count and a figure is the row's label, as "Oil + Gas" is (load_kind).
And two figures the repeat rule would join stay two when both take their kind from a table label right before them and
the labels' first words differ ("oil" and "other"). The same figure restated under a longer label ("Utility: 73 Requests
totaling 3 GW" and a chart's "Utility / Government 3 GW"), or once with a label and once without, is still one row: a
first draft that kept every label apart gave those restatements rows of their own."""
import sys

B = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
L = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
EDITS = {B: [
    ('''    seen_fig, kept = set(), []
    for x in rows:
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        if x["status"] != "none named" and x["mw"] and k in seen_fig:
''',
     '''    seen_fig, kept = {}, []
    for x in rows:
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        lab = re.search(r"\\(the label right before it: (\\w+)", x.get("x_load_kind", ""))  # session 26023 (mend 98): a table row's label
        first = lab.group(1).lower() if lab else ""
        labs = seen_fig.get(k)
        if x["status"] != "none named" and x["mw"] and labs is not None and (not first or "" in labs or first in labs):
'''),
    ('''        seen_fig.add(k)
        kept.append(x)''',
     '''        seen_fig.setdefault(k, set()).add(first)
        kept.append(x)'''),
], L: [
    ('''        lab = re.search(r"(" + NONDC.pattern + r"|utility\\s*(?:\\+|&|and)\\s*government)\\s+(?!(?:19|20)\\d\\d\\b)\\d{1,4}\\s+$", before[-34:], re.I)''',
     '''        lab = re.search(r"(" + NONDC.pattern + r"|utility\\s*(?:\\+|&|and)\\s*government|\\bOther)\\s+(?!(?:19|20)\\d\\d\\b)\\d{1,4}\\s+$", before[-34:], re.I)  # mend 98: "Other"'''),
]}
for P, edits in EDITS.items():
    s = open(P, encoding="utf-8").read()
    for a, b in edits:
        if s.count(a) != 1:
            sys.exit(f"{P}: edit does not match once: {a[:60]!r}")
        s = s.replace(a, b, 1)
    open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 98 applied")
