"""Chain 910 (session 23142): one year's months of private data center construction (census_c30_construction_monthly), highest and lowest,
at the seasonally adjusted annual rate or the value put in place in the month; csv alone.

    <python> runs/c910/hand_142.py <census_c30_construction_monthly.csv> <year> <value_put_in_place|value_put_in_place_saar>
"""
import csv
import sys

path, year, var = sys.argv[1], sys.argv[2], sys.argv[3]
m = {}
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["entity"] == "census_c30:private:data_center" and r["variable"] == var and r["ts_utc"][:4] == year:
            m[r["ts_utc"][:7]] = float(r["value"])
hi = max(sorted(m), key=lambda k: m[k])
lo = min(sorted(m), key=lambda k: m[k])
print(year, var, "months", len(m), "highest", hi, m[hi], "lowest", lo, m[lo], "year sum", sum(m.values()))
