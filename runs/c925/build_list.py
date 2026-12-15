"""Chain 925, Part A (session 24102): the list of utility parents to read, written before any is read.

Every investor-owned operating company in EIA-861 (`eia861_utility_sales`, data year 2025, the newest the warehouse
holds; Redivis draft, read-only), its retail sales (total_sales, MWh, service types Bundled and Delivery: what it sold
or delivered to ultimate customers), its states and balancing authorities as EIA-861 prints them, and the parent whose
SEC filings are read for it (runs/c925/parents.csv; each CIK checked by data.sec.gov's name, runs/c925/check_ciks.out).
Parents are ranked by the sales of their operating companies together: a ranking for the order of reading only, not a
figure of the dataset. ERCOT's wires utilities (Oncor, CenterPoint Houston, AEP Texas, TNMP) report no retail sales
to EIA-861 (Texas's retail electric providers do), so their parents rank by their other operating companies only.
No request. Writes docs/state/c925/utility_list.csv and prints the list as markdown.
    python -I runs/c925/build_list.py
"""
import csv
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "docs", "state", "c925", "utility_list.csv")
OPS_OUT = os.path.join(ROOT, "docs", "state", "c925", "operating_companies.csv")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# What chain 900 read before this chain (docs/reviews/ercot-large-load-history-2026-12-14.md and runs/c900/sec_pipe/),
# in its words cut short. A parent not named here was not read by chain 900.
C900 = {
    "exelon": "earnings slides, all 12 decks Feb 2024 to Oct 2026 (exelon_pipeline.csv, 35 rows)",
    "firstenergy": "earnings decks, all 10 filed Feb 2024 to Oct 2026 (fe_pipeline.csv, 236 rows)",
    "northwestern": "earnings releases, all 12 Feb 2024 to Nov 2026, and the slides of 5 Nov 2026 (nwe_requests.csv, 21 rows)",
    "ppl": "earnings releases, all 12 Feb 2024 to Nov 2026 (pipeline stated in the last two)",
    "pinnacle": "earnings slides, 11 decks from Feb 2024 (committed load from Nov 2025)",
    "dominion": "earnings exhibits, 12 Feb 2024 to Oct 2026 (data centers in risk factors only)",
    "southern": "earnings exhibits, 12 from 2024 (none stated); newest release read again",
    "entergy": "earnings exhibits, 12 from 2024 (none stated)",
    "xcel": "earnings exhibits from 2024 (no exhibit the pattern finds); newest release read",
    "aep": "earnings exhibits, 12 from 2024 (two dated statements); 10-Qs of Jul and Oct 2026 (Batch Zero, Piketon)",
    "centerpoint": "10-Qs and 10-Ks, 12 since 2024 (Batch Zero only); releases of 2023 to 2026 (no queue figure)",
    "sempra": "Oncor's releases and 10-Q/10-K, 2022 to 2026 (LC&I queue, Batch Zero); Sempra's own filings not read",
    "pge": "earnings slides, about 11 decks Feb 2025 to Oct 2026 (pipeline by stage, 56 rows)",
    "txnm": "10-Qs of Jul and Oct 2026 (Batch Zero deposits); newest release",
    "dte": "newest earnings release only", "cms": "newest earnings release only", "wec": "newest earnings release only",
    "nisource": "newest earnings release only", "alliant": "newest earnings release only",
    "duke": "newest earnings release only", "nextera": "newest earnings release only",
    "ameren": "newest earnings release only", "evergy": "newest earnings release only",
    "brighthorizon": "newest earnings release only (as Black Hills)", "portland": "newest earnings release only",
    "idacorp": "newest earnings release; 10-Qs Jul to Nov 2026", "oge": "newest earnings release only",
    "avista": "10-Qs Jul to Nov 2026", "puget": "10-Qs Jul to Nov 2026", "ottertail": "10-Qs Jul to Nov 2026",
    "allete": "10-Qs from Jul 2026 (none filed)", "tep": "10-Qs Jul to Nov 2026", "epe": "10-Qs from Jul 2026 (none filed)",
}


def main():
    s = pd.read_csv(os.path.join(HERE, "cache", "eia861_utility_sales.next.csv"), dtype=str, keep_default_na=False)
    s = s[(s.variable == "total_sales") & (s.x_ownership == "Investor Owned") & (s.ts_utc == "2025-01-01T00:00:00Z")
          & s.x_service_type.isin(["Bundled", "Delivery"])].copy()
    s["mwh"] = s.value.astype(float)
    ops = s.groupby(["x_utility_number", "node"]).agg(
        mwh=("mwh", "sum"), states=("x_state", lambda x: ";".join(sorted(set(x)))),
        bas=("x_ba_code", lambda x: ";".join(sorted(set(v for v in x if v))))).reset_index()
    with open(OPS_OUT, "w", newline="", encoding="utf-8") as f:
        f.write("# Chain 925: each investor-owned operating company of EIA-861 (data year 2025, as held: eia861_utility_sales, Redivis draft), its states and balancing authorities as EIA-861 prints them, and its Bundled and Delivery total_sales (MWh). Read by runs/c925/large_load_rows.py for a row's state and grid.\n")
        o = ops.rename(columns={"x_utility_number": "eia_utility_number", "node": "eia_name", "bas": "balancing_authorities"})
        o["mwh"] = o.mwh.round(0).astype("int64")
        o.sort_values("mwh", ascending=False).to_csv(f, index=False, lineterminator="\n")
    par = pd.read_csv(os.path.join(HERE, "parents.csv"), dtype=str, keep_default_na=False, comment="#")
    m = ops.merge(par, left_on="x_utility_number", right_on="eia_utility_number", how="left")
    m["slug"] = m.slug.fillna("")
    m.loc[m.slug == "", "parent"] = m.loc[m.slug == "", "parent"].fillna("")
    known = m[m.slug != ""]
    w = known.groupby("slug").agg(parent=("parent", "first"), cik=("parent_cik", "first"), forms=("sec_forms", "first"),
                                   mwh=("mwh", "sum"), n_ops=("node", "size"),
                                   ops=("node", lambda x: "; ".join(x)),
                                   states=("states", lambda x: ";".join(sorted(set(";".join(x).split(";"))))),
                                   bas=("bas", lambda x: ";".join(sorted(set(v for v in ";".join(x).split(";") if v)))),
                                   note=("filer_cik_note", lambda x: " ".join(sorted(set(v for v in x if v))))).reset_index()
    w = w.sort_values("mwh", ascending=False).reset_index(drop=True)
    w["rank"] = w.index + 1
    w["chain900_read"] = w.slug.map(C900).fillna("")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        f.write("# Chain 925, Part A: investor-owned electric utility parents that file with the SEC, largest retail sales first (EIA-861, data year 2025, as the ERW holds it: eia861_utility_sales, Redivis draft, Bundled and Delivery total_sales, MWh). Written before any filing was read.\n")
        f.write("# retail_mwh_2025 is the sum of the parent's operating companies' sales: a ranking for the order of reading, not a figure of the dataset. Texas's wires utilities report no retail sales to EIA-861. Parent of each operating company: runs/c925/parents.csv (CIK checked against data.sec.gov's name).\n")
        cols = ["rank", "slug", "parent", "cik", "forms", "mwh", "n_ops", "states", "bas", "ops", "chain900_read", "note"]
        x = w[cols].rename(columns={"mwh": "retail_mwh_2025", "bas": "balancing_authorities", "ops": "operating_companies"})
        x["retail_mwh_2025"] = x.retail_mwh_2025.round(0).astype("int64")
        x.to_csv(f, index=False, lineterminator="\n")
    print("| # | Parent (SEC CIK) | Retail MWh 2025, its operating companies | States | Read by chain 900 |")
    print("|---:|---|---:|---|---|")
    for _, r in w.iterrows():
        cik = r.cik if r.cik else "CIK not known here"
        print(f"| {r['rank']} | {r.parent} ({cik}) | {r.mwh:,.0f} | {r.states} | {r.chain900_read or 'no'} |")
    none = m[m.slug == ""].sort_values("mwh", ascending=False)
    print(f"\nOperating companies with no SEC-filing parent known to the ERW: {len(none)} of {len(m)}, "
          f"{none.mwh.sum():,.0f} of {m.mwh.sum():,.0f} MWh.")
    for _, r in none.iterrows():
        print(f"- {r.node} ({r.states}): {r.mwh:,.0f} MWh" + (f"; {r.filer_cik_note}" if isinstance(r.filer_cik_note, str) and r.filer_cik_note else ""))
    print(f"\n{len(w)} parents written to {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
