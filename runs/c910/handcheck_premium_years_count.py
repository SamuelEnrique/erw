"""Chain 910: the premium_years_count card's numbers by another route.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\handcheck_premium_years_count.py <card.json>

The csv module only, no pandas and no code shared with the module: the table's file is streamed, the January rows of
ercot:HB_BUSAVG are kept, a year is whole when its n_intervals is 96 a day, and the years the card names are counted
against the level it names.
"""
import csv
import json
import sys

PATH = r"C:\Users\lossa\Documents\erw\runs\c910\in\ercot_peak_premium_annual.csv"
with open(sys.argv[1], encoding="utf-8") as f:
    card = json.load(f)
n = card["numbers"]
prem, ints = {}, {}
with open(PATH, encoding="utf-8", newline="") as f:
    pos = f.tell()
    line = f.readline()
    while line.startswith("#"):
        pos = f.tell()
        line = f.readline()
    f.seek(pos)
    for r in csv.DictReader(f):
        if r["entity"] != "ercot:HB_BUSAVG" or r["ts_utc"][5:7] != "01":
            continue
        if r["variable"] == "peak_minus_midday_median":
            prem[int(r["ts_utc"][:4])] = float(r["value"])
        elif r["variable"] == "n_intervals":
            ints[int(r["ts_utc"][:4])] = int(float(r["value"]))
years = list(range(n["first_year"], n["last_year"] + 1))
whole = all(ints.get(y, 0) >= (366 if y % 4 == 0 else 365) * 96 for y in years)
vals = [prem[y] for y in years]
hit = [y for y in years if (prem[y] > n["level_usd_mwh"] if n["way"] == "above" else prem[y] < n["level_usd_mwh"])]
print("card:", card["question"])
print("years", years, "| every 15-minute interval held:", whole)
print("premiums by hand:", {y: prem[y] for y in years})
ok = whole
for label, mine, theirs in (("years", len(years), n["years"]), ("years_counted", len(hit), n["years_counted"]), ("highest_usd_mwh", max(vals), n["highest_usd_mwh"]),
                            ("lowest_usd_mwh", min(vals), n["lowest_usd_mwh"]), ("latest_usd_mwh", vals[-1], n["latest_usd_mwh"])):
    same = abs(float(mine) - float(theirs)) < 1e-9
    ok = ok and same
    print(f"{label}: by hand {mine} | card {theirs} | {'MATCH' if same else 'DIFFER'}")
print("years counted by hand:", hit)
print("the year after the last, is it whole (it must not be, or the card is not the latest):", n["last_year"] + 1, ints.get(n["last_year"] + 1))
print("ALL MATCH" if ok else "NOT ALL MATCH")
sys.exit(0 if ok else 1)
