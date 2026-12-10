#!/usr/bin/env python3
"""The CO2 a generator's output displaces on the generator tab, at the marginal rate (chain 840, session 15802): the
second CO2 row of /cost-of-power/seller (internal view), beside generator_carbon.py's average-rate row, unchanged.

Energy Research Warehouse (ERW). The same hours, output and days as generator_carbon.py (its own grid_case, refused
unless each month's output equals the snapshot's energy_per_mw), with each hour's rate the marginal CO2 rate EPA's AVERT
gives the hour of day and month (battery_carbon_marginal.read_marginal: epa_avert_marginal_co2_hourly, 2023 fleet, the
mean of 2023's hours with the same month and local standard hour; given only where the average rate is held, so both
rows run over the same days):

    t CO2 displaced at the marginal rate = output (MWh per MW) x marginal rate (kg per MWh) / 1000

Beside it, for a reader's check, the rate EPA itself publishes for the resource's shape in the region and year
(epa_avert_co2_rates_annual, 2023, utility_pv for solar, onshore_wind for wind) and the tons that annual rate gives the
same MWh. The two differ only in the hours: EPA's rate weighs 2023's hours by AVERT's own solar or wind profile, the row
weighs them by the model's output.

    python warehouse/derived/generator_carbon_marginal.py [--in-dir DIR] [--mer-dir DIR] [--cache-dir DIR] [--out FILE]

It writes site/data/seller/carbon_marginal.json, nothing under warehouse/output, and needs no data lock.
Method: docs/methods/battery_carbon.md, section 7.
"""
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, HERE)
import battery_carbon as bc  # noqa: E402
import battery_carbon_marginal as bcm  # noqa: E402
import generator_carbon as gc  # noqa: E402
import iso_prices as ip  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "seller", "carbon_marginal.json")
RATES = "epa_avert_co2_rates_annual"
SHAPE = {"solar": "utility_pv", "wind": "onshore_wind"}
REGION = {"ercot": "avert:texas", "caiso": "avert:california"}
YEAR = 2023


def published(mer_dir):
    """{(region, resource): kg CO2 per MWh} of EPA's 2023 avoided rates."""
    path = os.path.join(mer_dir, RATES + ".csv")
    df = pd.read_csv(path, skiprows=ip.header_rows(path), usecols=["entity", "variable", "ts_utc", "value"])
    df = df[df["ts_utc"].str.startswith(f"{YEAR}-")]
    return {(r.entity, r.variable.replace("co2_rate_avoided_", "")): float(r.value) for r in df.itertuples()}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)

    def opt(name, default):
        if name in argv:
            i = argv.index(name)
            v = argv[i + 1]
            del argv[i:i + 2]
            return os.path.abspath(v)
        return default
    in_dir = opt("--in-dir", ip.OUT_DIR)
    mer_dir = opt("--mer-dir", in_dir)
    out = opt("--out", OUT)
    for t in (bcm.MER_TABLE, RATES):
        if not os.path.exists(os.path.join(mer_dir, t + ".csv")):
            print(f"generator_carbon_marginal SKIPPED: {t} is not on this machine")
            return 0
    bcm._state["mer_dir"] = mer_dir
    bc.read_intensity = bcm.read_marginal
    raw = out + ".raw.json"
    rc = gc.main(argv + ["--in-dir", in_dir, "--out", raw])
    if rc != 0:
        return rc
    with open(raw, encoding="utf-8") as f:
        doc = json.load(f)
    os.remove(raw)
    pub = published(mer_dir)
    for iso, by in doc["cases"].items():
        for fuel, c in by.items():
            if "t_per_mw" not in c:
                continue
            rate = pub.get((REGION[iso], SHAPE[fuel]))
            c["epa_rate_kg_per_mwh"] = None if rate is None else round(rate, 4)
            c["epa_rate_t_per_mw"] = None if rate is None else round(rate * c["mwh_per_mw_carbon"] / 1000, 4)
            c["epa_rate_variable"] = f"co2_rate_avoided_{SHAPE[fuel]}"
    got = bc.ex.header_value(os.path.join(mer_dir, bcm.MER_TABLE + ".csv"), "Retrieved: ").split(" (UTC)")[0]
    doc["what"] = ("ERW: the CO2 a MW of solar or wind displaces on the generator tab, at the marginal CO2 rate EPA's AVERT gives the hour of day "
                   "and month (2023 fleet), over the same hours and days as carbon.json (chain 840); with EPA's own published 2023 rate for the "
                   "resource's shape and the tons it gives, for a check. Marginal rate by hour of day and month, not by hour.")
    doc["built_by"] = "warehouse/derived/generator_carbon_marginal.py"
    doc["days_as"] = doc["intensity"]
    doc["intensity"] = dict(table=bcm.MER_TABLE, variable=bcm.MER_VARIABLE, entities=REGION, retrieved=got, fleet_year=2023,
                            published=dict(table=RATES, year=2023, variables={k: f"co2_rate_avoided_{v}" for k, v in SHAPE.items()}))
    with open(out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(out + ".tmp", out)
    print(f"{out}: marginal rate metadata written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
