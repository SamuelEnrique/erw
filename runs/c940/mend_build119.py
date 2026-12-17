"""Chain 940 (session 26023), mend 119 (eye read 64): PG&E's slides are chain 900's table's, but a figure of a deck that
table reads which the table does not give (no stage nor total of that deck has its value) and which does not continue
the figure before it is the generic reader's row: "Energized first 40 MW data center" (12 February 2026), "Evaluating
10+ GWs of pre-application interest" (23 April 2026), "Large load beyond initial 1.8 GWs" (22 October 2026)."""
P = "C:/Users/Shared/Documents/erw-c940/runs/c925/build_table.py"
s = open(P, encoding="utf-8").read()
EDITS = [("""def nwe_rows(par, ops, ul):""", '''def pge900_of(path):
    """session 26023 (mend 119): each deck chain 900's PG&E table reads, with every value it gives, totals too."""
    out = {}
    if os.path.exists(path):
        for r in read_csv(path):
            out.setdefault(r["source_url"], set()).add(float(str(r["mw"]).replace(",", "")))
    return out


def pge_generic_kept(x, pge900):
    """session 26023 (mend 119): a generic row from a PG&E deck that chain 900's table reads is kept when that table
    gives no value equal to it in that deck and it does not continue the figure before it (the pipeline table's
    columns); the slide's other words are then the generic reader's ("Energized first 40 MW data center")."""
    return (x["source_url"] in pge900 and bool(x["mw"]) and float(x["mw"]) not in pge900[x["source_url"]]
            and not x["x_measure_words"].startswith("(continues the figure before it)"))


def nwe_rows(par, ops, ul):'''),
("""    taken900 = bespoke_mw()  # session 26003: (url, MW) of each figure chain 900's deck readers took
""", """    taken900 = bespoke_mw()  # session 26003: (url, MW) of each figure chain 900's deck readers took
    pge900 = pge900_of(pge_path)  # session 26023 (mend 119)
"""), ("""        if x["x_slug"] == "pge" and os.path.exists(pge_path) and re.search(r"presentation", x["source_url"], re.I):
            continue  # PG&E's slides are chain 900's table's
""", """        if x["x_slug"] == "pge" and os.path.exists(pge_path) and re.search(r"presentation", x["source_url"], re.I):
            if not pge_generic_kept(x, pge900):
                continue  # PG&E's slides are chain 900's table's
            note_900 = " (a figure of a PG&E deck that chain 900's table does not give)"  # mend 119
""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("mend 119 written")
