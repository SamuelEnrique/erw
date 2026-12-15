"""Chain 910 (session 23059): the year-against-year figures counted with the csv module alone. CAISO's days of 2024 and 2025 with more
than 10,000 MWh of wind and solar curtailed (caiso_curtailment_daily), and SPP's wind curtailed in 2024 and 2025 (iso_curtailment_monthly,
entity as the yearly answer reads it). Usage: years_59_handcheck.py <tables folder>"""
import csv
import os
import sys

folder = sys.argv[1]
day = {}
with open(os.path.join(folder, "caiso_curtailment_daily.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] in ("curtailed_solar_mwh", "curtailed_wind_mwh"):
            day.setdefault(r["ts_utc"][:10], {})[r["variable"]] = float(r["value"])
for y in ("2024", "2025"):
    whole = {d: v for d, v in day.items() if d.startswith(y) and len(v) == 2}
    print(f"CAISO {y}: days held with both fuels {len(whole)}; above 10,000 MWh {sum(1 for v in whole.values() if sum(v.values()) > 10000)}")
spp = {}
with open(os.path.join(folder, "iso_curtailment_monthly.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(line for line in f if not line.startswith("#")):
        if r["variable"] == "curtailed_wind_mwh" and "spp" in r["entity"].lower():
            spp.setdefault((r["entity"], r["ts_utc"][:4]), []).append(float(r["value"]))
for (e, y), v in sorted(spp.items()):
    if y in ("2023", "2024", "2025"):
        print(f"{e} {y}: months {len(v)}, wind MWh {sum(v):,.3f}")
