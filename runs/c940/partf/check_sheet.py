"""Chain 940, Part F (session 26013): large_load_utility_filings against what the ERW already holds. No request; no
quoted text in the sheet (facts with a link); never a sum across utilities, stages or filings (Samuel's ruling of 14
October).

For each utility the rows name and each stage, the one figure set beside the ERW is the largest single figure of the
latest filing that states that stage for that utility (the company's own statement of data-center or large load, not
"not data centers"). Each such figure is set beside:

  1. EIA-861 (eia861_utility_sales as chain 925's operating_companies.csv holds it: the company's 2025 Bundled and
     Delivery total sales, MWh). The check is a yes or no: is the filed MW, run every hour of a year (MW x 8,760 h),
     more than the company's 2025 retail sales? A figure in service should not be (agrees when no); a figure asked or
     in study may be (stated, not judged). A parent's figure is not set beside any one company, and the companies'
     sales are never added.
  2. ERCOT (ercot_large_load_status and chain 900's internal overview): for a figure in ERCOT, ERCOT's load approved to
     energize as of the latest ERCOT document on or before the filing's date. A figure in service of one utility above
     ERCOT's figure for all of ERCOT disagrees; at or below agrees. Other stages: ERCOT holds no figure of that stage.
  3. Oncor's LC&I queue (chain 900's internal oncor_lci_queue, from the same releases): for an Oncor figure asked,
     the queue's data-center GW of the same filing. The same figure agrees (two readers of one release); another
     disagrees, and the row says which.
  4. The datacenter tracker (datacenter_facilities): the facilities it holds in the row's state, and how many name
     the utility. A filing that names data-center load in a state where the tracker holds no facility is listed as
     "the tracker holds none in the state".

    python -I runs/c940/partf/check_sheet.py TABLE.csv OUT.csv [ERW_ROOT]
"""
import csv
import os
import re
import sys
from collections import Counter

csv.field_size_limit(10 ** 8)
STAGES = ("asked", "in study", "under agreement", "in service", "not stated")


def read(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))] if os.path.exists(p) else []


def norm(s):
    s = re.sub(r"\b(co|corp|inc|llc|company|the|of|&|and)\b", " ", s.lower().replace(".", ""))
    return re.sub(r"\s+", " ", s).strip()


def main():
    table, out = sys.argv[1], sys.argv[2]
    erw = sys.argv[3] if len(sys.argv) > 3 else "C:/Users/Shared/Documents/erw"
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", "..", ".."))
    rows = [r for r in read(table) if r["status"] in STAGES and r["mw"] and r["x_whose"].startswith("the company's")
            and not r["x_load_kind"].startswith("not data centers")]
    pick = {}
    for r in rows:
        k = (r["parties"], r["status"])
        cur = pick.get(k)
        if cur is None or (r["event_date"], float(r["mw"])) > (cur["event_date"], float(cur["mw"])):
            pick[k] = r
    ops = {norm(o["eia_name"]): o for o in read(os.path.join(root, "docs", "state", "c925", "operating_companies.csv"))}
    ercot = sorted([r for r in read(os.path.join(erw, "warehouse", "output", "ercot_large_load_status.csv"))
                    + read(os.path.join(erw, "warehouse", "output", "analysis_internal", "ercot_large_load_overview.csv"))
                    if r["variable"] == "approved_to_energize_mw"], key=lambda r: r["ts_utc"])
    oncor = read(os.path.join(erw, "warehouse", "output", "analysis_internal", "oncor_lci_queue.csv"))
    fac = read(os.path.join(erw, "warehouse", "output", "datacenter_facilities.csv"))
    sheet = []

    def add(r, check, erw_table, erw_fig, erw_date, erw_link, result, note=""):
        sheet.append(dict(utility=r["parties"], parent=r["x_parent"], state=r["x_state"], grid=r["x_grid"], stage=r["status"],
                          filed_mw=r["mw"], filed=r["event_date"], form=r["x_form"], filing=r["source_url"], event_id=r["event_id"],
                          check=check, erw_table=erw_table, erw_figure=erw_fig, erw_as_of=erw_date, erw_link=erw_link,
                          result=result, note=note))

    for (utility, stage), r in sorted(pick.items(), key=lambda kv: (kv[0][0], STAGES.index(kv[0][1]))):
        mw = float(r["mw"])
        # 1. EIA-861
        o = ops.get(norm(utility))
        if r["x_utility_basis"].startswith("the parent") or o is None:
            add(r, "EIA-861 2025 retail sales", "eia861_utility_sales", "", "", "",
                "not set beside", "a parent's figure: EIA-861 counts each operating company apart, never added" if r["x_utility_basis"].startswith("the parent")
                else "the company reports no retail sales to EIA-861 (a wires company) or is not on chain 925's list")
        else:
            over = mw * 8760 > float(o["mwh"])
            add(r, "EIA-861 2025 retail sales: filed MW x 8,760 h above them?", "eia861_utility_sales", o["mwh"] + " MWh", "2025",
                "https://www.eia.gov/electricity/data/eia861/", ("disagrees" if over else "agrees") if stage == "in service" else ("yes" if over else "no"),
                f"EIA-861 utility {o['eia_utility_number']}, {o['eia_name']}" + ("" if stage == "in service" else "; a stage not yet served: stated, not judged"))
        # 2. ERCOT
        if r["x_grid"] == "ERCOT":
            before = [e for e in ercot if e["ts_utc"][:10] <= r["event_date"]]
            if stage != "in service":
                add(r, "ERCOT large load", "ercot_large_load_status", "", "", "", "no like figure", "ERCOT holds no figure of this stage (approved to energize and observed peaks only)")
            elif not before:
                add(r, "ERCOT approved to energize", "ercot_large_load_status", "", "", "", "no like figure", "no ERCOT document on or before the filing")
            else:
                e = before[-1]
                add(r, "ERCOT approved to energize, all of ERCOT, on or before the filing", "ercot_large_load_status", e["value"] + " MW", e["ts_utc"][:10],
                    e["source_url"], "agrees" if mw <= float(e["value"]) else "disagrees",
                    "one utility's figure at or below all of ERCOT's" if mw <= float(e["value"]) else
                    "one utility's figure above all of ERCOT's: ERCOT counts load approved through its large-load process; the row's measure words say what the filing's figure counts")
        # 3. Oncor's LC&I queue
        if utility.startswith("Oncor") and stage == "asked":
            acc = r["x_accession"].replace("-", "")
            same = [q for q in oncor if q["variable"] == "data_center_gw_in_queue" and acc and acc in q["source_url"].replace("-", "")]
            if not same:
                add(r, "Oncor LC&I queue, the same filing", "oncor_lci_queue (internal)", "", "", "", "no like figure", "chain 900's table holds no figure of this filing")
            else:
                q = same[0]
                gw = float(q["value"]) * 1000
                add(r, "Oncor LC&I queue, data-center GW of the same filing", "oncor_lci_queue (internal)", q["value"] + " GW", q["ts_utc"][:10], q["source_url"],
                    "agrees" if abs(gw - mw) < 0.5 else "disagrees", "" if abs(gw - mw) < 0.5 else "another figure of the same release: the row's measure words say which")
        # 4. the tracker
        if r["x_state"]:
            inst = [f for f in fac if f["state"] == r["x_state"]]
            named = [f for f in inst if f["utility"] and (norm(f["utility"]) in norm(utility) or norm(f["utility"]) in norm(r["x_parent"]))]
            add(r, "datacenter tracker, facilities in the state", "datacenter_facilities", f"{len(inst)} facilities; {len(named)} name the utility", "",
                "", "agrees" if inst else "the tracker holds none in the state",
                "a filing names load in a state where the tracker holds facilities" if inst else "")
        else:
            add(r, "datacenter tracker, facilities in the state", "datacenter_facilities", "", "", "", "not set beside", "the row names no state")
    with open(out, "w", newline="", encoding="utf-8") as f:
        f.write(f"# Chain 940, Part F: large_load_utility_filings ({os.path.basename(os.path.dirname(table))}) beside EIA-861, ERCOT, Oncor's LC&I queue and the datacenter tracker. "
                "One figure a utility and stage (the latest filing's largest single figure), never a sum. Facts with a link; no quoted text. Built by runs/c940/partf/check_sheet.py; no request.\n")
        w = csv.DictWriter(f, fieldnames=list(sheet[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(sheet)
    print(f"{len(pick)} utility-stage figures, {len(sheet)} checks")
    for c, n in sorted(Counter((x["check"].split(",")[0].split(":")[0], x["result"]) for x in sheet).items()):
        print(f"  {c[0]:<45} {c[1]:<40} {n}")


if __name__ == "__main__":
    main()
