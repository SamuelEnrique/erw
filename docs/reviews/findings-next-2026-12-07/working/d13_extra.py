"""Part D, third run (chain 805): counts over d13_result.csv and four looks at tables, for the report.

Reads only; prints only. The looks (each on the disk table, the columns needed only):
  a. eia_meters_state_annual: the years held for the entities of the two AMI drafts (their sentences end in 2019);
  b. generation_mix_hourly_profile: the months held a year for iso:ercot and iso:caiso under the script's own
     filter (two drafts' 2025 rests on 11 months);
  c. grid_stress_yearly: the variables held for iso:ercot (one row a year: is there a count of hours?);
  d. eia930_ba_demand_hourly: the authorities EIA places in its Midwest region (names only, no figure).

Run: python d13_extra.py > d13_extra.out 2>&1
"""
import csv
import datetime
import os
import re
import sys

import pandas as pd

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d13_spec as S  # noqa: E402


def skip_of(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def head_of(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            out.append(line.strip())
    return out


def main():
    print(f"# d13_extra.py, {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    res = f"{S.PARTD}/d13_result.csv"
    R = list(csv.DictReader(S.no_hash_lines(res)))
    print(f"{res}: {len(R)} rows")
    for key in ("outcome", "on_disk", "expected_equal_6_decimals", "table_written_after_draft", "ran_on", "control", "newer_full_year", "full_years"):
        c = {}
        for r in R:
            c[r[key]] = c.get(r[key], 0) + 1
        print(f"{key}: {c}")
    nums = lambda L: ", ".join(r["order"] for r in L) or "none"  # noqa: E731
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    ch = [r for r in R if r["years_differ_from_draft_csv"] not in ("none", "not compared")]
    nonly = [r for r in R if r["same_figure_other_observations"] != "none"]
    print(f"table file written after the draft: {len(after)}: {nums(after)}")
    print(f"  a year differs: {len(ch)}: " + "; ".join(f"{r['order']}: {r['years_differ_from_draft_csv']}" for r in ch))
    print(f"  same figure, other observations: {len(nonly)}: " + "; ".join(f"{r['order']}: {r['same_figure_other_observations']}" for r in nonly))
    print(f"  neither: {nums([r for r in after if r not in ch and r not in nonly])}")
    print(f"  a year differs and the table file is older than the draft: {nums([r for r in ch + nonly if r not in after])}")
    tabs = sorted(set(t.strip() for r in R for t in r["tables"].split(";")))
    print(f"distinct tables: {len(tabs)}; on disk: {sum(os.path.exists(S.table_path(t)) for t in tabs)}; over 100 MB: {[t for t in tabs if os.path.getsize(S.table_path(t)) > S.BIG_BYTES]}")
    print(f"seconds summed {sum(float(r['seconds']) for r in R):.1f}")
    for r in R:
        if r["later_years_not_full"] != "none":
            print(f"later years not full, order {r['order']} ({r['slug']}): {r['later_years_not_full']}")
    # order 117's summer of 2026, from its out.txt (the year is not full by the draft's rule; its June to August hours are all held)
    for r in R:
        if r["slug"] == "pair-against-summer-rp-se-car":
            for ln in open(f"{S.WORK}/{r['order']}/out.txt", encoding="utf-8").read().splitlines():
                if ln.startswith("2025 ") or ln.startswith("2026 "):
                    print(f"order {r['order']} out.txt: {ln}")

    # a. the meter table
    p = S.table_path("eia_meters_state_annual")
    for h in head_of(p):
        if re.search(r"Rows|year|through|Source", h):
            print(f"eia_meters_state_annual header: {h[:300]}")
    d = pd.read_csv(p, skiprows=skip_of(p), dtype=str)
    d["year"] = d["ts_utc"].str[:4]
    print(f"eia_meters_state_annual: {len(d)} rows; years held over the whole table: {sorted(d['year'].unique())}; variables {sorted(d['variable'].unique())}")
    for st in ("IL", "US"):
        for kind in ("advanced_meter_infrastructure", "all_meters"):
            e = f"eia_meters:{st}:{kind}:TOT"
            x = d[(d["entity"] == e) & (d["variable"] == "meters")]
            print(f"  {e}: rows {len(x)}; years {sorted(x['year'].unique())}")
    kinds = sorted(set(e.split(":")[2] for e in d["entity"].unique() if e.count(":") >= 3))
    print(f"  the third part of the table's entities: {kinds}")

    # b. the generation mix profile: months a year under the script's filter
    p = S.table_path("generation_mix_hourly_profile")
    for h in head_of(p):
        if re.search(r"Rows|month|through", h):
            print(f"generation_mix_hourly_profile header: {h[:300]}")
    d = pd.read_csv(p, skiprows=skip_of(p), usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
    for ent in ("iso:ercot", "iso:caiso"):
        x = d[(d["entity"] == ent) & d["variable"].str.match(r"^avg_solar_mw_h1[1-5]$")].copy()
        x = x[pd.to_numeric(x["value"], errors="coerce").notna()]
        months = sorted(x["ts_utc"].str[:7].unique())
        by = {}
        for mth in months:
            by.setdefault(mth[:4], []).append(mth[5:7])
        allm = sorted(set(d.loc[d["entity"] == ent, "ts_utc"].str[:7].unique()))
        print(f"generation_mix_hourly_profile {ent}: months with a solar value from 11 to 15 h: " + "; ".join(f"{y}: {len(v)}" + (f" (missing {sorted(set(f'{k:02d}' for k in range(1, 13)) - set(v))})" if len(v) < 12 else "") for y, v in sorted(by.items())))
        print(f"    months the entity holds in any variable: first {allm[0]}, last {allm[-1]}, {len(allm)} in all; of 2025: {[mth for mth in allm if mth.startswith('2025')]}")

    # c. grid_stress_yearly
    p = S.table_path("grid_stress_yearly")
    for h in head_of(p):
        if re.search(r"Rows|hours|full", h):
            print(f"grid_stress_yearly header: {h[:300]}")
    d = pd.read_csv(p, skiprows=skip_of(p), usecols=["entity", "variable", "ts_utc", "value"], dtype=str)
    x = d[d["entity"] == "iso:ercot"]
    print(f"grid_stress_yearly iso:ercot: variables {sorted(x['variable'].unique())}")
    hv = [v for v in sorted(x["variable"].unique()) if re.search(r"hour|count|n_|cover", v)]
    for v in hv:
        print(f"    {v}: " + "; ".join(f"{a[:4]}: {b}" for a, b in sorted(zip(x.loc[x['variable'] == v, 'ts_utc'], x.loc[x['variable'] == v, 'value']))))

    # d. the authorities of EIA's Midwest region (names only)
    p = S.table_path("eia930_ba_demand_hourly")
    seen = set()
    for chk in pd.read_csv(p, skiprows=skip_of(p), usecols=["entity", "x_region"], dtype=str, keep_default_na=False, chunksize=500_000):
        seen |= set(chk.loc[chk["x_region"] == "MIDW", "entity"].unique())
    print(f"eia930_ba_demand_hourly: entities with x_region MIDW: {sorted(seen)}")
    size = sum(os.path.getsize(S.extract_path(t)) for t in S.EXTRACT if os.path.exists(S.extract_path(t)))
    print(f"extracts on disk now: {size:,} bytes")


if __name__ == "__main__":
    main()
