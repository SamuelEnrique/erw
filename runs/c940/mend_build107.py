"""Mend 107 (session 26023, eye read 54 K17). Mend 102 joins a figure's copy with no state to the same figure given one
state in the same document, but only when their date words are equal. Black Hills's release of 4 February 2026 gives
"pipeline of more than 3 GW, including 600 MW in five-year plan" (no state, no date) and "Our pipeline exceeds 3 GW, with
600 MW in our five-year plan by 2030 ... in Wyoming" (WY, "by 2030"): one figure, two rows. The date words now agree
when they are equal or one copy's are empty, as in mend 103. 4 groups: Black Hills's 600 MW, NorthWestern's 500 MW for
Quantica, and WEC's 3.2 GW in two decks, whose kept copy ("Includes Microsoft/SE WI 3,200 MW", WI) has no date words, so
the other copy's "Through 2031" is not in the table for them."""
import sys

P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
EDITS = [
    ('''    def base(x):
        return (x["source_url"], x["mw"], x["status"], x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])

    stated = collections.defaultdict(lambda: collections.defaultdict(set))  # mend 102: the states each figure is given
    for x in rows:
        if x.get("x_state", "") and x["status"] != "none named" and x["mw"]:
            stated[base(x)][x["x_state"]].add(first_label(x))
''',
     '''    def base(x):
        return (x["source_url"], x["mw"], x["status"], x.get("x_period", ""), x.get("x_reader", "")[:40])

    stated = collections.defaultdict(lambda: collections.defaultdict(list))  # mend 102: the states each figure is given
    for x in rows:
        if x.get("x_state", "") and x["status"] != "none named" and x["mw"]:
            stated[base(x)][x["x_state"]].append((x.get("x_service_date_words", ""), first_label(x)))

    def stated_labels(x):  # mend 107: date words agree when equal or one copy's are empty
        d = x.get("x_service_date_words", "")
        st = {k: {lab for dw, lab in v if not d or not dw or dw == d} for k, v in stated.get(base(x), {}).items()}
        st = {k: v for k, v in st.items() if v}
        return set().union(*st.values()) if len(st) == 1 else None
'''),
    ('''        if not x.get("x_state", "") and len(stated.get(base(x), {})) == 1:  # mend 102: the copy that names no state
            labs = set().union(*stated[base(x)].values()) | (labs or set())
''',
     '''        sl = stated_labels(x) if not x.get("x_state", "") else None
        if sl is not None:  # mend 102: the copy that names no state
            labs = sl | (labs or set())
'''),
]
s = open(P, encoding="utf-8").read()
for a, b in EDITS:
    if s.count(a) != 1:
        sys.exit(f"edit does not match once: {a[:60]!r}")
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 107 applied")
