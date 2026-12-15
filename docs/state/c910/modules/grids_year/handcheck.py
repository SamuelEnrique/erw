"""Chain 910 (session 23061): each public grid's mean day-ahead price over 2025, counted with the csv module alone, over the hours all five
hubs hold. ERCOT: HB_HUBAVG (ercot_all_hub_prices_history, ercot_dam); CAISO: the plain mean of SP15 and NP15; SPP: of North and South
(iso_hub_prices_history, lmp_dam). Hours on the UTC clock. Only these five entities' rows are kept; no other publisher's row is read past its
entity. Usage: grids_61_handcheck.py <tables folder>"""
import csv
import os
import sys

folder = sys.argv[1]
HUBS = {"caiso:TH_SP15_GEN-APND": "CAISO", "caiso:TH_NP15_GEN-APND": "CAISO", "spp:SPPNORTH_HUB": "SPP", "spp:SPPSOUTH_HUB": "SPP",
        "ercot:HB_HUBAVG": "ERCOT"}


def rows(name):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if r["entity"] in HUBS and r["ts_utc"].startswith("2025") and r["ts_utc"].endswith(":00:00Z"):
                yield r


price = {}
for r in rows("iso_hub_prices_history.csv"):
    if r["variable"] == "lmp_dam":
        price.setdefault(r["entity"], {})[r["ts_utc"]] = float(r["value"])
for r in rows("ercot_all_hub_prices_history.csv"):
    if r["market"] == "ercot_dam":
        price.setdefault(r["entity"], {})[r["ts_utc"]] = float(r["value"])
common = set.intersection(*(set(v) for v in price.values()))
print(f"hubs {len(price)}; hours all hold {len(common)}")
for grid in ("CAISO", "ERCOT", "SPP"):
    hubs = [e for e, g in HUBS.items() if g == grid]
    means = [sum(price[e][t] for t in common) / len(common) for e in hubs]
    print(f"{grid}: mean USD per MWh {sum(means) / len(means):.4f} (hubs {', '.join(f'{e} {m:.4f}' for e, m in zip(hubs, means))})")
