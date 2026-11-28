"""Chain 760, five-tools data request 92: each making's error against the day-ahead price that came for 28 November 2026
(iso_dam_hub_prices as on the desktop now): the trial made at 14:00 UTC on the cut tables (runs/c760/t92/site) and the
ledger's 19:00 UTC making (runs/c760/trial63/ledger_aside/ledger_price.csv). Prints mean absolute errors by place.

    python runs/c760/trial92_error.py
"""
import csv
import json
import os

ROOT = r"C:\Users\Shared\Documents\erw"
HUB = {"region-cent": "spp:SPPNORTH_HUB", "ba-swpp": "spp:SPPNORTH_HUB", "region-cal": "caiso:TH_SP15_GEN-APND",
       "ba-ciso": "caiso:TH_SP15_GEN-APND"}


def rows(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))


came = {}
for r in rows(os.path.join(ROOT, "warehouse", "output", "iso_dam_hub_prices.csv")):
    if r["entity"] in HUB.values() and r["variable"] == "lmp_dam":
        came[(r["entity"], r["ts_utc"])] = float(r["value"])
ledger = {}
for r in rows(os.path.join(ROOT, "runs", "c760", "trial63", "ledger_aside", "ledger_price.csv")):
    if r["place"] in HUB and r["target_day"] == "2026-11-28" and r["erw"]:
        ledger[(r["place"], r["ts_utc"])] = float(r["erw"])
for place, hub in HUB.items():
    d = json.load(open(os.path.join(ROOT, "runs", "c760", "t92", "site", place + ".json"), encoding="utf-8"))
    s = d["series"]["price"]
    cols = s.get("tomorrow_columns") or []
    it, iv = cols.index("ts_utc"), cols.index("erw")
    trial = {row[it]: row[iv] for row in (s.get("tomorrow") or []) if row[iv] is not None}
    hours = [t for t in trial if (hub, t) in came and (place, t) in ledger]
    if not hours:
        print(f"{place}: no hour with the trial, the ledger and the price that came")
        continue
    e_t = sum(abs(trial[t] - came[(hub, t)]) for t in hours) / len(hours)
    e_l = sum(abs(ledger[(place, t)] - came[(hub, t)]) for t in hours) / len(hours)
    print(f"{place} ({hub}): {len(hours)} hours; mean absolute error, the 14:00 making on the cut tables {e_t:.2f} USD/MWh, "
          f"the ledger's 19:00 making {e_l:.2f} USD/MWh; the price that came averaged {sum(came[(hub, t)] for t in hours) / len(hours):.2f}")
