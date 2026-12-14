#!/usr/bin/env python3
"""Chain 900, part A: every figure of docs/accelerator/impact_pathway.md, printed from the tables the ERW holds.

Run from the data machine's checkout (the tables are in warehouse/output there):

    python runs/c900/impact_pathway.py [--root C:/Users/Shared/Documents/erw] > runs/c900/impact_pathway.out

Every printed line starts with its label (A1, A2, ...). The document quotes the labels. Nothing here is typed in but the
stated variables at the top (load factor, the displaced-rate cases, the ERW's share), and the grid-to-region mapping,
which is EPA's own (AVERT User Manual v4.3, Table 6, read from the copy saved on 10 December 2026 and again on
14 December 2026: https://www.epa.gov/system/files/documents/2024-04/avert_user_manual_v4_3.pdf).
Standard library and pandas only. No model is called.
"""
import argparse
import itertools
import json
import os

import pandas as pd

# ---- the stated variables (each is a choice, printed with every figure that uses it) ----
LOAD_FACTOR = 0.80            # a large load's energy over its nameplate GW across a year
GW = 1.0
HOURS = 8760
AVG_YEAR = "2025"             # the latest whole year of EIA-930's hourly intensity held
AVERT_YEAR = "2023"           # the latest year EPA publishes AVERT rates for
SHARES = (0.01, 0.10, 1.00)   # the ERW's share of a decision, shown at three values, never assumed
GIGATON = 1e9                 # t CO2 a year

# the seven grids EIA-930 reports as one balancing authority each, and the AVERT region of the state wholly in it
# (AVERT User Manual v4.3, Table 6, "State apportionment in AVERT regions, based on electricity sales in 2018")
GRIDS = {
    "ERCOT": ("eia930:ERCO", "avert:texas", "Texas: 86% of the state's sales in the Texas region (Table 6)"),
    "CAISO": ("eia930:CISO", "avert:california", "California: 100% California (Table 6)"),
    "SPP": ("eia930:SWPP", "avert:central", "Kansas: 100% Central; Oklahoma 95% Central (Table 6)"),
    "MISO": ("eia930:MISO", "avert:midwest", "Wisconsin: 100% Midwest; Illinois 35% Midwest, the MISO part (Table 6, footnote 40)"),
    "PJM": ("eia930:PJM", "avert:mid_atlantic", "Pennsylvania, New Jersey, Maryland: 100% Mid-Atlantic; Illinois 65%, the PJM part (Table 6, footnote 40)"),
    "NYISO": ("eia930:NYIS", "avert:new_york", "New York: 100% New York (Table 6)"),
    "ISO-NE": ("eia930:ISNE", "avert:new_england", "Massachusetts, Connecticut, Maine, New Hampshire, Rhode Island, Vermont: 100% New England (Table 6)"),
}


def read(root, table):
    path = os.path.join(root, "warehouse", "output", table + ".csv")
    n = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(path, skiprows=n, low_memory=False)  # header lines skipped by count, never comment='#'


def cov(root, table):
    c = pd.read_csv(os.path.join(root, "warehouse", "metadata", "coverage.csv"), dtype=str)
    r = c[c.table == table]
    if r.empty:
        return f"{table} (not yet in coverage.csv)"
    r = r.iloc[0]
    return f"{table} (license {r.license}; last run {r.last_run}; {r.ts_min[:10]} to {r.ts_max[:10]})"


def fmt(x, d=0):
    return f"{x:,.{d}f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    root = ap.parse_args().root
    out = []

    def say(label, text):
        out.append(f"{label} {text}")
        print(f"{label} {text}")

    mwh = GW * 1000 * HOURS * LOAD_FACTOR
    say("A0", f"stated: a {GW:g} GW load at a {LOAD_FACTOR:.0%} load factor uses {fmt(mwh)} MWh a year")

    # ---- 1a: the rates of each grid ----
    ci = read(root, "carbon_intensity_hourly")
    ci = ci[(ci.variable == "intensity_demand") & ci.ts_utc.str.startswith(AVG_YEAR)]
    av = read(root, "epa_avert_co2_rates_annual")
    av = av[av.ts_utc.str.startswith(AVERT_YEAR)]
    say("A1", f"tables: {cov(root, 'carbon_intensity_hourly')}; {cov(root, 'epa_avert_co2_rates_annual')}")
    rates = {}
    for g, (ba, region, why) in GRIDS.items():
        x = ci[ci.entity == ba].value
        u = av[(av.entity == region) & (av.variable == "co2_rate_avoided_uniform_ee")].value
        if x.empty or u.empty:
            say("A2", f"{g}: not held (average hours {len(x)}, AVERT rows {len(u)})")
            continue
        rates[g] = (x.mean(), float(u.iloc[0]), len(x))
        say("A2", f"{g}: average {fmt(x.mean(), 1)} kg/MWh (mean of {len(x):,} hours of {AVG_YEAR}, {ba} intensity_demand); "
                  f"marginal {fmt(float(u.iloc[0]), 1)} kg/MWh (AVERT {AVERT_YEAR} uniform EE rate, {region}; {why})")

    # each pair: the tons a year one GW moves by being sited in the lower grid rather than the higher
    pairs = []
    for a, b in itertools.combinations(rates, 2):
        da = abs(rates[a][0] - rates[b][0]) * mwh / 1000
        dm = abs(rates[a][1] - rates[b][1]) * mwh / 1000
        lo_a = a if rates[a][0] < rates[b][0] else b
        lo_m = a if rates[a][1] < rates[b][1] else b
        pairs.append((a, b, da, lo_a, dm, lo_m))
    pairs.sort(key=lambda p: -p[4])
    for a, b, da, lo_a, dm, lo_m in pairs:
        turn = "" if lo_a == lo_m else "; the lower grid differs by rate"
        say("A3", f"{a} or {b}: {fmt(da)} t a year at the average rate (lower: {lo_a}); {fmt(dm)} t at the marginal rate (lower: {lo_m}){turn}")
    dms = sorted(p[4] for p in pairs)
    das = sorted(p[2] for p in pairs)
    med = lambda v: (v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2)
    say("A4", f"over the {len(pairs)} pairs, per GW a year: marginal smallest {fmt(dms[0])} t, median {fmt(med(dms))} t, largest {fmt(dms[-1])} t; "
              f"average smallest {fmt(das[0])} t, median {fmt(med(das))} t, largest {fmt(das[-1])} t")
    turns = [p for p in pairs if p[3] != p[5]]
    say("A5", f"pairs whose lower grid differs between the two rates: {len(turns)} of {len(pairs)}"
              + (": " + ", ".join(f"{p[0]}/{p[1]}" for p in turns) if turns else ""))

    # ---- 1b: the four worked records on Decisions, both rates ----
    wa = json.load(open(os.path.join(root, "site", "data", "decisions", "worked.json"), encoding="utf-8"))
    wm = json.load(open(os.path.join(root, "site", "data", "decisions", "worked_marginal.json"), encoding="utf-8"))
    say("B0", f"files: site/data/decisions/worked.json (built {wa['built']}) and worked_marginal.json (built {wm['built']}), by {wa['built_by']}")
    for ra, rm in zip(wa["records"], wm["records"]):
        k = ra["kind"]
        if k == "battery":
            for oa, om in zip(ra["options"], rm["options"]):
                say("B1", f"record 1, {ra['mw']} MW {ra['hours']}-hour battery at {oa['hub']}: {fmt(oa['t_avoided_per_mw'] * ra['mw'])} t avoided at the average rate; "
                          f"{fmt(om['t_avoided_per_mw'] * ra['mw'])} t at the marginal rate (negative: added)")
        elif k == "load":
            mo = [m for m in ra["options"]]
            months = None
            for rec, lab in ((ra, "average"), (rm, "marginal")):
                ms = rec["intensity"]["months"]
                # the record's window: the twelve months of its prices (November 2025 to October 2026)
                months = [f"{y}-{m:02d}" for y, m in [(2025, 11), (2025, 12)] + [(2026, i) for i in range(1, 11)]]
                t = {g["grid"]: sum(ms[g["grid"]][m][4] for m in months) * rec["mw"] / 1000 for g in mo}
                hrs = {g["grid"]: sum(ms[g["grid"]][m][5] for m in months) for g in mo}
                say("B2", f"record 2, {rec['mw']} MW flat load, {lab} rate: ERCOT {fmt(t['ercot'])} t, CAISO {fmt(t['caiso'])} t "
                          f"over {hrs['ercot']:,} common hours; CAISO less ERCOT {fmt(t['caiso'] - t['ercot'])} t")
        elif k == "flexible":
            for lab, rec in (("average", ra), ("marginal", rm)):
                a, b = rec["options"]
                say("B3", f"record 3, {a['mw']} MW flexible load in CAISO's curtailment hours, {lab} rate: flexible {fmt(a['t_co2'], 1)} t "
                          f"({fmt(a['kg_per_mwh'], 1)} kg/MWh), flat {fmt(b['t_co2'], 1)} t ({fmt(b['kg_per_mwh'], 1)} kg/MWh); flat less flexible {fmt(b['t_co2'] - a['t_co2'], 1)} t")
        elif k == "gas":
            p = ra["plant"]
            months = [f"{y}-{m:02d}" for y, m in [(2025, 11), (2025, 12)] + [(2026, i) for i in range(1, 11)]]
            ld = next(r for r in wa["records"] if r["kind"] == "load")
            ldm = next(r for r in wm["records"] if r["kind"] == "load")
            # chain 870 (part D): the page's default is EIA's tested fleet rate where the file holds it; the new unit is the other choice
            heats = ([("EIA's tested fleet rate, the page's default", p["fleet"]["heat_rate_btu_per_kwh"])] if p.get("fleet") else []) + \
                    [("EIA AEO2026 new aeroderivative, the other choice", p["heat_rate_btu_per_kwh"])]
            for hlab, heat in heats:
                kg_gas = heat / 1000 * ra["co2"]["kg_per_mmbtu"]  # kg per MWh: MMBtu per MWh x kg per MMBtu
                for lab, rec in (("average", ld), ("marginal", ldm)):
                    ms = rec["intensity"]["months"]["ercot"]
                    hrs = sum(ms[m][1] for m in months)
                    grid_t = sum(ms[m][0] for m in months) * ra["mw"] / 1000
                    gas_t = kg_gas * ra["mw"] * hrs / 1000
                    say("B4", f"record 4, {ra['mw']} MW in Texas, {lab} rate, {hlab} ({heat:,} Btu/kWh, {fmt(kg_gas, 1)} kg/MWh): "
                              f"the grid {fmt(grid_t)} t over {hrs:,} hours; gas on site {fmt(gas_t)} t; gas less grid {fmt(gas_t - grid_t)} t")

    # ---- 1c: curtailed energy held, and a stated displaced rate ----
    cm = read(root, "iso_curtailment_monthly")
    say("C0", f"table: {cov(root, 'iso_curtailment_monthly')}")
    rate = lambda region, var: float(av[(av.entity == region) & (av.variable == var)].value.iloc[0])
    curt = {}
    for ent, g, region in (("caiso:ISO", "CAISO", "avert:california"), ("spp:SPP", "SPP", "avert:central")):
        for fuel, var in (("solar", "co2_rate_avoided_utility_pv"), ("wind", "co2_rate_avoided_onshore_wind")):
            x = cm[(cm.entity == ent) & (cm.variable == f"curtailed_{fuel}_mwh") & cm.ts_utc.str.startswith("2025")]
            v = x.value.sum()
            curt[(g, fuel)] = (v, len(x), rate(region, var), rate(region, "co2_rate_avoided_uniform_ee"))
            say("C1", f"{g} {fuel} curtailed in 2025: {fmt(v)} MWh ({len(x)} months); AVERT {AVERT_YEAR} {var.replace('co2_rate_avoided_', '')} rate "
                      f"{region} {fmt(curt[(g, fuel)][2], 1)} kg/MWh, uniform {fmt(curt[(g, fuel)][3], 1)} kg/MWh")
    hsl = read(root, "ercot_wind_solar_hsl_daily")
    say("C2", f"ERCOT: {cov(root, 'ercot_wind_solar_hsl_daily')}; variables {sorted(hsl.variable.unique())[:6]}; "
              f"ERCOT publishes no curtailment figure, and no whole year is held: not counted below")
    tot_mwh = sum(v[0] for v in curt.values())
    t_low = 0.0
    t_base = sum(v[0] * v[2] for v in curt.values()) / 1000
    t_high = sum(v[0] * v[3] for v in curt.values()) / 1000
    say("C3", f"CAISO and SPP curtailed {fmt(tot_mwh)} MWh in 2025. Used in full, displacing at the stated rate: low 0 t "
              f"(the energy taken by a load that would not otherwise exist), base {fmt(t_base)} t (AVERT's rate for the resource), "
              f"high {fmt(t_high)} t (AVERT's uniform rate, as if delivered flat)")

    # ---- 1d: the battery's default case at both rates ----
    for g in ("ercot", "caiso"):
        key = f"{g}|foresight|4"
        ba = json.load(open(os.path.join(root, "site", "data", "battery_carbon.json"), encoding="utf-8"))
        bm = json.load(open(os.path.join(root, "site", "data", "battery_carbon_marginal.json"), encoding="utf-8"))
        if key not in ba["cases"] or key not in bm["cases"]:
            say("D1", f"{g}: {key} not in the battery files")
            continue
        s = f"{ba['default']['rte']}|{ba['default']['cycles']}"
        a = ba["cases"][key]["summary"][s]["t_avoided_per_mw"] * 100
        m = bm["cases"][key]["summary"][s]["t_avoided_per_mw"] * 100
        say("D1", f"battery, {g.upper()}, 100 MW 4-hour, foresight, {ba['default']['rte']}% round trip, {ba['default']['cycles']} cycle a day, "
                  f"{ba['cases'][key]['months'][0]} to {ba['cases'][key]['months'][-1]}: {fmt(a)} t avoided at the average rate; {fmt(m)} t at the marginal rate (negative: added)")

    # ---- 2: how many such decisions a year ----
    ll = read(root, "ercot_large_load_status")
    say("E0", f"table: {cov(root, 'ercot_large_load_status')}")
    last = ll.ts_utc.max()
    for v in ("approved_to_energize_mw", "observed_simultaneous_peak_mw"):
        r = ll[(ll.variable == v) & (ll.ts_utc == last)]
        say("E1", f"ERCOT {v} at {last[:10]}: {fmt(r.value.iloc[0])} MW ({r.source_url.iloc[0]})")
    sub = ll[ll.variable.str.startswith("new_submissions")].sort_values("ts_utc")
    for _, r in sub.iterrows():
        say("E2", f"ERCOT {r.variable} as of {r.ts_utc[:10]}: {fmt(r.value)} ({r.source_url}; {r.get('x_month_as_written', '')})")
    a0 = ll[(ll.variable == "approved_to_energize_mw")].sort_values("ts_utc")
    d0, d1 = pd.Timestamp(a0.ts_utc.iloc[0]), pd.Timestamp(a0.ts_utc.iloc[-1])
    per_year = (a0.value.iloc[-1] - a0.value.iloc[0]) / ((d1 - d0).days / 365.25)
    say("E3", f"ERCOT approved to energize: {fmt(a0.value.iloc[0])} MW at {d0.date()}, {fmt(a0.value.iloc[-1])} MW at {d1.date()}: "
              f"{fmt(per_year)} MW a year over the {(d1 - d0).days} days")
    ercot_gw_year = per_year / 1000
    ercot_requests_gw = float(sub[sub.variable == "new_submissions_mw"].value.iloc[-1]) / 1000 if len(sub) else float("nan")

    q = read(root, "interconnection_queue_summary")
    say("F0", f"table: {cov(root, 'interconnection_queue_summary')} (LBNL, Queued Up 2026 edition, requests through 2025)")
    for g in ("caiso", "ercot", "spp", "miso", "pjm", "nyiso", "isone", "us"):
        x = q[(q.entity == f"queue:{g}:all") & (q.variable == "active_mw_parts_battery")]
        if len(x):
            say("F1", f"battery MW active in the queue, {g}: {fmt(x.value.iloc[-1])} MW ({x.ts_utc.iloc[-1][:10]})")
    years = ("2022", "2023", "2024", "2025")
    entered = {}
    for g in ("caiso", "ercot", "spp", "miso", "pjm", "nyiso", "isone", "us"):
        x = q[(q.entity == f"queue:{g}:battery") & (q.variable == "mw_entered") & q.ts_utc.str[:4].isin(years)]
        by = {y: float(x[x.ts_utc.str.startswith(y)].value.sum()) for y in years}
        entered[g] = sum(by.values()) / len(years)
        say("F2", f"standalone battery MW entering the queue, {g}: " + ", ".join(f"{y} {fmt(v)}" for y, v in by.items())
                  + f"; mean {fmt(entered[g])} MW a year")
    say("F3", f"US: {fmt(entered['us'] / 100)} batteries of 100 MW a year entered the queues, on the mean of {years[0]} to {years[-1]}")

    # ---- 3: low, base, high, and the gigaton ----
    say("G0", "stated: tons per decision low, base, high = the smallest, median and largest marginal pair difference (A4); "
              "decisions a year = GW sited; the ERW's share s is a variable, shown at " + ", ".join(f"{x:g}" for x in SHARES))
    per = {"low": dms[0], "base": med(dms), "high": dms[-1]}
    for lab, gw in (("ERCOT's approvals to energize, a year (E3)", ercot_gw_year), ("ERCOT's recent requests, once (E2)", ercot_requests_gw)):
        for case, t in per.items():
            say("G1", f"{lab}: {gw:,.1f} GW x {fmt(t)} t per GW = {fmt(gw * t)} t a year at s = 1; "
                      + ", ".join(f"s = {x:g}: {fmt(gw * t * x)} t" for x in SHARES[:-1]))
    for case, t in per.items():
        say("G2", f"a gigaton a year at the {case} tons per GW ({fmt(t)} t): {fmt(GIGATON / t)} GW of large load a year sited by the ERW at s = 1; "
                  + ", ".join(f"at s = {x:g}: {fmt(GIGATON / t / x)} GW" for x in SHARES[:-1]))
    rec1 = [r for r in wa["records"] if r["kind"] == "battery"][0]
    rec1m = [r for r in wm["records"] if r["kind"] == "battery"][0]
    dav = abs(rec1["options"][0]["t_avoided_per_mw"] - rec1["options"][1]["t_avoided_per_mw"]) * rec1["mw"]
    dmg = abs(rec1m["options"][0]["t_avoided_per_mw"] - rec1m["options"][1]["t_avoided_per_mw"]) * rec1m["mw"]
    n_batt = entered["us"] / 100
    say("G3", f"battery: the choice between record 1's two hubs moves {fmt(dmg)} t a year at the marginal rate, {fmt(dav)} t at the average; "
              f"x {fmt(n_batt)} batteries of 100 MW a year (F3) = {fmt(dmg * n_batt)} to {fmt(dav * n_batt)} t a year at s = 1; "
              f"a gigaton a year at the marginal figure: {fmt(GIGATON / dmg)} such decisions a year")
    say("G4", f"curtailed energy of CAISO and SPP in 2025, used in full: low 0, base {fmt(t_base)}, high {fmt(t_high)} t a year at s = 1; "
              f"a gigaton a year is {fmt(GIGATON / t_base)} times the base")

    return out


if __name__ == "__main__":
    main()
