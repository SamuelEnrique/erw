"""Chain 920, Part AG, route 1: answer the twenty questions of questions_ag.md (q601 to q620) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q601.csv to q620.csv,
their .py and .do files, and answersAG.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ag.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(601, 621)]

def _verdicts():
    """Each table's ERW verdict: the last column of docs/licenses.md's table headed | Table | Publishers | Verdict today |."""
    import re
    v, on = {}, False
    for l in open(os.path.join(HERE, "..", "..", "..", "licenses.md"), encoding="utf-8"):
        if l.startswith("| Table | Publishers | Verdict today |"):
            assert l.rstrip().endswith("| ERW verdict |"), l
            on = True
            continue
        if on and not l.startswith("|"):
            break
        m = re.match(r"\| `([a-z0-9_]+)` \|", l) if on else None
        if m:
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            assert len(c) == 9 and m.group(1) not in v, l[:80]
            v[m.group(1)] = c[-1]
    assert len(v) > 100, len(v)
    return v


VERDICT = _verdicts()


def read(table, usecols=None, chunks=False):
    """B.read, for a table whose ERW verdict is public; any other table stops the build."""
    if VERDICT.get(table) != "public":
        raise SystemExit(f"refused: the ERW verdict of {table} in docs/licenses.md is {VERDICT.get(table, 'not listed')!r}, not public")
    return B.read(table, usecols=usecols, chunks=chunks)

ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


MONTH = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
GRID = {"caiso": "California's grid (CAISO)", "ercot": "Texas's grid (ERCOT)", "isone": "New England's grid (ISO-NE)", "miso": "the Midcontinent grid (MISO)",
        "nyiso": "New York's grid (NYISO)", "pjm": "PJM (the Mid-Atlantic and Midwest)", "spp": "the Southwest Power Pool (SPP)"}
TERR = {"corsica": "Corsica", "french_guiana": "French Guiana", "guadeloupe": "Guadeloupe", "iles_du_ponant": "the Ponant islands",
        "martinique": "Martinique", "reunion": "Réunion", "saint_barthelemy": "Saint Barthélemy", "saint_martin": "Saint Martin",
        "saint_pierre_miquelon": "Saint Pierre and Miquelon"}
REGION = {"scotland": "Scotland", "yorkshire_humber": "Yorkshire and the Humber", "east_of_england": "the East of England", "wales": "Wales"}


def main():
    import calendar
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    # ================= GA. The grid at home
    # ---------------- q601: Texas's reserve bought (refused as asked: 2023 not held)
    T = "ercot_as_quantities"
    aq = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    assert set(aq.unit) == {"MW"} and set(aq.variable) == {"quantity_mw_plan"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.entity.split(":")[1].lower(), r.ts_utc) for r in aq.itertuples()]
    spec = [["mean", f"mean_mw_{k}", k] for k in ("rrs", "ecrs", "nspin", "regup", "regdn")] + [["count", "hours_rrs", "rrs"]]
    f = answer("q601", "Did Texas buy more or less power held in reserve in 2026 than in 2023?", "", spec, rows, [T],
               "Refused as asked: the table holds ERCOT's day-ahead ancillary service plan for 960 hours of September and October 2026 only (what "
               "ERCOT's public reports site keeps); 2023 is not held, nor the whole of 2026, and the plan is what ERCOT means to buy, not what it "
               "bought. Held: each product's mean planned MW over the hours held.")
    set_("q601", f, "first_hour", min(aq.ts_utc)); set_("q601", f, "last_hour", max(aq.ts_utc))
    A["q601"]["sentence"] = (f"Refused as asked: only {f['hours_rrs']:.0f} hours of September and October 2026 are held, so 2023 cannot be set beside it. Held: "
                             f"over those hours ERCOT planned to buy {f['mean_mw_rrs']:,.0f} MW of responsive reserve an hour on average, "
                             f"{f['mean_mw_nspin']:,.0f} MW of non-spinning reserve and {f['mean_mw_ecrs']:,.0f} MW of its contingency reserve (ECRS).")

    # ---------------- q602: Britain's capacity it can count on
    T = "desnz_uk_derated_capacity_annual"; T2 = "desnz_uk_plant_loads_annual"
    dc = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(dc.unit) == {"MW"}
    dc = dc[dc.variable == "derated_capacity"]
    pl = read(T2, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []
    for r in dc[dc.entity == "desnz_cap:all:total"].itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "all_y", r.ts_utc[:4]))
        if r.ts_utc[:4] in ("2010", "2015", "2025"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"all_{r.ts_utc[:4]}", r.ts_utc[:4]))
    for e, ro in (("desnz_cap:all:total_renewables", "ren"), ("desnz_cap:all:total_fossil_fuels", "fos"), ("desnz_cap:mpp:total", "mpp")):
        r = dc[(dc.entity == e) & (dc.ts_utc.str[:4] == "2025")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, "2025"))
    r = pl[(pl.entity == "desnz_pl:uk") & (pl.variable == "max_load") & (pl.ts_utc.str[:4] == "2025")].iloc[0]
    assert r.unit == "MW"; rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, "maxload", "2025"))
    sh = pl[(pl.entity == "desnz_pl:uk") & (pl.variable == "max_demand_share_of_capacity")]
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, "share_y", r.ts_utc[:4]) for r in sh.itertuples()]
    r = sh[sh.ts_utc.str[:4] == "2025"].iloc[0]; rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, "share_2025", "2025"))
    spec = [["val", f"derated_all_mw_{y}", f"all_{y}"] for y in ("2010", "2015", "2025")]
    spec += [["argmax", "derated_all_max_year", "all_y"], ["max", "derated_all_max_mw", "all_y"], ["val", "derated_renewables_mw_2025", "ren"],
             ["val", "derated_fossil_mw_2025", "fos"], ["val", "derated_mpp_mw_2025", "mpp"], ["val", "uk_max_load_mw_2025", "maxload"],
             ["ratio", "derated_all_over_max_load_2025", "derated_all_mw_2025", "uk_max_load_mw_2025"], ["val", "max_demand_share_pct_2025", "share_2025"],
             ["argmax", "max_demand_share_max_year", "share_y"], ["count", "max_demand_share_years", "share_y"]]
    f = answer("q602", "How much of Britain's power plant capacity can its grid count on at the winter peak?", "", spec, rows, [T, T2],
               "DESNZ's de-rated capacity (DUKES table 5.7), all companies, MW: each plant's capacity scaled down for what it can be counted on to give "
               "(wind by 0.43, solar by 0.17, small hydro by 0.365, DESNZ's note; other plants as DESNZ gives them). Installed capacity is not in the "
               "table, so no share of it is given. Beside it, the UK's maximum load in DESNZ's year (table 5.10) and DESNZ's own share: that load over "
               "the major power producers' de-rated capacity. The UK, not Great Britain alone, in both tables.")
    set_("q602", f, "max_demand_share_first_year", min(sh.ts_utc.str[:4]))
    v25 = float(sh[sh.ts_utc.str[:4] == "2025"].value.iloc[0]); ea = sh[(sh.ts_utc.str[:4] < "2025") & (sh.value >= v25)]
    hs = max(ea.ts_utc.str[:4]); set_("q602", f, "share_highest_since_year", hs); set_("q602", f, "share_that_year", float(ea[ea.ts_utc.str[:4] == hs].value.iloc[0]))
    A["q602"]["sentence"] = (f"DESNZ counts {f['derated_all_mw_2025'] / 1000:.1f} GW of the UK's plants as reliable at the peak in 2025 (de-rated capacity), "
                             f"{f['derated_all_over_max_load_2025']:.2f} times the year's highest load of {f['uk_max_load_mw_2025'] / 1000:.1f} GW, and down from "
                             f"{f['derated_all_mw_2010'] / 1000:.1f} GW in 2010; the load was {f['max_demand_share_pct_2025']:.0f}% of the major producers' de-rated "
                             f"capacity, against a high of {sh.value.max():.0f}% in {f['max_demand_share_max_year']}.")

    # ---------------- q603: the grid closest to its capacity at its peak
    T = "grid_peak_vs_capacity"
    gp = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_at"])
    rows = []
    for r in gp.itertuples():
        gr = r.entity.split(":")[1]
        if r.variable == "peak_to_capacity":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "ptc", gr)); rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"ptc_{gr}", gr))
        if gr == "pjm" and r.variable in ("peak_demand_mw", "capacity_mw"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"pjm_{r.variable}", r.x_at if isinstance(r.x_at, str) else ""))
        if gr == "caiso" and r.variable == "capacity_over_peak_pct":
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "caiso_cop", gr))
    grids = sorted({r_["label"] for r_ in rows if r_["role"] == "ptc"})
    spec = [["val", f"peak_to_capacity_{g_}", f"ptc_{g_}"] for g_ in grids]
    spec += [["argmax", "highest_grid", "ptc"], ["argmin", "lowest_grid", "ptc"], ["val", "peak_mw_pjm", "pjm_peak_demand_mw"],
             ["val", "capacity_mw_pjm", "pjm_capacity_mw"], ["val", "capacity_over_peak_pct_caiso", "caiso_cop"]]
    f = answer("q603", "Which American grid came closest to the limit of its capacity at its peak this year?", "", spec, rows, [T],
               "2025, the one year the table holds (2026 is not held): each of seven grid operators' highest hour of demand (EIA-930) over the net summer "
               "capacity of the generators in its balancing area (EIA-860M, August 2026 vintage). Solar, wind and storage count at their summer "
               "ratings, and imports are not counted, so the ratio is not a planner's reserve margin; a grid near 1 is not short of power by it.")
    set_("q603", f, "peak_hour_pjm", [r_["label"] for r_ in rows if r_["role"] == "pjm_peak_demand_mw"][0])
    A["q603"]["sentence"] = (f"PJM: at its highest hour of 2025 ({f['peak_mw_pjm'] / 1000:.0f} GW) demand reached {100 * f['peak_to_capacity_pjm']:.0f}% of the "
                             f"net summer capacity of its generators, ahead of New York ({100 * f['peak_to_capacity_nyiso']:.0f}%) and New England "
                             f"({100 * f['peak_to_capacity_isone']:.0f}%); California's peak was {100 * f['peak_to_capacity_caiso']:.0f}% of its capacity.")

    # ---------------- q604: Britain's gas power stations, how hard they ran
    T = "desnz_uk_plant_loads_annual"
    lf = pl[pl.variable == "load_factor"]; assert set(lf.unit) == {"pct"}
    cc = lf[lf.entity == "desnz_pl:ccgt"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "ccgt_y", r.ts_utc[:4]) for r in cc.itertuples()]
    for y in ("2010", "2015", "2025"):
        r = cc[cc.ts_utc.str[:4] == y].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"ccgt_{y}", y))
    for e, ro in (("desnz_pl:nuclear", "nuc"), ("desnz_pl:all_plant", "all")):
        r = lf[(lf.entity == e) & (lf.ts_utc.str[:4] == "2025")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, "2025"))
    spec = [["val", f"ccgt_lf_{y}", f"ccgt_{y}"] for y in ("2010", "2015", "2025")]
    spec += [["argmax", "ccgt_max_year", "ccgt_y"], ["max", "ccgt_max", "ccgt_y"], ["argmin", "ccgt_min_year", "ccgt_y"], ["min", "ccgt_min", "ccgt_y"],
             ["val", "nuclear_lf_2025", "nuc"], ["val", "all_plant_lf_2025", "all"]]
    f = answer("q604", "How hard did Britain's gas power stations run in 2025, against ten years before?", "", spec, rows, [T],
               "DESNZ's plant load factor (DUKES table 5.10) of the major power producers' combined cycle gas turbine stations (CCGT), the UK: the "
               "electricity they made as a share of what they could have made running all year at full capacity. Smaller producers' gas plants are "
               "not in it.")
    set_("q604", f, "ccgt_first_year", min(cc.ts_utc.str[:4]))
    A["q604"]["sentence"] = (f"Less hard: the UK's big gas power stations ran at {f['ccgt_lf_2025']:.0f}% of their full capacity over 2025, against "
                             f"{f['ccgt_lf_2015']:.0f}% in 2015 and {f['ccgt_lf_2010']:.0f}% in 2010; the lowest year since 1996 was 2024 ({f['ccgt_min']:.1f}%), the "
                             f"highest {f['ccgt_max_year']} ({f['ccgt_max']:.0f}%).")

    # ---------------- q605: Texas's new capacity to 2030
    T = "ercot_cdr_units"
    cu = read(T, usecols=["entity_id", "name", "capacity_mw", "status", "status_date", "x_fuel", "x_cdr_status"])
    cu["cap"] = pd.to_numeric(cu.capacity_mw, errors="coerce").fillna(0.0)
    def grp(x):
        return {"GAS": "gas", "STORAGE": "storage", "DIESEL": "diesel"}.get(x) or ("solar" if x.startswith("SOLAR") else "wind" if x.startswith("WIND") else x.lower())
    cu["g"] = cu.x_fuel.map(grp)
    pn = cu[cu.status == "planned"]; opn = cu[cu.status == "operating"]
    rows = [row(T, r.entity_id, "capacity_mw", (r.status_date if isinstance(r.status_date, str) else ""), r.cap, f"p_{r.g}", r.name) for r in pn.itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", (r.status_date if isinstance(r.status_date, str) else ""), r.cap, "p_all", r.name) for r in pn.itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", (r.status_date if isinstance(r.status_date, str) else ""), r.cap, "o_all", r.name) for r in opn.itertuples()]
    rows += [row(T, r.entity_id, "capacity_mw", (r.status_date if isinstance(r.status_date, str) else ""), r.cap, f"o_{r.g}", r.name) for r in opn[opn.g.isin(["gas", "storage"])].itertuples()]
    spec = [["sum", f"planned_mw_{g_}", f"p_{g_}"] for g_ in sorted(pn.g.unique())]
    spec += [["sum", "planned_mw_total", "p_all"], ["count", "planned_units", "p_all"], ["share", "storage_share_pct", "planned_mw_storage", "planned_mw_total"],
             ["sum", "operating_mw_total", "o_all"], ["sum", "operating_mw_gas", "o_gas"], ["sum", "operating_mw_storage", "o_storage"]]
    f = answer("q605", "How much new generating capacity does Texas's grid expect to add by 2030, and of what kind?", "", spec, rows, [T],
               "ERCOT's Capacity, Demand and Reserves report of December 2025 (the newest held): the units it lists as planned (every status beginning PLAN; "
               "projects that meet ERCOT's planning conditions, not every request in its queue), installed MW, by ERCOT's fuel: solar (SOLAR-O, -W and "
               "-FW), storage, wind (WIND-O, -C and -P), gas and diesel. Their in-service dates fall from 2025 to 2029; one storage unit has no date "
               "and is counted. A unit's MW is not what it gives at the peak.")
    dts = pn.status_date.dropna().astype(str).str[:4]
    set_("q605", f, "planned_first_year", min(dts)); set_("q605", f, "planned_last_year", max(dts)); set_("q605", f, "planned_no_date", float(pn.status_date.isna().sum()))
    A["q605"]["sentence"] = (f"ERCOT's December 2025 report lists {f['planned_mw_total'] / 1000:.1f} GW of planned units, in service by {f['planned_last_year']} (one undated): "
                             f"solar {f['planned_mw_solar'] / 1000:.1f} GW, batteries {f['planned_mw_storage'] / 1000:.1f} GW, wind {f['planned_mw_wind'] / 1000:.1f} GW "
                             f"and gas {f['planned_mw_gas'] / 1000:.1f} GW, beside {f['operating_mw_total'] / 1000:.0f} GW operating.")

    # ================= GB. America's plants and fuel
    # ---------------- q606: uranium mills and plants working
    T = "eia_uranium_facilities"
    uf = read(T)
    rows = [row(T, r.entity_id, "facility", "2026-04-01T00:00:00Z", 1, "all", r.name) for r in uf.itertuples()]
    rows += [row(T, r.entity_id, "facility", "2025-01-01T00:00:00Z", 1, "op25", r.name) for r in uf[uf.x_status_2025 == "operating"].itertuples()]
    q2 = uf[uf.x_status_second_quarter_2026 == "operating"]
    rows += [row(T, r.entity_id, "facility", "2026-04-01T00:00:00Z", 1, "op26", r.name) for r in q2.itertuples()]
    rows += [row(T, r.entity_id, "facility", "2026-04-01T00:00:00Z", 1, "sb26", r.name) for r in uf[uf.x_status_second_quarter_2026 == "standby"].itertuples()]
    rows += [row(T, r.entity_id, "facility", "2026-04-01T00:00:00Z", 1, "mill", r.name) for r in uf[uf.x_kind == "mill"].itertuples()]
    rows += [row(T, r.entity_id, "facility", "2026-04-01T00:00:00Z", 1, "mill26", r.name) for r in q2[q2.x_kind == "mill"].itertuples()]
    rows += [row(T, r.entity_id, "x_capacity", "2026-04-01T00:00:00Z", float(r.x_capacity), "isrcap", r.name) for r in q2[q2.x_kind == "isr"].itertuples()]
    spec = [["count", "facilities", "all"], ["count", "operating_2025", "op25"], ["count", "operating_2026q2", "op26"], ["count", "standby_2026q2", "sb26"],
            ["count", "mills", "mill"], ["count", "mills_operating_2026q2", "mill26"], ["sum", "isr_operating_capacity_lb_2026q2", "isrcap"]]
    f = answer("q606", "How many of America's uranium mills and processing plants are working?", "", spec, rows, [T],
               "EIA's Domestic Uranium Production Report, tables 3 and 4: the 24 conventional mills, heap leach and in-situ recovery (ISR) plants it "
               "lists, by EIA's own status for the year 2025 and for the second quarter of 2026 (the newest quarter given; the third and fourth are "
               "empty). An ISR plant's capacity is pounds of U3O8 a year as EIA prints it, not its output; a mill's is tons of ore a day.")
    A["q606"]["sentence"] = (f"{f['operating_2026q2']:.0f} of the {f['facilities']:.0f} listed were operating in the second quarter of 2026, against "
                             f"{f['operating_2025']:.0f} in 2025; {f['standby_2026q2']:.0f} stood on standby, and of the {f['mills']:.0f} mills only one ran "
                             f"(White Mesa, Utah).")

    # ---------------- q607: the state whose capacity grew most since 2015
    T = "eia_state_capacity_annual"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[ch.entity.str.endswith(":TOT:ALL") & ch.ts_utc.str[:4].isin(["2015", "2024"])])
    sc = pd.concat(parts); assert set(sc.unit) == {"MW"}
    sc = sc.assign(st=sc.entity.str.split(":").str[1], y=sc.ts_utc.str[:4])
    pv = sc.pivot(index="st", columns="y", values="value")
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.st}_{r.y}", r.st) for r in sc.itertuples() if r.st in ("TX", "US", "DC")]
    ss = pv.drop(index="US")
    for s_, r in ss.iterrows():
        rows.append(row(T, f"eia_state_capacity:{s_}:TOT:ALL", "net_summer_capacity_change", "2024-01-01T00:00:00Z", r["2024"] - r["2015"], "gro", s_))
        rows.append(row(T, f"eia_state_capacity:{s_}:TOT:ALL", "net_summer_capacity_change_pct", "2024-01-01T00:00:00Z", 100 * (r["2024"] / r["2015"] - 1), "pct", s_))
        if s_ != "DC":
            rows.append(row(T, f"eia_state_capacity:{s_}:TOT:ALL", "net_summer_capacity_change_pct", "2024-01-01T00:00:00Z", 100 * (r["2024"] / r["2015"] - 1), "pct_s", s_))
    spec = [["argmax", "most_mw_state", "gro"], ["max", "most_mw", "gro"], ["argmax", "most_pct_state", "pct"], ["max", "most_pct", "pct"],
            ["argmax", "most_pct_state_ex_dc", "pct_s"], ["max", "most_pct_ex_dc", "pct_s"], ["count", "areas", "gro"],
            ["val", "tx_mw_2015", "TX_2015"], ["val", "tx_mw_2024", "TX_2024"], ["val", "us_mw_2015", "US_2015"], ["val", "us_mw_2024", "US_2024"],
            ["val", "dc_mw_2015", "DC_2015"], ["val", "dc_mw_2024", "DC_2024"], ["pct", "most_mw_pct", "tx_mw_2024", "tx_mw_2015"],
            ["diff", "tx_gain", "tx_mw_2024", "tx_mw_2015"], ["diff", "us_gain", "us_mw_2024", "us_mw_2015"], ["share", "tx_share_of_us_growth_pct", "tx_gain", "us_gain"]]
    f = answer("q607", "Which state's power plant capacity grew the most since 2015?", "", spec, rows, [T],
               "EIA's state electricity profiles, net summer capacity of all producers and all sources (<state>:TOT:ALL), 2015 against 2024 (the newest "
               "year held), the 50 states and DC; the US line is used only as the whole. Growth in MW and in percent; DC, not a state and with a base "
               "of 21 MW, is set aside for the fastest in percent.")
    assert f["most_mw_state"] == "TX"
    set_("q607", f, "states_fell", float((ss["2024"] < ss["2015"]).sum()))
    A["q607"]["sentence"] = (f"Texas, by far: its plants' capacity grew by {f['most_mw'] / 1000:.1f} GW from 2015 to 2024 ({f['most_mw_pct']:+.0f}%), "
                             f"{f['tx_share_of_us_growth_pct']:.0f}% of the whole country's growth; the fastest in percent was South Dakota "
                             f"({f['most_pct_ex_dc']:+.0f}%), and {f['states_fell']:.0f} states ended with less.")

    # ---------------- q608: electricity lost on the way to customers
    T = "eia861_operational_data"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"], chunks=True):
        parts.append(ch[ch.ts_utc.str[:4].isin(["2015", "2025"]) & ch.variable.isin(["energy_losses", "retail_sales", "total_disposition"])])
    eo = pd.concat(parts); assert set(eo.unit) == {"MWh"}
    eo = eo.assign(y=eo.ts_utc.str[:4])
    rep = set(zip(eo[eo.variable == "energy_losses"].y, eo[eo.variable == "energy_losses"].entity))
    rows = []
    for r in eo.itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.y}", r.entity))
        if (r.y, r.entity) in rep and r.variable in ("energy_losses", "retail_sales"):
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"rep_{r.variable}_{r.y}", r.entity))
    spec = []
    for y in ("2015", "2025"):
        spec += [["sum", f"losses_mwh_{y}", f"energy_losses_{y}"], ["count", f"utilities_with_losses_{y}", f"energy_losses_{y}"],
                 ["sum", f"retail_mwh_{y}", f"retail_sales_{y}"], ["sum", f"disp_mwh_{y}", f"total_disposition_{y}"],
                 ["share", f"losses_of_disposition_pct_{y}", f"losses_mwh_{y}", f"disp_mwh_{y}"],
                 ["sum", f"rep_losses_{y}", f"rep_energy_losses_{y}"], ["sum", f"rep_retail_{y}", f"rep_retail_sales_{y}"]]
    f = answer("q608", "How much of the electricity American utilities handle is lost on the way to their customers?", "", spec, rows, [T],
               "EIA-861's operational data, every utility and state row: energy_losses summed, against retail sales plus losses (what left the utilities "
               "toward customers), and against total disposition, which counts power sold between utilities once for each seller. Fewer utilities "
               "report losses in 2025 (1,349 rows) than in 2015 (1,931): the share is also taken over only the rows that report losses. Losses as "
               "utilities report them, lines and transformers together; a power marketer has none.")
    for y in ("2015", "2025"):
        set_("q608", f, f"losses_share_pct_{y}", 100 * f[f"losses_mwh_{y}"] / (f[f"retail_mwh_{y}"] + f[f"losses_mwh_{y}"]))
        set_("q608", f, f"losses_share_reporting_pct_{y}", 100 * f[f"rep_losses_{y}"] / (f[f"rep_retail_{y}"] + f[f"rep_losses_{y}"]))
    A["q608"]["sentence"] = (f"About 6%: utilities reported {f['losses_mwh_2025'] / 1e6:.0f} TWh lost in 2025, "
                             f"{f['losses_share_reporting_pct_2025']:.1f}% of what the reporting utilities sent toward their customers "
                             f"({f['losses_share_reporting_pct_2015']:.1f}% in 2015).")

    # ---------------- q609: crude oil America's refineries ran
    T = "eia_refinery_inputs_monthly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "node"], chunks=True):
        parts.append(ch[ch.entity.isin(["eia_refinery_inputs:MCRRIUS1", "eia_refinery_inputs:MCRRIUS2"])])
    ri = pd.concat(parts)
    m1 = ri[ri.entity == "eia_refinery_inputs:MCRRIUS1"]; m2 = ri[ri.entity == "eia_refinery_inputs:MCRRIUS2"]
    assert set(m1.unit) == {"kbbl"} and set(m2.unit) == {"kbbl/d"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "d_all", r.ts_utc[:7]) for r in m2.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "m2026", r.ts_utc[:7]) for r in m1[m1.ts_utc.str[:4] == "2026"].itertuples()]
    r = m2[m2.ts_utc.str[:7] == "2026-07"].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "d_2026_07", "2026-07"))
    spec = [["count", "months_2026", "m2026"], ["argmax", "max_month", "d_all"], ["max", "max_kbd", "d_all"], ["val", "kbd_2026_07", "d_2026_07"]]
    for y in ("2019", "2025", "2026"):
        s = m1[(m1.ts_utc.str[:4] == y) & (m1.ts_utc.str[5:7].astype(int) <= 7)]; assert len(s) == 7, y
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"jj_{y}", r.ts_utc[:7]) for r in s.itertuples()]
        days = sum(calendar.monthrange(int(y), i)[1] for i in range(1, 8))
        spec += [["sum", f"kbbl_jan_jul_{y}", f"jj_{y}"], ["scale", f"kbd_jan_jul_{y}", f"kbbl_jan_jul_{y}", 1 / days]]
    spec += [["pct", "pct_2026_on_2019", "kbd_jan_jul_2026", "kbd_jan_jul_2019"], ["pct", "pct_2026_on_2025", "kbd_jan_jul_2026", "kbd_jan_jul_2025"]]
    f = answer("q609", "How much crude oil did America's refineries run in 2026, against 2019?", "", spec, rows, [T],
               "EIA's U.S. refinery and blender net input of crude oil (MCRRIUS1, thousand barrels a month), January to July of each year (2026 holds "
               "those seven months only), over the days of those months. The highest single month is from the per-day series (MCRRIUS2), 2005 to "
               "July 2026. Crude run, not what the refineries made.")
    set_("q609", f, "first_month", min(m2.ts_utc.str[:7]))
    A["q609"]["sentence"] = (f"The same as before the pandemic: {f['kbd_jan_jul_2026'] / 1000:.2f} million barrels a day from January to July 2026, against "
                             f"{f['kbd_jan_jul_2019'] / 1000:.2f} million in the same months of 2019 and {f['kbd_jan_jul_2025'] / 1000:.2f} million in 2025; the "
                             f"most in any month since 2005 was June 2018 ({f['max_kbd'] / 1000:.2f} million).")

    # ---------------- q610: the part of Britain making the most renewable power
    T = "desnz_regional_renewables_annual"
    rr = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(rr.unit) == {"MWh"}
    tt = rr[rr.entity.str.endswith(":total")].assign(reg=lambda d: d.entity.str.split(":").str[1])
    t25 = tt[(tt.ts_utc.str[:4] == "2025") & ~tt.reg.isin(["england", "uk", "other_sites"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "reg", r.reg) for r in t25.itertuples()]
    o_ = t25.sort_values("value", ascending=False)
    rows.append(row(T, o_.iloc[0].entity, "generation", o_.iloc[0].ts_utc, o_.iloc[0].value, "top", o_.iloc[0].reg))
    rows.append(row(T, o_.iloc[1].entity, "generation", o_.iloc[1].ts_utc, o_.iloc[1].value, "second", o_.iloc[1].reg))
    for e, y, ro in (("desnz_re:uk:total", "2025", "uk"), ("desnz_re:scotland:total", "2015", "sco15"), ("desnz_re:scotland:onshore_wind", "2025", "scow")):
        r = rr[(rr.entity == e) & (rr.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, y))
    spec = [["argmax", "top_region", "reg"], ["val", "top_mwh_2025", "top"], ["val", "second_mwh_2025", "second"],
            ["argmax", "second_region", "second"], ["val", "uk_mwh_2025", "uk"], ["share", "top_share_pct", "top_mwh_2025", "uk_mwh_2025"],
            ["count", "regions", "reg"], ["val", "scotland_mwh_2015", "sco15"], ["val", "scotland_onshore_wind_mwh_2025", "scow"]]
    f = answer("q610", "Which part of Britain makes the most electricity from renewables?", "", spec, rows, [T],
               "DESNZ's Regional Renewable Statistics, generation from all renewables (each area's total line), 2025: Scotland, Wales, Northern Ireland "
               "and England's nine regions, against the UK's total. Generation not allotted to an area (other sites) is left out. Where a wind farm sits "
               "at sea DESNZ allots it to the area it lands its power in.")
    A["q610"]["sentence"] = (f"Scotland: {f['top_mwh_2025'] / 1e6:.1f} TWh from renewables in 2025, {f['top_share_pct']:.0f}% of the UK's "
                             f"{f['uk_mwh_2025'] / 1e6:.1f} TWh, more than half of it ({f['scotland_onshore_wind_mwh_2025'] / 1e6:.1f} TWh) from wind on land; "
                             f"Yorkshire and the Humber came second with {f['second_mwh_2025'] / 1e6:.1f} TWh.")

    # ================= GC. Europe and its edges
    # ---------------- q611: Belgium's gas
    T = "statbel_be_electricity_production_annual"
    be = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(be.unit) == {"MWh"}
    rows = []
    for e, ro in (("statbel_gep:be:natural_gas:natural_gas", "gas"), ("statbel_gep:be:total", "total")):
        for y in ("2018", "2025"):
            r = be[(be.entity == e) & (be.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}_{y}", y))
    for e, ro in (("statbel_gep:be:nuclear_energy:nuclear_energy", "nuc"), ("statbel_gep:be:renewables_and_biofuels:solar_photovoltaic", "sol")):
        r = be[(be.entity == e) & (be.ts_utc.str[:4] == "2025")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, "2025"))
    spec = []
    for y in ("2018", "2025"):
        spec += [["val", f"gas_mwh_{y}", f"gas_{y}"], ["val", f"total_mwh_{y}", f"total_{y}"], ["share", f"gas_share_pct_{y}", f"gas_mwh_{y}", f"total_mwh_{y}"]]
    spec += [["val", "nuclear_mwh_2025", "nuc"], ["val", "solar_mwh_2025", "sol"]]
    f = answer("q611", "How much of Belgium's electricity came from gas in the newest year held, against ten years before?", "", spec, rows, [T],
               "Statbel's gross electricity production, natural gas over the total, 2025 (the newest year) against 2018, the first year the table holds: "
               "ten years before is not held. Gross production, including what the plants use themselves; blast furnace and other made gases are "
               "not counted as natural gas.")
    set_("q611", f, "first_year", min(be.ts_utc.str[:4]))
    A["q611"]["sentence"] = (f"About a fifth: gas made {f['gas_mwh_2025'] / 1e6:.1f} TWh of Belgium's {f['total_mwh_2025'] / 1e6:.1f} TWh in 2025 "
                             f"({f['gas_share_pct_2025']:.0f}%), against {f['gas_mwh_2018'] / 1e6:.1f} TWh ({f['gas_share_pct_2018']:.0f}%) in 2018, the first year "
                             f"held; ten years before is not held.")

    # ---------------- q612: Denmark's imports
    T = "dst_dk_electricity_supply_annual"
    dk = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(dk.unit) == {"MWh"}
    rows = []
    for r in dk[dk.variable.isin(["electricity_imports", "electricity_total_supply"])].itertuples():
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_y", r.ts_utc[:4]))
    for y in ("2015", "2025"):
        for v_, ro in (("electricity_imports", "imp"), ("electricity_total_supply", "sup"), ("electricity_production", "prod")):
            r = dk[(dk.variable == v_) & (dk.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}_{y}", y))
    spec = []
    for y in ("2015", "2025"):
        spec += [["val", f"imports_mwh_{y}", f"imp_{y}"], ["val", f"supply_mwh_{y}", f"sup_{y}"], ["val", f"production_mwh_{y}", f"prod_{y}"],
                 ["share", f"imports_share_supply_pct_{y}", f"imports_mwh_{y}", f"supply_mwh_{y}"]]
    f = answer("q612", "How much of the electricity Denmark uses does it bring in from abroad?", "", spec, rows, [T],
               "Statistics Denmark's energy account (ENE1HT): imports over total supply, which is production plus imports. Exports are not in the "
               "table, so what Denmark used is not held: the share is of supply, and much of what comes in may pass on to other countries.")
    imp = dk[dk.variable == "electricity_imports"].set_index(dk[dk.variable == "electricity_imports"].ts_utc.str[:4]).value
    sup = dk[dk.variable == "electricity_total_supply"].set_index(dk[dk.variable == "electricity_total_supply"].ts_utc.str[:4]).value
    set_("q612", f, "max_share_year", str((imp / sup).idxmax()))
    A["q612"]["sentence"] = (f"Imports were {f['imports_share_supply_pct_2025']:.0f}% of the power on Denmark's grid in 2025 ({f['imports_mwh_2025'] / 1e6:.1f} TWh "
                             f"beside {f['production_mwh_2025'] / 1e6:.1f} TWh made at home), the highest share in the table, against "
                             f"{f['imports_share_supply_pct_2015']:.0f}% in 2015; exports are not held, so the share of what Denmark itself used is not known.")

    # ---------------- q613: Serbia's thermal plants
    T = "sors_serbia_electricity_annual"
    rs = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(rs.unit) == {"MWh"} and set(rs.ts_utc.str[:4]) == {"2024"}
    rows = []
    for e, v_, ro in (("sors:rs:total", "gross_production", "tot"), ("sors:rs:thermal", "gross_production", "th"), ("sors:rs:chp", "gross_production", "chp"),
                      ("sors:rs:hydro", "gross_production", "hy"), ("sors:rs:total", "imports", "imp"), ("sors:rs:total", "exports", "exp")):
        r = rs[(rs.entity == e) & (rs.variable == v_)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, ro, "2024"))
    rows += [row(T, r_["entity"], r_["variable"], r_["ts_utc"], r_["value"], "thchp", "2024") for r_ in rows if r_["role"] in ("th", "chp")]
    spec = [["val", "gross_mwh_2024", "tot"], ["val", "thermal_mwh", "th"], ["sum", "thermal_chp_mwh", "thchp"], ["val", "hydro_mwh", "hy"],
            ["share", "thermal_share_pct_2024", "thermal_mwh", "gross_mwh_2024"], ["share", "thermal_chp_share_pct_2024", "thermal_chp_mwh", "gross_mwh_2024"],
            ["share", "hydro_share_pct_2024", "hydro_mwh", "gross_mwh_2024"], ["val", "imports_mwh_2024", "imp"], ["val", "exports_mwh_2024", "exp"]]
    f = answer("q613", "How much of Serbia's electricity comes from coal, against ten years ago?", "", spec, rows, [T],
               "SORS's energy balance of 2024, the one year the table holds (ten years ago is not held): gross production of the thermal power "
               "plants (Термоелектране) over the total, with and without the combined heat and power plants. The table does not name the plants' "
               "fuel, so 'coal' is not in it; the share is of thermal plants.")
    A["q613"]["sentence"] = (f"In part only: the table holds 2024 alone and does not name fuels. Serbia's thermal power plants made {f['thermal_share_pct_2024']:.0f}% "
                             f"of its {f['gross_mwh_2024'] / 1e6:.1f} TWh in 2024 ({f['thermal_chp_share_pct_2024']:.0f}% with the heat and power plants), water "
                             f"{f['hydro_share_pct_2024']:.0f}%.")

    # ---------------- q614: Åland's wind
    T = "asub_aland_electricity_annual"
    ax = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(ax.unit) == {"MWh"}
    rows = []
    w_ = ax[ax.entity == "asub:ax:wind"].set_index(ax[ax.entity == "asub:ax:wind"].ts_utc.str[:4]).value
    t_ = ax[ax.entity == "asub:ax:total"].set_index(ax[ax.entity == "asub:ax:total"].ts_utc.str[:4]).value
    for y in ("2005", "2015", "2025"):
        for e, ro in (("asub:ax:wind", "w"), ("asub:ax:total", "t")):
            r = ax[(ax.entity == e) & (ax.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}_{y}", y))
    r = ax[(ax.entity == "asub:ax:import_sweden") & (ax.ts_utc.str[:4] == "2025")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "se", "2025"))
    spec = []
    for y in ("2005", "2015", "2025"):
        spec += [["val", f"wind_mwh_{y}", f"w_{y}"], ["val", f"supply_mwh_{y}", f"t_{y}"], ["share", f"wind_share_pct_{y}", f"wind_mwh_{y}", f"supply_mwh_{y}"]]
    spec += [["val", "import_sweden_mwh_2025", "se"]]
    f = answer("q614", "How much of the Åland Islands' electricity comes from their own wind?", "", spec, rows, [T],
               "ASUB's table MI009: the islands' wind generation over their whole supply (production on the islands plus imports from Sweden and "
               "Finland), physical flows as ASUB counts them, not trade.")
    set_("q614", f, "max_share_year", str((w_ / t_).idxmax()))
    A["q614"]["sentence"] = (f"More than half: Åland's wind made {f['wind_share_pct_2025']:.0f}% of the islands' electricity in 2025 "
                             f"({f['wind_mwh_2025'] / 1000:.0f} of {f['supply_mwh_2025'] / 1000:.0f} GWh), against {f['wind_share_pct_2015']:.0f}% in 2015 and "
                             f"{f['wind_share_pct_2005']:.0f}% in 2005; most of the rest came by cable from Sweden.")

    # ---------------- q615: Czechia's regions
    T = "czso_cz_regional_electricity_annual"
    cz = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit", "x_region"])
    cz = cz[cz.variable == "gross_production"]; assert set(cz.unit) == {"MWh"}
    cz = cz.assign(code=cz.entity.str.split(":").str[1], item=cz.entity.str.split(":").str[2])
    rg = cz[(cz.item == "total") & (cz.code != "CZ")].sort_values("value", ascending=False)
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "reg", r.x_region) for r in rg.itertuples()]
    for i in range(3):
        r = rg.iloc[i]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"r{i + 1}", r.x_region))
    r = cz[(cz.code == "CZ") & (cz.item == "total")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "cz", r.x_region))
    r = cz[(cz.code == rg.iloc[0].code) & (cz.item == "steam")].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "steam", r.x_region))
    spec = [["count", "regions", "reg"], ["val", "cz_mwh_2024", "cz"], ["val", "top_steam_mwh", "steam"]]
    for i in range(3):
        spec += [["argmax", f"rank{i + 1}_region", f"r{i + 1}"], ["val", f"rank{i + 1}_mwh", f"r{i + 1}"]]
    spec += [["share", "top_share_pct", "rank1_mwh", "cz_mwh_2024"]]
    f = answer("q615", "Which region of Czechia makes the most electricity?", "", spec, rows, [T],
               "CZSO's Comparison of Regions 2025, table 14.101: gross electricity production by region, 2024 (the one year held), the 14 regions against "
               "Czechia. 'Steam plants' (parní elektrárny) are the table's own class; it does not name their fuel.")
    A["q615"]["sentence"] = (f"Ústí nad Labem (Ústecký): {f['rank1_mwh'] / 1e6:.1f} TWh in 2024, {f['top_share_pct']:.0f}% of Czechia's {f['cz_mwh_2024'] / 1e6:.1f} TWh, "
                             f"{f['top_steam_mwh'] / 1e6:.1f} TWh of it from steam plants; next came South Bohemia ({f['rank2_mwh'] / 1e6:.1f} TWh) and Vysočina ({f['rank3_mwh'] / 1e6:.1f} TWh), "
                             f"the two regions where all of Czechia's nuclear power is made.")

    # ================= GD. Far from home
    # ---------------- q616: Tajikistan's exports
    T = "stat_tj_tajikistan_electricity_annual"
    tj = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(tj.unit) == {"MWh"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "ex_y", r.ts_utc[:4]) for r in tj[tj.entity == "tajstat:tj:exports"].itertuples()]
    for e, ro in (("tajstat:tj:exports", "ex"), ("tajstat:tj:output", "out"), ("tajstat:tj:imports", "imp")):
        for y in ("2015", "2025"):
            r = tj[(tj.entity == e) & (tj.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{ro}_{y}", y))
    spec = []
    for y in ("2015", "2025"):
        spec += [["val", f"exports_mwh_{y}", f"ex_{y}"], ["val", f"output_mwh_{y}", f"out_{y}"], ["val", f"imports_mwh_{y}", f"imp_{y}"],
                 ["share", f"exports_share_pct_{y}", f"exports_mwh_{y}", f"output_mwh_{y}"]]
    spec += [["argmax", "max_exports_year", "ex_y"], ["max", "max_exports_mwh", "ex_y"]]
    f = answer("q616", "How much of the electricity Tajikistan makes does it sell abroad?", "", spec, rows, [T],
               "Tajikistan's statistics agency: exports over output, 2025 against 2015; imports beside. Its parts do not always add to its totals from "
               "2015 (the header's note); each figure is a line as published. Exports are a flow abroad, not all of them sales for money.")
    A["q616"]["sentence"] = (f"Nearly a quarter: Tajikistan sent {f['exports_mwh_2025'] / 1e6:.1f} billion kWh abroad in 2025, {f['exports_share_pct_2025']:.1f}% "
                             f"of the {f['output_mwh_2025'] / 1e6:.1f} billion it made, against {f['exports_share_pct_2015']:.0f}% in 2015; it brought in "
                             f"{f['imports_mwh_2025'] / 1e6:.1f} billion.")

    # ---------------- q617: Oman's use, how fast it grows
    T = "ncsi_oman_electricity_annual"
    om = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []
    for e, v_, ys in (("ncsi:om:total", "production", ("2023", "2025")), ("ncsi:om:total", "distribution", ("2023", "2025")),
                      ("ncsi:om:total", "connections", ("2023", "2025")), ("ncsi:om:solar", "production_by_source", ("2023", "2025")),
                      ("ncsi:om:gas", "production_by_source", ("2025",)), ("ncsi:om:total", "production_by_source", ("2025",))):
        for y in ys:
            r = om[(om.entity == e) & (om.variable == v_) & (om.ts_utc.str[:4] == y)].iloc[0]
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{e.split(':')[2]}_{v_}_{y}", y))
    spec = [["val", f"total_{v_}_{y}", f"total_{v_}_{y}"] for v_ in ("production", "distribution", "connections") for y in ("2023", "2025")]
    spec += [["pct", f"{v_}_pct_2025_on_2023", f"total_{v_}_2025", f"total_{v_}_2023"] for v_ in ("production", "distribution", "connections")]
    spec += [["val", "production_mwh_2025", "total_production_2025"], ["val", "solar_mwh_2023", "solar_production_by_source_2023"],
             ["val", "solar_mwh_2025", "solar_production_by_source_2025"], ["val", "gas_mwh_2025", "gas_production_by_source_2025"],
             ["val", "bysource_mwh_2025", "total_production_by_source_2025"], ["share", "gas_share_pct_2025", "gas_mwh_2025", "bysource_mwh_2025"]]
    f = answer("q617", "How fast is Oman's electricity use growing?", "", spec, rows, [T],
               "NCSI's Energy Statistics 2026, tables 11 and 12: the electricity distributed (what reached the networks' users) and produced, 2025 against "
               "2023, the first of the three years held; connections beside. Table 12's sources are rounded to 0.1 TWh.")
    A["q617"]["sentence"] = (f"Fast: the electricity Oman's networks delivered rose {f['distribution_pct_2025_on_2023']:.0f}% in two years, 2023 to 2025, and "
                             f"production {f['production_pct_2025_on_2023']:.0f}% to {f['production_mwh_2025'] / 1e6:.1f} TWh; solar doubled, from "
                             f"{f['solar_mwh_2023'] / 1e6:.1f} to {f['solar_mwh_2025'] / 1e6:.1f} TWh, while gas still made {f['gas_share_pct_2025']:.0f}%.")

    # ---------------- q618: Mauritius's sugar cane
    T = "statsmu_mauritius_electricity_annual"
    mu = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"])
    rows = []
    for v_, ys in (("generation_bagasse", ("2022", "2025")), ("generation_total", ("2022", "2025")), ("renewable_share", ("2025",)),
                   ("generation_coal", ("2025",)), ("generation_fuel_oil_diesel", ("2025",))):
        for y in ys:
            r = mu[(mu.variable == v_) & (mu.ts_utc.str[:4] == y)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{v_}_{y}", y))
    spec = [["val", f"{v_}_{y}", f"{v_}_{y}"] for v_, y in (("generation_bagasse", "2022"), ("generation_bagasse", "2025"), ("generation_total", "2022"),
                                                            ("generation_total", "2025"), ("generation_coal", "2025"), ("generation_fuel_oil_diesel", "2025"))]
    spec += [["share", f"bagasse_share_pct_{y}", f"generation_bagasse_{y}", f"generation_total_{y}"] for y in ("2022", "2025")]
    spec += [["val", "bagasse_mwh_2025", "generation_bagasse_2025"], ["val", "renewable_share_pct_2025", "renewable_share_2025"],
             ["share", "coal_share_pct_2025", "generation_coal_2025", "generation_total_2025"],
             ["share", "oil_share_pct_2025", "generation_fuel_oil_diesel_2025", "generation_total_2025"]]
    f = answer("q618", "How much of Mauritius's electricity comes from sugar cane?", "", spec, rows, [T],
               "Statistics Mauritius, generation from bagasse (the fibre left when sugar cane is crushed) over total generation, the Republic of "
               "Mauritius, 2025 against 2022, the first year the sources are held. The renewable share is the table's own.")
    A["q618"]["sentence"] = (f"About a twelfth: bagasse, the fibre left from crushed sugar cane, made {f['bagasse_mwh_2025'] / 1000:.0f} GWh in 2025, "
                             f"{f['bagasse_share_pct_2025']:.1f}% of Mauritius's electricity, against {f['bagasse_share_pct_2022']:.1f}% in 2022; fuel oil and "
                             f"diesel made {f['oil_share_pct_2025']:.0f}% and coal {f['coal_share_pct_2025']:.0f}%.")

    # ---------------- q619: France's islands and oil
    T = "edf_sei_islands_electricity_annual"
    ed = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(ed.unit) == {"MWh"}
    ed = ed.assign(ter=ed.entity.str.split(":").str[1], src=ed.entity.str.split(":").str[2], y=ed.ts_utc.str[:4])
    rows = []; spec = []
    for t_ in sorted(ed.ter.unique()):
        for y in (("2018", "2024") if t_ == "reunion" else ("2024",)):
            s = ed[(ed.ter == t_) & (ed.y == y)]
            for r in s[s.src.isin(["diesel", "oil_turbines"])].itertuples():
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"oil_{t_}_{y}", r.src))
            r = s[s.src == "total"].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"tot_{t_}_{y}", "total"))
            spec += [["sum", f"oilmwh_{t_}_{y}", f"oil_{t_}_{y}"], ["val", f"totmwh_{t_}_{y}", f"tot_{t_}_{y}"],
                     ["share", f"oil_share_pct_{y}_{t_}", f"oilmwh_{t_}_{y}", f"totmwh_{t_}_{y}"]]
    for y in ("2018", "2024"):
        for src in ("bioenergy", "coal"):
            r = ed[(ed.ter == "reunion") & (ed.y == y) & (ed.src == src)].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"re_{src}_{y}", y))
        spec += [["val", f"re_bio_{y}", f"re_bioenergy_{y}"], ["share", f"reunion_bio_share_pct_{y}", f"re_bio_{y}", f"totmwh_reunion_{y}"],
                 ["val", f"reunion_coal_mwh_{y}", f"re_coal_{y}"]]
    spec += [["scale", "reunion_oil_share_pct_2018", "oil_share_pct_2018_reunion", 1]]
    f = answer("q619", "Which of France's island territories leans most on oil for its electricity?", "", spec, rows, [T],
               "EDF SEI's net production by source on the French island grids, 2024 (the newest year held): oil is diesel engines plus oil-fired "
               "turbines, over each territory's supply total (Corsica's includes its cable links to Sardinia and Italy). Réunion is also given for "
               "2018, the first year held. The territories' own plants outside EDF's count are not in it.")
    set_("q619", f, "territories_all_oil_2024", float(sum(f[f"oil_share_pct_2024_{t_}"] >= 99.95 for t_ in ed.ter.unique())))
    A["q619"]["sentence"] = (f"The smallest: Saint Barthélemy and Saint Pierre and Miquelon ran on oil alone in 2024, Saint Martin "
                             f"{f['oil_share_pct_2024_saint_martin']:.0f}%; of the larger islands Martinique leaned most ({f['oil_share_pct_2024_martinique']:.0f}%). "
                             f"Réunion went the other way: oil {f['reunion_oil_share_pct_2018']:.0f}% in 2018, {f['oil_share_pct_2024_reunion']:.0f}% in 2024, as "
                             f"bioenergy rose from {f['reunion_bio_share_pct_2018']:.0f}% to {f['reunion_bio_share_pct_2024']:.0f}%.")

    # ---------------- q620: Fiji's water (refused as asked: no split by source)
    T = "fbos_fiji_electricity_annual"
    fj = read(T, usecols=["entity", "variable", "ts_utc", "value", "unit"]); assert set(fj.unit) == {"MWh"}
    fj = fj[(fj.entity == "fbos:fj:efl") & (fj.variable == "generation")]
    rows = []
    for y in ("2011", "2024"):
        r = fj[fj.ts_utc.str[:4] == y].iloc[0]; rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"g{y}", y))
    spec = [["val", "generation_mwh_2011", "g2011"], ["val", "generation_mwh_2024", "g2024"], ["pct", "pct_2024_on_2011", "generation_mwh_2024", "generation_mwh_2011"]]
    f = answer("q620", "How much of Fiji's electricity comes from water?", "", spec, rows, [T],
               "Refused as asked: the Fiji Bureau of Statistics' tables hold Energy Fiji Limited's units produced and sold, with no split by source, so "
               "water's share is not held. Held: the units produced, 2024 against 2011, the first year held.")
    A["q620"]["sentence"] = (f"Refused as asked: the table has no split by source. Held: Energy Fiji Limited produced {f['generation_mwh_2024'] / 1e6:.2f} TWh in 2024, "
                             f"{f['pct_2024_on_2011']:+.0f}% on 2011.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ag.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
                 f"# Careful: {a['careful']}"]
        for t in a["tables"]:
            for hh in meta[t][:3]:
                lines.append(f"# {t}: {hh[2:]}")
        import csv as _csv, io
        buf = io.StringIO()
        w_ = _csv.DictWriter(buf, fieldnames=["table", "entity", "variable", "ts_utc", "value", "role", "label"], lineterminator="\n")
        w_.writeheader()
        for r in CSVROWS[qid]:
            w_.writerow({kk: (repr(float(r[kk])) if kk == "value" else r[kk]) for kk in w_.fieldnames})
        with open(os.path.join(HERE, f"{qid}.csv"), "w", encoding="utf-8", newline="") as fh:
            fh.write("\n".join(lines) + "\n" + buf.getvalue())
        exp = {kk: (v if isinstance(v, str) else float(v)) for kk, v in B.compute(B.read_back(qid), a["spec"]).items()}
        for kk, v in exp.items():
            v0 = a["figures"][kk]
            assert (v == v0) if isinstance(v, str) else abs(v - float(v0)) <= 1e-6 * max(1, abs(v)), (qid, kk, v, v0)
        with open(os.path.join(HERE, f"{qid}.py"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(B.PY_TEMPLATE.format(qid=qid, question=a["question"], spec=json.dumps(a["spec"]), expected=json.dumps(exp, ensure_ascii=False), compute_body=B.compute_source()))
        with open(os.path.join(HERE, f"{qid}.do"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(B.do_file(qid, a["question"], a["spec"], exp, len(lines)))
    out = {"built": pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ"), "tables": meta, "answers": [A[k] for k in IDS]}
    with open(os.path.join(HERE, "answersAG.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
