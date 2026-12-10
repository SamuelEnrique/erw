"""Chain 840 (part D): a flat load's CO2 rate at EPA AVERT's marginal rate, month by month, for the large-load page.

Energy Research Warehouse (ERW). The large-load cost page (/cost-of-power) gives a load's carbon at the grid's monthly
average intensity, weighted by the load's energy in each month (site/app/cost-of-power/LoadAnswers.tsx, frozen until the
end of 20 December 2026). This writes the figure that goes beside it, for after the freeze: for each calendar month (UTC),
the mean marginal rate over the month's hours of a load that draws the same power in every hour, from the profile part A
uses (the mean of 2023's hours with the same month and local standard hour, warehouse/derived/battery_carbon_marginal.py
profile, EPA AVERT v4.3, epa_avert_marginal_co2_hourly).

    python warehouse/derived/load_carbon_marginal.py [--mer-dir <folder of epa_avert_marginal_co2_hourly.csv>]
        [--first 2024-01] [--last 2026-12] [--out site/data/load_carbon_marginal.json]

Only ERCOT (avert:texas) and CAISO (avert:california) are held: AVERT's hourly rate is derived for those two regions alone
(docs/methods/avert_marginal.md). No other grid is given a rate, and no rate is borrowed from a neighbour. A load that
does not draw the same power in every hour (a load that stops at peaks, or runs in curtailment hours) is not computed here:
its marginal rate depends on which hours it runs. No request; no model; nothing in warehouse/output is written.
"""

import argparse
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import battery_carbon_marginal as bcm  # noqa: E402
import iso_prices as ip  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "load_carbon_marginal.json")
GRIDS = {"ercot": "avert:texas", "caiso": "avert:california"}


def month_means(prof, entity, first, last):
    """{YYYY-MM: mean marginal kg CO2 per MWh over the month's UTC hours}, each hour's month and local standard hour
    looked up in the profile, so the hours a UTC month shares with its neighbour in local time are counted as they fall."""
    out = {}
    for p in pd.period_range(first, last, freq="M"):
        hours = pd.date_range(p.start_time.tz_localize("UTC"), (p + 1).start_time.tz_localize("UTC"), freq="h", inclusive="left")
        local = hours + pd.Timedelta(hours=bcm.STANDARD_UTC[entity])
        vals = np.array([prof[(m, h)] for m, h in zip(local.month, local.hour)], dtype=float)
        out[str(p)] = round(float(vals.mean()), 4)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: a flat load's marginal CO2 rate by month (EPA AVERT), for the large-load page")
    ap.add_argument("--mer-dir", default=ip.OUT_DIR)
    ap.add_argument("--first", default="2024-01")
    ap.add_argument("--last", default="2026-12")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args(argv)
    path = os.path.join(a.mer_dir, bcm.MER_TABLE + ".csv")
    if not os.path.exists(path):
        print(f"load_carbon_marginal SKIPPED: {bcm.MER_TABLE} is not in {a.mer_dir}")
        return 0
    got = bcm.bc.ex.header_value(path, "Retrieved: ").split(" (UTC)")[0] or "not stated"
    grids = {}
    for g, entity in GRIDS.items():
        prof, lo, hi = bcm.profile(a.mer_dir, entity)
        grids[g] = dict(entity=entity, standard_utc=bcm.STANDARD_UTC[entity], hours_a_cell=[lo, hi], months=month_means(prof, entity, a.first, a.last),
                        cells_mean=round(float(np.mean(list(prof.values()))), 4))
    doc = dict(
        what=("ERW: the CO2 rate of a load that draws the same power in every hour, at EPA AVERT's marginal rate for the hour's month and local "
              "standard hour (the mean of 2023's hours, AVERT v4.3, 2023 fleet), month by month (UTC months), kg CO2 per MWh. ERCOT and CAISO only; "
              "a load that does not draw the same power in every hour is not computed. For the large-load page's site A and site B, beside the "
              "monthly average figure; kept for after the freeze of 20 December 2026."),
        built=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), built_by="warehouse/derived/load_carbon_marginal.py",
        table=bcm.MER_TABLE, variable=bcm.MER_VARIABLE, retrieved=got, publisher="U.S. Environmental Protection Agency (EPA), AVERT v4.3",
        license="public", method="docs/methods/avert_marginal.md (section: the large-load page)", grids=grids)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    for g, v in grids.items():
        ms = list(v["months"].items())
        print(f"{g}: {len(ms)} months, {ms[0][0]} {ms[0][1]} ... {ms[-1][0]} {ms[-1][1]} kg per MWh; the 288 cells' mean {v['cells_mean']}")
    print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
