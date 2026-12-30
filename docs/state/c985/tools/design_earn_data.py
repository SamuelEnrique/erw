"""Energy Research Warehouse (ERW), chain 985 (sessions 33006 and 33007): the figures of the Batteries and Generators directions.

    python docs/state/c985/tools/design_earn_data.py <folder of the pages' own months.csv files>

Reads the CSV that each page offers for download (/cost-of-power/battery/months.csv and /cost-of-power/seller/months.csv), saved
as bat_grid_<grid>_dur_<2|4|8>.csv and sel_iso_<grid>_asset_<solar|wind>.csv, and writes site/data/design985/earn.json. A month
the page does not count as held is not carried. The last twelve months, a year's total and the debt figures are worked out
here from those months by the pages' own rules (site/lib/battery/finance.ts, site/lib/merchant.ts) and printed, to be read
against the pages.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "site", "data", "design985", "earn.json"))
MW = 100
# capital cost and fixed O&M, USD per kW, debt share, rate, years: site/lib/batterystack.ts COSTS and DEBT; site/lib/merchant.ts DEFAULTS and DEBT
BAT = {2: (610, 11.2), 4: (1110, 22), 8: (2300, 92)}
GEN = {"solar": (1375, 12.5, 35), "wind": (2100, 32.25, 30)}


def debt(capex, share, rate, years):
    return capex * share * rate / (1 - (1 + rate) ** -years)


def rows(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        lines = f.read().splitlines()
    k = next(i for i, x in enumerate(lines) if not x.startswith("#"))
    return [r for r in csv.DictReader(lines[k:]) if r["held"] == "yes"], lines[0].lstrip("# ")


def main(folder):
    out = {"_about": "Written by docs/state/c985/tools/design_earn_data.py for the design directions of chain 985.", "battery": {}, "generator": {}}
    for g in ("ercot", "caiso"):
        for d in (2, 4, 8):
            r, head = rows(folder, f"bat_grid_{g}_dur_{d}.csv")
            capex, fom = BAT[d]
            ds = debt(capex, 0.2, 0.08, 20)
            m = [[x["month"], round(int(x["energy_usd"]) / MW / 1000, 4), round(int(x["ancillary_usd"]) / MW / 1000, 4)] for x in r]
            t = m[-12:]
            rev = sum(a + b for _, a, b in t)
            out["battery"][f"{g}_{d}"] = {"months": m, "capex": capex, "fom": fom, "debt": round(ds, 4)}
            print(g, d, "h", t[0][0], t[-1][0], "USD/kW", round(rev, 2), "ancillary", round(100 * sum(b for *_, b in t) / rev, 1), "cover", round((rev - fom) / ds, 2), "debt", round(ds, 2), "months", len(m), "from", m[0][0])
    for g in ("ercot", "caiso", "spp"):
        for a in ("solar", "wind"):
            r, head = rows(folder, f"sel_iso_{g}_asset_{a}.csv")
            capex, fom, life = GEN[a]
            ds = debt(capex, 0.6, 0.08, life)
            m = [[x["month"], int(x["revenue_usd"]), round(float(x["energy_mwh"]), 2), round(float(x["flat_usd_per_mwh"]), 4)] for x in r]
            t = m[-12:]
            rev, mwh, flat = sum(x[1] for x in t), sum(x[2] for x in t), sum(x[3] for x in t) / 12
            out["generator"][f"{g}_{a}"] = {"months": m, "capex": capex, "fom": fom, "debt": round(ds, 4), "at": head.split("priced at ")[-1]}
            print(g, a, t[0][0], t[-1][0], "USD/kW", round(rev / MW / 1000, 2), "capture", round(rev / mwh, 2), "flat(month mean)", round(flat, 2), "cover", round((rev / MW / 1000 - fom) / ds, 2), "needs", round((ds + fom) * MW * 1000 / mwh, 2), "months", len(m), "from", m[0][0])
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main(sys.argv[1])
