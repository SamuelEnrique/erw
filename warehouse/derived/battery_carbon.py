#!/usr/bin/env python3
"""The carbon a modeled battery moves, at the grid's average rate in each hour (chain 820, session 15001).

Energy Research Warehouse (ERW). "What a battery earns" (/cost-of-power/battery) shows what a battery earned; this
script adds what its modeled dispatch does to the grid's emissions, from two tables the warehouse already holds:

    the battery's hours   the model itself (warehouse/derived/battery_stack.py, solve_day), at each step of round-trip
                          efficiency and of the daily cycle limit the page offers (battery_scenario_steps.py, solve)
    the grid's carbon     carbon_intensity_hourly, intensity_demand (kg CO2 per MWh consumed in the balancing
                          authority: EIA's CO2 emissions consumed over EIA's demand; docs/methods/emissions.md)

For each hour of every day the model solves in the page's last twelve months:

    kg avoided = discharge (MWh) x intensity of that hour - charge (MWh) x intensity of that hour

and for each day, plus the charge still stored at the day's end (in grid MWh) times the day's average intensity while
charging: that energy was not used that day, and the model's next day starts empty (day_kg, session 15005). Summed by month, per MW of rated power, and written for the page:

    site/data/battery_carbon.json

The rate is the average rate of the balancing authority in each hour. It is not a marginal rate: the warehouse holds no
marginal emission rates. A battery that charges in clean hours and discharges in dirty ones avoids carbon at this rate;
its round-trip losses add carbon. The sign is kept as it falls: a negative figure means the modeled battery adds CO2 at
the average rate.

Never filled. A day on which the battery charges or discharges in an hour the intensity series holds no value for is
left out of the carbon sums whole (its charge and its discharge together, so no day counts one without the other), and
the figure says over how many of the solved days it runs and names the days left out; an hour the battery is idle needs
no value. Nothing is scaled up for the days left out. A day the model leaves out is left out here as there. (Chain 820:
EIA's workbooks leave whole days incomplete, 4 in ERCOT's last twelve months and 16 in CAISO's, so the chain file's
rule of no figure for a year with a gap would have left every case empty; STRICT = True restores that rule.)

It refuses to write unless the default cell (86 percent, one cycle a day) reproduces battery_stack_monthly: each month's
total revenue to within half a cent per MW and the same count of solved days. So the dispatch is the page's own.

    python warehouse/derived/battery_carbon.py --in-dir C:/.../warehouse/output
    python warehouse/derived/battery_carbon.py --in-dir DIR --out C:/scratch/trial.json --only ercot:foresight:4
    python warehouse/derived/battery_carbon.py --in-dir DIR --hours-csv site/public/battery/erw_2026_battery_carbon.csv

--hours-csv writes the hours of the page's default case (ERCOT, a 4-hour battery, perfect foresight, the default cell)
for replication (erw_2026_battery_carbon_replication.do and .py rebuild the case's tons from it).

It writes nothing under warehouse/output and needs no data lock: the tables are read, the JSON is a site file.
Method: docs/methods/battery_carbon.md.
"""

import argparse
import datetime as dt
import json
import os
import sys
import time

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, HERE)
import battery_dispatch_export as ex  # noqa: E402
import battery_scenario_steps as st  # noqa: E402
import battery_stack as bs  # noqa: E402
import iso_prices as ip  # noqa: E402
import price_board as pb  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "battery_carbon.json")
CI_TABLE = "carbon_intensity_hourly"
CI_VARIABLE = "intensity_demand"
BA = {"ercot": "eia930:ERCO", "caiso": "eia930:CISO"}   # the balancing authority of each grid's hub
GRIDS = ["ercot", "caiso"]
MOVE = 1e-9                                              # MW per MW: below this the battery is idle in the hour
HOURS_CASE = ("ercot", "foresight", 4)                   # the page's default case (lib/batterystack.ts, inputsOf)
HOURS_HEADER = 12                                        # the do-file reads the column names from line 13
STRICT = False                                           # True: no figure for a case with any day left out


def read_intensity(in_dir, entity):
    """{UTC hour start (Timestamp): kg CO2 per MWh} of one balancing authority, from carbon_intensity_hourly."""
    path = os.path.join(in_dir, CI_TABLE + ".csv")
    df = pd.read_csv(path, skiprows=ip.header_rows(path), usecols=["entity", "variable", "ts_utc", "value"], dtype={"value": float})
    df = df[(df["entity"] == entity) & (df["variable"] == CI_VARIABLE)].dropna(subset=["value"])
    s = pd.Series(df["value"].values, index=pd.to_datetime(df["ts_utc"], utc=True))
    return s[~s.index.duplicated(keep="last")].sort_index()


def day_kg(ch, dis, i0, rte):
    """One solved day's carbon: (kg discharged, kg charged, MWh charged still stored at the day's end, the kg of that charge).

    Session 15005 (the laptop's row FW16): each day of the model starts empty and has no rule for its end, so energy can
    be left stored at midnight, and the next day charges again. A real battery would keep it; counting the carbon of
    charging it afresh every day put the half-cycle cells' sign on the model's day boundary. So the charge still stored
    at the day's end is left out of the day's tons: in grid MWh it is the state of charge at the day's end over the
    charging efficiency (battery_stack.solve_day: soc = cumsum(eta x charge - discharge / eta), eta = sqrt(round trip)),
    at the day's average intensity while charging (which hours that energy came from is not known; the average is the
    neutral choice). Avoided = discharged - charged + the kg of the energy left."""
    eta = float(np.sqrt(rte))
    stored = max(0.0, float(np.sum(eta * ch - dis / eta)))
    left = stored / eta
    charged, kg_ch = float(ch.sum()), float(ch @ i0)
    kg_left = kg_ch * min(1.0, left / charged) if charged > MOVE else 0.0
    return float(dis @ i0), kg_ch, left, kg_left


def build_case(grid, strat, energy, reserve, monthly, ci, log, keep_hours=False):
    """{duration: case} for one grid and strategy over the page's last twelve months, every cell."""
    m = bs.MARKETS[grid]
    tz = pb.TZ[grid]
    entity = f"{grid}:{pb.MAIN[grid]}"
    out, hours = {}, []
    for dur in bs.DURATIONS:
        months = ex.months_of(monthly, entity, strat, dur)
        l12 = ex.last_twelve(months)
        if not l12:
            log(f"  {grid} {strat} {dur}h: no twelve consecutive months held, no case written")
            continue
        a = pd.Timestamp(l12[0] + "-01")
        b = pd.Timestamp(l12[-1] + "-01") + pd.offsets.MonthBegin(1) - pd.Timedelta(days=1)
        keys = [st.cell_key(r, c) for r in st.RTE_STEPS for c in st.CYCLE_STEPS]
        z = lambda: {mo: 0.0 for mo in l12}  # noqa: E731
        cells = {k: dict(revenue=z(), days_carbon=z(), days_out=z(), charged=z(), discharged=z(), kg_discharged=z(), kg_charged=z(),
                         left=z(), kg_left=z()) for k in keys}
        miss_days = {k: [] for k in keys}
        days = {mo: 0 for mo in l12}
        t0 = time.time()
        for ts in pd.date_range(a, b, freq="D"):
            day = ts.strftime("%Y-%m-%d")
            hrs = bs.day_hours(day, tz)
            prods = [p for p in m["products"] if p["first"] is None or p["first"] <= day]
            pr = [reserve[p["key"]].reindex(hrs) for p in prods]
            ep = energy.reindex(hrs)
            if any(s.isna().any() for s in pr) or ep.isna().any():
                continue                      # the model leaves the day out; so does every cell
            spec = tuple((p["up"], bs.required_hours(p, day)[0]) for p in prods)
            inten = ci.reindex(hrs).values
            mo = day[:7]
            days[mo] += 1
            for r in st.RTE_STEPS:
                for c in st.CYCLE_STEPS:
                    k = st.cell_key(r, c)
                    sol = st.solve(ep.values, [s.values for s in pr], spec, dur, r, c)
                    ch, dis = np.asarray(sol["charge"], dtype=float), np.asarray(sol["discharge"], dtype=float)
                    moved = (ch > MOVE) | (dis > MOVE)
                    gap = moved & np.isnan(inten)
                    cl = cells[k]
                    cl["revenue"][mo] += sol["total"]
                    if gap.any():
                        cl["days_out"][mo] += 1
                        miss_days[k].append(day)
                    else:
                        i0 = np.where(np.isnan(inten), 0.0, inten)
                        cl["days_carbon"][mo] += 1
                        cl["charged"][mo] += float(ch.sum())
                        cl["discharged"][mo] += float(dis.sum())
                        kd, kc, left, kl = day_kg(ch, dis, i0, r)
                        cl["kg_discharged"][mo] += kd
                        cl["kg_charged"][mo] += kc
                        cl["left"][mo] += left
                        cl["kg_left"][mo] += kl
                    if keep_hours and (grid, strat, dur) == HOURS_CASE and k == st.cell_key(bs.RTE, 1.0):
                        for j, h in enumerate(hrs):
                            hours.append(dict(hour_utc=h.strftime("%Y-%m-%dT%H:%M:%SZ"), local_day=day, local_month=mo,
                                              charge_mw=ch[j], discharge_mw=dis[j],
                                              intensity_kg_per_mwh=(None if np.isnan(inten[j]) else float(inten[j]))))
        # the default cell must be the page's own table, month by month
        base = cells[st.cell_key(bs.RTE, 1.0)]
        bad = []
        for mo in l12:
            want = months[mo].get("revenue_total_usd_per_mw")
            if want is None or abs(base["revenue"][mo] - want) > st.TOL:
                bad.append(f"{mo}: this run {base['revenue'][mo]:.4f}, the table {want}")
            if days[mo] != months[mo].get("days_held"):
                bad.append(f"{mo} days: {days[mo]} here, {months[mo].get('days_held')} in the table")
        if bad:
            raise RuntimeError(f"{grid} {strat} {dur}h: the default cell is not {bs.NAME}: " + "; ".join(bad[:6]))
        summary = {}
        for k, cl in cells.items():
            n_out = int(sum(cl["days_out"].values()))
            n_in = int(sum(cl["days_carbon"].values()))
            kg = sum(cl["kg_discharged"].values()) - sum(cl["kg_charged"].values()) + sum(cl["kg_left"].values())
            empty = (STRICT and n_out > 0) or n_in == 0
            summary[k] = dict(
                t_avoided_per_mw=None if empty else round(kg / 1000, 4),
                days_solved=n_in + n_out, days_carbon=n_in, days_out=n_out, days_out_list=miss_days[k],
                mwh_charged_per_mw=round(sum(cl["charged"].values()), 4),
                mwh_discharged_per_mw=round(sum(cl["discharged"].values()), 4),
                t_charged_per_mw=round(sum(cl["kg_charged"].values()) / 1000, 4),
                t_discharged_per_mw=round(sum(cl["kg_discharged"].values()) / 1000, 4),
                mwh_left_per_mw=round(sum(cl["left"].values()), 4),
                t_left_per_mw=round(sum(cl["kg_left"].values()) / 1000, 4),
                why=(f"{n_out} of {n_in + n_out} solved days left out: on each the battery charges or discharges in an hour for which "
                     f"{CI_TABLE} holds no {CI_VARIABLE} of {BA[grid]} ({', '.join(miss_days[k][:6])}{', ...' if n_out > 6 else ''})") if n_out else "")
        out[dur] = dict(months=l12, days=[days[mo] for mo in l12], intensity=dict(table=CI_TABLE, entity=BA[grid], variable=CI_VARIABLE),
                        table=[round(months[mo]["revenue_total_usd_per_mw"], 4) for mo in l12],
                        summary=summary,
                        cells={k: {f: [round(v[mo], 4) for mo in l12] for f, v in cl.items()} for k, cl in cells.items()})
        d0 = summary[st.cell_key(bs.RTE, 1.0)]
        log(f"  {grid} {strat} {dur}h: {l12[0]}..{l12[-1]}, {sum(days.values())} days, {len(cells)} cells, "
            f"default cell {d0['t_avoided_per_mw']} t CO2 avoided per MW over {d0['days_carbon']} of {d0['days_solved']} days, "
            f"{time.time() - t0:.0f} s")
    return out, hours


def write_hours(path, hours, facts):
    """The default case's hours, for replication: one row an hour of every solved day of the last twelve months."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    head = [
        "# Energy Research Warehouse (ERW): a modeled battery's hours and the grid's carbon intensity in each (chain 820, session 15001)",
        "# Case: ERCOT (HB_HUBAVG), a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, per MW of rated power",
        f"# Months: {facts['first']} to {facts['last']} (the page's last twelve months); days the model leaves out have no rows",
        "# charge_mw, discharge_mw: battery_stack.py solve_day, MW per MW of rated power, each for one hour (so also MWh per MW)",
        f"# intensity_kg_per_mwh: {CI_TABLE}, entity {BA['ercot']}, variable {CI_VARIABLE} (kg CO2 per MWh consumed); empty when not held",
        "# t avoided per MW = (sum of discharge_mw x intensity - sum of charge_mw x intensity + each day's left x its mean charging intensity) / 1000, rows with day_left_out 0; left = max(0, sum(sqrt(0.86) x charge_mw - discharge_mw / sqrt(0.86))) / sqrt(0.86), the charge still stored at the day's end",
        f"# day_left_out 1: the battery moves energy in an hour of that day with no intensity, so the day is left out whole ({facts['days_out']} days); the same sum on the page and in site/data/battery_carbon.json: {facts['t']} t CO2 per MW over {facts['days_carbon']} days",
        f"# Intensity retrieved: {facts['ci_retrieved']}; prices retrieved: {facts['prices_retrieved']}",
        f"# Built: {facts['built']} by warehouse/derived/battery_carbon.py; model sha256 {facts['sha']}",
        "# Method: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_carbon.md",
        "# Replication: erw_2026_battery_carbon_replication.do (Stata) and erw_2026_battery_carbon_replication.py (Python)",
        "# Average rate in each hour, not a marginal rate: the warehouse holds no marginal emission rates",
    ]
    assert len(head) == HOURS_HEADER
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(head) + "\n")
        f.write("hour_utc,local_day,local_month,day_left_out,charge_mw,discharge_mw,intensity_kg_per_mwh\n")
        out_days = set(facts["days_out_list"])
        for h in hours:
            iv = "" if h["intensity_kg_per_mwh"] is None else ex.fmt(h["intensity_kg_per_mwh"], 4)
            lo = 1 if h["local_day"] in out_days else 0
            f.write(f"{h['hour_utc']},{h['local_day']},{h['local_month']},{lo},{ex.fmt(h['charge_mw'], 6)},{ex.fmt(h['discharge_mw'], 6)},{iv}\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: the CO2 a modeled battery moves at the grid's average rate, by case and step")
    ap.add_argument("--in-dir", default=ip.OUT_DIR, help="read the tables from this directory; nothing is written there")
    ap.add_argument("--out", default=OUT, help="the JSON to write")
    ap.add_argument("--only", default="", help="grid:strategy:duration, for a trial (for example ercot:foresight:4)")
    ap.add_argument("--hours-csv", default="", help="also write the default case's hours to this CSV, for replication")
    ap.add_argument("--keep-same", action="store_true", help="leave the files as they are when the cases have not changed (the daily step)")
    ap.add_argument("--ci-dir", default="", help=f"read {CI_TABLE} from this directory instead (a newer copy restored from the archive)")
    a = ap.parse_args(argv)
    in_dir = os.path.abspath(a.in_dir)
    ci_dir = os.path.abspath(a.ci_dir) if a.ci_dir else in_dir
    only = a.only.split(":") if a.only else None
    grids = [g for g in GRIDS if not only or g == only[0]]
    need = [bs.NAME] + [bs.MARKETS[g]["as_table"] for g in grids] + [pb.TABLES[(g, "rtm")][0] for g in grids]
    missing = sorted({t for t in need if not os.path.exists(os.path.join(in_dir, t + ".csv"))})
    if not os.path.exists(os.path.join(ci_dir, CI_TABLE + ".csv")):
        missing.append(CI_TABLE)
    if missing:
        print(f"battery_carbon SKIPPED: input tables not on this machine: {', '.join(missing)}")
        return 0
    ip.OUT_DIR = in_dir
    run_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    monthly = ex.read_monthly(in_dir)
    cases, tables, hours = {}, {}, []
    for grid in grids:
        m = bs.MARKETS[grid]
        reserve = bs.as_prices(m["as_table"], m["products"])
        tables[m["as_table"]] = True
        ci = read_intensity(ci_dir, BA[grid])
        for strat, mk in bs.STRATEGIES.items():
            if only and strat != only[1]:
                continue
            energy, src = bs.energy_prices(grid, mk, print)
            if "not on this machine" in src:
                print(f"battery_carbon FAILED: {src}; the window cannot be solved here; nothing written", file=sys.stderr)
                return 1
            tables[pb.TABLES[(grid, mk)][0]] = True
            got, hrs = build_case(grid, strat, energy, reserve, monthly, ci, print, keep_hours=bool(a.hours_csv))
            hours += hrs
            for dur, case in got.items():
                if only and str(dur) != only[2]:
                    continue
                cases[f"{grid}|{strat}|{dur}"] = case
    sha, commit = ex.model_version()

    def got_at(t):
        d = ci_dir if t == CI_TABLE else in_dir
        return ex.header_value(os.path.join(d, t + ".csv"), "Retrieved: ").split(" (UTC)")[0] or "not stated"
    doc = dict(
        what="ERW: the CO2 a modeled battery avoids (positive) or adds (negative) at its balancing authority's average carbon "
             "intensity in each hour, per MW of rated power, over the page's last twelve months, at each step of round-trip "
             "efficiency and daily cycle limit the page /cost-of-power/battery offers. cells: '<round trip percent>|<cycles a "
             "day>'; one value per month of months; summary: the twelve months' sums over the days kept (days_carbon of "
             "days_solved; a day on which the battery moves energy in an hour with no intensity is left out whole and named in "
             "days_out_list; nothing is scaled up for it). Average rate, not marginal.",
        built=run_at,
        built_by="warehouse/derived/battery_carbon.py",
        method="https://github.com/SamuelEnrique/erw/blob/main/docs/methods/battery_carbon.md",
        model=dict(file="warehouse/derived/battery_stack.py", sha256=sha, commit=commit),
        retrieved={t: got_at(t) for t in [bs.NAME, CI_TABLE] + sorted(tables)},
        rte_steps=[round(r * 100) for r in st.RTE_STEPS], cycle_steps=st.CYCLE_STEPS,
        default=dict(rte=round(bs.RTE * 100), cycles=1),
        tolerance_usd_per_mw=st.TOL,
        cases=cases,
    )
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    # session 15005 (the laptop's row FW8, the data machine's daily step): with --keep-same, a file whose cases are
    # already these is left as it is (its build time unchanged), so the daily run commits it only when a figure moves
    if a.keep_same and os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            old = json.load(f)
        if old.get("cases") == json.loads(json.dumps(cases)) and old.get("model", {}).get("sha256") == sha:
            print(f"{os.path.basename(out)}: the cases are as held (built {old.get('built')}); left as it is")
            return 0
    with open(out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(out + ".tmp", out)
    print(f"{os.path.basename(out)}: cases={len(cases)} bytes={os.path.getsize(out)} built={run_at}")
    if a.hours_csv:
        key = "|".join(str(x) for x in HOURS_CASE)
        if key not in cases or not hours:
            print(f"battery_carbon: the default case {key} was not built, so no hours CSV is written", file=sys.stderr)
            return 1
        case = cases[key]
        d0 = case["summary"][st.cell_key(bs.RTE, 1.0)]
        facts = dict(first=case["months"][0], last=case["months"][-1], t=d0["t_avoided_per_mw"], days_out=d0["days_out"],
                     days_carbon=d0["days_carbon"], days_out_list=d0["days_out_list"],
                     ci_retrieved=doc["retrieved"][CI_TABLE], prices_retrieved=doc["retrieved"].get(pb.TABLES[("ercot", "rtm")][0], "not stated"),
                     built=run_at, sha=sha)
        write_hours(a.hours_csv, hours, facts)
        print(f"{os.path.basename(a.hours_csv)}: {len(hours)} hours")
    return 0


if __name__ == "__main__":
    sys.exit(main())
