"""The utilities' own SEC filings on the Datacenters grid view, and "where can a gigawatt go" (session 30010, chain 970;
Samuel's ruling Q1 of 21 December 2026; the spec and the choice of lines are chain 980's, docs/state/c980/large_load/).

Energy Research Warehouse (ERW). Reads, on the data machine only, the table of figures US utilities state for large loads in
their filings with the Securities and Exchange Commission (warehouse/output/analysis_internal/large_load_utility_filings.csv)
and, beside it, the lines a person's reading chose (c980_large_load/lines_980.csv and parts_980.csv: one figure a company and
stage; a rule that took the newest or the largest was wrong in 53 of 102 places). Writes
  site/data/datacenter/utility_filings.json                          the lines the page draws, by grid, and the gigawatt list
  site/public/datacenter/erw_2026_utility_large_load_filings.csv     every figure row that is the company's own and of data centers
Stops, exit 1, when a line breaks a rule (below). No request. No figure is added to another.

    python warehouse/derived/utility_filings_view.py [--table T] [--lines DIR] [--site DIR]
Method: docs/methods/utility_large_load_filings.md"""

import argparse
import csv
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE = os.path.join(ROOT, "warehouse", "output", "analysis_internal", "large_load_utility_filings.csv")
VERDICTS = os.path.join(ROOT, "docs", "state", "c940", "settled_verdicts.csv")
STAGES = ["asked", "in study", "under agreement", "in service"]
GRID = {"ERCOT": "ercot", "CISO": "caiso", "PJM": "pjm", "MISO": "miso", "NYIS": "nyiso", "ISNE": "isone", "SPP": "spp", "SWPP": "spp"}
ORDER = ["ercot", "caiso", "spp", "miso", "pjm", "nyiso", "isone", "elsewhere", "across"]
UNSURE = {"northwestern": "Not sure: a development agreement is not an agreement for service. NorthWestern says it is still working on the agreements for service.",
          "nextera": "Not sure: the 16.5 GW looks like the power plants to be built, not the load.",
          "aes": "Not sure: the filing does not say whose load this supply is for."}
SOURCE = "U.S. Securities and Exchange Commission, EDGAR: the utilities' own filings"
RULE = "Never add two figures: one load can stand in two filings, two stages or two companies."
GIGAWATT = 1000
COLS = ["id", "company", "parent", "state", "grid", "stage", "mw", "filed", "form", "measure", "not_sure", "source_url"]


def rd(path):
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    at = next(k for k, line in enumerate(lines) if not line.startswith("#"))
    return list(csv.DictReader(lines[at:]))


def num(v):
    return int(float(v)) if float(v) == int(float(v)) else float(v)


def own(r):
    return r["x_whose"].startswith("the company's")


def not_dc(r):
    return r["x_load_kind"].startswith("not data centers")


def build(table, chosen, parts, verdicts):
    """(the page's document, the file's rows, what is wrong)."""
    fig = [r for r in table if r["mw"]]
    by = {r["event_id"]: r for r in fig}
    said = {r["event_id"]: r["verdict"] for r in verdicts}
    unsure = lambda r: UNSURE.get(r["x_slug"], "Not sure: two readers did not agree on what this figure counts.") if said.get(r["event_id"]) == "not sure" else None  # noqa: E731
    wrong, lines, seen = [], [], set()
    for c in chosen:
        r = by.get(c["event_id"])
        if not r:
            wrong.append(f"{c['company']}: no row {c['event_id']}")
            continue
        key, g = (c["grid"], c["company"], r["status"]), GRID.get(r["x_grid"])
        if key in seen:
            wrong.append(f"{key}: two figures for one stage")
        seen.add(key)
        if c["grid"] not in ORDER:
            wrong.append(f"{key}: no such grid")
        if r["status"] not in STAGES:
            wrong.append(f"{key}: the stage {r['status']}")
        if not own(r) or not_dc(r):
            wrong.append(f"{key}: another body's figure, or not of data centers")
        if c["grid"] in GRID.values() and g not in (c["grid"], None):
            wrong.append(f"{key}: the row's grid is {r['x_grid']}")
        if c["grid"] == "elsewhere" and g:
            wrong.append(f"{key}: the row names {g}")
        lines.append(dict(id=r["event_id"], grid=c["grid"], company=c["company"], state=r["x_state"] or None, stage=r["status"], mw=num(r["mw"]),
                          filed=r["event_date"], url=r["source_url"], says=c["says"], caution=c["caution"] or None, unsure=unsure(r), one=c["one_customer"] == "yes"))
    lines.sort(key=lambda x: (ORDER.index(x["grid"]) if x["grid"] in ORDER else 99, x["company"], STAGES.index(x["stage"]) if x["stage"] in STAGES else 9))
    part = []
    for c in parts:
        r = by.get(c["event_id"])
        if not r:
            wrong.append(f"{c['company']}: no row {c['event_id']} (parts)")
            continue
        part.append(dict(id=r["event_id"], grid=c["grid"], company=c["company"], state=r["x_state"] or None, stage=r["status"], mw=num(r["mw"]),
                         filed=r["event_date"], url=r["source_url"], says=c["says"], caution=None, unsure=unsure(r), one=True))
    big = lambda xs: [x["id"] for x in sorted(xs, key=lambda x: (-x["mw"], x["company"]))]  # noqa: E731
    signed = [x for x in lines if x["stage"] == "under agreement" and x["mw"] >= GIGAWATT]
    rows = [dict(id=r["event_id"], company=r["parties"], parent=r["x_parent"], state=r["x_state"], grid=r["x_grid"], stage=r["status"], mw=num(r["mw"]), filed=r["event_date"],
                 form=r["x_form"], measure=r["x_measure_words"], not_sure=unsure(r) or "", source_url=r["source_url"]) for r in fig if own(r) and not not_dc(r)]
    doc = dict(source=SOURCE, rule=RULE, filed_from=min(r["event_date"] for r in fig), filed_to=max(r["event_date"] for r in fig), threshold_mw=GIGAWATT,
               lines=lines, parts=part, one_customer=big([x for x in signed if x["one"]] + part), several=big([x for x in signed if not x["one"]]),
               not_signed=big([x for x in lines if x["one"] and x["stage"] == "asked" and x["mw"] >= GIGAWATT]),
               rows=len(rows), rows_not_sure=sum(1 for r in rows if r["not_sure"]), companies=len({x["company"] for x in lines}),
               none_named=len({r["x_parent"] for r in table if r["status"] == "none named"}))
    return doc, rows, wrong


def csv_text(doc, rows):
    b = io.StringIO()
    for line in ("Energy Research Warehouse (ERW): what US utilities say of large loads and data centers in their own SEC filings, one row a figure",
                 f"Source: {SOURCE}, https://www.sec.gov/edgar; each row's own document is source_url",
                 f"Filed {doc['filed_from']} to {doc['filed_to']}. {len(rows)} rows, {doc['rows_not_sure']} of them marked not sure",
                 RULE + " mw is megawatts as the filing gives them (GW times 1,000)",
                 "License: public (the SEC's website dissemination policy). Method: utility_large_load_filings"):
        b.write(f"# {line}\n")
    w = csv.DictWriter(b, COLS, lineterminator="\n")
    w.writeheader()
    w.writerows(sorted(rows, key=lambda r: (r["filed"], r["id"]), reverse=True))
    return b.getvalue()


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: the utilities' filings on the Datacenters grid view (session 30010)")
    ap.add_argument("--table", default=TABLE)
    ap.add_argument("--lines", help="the folder of lines_980.csv and parts_980.csv (default: c980_large_load beside the table)")
    ap.add_argument("--site", default=os.path.join(ROOT, "site"))
    a = ap.parse_args(argv)
    folder = a.lines or os.path.join(os.path.dirname(a.table), "c980_large_load")
    doc, rows, wrong = build(rd(a.table), rd(os.path.join(folder, "lines_980.csv")), rd(os.path.join(folder, "parts_980.csv")), rd(VERDICTS))
    if wrong:
        print("utility_filings_view REFUSED:\n  " + "\n  ".join(wrong), file=sys.stderr)
        return 1
    for rel, text in (("data/datacenter/utility_filings.json", json.dumps(doc, ensure_ascii=False, indent=0) + "\n"),
                      ("public/datacenter/erw_2026_utility_large_load_filings.csv", csv_text(doc, rows))):
        path = os.path.join(a.site, *rel.split("/"))
        with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(path + ".tmp", path)
    print(f"utility_filings_view: {len(doc['lines'])} lines of {doc['companies']} companies; {len(rows)} rows, {doc['rows_not_sure']} not sure; "
          f"one customer of a gigawatt or more, signed: {len(doc['one_customer'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
