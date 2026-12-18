"""Mend 103 (session 26023, runs/c940/same_fig_two_stages.out): a figure a document gives twice, once with its stage words
and once without (AEP's "contracted load growth through 2030 to 69 GW" and "Expands new load additions to 69 gigawatts";
DTE's Google 1 GW, "Executed agreement with Google" and "approved and in plan Google"), was two rows, one "not stated".
For the generic reader only, the copy with no stage is now a repeat when another copy of the same document (URL, MW,
period) gives the stage, and their states, date words and table labels agree (equal, or the copy's empty). Exelon's
reader keeps its two 9 GW figures ("future pipeline", "high probability load"), which are different figures."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
GEN = "runs/c925/large_load_rows.py"
EDITS = [
    ('''    seen_fig, kept = {}, []
    for x in rows:
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        first = first_label(x)
''',
     '''    staged = collections.defaultdict(list)  # mend 103: the generic reader's copies that give a stage
    for x in rows:
        if x.get("x_reader", "") == "''' + GEN + '''" and x["status"] not in ("none named", "not stated") and x["mw"]:
            staged[(x["source_url"], x["mw"], x.get("x_period", ""))].append(x)

    def staged_copy(x):
        if x.get("x_reader", "") != "''' + GEN + '''" or x["status"] != "not stated" or not x["mw"]:
            return False
        for y in staged.get((x["source_url"], x["mw"], x.get("x_period", "")), []):
            if all(not x.get(c, "") or x.get(c, "") == y.get(c, "") or not y.get(c, "") for c in ("x_state", "x_service_date_words")) \\
                    and (not first_label(x) or first_label(x) == first_label(y)):
                return True
        return False

    seen_fig, kept = {}, []
    for x in rows:
        if staged_copy(x):
            skipped.append(dict(slug=x["x_slug"], filed=x["event_date"], doc_url=x["source_url"],
                                figure=f"{x['x_value_as_written']} {x['x_unit_as_written']}",
                                why="a repeat of the same figure in the same document (another copy gives its stage)"))
            continue
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        first = first_label(x)
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 103 applied")
