#!/usr/bin/env python3
"""The worked decision records of /internal/decisions (chain 820, session 15003, part B).

Energy Research Warehouse (ERW). A decision record states a question, two options and, for each, the dollars a year and
the tons of CO2 a year, with every table read. Records a reader makes are kept in their browser. The three worked
records Samuel opens on 11 December 2026 are made here, from real rows, with no figure typed by hand:

  1. battery   a 100 MW, 2-hour battery at two Texas hubs (HB_WEST and HB_HOUSTON): the battery model itself
               (battery_stack.py, solve_day, perfect foresight, round trip 86 percent, one cycle a day) run at each hub's
               own energy price, with ERCOT's system-wide ancillary prices, over the battery tab's last twelve months;
               the CO2 each moves at ERCO's average rate in each hour (battery_carbon.py's rule). The after-tax figures
               are computed on the page by lib/battery/aftertax.ts from these revenues.
  2. load      a 300 MW flat load in Texas against the same load in California: the cost of power is the datacenter
               page's own model (site/lib/datacenter.ts, imported unchanged by the page); this file adds each balancing
               authority's hourly carbon intensity by month (sum and hours held), so the page can put tons beside the
               dollars over the same months.
  3. flexible  a 50 MW load in California run only in the hours CAISO curtailed at least 50 MWh of wind and solar (caiso_curtailment_intervals,
               any reason, local or system), against the same energy taken flat over every hour: cost at CAISO's SP15
               real-time hub price, CO2 at CISO's average rate, January to November 2026 (the months the table holds
               hourly).

    python warehouse/derived/decision_records.py --in-dir C:/.../warehouse/output --ci-dir runs/c820/ci

It writes site/data/decisions/worked.json, nothing under warehouse/output, and needs no data lock. Method:
docs/methods/decision_record.md.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, HERE)
import battery_carbon as bc  # noqa: E402
import battery_dispatch_export as ex  # noqa: E402
import battery_stack as bs  # noqa: E402
import cost_of_power as cp  # noqa: E402
import iso_prices as ip  # noqa: E402
import price_board as pb  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "decisions", "worked.json")
TOL = 0.005                                   # USD per MW and month, as battery_scenario_steps.py
CURTAIL_TABLE = "caiso_curtailment_intervals"
FLEX_MW = 50
FLEX_FROM, FLEX_TO = "2026-01", "2026-11"     # whole months the curtailment table holds hourly (from 2026-01-01)
LOAD_BAS = {"ercot": "eia930:ERCO", "caiso": "eia930:CISO", "spp": "eia930:SWPP"}
BATTERY = dict(grid="ercot", hubs=["HB_WEST", "HB_HOUSTON"], dur=2, strat="foresight", mw=100)


def battery_at(hub, energy, reserve, months_window, ci, check=None):
    """One hub's month sums over the window, per MW: revenue, days, and the CO2 rule of battery_carbon.py."""
    m = bs.MARKETS["ercot"]
    tz = pb.TZ["ercot"]
    dur = BATTERY["dur"]
    z = lambda: {mo: 0.0 for mo in months_window}  # noqa: E731
    rev, days, dc, kg_d, kg_c, out_days, by_day = z(), z(), z(), z(), z(), [], {}
    a = pd.Timestamp(months_window[0] + "-01")
    b = pd.Timestamp(months_window[-1] + "-01") + pd.offsets.MonthBegin(1) - pd.Timedelta(days=1)
    for ts in pd.date_range(a, b, freq="D"):
        day = ts.strftime("%Y-%m-%d")
        hrs = bs.day_hours(day, tz)
        prods = [p for p in m["products"] if p["first"] is None or p["first"] <= day]
        pr = [reserve[p["key"]].reindex(hrs) for p in prods]
        ep = energy.reindex(hrs)
        if any(s.isna().any() for s in pr) or ep.isna().any():
            continue
        spec = tuple((p["up"], bs.required_hours(p, day)[0]) for p in prods)
        sol = bs.solve_day(ep.values, [s.values for s in pr], spec, dur)
        bad = bs.check_day(sol, spec, dur)
        if bad:
            raise RuntimeError(f"{hub} {day}: a constraint does not hold: {bad[0]}")
        mo = day[:7]
        rev[mo] += sol["total"]
        days[mo] += 1
        ch, dis = np.asarray(sol["charge"], dtype=float), np.asarray(sol["discharge"], dtype=float)
        inten = ci.reindex(hrs).values
        if (((ch > bc.MOVE) | (dis > bc.MOVE)) & np.isnan(inten)).any():
            out_days.append(day)
            continue
        i0 = np.where(np.isnan(inten), 0.0, inten)
        dc[mo] += 1
        kd, kc, left, kl = bc.day_kg(ch, dis, i0, bs.RTE)
        kg_d[mo] += kd
        kg_c[mo] += kc - kl
        # session 15005 (the laptop's row FW10): each held day's own figures, so that the record sums both options over
        # the days held at both: [kg discharged, kg charged and used, MWh charged, MWh discharged, MWh left at the day's end,
        # kg of the charge left at the day's end] (the last for row FW21: the tons with that charge counted, beside)
        by_day[day] = [kd, kc - kl, float(ch.sum()), float(dis.sum()), left, kl]
    if check is not None:
        bad = [f"{mo}: {rev[mo]:.4f} here, {check[mo]['revenue_total_usd_per_mw']} in {bs.NAME}" for mo in months_window
               if abs(rev[mo] - check[mo]["revenue_total_usd_per_mw"]) > TOL or days[mo] != check[mo]["days_held"]]
        if bad:
            raise RuntimeError(f"{hub}: the model run here is not {bs.NAME}: " + "; ".join(bad[:4]))
    r4 = lambda d: [round(d[mo], 4) for mo in months_window]  # noqa: E731
    return dict(hub=hub, months=months_window, days=[int(days[mo]) for mo in months_window], revenue_usd_per_mw=r4(rev),
                revenue_usd_per_mw_year=round(sum(rev.values()), 4), days_carbon=int(sum(dc.values())), days_out_list=out_days,
                t_avoided_per_mw=round((sum(kg_d.values()) - sum(kg_c.values())) / 1000, 4),
                t_discharged_per_mw=round(sum(kg_d.values()) / 1000, 4), t_charged_per_mw=round(sum(kg_c.values()) / 1000, 4),
                by_day=by_day)


def over_days(got, keep):
    """One option's CO2 over the days `keep` alone (the days held at both options): per MW, rounded for the file."""
    rows = [got["by_day"][d] for d in sorted(keep)]
    s = [sum(r[i] for r in rows) for i in range(6)]
    return dict(t_avoided_per_mw=round((s[0] - s[1]) / 1000, 4), t_avoided_counting_left_per_mw=round((s[0] - s[1] - s[5]) / 1000, 4), t_discharged_per_mw=round(s[0] / 1000, 4), t_charged_per_mw=round(s[1] / 1000, 4),
                mwh_charged_per_mw=round(s[2], 4), mwh_discharged_per_mw=round(s[3], 4), mwh_left_per_mw=round(s[4], 4), days_carbon=len(rows))


def carbon_check(got, months, path=None):
    """Session 15005 (the laptop's question under FW16): the same run at the hub average must give the CO2 of the battery
    tab's file (site/data/battery_carbon.json, the 2-hour perfect-foresight case at 86 percent and one cycle) when the
    file covers the same months; the builder refused nothing before and only logged its tons. Returns the line said."""
    path = path or bc.OUT
    if not os.path.exists(path):
        return f"carbon check: {os.path.basename(path)} is not on this machine; not checked"
    with open(path, encoding="utf-8") as f:
        case = json.load(f)["cases"].get(f"ercot|{BATTERY['strat']}|{BATTERY['dur']}")
    if not case or case["months"] != list(months):
        return f"carbon check: the tab's file covers other months; not checked"
    s = case["summary"][f"{round(bs.RTE * 100)}|1"]
    if s["days_carbon"] != got["days_carbon"] or abs(s["t_avoided_per_mw"] - got["t_avoided_per_mw"]) > 0.0005:
        raise RuntimeError(f"the run at the hub average gives {got['t_avoided_per_mw']} t per MW over {got['days_carbon']} days; "
                           f"the tab's file {s['t_avoided_per_mw']} over {s['days_carbon']}: the two builders differ")
    return f"carbon check: {got['t_avoided_per_mw']} t per MW over {got['days_carbon']} days, as the tab's file holds"


def record_battery(in_dir, ci_dir, log):
    monthly = ex.read_monthly(in_dir)
    main = pb.MAIN["ercot"]
    months = ex.months_of(monthly, f"ercot:{main}", BATTERY["strat"], BATTERY["dur"])
    l12 = ex.last_twelve(months)
    if not l12:
        raise RuntimeError("no twelve consecutive months held for the ERCOT battery")
    m = bs.MARKETS["ercot"]
    reserve = bs.as_prices(m["as_table"], m["products"])
    ci = bc.read_intensity(ci_dir, bc.BA["ercot"])
    mk = bs.STRATEGIES[BATTERY["strat"]]
    out, tables = [], set()
    try:
        for hub in [main] + BATTERY["hubs"]:
            pb.MAIN["ercot"] = hub
            energy, src = bs.energy_prices("ercot", mk, log)
            if "not on this machine" in src:
                raise RuntimeError(src)
            tables.update(t.strip() for t in src.split(" and "))
            got = battery_at(hub, energy, reserve, l12, ci, check=months if hub == main else None)
            log(f"  battery at {hub}: USD {got['revenue_usd_per_mw_year']:,.2f} per MW over {sum(got['days'])} days; "
                f"{got['t_avoided_per_mw']} t CO2 avoided per MW over {got['days_carbon']} days")
            if hub != main:
                out.append(got)
            else:
                hub_carbon = carbon_check(got, l12)
                log(f"  {hub_carbon}")
    finally:
        pb.MAIN["ercot"] = main
    # the tons of both options over the days held at both (FW10); the dollars stay over every day solved
    both = set(out[0]["by_day"]) & set(out[1]["by_day"])
    left_out = sorted(set(out[0]["days_out_list"]) | set(out[1]["days_out_list"]))
    for got in out:
        got["t_avoided_per_mw_own_days"], got["days_carbon_own"] = got["t_avoided_per_mw"], got["days_carbon"]
        got.update(over_days(got, both))
        got["days_out_list"] = left_out
        del got["by_day"]
        log(f"  battery at {got['hub']}, over the {len(both)} days held at both: {got['t_avoided_per_mw']} t CO2 avoided per MW; "
            f"{got['mwh_left_per_mw']} MWh per MW left at the days' ends")
    return dict(kind="battery", question="Where does a 100 MW, 2-hour battery in Texas earn more after tax, and what does each do to CO2?",
                grid="ercot", mw=BATTERY["mw"], hours=BATTERY["dur"], strategy=BATTERY["strat"], rte=round(bs.RTE * 100), cycles=1,
                check=f"the same run at {main} reproduces {bs.NAME} month by month (to USD {TOL} per MW)",
                options=out, tables=sorted(tables | {m["as_table"], bs.NAME, bc.CI_TABLE}))


def month_intensity(ci_dir, entity, behind, first="2024-01", both=None):
    """{month: [sum of kg per MWh over the hours held, hours held, hours in the month, [local days with an hour
    missing], sum over the hours held at both grids, hours held at both]} of one balancing authority, by month of local
    standard time (`behind` hours behind UTC), the months of the datacenter page's year files (site/lib/datacenter.ts:
    hour 0 of a year is 1 January 00:00 local standard time). `both`: the UTC hours both balancing authorities hold
    (session 15005, the laptop's row FW10: the two options' tons over the same hours)."""
    s = bc.read_intensity(ci_dir, entity)
    if both is not None:
        sb = s[s.index.isin(both)]
        lb = sb.copy()
        lb.index = (sb.index - pd.Timedelta(hours=behind)).tz_localize(None)
    local = s.copy()
    local.index = (s.index - pd.Timedelta(hours=behind)).tz_localize(None)
    a0 = pd.Timestamp(first + "-01")
    last = local.index.max().to_period("M").to_timestamp()
    out = {}
    for a in pd.date_range(a0, last, freq="MS"):
        b = a + pd.offsets.MonthBegin(1)
        hrs = pd.date_range(a, b, freq="h", inclusive="left")
        v = local.reindex(hrs)
        miss = sorted({h.strftime("%Y-%m-%d") for h in hrs[v.isna().values]})
        row = [round(float(v.sum()), 4), int(v.notna().sum()), len(hrs), miss]
        if both is not None:
            vb = lb.reindex(hrs)
            row += [round(float(vb.sum()), 4), int(vb.notna().sum())]
        out[a.strftime("%Y-%m")] = row
    return out


LOCAL_BEHIND = {"ercot": 6, "caiso": 8, "spp": 6}  # std_hours_behind_utc of site/data/datacenter/index.json


def record_load(ci_dir, log):
    # the two grids of the record (ERCOT and CAISO) over the hours both hold; SPP keeps its own hours
    pair = [bc.read_intensity(ci_dir, LOAD_BAS[g]).index for g in ("ercot", "caiso")]
    both = pair[0].intersection(pair[1])
    by = {g: month_intensity(ci_dir, e, LOCAL_BEHIND[g], both=both if g in ("ercot", "caiso") else None) for g, e in LOAD_BAS.items()}
    for g, v in by.items():
        log(f"  intensity by month, {g}: {len(v)} months, {min(v)} to {max(v)}; days with an hour missing "
            f"{sum(len(r[3]) for r in v.values())}")
    return dict(kind="load", question="A 300 MW flat load: Texas or California? The wholesale cost of energy, the wait where it is held, and the CO2.",
                mw=300, options=[dict(grid="ercot"), dict(grid="caiso")], intensity=dict(table=bc.CI_TABLE, variable=bc.CI_VARIABLE,
                entities=LOAD_BAS, months=by),
                # the laptop's row FW30: the wait row's figures are stated ones (large_load_statements); large_load_waits
                # only where the waits file measures a stage for either grid
                tables=sorted({bc.CI_TABLE, "large_load_statements"} | wait_tables_measured(["ercot", "caiso"])
                              | set(dc_index().get("tables", []))))


def how_soon():
    with open(os.path.join(ROOT, "site", "data", "datacenter", "how_soon.json"), encoding="utf-8") as f:
        return json.load(f)


def how_soon_built(table="large_load_waits"):
    """large_load_waits and large_load_statements reach the site only through site/data/datacenter/how_soon.json: the
    table's own retrieval as that file records it, else the file's build time."""
    h = how_soon()
    got = (h.get("tables", {}).get(table) or {}).get("retrieved")
    return (got or h.get("built_at_utc", "not stated")) + " (site/data/datacenter/how_soon.json)"


def wait_tables_measured(grids):
    """{"large_load_waits"} if the waits file measures a stage for any of the grids, else nothing (row FW30)."""
    g = how_soon().get("grids", {})
    return {"large_load_waits"} if any((g.get(x) or {}).get("stages") for x in grids) else set()


def dc_index():
    """The datacenter page's index (site/data/datacenter/index.json): the price tables its cost model reads."""
    with open(os.path.join(ROOT, "site", "data", "datacenter", "index.json"), encoding="utf-8") as f:
        return json.load(f)


def flex_to(in_dir):
    """Chain 840 (the laptop's row FW33): the last whole month the curtailment table holds, read from its own header line
    "# Window: <first> to <last>" (a day): the month of the last day if that day ends its month, else the month before.
    An hour with no row is an hour without curtailment, so the window is never carried past the day the table names.
    FLEX_TO is the month this gave when record 3 was built (the file retrieved 2026-12-04, window to 2026-12-03)."""
    path = os.path.join(in_dir, CURTAIL_TABLE + ".csv")
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            if line.startswith("# Window:"):
                last = pd.Timestamp(line.split(" to ")[1].split(".")[0].strip()[:10])
                end = last + pd.Timedelta(days=1)
                return (last if end.month != last.month else last.replace(day=1) - pd.Timedelta(days=1)).strftime("%Y-%m")
    raise SystemExit(f"{CURTAIL_TABLE}: no '# Window:' line in its header, so the last whole month it holds is not known")


def flex_end(month):
    """The first hour after a month, UTC."""
    return pd.Timestamp(month + "-01", tz="UTC") + pd.offsets.MonthBegin(1)


def curtailment_hours(in_dir):
    """{UTC hour start} in which CAISO curtailed at least the load's own size, FLEX_MW MWh, of wind and solar in all (every
    hourly variable of the table summed: both fuels, every reason, local and system), January to November 2026. Any
    curtailment at all would take 6,527 hours of the 8,016, most of them a few MWh of local curtailment a 50 MW load far
    away could not take up; at least 50 MWh is an hour in which the load could have used curtailed energy in full."""
    path = os.path.join(in_dir, CURTAIL_TABLE + ".csv")
    df = pd.read_csv(path, skiprows=ip.header_rows(path), usecols=["variable", "ts_utc", "value", "freq"])
    df = df[df["freq"] == "PT1H"]
    tot = df.groupby("ts_utc")["value"].sum()
    ts = pd.to_datetime(tot[tot >= FLEX_MW].index, utc=True)
    return set(ts[(ts >= pd.Timestamp(FLEX_FROM + "-01", tz="UTC")) & (ts < flex_end(flex_to(in_dir)))])


def record_flex(in_dir, ci_dir, log):
    to = flex_to(in_dir)        # chain 840 (FW33): read from the table, not typed
    hours = pd.date_range(pd.Timestamp(FLEX_FROM + "-01", tz="UTC"), flex_end(to), freq="h", inclusive="left")
    said = []
    df, src = cp.prices_of("caiso", "rtm", lambda m: (said.append(m), log(m)))
    # chain 840 (window 2's row BW46): prices_of hands back the rolling table's name alone, while its log line names every
    # table it read (the year of history, then the rolling table); each of them goes in the record's tables, so that each
    # dollar traces to the table it came from
    for m in said:
        got = re.search(r"\((\S+?)(?: and (\S+?))?\), ", m)
        if got:
            src = " and ".join(t for t in got.groups() if t)
    price = cp.hourly(df).reindex(hours)
    inten = bc.read_intensity(ci_dir, bc.BA["caiso"]).reindex(hours)
    cur = curtailment_hours(in_dir)
    flag = pd.Series([h in cur for h in hours], index=hours)
    both = price.notna() & inten.notna()
    n_cur = int(flag.sum())
    kept = flag & both
    energy = FLEX_MW * int(kept.sum())                          # MWh the flexible load takes, hours with price and intensity
    flex_cost = float(FLEX_MW * price[kept].sum())
    flex_kg = float(FLEX_MW * inten[kept].sum())
    mean_p = float(price[both].mean())
    mean_i = float(inten[both].mean())
    flat_mw = energy / len(hours)
    log(f"  flexible: {n_cur} curtailment hours, {int(kept.sum())} with price and intensity; {energy:,} MWh; "
        f"USD {flex_cost / energy:.2f} per MWh against {mean_p:.2f} flat; {flex_kg / energy:.1f} kg per MWh against {mean_i:.1f}")
    return dict(kind="flexible", question="A 50 MW flexible load in California: run only in the hours of curtailment, or take the same energy flat?",
                grid="caiso", hub=pb.MAIN["caiso"], months=[FLEX_FROM, to], hours_window=len(hours), hours_curtailed=n_cur,
                hours_kept=int(kept.sum()), hours_both_held=int(both.sum()), energy_mwh=energy,
                options=[dict(label="flexible", mw=FLEX_MW, hours=int(kept.sum()), cost_usd=round(flex_cost, 2), t_co2=round(flex_kg / 1000, 4),
                              usd_per_mwh=round(flex_cost / energy, 4), kg_per_mwh=round(flex_kg / energy, 4)),
                         dict(label="flat", mw=round(flat_mw, 4), hours=len(hours), cost_usd=round(mean_p * energy, 2), t_co2=round(mean_i * energy / 1000, 4),
                              usd_per_mwh=round(mean_p, 4), kg_per_mwh=round(mean_i, 4))],
                rule="the flexible load runs at 50 MW in each hour CAISO curtailed at least 50 MWh of wind and solar in all (any reason, local or "
                     "system) and holds a price and an intensity; the flat load takes the same MWh evenly over every hour of the "
                     "window, at the mean price and the mean intensity of the hours both are held (as the datacenter page's flat "
                     "load takes the mean price of the hours held)",
                tables=sorted({t.strip() for t in src.split(" and ")} | {CURTAIL_TABLE, bc.CI_TABLE}))


def table_facts(names):
    """{table: {publishers, license, status}} from the repository's own registers: warehouse/metadata/license_tables.csv
    (publishers), coverage.csv (the license column) and license_status.csv (a table whose publisher asks for a license)."""
    meta = os.path.join(ROOT, "warehouse", "metadata")
    lt = pd.read_csv(os.path.join(meta, "license_tables.csv"), dtype=str, keep_default_na=False).set_index("table")
    cov = pd.read_csv(os.path.join(meta, "coverage.csv"), dtype=str, keep_default_na=False, comment=None)
    cov = cov.drop_duplicates("table", keep="last").set_index("table")
    stat = pd.read_csv(os.path.join(meta, "license_status.csv"), dtype=str, keep_default_na=False).set_index("table")
    out = {}
    for t in names:
        out[t] = dict(publishers=lt.at[t, "publishers"] if t in lt.index else "not registered",
                      license=cov.at[t, "license"] if t in cov.index and "license" in cov.columns else "not registered",
                      status=stat.at[t, "status"] if t in stat.index else "")
    return out


# Chain 820, session 15005 (part D): the large load's on-site gas alternative. Every input is published and named with
# its address; the plant's figures are read from the documents below (fetched 10 December 2026, kept in runs/c820/aeo/ on
# the data machine) and typed here once, each beside the page it came from.
GAS_PLANT = dict(
    technology="Combustion turbine--aeroderivative", size_mw=211, heat_rate_btu_per_kwh=9447, vom_usd_per_mwh=5.97,
    fom_usd_per_kw_year=9.99, overnight_usd_per_kw=2275, dollars="2025 dollars",
    source="EIA, Assumptions to the Annual Energy Outlook 2026: Electricity Market Module, April 2026, Table 3, \"Cost and "
           "performance characteristics of new central station electricity generating technologies\", page 6 (page 12 of the PDF)",
    url="https://www.eia.gov/outlooks/aeo/assumptions/pdf/EMM_Assumptions.pdf", retrieved="2026-12-10T11:05:00Z",
    why="the table's gas turbine built in units near a large load's size; the table has no engine row; its single-shaft "
        "combined cycle is worked the same way beside it",
    # the laptop's row FW23 (c): Texas's own overnight cost, from Table 4 of the same document (region 1, TRE)
    overnight_tx_usd_per_kw=2058,
    tx_source="the same document, Table 4, \"Total overnight capital costs of new electricity generating technologies by "
              "region\", region 1 (TRE, Texas Reliability Entity), page 7 (page 13 of the PDF)",
    beside=dict(technology="Combined-cycle--single-shaft", size_mw=627, heat_rate_btu_per_kwh=6226, vom_usd_per_mwh=3.49,
                fom_usd_per_kw_year=16.23, overnight_usd_per_kw=1086, overnight_tx_usd_per_kw=980),
    # Chain 870, session 17030 (Samuel's part D of 11 December 2026): the reader chooses the turbine's heat rate, EIA's new
    # unit above or the fleet's tested rate here, and the record opens at the fleet's. Read by chain 860 at 09:55 UTC on
    # 11 December from the workbook below (kept in runs/c860/eia82/ on the data machine, sha256 4bff5a80...c971f): the
    # row "Gas Turbine", column "Natural Gas", year 2025. The table's notes: heat rate at full load, weighted by net
    # summer capacity, from Form EIA-860. Only the heat rate changes with the choice; the O&M and capital stay the new unit's.
    fleet=dict(heat_rate_btu_per_kwh=10975,
               what="the US gas-turbine fleet's average tested heat rate, natural gas, 2025: at full load, weighted by net summer capacity",
               source="EIA, Electric Power Annual, Table 8.2, \"Average Tested Heat Rates by Prime Mover and Energy Source, "
                      "2015 - 2025\", row Gas Turbine, column Natural Gas, 2025 (from Form EIA-860)",
               url="https://www.eia.gov/electricity/annual/xls/epa_08_02.xlsx", retrieved="2026-12-11T09:55:00Z"))
GAS_CO2 = dict(kg_per_mmbtu=52.91, lb_per_mmbtu=116.65,
               source="EIA, Carbon Dioxide Emissions Coefficients, by fuel, natural gas (release date 18 September 2024)",
               url="https://www.eia.gov/environment/emissions/co2_vol_mass.php", retrieved="2026-12-10T11:08:00Z",
               basis="CO2 from burning the gas, as EIA-930's intensity counts it; not the methane lost before the plant")
GAS_TABLE = "eia_fuel_spot_prices"


def henry_hub_months(in_dir, first="2024-01"):
    """{month: [mean of the trading days' Henry Hub spot price, USD per MMBtu, trading days]} from eia_fuel_spot_prices."""
    p = os.path.join(in_dir, GAS_TABLE + ".csv")
    df = pd.read_csv(p, comment=None, skiprows=sum(1 for ln in open(p, encoding="utf-8") if ln.startswith("#")),
                     usecols=["entity", "variable", "ts_utc", "value", "unit"], dtype={"value": float})
    df = df[(df["entity"] == "eia:henry_hub") & (df["variable"] == "spot_price")]
    if df.empty or set(df["unit"]) != {"USD/MMBtu"}:
        raise RuntimeError(f"{GAS_TABLE}: no Henry Hub spot price in USD/MMBtu")
    df["m"] = df["ts_utc"].str[:7]
    g = df[df["m"] >= first].groupby("m")["value"].agg(["mean", "count"])
    return {m: [round(float(r["mean"]), 4), int(r["count"])] for m, r in g.iterrows()}


def record_gas(in_dir, log):
    hh = henry_hub_months(in_dir)
    log(f"  gas: Henry Hub by month, {min(hh)} to {max(hh)}; {GAS_PLANT['technology']} at {GAS_PLANT['heat_rate_btu_per_kwh']} Btu/kWh; "
        f"CO2 {GAS_CO2['kg_per_mmbtu']} kg/MMBtu")
    # FW23 (b): the question names the plant worked; the combined cycle is worked beside it, in a row of B
    return dict(kind="gas", question="A 300 MW flat load in Texas: join ERCOT, or build a simple-cycle gas turbine on site? A year's cost of energy and the CO2.",
                mw=300, plant=GAS_PLANT, co2=GAS_CO2, henry_hub=dict(table=GAS_TABLE, entity="eia:henry_hub", unit="USD/MMBtu", months=hh),
                tables=[GAS_TABLE])


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: the worked decision records of /internal/decisions")
    ap.add_argument("--in-dir", default=ip.OUT_DIR)
    ap.add_argument("--ci-dir", default="", help=f"read {bc.CI_TABLE} from this directory instead")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args(argv)
    in_dir = os.path.abspath(a.in_dir)
    ci_dir = os.path.abspath(a.ci_dir) if a.ci_dir else in_dir
    ip.OUT_DIR = in_dir
    run_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    recs = [record_battery(in_dir, ci_dir, print), record_load(ci_dir, print), record_flex(in_dir, ci_dir, print), record_gas(in_dir, print)]
    names = sorted({t.split(" ")[0] for r in recs for t in r["tables"]})

    def got_at(t):
        d = ci_dir if t == bc.CI_TABLE else in_dir
        p = os.path.join(d, t + ".csv")
        return ex.header_value(p, "Retrieved: ").split(" (UTC)")[0] if os.path.exists(p) else "not on this machine"
    facts = table_facts(names)
    for t in names:
        facts[t]["retrieved"] = how_soon_built(t) if t in ("large_load_waits", "large_load_statements") else got_at(t)
    doc = dict(what="ERW: the worked decision records of /internal/decisions, made from real rows (chain 820). Modeled under the "
                    "stated assumptions; average carbon rates, not marginal; never savings.",
               built=run_at, built_by="warehouse/derived/decision_records.py",
               method="https://github.com/SamuelEnrique/erw/blob/main/docs/methods/decision_record.md",
               tables=facts, records=recs)
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(out + ".tmp", out)
    print(f"{os.path.basename(out)}: {len(recs)} records, bytes={os.path.getsize(out)}, built={run_at}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
