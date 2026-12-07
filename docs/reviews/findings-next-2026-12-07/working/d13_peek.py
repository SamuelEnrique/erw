"""Part D, third run (chain 805): a look at the list's own columns for the new drafts and at the large tables.

Reads only. Prints: for each new draft the list's verdict, known, license, flags and notes; the distinct values of
the list's license column; then, for each table over 100 MB the new scripts read, its '#' lines, columns, rows and
the count of rows that pass the scripts' first filters (read in chunks, the columns needed only).

Run: python d13_peek.py > d13_peek.out 2>&1
"""
import csv
import os

import pandas as pd

ROOT = "C:/Users/Shared/Documents/erw-w2"
TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
PARTD = ROOT + "/runs/c805/partd"
LIST = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv"


def no_hash_lines(path):
    return [ln for ln in open(path, encoding="utf-8").read().splitlines() if not ln.startswith("#")]


def skip_of(path):
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return n


def main():
    R = list(csv.DictReader(no_hash_lines(LIST)))
    old = {r["slug"] for r in csv.DictReader(no_hash_lines(PARTD + "/d9_result.csv"))}
    lic = {}
    for r in R:
        lic[r["license"]] = lic.get(r["license"], 0) + 1
    print(f"license column over the {len(R)} rows: {lic}")
    for r in R:
        if r["slug"] not in old:
            print(f"{r['order']} {r['slug']}: in_forty {r['in_forty']!r}; verdict {r['verdict']!r}; known {r['known']!r}; license {r['license']!r}; years {r['years']}; "
                  f"one_observation_a_year {r['one_observation_a_year']!r}; gaps {r['gaps']!r}; flags {r['flags']!r}; notes {r['notes']!r}")
    big = {
        "eia930_ba_demand_hourly": (["entity", "variable", "x_region"], lambda d: (d["variable"] == "demand_mw") & (d["entity"].isin(["eia930:FPL", "eia930:SC", "eia930:GCPD", "eia930:SRP"]) | d["x_region"].isin(["FLA", "CAR"]))),
        "eia930_region_pair_hourly": (["entity"], lambda d: d["entity"].isin(["eia930:CAR-SE", "eia930:MIDW-SE", "eia930:CAN-MIDW"])),
    }
    for y in range(2019, 2027):
        big[f"eia930_subba_demand_hourly_{y}"] = (["entity", "variable"], lambda d: (d["variable"] == "demand_mw") & d["entity"].isin(["eia930_subba:PJM:DOM", "eia930_subba:ERCO:FWES", "eia930_subba:PJM:BC", "eia930_subba:PJM:CE"]))
    for t, (cols, flt) in big.items():
        p = f"{TABLES}/{t}.csv"
        if not os.path.exists(p):
            print(f"{t}: NOT on disk")
            continue
        skip = skip_of(p)
        allcols = list(pd.read_csv(p, skiprows=skip, nrows=0, dtype=str).columns)
        total, hit, ents = 0, 0, {}
        for ch in pd.read_csv(p, skiprows=skip, dtype=str, keep_default_na=False, usecols=cols, chunksize=500_000):
            total += len(ch)
            m = flt(ch)
            hit += int(m.sum())
            for k, v in ch.loc[m, "entity"].value_counts().items():
                ents[k] = ents.get(k, 0) + int(v)
        size = os.path.getsize(p)
        print(f"{t}: {size:,} bytes; {skip} '#' lines; {len(allcols)} columns {allcols}; rows {total:,}; bytes a row {size / max(total, 1):.0f}; "
              f"rows passing the scripts' first filters {hit:,} (about {hit * size / max(total, 1) / 1e6:.0f} MB with every column); entities passing: {len(ents)}")
        if len(ents) <= 6:
            print(f"    {ents}")


if __name__ == "__main__":
    main()
