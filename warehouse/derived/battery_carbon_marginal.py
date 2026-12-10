#!/usr/bin/env python3
"""The carbon a modeled battery moves at the marginal rate (chain 840, session 15802): the second CO2 row of the battery
tab (/cost-of-power/battery, the internal view), beside the average-rate row of battery_carbon.py, which is unchanged.

Energy Research Warehouse (ERW). The same battery, the same days and the same hours as battery_carbon.py (its own
build_case: the model's solve_day at every step of round-trip efficiency and cycles the page offers, refused unless the
default step is battery_stack_monthly month by month), with one thing changed: each hour's carbon rate is the marginal
rate EPA's AVERT gives the hour of day and month, not the grid's average rate in that hour.

    the rate      epa_avert_marginal_co2_hourly (warehouse/connectors/epa_avert.py): the marginal CO2 rate of each hour of
                  2023 by AVERT's displacement on EPA's 2023 regional data files, avert:texas for ERCOT and
                  avert:california for CAISO. Averaged here to one rate for each month and hour of the day (local
                  standard time: UTC-6 Texas, UTC-8 California), and that rate given to every hour of the battery's
                  months with the same month and hour. The battery's months are later than 2023 and its hours are not
                  2023's, so the rate is by hour of day and month, coarser than the dispatch: the page's hover says so.
    the days      the days of the average-rate row exactly: an hour for which carbon_intensity_hourly holds no average
                  rate is given no marginal rate either, so a day left out there is left out here, and both rows run
                  over the same days. Their difference is the rate's alone.

    kg avoided in an hour = discharge (MWh) x marginal rate - charge (MWh) x marginal rate

with the day-end rule of battery_carbon.day_kg (the charge still stored at a day's end is left out of that day's charge).
Written:

    site/data/battery_carbon_marginal.json                      every case and step, as battery_carbon.json is
    site/public/battery/erw_2026_battery_carbon_marginal.csv    the default case's hours, with both rates, for replication
                                                                (erw_2026_battery_carbon_marginal_replication.py and .do
                                                                print both figures)

    python warehouse/derived/battery_carbon_marginal.py --in-dir C:/.../warehouse/output [--only ercot:foresight:4]
        [--hours-csv site/public/battery/erw_2026_battery_carbon_marginal.csv] [--keep-same]

battery_carbon.py is used as it is: this script points its reader of the rate, its output and its hours writer at the
marginal rate's (module attributes set before its main runs) and changes no line of it. It writes nothing under
warehouse/output and needs no data lock. Method: docs/methods/battery_carbon.md, section 7.
"""

import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, HERE)
import battery_carbon as bc  # noqa: E402
import iso_prices as ip  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "battery_carbon_marginal.json")
MER_TABLE = "epa_avert_marginal_co2_hourly"
MER_VARIABLE = "co2_rate_marginal"
MER_ENTITY = {"eia930:ERCO": "avert:texas", "eia930:CISO": "avert:california"}   # the average row's BA to AVERT's region
STANDARD_UTC = {"avert:texas": -6, "avert:california": -8}                     # the RDF's local standard hours
HOURS_HEADER = 13
_avg_reader = bc.read_intensity
_state = {"mer_dir": None, "profiles": {}, "avg": {}}


def profile(mer_dir, entity):
    """{(month, local standard hour): mean kg CO2 per MWh} of one AVERT region, from the 2023 hours."""
    path = os.path.join(mer_dir, MER_TABLE + ".csv")
    df = pd.read_csv(path, skiprows=ip.header_rows(path), usecols=["entity", "variable", "ts_utc", "value"], dtype={"value": float})
    df = df[(df["entity"] == entity) & (df["variable"] == MER_VARIABLE)].dropna(subset=["value"])
    t = pd.to_datetime(df["ts_utc"], utc=True) + pd.Timedelta(hours=STANDARD_UTC[entity])
    g = df.assign(m=t.dt.month.values, h=t.dt.hour.values).groupby(["m", "h"])["value"].agg(["mean", "size"])
    if len(g) != 288:
        raise RuntimeError(f"{MER_TABLE} {entity}: {len(g)} of the 288 months and hours held")
    return {k: float(v) for k, v in g["mean"].items()}, int(g["size"].min()), int(g["size"].max())


def read_marginal(ci_dir, ba):
    """The reader battery_carbon.build_case is given: {UTC hour: marginal kg CO2 per MWh}, for every hour the average
    series holds (and no other), the hour's month and local standard hour looked up in the AVERT profile."""
    avg = _avg_reader(ci_dir, ba)
    if ba not in MER_ENTITY:          # a balancing authority with no AVERT region held: no marginal rate in any hour
        return pd.Series(np.nan, index=avg.index)
    entity = MER_ENTITY[ba]
    prof, lo, hi = profile(_state["mer_dir"], entity)
    _state["profiles"][entity] = dict(cells=prof, hours_min=lo, hours_max=hi)
    _state["avg"][ba] = avg
    local = avg.index + pd.Timedelta(hours=STANDARD_UTC[entity])
    vals = np.array([prof[(m, h)] for m, h in zip(local.month, local.hour)], dtype=float)
    return pd.Series(vals, index=avg.index)


def write_hours(path, hours, facts):
    """The default case's hours with both rates: the marginal rate the row uses and the average rate of the other row."""
    avg = _state["avg"]["eia930:ERCO"]
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    head = [
        "# Energy Research Warehouse (ERW): a modeled battery's hours, the grid's average carbon intensity and EPA AVERT's marginal rate in each (chain 840, session 15802)",
        "# Case: ERCOT (HB_HUBAVG), a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, per MW of rated power",
        f"# Months: {facts['first']} to {facts['last']} (the page's last twelve months); days the model leaves out have no rows",
        "# charge_mw, discharge_mw: battery_stack.py solve_day, MW per MW of rated power, each for one hour (so also MWh per MW)",
        f"# average_kg_per_mwh: {bc.CI_TABLE}, entity eia930:ERCO, variable {bc.CI_VARIABLE} (kg CO2 per MWh consumed, EIA); empty when not held",
        f"# marginal_kg_per_mwh: {MER_TABLE}, entity avert:texas, the mean of 2023's hours with the same month and local standard hour (UTC-6): EPA AVERT v4.3, 2023 fleet; given only where the average is held",
        "# t avoided per MW, each rate = (sum of discharge_mw x rate - sum of charge_mw x rate + each day's left x its mean charging rate) / 1000, rows with day_left_out 0; left = max(0, sum(sqrt(0.86) x charge_mw - discharge_mw / sqrt(0.86))) / sqrt(0.86)",
        f"# day_left_out 1: the battery moves energy in an hour of that day with no average intensity, so the day is left out of both figures ({facts['days_out']} days)",
        f"# The marginal figure in site/data/battery_carbon_marginal.json: {facts['t']} t CO2 per MW over {facts['days_carbon']} days; the average figure is in battery_carbon.json",
        f"# Intensity retrieved: {facts['ci_retrieved']}; AVERT table retrieved: {facts['mer_retrieved']}; prices retrieved: {facts['prices_retrieved']}",
        f"# Built: {facts['built']} by warehouse/derived/battery_carbon_marginal.py; model sha256 {facts['sha']}",
        "# Method: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_carbon.md (section 7)",
        "# Replication: erw_2026_battery_carbon_marginal_replication.do (Stata) and erw_2026_battery_carbon_marginal_replication.py (Python), each printing both figures",
    ]
    assert len(head) == HOURS_HEADER
    out_days = set(facts["days_out_list"])
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(head) + "\n")
        f.write("hour_utc,local_day,local_month,day_left_out,charge_mw,discharge_mw,average_kg_per_mwh,marginal_kg_per_mwh\n")
        for h in hours:
            t = pd.Timestamp(h["hour_utc"])
            a = avg.get(t)
            m = h["intensity_kg_per_mwh"]
            av = "" if a is None or pd.isna(a) else bc.ex.fmt(float(a), 4)
            mv = "" if m is None else bc.ex.fmt(m, 4)
            lo = 1 if h["local_day"] in out_days else 0
            f.write(f"{h['hour_utc']},{h['local_day']},{h['local_month']},{lo},{bc.ex.fmt(h['charge_mw'], 6)},{bc.ex.fmt(h['discharge_mw'], 6)},{av},{mv}\n")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    in_dir = os.path.abspath(argv[argv.index("--in-dir") + 1]) if "--in-dir" in argv else ip.OUT_DIR
    out = os.path.abspath(argv[argv.index("--out") + 1]) if "--out" in argv else OUT
    mer_dir = os.path.abspath(argv[argv.index("--mer-dir") + 1]) if "--mer-dir" in argv else in_dir   # a trial's copy
    if not os.path.exists(os.path.join(mer_dir, MER_TABLE + ".csv")):
        print(f"battery_carbon_marginal SKIPPED: {MER_TABLE} is not on this machine")
        return 0
    _state["mer_dir"] = mer_dir
    mer_got = bc.ex.header_value(os.path.join(mer_dir, MER_TABLE + ".csv"), "Retrieved: ").split(" (UTC)")[0] or "not stated"
    keep_same = "--keep-same" in argv
    passed = [a for a in argv if a != "--keep-same"]
    for opt in ("--out", "--mer-dir"):
        if opt in passed:
            i = passed.index(opt)
            del passed[i:i + 2]
    raw = out + ".raw.json"
    bc.read_intensity = read_marginal
    bc.write_hours = lambda path, hours, facts: write_hours(path, hours, dict(facts, mer_retrieved=mer_got))
    rc = bc.main(passed + ["--out", raw])
    if rc != 0 or not os.path.exists(raw):
        return rc
    with open(raw, encoding="utf-8") as f:
        doc = json.load(f)
    os.remove(raw)
    for key, case in doc["cases"].items():
        ba = case["intensity"]["entity"]
        case["intensity"] = dict(table=MER_TABLE, entity=MER_ENTITY[ba], variable=MER_VARIABLE, days_as=dict(table=bc.CI_TABLE, entity=ba, variable=bc.CI_VARIABLE))
    doc["what"] = ("ERW: the CO2 a modeled battery avoids (positive) or adds (negative) at the marginal CO2 rate EPA's AVERT gives the "
                   "hour of day and month (2023 fleet, avert:texas for ERCOT, avert:california for CAISO), per MW of rated power, over the "
                   "page's last twelve months, at each step the page offers; the same dispatch and the same days as battery_carbon.json "
                   "(a day left out there for want of an average rate is left out here). Marginal rate by hour of day and month, not by hour.")
    doc["built_by"] = "warehouse/derived/battery_carbon_marginal.py"
    doc["retrieved"][MER_TABLE] = mer_got
    doc["rate"] = dict(kind="marginal", table=MER_TABLE, variable=MER_VARIABLE, fleet_year=2023, publisher="U.S. Environmental Protection Agency (EPA), AVERT v4.3",
                       resolution="the mean of 2023's hours with the same month and local standard hour", standard_utc=STANDARD_UTC,
                       profiles={e: dict(hours_min=p["hours_min"], hours_max=p["hours_max"],
                                         mean=round(float(np.mean(list(p["cells"].values()))), 2)) for e, p in _state["profiles"].items()})
    # with --keep-same (the daily step), a file whose cases and model are already these is left as it is
    if keep_same and os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            old = json.load(f)
        if old.get("cases") == doc["cases"] and old.get("model", {}).get("sha256") == doc["model"]["sha256"]:
            print(f"{os.path.basename(out)}: the cases are as held (built {old.get('built')}); left as it is")
            return 0
    with open(out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(out + ".tmp", out)
    print(f"{os.path.basename(out)}: marginal rate metadata written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
