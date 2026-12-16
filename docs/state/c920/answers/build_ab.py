"""Chain 920, Part AB, route 1: answer the twenty questions of questions_ab.md (q501 to q520) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q501.csv to q520.csv,
their .py and .do files, and answersAB.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ab.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(501, 521)]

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


COAL = {"BIT", "SUB", "LIG", "RC", "WC", "ANT", "SGC"}


def main():
    import collections
    import pandas as pd

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    def txt(s):
        return s.fillna("").astype(str)

    # ================= FA. Homes and fuel at home
    # ---------------- q501: homes sending rooftop solar power back to the grid
    T = "eia861_net_metering"
    nm = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_state"])
    y4 = nm.ts_utc.str[:4]
    nm = nm[nm.value.notna() & (((nm.variable == "photovoltaic_customers_residential") & (y4 <= "2020"))
                                | ((nm.variable == "photovoltaic_installations_residential") & (y4 >= "2021")))]
    nm = nm[nm.ts_utc.str[:4].isin(["2015", "2020", "2021", "2025"])]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"pv_{r.ts_utc[:4]}", r.x_state) for r in nm.itertuples()]
    spec = [["sum", f"pv_homes_{y}", f"pv_{y}"] for y in ("2015", "2020", "2021", "2025")]
    spec.append(["pct", "change_25_20", "pv_homes_2025", "pv_homes_2020"])
    f = answer("q501", "How many American homes send power from their own solar panels back to the grid, against five years ago?", "", spec, rows, [T],
               "EIA-861's net metering file, every utility in every state and territory, residential: the count of homes with solar panels on net metering. EIA counted "
               "customers to 2020 and installations from 2021 (its own change of heading; the table holds no 2020 count under the new heading), so 2025 is set against 2020 "
               "across that change and against 2021 within the new one. Homes on other arrangements (a buy-all, sell-all tariff, or none) are not in it.")
    s25 = nm[nm.ts_utc.str[:4] == "2025"].groupby("x_state").value.sum()
    f["top_state_homes_2025"] = float(s25.max()); f["ca_homes_2025"] = float(s25["CA"]); f["states_2025"] = float((s25 > 0).sum())
    A["q501"]["sentence"] = (f"In 2025 {f['pv_homes_2025'] / 1e6:.1f} million American homes sent power from their own solar panels back to the grid under net metering, "
                             f"against {f['pv_homes_2020'] / 1e6:.1f} million in 2020 and {f['pv_homes_2021'] / 1e6:.1f} million in 2021 (EIA's new count); "
                             f"California had {f['ca_homes_2025'] / 1e6:.1f} million of them.")

    # ---------------- q502: gas storage by state going into December
    T1, T2 = "eia_gas_storage_state_monthly", "eia_gas_storage_capacity_monthly"
    gs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    gs = gs[(gs.ts_utc.str[:7] == "2025-11") & gs.value.notna() & gs.entity.str.startswith("eia_gas_storage:SAO:")]
    code = gs.entity.str.split(":").str[2]
    gs = gs.assign(code=code)
    gs = gs[((code.str.len() == 3) & (code.str[0] == "S")) | (code == "NUS")]
    gc = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    gc = gc[(gc.variable == "working_capacity") & (gc.ts_utc.str[:7] == "2025-11") & gc.value.notna() & gc.entity.str.startswith("eia_gas_storage_capacity:NGA_EPG0_SACW0_")]
    gc = gc.assign(code=gc.entity.str.split("_").str[-2])
    sts = gs[gs.code != "NUS"]
    top = sts.loc[sts.value.idxmax(), "code"]
    assert top == "SMI", top
    rows = []
    for r in gs.itertuples():
        rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, "us_wg" if r.code == "NUS" else "st_wg", r.code))
        if r.code == top:
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, "top_wg", r.code))
    for r in gc[gc.code.isin(["NUS", top])].itertuples():
        rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, "us_wc" if r.code == "NUS" else "top_wc", r.code))
    spec = [["val", "us_working_gas", "us_wg"], ["val", "us_working_capacity", "us_wc"], ["share", "us_full_pct", "us_working_gas", "us_working_capacity"],
            ["val", "top_working_gas", "top_wg"], ["val", "top_capacity", "top_wc"], ["share", "top_full_pct", "top_working_gas", "top_capacity"],
            ["share", "top_share_pct", "top_working_gas", "us_working_gas"], ["count", "states_held", "st_wg"], ["sum", "sum_states_working_gas", "st_wg"],
            ["argmax", "top_state", "st_wg"]]
    f = answer("q502", "Which state stores the most natural gas for the winter, and how full was it going into December?", "", spec, rows, [T1, T2],
               "EIA: working gas in underground storage by state at the end of November 2025 (the month's row), MMcf, and the state's working capacity (design) the same "
               "month. 31 states hold storage; the states sum to the US row within 2 MMcf. End of November 2025 is the newest start of a December held; the table goes on to "
               "July 2026. Working gas is the gas that can be drawn; base gas stays in the ground.")
    A["q502"]["sentence"] = (f"Michigan stores the most: {f['top_working_gas'] / 1e6:.2f} trillion cubic feet of working gas at the end of November 2025, "
                             f"{f['top_full_pct']:.0f}% of its capacity and {f['top_share_pct']:.0f}% of the country's; the country's storage was {f['us_full_pct']:.0f}% full.")

    # ---------------- q503: natural gas as vehicle fuel
    T = "eia_gas_other_uses_state_annual"
    go = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    go = go[go.entity.isin(["eia_gas_other_uses:VDV:NUS", "eia_gas_other_uses:VGT:NUS"]) & go.ts_utc.str[:4].isin(["2024", "2014"]) & go.value.notna()]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, ("vehicle_" if ":VDV:" in r.entity else "delivered_") + r.ts_utc[:4], r.ts_utc[:4]) for r in go.itertuples()]
    spec = []
    for y in ("2024", "2014"):
        spec += [["val", f"vehicle_mmcf_{y}", f"vehicle_{y}"], ["val", f"delivered_mmcf_{y}", f"delivered_{y}"], ["share", f"vehicle_share_pct_{y}", f"vehicle_mmcf_{y}", f"delivered_mmcf_{y}"]]
    spec.append(["pct", "vehicle_change", "vehicle_mmcf_2024", "vehicle_mmcf_2014"])
    f = answer("q503", "How much natural gas do America's cars, buses and trucks run on?", "", spec, rows, [T],
               "EIA: natural gas consumed as vehicle fuel in the US, MMcf, against all gas delivered to consumers (homes, businesses, industry, power plants, vehicles), "
               "2024 and 2014. 2025 is held, but the table's header says the latest year may be partial (97 rows against 2024's 157), so 2024 is taken. Homes alone are not set "
               "against it here (homes' gas is another table's).")
    A["q503"]["sentence"] = (f"Very little: in 2024 vehicles ran on {f['vehicle_mmcf_2024'] / 1000:.1f} billion cubic feet of natural gas, {f['vehicle_share_pct_2024']:.2f}% of the gas "
                             f"delivered to consumers, against {f['vehicle_share_pct_2014']:.2f}% in 2014.")

    # ================= FB. Abroad
    # ---------------- q504: Finland's nuclear share
    T = "statfi_finland_electricity_monthly"
    fi = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    fi = fi[fi.variable.isin(["nuclear_power", "total_electricity_generation", "net_imports_of_electricity"]) & fi.value.notna()]
    fi = fi[fi.ts_utc.str[:4].between("2015", "2025")]
    TAG = {"nuclear_power": "nuc", "total_electricity_generation": "gen", "net_imports_of_electricity": "imp"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{TAG[r.variable]}_{r.ts_utc[:4]}", r.ts_utc[:7]) for r in fi.itertuples()]
    spec = []
    for y in range(2015, 2026):
        spec += [["sum", f"nuclear_mwh_{y}", f"nuc_{y}"], ["sum", f"gen_mwh_{y}", f"gen_{y}"], ["share", f"nuclear_share_pct_{y}", f"nuclear_mwh_{y}", f"gen_mwh_{y}"],
                 ["sum", f"net_imports_mwh_{y}", f"imp_{y}"], ["count", f"months_{y}", f"nuc_{y}"]]
    f = answer("q504", "How much of Finland's electricity comes from nuclear power now, against before its newest reactor opened?", "", spec, rows, [T],
               "Statistics Finland: nuclear power and total electricity generation, MWh, the twelve months of each year 2015 to 2025, and net imports. Olkiluoto 3, the newest "
               "reactor, began regular production in April 2023 (a date the table does not hold: it is the operator's, and the step in 2023 shows it); 2022 is the last full year "
               "before it. The share is of Finland's own generation, not of its use.")
    for y in range(2015, 2026):
        assert f[f"months_{y}"] == 12
    A["q504"]["sentence"] = (f"Nuclear made {f['nuclear_share_pct_2025']:.1f}% of Finland's electricity in 2025, against {f['nuclear_share_pct_2022']:.1f}% in 2022, the last year before "
                             f"its newest reactor; its net imports fell from {f['net_imports_mwh_2022'] / 1e6:.1f} TWh to {f['net_imports_mwh_2025'] / 1e6:.1f} TWh.")

    # ---------------- q505: Canada's gas to the US
    T = "cer_gas_trade"
    cg = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    cg = cg[(cg.entity == "cer_gas_trade:CA") & (cg.variable == "exports") & cg.value.notna()]
    n_ = cg.groupby(cg.ts_utc.str[:4]).size()
    cg = cg[cg.ts_utc.str[:4].isin(n_[n_ == 12].index)]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.ts_utc[:4]) for r in cg.itertuples()]
    spec = [["sum", "exports_mcf_2025", "y2025"], ["sum", "exports_mcf_2015", "y2015"], ["pct", "change_25_15", "exports_mcf_2025", "exports_mcf_2015"]]
    f = answer("q505", "How much natural gas does Canada send the US, against ten years ago?", "", spec, rows, [T],
               "Canada Energy Regulator: Canada's pipeline exports of natural gas to the US (the CA row: the three US border regions sum to it), Mcf, each full year 2010 to 2025; "
               "2010 is the first year held. Canada's small LNG exports are a separate row and are not added. The US's own use is not set against it here.")
    ys = cg.groupby(cg.ts_utc.str[:4]).value.sum()
    f["exports_mcf_max"] = float(ys.max()); f["exports_max_year"] = float(ys.idxmax()); f["exports_mcf_min"] = float(ys.min()); f["exports_min_year"] = float(ys.idxmin())
    f["years_held"] = float(len(ys))
    assert ys.idxmax() == min(ys.index) == "2010"
    A["q505"]["sentence"] = (f"Canada sent the US {f['exports_mcf_2025'] / 1e9:.2f} trillion cubic feet of natural gas in 2025, {f['change_25_15']:.0f}% more than in 2015 "
                             f"and close to {f['exports_max_year']:.0f}'s {f['exports_mcf_max'] / 1e9:.2f}, the first year held and the most.")

    # ---------------- q506: Sweden's exports
    T1, T2 = "eurostat_electricity_trade_annual", "scb_sweden_electricity_monthly"
    et = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    et = et[(et.entity == "eurostat_elec_trade:SE:TOTAL") & et.ts_utc.str[:4].isin(["2024", "2014"]) & et.variable.isin(["exports", "imports"])]
    sc = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    sc = sc[sc.variable.isin(["sum_of_supply", "import"]) & sc.ts_utc.str[:4].isin(["2024", "2014"]) & sc.value.notna()]
    rows = [row(T1, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in et.itertuples()]
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, f"scb_{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:7]) for r in sc.itertuples()]
    spec = []
    for y in ("2024", "2014"):
        spec += [["val", f"exports_mwh_{y}", f"exports_{y}"], ["val", f"imports_mwh_{y}", f"imports_{y}"], ["diff", f"net_exports_mwh_{y}", f"exports_mwh_{y}", f"imports_mwh_{y}"],
                 ["sum", f"supply_{y}", f"scb_sum_of_supply_{y}"], ["sum", f"scb_import_{y}", f"scb_import_{y}"], ["diff", f"generation_mwh_{y}", f"supply_{y}", f"scb_import_{y}"],
                 ["share", f"net_exports_share_pct_{y}", f"net_exports_mwh_{y}", f"generation_mwh_{y}"]]
    f = answer("q506", "Does Sweden make more electricity than it uses, and how much does it sell abroad?", "", spec, rows, [T1, T2],
               "Eurostat: Sweden's electricity exports and imports with all partners, MWh, 2024 (the newest year held) and 2014. Statistics Sweden: the sum of supply less "
               "imports, the twelve months, as Sweden's own generation (net). Net exports over generation is the share of what Sweden makes that it sells abroad on balance.")
    A["q506"]["sentence"] = (f"Yes: in 2024 Sweden sold {f['net_exports_mwh_2024'] / 1e6:.1f} TWh more electricity abroad than it bought, {f['net_exports_share_pct_2024']:.0f}% of what "
                             f"it made, against {f['net_exports_share_pct_2014']:.0f}% in 2014.")

    # ---------------- q507: Kenya's geothermal
    T = "epra_kenya_electricity_annual"
    ke = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ke = ke[ke.variable.isin(["capacity_total_installed_geothermal", "capacity_total_installed_total", "capacity_total_installed_hydro"])]
    FY = {"2023": "2024", "2024": "2025", "2025": "2026"}
    TG = {"capacity_total_installed_geothermal": "geo", "capacity_total_installed_total": "total", "capacity_total_installed_hydro": "hydro"}
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{TG[r.variable]}_{FY[r.ts_utc[:4]]}", "30 June " + FY[r.ts_utc[:4]]) for r in ke.itertuples()]
    spec = []
    for fy in ("2024", "2025", "2026"):
        spec += [["val", f"geo_mw_{fy}", f"geo_{fy}"], ["val", f"total_mw_{fy}", f"total_{fy}"], ["val", f"hydro_mw_{fy}", f"hydro_{fy}"],
                 ["share", f"geo_share_pct_{fy}", f"geo_mw_{fy}", f"total_mw_{fy}"]]
    f = answer("q507", "How much of Kenya's electricity comes from the heat under the ground?", "", spec, rows, [T],
               "EPRA (Kenya's regulator): installed capacity by technology as at 30 June 2024, 2025 and 2026, MW, all of it (the interconnected grid, captive plants and "
               "off-grid). Refused in part: generation by technology is not held, so the share is of capacity, not of the power made; geothermal plants run nearly all the "
               "time, so their share of the power made is larger, but no table held says by how much.")
    A["q507"]["sentence"] = (f"Refused as to the power made: generation is not held. Of Kenya's capacity, geothermal is {f['geo_share_pct_2026']:.0f}% "
                             f"({f['geo_mw_2026']:.0f} MW of {f['total_mw_2026']:.0f} MW at 30 June 2026), more than hydropower's {f['hydro_mw_2026']:.0f} MW.")

    # ---------------- q508: Britain's interconnectors
    T = "desnz_uk_interconnector_flows_annual"
    ic = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    y4 = ic.ts_utc.str[:4]
    a_ = ic[(ic.entity == "desnz_ic:uk_total") & ic.variable.isin(["imports", "exports", "net_imports"]) & y4.isin(["2025", "2015"])]
    b_ = ic[(ic.variable == "net_imports") & (y4 == "2025") & (ic.entity != "desnz_ic:uk_total")]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in a_.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "link_" + r.entity.split(":")[1], r.entity.split(":")[1]) for r in b_.itertuples()]
    spec = [[("val"), f"{v}_mwh_{y}", f"{v}_{y}"] for y in ("2025", "2015") for v in ("imports", "exports", "net_imports")]
    spec += [["val", f"net_imports_mwh_2025_{k}", f"link_{k}"] for k in sorted(b_.entity.str.split(":").str[1])]
    spec.append(["ratio", "imports_over_exports_2025", "imports_mwh_2025", "exports_mwh_2025"])
    # extended for Y7 (kept in round Y26): France's net imports every year, the UK's imports and exports every year, each link's imports in 2025
    c_ = ic[(ic.entity == "desnz_ic:france") & (ic.variable == "net_imports")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"fr_net_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in c_.itertuples()]
    spec += [["val", f"fr_net_{y}", f"fr_net_{y}"] for y in sorted(c_.ts_utc.str[:4])]
    d_ = ic[(ic.entity == "desnz_ic:uk_total") & ic.variable.isin(["imports", "exports"])]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"uk_{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in d_.itertuples()]
    spec += [["val", f"uk_{v}_{y}", f"uk_{v}_{y}"] for v, y in sorted(zip(d_.variable, d_.ts_utc.str[:4]))]
    e_ = ic[(ic.variable == "imports") & (y4 == "2025") & (ic.entity != "desnz_ic:uk_total")]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, "imp25_" + r.entity.split(":")[1], r.entity.split(":")[1]) for r in e_.itertuples()]
    spec += [["val", f"imports_2025_{k}", f"imp25_{k}"] for k in sorted(e_.entity.str.split(":").str[1])]
    f = answer("q508", "Does Britain now buy more electricity from its neighbours than it sells them?", "", spec, rows, [T],
               "DESNZ, Digest of UK Energy Statistics table 5.13: the UK's imports, exports and net imports over all its interconnectors, MWh, 2025 and 2015, and each link's "
               "net imports in 2025 (negative: the UK sends more than it takes). The transfers within the UK are not counted with the links abroad.")
    A["q508"]["sentence"] = (f"Yes: in 2025 the UK bought {f['imports_mwh_2025'] / 1e6:.1f} TWh of electricity over its undersea cables and sold {f['exports_mwh_2025'] / 1e6:.1f} TWh; "
                             f"{f['net_imports_mwh_2025_france'] / 1e6:.1f} TWh of the {f['net_imports_mwh_2025'] / 1e6:.1f} TWh it took on balance came from France.")

    # ---------------- q509: Dutch wind and sun
    T = "cbs_netherlands_electricity_monthly"
    nl = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    nl = nl[nl.variable.isin(["net_wind", "net_solar", "net_production", "net_natural_gas"]) & nl.value.notna()]
    yy = nl.ts_utc.str[:4]; mm = nl.ts_utc.str[5:7].astype(int)
    TN = {"net_wind": "wind", "net_solar": "solar", "net_production": "tot", "net_natural_gas": "gas"}
    rows = []
    for y, part in (("2026", "jj"), ("2021", "jj"), ("2025", "year"), ("2020", "year")):
        sel = nl[(yy == y) & ((mm <= 7) if part == "jj" else True)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{TN[r.variable]}_{y}_{part}", r.ts_utc[:7]) for r in sel.itertuples()]
    spec = []
    for y, part in (("2026", "jj"), ("2021", "jj"), ("2025", "year"), ("2020", "year")):
        k = f"{y}_{part}"
        spec += [["sum", f"wind_{k}", f"wind_{k}"], ["sum", f"solar_{k}", f"solar_{k}"], ["sum", f"tot_{k}", f"tot_{k}"], ["sum", f"gas_{k}", f"gas_{k}"],
                 ["count", f"months_{k}", f"tot_{k}"],
                 ["share", f"wind_share_pct_{k}", f"wind_{k}", f"tot_{k}"], ["share", f"solar_share_pct_{k}", f"solar_{k}", f"tot_{k}"],
                 ["share", f"gas_share_pct_{k}", f"gas_{k}", f"tot_{k}"]]
    f = answer("q509", "How much of the Netherlands' electricity comes from wind and sun now, against five years ago?", "", spec, rows, [T],
               "Statistics Netherlands (CBS), the electricity balance: net production from wind (onshore and offshore) and sun, and from natural gas, over all net production, "
               "January to July of 2026 (July the newest month held) and of 2021, and the full years 2025 and 2020. 2026's months are provisional (CBS's status). A share of "
               "the months to July is set only against the same months of another year: sun makes most in summer.")
    for y, part in (("2026", "jj"), ("2021", "jj"), ("2025", "year"), ("2020", "year")):
        k = f"{y}_{part}"
        assert f[f"months_{k}"] == (7 if part == "jj" else 12)
        f[f"wind_sun_share_pct_{k}"] = f[f"wind_share_pct_{k}"] + f[f"solar_share_pct_{k}"]
    A["q509"]["sentence"] = (f"From January to July 2026 wind and sun made {f['wind_sun_share_pct_2026_jj']:.0f}% of the Netherlands' electricity, against "
                             f"{f['wind_sun_share_pct_2021_jj']:.0f}% in the same months of 2021, and more than natural gas's {f['gas_share_pct_2026_jj']:.0f}%.")

    # ================= FC. The plants
    # ---------------- q510: how plants are cooled
    T = "eia860_cooling_systems"
    cs = read(T, usecols=["entity_id", "status", "x_plant_code", "x_cooling_type_1", "x_water_type_code"])
    cs = cs[cs.status == "operating"]
    ct1 = txt(cs.x_cooling_type_1).replace("", "blank"); wtc = txt(cs.x_water_type_code).replace("", "blank")
    pc_ = txt(cs.x_plant_code).str.replace(r"\.0$", "", regex=True)
    rows = []
    for e, p, c, w in zip(cs.entity_id, pc_, ct1, wtc):
        rows.append(row(T, e, "x_cooling_type_1", "", 1, f"type_{c}", p))
        rows.append(row(T, e, "x_water_type_code", "", 1, f"water_{w}", p))
    plants = sorted(set(pc_)); once = sorted(set(p for p, c in zip(pc_, ct1) if c in ("ON", "OC", "OS")))
    rows += [row(T, "eia860_plant:" + p, "x_plant_code", "", 1, "plant", p) for p in plants]
    rows += [row(T, "eia860_plant:" + p, "x_plant_code", "", 1, "plant_once", p) for p in once]
    spec = [["count", f"systems_type_{c}", f"type_{c}"] for c in sorted(set(ct1))] + [["count", f"systems_water_{w}", f"water_{w}"] for w in sorted(set(wtc))]
    spec += [["count", "plants", "plant"], ["count", "plants_once_through", "plant_once"]]
    f = answer("q510", "How many of the country's power plants are cooled with water from rivers, lakes or the sea, against cooling towers?", "", spec, rows, [T],
               "EIA-860, 2025, cooling systems in operation at steam plants (coal, gas, nuclear and others that boil water; most wind, solar and gas turbines have none), by the "
               "first cooling type EIA gives: once-through (ON, OC; water taken from a river, lake or the sea and returned warmer) against recirculating (RI, RN, RC, RF: "
               "towers or ponds) and dry (DC). A plant may have several systems; a plant is counted once-through if any of its systems is.")
    f["systems"] = float(sum(v for k, v in f.items() if k.startswith("systems_type_")))
    f["once_systems"] = f.get("systems_type_ON", 0.0) + f.get("systems_type_OC", 0.0) + f.get("systems_type_OS", 0.0)
    f["tower_systems"] = sum(f.get(f"systems_type_{c}", 0.0) for c in ("RI", "RN", "RC", "RF"))
    A["q510"]["sentence"] = (f"{f['plants_once_through']:.0f} of the {f['plants']:.0f} plants with a cooling system on EIA's 2025 list draw water from a river, lake or the sea and "
                             f"send it back warmer; by system, {f['once_systems']:.0f} are once-through against {f['tower_systems']:.0f} recirculating through towers or ponds.")

    # ---------------- q511: coal boilers without sulfur controls
    T1, T2 = "eia860_boilers", "eia860_emission_controls"
    bo = read(T1, usecols=["entity_id", "status", "x_plant_code", "x_primary_fuel_1"])
    bo = bo[(bo.status == "operating") & txt(bo.x_primary_fuel_1).isin(COAL)]
    bo = bo.assign(p=txt(bo.x_plant_code).str.replace(r"\.0$", "", regex=True))
    ec = read(T2, usecols=["entity_id", "status", "x_plant_code", "x_so2_control_id"])
    ec = ec[(ec.status == "operating") & (txt(ec.x_so2_control_id) != "")]
    so2 = set(txt(ec.x_plant_code).str.replace(r"\.0$", "", regex=True))
    rows = [row(T1, r.entity_id, "x_primary_fuel_1", "", 1, "coal_boiler" if r.p in so2 else "coal_boiler_no", r.p) for r in bo.itertuples()]
    cp = sorted(set(bo.p))
    rows += [row(T1, "eia860_plant:" + p, "x_plant_code", "", 1, "coal_plant_so2" if p in so2 else "coal_plant_no", p) for p in cp]
    ecp = ec[txt(ec.x_plant_code).str.replace(r"\.0$", "", regex=True).isin(cp)]
    rows += [row(T2, r.entity_id, "x_so2_control_id", "", 1, "so2_control", str(r.x_plant_code)) for r in ecp.itertuples()]
    spec = [["count", "coal_boilers_so2_plant", "coal_boiler"], ["count", "coal_boilers_no_so2_plant", "coal_boiler_no"],
            ["count", "coal_plants_with_so2", "coal_plant_so2"], ["count", "coal_plants_no_so2", "coal_plant_no"]]
    f = answer("q511", "How many coal-burning units still run without scrubbers for sulfur?", "", spec, rows, [T1, T2],
               "EIA-860, 2025: boilers in operation whose first fuel is coal (bituminous, subbituminous, lignite, refined, waste coal, synthesis gas from coal), and the plants "
               "holding any operating sulfur dioxide control (a scrubber, dry sorbent injection or other device EIA lists with an SO2 control id). EIA ties controls to "
               "boilers through ids this table keeps only in part, so a plant is the unit counted here: a coal plant with any SO2 control is counted as controlled, even if "
               "one of its boilers is not. Plants that burn low-sulfur coal and meet their limit that way are among those without.")
    f["coal_boilers"] = f["coal_boilers_so2_plant"] + f["coal_boilers_no_so2_plant"]; f["coal_plants"] = f["coal_plants_with_so2"] + f["coal_plants_no_so2"]
    A["q511"]["sentence"] = (f"{f['coal_plants_no_so2']:.0f} of the country's {f['coal_plants']:.0f} coal-burning plants on EIA's 2025 list report no equipment for sulfur dioxide; "
                             f"they hold {f['coal_boilers_no_so2_plant']:.0f} of {f['coal_boilers']:.0f} coal boilers.")

    # ---------------- q512: federal dam power against a home's price
    T1, T2 = "wapa_energy_sales_annual", "eia_retail_electricity_prices"
    wa = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    wa = wa[wa.ts_utc.str[:4].isin(["2024", "2007"]) & wa.value.notna()]
    rp = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    rp = rp[(rp.entity == "eia:retail_price:US:RES") & (rp.ts_utc.str[:7] >= "2024-10") & (rp.ts_utc.str[:7] <= "2025-09") & rp.value.notna()]
    rows = []; spec = []
    for r in wa.itertuples():
        k = f"{r.variable}_{r.entity.split(':')[1]}_fy{int(r.ts_utc[:4]) + 1}"
        rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, k, k)); spec.append(["val", k, k])
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, "home", r.ts_utc[:7]) for r in rp.itertuples()]
    spec += [["mean", "home_price_fy2025", "home"], ["count", "home_months", "home"]]
    f = answer("q512", "What does the power from the federal government's dams in the West sell for, against a home's price?", "", spec, rows, [T1, T2],
               "WAPA (the Western Area Power Administration), Rates and Sales Data: each project's power rate (USD a MWh, WAPA's cents a kWh times 10) and energy sold, federal "
               "fiscal year 2025 (October 2024 to September 2025) and 2008. A home's price: EIA's average US residential retail price, the mean of the same twelve months (not "
               "weighted by sales). WAPA sells at wholesale to utilities, cooperatives and tribes, who add the cost of delivery before a home pays; the two are not the same "
               "kind of price.")
    assert f["home_months"] == 12
    A["q512"]["sentence"] = (f"WAPA's dams sold power at $18 to $40 a MWh in fiscal 2025 (the Central Valley Project ${f['power_rate_central_valley_project_fy2025']:.2f}, Loveland "
                             f"${f['power_rate_loveland_area_projects_fy2025']:.2f}), wholesale, against ${f['home_price_fy2025']:.0f} a MWh that the average American home paid.")

    # ---------------- q513: the age of hydropower units
    T = "ornl_eha_hydropower_units"
    hu = read(T, usecols=["entity_id", "capacity_mw", "first_year", "refurbished_year"])
    fyv = num(hu.first_year)
    hu = hu[fyv.notna()].assign(fy=fyv[fyv.notna()].astype(int))
    capv = num(hu.capacity_mw).fillna(0.0)
    rf = txt(hu.refurbished_year)
    rows = []
    for e, y, c, r_ in zip(hu.entity_id, hu.fy, capv, rf):
        rows.append(row(T, e, "capacity_mw", "", c, "cap_pre1960" if y < 1960 else "cap_post", str(y)))
        if r_ not in ("", "Unknown"):
            rows.append(row(T, e, "refurbished_year", "", 1, "refurbished", r_))
    spec = [["sum", "cap_pre", "cap_pre1960"], ["sum", "cap_post_", "cap_post"], ["count", "units_before_1960", "cap_pre1960"], ["count", "units_after", "cap_post"],
            ["count", "units_refurbished", "refurbished"]]
    f = answer("q513", "How old is the typical hydropower generator running in the US?", "", spec, rows, [T],
               "Oak Ridge National Laboratory's Existing Hydropower Assets unit database, 2026: every hydropower and pumped storage unit with a first year of operation "
               "given. The median is of units, not weighted by size. A refurbished year is given for few units; 'Unknown' is not counted. Refused in part: the age of other "
               "kinds of plant is not set against it here.")
    f["units_dated"] = f["units_before_1960"] + f["units_after"]
    f["cap_before_1960_pct"] = 100 * f["cap_pre"] / (f["cap_pre"] + f["cap_post_"])
    f["median_first_year"] = float(hu.fy.median())
    A["q513"]["sentence"] = (f"The median American hydropower unit first ran in {f['median_first_year']:.0f}; {f['units_before_1960']:.0f} of {f['units_dated']:.0f} units, "
                             f"{f['cap_before_1960_pct']:.0f}% of the capacity, began before 1960.")

    # ================= FD. Fuels and money
    # ---------------- q514: ethanol plants
    T = "eia_biofuel_plants"
    bp = read(T, usecols=["entity_id", "geo", "x_year", "x_fuel", "x_capacity_mmgal_per_year"])
    bp = bp[(txt(bp.x_year).str[:4] == "2026") & (bp.x_fuel == "ethanol")]
    bp = bp.assign(st=bp.geo.str[3:], cap=num(bp.x_capacity_mmgal_per_year).fillna(0.0))
    rows = [row(T, r.entity_id, "x_capacity_mmgal_per_year", "2026-01-01", r.cap, "cap", r.st) for r in bp.itertuples()]
    rows += [row(T, r.entity_id, "x_capacity_mmgal_per_year", "2026-01-01", r.cap, f"st_{r.st}", r.st) for r in bp.itertuples()]
    spec = [["count", "plants", "cap"], ["sum", "capacity_mmgal", "cap"], ["count", "ia_plants", "st_IA"], ["count", "ne_plants", "st_NE"],
            ["sum", "top_capacity_mmgal", "st_IA"], ["share", "top_share_pct", "top_capacity_mmgal", "capacity_mmgal"]]
    f = answer("q514", "How many ethanol plants does the country have, and in which states?", "", spec, rows, [T],
               "EIA, U.S. Biofuels Plant Production Capacity as of 1 January 2026: fuel ethanol plants, nameplate capacity in million gallons a year, by state. Capacity, not "
               "what the plants made.")
    sc_ = bp.groupby("st").cap.sum()
    assert sc_.idxmax() == "IA"
    f["states"] = float(bp.st.nunique()); f["top_plants"] = f["ia_plants"]
    f["top4_share_pct"] = float(100 * sc_.sort_values(ascending=False).head(4).sum() / sc_.sum())
    A["q514"]["sentence"] = (f"On 1 January 2026 the country had {f['plants']:.0f} ethanol plants in {f['states']:.0f} states, able to make {f['capacity_mmgal'] / 1000:.1f} billion "
                             f"gallons a year; Iowa's {f['ia_plants']:.0f} plants held {f['top_share_pct']:.0f}% of it.")

    # ---------------- q515: the price of coal exports
    T = "eia_coal_trade_price_annual"
    ce = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ce = ce[ce.entity == "eia_coal_trade:Exports:TOT:TOT:TOT"]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "price", r.ts_utc[:4]) for r in ce.itertuples()]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"p{r.ts_utc[:4]}", r.ts_utc[:4]) for r in ce[ce.ts_utc.str[:4].isin(["2025", "2015"])].itertuples()]
    spec = [["val", "price_2025", "p2025"], ["val", "price_2015", "p2015"], ["max", "price_max", "price"], ["argmax", "price_max_label", "price"],
            ["count", "years_held", "price"], ["pct", "change_25_15", "price_2025", "price_2015"]]
    f = answer("q515", "What did America's coal sell for abroad this year, against ten years ago?", "", spec, rows, [T],
               "EIA: the average price of US coal exports, every rank, country and customs district together, USD a short ton, 2000 to 2025. This year (2026) is not held: "
               "2025 is the newest. The price is the declared value at the port, not what the buyer paid on arrival.")
    f["price_max_year"] = float(f["price_max_label"])
    A["q515"]["sentence"] = (f"Refused as to this year: 2025 is the newest held. In 2025 US coal sold abroad for ${f['price_2025']:.2f} a short ton on average, against "
                             f"${f['price_2015']:.2f} in 2015 and ${f['price_max']:.2f} at the peak in {f['price_max_year']:.0f}.")

    # ---------------- q516: grid resilience grants
    T = "doe_grip_selections"
    gr = read(T, usecols=["event_id", "status", "x_federal_usd", "x_states", "x_round"])
    gr = gr[gr.status != "withdrawn"]
    stl = txt(gr.x_states).str.replace(";", ",").str.split(",").apply(lambda l: [x.strip() for x in l if x.strip()])
    rows = []
    for e, v, l in zip(gr.event_id, num(gr.x_federal_usd).fillna(0.0), stl):
        rows.append(row(T, e, "x_federal_usd", "", v, "fed", ",".join(l)))
        rows.append(row(T, e, "x_federal_usd", "", v, f"one_{l[0]}" if len(l) == 1 else "multi", ",".join(l)))
    one = collections.defaultdict(float)
    for v, l in zip(num(gr.x_federal_usd).fillna(0.0), stl):
        if len(l) == 1:
            one[l[0]] += v
    top = max(one, key=one.get)
    assert top == "CA", top
    spec = [["sum", "federal_usd", "fed"], ["count", "projects", "fed"], ["count", "projects_multistate", "multi"], ["sum", "top_state_usd", f"one_{top}"],
            ["count", "top_state_projects", f"one_{top}"], ["sum", "multistate_usd", "multi"]]
    f = answer("q516", "How much grid money has the Energy Department awarded to make the grid stronger, and which states got the most?", "", spec, rows, [T],
               "DOE's Grid Resilience and Innovation Partnerships (GRIP) program, the projects of its first two rounds (October 2023, and August and October 2024), withdrawn "
               "projects left out: the federal share in USD. 'Selected' projects are not all signed: 60 are awarded, 44 selected. A project of more than one state is not "
               "split among them, so a state's total counts only its own projects.")
    f["states_single"] = float(len(one))
    A["q516"]["sentence"] = (f"The Energy Department chose {f['projects']:.0f} grid projects for ${f['federal_usd'] / 1e9:.1f} billion of federal money in two rounds; "
                             f"California's own projects had the most, ${f['top_state_usd'] / 1e9:.2f} billion, and {f['projects_multistate']:.0f} projects span several states.")

    # ---------------- q517: LNG in tanks for the coldest days
    T1, T2 = "eia_lng_storage_annual", "eia_gas_storage_state_monthly"
    lg = read(T1, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    lg = lg[(lg.geo == "US") & lg.ts_utc.str[:4].isin(["2024", "2014"]) & lg.value.notna()]
    uw = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    uw = uw[(uw.entity == "eia_gas_storage:SAW:NUS") & (uw.ts_utc.str[:4] == "2024") & uw.value.notna()]
    rows = [row(T1, r.entity, r.variable, r.ts_utc, r.value, f"lng_{r.variable}_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in lg.itertuples()]
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, "ug_2024", r.ts_utc[:7]) for r in uw.itertuples()]
    spec = [["val", f"lng_{v}_mmcf_{y}", f"lng_{v}_{y}"] for y in ("2024", "2014") for v in ("withdrawals", "additions")]
    spec += [["sum", "underground_withdrawals_mmcf_2024", "ug_2024"], ["count", "ug_months", "ug_2024"]]
    f = answer("q517", "How much natural gas does the country keep as a liquid in tanks for the coldest days?", "", spec, rows, [T1, T2],
               "EIA: LNG storage additions and withdrawals (peak-shaving tanks), the US, MMcf, 2024 (the newest year held) and 2014, against withdrawals from underground "
               "storage the twelve months of 2024. What sits in the tanks at a time is not held; what goes in and out over a year is.")
    assert f["ug_months"] == 12
    f["lng_share_pct_2024"] = 100 * f["lng_withdrawals_mmcf_2024"] / (f["lng_withdrawals_mmcf_2024"] + f["underground_withdrawals_mmcf_2024"])
    A["q517"]["sentence"] = (f"Little: in 2024 the country drew {f['lng_withdrawals_mmcf_2024'] / 1000:.1f} billion cubic feet of gas from its LNG tanks, {f['lng_share_pct_2024']:.1f}% "
                             f"of all gas drawn from storage; the rest came from underground.")

    # ---------------- q518: crude by pipeline from the Midwest to the Gulf
    T = "eia_padd_crude_pipeline_flows"
    pp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for ent, tag in (("eia:MCRMPP3P21", "south"), ("eia:MCRMPP2P31", "north")):
        s_ = pp[(pp.entity == ent) & pp.value.notna()]
        n_ = s_.groupby(s_.ts_utc.str[:4]).size()
        full = s_[s_.ts_utc.str[:4].isin(n_[n_ == 12].index)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{tag}_{r.ts_utc[:4]}", r.ts_utc[:7]) for r in full.itertuples()]
        j = s_[(s_.ts_utc.str[:4].isin(["2026", "2025"])) & (s_.ts_utc.str[5:7].astype(int) <= 9)]
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{tag}_js_{r.ts_utc[:4]}", r.ts_utc[:7]) for r in j.itertuples()]
        spec += [["sum", f"{tag}_kbbl_2025", f"{tag}_2025"], ["sum", f"{tag}_kbbl_2015", f"{tag}_2015"], ["scale", f"{tag}_kbd_2025", f"{tag}_kbbl_2025", 1 / 365],
                 ["scale", f"{tag}_kbd_2015", f"{tag}_kbbl_2015", 1 / 365], ["sum", f"{tag}_kbbl_jan_sep_2026", f"{tag}_js_2026"],
                 ["sum", f"{tag}_kbbl_jan_sep_2025", f"{tag}_js_2025"]]
        ys = full.groupby(full.ts_utc.str[:4]).value.sum()
        FX = {f"{tag}_kbbl_max": float(ys.max()), f"{tag}_max_year": float(ys.idxmax()), f"{tag}_first_year": float(min(ys.index))}
        if tag == "south":
            FX["south_kbbl_1999"] = float(ys["1999"]); FS = FX
        else:
            FX["north_kbbl_1999"] = float(ys["1999"]); FN = FX
    f = answer("q518", "How much crude oil flows by pipeline from the middle of the country to the Gulf Coast, against ten years ago?", "", spec, rows, [T],
               "EIA, movements of crude oil by pipeline between PAD districts: the Gulf Coast's (PADD 3) receipts from the Midwest (PADD 2), thousand barrels, each full year "
               "1986 to 2025, and the other way (the Midwest's receipts from the Gulf Coast) beside it. A barrel a day is the year's barrels over 365. The Midwest's crude "
               "comes in part from Canada and North Dakota; where a barrel was produced is not in the table.")
    assert FS["south_first_year"] == 1986.0 and FN["north_first_year"] == 1986.0
    f.update(FS); f.update(FN)
    f["south_over_north_2025"] = f["south_kbbl_2025"] / f["north_kbbl_2025"]
    A["q518"]["sentence"] = (f"In 2025 pipelines carried {f['south_kbd_2025'] / 1000:.1f} million barrels of crude a day from the Midwest to the Gulf Coast, against "
                             f"{f['south_kbd_2015'] / 1000:.1f} million in 2015; in 1999 they carried {f['south_kbbl_1999'] / 365:.0f} thousand a day that way, and "
                             f"{f['north_kbbl_1999'] / 365 / 1000:.1f} million the other way.")

    # ================= FE. Work and land
    # ---------------- q519: jobs building lines and plants
    T = "census_cbp_construction_annual"
    cb = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    cb = cb[(cb.variable == "employment") & cb.ts_utc.str[:4].isin(["2023", "2018"]) & cb.value.notna()]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{r.entity.split(':')[0]}_{r.ts_utc[:4]}", r.entity.split(":")[1]) for r in cb.itertuples()]
    spec = [["sum", f"{k}_{y}", f"{k}_{y}"] for k in ("census_cbp_2362", "census_cbp_238") for y in ("2023", "2018")]
    spec += [["pct", "change_238", "census_cbp_238_2023", "census_cbp_238_2018"], ["pct", "change_2362", "census_cbp_2362_2023", "census_cbp_2362_2018"]]
    f = answer("q519", "How many people work for companies that build power lines and power plants, against five years ago?", "", spec, rows, [T],
               "Refused as asked: the firms that build power lines and plants (NAICS 2371, utility system construction) are not in the table held. Held instead: County "
               "Business Patterns, employment in mid-March, the states summed, 2023 (the newest year held) and 2018, of specialty trade contractors (NAICS 238: electricians "
               "among them, with plumbers, roofers and others) and nonresidential building construction (NAICS 2362). Neither is the grid's builders alone.")
    A["q519"]["sentence"] = (f"Refused as asked: the firms that build power lines and plants are not held. Held: specialty trade contractors, electricians among them, employed "
                             f"{f['census_cbp_238_2023'] / 1e6:.2f} million people in 2023, {f['change_238']:.0f}% more than in 2018.")

    # ---------------- q520: drilling permits on federal land
    T = "blm_oil_gas_statistics_annual"
    bl = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    bl = bl[(bl.variable == "apds_approved") & bl.value.notna()]
    bl = bl.assign(fy=bl.ts_utc.str[:4].astype(int) + 1, st=bl.entity.str.split(":").str[1])
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"fy{r.fy}", f"{r.st} FY{r.fy}") for r in bl.itertuples()]
    spec = [["sum", f"apds_fy{y}", f"fy{y}"] for y in (2025, 2024, 2015)]
    spec += [["pct", "change_25_24", "apds_fy2025", "apds_fy2024"]]
    # extended for Y6 (kept in round Y26): permits and wells spud, the states summed, every fiscal year; every state's permits in fiscal 2024 and 2025
    sp_ = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    sp_ = sp_[(sp_.variable == "wells_spud") & sp_.value.notna()]
    sp_ = sp_.assign(fy=sp_.ts_utc.str[:4].astype(int) + 1, st=sp_.entity.str.split(":").str[1])
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"spud_fy{r.fy}", f"{r.st} FY{r.fy}") for r in sp_.itertuples()]
    stb = bl[bl.fy.isin([2024, 2025])]
    rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"st_{r.st}_fy{r.fy}", f"{r.st} FY{r.fy}") for r in stb.itertuples()]
    for y in sorted(bl.fy.unique()):
        spec += [["sum", f"yr_apds_fy{y}", f"fy{y}"], ["sum", f"yr_spud_fy{y}", f"spud_fy{y}"]]
    spec += [["val", f"st_apds_{a}_fy{b}", f"st_{a}_fy{b}"] for a, b in sorted(zip(stb.st, stb.fy))]
    f = answer("q520", "How many new permits to drill for oil and gas did the government approve on federal land this year, against earlier years?", "", spec, rows, [T],
               "Bureau of Land Management, Oil and Gas Statistics: applications for permit to drill (APDs) approved on federal onshore land, the states summed, each federal "
               "fiscal year 2001 to 2025 (fiscal 2025 runs October 2024 to September 2025, across the change of administration in January 2025). This year (fiscal 2026) is "
               "not held. A permit is not a well: wells spud are a separate count.")
    fys = bl.groupby("fy").value.sum()
    f["apds_max"] = float(fys.max()); f["apds_max_fy"] = float(fys.idxmax()); f["apds_min"] = float(fys.min()); f["apds_min_fy"] = float(fys.idxmin()); f["years_held"] = float(len(fys))
    bs = bl[bl.fy.isin([2024, 2025])].groupby(["st", "fy"]).value.sum().unstack(fill_value=0.0)
    for st_ in ("nm", "wy", "ut", "nd", "co"):
        f[f"apds_{st_}_fy2025"] = float(bs.loc[st_, 2025]); f[f"apds_{st_}_fy2024"] = float(bs.loc[st_, 2024])
    f["states_rose"] = float((bs[2025] > bs[2024]).sum()); f["states_fell"] = float((bs[2025] < bs[2024]).sum())
    A["q520"]["sentence"] = (f"In fiscal 2025 the government approved {f['apds_fy2025']:,.0f} permits to drill on federal land, {f['change_25_24']:.0f}% more than in fiscal 2024 "
                             f"and the most since fiscal {int(fys[fys.index < 2025][fys[fys.index < 2025] >= f['apds_fy2025']].index.max()) if (fys[fys.index < 2025] >= f['apds_fy2025']).any() else 2001}; "
                             f"New Mexico's rose from {f['apds_nm_fy2024']:,.0f} to {f['apds_nm_fy2025']:,.0f}.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ab.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAB.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
