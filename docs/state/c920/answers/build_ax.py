"""Chain 920, Part AX, route 1: answer the twenty questions of questions_ax.md (q941 to q960) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q941.csv to q960.csv,
their .py and .do files, and answersAX.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ax.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(941, 961)]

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


YRS = ("2025", "2026")


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def pc(a, b):
        return float(100 * (a / b - 1))

    def hshift(s, h):
        return (pd.to_datetime(s.str[:16], format="%Y-%m-%dT%H:%M") + pd.Timedelta(hours=h)).dt.strftime("%Y-%m-%dT%H:%M")

    # ================= AX1. The year's weather
    # ---------------- q941
    T = "noaa_climdiv_state_monthly"
    cd = read(T, usecols=["entity", "variable", "ts_utc", "value", "node", "x_mean_1901_2000"])
    cd = cd[(cd.variable == "temp_avg") & cd.value.notna()].copy(); cd["m"] = cd.ts_utc.str[:7]
    last = cd.m.max(); mm = last[5:]
    rows = []
    f = answer("q941", "In which state was the newest month held furthest from its usual temperature for that month, and was it warmer or colder?", "", [], rows, [T],
               "In part: the newest month held is September 2026. NOAA's statewide average temperature (degrees F, the 48 contiguous states and "
               "the District it lists as 49 entities), set against NOAA's own 1901 to 2000 mean for that state and month (x_mean_1901_2000), with "
               "the table's 2000 to 2025 mean beside it.")
    z = cd[cd.m == last].dropna(subset=["x_mean_1901_2000"]).set_index("entity"); nm = z.node
    an = (z.value - z.x_mean_1901_2000.astype(float))
    set_("q941", f, "last_month", last); set_("q941", f, "states", int(len(z))); set_("q941", f, "warmer_than_1901_2000", int((an > 0).sum()))
    top = max(an.index, key=lambda e: (abs(an[e]), e))
    set_("q941", f, "top_state", nm[top]); set_("q941", f, "top_anomaly_f", float(an[top])); set_("q941", f, "top_temp_f", float(z.value[top])); set_("q941", f, "top_mean_1901_2000_f", float(z.x_mean_1901_2000.astype(float)[top]))
    same_m = cd[cd.m.str[5:] == mm].copy(); same_m["y"] = same_m.m.str[:4].astype(int)
    rec = same_m[(same_m.y >= 2000) & (same_m.y <= 2025)].groupby("entity").value.mean()
    set_("q941", f, "top_mean_2000_2025_f", float(rec[top])); set_("q941", f, "top_anomaly_vs_2000_2025_f", float(z.value[top] - rec[top]))
    d2 = (z.value - rec.reindex(z.index)); top2 = max(d2.index, key=lambda e: (abs(d2[e]), e))
    set_("q941", f, "top_state_vs_2000_2025", nm[top2]); set_("q941", f, "top2_anomaly_f", float(d2[top2])); set_("q941", f, "warmer_than_2000_2025", int((d2 > 0).sum()))
    sv = same_m[same_m.entity == top].sort_values("value", ascending=not (an[top] > 0)).m.tolist()
    set_("q941", f, "top_rank_since_2000", sv.index(last) + 1)
    for i, e in enumerate(sorted(an.index, key=lambda e: (-abs(an[e]), e))[:5]):
        set_("q941", f, f"rank{i + 1}_state", nm[e]); set_("q941", f, f"rank{i + 1}_anomaly_f", float(an[e]))
    for e in sorted(z.index):
        rows.append(row(T, e, "temp_avg less the 1901 to 2000 mean", last + "-01T00:00:00Z", float(an[e]), "degrees F", nm[e]))
    for _, r_ in same_m[same_m.entity == top].sort_values("m").iterrows():
        rows.append(row(T, top, "temp_avg", r_.m + "-01T00:00:00Z", float(r_.value), "September each year (degrees F)", nm[top]))
    A["q941"]["sentence"] = (f"Oklahoma: September 2026 averaged {f['top_temp_f']:.1f} F there, {f['top_anomaly_f']:.1f} F above NOAA's 1901 to 2000 mean for the "
                             f"month, the furthest of {f['states']} states and the warmest September the table holds since 2000; {f['warmer_than_1901_2000']} "
                             f"states were warmer than that mean.")
    assert nm[top] == "Oklahoma" and an[top] > 0 and f["top_rank_since_2000"] == 1

    # ---------------- q942
    T = "noaa_cpc_degree_days_daily"
    dd = read(T, usecols=["entity", "variable", "ts_utc", "value"]); dd = dd[(dd.variable == "hdd") & dd.value.notna()].copy(); dd["d"] = dd.ts_utc.str[:10]
    lastd = dd.d.max(); dd = dd[dd.d.str[:4].isin(YRS) & (dd.d.str[5:] >= "09-01") & (dd.d.str[5:] <= "10-21")]; dd["y"] = dd.d.str[:4]
    s = dd.groupby(["entity", "y"]).value.sum().unstack(fill_value=0.0)
    rows = []
    f = answer("q942", "Was the autumn of 2026 so far colder or warmer than the autumn of 2025 where the grids measure their weather, counted in heating degree days?", "", [], rows, [T],
               "In part: CPC's population-weighted heating degree days (65 F) for the lower 48 (cpc_dd:conus), not the grids' weather cities; "
               "1 September to 21 October, the autumn the table holds, in each year; by state beside it.")
    set_("q942", f, "last_day", lastd)
    for y in YRS:
        set_("q942", f, f"conus_hdd_{y}", float(s.loc["cpc_dd:conus", y])); rows.append(row(T, "cpc_dd:conus", "hdd, sum", f"{y}-09-01T00:00:00Z", float(s.loc["cpc_dd:conus", y]), "1 September to 21 October", y))
    set_("q942", f, "conus_change_pct", pc(s.loc["cpc_dd:conus", "2026"], s.loc["cpc_dd:conus", "2025"]))
    ss = [e for e in s.index if len(e) == 9 and s.loc[e, "2025"] > 0]
    set_("q942", f, "states", len(ss)); set_("q942", f, "states_colder", int(sum(s.loc[e, "2026"] > s.loc[e, "2025"] for e in ss)))
    top = max(ss, key=lambda e: (s.loc[e, "2026"] - s.loc[e, "2025"], e)); set_("q942", f, "top_state", top[7:]); set_("q942", f, "top_state_add_hdd", float(s.loc[top, "2026"] - s.loc[top, "2025"]))
    for e in ss:
        rows.append(row(T, e, "hdd, sum, 2026 less 2025", "2026-09-01T00:00:00Z", float(s.loc[e, "2026"] - s.loc[e, "2025"]), "1 September to 21 October", e[7:]))
    A["q942"]["sentence"] = (f"In part (population-weighted, the lower 48): colder. From 1 September to 21 October 2026 the lower 48 had {f['conus_hdd_2026']:.0f} "
                             f"heating degree days, {f['conus_change_pct']:.0f}% more than the {f['conus_hdd_2025']:.0f} of the same days of 2025; "
                             f"{f['states_colder']} of {f['states']} states had more, Maine the most.")
    assert f["top_state"] == "ME"

    # ================= AX2. Europe's year
    # ---------------- q943, q944
    T = "rte_eco2mix_france_halfhourly"
    fr = chunks(T, ["variable", "value", "x_local_date"], lambda ch: ch[ch.x_local_date.astype(str).str[:4].isin(YRS) & (ch.x_local_date.astype(str).str[5:] <= "08-31") & ch.value.notna()])
    fr["y"] = fr.x_local_date.astype(str).str[:4]
    V = (0.5 * fr.groupby(["y", "variable"]).value.sum()); N = fr.groupby(["y", "variable"]).size()
    PROD = ("nuclear", "gas", "coal", "oil", "wind", "solar", "hydro", "bioenergy")
    rows = []
    f = answer("q943", "How much electricity did France's nuclear plants make in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "RTE's eco2mix, France's output by source each half hour (MW, times half an hour), 1 January to 31 August (French local days), "
               "the span the table holds, in each year. One half hour of 2026 is missing (11,661 against 11,662).")
    for y in YRS:
        prod = float(sum(V[(y, k)] for k in PROD))
        set_("q943", f, f"nuclear_mwh_{y}", float(V[(y, "nuclear")])); set_("q943", f, f"consumption_mwh_{y}", float(V[(y, "consumption")]))
        set_("q943", f, f"half_hours_{y}", int(N[(y, "nuclear")])); set_("q943", f, f"production_mwh_{y}", prod); set_("q943", f, f"nuclear_share_pct_{y}", float(100 * V[(y, "nuclear")] / prod))
        for k in PROD + ("consumption", "pumping", "physical_exchanges"):
            rows.append(row(T, "rte_eco2mix:FR", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(V[(y, k)]), "1 January to 31 August (MWh)", y))
    set_("q943", f, "change_pct", pc(V[("2026", "nuclear")], V[("2025", "nuclear")]))
    A["q943"]["sentence"] = (f"France's nuclear plants made {f['nuclear_mwh_2026'] / 1e6:.1f} TWh from January to August 2026, {f['change_pct']:.1f}% more than the "
                             f"{f['nuclear_mwh_2025'] / 1e6:.1f} TWh of the same months of 2025, {f['nuclear_share_pct_2026']:.0f}% of the country's output.")
    rows = []
    f = answer("q944", "How much electricity did France sell its neighbours, net, in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "In part: RTE's net physical exchanges (negative when France sends power out; the balance of consumption, production, pumping "
               "and exchanges closes to within 0.15%), 1 January to 31 August (French local days), each year. Physical flows, not sales contracts.")
    for y in YRS:
        prod = float(sum(V[(y, k)] for k in PROD))
        set_("q944", f, f"net_exchange_mwh_{y}", float(V[(y, "physical_exchanges")])); set_("q944", f, f"net_export_mwh_{y}", float(-V[(y, "physical_exchanges")]))
        set_("q944", f, f"balance_gap_mwh_{y}", float(V[(y, "consumption")] - (prod + V[(y, "pumping")] + V[(y, "physical_exchanges")])))
        set_("q944", f, f"net_export_share_of_production_pct_{y}", float(-100 * V[(y, "physical_exchanges")] / prod))
        rows.append(row(T, "rte_eco2mix:FR", "physical_exchanges, sum", f"{y}-01-01T00:00:00Z", float(V[(y, "physical_exchanges")]), "1 January to 31 August (MWh, negative out)", y))
    set_("q944", f, "change_pct", pc(V[("2026", "physical_exchanges")], V[("2025", "physical_exchanges")]))
    A["q944"]["sentence"] = (f"In part (physical flows): France sent its neighbours {f['net_export_mwh_2026'] / 1e6:.1f} TWh more than it took from them from January to "
                             f"August 2026, {f['change_pct']:.0f}% more than the {f['net_export_mwh_2025'] / 1e6:.1f} TWh of the same months of 2025, "
                             f"{f['net_export_share_of_production_pct_2026']:.0f}% of its output.")
    assert abs(f["balance_gap_mwh_2026"]) < 0.0015 * f["net_export_mwh_2026"] * 10

    # ---------------- q945
    T = "elexon_gb_demand_daily"
    gb = read(T, usecols=["ts_utc", "value"]); gb = gb[gb.value.notna()].copy(); gb["d"] = gb.ts_utc.str[:10]; gb = gb.drop_duplicates("d", keep="last").set_index("d").value
    lastd = gb.index.max()
    rows = []
    f = answer("q945", "On Britain's busiest day of 2026 so far, how much electricity did it use, against the busiest day of the same months of 2025?", "", [], rows, [T],
               "Elexon's initial national demand out-turn for Great Britain, MWh a day (demand met through the transmission grid; power made and "
               "used on the local networks, rooftop solar among it, is not in it), 1 January to 23 October of each year.")
    set_("q945", f, "last_day", lastd)
    for y in YRS:
        z = gb[(gb.index.str[:4] == y) & (gb.index.str[5:] <= lastd[5:])]; top = max(z.index, key=lambda d: (z[d], d))
        set_("q945", f, f"top_day_{y}", top); set_("q945", f, f"top_mwh_{y}", float(z[top])); set_("q945", f, f"days_{y}", int(len(z)))
        set_("q945", f, f"mean_mwh_{y}", float(z.mean())); set_("q945", f, f"total_mwh_{y}", float(z.sum()))
        for d, v_ in z.items():
            rows.append(row(T, "elexon:GB", "indo_daily", d + "T00:00:00Z", float(v_), "day (MWh)", y))
    set_("q945", f, "top_change_pct", pc(f["top_mwh_2026"], f["top_mwh_2025"])); set_("q945", f, "total_change_pct", pc(f["total_mwh_2026"], f["total_mwh_2025"]))
    A["q945"]["sentence"] = (f"Britain's busiest day of 2026 so far was 6 January, {f['top_mwh_2026'] / 1e3:,.0f} thousand MWh through the transmission grid, "
                             f"{abs(f['top_change_pct']):.1f}% less than 10 January 2025's {f['top_mwh_2025'] / 1e3:,.0f} thousand; over 1 January to 23 October it "
                             f"used {abs(f['total_change_pct']):.1f}% less than a year before.")
    assert f["top_day_2026"] == "2026-01-06" and f["top_day_2025"] == "2025-01-10" and f["top_change_pct"] < 0 and f["total_change_pct"] < 0

    # ---------------- q946
    T = "ree_spain_balance_monthly"
    es = read(T, usecols=["variable", "ts_utc", "value"]); es = es[es.value.notna()].copy(); lastm = es.ts_utc.str[:7].max()
    es = es[es.ts_utc.str[:4].isin(YRS) & (es.ts_utc.str[5:7] <= "09")]; es["y"] = es.ts_utc.str[:4]; E = es.groupby(["y", "variable"]).value.sum()
    rows = []
    f = answer("q946", "How much of Spain's electricity came from the wind in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "Red Eléctrica's monthly national balance (MWh), January to September of each year; the share is wind over renewable and "
               "non-renewable generation together, with wind over demand at busbars beside it.")
    set_("q946", f, "last_month", lastm)
    for y in YRS:
        gen = float(E[(y, "renewable_generation")] + E[(y, "non_renewable_generation")])
        for k in ("wind", "solar_photovoltaic", "combined_cycle", "nuclear", "hydro", "demand_at_busbars"):
            set_("q946", f, f"{k}_mwh_{y}", float(E[(y, k)])); rows.append(row(T, "ree:ES", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(E[(y, k)]), "January to September (MWh)", y))
        set_("q946", f, f"generation_mwh_{y}", gen); set_("q946", f, f"wind_share_pct_{y}", float(100 * E[(y, "wind")] / gen))
        set_("q946", f, f"solar_share_pct_{y}", float(100 * E[(y, "solar_photovoltaic")] / gen)); set_("q946", f, f"wind_of_demand_pct_{y}", float(100 * E[(y, "wind")] / E[(y, "demand_at_busbars")]))
    set_("q946", f, "wind_change_pct", pc(E[("2026", "wind")], E[("2025", "wind")]))
    A["q946"]["sentence"] = (f"The wind gave Spain {f['wind_share_pct_2026']:.1f}% of its electricity from January to September 2026, against {f['wind_share_pct_2025']:.1f}% "
                             f"a year before, about the same amount ({f['wind_mwh_2026'] / 1e6:.1f} TWh against {f['wind_mwh_2025'] / 1e6:.1f}); the sun passed it, "
                             f"{f['solar_share_pct_2026']:.1f}% against {f['solar_share_pct_2025']:.1f}%.")
    assert f["solar_share_pct_2026"] > f["wind_share_pct_2026"] and f["solar_share_pct_2025"] < f["wind_share_pct_2025"]

    # ---------------- q947, q948
    ECG = {"energy_charts_italy_power": ("battery", "biomass", "fossil_coal_derived_gas", "fossil_gas", "fossil_hard_coal", "fossil_oil", "geothermal",
                                         "hydro_pumped_storage", "hydro_run_of_river", "hydro_water_reservoir", "other_renewables", "others", "solar", "waste",
                                         "wind_offshore", "wind_onshore"),
           "energy_charts_portugal_power": ("biomass", "fossil_gas", "fossil_hard_coal", "hydro_pumped_storage", "hydro_run_of_river", "hydro_water_reservoir",
                                            "others", "solar", "wind_offshore", "wind_onshore")}

    def ec(T):
        z = chunks(T, ["variable", "ts_utc", "value", "freq"], lambda ch: ch[ch.ts_utc.astype(str).str[:4].isin(YRS) & (ch.ts_utc.astype(str).str[5:10] <= "10-21") & ch.value.notna()])
        z["w"] = z.freq.map({"PT15M": 0.25, "PT1H": 1.0}); assert z.w.notna().all(); z["e"] = z.w * z.value; z["y"] = z.ts_utc.str[:4]
        return z.groupby(["y", "variable"]).e.sum(), z.freq.value_counts()

    T = "energy_charts_italy_power"
    I, fq = ec(T)
    rows = []
    f = answer("q947", "How much of Italy's electricity came from natural gas in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "Energy-Charts (Fraunhofer ISE) public net generation for Italy, MW each 15 minutes or hour weighted by its own interval, 1 January "
               "to 21 October (UTC days) of each year; the share is gas over the sum of every generating source (load and cross-border "
               "trading left out).")
    for y in YRS:
        gen = float(sum(I.get((y, k), 0.0) for k in ECG[T]))
        set_("q947", f, f"generation_mwh_{y}", gen); set_("q947", f, f"gas_mwh_{y}", float(I[(y, "fossil_gas")])); set_("q947", f, f"gas_share_pct_{y}", float(100 * I[(y, "fossil_gas")] / gen))
        set_("q947", f, f"solar_share_pct_{y}", float(100 * I[(y, "solar")] / gen)); set_("q947", f, f"load_mwh_{y}", float(I[(y, "load")])); set_("q947", f, f"net_import_mwh_{y}", float(I[(y, "cross_border_electricity_trading")]))
        for k in ECG[T] + ("load", "cross_border_electricity_trading"):
            rows.append(row(T, "energy_charts:IT", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(I.get((y, k), 0.0)), "1 January to 21 October (MWh)", y))
    set_("q947", f, "gas_change_pct", pc(I[("2026", "fossil_gas")], I[("2025", "fossil_gas")])); set_("q947", f, "rows_15min", int(fq["PT15M"])); set_("q947", f, "rows_1h", int(fq["PT1H"]))
    A["q947"]["sentence"] = (f"Natural gas made {f['gas_share_pct_2026']:.1f}% of Italy's electricity from 1 January to 21 October 2026, against {f['gas_share_pct_2025']:.1f}% "
                             f"in the same days of 2025: {f['gas_change_pct']:.0f}% more gas-fired power, {f['gas_mwh_2026'] / 1e6:.1f} TWh against {f['gas_mwh_2025'] / 1e6:.1f}.")
    T = "energy_charts_portugal_power"
    Pt, fq = ec(T)
    REN = ("biomass", "hydro_run_of_river", "hydro_water_reservoir", "solar", "wind_offshore", "wind_onshore")
    rows = []
    f = answer("q948", "How much of Portugal's electricity came from renewable sources in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "Energy-Charts (Fraunhofer ISE) public net generation for Portugal, MW each hour, 1 January to 21 October (UTC days) of each year; "
               "renewable is biomass, run-of-river and reservoir hydro, solar and wind (pumped storage counted in generation, not as renewable).")
    for y in YRS:
        gen = float(sum(Pt.get((y, k), 0.0) for k in ECG[T])); ren = float(sum(Pt.get((y, k), 0.0) for k in REN))
        set_("q948", f, f"generation_mwh_{y}", gen); set_("q948", f, f"renewable_mwh_{y}", ren); set_("q948", f, f"renewable_share_pct_{y}", 100 * ren / gen)
        set_("q948", f, f"gas_share_pct_{y}", float(100 * Pt[(y, "fossil_gas")] / gen)); set_("q948", f, f"load_mwh_{y}", float(Pt[(y, "load")])); set_("q948", f, f"renewable_of_load_pct_{y}", float(100 * ren / Pt[(y, "load")]))
        for k in ("solar", "wind_onshore", "hydro_water_reservoir"):
            set_("q948", f, f"{k}_mwh_{y}", float(Pt[(y, k)]))
        for k in ECG[T] + ("load",):
            rows.append(row(T, "energy_charts:PT", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(Pt.get((y, k), 0.0)), "1 January to 21 October (MWh)", y))
    A["q948"]["sentence"] = (f"Renewable sources made {f['renewable_share_pct_2026']:.0f}% of Portugal's electricity from 1 January to 21 October 2026, against "
                             f"{f['renewable_share_pct_2025']:.0f}% in the same days of 2025; less water and wind, more sun.")
    assert f["hydro_water_reservoir_mwh_2026"] < f["hydro_water_reservoir_mwh_2025"] and f["wind_onshore_mwh_2026"] < f["wind_onshore_mwh_2025"] and f["solar_mwh_2026"] > f["solar_mwh_2025"]

    # ---------------- q949
    T = "ssb_norway_electricity_monthly"
    no = read(T, usecols=["variable", "ts_utc", "value"]); no = no[no.ts_utc.str[:4].isin(YRS) & (no.ts_utc.str[5:7] <= "09") & no.value.notna()].copy(); no["y"] = no.ts_utc.str[:4]
    Nw = no.groupby(["y", "variable"]).value.sum()
    rows = []
    f = answer("q949", "Did Norway use more electricity in 2026 so far than in the same months of 2025?", "", [], rows, [T],
               "Statistics Norway's monthly electricity balance (MWh), January to September of each year; gross consumption, with its parts beside it.")
    for y in YRS:
        for k in ("gross_electricity_consumption", "net_electricity_consumption", "consumption_in_households", "consumption_in_power_intensive_manufacturing",
                  "consumption_in_extraction_of_crude_petroleum_and_natural_gas", "export", "import", "total_electricity_generation", "hydro_power_generation", "wind_power_generation"):
            set_("q949", f, f"{k}_mwh_{y}", float(Nw[(y, k)])); rows.append(row(T, "ssb:norway", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(Nw[(y, k)]), "January to September (MWh)", y))
    set_("q949", f, "gross_change_pct", pc(Nw[("2026", "gross_electricity_consumption")], Nw[("2025", "gross_electricity_consumption")]))
    set_("q949", f, "net_export_mwh_2026", float(Nw[("2026", "export")] - Nw[("2026", "import")])); set_("q949", f, "net_export_mwh_2025", float(Nw[("2025", "export")] - Nw[("2025", "import")]))
    # extended after round Y48: every year held, January to September, and each month of 2025 and 2026
    na = read(T, usecols=["variable", "ts_utc", "value"]); na = na[na.variable.isin(["export", "import", "hydro_power_generation", "gross_electricity_consumption"]) & na.value.notna()].copy()
    na["m"] = na.ts_utc.str[:7]; na["y"] = na.m.str[:4]
    full = na[na.variable == "import"].groupby("y").m.nunique(); full_y = full[full >= 9].index
    js = na[(na.m.str[5:7] <= "09") & na.y.isin(full_y)]
    js = js[js.groupby("y").m.transform("nunique") >= 9]
    Wy = js.groupby(["y", "variable"]).value.sum().unstack()
    ys = sorted(Wy.index); set_("q949", f, "first_year", ys[0]); set_("q949", f, "years", len(ys))
    for y in ys:
        set_("q949", f, f"jan_sep_import_mwh_{y}", float(Wy.loc[y, "import"])); set_("q949", f, f"jan_sep_export_mwh_{y}", float(Wy.loc[y, "export"]))
        set_("q949", f, f"jan_sep_hydro_mwh_{y}", float(Wy.loc[y, "hydro_power_generation"])); set_("q949", f, f"jan_sep_gross_use_mwh_{y}", float(Wy.loc[y, "gross_electricity_consumption"]))
        for k in ("import", "export", "hydro_power_generation", "gross_electricity_consumption"):
            rows.append(row(T, "ssb:norway", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(Wy.loc[y, k]), "January to September (MWh)", y))
    Wy["net"] = Wy.export - Wy["import"]
    set_("q949", f, "import_record_year", max(ys, key=lambda y: (Wy.loc[y, "import"], y))); set_("q949", f, "use_record_year", max(ys, key=lambda y: (Wy.loc[y, "gross_electricity_consumption"], y)))
    set_("q949", f, "import_second_year", sorted(ys, key=lambda y: (Wy.loc[y, "import"], y))[-2])
    set_("q949", f, "last_year_lower_net_export", max(y for y in ys if y != "2026" and Wy.loc[y, "net"] < Wy.loc["2026", "net"]))
    set_("q949", f, "last_year_less_hydro", max(y for y in ys if y != "2026" and Wy.loc[y, "hydro_power_generation"] < Wy.loc["2026", "hydro_power_generation"]))
    set_("q949", f, "import_change_pct", pc(Wy.loc["2026", "import"], Wy.loc["2025", "import"])); set_("q949", f, "export_change_pct", pc(Wy.loc["2026", "export"], Wy.loc["2025", "export"]))
    set_("q949", f, "hydro_change_pct", pc(Wy.loc["2026", "hydro_power_generation"], Wy.loc["2025", "hydro_power_generation"]))
    Mo = na[na.y.isin(YRS) & (na.m.str[5:7] <= "09")].pivot_table(index="m", columns="variable", values="value", aggfunc="last")
    for mth, x in Mo.iterrows():
        set_("q949", f, f"net_export_mwh_{mth}", float(x.export - x["import"]))
        rows.append(row(T, "ssb:norway", "export less import", mth + "-01T00:00:00Z", float(x.export - x["import"]), "month (MWh)", mth[:4]))
    for y in YRS:
        set_("q949", f, f"net_import_months_{y}", ",".join(mth for mth, x in Mo.iterrows() if mth[:4] == y and x["import"] > x.export))
    assert f["import_record_year"] == "2026" and f["use_record_year"] == "2026" and f["first_year"] == "1993"
    A["q949"]["sentence"] = (f"Yes: Norway used {f['gross_electricity_consumption_mwh_2026'] / 1e6:.1f} TWh from January to September 2026, {f['gross_change_pct']:.1f}% more "
                             f"than the {f['gross_electricity_consumption_mwh_2025'] / 1e6:.1f} TWh of the same months of 2025, and its net exports fell from "
                             f"{f['net_export_mwh_2025'] / 1e6:.1f} to {f['net_export_mwh_2026'] / 1e6:.1f} TWh; it used more, and imported more "
                             f"({f['jan_sep_import_mwh_2026'] / 1e6:.1f} TWh), than in those months of any year since 1993.")

    # ---------------- q950
    T = "statfi_finland_electricity_monthly"
    fi = read(T, usecols=["variable", "ts_utc", "value"]); fi = fi[fi.ts_utc.str[:4].isin(YRS) & (fi.ts_utc.str[5:7] <= "06") & fi.value.notna()].copy(); fi["y"] = fi.ts_utc.str[:4]
    Fi = fi.groupby(["y", "variable"]).value.sum()
    rows = []
    f = answer("q950", "How much electricity did Finland's nuclear plants make in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "Statistics Finland's monthly electricity supply (MWh), January to June of each year, the months the table holds for 2026.")
    for y in YRS:
        for k in ("nuclear_power", "wind_power", "hydro_power", "solar_power", "total_electricity_generation", "total_electricity_consumption", "net_imports_of_electricity"):
            set_("q950", f, f"{k}_mwh_{y}", float(Fi[(y, k)])); rows.append(row(T, "statfi:fi", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(Fi[(y, k)]), "January to June (MWh)", y))
        set_("q950", f, f"nuclear_share_pct_{y}", float(100 * Fi[(y, "nuclear_power")] / Fi[(y, "total_electricity_generation")]))
    set_("q950", f, "nuclear_change_pct", pc(Fi[("2026", "nuclear_power")], Fi[("2025", "nuclear_power")])); set_("q950", f, "wind_change_pct", pc(Fi[("2026", "wind_power")], Fi[("2025", "wind_power")]))
    A["q950"]["sentence"] = (f"Finland's nuclear plants made {f['nuclear_power_mwh_2026'] / 1e6:.1f} TWh from January to June 2026, {f['nuclear_change_pct']:.0f}% more than "
                             f"the {f['nuclear_power_mwh_2025'] / 1e6:.1f} TWh of the same months of 2025, {f['nuclear_share_pct_2026']:.0f}% of its output.")

    # ================= AX3. The Americas' year
    # ---------------- q951, q952
    T = "ons_brazil_balance_hourly"
    br = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda ch: ch[(ch.entity == "ons:SIN") & ch.ts_utc.astype(str).str[:4].isin(YRS) & (ch.ts_utc.astype(str).str[5:10] <= "10-21") & ch.value.notna()])
    br["y"] = br.ts_utc.str[:4]; Bz = br.groupby(["y", "variable"]).value.sum()
    rows = []
    f = answer("q951", "How much electricity did Brazil make from the sun in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "ONS's hourly balance of Brazil's national interconnected system (SIN), MW each hour, 1 January to 21 October (UTC days) of each "
               "year; the share is solar over hydro, solar, thermal and wind. The system's own solar; rooftop panels are not in it.")
    for y in YRS:
        gen = float(sum(Bz[(y, k)] for k in ("hydro", "solar", "thermal", "wind")))
        set_("q951", f, f"solar_mwh_{y}", float(Bz[(y, "solar")])); set_("q951", f, f"generation_mwh_{y}", gen); set_("q951", f, f"solar_share_pct_{y}", float(100 * Bz[(y, "solar")] / gen))
        set_("q951", f, f"load_mwh_{y}", float(Bz[(y, "load")])); set_("q951", f, f"hydro_share_pct_{y}", float(100 * Bz[(y, "hydro")] / gen)); set_("q951", f, f"wind_share_pct_{y}", float(100 * Bz[(y, "wind")] / gen))
        set_("q951", f, f"hours_{y}", int(((br.variable == "load") & (br.y == y)).sum()))
        for k in ("hydro", "solar", "thermal", "wind", "load"):
            rows.append(row(T, "ons:SIN", f"{k}, sum", f"{y}-01-01T00:00:00Z", float(Bz[(y, k)]), "1 January to 21 October (MWh)", y))
    set_("q951", f, "solar_change_pct", pc(Bz[("2026", "solar")], Bz[("2025", "solar")]))
    A["q951"]["sentence"] = (f"Brazil's national grid took {f['solar_mwh_2026'] / 1e6:.1f} TWh from the sun from 1 January to 21 October 2026, {f['solar_change_pct']:.0f}% more "
                             f"than the {f['solar_mwh_2025'] / 1e6:.1f} TWh of the same days of 2025, {f['solar_share_pct_2026']:.1f}% of its output against "
                             f"{f['solar_share_pct_2025']:.1f}%.")
    ld = br[br.variable == "load"].copy(); ld["h"] = ld.ts_utc.str[:13]
    rows = []
    f = answer("q952", "What was Brazil's busiest hour of 2026 so far, against the busiest of the same months of 2025?", "", [], rows, ["ons_brazil_balance_hourly"],
               "ONS's hourly load of Brazil's national interconnected system (SIN), MW, 1 January to 21 October (UTC days) of each year; hours "
               "given in Brasília time (UTC less 3 hours).")
    for y in YRS:
        z = ld[ld.y == y]; top = max(zip(z.value, z.h))
        set_("q952", f, f"peak_mw_{y}", float(top[0])); set_("q952", f, f"peak_hour_utc_{y}", top[1])
        set_("q952", f, f"peak_hour_brasilia_{y}", (pd.Timestamp(top[1] + ":00") - pd.Timedelta(hours=3)).strftime("%Y-%m-%dT%H"))
        rows.append(row("ons_brazil_balance_hourly", "ons:SIN", "load, highest hour", top[1] + ":00:00Z", float(top[0]), "1 January to 21 October", y))
    set_("q952", f, "peak_change_pct", pc(f["peak_mw_2026"], f["peak_mw_2025"]))
    A["q952"]["sentence"] = (f"Brazil's national grid peaked at {f['peak_mw_2026'] / 1e3:.1f} GW at 2 pm Brasília time on 9 October 2026, {abs(f['peak_change_pct']):.1f}% below "
                             f"2025's peak of {f['peak_mw_2025'] / 1e3:.1f} GW, at 2 pm on 26 February 2025 (to 21 October in each year).")
    assert f["peak_hour_brasilia_2026"] == "2026-10-09T14" and f["peak_hour_brasilia_2025"] == "2025-02-26T14"

    # ---------------- q953
    T = "ieso_ontario_demand_hourly"
    on = read(T, usecols=["variable", "ts_utc", "value"]); on = on[(on.variable == "ontario_demand") & on.value.notna()].copy()
    on["loct"] = hshift(on.ts_utc, -5); on = on[on.loct.str[:4].isin(YRS) & (on.loct.str[5:10] <= "10-21")]; on["h"] = on.loct.str[:13]; on = on.drop_duplicates("h", keep="last"); on["y"] = on.h.str[:4]
    rows = []
    f = answer("q953", "What was Ontario's busiest hour of 2026 so far, against the busiest of the same months of 2025?", "", [], rows, [T],
               "IESO's hourly Ontario demand, MW, 1 January to 21 October of each year in Eastern Standard Time (UTC less 5 hours, the hour's "
               "start; daylight time not applied).")
    for y in YRS:
        z = on[on.y == y]; top = max(zip(z.value, z.h)); s_ = z[(z.h.str[5:10] >= "06-01") & (z.h.str[5:10] <= "09-30")]; st = max(zip(s_.value, s_.h))
        set_("q953", f, f"peak_mw_{y}", float(top[0])); set_("q953", f, f"peak_hour_est_{y}", top[1]); set_("q953", f, f"hours_{y}", int(len(z))); set_("q953", f, f"mean_mw_{y}", float(z.value.mean()))
        set_("q953", f, f"summer_peak_mw_{y}", float(st[0])); set_("q953", f, f"summer_peak_hour_est_{y}", st[1])
        rows.append(row(T, "ieso:ontario", "ontario_demand, highest hour", top[1] + ":00:00Z", float(top[0]), "1 January to 21 October (EST)", y))
    set_("q953", f, "peak_change_pct", pc(f["peak_mw_2026"], f["peak_mw_2025"]))
    A["q953"]["sentence"] = (f"Ontario's busiest hour of 2026 so far came in summer heat, {f['peak_mw_2026']:,.0f} MW on 14 July, {f['peak_change_pct']:.1f}% above 2025's "
                             f"{f['peak_mw_2025']:,.0f} MW on 24 June; on average it used {pc(f['mean_mw_2026'], f['mean_mw_2025']):.1f}% more each hour.")
    set_("q953", f, "mean_change_pct", pc(f["mean_mw_2026"], f["mean_mw_2025"]))
    assert f["peak_hour_est_2026"][:10] == "2026-07-14" and f["peak_hour_est_2025"][:10] == "2025-06-24"

    # ---------------- q954
    T = "ieso_generation_fuel_hourly"
    og = read(T, usecols=["variable", "ts_utc", "value"]); og = og[og.variable.str.startswith("generation_") & og.value.notna()].copy()
    og["loct"] = hshift(og.ts_utc, -5); og = og[og.loct.str[:4].isin(YRS) & (og.loct.str[5:10] <= "10-21")]; og["y"] = og.loct.str[:4]; og["k"] = og.variable.str[11:]
    O = og.groupby(["y", "k"]).value.sum()
    rows = []
    f = answer("q954", "How much of Ontario's electricity came from gas in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "IESO's hourly output by fuel of the plants on Ontario's grid (MWh), 1 January to 21 October of each year in Eastern Standard Time.")
    for y in YRS:
        tot = float(O[y].sum()); set_("q954", f, f"total_mwh_{y}", tot)
        for k, v_ in O[y].items():
            set_("q954", f, f"{k}_mwh_{y}", float(v_)); set_("q954", f, f"{k}_share_pct_{y}", float(100 * v_ / tot))
            rows.append(row(T, "ieso:ontario", f"generation_{k}, sum", f"{y}-01-01T00:00:00Z", float(v_), "1 January to 21 October (MWh)", y))
    set_("q954", f, "gas_change_pct", pc(O[("2026", "gas")], O[("2025", "gas")]))
    A["q954"]["sentence"] = (f"Gas made {f['gas_share_pct_2026']:.1f}% of Ontario's electricity from 1 January to 21 October 2026, against {f['gas_share_pct_2025']:.1f}% in the "
                             f"same days of 2025, {f['gas_change_pct']:.0f}% more gas-fired power, while its nuclear share fell from {f['nuclear_share_pct_2025']:.1f}% "
                             f"to {f['nuclear_share_pct_2026']:.1f}%.")

    # ================= AX4. Fuel, credits and trade
    # ---------------- q955
    T = "msha_coal_production_quarterly"
    co = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    co = co[(co.variable == "coal_production") & co.value.notna() & co.ts_utc.str[:4].isin(YRS) & co.ts_utc.str[5:7].isin(["01", "04"])].copy(); co["y"] = co.ts_utc.str[:4]
    rows = []
    f = answer("q955", "How much coal did America's mines dig in 2026 so far, against the same quarters of 2025?", "", [], rows, [T],
               "MSHA's quarterly coal production by mine (short tons), the first two quarters of each year, the quarters the table holds for 2026.")
    for y in YRS:
        z = co[co.y == y]; stt = z.groupby("geo").value.sum(); top = max(stt.index, key=lambda s: (stt[s], s))
        set_("q955", f, f"tons_{y}", float(z.value.sum())); set_("q955", f, f"mines_producing_{y}", int(z[z.value > 0].entity.nunique()))
        set_("q955", f, f"top_state_{y}", top); set_("q955", f, f"top_state_tons_{y}", float(stt[top]))
        for s, v_ in stt.items():
            rows.append(row(T, f"state:{s}", "coal_production, sum", f"{y}-01-01T00:00:00Z", float(v_), "January to June (short tons)", y))
    set_("q955", f, "change_pct", pc(f["tons_2026"], f["tons_2025"]))
    set_("q955", f, "wy_tons_2026", float(co[(co.y == "2026") & (co.geo == "US-WY")].value.sum())); set_("q955", f, "wy_tons_2025", float(co[(co.y == "2025") & (co.geo == "US-WY")].value.sum()))
    A["q955"]["sentence"] = (f"America's coal mines dug {f['tons_2026'] / 1e6:.1f} million short tons in the first half of 2026, {abs(f['change_pct']):.1f}% less than the "
                             f"{f['tons_2025'] / 1e6:.1f} million of the first half of 2025, from {f['mines_producing_2026']} producing mines against "
                             f"{f['mines_producing_2025']}; Wyoming dug {100 * f['wy_tons_2026'] / f['tons_2026']:.0f}%.")

    # ---------------- q956
    T = "epa_rfs_rins_monthly"
    ri = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"]); ri = ri[(ri.variable == "rins_generated") & ri.value.notna()].copy()
    lastm = ri.ts_utc.str[:7].max(); nmr = ri.drop_duplicates("entity", keep="last").set_index("entity").node
    ri = ri[ri.ts_utc.str[:4].isin(YRS) & (ri.ts_utc.str[5:7] <= "09")]; ri["y"] = ri.ts_utc.str[:4]; R = ri.groupby(["y", "entity"]).value.sum()
    rows = []
    f = answer("q956", "How many renewable fuel credits were made in 2026 so far, against the same months of 2025, and for which fuel most?", "", [], rows, [T],
               "EPA's Renewable Fuel Standard: RINs generated each month by D code (D3 cellulosic biofuel, D4 biomass-based diesel, D5 advanced "
               "biofuel, D6 renewable fuel, mostly corn ethanol, D7 cellulosic diesel), January to September of each year.")
    set_("q956", f, "last_month", lastm)
    for y in YRS:
        set_("q956", f, f"total_{y}", float(R[y].sum()))
        for e in sorted(nmr.index):
            set_("q956", f, f"{e[8:]}_{y}", float(R.get((y, e), 0.0))); rows.append(row(T, e, "rins_generated, sum", f"{y}-01-01T00:00:00Z", float(R.get((y, e), 0.0)), "January to September (RINs)", nmr[e]))
    set_("q956", f, "total_change_pct", pc(f["total_2026"], f["total_2025"]))
    top = max(nmr.index, key=lambda e: (R.get(("2026", e), 0.0), e)); set_("q956", f, "top_fuel", nmr[top]); set_("q956", f, "top_share_pct_2026", float(100 * R[("2026", top)] / f["total_2026"]))
    set_("q956", f, "top_change_pct", pc(R[("2026", top)], R[("2025", top)]))
    A["q956"]["sentence"] = (f"{f['total_2026'] / 1e9:.1f} billion renewable fuel credits were made from January to September 2026, {f['total_change_pct']:.1f}% more than the "
                             f"{f['total_2025'] / 1e9:.1f} billion of the same months of 2025; renewable fuel, mostly ethanol, made {f['top_share_pct_2026']:.0f}% of them, "
                             f"and biomass-based diesel rose most, {pc(f['d4_2026'], f['d4_2025']):.0f}%.")
    set_("q956", f, "d4_change_pct", pc(f["d4_2026"], f["d4_2025"]))
    assert f["top_fuel"] == "Renewable Fuel" and max(("d3", "d4", "d5", "d6"), key=lambda k: f[f"{k}_2026"] / f[f"{k}_2025"]) == "d4"

    # ---------------- q957
    T = "cbs_netherlands_electricity_monthly"
    nl = read(T, usecols=["variable", "ts_utc", "value"]); nl = nl[nl.value.notna()].copy(); nl["m"] = nl.ts_utc.str[:7]
    Nl = nl.drop_duplicates(["variable", "m"], keep="last").set_index(["variable", "m"]).value
    lastm = nl[nl.variable == "net_wind"].m.max(); yb = str(int(lastm[:4]) - 1) + lastm[4:]
    rows = []
    f = answer("q957", "How much electricity did the Netherlands make from the wind in the newest month held, against the same month a year before?", "", [], rows, [T],
               "In part: the newest month held is July 2026. Statistics Netherlands (CBS), monthly electricity balance, net production by source (MWh).")
    set_("q957", f, "last_month", lastm)
    for m, tag in ((lastm, "now"), (yb, "year_before")):
        for k in ("net_wind", "net_wind_offshore", "net_wind_onshore", "net_solar", "net_natural_gas", "net_production", "net_consumption"):
            set_("q957", f, f"{k}_mwh_{tag}", float(Nl[(k, m)])); rows.append(row(T, "cbs:nl", k, m + "-01T00:00:00Z", float(Nl[(k, m)]), "month (MWh)", tag))
        set_("q957", f, f"wind_share_pct_{tag}", float(100 * Nl[("net_wind", m)] / Nl[("net_production", m)]))
    set_("q957", f, "wind_change_pct", pc(Nl[("net_wind", lastm)], Nl[("net_wind", yb)])); set_("q957", f, "offshore_change_pct", pc(Nl[("net_wind_offshore", lastm)], Nl[("net_wind_offshore", yb)]))
    A["q957"]["sentence"] = (f"In part (July, the newest month held): the Netherlands made {f['net_wind_mwh_now'] / 1e6:.2f} TWh from the wind in July 2026, "
                             f"{f['wind_change_pct']:.0f}% more than in July 2025, {f['wind_share_pct_now']:.0f}% of its output; the sun made more, "
                             f"{f['net_solar_mwh_now'] / 1e6:.2f} TWh.")

    # ---------------- q958
    T = "smard_germany_monthly"
    sm = read(T, usecols=["variable"])
    rows = []
    f = answer("q958", "Did Germany bring in more electricity from its neighbours than it sent them in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: the table holds Germany's generation by source and its grid load, no imports or exports.")
    set_("q958", f, "refused", "smard_germany_monthly holds no imports or exports"); set_("q958", f, "variables", ",".join(sorted(sm.variable.unique())))
    A["q958"]["sentence"] = "Refused as asked: the table holds Germany's generation by source and its grid load, no imports or exports."
    A["q958"]["refused"] = True

    # ---------------- q959
    T = "bfe_ch_electricity_wednesdays"
    ch_ = read(T, usecols=["variable", "ts_utc", "value"]); ch_ = ch_[ch_.ts_utc.str[:4].isin(YRS) & (ch_.ts_utc.str[5:7] <= "06") & ch_.value.notna()].copy(); ch_["d"] = ch_.ts_utc.str[:10]
    W = ch_.pivot_table(index="d", columns="variable", values="value", aggfunc="last").dropna(subset=["imports", "exports"])
    rows = []
    f = answer("q959", "On the Wednesdays held in 2026, did Switzerland bring in electricity or send it out, against the same Wednesdays of 2025?", "", [], rows, [T],
               "The Swiss Federal Office of Energy's weekly balance, one Wednesday a week (MWh a day), the Wednesdays of January to June of each "
               "year (25 in 2026, 26 in 2025, which began on a Wednesday, New Year's Day).")
    for y in YRS:
        z = W[W.index.str[:4] == y]; net = z.imports - z.exports
        set_("q959", f, f"wednesdays_{y}", int(len(z))); set_("q959", f, f"net_import_mwh_{y}", float(net.sum())); set_("q959", f, f"days_net_import_{y}", int((net > 0).sum()))
        set_("q959", f, f"imports_mwh_{y}", float(z.imports.sum())); set_("q959", f, f"exports_mwh_{y}", float(z.exports.sum())); set_("q959", f, f"first_{y}", z.index.min()); set_("q959", f, f"last_{y}", z.index.max())
        set_("q959", f, f"net_import_q1_mwh_{y}", float(net[net.index.str[5:7] <= "03"].sum())); set_("q959", f, f"net_import_q2_mwh_{y}", float(net[net.index.str[5:7] >= "04"].sum()))
        for d, v_ in net.items():
            rows.append(row(T, "bfe_weekly:ch", "imports less exports", d + "T00:00:00Z", float(v_), "Wednesday (MWh)", y))
    A["q959"]["sentence"] = (f"Both, by season: on the {f['wednesdays_2026']} Wednesdays of January to June 2026 Switzerland brought in {f['net_import_mwh_2026'] / 1e3:,.0f} "
                             f"thousand MWh more than it sent out, against a net {abs(f['net_import_mwh_2025']) / 1e3:,.0f} thousand sent out on the "
                             f"{f['wednesdays_2025']} of 2025; it brought power in on winter Wednesdays and sent it out in spring in both years.")
    assert f["net_import_mwh_2026"] > 0 > f["net_import_mwh_2025"] and f["net_import_q1_mwh_2026"] > 0 > f["net_import_q2_mwh_2026"] and f["net_import_q1_mwh_2025"] > 0 > f["net_import_q2_mwh_2025"]

    # ---------------- q960
    T = "energinet_dk_production_hourly"
    dk = chunks(T, ["variable", "ts_utc", "value"], lambda ch: ch[ch.ts_utc.astype(str).str[:4].isin(YRS) & (ch.ts_utc.astype(str).str[5:10] <= "10-12") & ch.value.notna()])
    dk["y"] = dk.ts_utc.str[:4]; D = dk.groupby(["y", "variable"]).value.sum()
    rows = []
    f = answer("q960", "How much of Denmark's electricity came from offshore wind in 2026 so far, against the same months of 2025?", "", [], rows, [T],
               "Energinet's hourly production and consumption for Denmark's two price areas (DK1 and DK2, MWh), 1 January to 12 October (UTC days) "
               "of each year; offshore wind (both size classes) over gross consumption.")
    for y in YRS:
        off = float(D[(y, "offshore_wind_ge100mw")] + D[(y, "offshore_wind_lt100mw")]); onw = float(D[(y, "onshore_wind_ge50kw")] + D[(y, "onshore_wind_lt50kw")])
        sol = float(sum(D[(y, k)] for k in ("solar_power_ge10lt40kw", "solar_power_ge40kw", "solar_power_lt10kw", "solar_power_self_con")))
        set_("q960", f, f"offshore_mwh_{y}", off); set_("q960", f, f"onshore_mwh_{y}", onw); set_("q960", f, f"solar_mwh_{y}", sol); set_("q960", f, f"consumption_mwh_{y}", float(D[(y, "gross_consumption")]))
        set_("q960", f, f"offshore_of_consumption_pct_{y}", float(100 * off / D[(y, "gross_consumption")])); set_("q960", f, f"wind_of_consumption_pct_{y}", float(100 * (off + onw) / D[(y, "gross_consumption")]))
        for k, v_ in (("offshore wind", off), ("onshore wind", onw), ("solar", sol), ("gross consumption", float(D[(y, "gross_consumption")]))):
            rows.append(row(T, "energinet:DK", f"{k}, sum", f"{y}-01-01T00:00:00Z", v_, "1 January to 12 October (MWh)", y))
    set_("q960", f, "offshore_change_pct", pc(f["offshore_mwh_2026"], f["offshore_mwh_2025"]))
    A["q960"]["sentence"] = (f"Offshore wind made {f['offshore_of_consumption_pct_2026']:.0f}% of the electricity Denmark used from 1 January to 12 October 2026, against "
                             f"{f['offshore_of_consumption_pct_2025']:.0f}% in the same days of 2025: {f['offshore_mwh_2026'] / 1e6:.1f} TWh, {f['offshore_change_pct']:.0f}% more; "
                             f"all wind made {f['wind_of_consumption_pct_2026']:.0f}%.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ax.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAX.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
