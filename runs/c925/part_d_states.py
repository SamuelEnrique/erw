"""Chain 925, Part D (session 24116), when the list of Part B ends: the five states whose state commission dockets are
read next, from large_load_utility_filings, and what the ERW already holds of each commission. No request.

"The five states with the most megawatts found" is read without a sum (Samuel's ruling of 14 October: no figure is
added to another, across utilities, stages or filings): each state is ranked by the largest single figure one filing
states for it, of the company's own statements (x_whose "the company's") of data-center load or large load (not
"not data centers"). Ties keep the order of the state code. The row that gives each state's figure is printed with
its address, so the choice can be checked.

For each state the sheet names the commission's docket source in warehouse/metadata/sources.csv, its license there,
the license record's verdict (warehouse/metadata/license_verdicts.csv) and whether the publisher is paused
(warehouse/metadata/paused_sources.csv; iso_prices.paused() refuses a paused one whatever the caller).
    python -I runs/c925/part_d_states.py [runs/c925/table/large_load_utility_filings.csv] [--out docs/state/c925/part_d_states.csv]
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
META = os.path.join(ROOT, "warehouse", "metadata")
COMMISSION = {"AZ": "Arizona Corporation Commission", "CA": "California Public Utilities Commission", "GA": "Georgia Public Service Commission",
              "IL": "Illinois Commerce Commission", "IN": "Indiana Utility Regulatory Commission", "OR": "Oregon Public Utility Commission",
              "PA": "Pennsylvania Public Utility Commission", "OH": "Public Utilities Commission of Ohio", "TX": "Public Utility Commission of Texas",
              "VA": "Virginia State Corporation Commission"}


def read(p):
    csv.field_size_limit(10 ** 8)
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))] if os.path.exists(p) else []


US = set("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK "
         "OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split())  # a state column holding anything else (a deck's "FE") is not ranked


def rank(rows):
    """{state: the row with the largest single mw}, ranked; never a sum."""
    best = {}
    for r in rows:
        if r.get("status") == "none named" or not r.get("mw") or r.get("x_state") not in US:
            continue
        if not r.get("x_whose", "the company's").startswith("the company's") or r.get("x_load_kind", "").startswith("not data centers"):
            continue
        v = float(r["mw"])
        if r["x_state"] not in best or v > float(best[r["x_state"]]["mw"]):
            best[r["x_state"]] = r
    return sorted(best.items(), key=lambda kv: (-float(kv[1]["mw"]), kv[0]))


def main():
    a = [x for x in sys.argv[1:]]
    out = a[a.index("--out") + 1] if "--out" in a else os.path.join(ROOT, "docs", "state", "c925", "part_d_states.csv")
    src = next((x for x in a if x.endswith(".csv") and x != out), os.path.join(HERE, "table", "large_load_utility_filings.csv"))
    rows = read(src)
    if not rows:
        raise SystemExit(f"{src}: no table; Part D waits for it")
    srcs = {r["publisher"]: r for r in read(os.path.join(META, "sources.csv")) if r["source"].endswith(":dockets")}
    verdicts = {r["key"]: r for r in read(os.path.join(META, "license_verdicts.csv"))}
    paused = read(os.path.join(META, "paused_sources.csv"))
    sheet = []
    for i, (st, r) in enumerate(rank(rows)[:5], 1):
        com = COMMISSION.get(st, "")
        s = srcs.get(com, {})
        v = verdicts.get(com, {})
        p = next((x for x in paused if com and com.split(" (")[0] in x["publisher"]), None)
        sheet.append(dict(rank=i, state=st, largest_single_mw=r["mw"], its_status=r["status"], its_utility=r["parties"], its_filed=r["event_date"],
                          its_address=r["source_url"], commission=com or "(no docket source held)", docket_source=s.get("source", ""),
                          source_license=s.get("license", ""), license_verdict=v.get("verdict", "(no verdict in the license record)"),
                          how_last_read=s.get("report", ""),
                          paused=("paused since " + p["paused_on"]) if p else "no"))
    with open(out, "w", newline="", encoding="utf-8") as f:
        f.write(f"# Chain 925, Part D: the five states read next, by the largest single figure one filing states for each (no sum), from {os.path.relpath(src, ROOT)}; "
                "with what warehouse/metadata holds of each commission. Built by runs/c925/part_d_states.py; no request.\n")
        w = csv.DictWriter(f, fieldnames=list(sheet[0].keys()) if sheet else ["rank"], lineterminator="\n")
        w.writeheader()
        w.writerows(sheet)
    for x in sheet:
        print(f"{x['rank']} {x['state']} {x['largest_single_mw']:>9} MW ({x['its_status']}, {x['its_utility']}, filed {x['its_filed']}) | "
              f"{x['commission']} | {x['docket_source'] or '-'} {x['source_license'] or '-'} | verdict {x['license_verdict']} | paused {x['paused']}")


if __name__ == "__main__":
    main()
