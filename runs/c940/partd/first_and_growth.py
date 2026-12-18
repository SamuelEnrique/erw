"""Chain 940, Part D (session 26018): back in time. From the table (filings of 2022 to 2026 once Part D's fetch is in the
extract) and the extract's manifest, for each parent:

  first_named: the first filing in which a sentence names data centers or large load (the manifest's n_named), with
               its address;
  first_figure: the first row of the table (the company's own statement, data-center or large load, a stage of the
               five or not stated), with its figure, stage and address;
and, quarter by quarter (the quarter the filing was filed in), the largest single figure of each stage, with its
address. Never a sum: one filing's one figure stands for its quarter and stage (Samuel's ruling of 14 October).

Writes OUT_DIR/part_d_first.csv and OUT_DIR/part_d_by_quarter.csv. No request.
    python -I runs/c940/partd/first_and_growth.py TABLE_DIR OUT_DIR
"""
import csv
import os
import sys

csv.field_size_limit(10 ** 8)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
STAGES = ("asked", "in study", "under agreement", "in service", "not stated")


def rd(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]


def quarter(d):
    return f"{d[:4]}Q{(int(d[5:7]) - 1) // 3 + 1}"


def main():
    tdir, odir = sys.argv[1], sys.argv[2]
    rows = [r for r in rd(os.path.join(tdir, "large_load_utility_filings.csv"))
            if r["status"] in STAGES and r["mw"] and r["x_whose"].startswith("the company's") and not r["x_load_kind"].startswith("not data centers")]
    man = [m for m in rd(os.path.join(ROOT, "runs", "c925", "extract", "manifest.csv")) if m["status"] == "200" and m["kind"] != "index"]
    parents = {u["slug"]: u["parent"] for u in rd(os.path.join(ROOT, "docs", "state", "c925", "utility_list.csv"))}
    first = []
    for slug, parent in parents.items():
        mm = sorted((m for m in man if m["slug"] == slug), key=lambda m: m["filed"])
        named = next((m for m in mm if int(m["n_named"] or 0) > 0), None)
        rr = sorted((r for r in rows if r["x_slug"] == slug), key=lambda r: (r["event_date"], -float(r["mw"])))
        f = rr[0] if rr else None
        first.append(dict(slug=slug, parent=parent, documents_read=len(mm), earliest_document=mm[0]["filed"] if mm else "",
                          first_named_filed=named["filed"] if named else "", first_named_form=named["form"] if named else "",
                          first_named_link=named["doc_url"] if named else "",
                          first_figure_filed=f["event_date"] if f else "", first_figure_mw=f["mw"] if f else "", first_figure_stage=f["status"] if f else "",
                          first_figure_company=f["parties"] if f else "", first_figure_form=f["x_form"] if f else "", first_figure_link=f["source_url"] if f else "",
                          rows=len(rr)))
    byq = {}
    for r in rows:
        k = (r["x_slug"], quarter(r["event_date"]), r["status"])
        if k not in byq or float(r["mw"]) > float(byq[k]["mw"]):
            byq[k] = r
    quarters = [dict(slug=k[0], parent=parents.get(k[0], ""), quarter=k[1], stage=k[2], largest_single_mw=r["mw"], company=r["parties"],
                     filed=r["event_date"], form=r["x_form"], link=r["source_url"], measure_words=r["x_measure_words"][:80])
                for k, r in sorted(byq.items(), key=lambda kv: (kv[0][0], kv[0][1], STAGES.index(kv[0][2])))]
    os.makedirs(odir, exist_ok=True)
    for name, data, note in (("part_d_first.csv", first, "each parent's first filing naming data centers or large load, and its first figure"),
                             ("part_d_by_quarter.csv", quarters, "the largest single figure of each stage in each quarter's filings (by date filed), never a sum")):
        with open(os.path.join(odir, name), "w", newline="", encoding="utf-8") as fh:
            fh.write(f"# Chain 940, Part D: {note}; from {os.path.relpath(tdir, ROOT)} and runs/c925/extract/manifest.csv (filings of 2022 to 2026). Built by runs/c940/partd/first_and_growth.py; no request. Internal.\n")
            w = csv.DictWriter(fh, fieldnames=list(data[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(data)
    yrs = {}
    for x in first:
        if x["first_named_filed"]:
            yrs.setdefault(x["first_named_filed"][:4], 0)
            yrs[x["first_named_filed"][:4]] += 1
    fy = {}
    for x in first:
        if x["first_figure_filed"]:
            fy[x["first_figure_filed"][:4]] = fy.get(x["first_figure_filed"][:4], 0) + 1
    print(f"{len(first)} parents; first named by year {dict(sorted(yrs.items()))}; first figure by year {dict(sorted(fy.items()))}; {len(quarters)} quarter-stage figures")


if __name__ == "__main__":
    main()
