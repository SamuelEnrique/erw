"""Chain 910 (session 23075): SPP's 2024 wind curtailment, the daily table summed against the monthly table, and its top day (csv only)."""
import csv
import sys

IN = sys.argv[1]


def rows(name):
    with open(IN + "/" + name, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


daily = [r for r in rows("spp_curtailment_daily.csv")
         if r["entity"] == "spp:SPP" and r["variable"] == "curtailed_wind_mwh" and r["ts_utc"].startswith("2024")]
s = sum(float(r["value"]) for r in daily if r["value"].strip())
top = max(daily, key=lambda r: float(r["value"] or 0))
print("daily_rows_2024", len(daily), "sum_mwh", round(s, 1), "top", top["ts_utc"][:10], top["value"])
for v in ("curtailed_wind_redispatch_mwh", "curtailed_wind_manual_mwh", "curtailed_wind_economic_mwh"):
    part = [r for r in rows("spp_curtailment_daily.csv")
            if r["entity"] == "spp:SPP" and r["variable"] == v and r["ts_utc"][:10] == top["ts_utc"][:10]]
    print(" top day", v, [p["value"] for p in part])
m = rows("iso_curtailment_monthly.csv")
spp = [r for r in m if "spp" in r["entity"].lower() and r["ts_utc"].startswith("2024")]
print("monthly variables", sorted({r["variable"] for r in spp}))
w = [r for r in spp if "wind" in r["variable"]]
print("monthly wind 2024", round(sum(float(r["value"]) for r in w if r["value"].strip()), 1), "rows", len(w), sorted({r["variable"] for r in w}))
c = rows("caiso_curtailment_daily.csv")
cw = [r for r in c if r["variable"] == "curtailed_wind_mwh" and r["ts_utc"].startswith("2024")]
ct = max(cw, key=lambda r: float(r["value"] or 0))
print("caiso wind 2024 days", len(cw), "sum", round(sum(float(r["value"]) for r in cw if r["value"].strip()), 1), "top", ct["ts_utc"][:10], ct["value"])
