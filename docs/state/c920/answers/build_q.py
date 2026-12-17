"""Chain 920, Part Q, route 1: answer the twenty questions of questions_q.md (q281 to q300) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q281.csv to q300.csv,
their .py and .do files, and answersQ.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_q.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(281, 301)]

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


CT = "America/Chicago"
DIM = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def wavg(pairs):
    """A price weighted by sales: sum(sales * price) / sum(sales)."""
    return sum(a * b for a, b in pairs) / sum(a for a, b in pairs)


def main():
    mm12 = lambda y: [f"{y}-{mm:02d}" for mm in range(1, 13)]
    # ================= shared reads: retail sales, customers and prices (EIA-861M)
    T1, T8 = "eia_retail_sales_monthly", "eia_retail_electricity_prices"
    rs = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = rs.entity.str.split(":", expand=True)
    rs = rs.assign(kind=p_[1], st=p_[2], sec=p_[3], m=rs.ts_utc.str[:7])
    ep = read(T8, usecols=["entity", "variable", "ts_utc", "value"])
    q_ = ep.entity.str.split(":", expand=True)
    ep = ep.assign(st=q_[2], sec=q_[3], m=ep.ts_utc.str[:7])
    SAL = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "retail_sales"].itertuples()}
    CUS = {(r.st, r.sec, r.m): r for r in rs[rs.kind == "customers"].itertuples()}
    PRI = {(r.st, r.sec, r.m): r for r in ep.itertuples()}
    lme = max(int(m_[5:7]) for (s_, c_, m_) in PRI if s_ == "US" and c_ == "RES" and m_[:4] == "2026")
    mm26 = [f"2026-{mm:02d}" for mm in range(1, lme + 1)]

    # population: the Census Bureau's estimate on 1 July, the sum of each state's counties
    T2 = "census_county_population"
    cp = read(T2, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    cp = cp[(cp.variable == "population_estimate") & ~cp.entity.str.startswith("census:county:72")].assign(y=lambda x: x.ts_utc.str[:4], st=lambda x: x.geo.str[3:]).drop_duplicates(["entity", "y"])
    py = cp.y.max()

    # ================= BI. The turn of the year, for the plants
    T14, T15, T16, T17 = "eia860m_planned_generators", "eia860m_operating_generators", "eia860m_retired_generators", "eia860m_retired_generators_all"
    pl = read(T14); og = read(T15); rt = read(T16); ra = read(T17)
    vint = og.vintage.iloc[0]
    assert set(pl.vintage) == {vint} and set(rt.vintage) == {vint}, (set(pl.vintage), set(rt.vintage))
    print("vintage", vint, "retired_all vintages", sorted(set(ra.vintage))[:3])

    # ---------------- q281: what is set to close in December 2026, and do plants close in a rush at the year's end
    rows = []; spec = []
    d26 = og[og.planned_retirement_date.fillna("").str.startswith("2026-12")]
    n26 = og[og.planned_retirement_date.fillna("").str.startswith("2026-11")]
    for r in d26.itertuples():
        rows.append(row(T15, r.entity_id, "nameplate_mw", r.planned_retirement_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "dec26", f"{r.name}; {r.state}; {r.energy_source_label}; {r.technology}"))
    for r in n26.itertuples():
        rows.append(row(T15, r.entity_id, "nameplate_mw", r.planned_retirement_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "nov26", f"{r.name}; {r.state}; {r.energy_source_label}"))
    r26 = rt[rt.retirement_date.fillna("").str.startswith("2026")]
    for r in r26.itertuples():
        rows.append(row(T16, r.entity_id, "nameplate_mw", r.retirement_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "ret26", f"{r.name}; {r.state}; {r.energy_source_label}"))
    ra2 = ra.assign(y=ra.retirement_date.fillna("").str[:4], mo=ra.retirement_date.fillna("").str[5:7])
    yrs1 = [str(y) for y in range(2012, 2026)]
    decsh = {}
    for y in yrs1:
        x = ra2[ra2.y == y]
        for r in x.itertuples():
            rows.append(row(T17, r.entity_id, "nameplate_mw", r.retirement_date[:7] + "-01T00:00:00Z", r.nameplate_mw, f"all{y}" if r.mo != "12" else f"dec{y}", r.name))
        spec += [["sum", f"dec_mw_{y}", f"dec{y}"], ["sum", f"rest_mw_{y}", f"all{y}"]]
    spec += [["sum", "dec26_mw", "dec26"], ["count", "dec26_units", "dec26"], ["sum", "nov26_mw", "nov26"], ["sum", "ret26_mw", "ret26"], ["count", "ret26_units", "ret26"]]
    f = answer("q281", "How much generating capacity is set to close in the last month of 2026, and what does it burn?", "", spec, rows, [T15, T16, T17],
               f"EIA-860M, vintage {vint}: units running with a planned retirement in November or December 2026 (as their owners reported them), units retired from January 2026, and every unit retired from 2012 to 2025 "
               f"with its month (the table of all retirements, vintage {sorted(set(ra.vintage))[-1]}). Nameplate MW. A planned retirement is an owner's plan and can move; 'December' is the month EIA records, not the day.")
    g = A["q281"]["figures"]
    for y in yrs1:
        tot = f[f"dec_mw_{y}"] + f[f"rest_mw_{y}"]
        decsh[y] = f[f"dec_mw_{y}"] / tot * 100 if tot else 0.0
        g[f"dec_share_{y}"] = decsh[y]
    fu = d26.groupby("energy_source_label").nameplate_mw.sum().sort_values(ascending=False)
    g.update({"dec26_by_fuel": {k: float(v) for k, v in fu.items()}, "dec26_plants": int(d26.plant_id.nunique()), "dec_share_median": median(list(decsh.values())),
              "dec26_largest": ", ".join(f"{r.name} ({r.state}, {r.nameplate_mw:,.0f} MW)" for r in d26.groupby(["plant_id", "name", "state"], as_index=False).nameplate_mw.sum().sort_values("nameplate_mw", ascending=False).head(3).itertuples())})
    yhi = max(yrs1, key=lambda y: decsh[y])
    A["q281"]["sentence"] = (f"{f['dec26_mw'] / 1e3:.1f} GW in {f['dec26_units']} units at {g['dec26_plants']} plants is set to close in December 2026: " +
                             ", ".join(f"{k.lower()} {v / 1e3:.2f} GW" for k, v in fu.items() if v >= 10) +
                             f"; largest {g['dec26_largest']}. From January to October 2026, {f['ret26_mw'] / 1e3:.1f} GW closed. From 2012 to 2025 December took a median "
                             f"{g['dec_share_median']:.0f}% of a year's closed capacity (most: {yhi}, {decsh[yhi]:.0f}%), against 8% if spread evenly.")

    # ---------------- q282: of what was planned to switch on in 2026, how much has not
    rows = []; spec = []
    a26 = og[og.operating_year == 2026]
    p26 = pl[pl.planned_operation_date.fillna("").str.startswith("2026")]
    late = p26[p26.planned_operation_date.str[:7] <= vint]
    for r in a26.itertuples():
        rows.append(row(T15, r.entity_id, "nameplate_mw", f"2026-{int(r.operating_month):02d}-01T00:00:00Z", r.nameplate_mw, "on26", f"{r.name}; {r.state}; {r.technology}"))
    for r in p26.itertuples():
        rows.append(row(T14, r.entity_id, "nameplate_mw", r.planned_operation_date[:7] + "-01T00:00:00Z", r.nameplate_mw, "late26" if r.planned_operation_date[:7] <= vint else "left26",
                        f"{r.name}; {r.state}; {r.technology}; {r.eia_status}"))
    spec = [["sum", "on_mw", "on26"], ["count", "on_units", "on26"], ["sum", "late_mw", "late26"], ["count", "late_units", "late26"], ["sum", "left_mw", "left26"], ["count", "left_units", "left26"]]
    f = answer("q282", "Of the power plants planned to switch on in 2026, how much has not switched on with the year nearly over?", "", spec, rows, [T15, T14],
               f"EIA-860M, vintage {vint}: units running that began in 2026, and units not yet running whose planned start, as the owner reported it to EIA for {vint}, falls in 2026. "
               "Only this one vintage is held, so a unit whose start was already moved from 2026 into 2027 before it cannot be seen: the slippage counted here is a floor. Nameplate MW.")
    g = A["q282"]["figures"]
    g["left_uc_mw"] = float(p26[(p26.planned_operation_date.str[:7] > vint) & (p26.status == "under_construction")].nameplate_mw.sum())
    g["late_by_tech"] = {k: float(v) for k, v in late.groupby("technology").nameplate_mw.sum().sort_values(ascending=False).items()}
    g["left_by_tech"] = {k: float(v) for k, v in p26[p26.planned_operation_date.str[:7] > vint].groupby("technology").nameplate_mw.sum().sort_values(ascending=False).items()}
    lm = int(vint[5:7])
    A["q282"]["sentence"] = (f"From January to {MON[lm - 1]} 2026, {f['on_mw'] / 1e3:.1f} GW switched on in {f['on_units']} units. Still waiting with a 2026 date: {f['left_mw'] / 1e3:.1f} GW planned for "
                             f"{MON[lm]} or {MON[lm + 1] if lm < 11 else 'December'} ({g['left_uc_mw'] / 1e3:.1f} GW of it under construction)" +
                             (f", and {f['late_mw'] / 1e3:.1f} GW whose planned month has already passed" if f["late_units"] else "") + ". "
                             f"Planned-for-2026 capacity not yet running: {(f['left_mw'] + f['late_mw']) / (f['on_mw'] + f['left_mw'] + f['late_mw']) * 100:.0f}% of the year's total.")

    # ---------------- q283: January 2027 against January 2026
    rows = []; spec = []
    j27 = pl[pl.planned_operation_date.fillna("").str.startswith("2027-01")]
    j26 = og[(og.operating_year == 2026) & (og.operating_month == 1)]
    for r in j27.itertuples():
        rows.append(row(T14, r.entity_id, "nameplate_mw", "2027-01-01T00:00:00Z", r.nameplate_mw, "j27", f"{r.name}; {r.state}; {r.technology}; {r.eia_status}"))
    for r in j26.itertuples():
        rows.append(row(T15, r.entity_id, "nameplate_mw", "2026-01-01T00:00:00Z", r.nameplate_mw, "j26", f"{r.name}; {r.state}; {r.technology}"))
    m26 = {}
    for mo in range(1, 13):
        x = og[(og.operating_year == 2026) & (og.operating_month == mo)]
        if len(x):
            m26[mo] = float(x.nameplate_mw.sum())
    spec = [["sum", "j27_mw", "j27"], ["count", "j27_units", "j27"], ["sum", "j26_mw", "j26"], ["count", "j26_units", "j26"], ["pct", "j27_vs_j26", "j27_mw", "j26_mw"]]
    f = answer("q283", "What is planned to switch on in January 2027, against what switched on in January 2026?", "", spec, rows, [T14, T15],
               f"EIA-860M, vintage {vint}: units planned to start in January 2027 (owners' plans, which slip; see q282) against units running that began in January 2026. Nameplate MW; a battery counts its MW, not its MWh.")
    g = A["q283"]["figures"]
    g["j27_by_tech"] = {k: float(v) for k, v in j27.groupby("technology").nameplate_mw.sum().sort_values(ascending=False).items()}
    g["j26_by_tech"] = {k: float(v) for k, v in j26.groupby("technology").nameplate_mw.sum().sort_values(ascending=False).items()}
    g["mw_2026_by_month"] = m26
    g["j27_uc_mw"] = float(j27[j27.status == "under_construction"].nameplate_mw.sum())
    t27 = list(g["j27_by_tech"].items())[:3]
    A["q283"]["sentence"] = (f"{f['j27_mw'] / 1e3:.1f} GW in {f['j27_units']} units is planned for January 2027 ({g['j27_uc_mw'] / 1e3:.1f} GW of it under construction), against {f['j26_mw'] / 1e3:.1f} GW "
                             f"that switched on in January 2026 ({f['j27_vs_j26']:+.0f}%). January 2027's largest kinds: " + ", ".join(f"{k.lower()} {v / 1e3:.1f} GW" for k, v in t27) + ".")

    # ---------------- q284: how much of the year each kind of plant runs
    T18 = "eia_capacity_factors_annual"
    cf = read(T18, usecols=["entity", "variable", "ts_utc", "value"])
    cf = cf[cf.variable == "capacity_factor"].assign(y=lambda x: x.ts_utc.str[:4])
    ly = cf.y.max()
    rows = []; spec = []
    for r in cf[cf.y.isin([ly, "2015"])].itertuples():
        k = r.entity.split(":", 1)[1]
        rows.append(row(T18, r.entity, "capacity_factor", r.ts_utc, r.value, f"{k}_{r.y}", k))
        spec.append(["val", f"cf_{k.replace(':', '_')}_{r.y}", f"{k}_{r.y}"])
    f = answer("q284", "Over a year, how much of the time do the country's nuclear plants run at full power, against gas, coal, wind and sun?", "", spec, rows, [T18],
               f"EIA, Electric Power Annual, Tables 4.8.A and 4.8.B: capacity factors of US utility-scale plants by kind, {ly} and 2015. A capacity factor is the power made over what the plants would make "
               "at full power all year: it counts time off for repairs and refuelling, time held back because power was not needed or was cheaper elsewhere, and for wind and sun the weather and the night.")
    g = A["q284"]["figures"]
    kinds = sorted(set(r.entity.split(":", 1)[1] for r in cf[cf.y == ly].itertuples()), key=lambda k: -f[f"cf_{k.replace(':', '_')}_{ly}"])
    g["ranked"] = [f"{k} {f[f'cf_{k.replace(chr(58), chr(95))}_{ly}'] * 100:.1f}%" for k in kinds]
    pick = [k for k in kinds if k in ("nuclear:all", "natural_gas:combined_cycle", "coal:all", "wind:all", "solar:photovoltaic", "hydroelectric:all", "natural_gas:gas_turbine")]
    A["q284"]["sentence"] = (f"In {ly}, by EIA's capacity factor: " + "; ".join(f"{k.split(':')[0].replace('_', ' ')}{' (' + k.split(':')[1].replace('_', ' ') + ')' if k.split(':')[1] != 'all' else ''} "
                                                                         f"{f['cf_' + k.replace(':', '_') + '_' + ly] * 100:.0f}%" for k in pick) +
                             ". Nuclear ran nearly all year; gas peakers, built to start for the busiest hours, ran least.")

    # ---------------- q285: grid batteries for each person, by state
    rows = []; spec = []
    bt = og[(og.technology == "Batteries") & (og.eia_status == "OP")]
    pst = cp[cp.y == py].groupby("st").value.sum()
    for r in bt.itertuples():
        rows.append(row(T15, r.entity_id, "nameplate_mw", f"{int(r.operating_year)}-{int(r.operating_month):02d}-01T00:00:00Z", r.nameplate_mw, f"b_{r.state}", r.name))
    for r in cp[cp.y == py].itertuples():
        rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"pop_{r.st}", r.entity[14:]))
    sts = sorted(set(bt.state) & set(pst.index))
    for s_ in sts:
        spec += [["sum", f"mw_{s_}", f"b_{s_}"], ["sum", f"pop_{s_}", f"pop_{s_}"], ["ratio", f"mw_per_m_{s_}", f"mw_{s_}", f"pop_{s_}"]]
    f = answer("q285", "Which state has the most grid batteries for each person who lives there?", "", spec, rows, [T15, T2],
               f"EIA-860M, vintage {vint}: battery units running (technology 'Batteries', EIA status OP), nameplate MW, by state, over the Census Bureau's estimate of {py}'s population (1 July). "
               "Watts for each resident: MW times a million over the population. A state with no battery has none counted. MW is the battery's power, not the hours it can run.")
    g = A["q285"]["figures"]
    w = {s_: f[f"mw_per_m_{s_}"] * 1e6 for s_ in sts}
    rk = sorted(sts, key=lambda s_: -w[s_])
    usmw = float(bt.nameplate_mw.sum()); uspop = float(pst.sum())
    g.update({"w_pp": {s_: w[s_] for s_ in rk}, "us_mw": usmw, "us_pop": uspop, "us_w_pp": usmw * 1e6 / uspop, "n_states_with": len(sts),
              "none": ",".join(sorted(set(STATES) - set(sts))), "rank_CA": rk.index("CA") + 1 if "CA" in rk else None, "rank_TX": rk.index("TX") + 1 if "TX" in rk else None})
    A["q285"]["sentence"] = (f"{rk[0]}: {w[rk[0]]:.0f} watts of grid battery for each resident, then {rk[1]} ({w[rk[1]]:.0f}) and {rk[2]} ({w[rk[2]]:.0f}); the US {g['us_w_pp']:.0f}. "
                             f"California ranks {g['rank_CA']} ({w['CA']:.0f}), Texas {g['rank_TX']} ({w['TX']:.0f}). "
                             + (f"No battery is running in {len(STATES) - len(sts)} ({g['none'].replace(',', ', ')})." if g["none"] else "Every state has one."))

    # ================= BJ. Homes and their bills
    # ---------------- q286: homes buying electricity, 2020 against 2026, by state
    rows = []; spec = []
    for st in STATES + ["US"]:
        if not all((st, "RES", m_) in CUS for m_ in [f"2020-{mm:02d}" for mm in range(1, lme + 1)] + mm26):
            continue
        for y, ms in ((2020, [f"2020-{mm:02d}" for mm in range(1, lme + 1)]), (2026, mm26)):
            for m_ in ms:
                c = CUS[(st, "RES", m_)]; rows.append(row(T1, c.entity, "customers", c.ts_utc, c.value, f"c{y}_{st}", m_))
        spec += [["mean", f"c2020_{st}", f"c2020_{st}"], ["mean", f"c2026_{st}", f"c2026_{st}"], ["pct", f"grow_{st}", f"c2026_{st}", f"c2020_{st}"], ["diff", f"add_{st}", f"c2026_{st}", f"c2020_{st}"]]
    f = answer("q286", "In which states has the number of homes buying electricity grown most since 2020?", "", spec, rows, [T1],
               f"EIA-861M, residential customers (accounts) by state, the average of January to {MON[lme - 1]} 2020 against the same months of 2026. An account is a home's meter: a new apartment adds one, "
               "a second home adds one, a home left empty may keep one. Accounts are not people.")
    g = A["q286"]["figures"]
    sts = [s_ for s_ in STATES if f"grow_{s_}" in f]
    rk = sorted(sts, key=lambda s_: -f[f"grow_{s_}"]); ra_ = sorted(sts, key=lambda s_: -f[f"add_{s_}"])
    g.update({"ranked_pct": rk, "ranked_added": ra_, "n_states": len(sts), "n_fell": sum(1 for s_ in sts if f[f"grow_{s_}"] < 0)})
    A["q286"]["sentence"] = (f"By share: {rk[0]} {f['grow_' + rk[0]]:+.1f}%, {rk[1]} {f['grow_' + rk[1]]:+.1f}%, {rk[2]} {f['grow_' + rk[2]]:+.1f}%, January to {MON[lme - 1]} 2026 against 2020; "
                             f"the US {f['grow_US']:+.1f}% ({f['add_US'] / 1e6:.1f} million more homes). By number: {ra_[0]} +{f['add_' + ra_[0]] / 1e3:,.0f} thousand, {ra_[1]} +{f['add_' + ra_[1]] / 1e3:,.0f} thousand, "
                             f"{ra_[2]} +{f['add_' + ra_[2]] / 1e3:,.0f} thousand. Least: {rk[-1]} {f['grow_' + rk[-1]]:+.1f}%" + (f"; {g['n_fell']} fell." if g["n_fell"] else "."))

    # ---------------- q287 to q289: the utilities' homes (EIA-861, 2025)
    T19 = "eia861_utility_sales"
    us_ = read(T19, usecols=["entity", "variable", "ts_utc", "value", "node", "x_utility_number", "x_state", "x_part", "x_service_type", "x_ownership", "x_data_type"])
    u25 = us_[us_.ts_utc.str.startswith("2025") & us_.variable.str.startswith("residential_")].copy()
    ly9 = "2025"
    print("q287 rows 2025", len(u25), "data types", sorted(set(u25.x_data_type)))
    W = u25.pivot_table(index=["entity", "node", "x_utility_number", "x_state", "x_part", "x_service_type", "x_ownership"], columns="variable", values="value", aggfunc="first").reset_index()
    W["x_utility_number"] = W.x_utility_number.astype(str)

    # q287: the utility that bills the most homes, bundled and delivery customers counted (a home on a retail supplier still gets its utility's delivery bill)
    rows = []; spec = []
    bd = W[W.x_service_type.isin(["Bundled", "Delivery"]) & (W.x_ownership != "Retail Power Marketer") & W.residential_customers.notna()]
    for r in bd.itertuples():
        rows.append(row(T19, r.entity, "residential_customers", f"{ly9}-01-01T00:00:00Z", r.residential_customers, f"u_{r.x_utility_number}", f"{r.node}; {r.x_state}; {r.x_service_type}; {r.x_ownership}"))
    tot = bd.groupby(["x_utility_number"]).residential_customers.sum().sort_values(ascending=False)
    for u in tot.index[:10]:
        spec.append(["sum", f"homes_{u}", f"u_{u}"])
    for m_ in mm12(2025):
        c = CUS[("US", "RES", m_)]; rows.append(row(T1, c.entity, "customers", c.ts_utc, c.value, "us", m_))
    spec += [["mean", "us_homes", "us"]]
    for i, u in enumerate(tot.index[:10]):
        spec.append(["ratio", f"share_{u}", f"homes_{u}", "us_homes"])
    f = answer("q287", "Which electricity company sends bills to the most American homes?", "", spec, rows, [T19, T1],
               "EIA-861, 2025: each utility's residential customers summed over the states it serves, bundled service and delivery-only service (a home that buys its power from a retail supplier "
               "still pays its utility for the wires); retail power marketers are not counted as utilities here (Texas's retail electric providers among them). Against the US average of the year's monthly "
               "residential accounts (EIA-861M). A holding company with several utilities (for example a parent with utilities in several states under different names) counts each utility apart.")
    g = A["q287"]["figures"]
    nm = bd.groupby("x_utility_number").node.first()
    g["top10"] = [f"{nm[u]} {f['homes_' + u] / 1e6:.2f} million ({f['share_' + u] * 100:.1f}%)" for u in tot.index[:10]]
    g["top10_share"] = sum(f["share_" + u] for u in tot.index[:10]) * 100
    g["n_utilities"] = int(tot.size)
    u0, u1, u2 = tot.index[:3]
    A["q287"]["sentence"] = (f"{nm[u0]}: {f['homes_' + u0] / 1e6:.2f} million homes in 2025, {f['share_' + u0] * 100:.1f}% of the country's; then {nm[u1]} ({f['homes_' + u1] / 1e6:.2f} million) and "
                             f"{nm[u2]} ({f['homes_' + u2] / 1e6:.2f} million). The ten largest of {g['n_utilities']:,} utilities bill {g['top10_share']:.0f}% of American homes.")

    # q288: homes that buy from a retail supplier (energy only), and what they pay against their utility's own homes in the same state
    rows = []; spec = []
    en = W[(W.x_service_type == "Energy") & W.residential_customers.notna()]
    dl = W[(W.x_service_type == "Delivery") & W.residential_sales.notna() & W.residential_revenue.notna()]
    bi = W[(W.x_service_type == "Bundled") & (W.x_ownership == "Investor Owned") & (W.x_part == "A") & W.residential_sales.notna() & W.residential_revenue.notna()]
    tx = W[(W.x_service_type == "Bundled") & (W.x_ownership == "Retail Power Marketer") & W.residential_customers.notna()]
    for r in en.itertuples():
        rows.append(row(T19, r.entity, "residential_customers", f"{ly9}-01-01T00:00:00Z", r.residential_customers, "cus_rpm" if r.x_ownership == "Retail Power Marketer" else "cus_cca" if r.x_ownership == "Community Choice Aggregator" else "cus_oth", f"{r.node}; {r.x_state}"))
    for r in tx.itertuples():
        rows.append(row(T19, r.entity, "residential_customers", f"{ly9}-01-01T00:00:00Z", r.residential_customers, "cus_rep", f"{r.node}; {r.x_state}"))
    cmp_ = []
    for st in sorted(set(en[en.x_ownership == "Retail Power Marketer"].x_state)):
        e_ = en[(en.x_state == st) & (en.x_ownership == "Retail Power Marketer") & en.residential_sales.notna() & en.residential_revenue.notna()]
        d_ = dl[dl.x_state == st]; b_ = bi[bi.x_state == st]
        if e_.residential_sales.sum() <= 0 or d_.residential_sales.sum() <= 0 or b_.residential_sales.sum() <= 0:
            continue
        cmp_.append(st)
        for k, df in (("es", e_), ("ds", d_), ("bs", b_)):
            for r in df.itertuples():
                rows.append(row(T19, r.entity, "residential_sales", f"{ly9}-01-01T00:00:00Z", r.residential_sales, f"{k}_{st}", r.node))
                rows.append(row(T19, r.entity, "residential_revenue", f"{ly9}-01-01T00:00:00Z", r.residential_revenue, f"{k[0]}r_{st}", r.node))
        spec += [["sum", f"es_{st}", f"es_{st}"], ["sum", f"er_{st}", f"er_{st}"], ["sum", f"ds_{st}", f"ds_{st}"], ["sum", f"dr_{st}", f"dr_{st}"], ["sum", f"bs_{st}", f"bs_{st}"], ["sum", f"br_{st}", f"br_{st}"],
                 ["ratio", f"energy_{st}", f"er_{st}", f"es_{st}"], ["ratio", f"wires_{st}", f"dr_{st}", f"ds_{st}"], ["ratio", f"bundled_{st}", f"br_{st}", f"bs_{st}"]]
    spec = [["sum", "rpm_homes", "cus_rpm"], ["sum", "cca_homes", "cus_cca"], ["sum", "oth_homes", "cus_oth"], ["sum", "rep_homes", "cus_rep"]] + spec
    f = answer("q288", "How many American homes buy their electricity from a company other than their utility, and do they pay more or less?", "", spec, rows, [T19],
               "EIA-861, 2025, residential: customers of energy-only service, by kind of seller (retail power marketers; community choice aggregators, which a town or county chooses for its residents); "
               "Texas's retail electric providers apart (in Texas's open areas every home buys from one, there is no utility price to set against). The price: in each state with marketers, "
               "a marketer's home pays the marketer's energy price (its revenue over its sales) plus the wires price of the state's delivery-only service (the utilities' delivery revenue over delivery sales), "
               "set against the bundled price of the state's investor-owned utilities (revenue over sales). These are averages over all homes of each kind, not one home's offer, and the wires price is shared "
               "by marketer and aggregator homes. Cents per kWh, not adjusted for inflation.")
    g = A["q288"]["figures"]
    pay = {}
    for st in cmp_:
        pay[st] = (f[f"energy_{st}"] + f[f"wires_{st}"]) / 10, f[f"bundled_{st}"] / 10
        g[f"choice_cents_{st}"], g[f"utility_cents_{st}"] = pay[st]
    more = [st for st in cmp_ if pay[st][0] > pay[st][1]]
    sw_ = sum(f[f"es_{st}"] for st in cmp_)
    wch = sum(f[f"es_{st}"] * pay[st][0] for st in cmp_) / sw_; wut = sum(f[f"es_{st}"] * pay[st][1] for st in cmp_) / sw_
    g.update({"states_compared": ",".join(cmp_), "states_more": ",".join(more), "choice_cents_w": wch, "utility_cents_w": wut, "diff_pct_w": (wch / wut - 1) * 100})
    A["q288"]["sentence"] = (f"In 2025, {f['rpm_homes'] / 1e6:.1f} million homes bought their power from a retail supplier and {f['cca_homes'] / 1e6:.1f} million through a town's or county's "
                             f"choice aggregator, beside {f['rep_homes'] / 1e6:.1f} million Texans who must buy from a retail provider. Supplier homes paid more than their utility's own homes in "
                             f"{len(more)} of the {len(cmp_)} states compared: on average {wch:.1f} cents a kWh, energy and wires, against {wut:.1f} ({g['diff_pct_w']:+.0f}%), weighted by the suppliers' sales.")

    # q289: co-ops and towns' own utilities against investor-owned utilities, bundled service
    rows = []; spec = []
    OWN = {"Investor Owned": "iou", "Cooperative": "coop", "Municipal": "muni"}
    bb = W[(W.x_service_type == "Bundled") & (W.x_part == "A") & W.x_ownership.isin(OWN) & W.residential_sales.notna() & W.residential_revenue.notna() & (W.residential_sales > 0)]
    for r in bb.itertuples():
        k = OWN[r.x_ownership]
        rows.append(row(T19, r.entity, "residential_sales", f"{ly9}-01-01T00:00:00Z", r.residential_sales, f"s_{k}", f"{r.node}; {r.x_state}"))
        rows.append(row(T19, r.entity, "residential_revenue", f"{ly9}-01-01T00:00:00Z", r.residential_revenue, f"r_{k}", f"{r.node}; {r.x_state}"))
        rows.append(row(T19, r.entity, "residential_sales", f"{ly9}-01-01T00:00:00Z", r.residential_sales, f"s_{k}_{r.x_state}", r.node))
        rows.append(row(T19, r.entity, "residential_revenue", f"{ly9}-01-01T00:00:00Z", r.residential_revenue, f"r_{k}_{r.x_state}", r.node))
    for k in OWN.values():
        spec += [["sum", f"s_{k}", f"s_{k}"], ["sum", f"r_{k}", f"r_{k}"], ["ratio", f"usd_mwh_{k}", f"r_{k}", f"s_{k}"]]
    both = sorted(s_ for s_ in STATES if all(((bb.x_state == s_) & (bb.x_ownership == o)).any() for o in ("Investor Owned", "Cooperative")))
    for s_ in both:
        for k in ("iou", "coop", "muni"):
            if ((bb.x_state == s_) & (bb.x_ownership == [o for o, v in OWN.items() if v == k][0])).any():
                spec += [["sum", f"s_{k}_{s_}", f"s_{k}_{s_}"], ["sum", f"r_{k}_{s_}", f"r_{k}_{s_}"], ["ratio", f"usd_mwh_{k}_{s_}", f"r_{k}_{s_}", f"s_{k}_{s_}"]]
    f = answer("q289", "Do homes served by a co-op or a town's own utility pay less for a kilowatt-hour than homes of investor-owned utilities?", "", spec, rows, [T19],
               "EIA-861, 2025, residential, bundled service (the utility both makes or buys the power and delivers it), by owner: investor-owned, cooperative and municipal. A price is revenue over sales, "
               "cents per kWh, every home of each kind together; it is an average, not a tariff. The US averages mix states: co-ops serve mostly rural states, investor-owned utilities most of the coasts, "
               "so the comparison that holds is within each state, given beside. EIA's imputed rows for small utilities are not in the table.")
    g = A["q289"]["figures"]
    cheaper = [s_ for s_ in both if f[f"usd_mwh_coop_{s_}"] < f[f"usd_mwh_iou_{s_}"]]
    mb = [s_ for s_ in both if f"usd_mwh_muni_{s_}" in f]
    mcheap = [s_ for s_ in mb if f[f"usd_mwh_muni_{s_}"] < f[f"usd_mwh_iou_{s_}"]]
    g.update({"states_both": ",".join(both), "coop_cheaper_states": ",".join(cheaper), "n_both": len(both), "n_coop_cheaper": len(cheaper),
              "n_muni_iou": len(mb), "n_muni_cheaper": len(mcheap), "median_gap_cents": median([(f[f"usd_mwh_coop_{s_}"] - f[f"usd_mwh_iou_{s_}"]) / 10 for s_ in both])})
    A["q289"]["sentence"] = (f"Across the country in 2025 a co-op home paid {f['usd_mwh_coop'] / 10:.1f} cents a kWh, a town utility's home {f['usd_mwh_muni'] / 10:.1f} and an investor-owned utility's home "
                             f"{f['usd_mwh_iou'] / 10:.1f}. State by state, co-op homes paid less than investor-owned homes in {len(cheaper)} of the {len(both)} states with both "
                             f"(median gap {g['median_gap_cents']:+.1f} cents), and town utilities' homes less in {len(mcheap)} of {len(mb)}.")

    # ---------------- q290: January's gas bill against January's electricity bill, by state
    T4, T5, T6 = "eia_gas_prices_state_monthly", "eia_gas_consumption_state_monthly", "eia_gas_consumers_state_annual"
    gp = read(T4, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    gc = read(T5, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    gn = read(T6, usecols=["entity", "variable", "ts_utc", "value"]).assign(y=lambda x: x.ts_utc.str[:4])
    GP = {(r.entity, r.m): r for r in gp[gp.entity.str.startswith("eia_gas_price:PRS:")].itertuples()}
    GV = {(r.entity, r.m): r for r in gc[gc.entity.str.startswith("eia_gas_consumption:VRS:")].itertuples()}
    gn = gn[gn.variable == "residential_consumers"]
    ny = gn.y.max()
    GN = {(r.entity, r.y): r for r in gn.itertuples()}
    rows = []; spec = []; ok = []
    for st in STATES + ["US"]:
        a = "NUS" if st == "US" else "S" + st
        kp, kv, kn = (f"eia_gas_price:PRS:{a}", "2026-01"), (f"eia_gas_consumption:VRS:{a}", "2026-01"), (f"eia_gas_consumers:{a}", ny)
        ke = (st, "RES", "2026-01")
        if not (kp in GP and kv in GV and kn in GN and ke in SAL and ke in CUS and ke in PRI):
            continue
        ok.append(st)
        p0, v0, n0 = GP[kp], GV[kv], GN[kn]; s0, c0, e0 = SAL[ke], CUS[ke], PRI[ke]
        rows += [row(T4, p0.entity, "price", p0.ts_utc, p0.value, f"gp_{st}", "2026-01"), row(T5, v0.entity, "consumption", v0.ts_utc, v0.value, f"gv_{st}", "2026-01"),
                 row(T6, n0.entity, "residential_consumers", n0.ts_utc, n0.value, f"gn_{st}", ny),
                 row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, f"es_{st}", "2026-01"), row(T1, c0.entity, "customers", c0.ts_utc, c0.value, f"ec_{st}", "2026-01"),
                 row(T8, e0.entity, "retail_price", e0.ts_utc, e0.value, f"ep_{st}", "2026-01")]
        spec += [["val", f"gp_{st}", f"gp_{st}"], ["val", f"gv_{st}", f"gv_{st}"], ["val", f"gn_{st}", f"gn_{st}"], ["val", f"es_{st}", f"es_{st}"], ["val", f"ec_{st}", f"ec_{st}"], ["val", f"ep_{st}", f"ep_{st}"]]
    f = answer("q290", "What does a home's natural gas bill come to in January, against its electricity bill in the same month?", "", spec, rows, [T4, T5, T6, T1, T8],
               f"January 2026. Gas: EIA's residential deliveries (MMcf, times 1,000 for Mcf) times the residential price (USD per Mcf), over the number of residential gas customers of {ny}, the newest year "
               "held, so a state whose gas customers grew since then is overstated a little. Electricity: EIA-861M's residential sales over accounts times the residential price (USD per MWh). "
               "The gas bill is that of a home with gas; the electricity bill of every home, those that heat with electricity among them. A state whose January gas price EIA withholds is left out.")
    g = A["q290"]["figures"]
    gb = {st: f[f"gv_{st}"] * 1000 * f[f"gp_{st}"] / f[f"gn_{st}"] for st in ok}
    eb = {st: f[f"es_{st}"] / f[f"ec_{st}"] * f[f"ep_{st}"] for st in ok}
    for st in ok:
        g[f"gas_bill_{st}"], g[f"el_bill_{st}"] = gb[st], eb[st]
    gm = [st for st in ok if st != "US" and gb[st] > eb[st]]
    rk = sorted([s_ for s_ in ok if s_ != "US"], key=lambda s_: -gb[s_])
    g.update({"states": len(ok) - 1, "gas_more": ",".join(gm), "n_gas_more": len(gm), "ranked_gas": rk[:5],
              "gas_homes_share_pct": f["gn_US"] / f["ec_US"] * 100, "gap_US": gb["US"] - eb["US"],
              "gap_by_state": {s_: gb[s_] - eb[s_] for s_ in ok if s_ != "US"}})
    A["q290"]["sentence"] = (f"In January 2026 an American home with gas paid about ${gb['US']:.0f} for it, and the average home ${eb['US']:.0f} for electricity. The gas bill was the larger in "
                             f"{len(gm)} of {len(ok) - 1} states" + (f" ({', '.join(gm[:12])}{', ...' if len(gm) > 12 else ''})" if gm else "") +
                             f"; the largest January gas bill: {rk[0]} ${gb[rk[0]]:.0f} (electricity ${eb[rk[0]]:.0f}), then {rk[1]} ${gb[rk[1]]:.0f}.")

    # ---------------- q291: years homes bought less electricity than the year before
    rows = []; spec = []
    yrs = [y for y in range(2001, 2026) if all(("US", "RES", m_) in SAL for m_ in mm12(y))]
    for y in yrs:
        for m_ in mm12(y):
            a_ = SAL[("US", "RES", m_)]; rows.append(row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s{y}", m_))
        spec.append(["sum", f"mwh_{y}", f"s{y}"])
    for y in yrs[1:]:
        spec.append(["pct", f"chg_{y}", f"mwh_{y}", f"mwh_{y - 1}"])
    for m_ in [f"2025-{mm:02d}" for mm in range(1, lme + 1)] + mm26:
        a_ = SAL[("US", "RES", m_)]; rows.append(row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, "s26p" if m_[:4] == "2026" else "s25p", m_))
    spec += [["sum", "mwh_2026p", "s26p"], ["sum", "mwh_2025p", "s25p"], ["pct", "chg_2026p", "mwh_2026p", "mwh_2025p"], ["pct", "chg_all", f"mwh_{yrs[-1]}", f"mwh_{yrs[0]}"]]
    f = answer("q291", "In how many years since 2001 did American homes buy less electricity than the year before?", "", spec, rows, [T1],
               f"EIA-861M, US residential retail sales, MWh, each year {yrs[0]} to {yrs[-1]} whole, and January to {MON[lme - 1]} 2026 against the same months of 2025. "
               "Homes' use follows the weather (a mild summer or winter means less) and the number of homes; rooftop panels lower what homes buy without lowering what they use.")
    g = A["q291"]["figures"]
    fell = [y for y in yrs[1:] if f[f"chg_{y}"] < 0]
    big = min(fell, key=lambda y: f[f"chg_{y}"]) if fell else None
    g.update({"years_fell": ",".join(map(str, fell)), "n_fell": len(fell), "n_years": len(yrs) - 1, "biggest_fall": big, "last_fell": max(fell) if fell else None})
    A["q291"]["sentence"] = (f"In {len(fell)} of {len(yrs) - 1} years: " + ", ".join(map(str, fell)) + (f". The largest fall, and the last, was {big} ({f[f'chg_{big}']:+.1f}%)." if big == max(fell) else
                                                    f". The largest fall was {big} ({f[f'chg_{big}']:+.1f}%), the last {max(fell)} ({f[f'chg_{max(fell)}']:+.1f}%).") + f" In {yrs[-1]} homes bought {f[f'mwh_{yrs[-1]}'] / 1e6:,.0f} million MWh, "
                             f"{f['chg_all']:+.0f}% on {yrs[0]}; January to {MON[lme - 1]} 2026: {f['chg_2026p']:+.1f}% on 2025.")

    # ================= BK. Fuels
    # ---------------- q292: the oil companies' crude against the emergency reserve
    T20 = "eia_petroleum_stocks_weekly"
    ps = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    EC, ES, ET_ = "eia:WCESTUS1", "eia:WCSSTUS1", "eia:WCRSTUS1"
    pw = ps[ps.entity.isin([EC, ES, ET_])].drop_duplicates(["entity", "ts_utc"]).pivot(index="ts_utc", columns="entity", values="value").dropna().sort_index()
    lw = pw.index[-1]
    over = pw[pw[ES] > pw[EC]]
    lastover = over.index[-1] if len(over) else None
    rows = []
    for ts in pw.index:
        rows += [row(T20, EC, "stocks", ts, pw.loc[ts, EC], "com", ts[:10]), row(T20, ES, "stocks", ts, pw.loc[ts, ES], "spr", ts[:10]), row(T20, ET_, "stocks", ts, pw.loc[ts, ET_], "tot", ts[:10])]
    rows += [row(T20, EC, "stocks", lw, pw.loc[lw, EC], "com_last", lw[:10]), row(T20, ES, "stocks", lw, pw.loc[lw, ES], "spr_last", lw[:10]), row(T20, ET_, "stocks", lw, pw.loc[lw, ET_], "tot_last", lw[:10])]
    if lastover:
        rows += [row(T20, EC, "stocks", lastover, pw.loc[lastover, EC], "com_over", lastover[:10]), row(T20, ES, "stocks", lastover, pw.loc[lastover, ES], "spr_over", lastover[:10])]
    spec = [["val", "com_last", "com_last"], ["val", "spr_last", "spr_last"], ["val", "tot_last", "tot_last"], ["ratio", "com_over_spr", "com_last", "spr_last"], ["max", "spr_max", "spr"], ["max", "com_max", "com"], ["count", "weeks", "com"]]
    if lastover:
        spec += [["val", "com_at_lastover", "com_over"], ["val", "spr_at_lastover", "spr_over"]]
    f = answer("q292", "Do the oil companies' tanks hold more crude oil than the government's emergency reserve?", "", spec, rows, [T20],
               f"EIA's weekly ending stocks of crude oil, US, thousand barrels: commercial (WCESTUS1: refineries, tank farms, pipelines and leases, not counting the reserve), the Strategic Petroleum Reserve "
               f"(WCSSTUS1) and the total (WCRSTUS1), each week from {pw.index[0][:10]} to {lw[:10]}. Commercial stocks are working stock, much of it needed to keep pipes and tanks running; "
               "the reserve is held for emergencies.")
    g = A["q292"]["figures"]
    g.update({"sum_check": float(pw.loc[lw, EC] + pw.loc[lw, ES] - pw.loc[lw, ET_]), "last_week": lw[:10], "last_week_spr_above": lastover[:10] if lastover else None,
              "weeks_spr_above": int(len(over)), "first_week": pw.index[0][:10],
              "spr_max_week": pw[ES].idxmax()[:10], "com_max_week": pw[EC].idxmax()[:10]})
    assert abs(g["sum_check"]) < 1.5, g["sum_check"]
    A["q292"]["sentence"] = (f"Yes: in the week to {lw[:10]} the oil companies held {f['com_last'] / 1e3:.0f} million barrels of crude and the emergency reserve {f['spr_last'] / 1e3:.0f} million, "
                             f"{f['com_over_spr']:.2f} times as much. " + (f"The reserve last held more in the week to {lastover[:10]} ({f['spr_at_lastover'] / 1e3:.0f} against {f['com_at_lastover'] / 1e3:.0f} million); "
                             f"it held more in {len(over):,} of the {f['weeks']:,.0f} weeks since {pw.index[0][:4]}." if lastover else "It never held more in the weeks held."))

    # ---------------- q293: the West Coast's gasoline against the Gulf Coast's
    T21 = "eia_regional_retail_fuel_prices"
    rp = read(T21, usecols=["entity", "variable", "ts_utc", "value"])
    RG = {"US": "eia:EMM_EPMR_PTE_NUS_DPG", "East Coast": "eia:EMM_EPMR_PTE_R10_DPG", "Midwest": "eia:EMM_EPMR_PTE_R20_DPG", "Gulf Coast": "eia:EMM_EPMR_PTE_R30_DPG",
          "Rocky Mountain": "eia:EMM_EPMR_PTE_R40_DPG", "West Coast": "eia:EMM_EPMR_PTE_R50_DPG", "California": "eia:EMM_EPMR_PTE_SCA_DPG", "West Coast without California": "eia:EMM_EPMR_PTE_R5XCA_DPG"}
    rp = rp[rp.entity.isin(RG.values())].drop_duplicates(["entity", "ts_utc"])
    rows = []; spec = []
    for y in ("2025", "2026"):
        for k, e in RG.items():
            for r in rp[(rp.entity == e) & rp.ts_utc.str.startswith(y)].itertuples():
                rows.append(row(T21, e, "retail_price", r.ts_utc, r.value, f"{k}_{y}", r.ts_utc[:10]))
            spec.append(["mean", f"{k.replace(' ', '_')}_{y}", f"{k}_{y}"])
        spec += [["diff", f"gap_{y}", f"West_Coast_{y}", f"Gulf_Coast_{y}"], ["pct", f"gap_pct_{y}", f"West_Coast_{y}", f"Gulf_Coast_{y}"]]
    f = answer("q293", "How much more does a gallon of regular gasoline cost on the West Coast than on the Gulf Coast?", "", spec, rows, [T21],
               "EIA's weekly retail price of regular gasoline, all formulations, by region (PADD: East Coast 1, Midwest 2, Gulf Coast 3, Rocky Mountain 4, West Coast 5, which includes Alaska, Hawaii, "
               "Arizona and Nevada), USD a gallon, taxes included, the average of the weeks of 2025 and of 2026 to the last week held. Not adjusted for inflation. q89 and q106 asked this before; "
               "it is answered again with this year's weeks.")
    g = A["q293"]["figures"]
    nw = int(rp[(rp.entity == RG["West Coast"]) & rp.ts_utc.str.startswith("2026")].shape[0]); lastw = rp[rp.entity == RG["West Coast"]].ts_utc.max()[:10]
    g.update({"weeks_2026": nw, "last_week": lastw})
    A["q293"]["sentence"] = (f"${f['gap_2026']:.2f} a gallon in 2026 to {lastw} ({f['gap_pct_2026']:+.0f}%): the West Coast ${f['West_Coast_2026']:.2f}, the Gulf Coast ${f['Gulf_Coast_2026']:.2f}; "
                             f"California ${f['California_2026']:.2f}, the West Coast without it ${f['West_Coast_without_California_2026']:.2f}, the US ${f['US_2026']:.2f}. In 2025 the gap was ${f['gap_2025']:.2f}.")

    # ---------------- q294: the state that pumps the most natural gas
    T22 = "eia_gas_production_state_monthly"
    gq = read(T22, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    gq = gq[gq.variable == "marketed_production"].assign(a=lambda x: x.entity.str.split(":").str[1]).drop_duplicates(["a", "m"])
    lmq = max(int(m_[5:7]) for m_ in gq[(gq.a == "NUS") & (gq.m.str[:4] == "2026")].m)
    rows = []; spec = []
    areas = sorted(set(gq.a) - {"NUS"})
    msq = [f"2026-{mm:02d}" for mm in range(1, lmq + 1)]
    for a in areas + ["NUS"]:
        x = gq[(gq.a == a) & gq.m.isin(msq)]
        if len(x) != lmq:
            continue
        for r in x.itertuples():
            rows.append(row(T22, r.entity, "marketed_production", r.ts_utc, r.value, f"q_{a}", r.m))
        spec += [["sum", f"mmcf_{a}", f"q_{a}"]]
    for a in areas:
        if f"q_{a}" in set(x_["role"] for x_ in rows):
            spec.append(["ratio", f"sh_{a}", f"mmcf_{a}", "mmcf_NUS"])
    f = answer("q294", "Which state pumped the most natural gas in 2026, and how much of the country's?", "", spec, rows, [T22],
               f"EIA's marketed production of natural gas by state, MMcf, January to {MON[lmq - 1]} 2026 (the newest month held). Marketed production is what is sold or used after the gas returned "
               "to the field and the gas vented and flared are taken out. The federal waters of the Gulf of America are counted apart (R3FM), and EIA's 'other states' together (R98).")
    g = A["q294"]["figures"]
    have = [a for a in areas if f"sh_{a}" in f]
    rk = sorted(have, key=lambda a: -f[f"mmcf_{a}"])
    g.update({"ranked": [f"{a} {f['sh_' + a] * 100:.1f}%" for a in rk[:8]], "months": lmq})
    nmq = lambda a: a[1:] if a.startswith("S") else {"R3FM": "the federal Gulf", "R98": "other states"}.get(a, a)
    A["q294"]["sentence"] = (f"{nmq(rk[0])}: {f['mmcf_' + rk[0]] / 1e6:.2f} trillion cubic feet from January to {MON[lmq - 1]} 2026, {f['sh_' + rk[0]] * 100:.0f}% of the country's; then "
                             f"{nmq(rk[1])} ({f['sh_' + rk[1]] * 100:.0f}%) and {nmq(rk[2])} ({f['sh_' + rk[2]] * 100:.0f}%). Together the first two pumped {(f['sh_' + rk[0]] + f['sh_' + rk[1]]) * 100:.0f}%.")

    # ---------------- q295: the month the dams make the most
    T13 = "eia_state_generation_monthly"
    sg = read(T13, usecols=["entity", "variable", "ts_utc", "value"])
    sp13 = sg.entity.str.split(":", expand=True)
    sg = sg.assign(st=sp13[2], fu=sp13[3], m=sg.ts_utc.str[:7]).drop_duplicates(["st", "fu", "m"])
    hy = sg[(sg.st == "US") & (sg.fu == "HYC")].set_index("m")
    yrs5 = [y for y in range(2001, 2026) if all(m_ in hy.index for m_ in mm12(y))]
    rows = []; spec = []
    for mo in range(1, 13):
        for y in yrs5:
            r = hy.loc[f"{y}-{mo:02d}"]
            rows.append(row(T13, r.entity, "net_generation", r.ts_utc, r.value, f"m{mo:02d}", f"{y}-{mo:02d}"))
            if y == yrs5[-1]:
                rows.append(row(T13, r.entity, "net_generation", r.ts_utc, r.value, f"l{mo:02d}", f"{y}-{mo:02d}"))
        spec += [["mean", f"avg_{mo:02d}", f"m{mo:02d}"], ["val", f"last_{mo:02d}", f"l{mo:02d}"]]
    f = answer("q295", "In which month of the year do the country's dams make the most electricity?", "", spec, rows, [T13],
               f"EIA-923, US conventional hydroelectric net generation (pumped storage not counted), MWh, each month of {yrs5[0]} to {yrs5[-1]}; a month's figure is the average of that month over the years. "
               "Months differ in length (February has 28 or 29 days), which is part of why February is low; the a-day figure is given beside.")
    g = A["q295"]["figures"]
    dpm = {mo: (28.25 if mo == 2 else DIM[mo]) for mo in range(1, 13)}
    perday = {mo: f[f"avg_{mo:02d}"] / dpm[mo] for mo in range(1, 13)}
    hi = max(range(1, 13), key=lambda mo: f[f"avg_{mo:02d}"]); lo = min(range(1, 13), key=lambda mo: f[f"avg_{mo:02d}"])
    hid = max(perday, key=perday.get); lod = min(perday, key=perday.get)
    hil = max(range(1, 13), key=lambda mo: f[f"last_{mo:02d}"])
    g.update({"month_most": MON[hi - 1], "month_least": MON[lo - 1], "month_most_a_day": MON[hid - 1], "month_least_a_day": MON[lod - 1], "ratio_day": perday[hid] / perday[lod],
              "years": f"{yrs5[0]}-{yrs5[-1]}", "most_last_year": MON[hil - 1]})
    A["q295"]["sentence"] = (f"{MON[hi - 1]}: from {yrs5[0]} to {yrs5[-1]} the dams made {f[f'avg_{hi:02d}'] / 1e6:.1f} million MWh in an average {MON[hi - 1]}, against {f[f'avg_{lo:02d}'] / 1e6:.1f} million in "
                             f"{MON[lo - 1]}, the least. A day, the best month ({MON[hid - 1]}) gave {perday[hid] / perday[lod]:.2f} times the worst ({MON[lod - 1]}). In {yrs5[-1]} the most was in {MON[hil - 1]}.")

    # ================= BL. The grid, and the first days of the year
    # ---------------- q296: Texas's share of the country's electricity
    rows = []; spec = []
    sga = sg[sg.fu == "ALL"]
    G = {(r.st, r.m): r for r in sga.itertuples()}
    for y, ms in (("2025", mm12(2025)), ("2026", [m_ for m_ in mm26 if ("US", m_) in G])):
        for st in STATES + ["US"]:
            if all((st, m_) in G for m_ in ms):
                for m_ in ms:
                    r = G[(st, m_)]; rows.append(row(T13, r.entity, "net_generation", r.ts_utc, r.value, f"g{y}_{st}", m_))
                spec.append(["sum", f"g{y}_{st}", f"g{y}_{st}"])
        for st in STATES:
            if f"g{y}_{st}" in [s[1] for s in spec]:
                spec.append(["ratio", f"sh{y}_{st}", f"g{y}_{st}", f"g{y}_US"])
    for r in cp[cp.y == py].itertuples():
        rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"pop_{r.st}", r.entity[14:]))
        rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, "pop_US", r.entity[14:]))
    spec += [["sum", "pop_TX", "pop_TX"], ["sum", "pop_CA", "pop_CA"], ["sum", "pop_US", "pop_US"], ["ratio", "popsh_TX", "pop_TX", "pop_US"], ["ratio", "popsh_CA", "pop_CA", "pop_US"]]
    m26h = [m_ for m_ in mm26 if ("US", m_) in G]
    f = answer("q296", "What share of all the country's electricity is made in Texas?", "", spec, rows, [T13, T2],
               f"EIA-923, net generation by state, all sources, utility-scale plants, MWh, 2025 whole and January to {MON[int(m26h[-1][5:7]) - 1]} 2026; against each state's share of the population "
               f"(the Census Bureau's estimate of 1 July {py}). Electricity made in a state, not what it uses: a state can sell power to its neighbours or buy from them.")
    g = A["q296"]["figures"]
    rk = sorted([s_ for s_ in STATES if f"sh2025_{s_}" in f], key=lambda s_: -f[f"sh2025_{s_}"])
    g.update({"ranked_2025": [f"{s_} {f['sh2025_' + s_] * 100:.1f}%" for s_ in rk[:6]], "rank_CA": rk.index("CA") + 1})
    A["q296"]["sentence"] = (f"{f['sh2025_TX'] * 100:.1f}% in 2025 ({f['g2025_TX'] / 1e6:.0f} million of the country's {f['g2025_US'] / 1e6:,.0f} million MWh), with {f['popsh_TX'] * 100:.1f}% of its people; "
                             f"{f['sh2026_TX'] * 100:.1f}% from January to {MON[int(m26h[-1][5:7]) - 1]} 2026. Next: {rk[1]} ({f['sh2025_' + rk[1]] * 100:.1f}%) and {rk[2]} ({f['sh2025_' + rk[2]] * 100:.1f}%). "
                             f"California, with {f['popsh_CA'] * 100:.1f}% of Americans, made {f['sh2025_CA'] * 100:.1f}% (rank {g['rank_CA']}).")

    # ---------------- q297: states where a business pays more for a kilowatt-hour than a home
    rows = []; spec = []; okk = []
    for st in STATES + ["US"]:
        if not all((st, sec, m_) in SAL and (st, sec, m_) in PRI for sec in ("RES", "COM") for m_ in mm12(2025)):
            continue
        okk.append(st)
        for sec in ("RES", "COM"):
            for m_ in mm12(2025):
                a_, p0 = SAL[(st, sec, m_)], PRI[(st, sec, m_)]
                rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s_{sec}_{st}", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p_{sec}_{st}", m_)]
    for sec in ("RES", "COM"):
        for m_ in mm12(2025):
            c = CUS[("US", sec, m_)]; rows.append(row(T1, c.entity, "customers", c.ts_utc, c.value, f"c_{sec}_US", m_))
        spec += [["sum", f"mwh_{sec}_US", f"s_{sec}_US"], ["mean", f"accts_{sec}_US", f"c_{sec}_US"], ["ratio", f"mwh_acct_{sec}_US", f"mwh_{sec}_US", f"accts_{sec}_US"]]
    spec.append(["ratio", "use_com_over_res", "mwh_acct_COM_US", "mwh_acct_RES_US"])
    f = answer("q297", "In how many states does a business pay more for a kilowatt-hour than a home?", "", spec, rows, [T1, T8],
               "EIA-861M, 2025, each state's residential and commercial price: the months' prices weighted by the months' sales, cents per kWh. Commercial is shops, offices, schools, hospitals and the like "
               "(data centers among them); factories are industrial and not counted here. An average over all of each kind, not one bill: revenue over kWh, so fixed and demand charges are inside it. "
               "Beside it, the MWh a year of an average home's account and of an average business's (the year's sales over the average month's accounts).")
    g = A["q297"]["figures"]
    pc = {}
    for st in okk:
        for sec in ("RES", "COM"):
            pc[(st, sec)] = wavg([(SAL[(st, sec, m_)].value, PRI[(st, sec, m_)].value) for m_ in mm12(2025)]) / 10
            g[f"cents_{sec}_{st}"] = pc[(st, sec)]
    more = [st for st in okk if st != "US" and pc[(st, "COM")] > pc[(st, "RES")]]
    gap = sorted([st for st in okk if st != "US"], key=lambda s_: pc[(s_, "COM")] - pc[(s_, "RES")])
    g.update({"states_com_more": ",".join(more), "n_com_more": len(more), "n_states": len(okk) - 1})
    A["q297"]["sentence"] = ((f"In {len(more)} of {len(okk) - 1}" if more else f"In none of {len(okk) - 1}") + (f" ({', '.join(more)})" if more else "") +
                             f" in 2025. Across the country a business paid {pc[('US', 'COM')]:.1f} cents a kWh and a home {pc[('US', 'RES')]:.1f}. The widest gap the other way: {gap[0]}, "
                             f"business {pc[(gap[0], 'COM')]:.1f} against home {pc[(gap[0], 'RES')]:.1f}.")

    # ---------------- q298: a year of a home's electricity in CO2, by state
    T23 = "eia_power_co2_state_annual"
    co = read(T23, usecols=["entity", "variable", "ts_utc", "value"])
    co = co[(co.variable == "co2_rate") & co.entity.str.endswith(":ALL")].assign(y=lambda x: x.ts_utc.str[:4], st=lambda x: x.entity.str.split(":").str[1])
    cy = co.y.max()
    CO = {r.st: r for r in co[co.y == cy].itertuples()}
    rows = []; spec = []; ok8 = []
    for st in STATES + ["US"]:
        if st not in CO or not all((st, "RES", m_) in SAL and (st, "RES", m_) in CUS for m_ in mm12(int(cy))):
            continue
        ok8.append(st)
        r = CO[st]; rows.append(row(T23, r.entity, "co2_rate", r.ts_utc, r.value, f"rate_{st}", cy))
        for m_ in mm12(int(cy)):
            a_, c_ = SAL[(st, "RES", m_)], CUS[(st, "RES", m_)]
            rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s_{st}", m_), row(T1, c_.entity, "customers", c_.ts_utc, c_.value, f"c_{st}", m_)]
        spec += [["val", f"rate_{st}", f"rate_{st}"], ["sum", f"mwh_{st}", f"s_{st}"], ["mean", f"homes_{st}", f"c_{st}"], ["ratio", f"mwh_home_{st}", f"mwh_{st}", f"homes_{st}"]]
    f = answer("q298", "How many tons of CO2 does an average home's electricity put out in a year, in the cleanest and dirtiest states?", "", spec, rows, [T23, T1],
               f"{cy}, the newest year of EIA's state electricity profiles: each state's power plants' CO2 for each MWh they made (kg per MWh), times the average home's use that year (EIA-861M residential "
               "sales over the average number of accounts). The rate is of the plants in the state: a state that buys much of its power from its neighbours (Vermont, Maryland, Delaware) is described "
               "by its own plants, not the power it buys. Losses on the wires are not added. Metric tons.")
    g = A["q298"]["figures"]
    tn = {st: f[f"rate_{st}"] * f[f"mwh_home_{st}"] / 1000 for st in ok8}
    for st in ok8:
        g[f"t_home_{st}"] = tn[st]
    rk = sorted([s_ for s_ in ok8 if s_ != "US"], key=lambda s_: tn[s_])
    g.update({"ranked_low": rk[:5], "ranked_high": rk[::-1][:5], "states": len(rk), "year": cy})
    A["q298"]["sentence"] = (f"In {cy} the average American home's electricity came with {tn['US']:.1f} metric tons of CO2 ({f['mwh_home_US']:.1f} MWh at {f['rate_US']:.0f} kg a MWh). Least: "
                             + ", ".join(f"{s_} {tn[s_]:.1f}" for s_ in rk[:3]) + "; most: " + ", ".join(f"{s_} {tn[s_]:.1f}" for s_ in rk[::-1][:3]) +
                             f" tons. Each MWh of the state's plants: {f['rate_' + rk[0]]:.0f} kg of CO2 in {rk[0]}, {f['rate_' + rk[::-1][0]]:.0f} in {rk[::-1][0]}; the homes differ in use too "
                             f"({f['mwh_home_' + rk[0]]:.1f} and {f['mwh_home_' + rk[::-1][0]]:.1f} MWh a year).")

    # ---------------- q299 and q300: the lower 48's days
    T10 = "eia930_daily_demand"
    dd = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    du = dd[(dd.entity == "eia930:US48") & (dd.variable == "demand_mwh")].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d").sort_index()
    last_d = du.index[-1]
    rows = []; spec = []
    for y in range(2019, 2027):
        x = du[du.index.str.startswith(str(y))]
        for d_, r in x.iterrows():
            rows.append(row(T10, "eia930:US48", "demand_mwh", r.ts_utc, r.value, f"d{y}", d_))
        spec += [["max", f"max_{y}", f"d{y}"], ["argmax", f"day_{y}", f"d{y}"], ["count", f"days_{y}", f"d{y}"]]
    f = answer("q299", "Was the busiest day of 2026 on the lower 48's grid busier than any day before it?", "", spec, rows, [T10],
               f"EIA-930 daily demand of the lower 48 states (EIA's US48 total, Eastern-time days), MWh, every day from 2019-01-01 (the first held) to {last_d}. 'Ever' here is since 2019; "
               "EIA-930 itself begins in July 2015. A day's total, not its busiest hour.")
    g = A["q299"]["figures"]
    yrs9 = list(range(2019, 2027))
    best = max(yrs9, key=lambda y: f[f"max_{y}"])
    prev = max(f[f"max_{y}"] for y in yrs9 if y < 2026)
    g.update({"record_year": best, "prev_record": prev, "beat_pct": (f["max_2026"] / prev - 1) * 100, "last_day": last_d,
              "years_new_record": ",".join(str(y) for y in yrs9[1:] if f[f"max_{y}"] > max(f[f"max_{z}"] for z in yrs9 if z < y))})
    dfmt = lambda d_: str(d_)[:10]
    A["q299"]["sentence"] = ((f"Yes: {dfmt(f['day_2026'])} used {f['max_2026'] / 1e6:.2f} million MWh, {g['beat_pct']:+.1f}% on the busiest day before it" if best == 2026 else
                              f"No: 2026's busiest day, {dfmt(f['day_2026'])}, used {f['max_2026'] / 1e6:.2f} million MWh, {g['beat_pct']:+.1f}% on the record") +
                             f" ({dfmt(f['day_' + str(max((y for y in yrs9 if y < 2026), key=lambda y: f[f'max_{y}']))])}, {prev / 1e6:.2f} million). After 2019, the first year held, a new record was set in " +
                             ", ".join(g["years_new_record"].split(",")) + f" (days held to {last_d}).")

    # q300: the first working day after New Year's Day
    rows = []; spec = []; info = {}
    for y in range(2019, 2027):
        nyd = f"{y}-01-01"
        d1 = pd.Timestamp(f"{y}-01-02")
        while d1.dayofweek >= 5:
            d1 += pd.Timedelta(days=1)
        mlk = [d_ for d_ in pd.date_range(f"{y}-01-01", f"{y}-01-31") if d_.dayofweek == 0][2]
        ordin = [d_.strftime("%Y-%m-%d") for d_ in pd.date_range(f"{y}-01-08", f"{y}-01-31") if d_.dayofweek < 5 and d_ != mlk]
        need = [nyd, d1.strftime("%Y-%m-%d")] + ordin
        if not all(d_ in du.index for d_ in need):
            continue
        info[y] = {"first_work": d1.strftime("%Y-%m-%d"), "weekday": d1.day_name(), "nyd_weekday": pd.Timestamp(nyd).day_name()}
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[nyd].ts_utc, du.loc[nyd].value, f"nyd{y}", nyd))
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[info[y]["first_work"]].ts_utc, du.loc[info[y]["first_work"]].value, f"fw{y}", info[y]["first_work"]))
        for d_ in ordin:
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, f"ow{y}", d_))
        spec += [["val", f"nyd_{y}", f"nyd{y}"], ["val", f"fw_{y}", f"fw{y}"], ["mean", f"ow_{y}", f"ow{y}"], ["pct", f"fw_vs_nyd_{y}", f"fw_{y}", f"nyd_{y}"], ["pct", f"fw_vs_ow_{y}", f"fw_{y}", f"ow_{y}"]]
    f = answer("q300", "How much more electricity does the country use on the first working day after New Year than on New Year's Day itself?", "", spec, rows, [T10],
               "EIA-930 daily demand of the lower 48 states (US48, Eastern-time days), MWh. The first working day is 2 January, or the Monday after if 2 January falls on a weekend; an ordinary January "
               "weekday is the average of the weekdays from 8 to 31 January, Martin Luther King Day left out. Each year 2019 to 2026. A cold snap on either day moves the comparison as much as work does.")
    g = A["q300"]["figures"]
    ys = sorted(info)
    for y in ys:
        g.update({f"first_work_{y}": info[y]["first_work"], f"first_work_weekday_{y}": info[y]["weekday"], f"nyd_weekday_{y}": info[y]["nyd_weekday"]})
    g["median_fw_vs_nyd"] = median([f[f"fw_vs_nyd_{y}"] for y in ys]); g["median_fw_vs_ow"] = median([f[f"fw_vs_ow_{y}"] for y in ys])
    ly0 = ys[-1]
    A["q300"]["sentence"] = (f"In {ly0} the lower 48 used {f[f'fw_{ly0}'] / 1e6:.2f} million MWh on {info[ly0]['first_work']} ({info[ly0]['weekday']}), {f[f'fw_vs_nyd_{ly0}']:+.1f}% on New Year's Day "
                             f"({f[f'nyd_{ly0}'] / 1e6:.2f} million) and {f[f'fw_vs_ow_{ly0}']:+.1f}% on an ordinary January weekday. From {ys[0]} to {ly0} the first working day ran a median "
                             f"{g['median_fw_vs_nyd']:+.1f}% above New Year's Day and {g['median_fw_vs_ow']:+.1f}% against an ordinary January weekday.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_q.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersQ.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
