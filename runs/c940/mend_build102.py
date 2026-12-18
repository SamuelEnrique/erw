"""Mend 102 (session 26023, runs/c940/repeat_nostate100.out): a figure a document states twice, once where the state is
named and once where it is not (CenterPoint's "14 GWs" of 2030E load growth, Ameren Missouri's 2.8 GW), was two rows,
because the repeat rule's key holds the state. Now the copy with no state is a repeat when the same figure of the same
document (URL, MW, stage, date words, period, reader, and a table label that agrees) has exactly one state; with two
states named it stays."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
EDITS = [
    ('''    seen_fig, kept = {}, []
    for x in rows:
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        lab = re.search(r"\\(the label right before it: (\\w+)", x.get("x_load_kind", ""))
        first = lab.group(1).lower() if lab else ""
        labs = seen_fig.get(k)
        if x["status"] != "none named" and x["mw"] and labs is not None and (not first or "" in labs or first in labs):
''',
     '''    def first_label(x):
        lab = re.search(r"\\(the label right before it: (\\w+)", x.get("x_load_kind", ""))
        return lab.group(1).lower() if lab else ""

    def base(x):
        return (x["source_url"], x["mw"], x["status"], x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])

    stated = collections.defaultdict(lambda: collections.defaultdict(set))  # mend 102: the states each figure is given
    for x in rows:
        if x.get("x_state", "") and x["status"] != "none named" and x["mw"]:
            stated[base(x)][x["x_state"]].add(first_label(x))
    seen_fig, kept = {}, []
    for x in rows:
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        first = first_label(x)
        labs = seen_fig.get(k)
        if not x.get("x_state", "") and len(stated.get(base(x), {})) == 1:  # mend 102: the copy that names no state
            labs = set().union(*stated[base(x)].values()) | (labs or set())
        if x["status"] != "none named" and x["mw"] and labs is not None and (not first or "" in labs or first in labs):
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 102 applied")
