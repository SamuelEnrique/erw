"""Chain 920, Part W, route 1: answer the twenty questions of questions_w.md (q401 to q420) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q401.csv to q420.csv,
their .py and .do files, and answersW.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_w.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(401, 421)]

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


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SITE = {"917": "Flaming Gorge", "913": "Blue Mesa", "914": "Morrow Point", "915": "Crystal"}


def main():
    import pandas as pd

    def day(d):
        return f"{int(d[8:10])} {MON[int(d[5:7]) - 1]} {d[:4]}"

    # ================= DF. Water, ice and the dark
    # ---------------- q401: the reservoirs above Lake Powell
    T1 = "usbr_crsp_reservoirs_daily"
    rv = read(T1, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rv = rv[rv.variable == "storage"].assign(d=lambda x: x.ts_utc.str[:10], s=lambda x: x.entity.str.split(":").str[1])
    rows = []; spec = []
    for s_, x in rv.groupby("s"):
        nd = x.d.max(); yb = f"{int(nd[:4]) - 1}{nd[4:]}"
        a_ = x[x.d == nd].iloc[0]; b_ = x[x.d == yb].iloc[0]; m_ = x.loc[x.value.idxmax()]
        rows += [row(T1, a_.entity, "storage", a_.ts_utc, a_.value, f"n{s_}", f"{a_.node}, {nd}"),
                 row(T1, b_.entity, "storage", b_.ts_utc, b_.value, f"y{s_}", f"{b_.node}, {yb}"),
                 row(T1, m_.entity, "storage", m_.ts_utc, m_.value, f"m{s_}", f"{m_.node}, {m_.d}: the most of every day held")]
        spec += [["val", f"af_{s_}_newest", f"n{s_}"], ["val", f"af_{s_}_year_before", f"y{s_}"], ["val", f"af_{s_}_max", f"m{s_}"],
                 ["pct", f"change_{s_}", f"af_{s_}_newest", f"af_{s_}_year_before"], ["share", f"of_max_{s_}", f"af_{s_}_newest", f"af_{s_}_max"]]
    nd_all = rv.d.max()
    # extended after round Y23 for the kept Blue Mesa line: 22 October of every year held, and the year's releases
    bm = rv[rv.s == "913"]; md = bm.d.max()[5:]; ny_ = int(bm.d.max()[:4])
    bd = bm[bm.d.str[5:] == md]
    for r in bd.itertuples():
        rows.append(row(T1, r.entity, "storage", r.ts_utc, r.value, f"bm{r.d[:4]}", f"{r.node}, {r.d}"))
        rows.append(row(T1, r.entity, "storage", r.ts_utc, r.value, "bmall", f"{r.node}, {r.d}"))
        spec += [["val", f"bm_{r.d[:4]}", f"bm{r.d[:4]}"]]
    spec += [["count", "bm_years", "bmall"], ["min", "bm_least", "bmall"], ["argmin", "bm_least_label", "bmall"]]
    rl = read(T1, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rl = rl[(rl.entity == "usbr_hydrodata:913") & (rl.variable == "total_release")]
    rl = rl.assign(ye=[int(t[:4]) if t[5:10] <= md else int(t[:4]) + 1 for t in rl.ts_utc])
    for r in rl[rl.ye.isin([ny_, ny_ - 1])].itertuples():
        rows.append(row(T1, r.entity, "total_release", r.ts_utc, r.value, f"rel{r.ye}", f"{r.node}, a day of the year to 22 October {r.ye} (ft3/s)"))
    spec += [["mean", f"bm_release_mean_{ny_}", f"rel{ny_}"], ["count", f"bm_release_days_{ny_}", f"rel{ny_}"], ["mean", f"bm_release_mean_{ny_ - 1}", f"rel{ny_ - 1}"],
             ["count", f"bm_release_days_{ny_ - 1}", f"rel{ny_ - 1}"]]
    f = answer("q401", "How full is Lake Powell going into this winter, against a year ago and against its fullest?", "", spec, rows, [T1],
               f"Bureau of Reclamation, the Upper Colorado region's hydrodata: storage (acre-feet) in the four Colorado River Storage Project reservoirs above Lake Powell, the newest day held "
               f"({nd_all}) against the same day a year before and against the most of every day held. Refused in part: Lake Powell itself (and Lake Mead) is not in the table, so its "
               "level is not answered. Reclamation calls its data provisional. Extended after round Y23: Blue Mesa's storage on 22 October of every year held, and its total release "
               "(cubic feet a second), the mean a day over the year to 22 October 2026 and the year before.")
    g = A["q401"]["figures"]
    by = {int(r.d[:4]): r.value for r in bd.itertuples()}
    g["bm_first_year"] = min(by); g["bm_least_year"] = min(by, key=by.get); g["bm_years_more_than_newest"] = sum(1 for v in by.values() if v > f["af_913_newest"])
    A["q401"]["sentence"] = (f"Lake Powell is not held; the reservoirs above it are. On {day(nd_all)} Flaming Gorge held {f['af_917_newest'] / 1e6:.2f} million acre-feet, {f['change_917']:+.0f}% on a year before "
                             f"and {f['of_max_917']:.0f}% of the most it has held; Blue Mesa {f['af_913_newest'] / 1e3:,.0f} thousand acre-feet, {f['change_913']:+.0f}% on a year before.")

    # ---------------- q402: Alaska in the dark
    T2 = "aedg_alaska_generation_monthly"
    ak = read(T2, usecols=["entity", "variable", "ts_utc", "value", "node"])
    ny = ak.ts_utc.str[:4].max()
    ak = ak[ak.ts_utc.str[:7].isin([f"{ny}-06", f"{ny}-12"])].assign(fu=lambda x: x.entity.str.split(":").str[3], mm=lambda x: x.ts_utc.str[5:7])
    rows = []; spec = []
    OIL = ("distillate_oil", "waste_oil", "jet_fuel")
    for r in ak.itertuples():
        k = "oil" if r.fu in OIL else r.fu
        rows.append(row(T2, r.entity, "generation", r.ts_utc, r.value, f"all{r.mm}", f"{r.node}; {r.fu}"))
        rows.append(row(T2, r.entity, "generation", r.ts_utc, r.value, f"{k}{r.mm}", f"{r.node}; {r.fu}"))
    for mm in ("06", "12"):
        spec += [["sum", f"mwh_total_{mm}", f"all{mm}"]]
        for k in ("natural_gas", "hydro", "oil", "coal", "wind"):
            spec += [["sum", f"mwh_{k}_{mm}", f"{k}{mm}"], ["share", f"share_{k}_{mm}", f"mwh_{k}_{mm}", f"mwh_total_{mm}"]]
    spec += [["pct", "december_over_june", "mwh_total_12", "mwh_total_06"]]
    f = answer("q402", "How does Alaska make its electricity in the darkest month of the year, against midsummer?", "", spec, rows, [T2],
               f"Alaska Energy Data Gateway (University of Alaska Fairbanks), generation a month by service area and fuel, December against June {ny} (the newest year held); oil is "
               "distillate, waste oil and jet fuel together. Not all of Alaska: the gateway's total is below EIA's (5.12 against 6.6 TWh in 2021), so the shares are of what it holds.")
    A["q402"]["sentence"] = (f"Mostly on natural gas and water, not oil: in December {ny}, the newest year held, gas made {f['share_natural_gas_12']:.0f}% of the electricity the gateway counts, hydro "
                             f"{f['share_hydro_12']:.0f}%, oil {f['share_oil_12']:.0f}%, coal {f['share_coal_12']:.0f}% and wind {f['share_wind_12']:.0f}%. December used {f['december_over_june']:.0f}% more than June, "
                             f"when gas made {f['share_natural_gas_06']:.0f}% and hydro {f['share_hydro_06']:.0f}%.")

    # ---------------- q403: Iceland
    T3 = "hagstofa_iceland_power_annual"
    ic = read(T3, usecols=["entity", "variable", "ts_utc", "value", "node"])
    ic = ic[ic.variable == "generation"].sort_values("ts_utc")
    rows = [row(T3, r.entity, "generation", r.ts_utc, r.value, f"g{r.ts_utc[:4]}", r.ts_utc[:4]) for r in ic.itertuples()]
    y0, y1 = ic.ts_utc.iloc[0][:4], ic.ts_utc.iloc[-1][:4]
    spec = [["val", "gen_first", f"g{y0}"], ["val", "gen_newest", f"g{y1}"], ["ratio", "gen_times", "gen_newest", "gen_first"], ["val", "gen_1990", "g1990"], ["val", "gen_2005", "g2005"]]
    f = answer("q403", "How much of Iceland's electricity goes to aluminium smelters and other heavy industry, against its homes?", "", spec, rows, [T3],
               f"Statistics Iceland, table IDN02101, generation in public power plants, {y0} to {y1} (the newest year held). Refused in part: the table gives generation only, not who "
               "uses it, so the smelters' share and the homes' are not answered.")
    A["q403"]["sentence"] = (f"Who uses it is not held. What is: Iceland's public power plants made {f['gen_newest'] / 1e6:.1f} TWh in {y1}, {f['gen_times']:.0f} times the {f['gen_first'] / 1e6:.1f} TWh of {y0}, "
                             f"and {f['gen_newest'] / f['gen_2005']:.1f} times 2005's.")

    # ---------------- q404: the rivers below the dams
    T4 = "usgs_streamflow_daily"
    sf = read(T4, usecols=["entity", "variable", "ts_utc", "value", "node"])
    sf = sf.assign(d=sf.ts_utc.str[:10], gg=sf.entity.str.split(":").str[1])
    sf = sf[(sf.d.str[5:] >= "10-01") & (sf.d.str[5:] <= "10-22")]
    rows = []; spec = []; ranks = {}; names = {}
    for gg, x in sf.groupby("gg"):
        cnt = x.groupby(x.d.str[:4]).size()
        full = sorted(y for y, c in cnt.items() if c == 22)
        if "2026" not in full:
            continue
        names[gg] = x.node.iloc[0]
        for r in x[x.d.str[:4].isin(full)].itertuples():
            rows.append(row(T4, r.entity, "discharge", r.ts_utc, r.value, f"q{gg}_{r.d[:4]}", r.node))
        for y in full:
            spec += [["mean", f"cfs_{gg}_{y}", f"q{gg}_{y}"]]
    f = answer("q404", "Are the rivers running higher or lower than usual this December?", "", spec, rows, [T4],
               "USGS daily mean discharge (cubic feet a second) at the gauges below large hydropower plants that hold every day of 1 to 22 October in 2026, the mean of those 22 days in "
               "each year held (2015 on) with all 22. Refused in part: December is not held (the newest day is 22 October 2026), so this December is not answered; these rivers are "
               "below dams, and their flow is the dams' release.")
    g = A["q404"]["figures"]
    for gg in names:
        yrs = sorted(k.split("_")[2] for k in f if k.startswith(f"cfs_{gg}_"))
        v = {y: f[f"cfs_{gg}_{y}"] for y in yrs}
        g[f"cfs_{gg}_2026"] = v["2026"]; g[f"rank_low_{gg}"] = 1 + sum(1 for y in yrs if v[y] < v["2026"]); g[f"years_{gg}"] = len(yrs)
        ranks[gg] = (g[f"rank_low_{gg}"], len(yrs))
    low = [names[gg] for gg in names if ranks[gg][0] == 1]
    A["q404"]["sentence"] = (f"December is not held; October is: from 1 to 22 October 2026, {len(low)} of the {len(names)} rivers held ran at their lowest for those days since 2015 ({'; '.join(low)}). "
                             + "; ".join(f"{names[gg]}: {ranks[gg][0]} of {ranks[gg][1]} from the lowest" for gg in names if ranks[gg][0] != 1) + ". The flow below a dam is the dam's release.")

    # ================= DG. Fuel and money
    # ---------------- q405: coal at the mine and at the plant
    T5, T6 = "eia_coal_prices_annual", "eia_coal_delivered_price_annual"
    cm = read(T5, usecols=["entity", "variable", "ts_utc", "value", "node"])
    cd = read(T6, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rows = []; spec = []
    for y in ("2015", "2024"):
        x = cm[(cm.entity == "eia_coal_price:US:TOT") & cm.ts_utc.str.startswith(y)].iloc[0]
        rows.append(row(T5, x.entity, "price", x.ts_utc, x.value, f"mine{y}", x.node)); spec += [["val", f"mine_{y}", f"mine{y}"]]
    for y in ("2015", "2024", "2025"):
        x = cd[(cd.entity == "eia_coal_delivered:US:98") & cd.ts_utc.str.startswith(y)].iloc[0]
        rows.append(row(T6, x.entity, "price", x.ts_utc, x.value, f"pw{y}", x.node)); spec += [["val", f"power_{y}", f"pw{y}"]]
    for y in ("2024",):
        for sec in ("9", "10", "8"):
            x = cd[(cd.entity == f"eia_coal_delivered:US:{sec}") & cd.ts_utc.str.startswith(y)].iloc[0]
            rows.append(row(T6, x.entity, "price", x.ts_utc, x.value, f"s{sec}", x.node)); spec += [["val", f"delivered_{sec}_{y}", f"s{sec}"]]
    spec += [["pct", "power_vs_mine_2024", "power_2024", "mine_2024"]]
    f = answer("q405", "What does a ton of coal cost at the mine, against what the power plant pays for it delivered?", "", spec, rows, [T5, T6],
               "EIA: the average sales price of coal at US mines, all market types (dollars a short ton), against the average delivered price to the electric power sector, 2015 and 2024 "
               "(2024 the newest year both hold; delivered 2025 too). The two are averages over different coal: the mines' average takes in coking coal sold to steel, dear, and the plants "
               "buy much cheap western coal. Refused in part: the cost of carrying a given ton from its mine to its plant is not held, so the markup is not answered.")
    A["q405"]["sentence"] = (f"Not what one would guess: in 2024 the average ton sold at a US mine fetched ${f['mine_2024']:.2f}, and the average ton delivered to a power plant cost ${f['power_2024']:.2f}, "
                             f"{abs(f['power_vs_mine_2024']):.0f}% less. The two are averages of different coal: the mines' takes in coal sold for steel, and coke plants paid ${f['delivered_9_2024']:.2f} a ton delivered. In 2015, mine ${f['mine_2015']:.2f}, plant ${f['power_2015']:.2f}.")

    # ---------------- q406: LNG export plants
    T7 = "eia_lng_liquefaction_projects"
    lg = read(T7, usecols=["entity_id", "name", "status", "status_date", "x_baseload_bcfd", "x_peak_bcfd", "x_sheet"])
    lg = lg.assign(st=lg.status.fillna("commissioning").replace("", "commissioning"))
    rows = []
    for r in lg.itertuples():
        b_ = float(r.x_baseload_bcfd) if r.x_baseload_bcfd == r.x_baseload_bcfd else 0.0
        rows.append(row(T7, r.entity_id, "baseload_bcfd", r.status_date if r.status_date == r.status_date else "", b_, r.st, r.name))
    spec = []
    for st in ("operating", "commissioning", "under_construction", "planned"):
        spec += [["sum", f"bcfd_{st}", st], ["count", f"n_{st}", st]]
    spec += [["share", "construction_over_operating", "bcfd_under_construction", "bcfd_operating"]]
    f = answer("q406", "How much more liquefied natural gas could America ship abroad once the export plants now being built are finished?", "", spec, rows, [T7],
               "EIA, U.S. Liquefaction Capacity (2026 third quarter): baseload capacity (billion cubic feet a day) of the export trains in operation, commissioning and under construction, "
               "and of the large approved projects not yet building, each train once. Capacity is what the plants can make, not what they ship.")
    A["q406"]["sentence"] = (f"About twice as much: the {f['n_operating']:.0f} trains in operation can make {f['bcfd_operating']:.1f} billion cubic feet a day; {f['n_commissioning']:.0f} more are starting up "
                             f"({f['bcfd_commissioning']:.1f}) and {f['n_under_construction']:.0f} are being built ({f['bcfd_under_construction']:.1f}, {f['construction_over_operating']:.0f}% of what runs now). "
                             f"Approved and not yet building: {f['bcfd_planned']:.1f}.")

    # ---------------- q407: oil by train
    T8 = "eia_padd_rail_barge_movements_monthly"
    rl = read(T8, usecols=["entity", "variable", "ts_utc", "value", "node"])
    rl = rl[(rl.variable == "rail_receipts") & rl.node.str.contains("of Crude Oil", regex=False)]
    rows = [row(T8, r.entity, "rail_receipts", r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.node) for r in rl.itertuples()]
    yrs = sorted(set(rl.ts_utc.str[:4]))
    spec = [["sum", f"kbbl_{y}", f"y{y}"] for y in yrs]
    f = answer("q407", "How much oil still moves by train, against the years of the oil-train boom?", "", spec, rows, [T8],
               f"EIA, crude oil received by rail from another PADD (the five petroleum areas), every pair, thousand barrels, {yrs[0]} to {yrs[-1]} ({yrs[-1]} to {rl.ts_utc.max()[:7]}). "
               "Oil moved by rail within one PADD, and from Canada, is not in it.")
    g = A["q407"]["figures"]
    ky = {y: f[f"kbbl_{y}"] for y in yrs}
    full = [y for y in yrs if y != yrs[-1]]
    g.update({"kbbl_max": max(ky.values()), "max_year": max(ky, key=ky.get), "change_2014_2025": (ky["2025"] / ky["2014"] - 1) * 100})
    A["q407"]["sentence"] = (f"About a quarter as much: in 2025 {ky['2025'] / 1e3:.0f} million barrels of crude went by train from one part of the country to another, against {ky['2014'] / 1e3:.0f} million in 2014, "
                             f"the most of any year held ({g['change_2014_2025']:+.0f}%). In 2010, before the boom, {ky['2010'] / 1e3:.0f} million.")

    # ---------------- q408: a barrel at the well
    T9 = "eia_crude_first_purchase_prices"
    fp = read(T9, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for st, e in (("TX", "eia:F003048__3"), ("ND", "eia:F002038__3")):
        for y in ("2024", "2025", "2026"):
            for m in range(1, 10):
                x = fp[(fp.entity == e) & fp.ts_utc.str.startswith(f"{y}-{m:02d}")].iloc[0]
                rows.append(row(T9, x.entity, "first_purchase_price", x.ts_utc, x.value, f"{st}{y}", f"{st} {y}-{m:02d}"))
            spec += [["mean", f"usd_{st}_{y}_jan_sep", f"{st}{y}"]]
        spec += [["pct", f"change_{st}", f"usd_{st}_2026_jan_sep", f"usd_{st}_2025_jan_sep"]]
    f = answer("q408", "What does the owner of an oil well get for a barrel this year, against the years before?", "", spec, rows, [T9],
               "EIA, crude oil first purchase price (the price paid at the lease, before the oil is moved), Texas and North Dakota, dollars a barrel, the plain mean of January to "
               "September each year (September 2026 the newest month held), not adjusted for inflation. A royalty owner's share of it depends on the lease, which is not held.")
    A["q408"]["sentence"] = (f"More than last year: from January to September 2026 a barrel fetched ${f['usd_TX_2026_jan_sep']:.2f} on average at the lease in Texas, {f['change_TX']:+.0f}% on the same months of 2025 "
                             f"(${f['usd_TX_2025_jan_sep']:.2f}), and ${f['usd_ND_2026_jan_sep']:.2f} in North Dakota ({f['change_ND']:+.0f}%). In 2024's same months, Texas ${f['usd_TX_2024_jan_sep']:.2f}.")

    # ---------------- q409: biodiesel and renewable diesel
    T10 = "epa_rfs_fuel_annual"
    rf = read(T10, usecols=["entity", "variable", "ts_utc", "value", "x_fuel_category", "x_d_code_name"])
    rf = rf[(rf.variable == "batch_volume") & (rf.x_fuel_category.str.contains("Biodiesel") | rf.x_fuel_category.str.contains("Renewable Diesel"))]
    rows = []
    for r in rf.itertuples():
        k = "biodiesel" if "Biodiesel" in r.x_fuel_category else "renewable_diesel"
        rows.append(row(T10, r.entity, "batch_volume", r.ts_utc, r.value, f"{k}{r.ts_utc[:4]}", f"{r.x_fuel_category}; {r.x_d_code_name}"))
    spec = []
    for y in ("2015", "2020", "2025"):
        spec += [["sum", f"gal_biodiesel_{y}", f"biodiesel{y}"], ["sum", f"gal_renewable_diesel_{y}", f"renewable_diesel{y}"]]
    spec += [["ratio", "rd_times_2015_2025", "gal_renewable_diesel_2025", "gal_renewable_diesel_2015"], ["pct", "bd_change_2015_2025", "gal_biodiesel_2025", "gal_biodiesel_2015"]]
    f = answer("q409", "How much biodiesel and renewable diesel went into America's fuel in 2025, against ten years ago?", "", spec, rows, [T10],
               "EPA, Renewable Fuel Standard, the volume produced or imported under the standard (gallons), every D code and fuel category EPA names biodiesel or renewable diesel, "
               "2015 and 2025. What the standard counts, which is close to what was blended but not the same.")
    A["q409"]["sentence"] = (f"Twice as much, and mostly a different fuel: in 2025 {(f['gal_biodiesel_2025'] + f['gal_renewable_diesel_2025']) / 1e9:.1f} billion gallons, against {(f['gal_biodiesel_2015'] + f['gal_renewable_diesel_2015']) / 1e9:.1f} billion in 2015. "
                             f"Renewable diesel rose {f['rd_times_2015_2025']:.0f} times, to {f['gal_renewable_diesel_2025'] / 1e9:.1f} billion; biodiesel fell {abs(f['bd_change_2015_2025']):.0f}%, to {f['gal_biodiesel_2025'] / 1e9:.1f} billion.")

    # ================= DH. Plants and what comes out of them
    # ---------------- q410: the largest emitter
    T11 = "epa_ghgrp_facility_emissions"
    gh = read(T11, usecols=["entity", "variable", "ts_utc", "value", "node", "geo", "x_sectors"])
    gh = gh[(gh.variable == "emissions_direct") & gh.ts_utc.str.startswith("2023")].sort_values("value", ascending=False)
    rows = [row(T11, r.entity, "emissions_direct", r.ts_utc, r.value, "all", f"{r.node}; {r.geo}; {r.x_sectors}") for r in gh.itertuples()]
    top = gh.iloc[:10]
    for i_, r in enumerate(top.itertuples()):
        rows.append(row(T11, r.entity, "emissions_direct", r.ts_utc, r.value, f"top{i_ + 1}", f"{r.node}; {r.geo}; {r.x_sectors}"))
    spec = [["val", "t_first_2023", "top1"], ["val", "t_second_2023", "top2"], ["count", "n_direct_2023", "all"], ["sum", "t_all_direct_2023", "all"],
            ["share", "first_share", "t_first_2023", "t_all_direct_2023"]]
    f = answer("q410", "Which single place in America puts out the most greenhouse gas, and how much?", "", spec, rows, [T11],
               "EPA, Greenhouse Gas Reporting Program, data summary 2023 (the newest year held): every direct point emitter's reported emissions, metric tons of CO2 equivalent. Places "
               "under the reporting threshold, and the oil and gas segments counted by basin or by state, are not in this ranking.")
    g = A["q410"]["figures"]; g["top10"] = [[r.node, r.geo, r.x_sectors, r.value] for r in top.itertuples()]
    t_ = top.iloc
    A["q410"]["sentence"] = (f"A power plant: in 2023 the {t_[0].node} plant ({t_[0].geo[3:]}) put out {f['t_first_2023'] / 1e6:.1f} million tons of CO2 equivalent, the most of the {f['n_direct_2023']:,.0f} "
                             f"places reporting; then {t_[1].node} ({t_[1].geo[3:]}, {f['t_second_2023'] / 1e6:.1f} million). {sum(1 for r in top.itertuples() if r.x_sectors == 'Power Plants')} of the top 10 are power plants.")

    # ---------------- q411: nuclear event reports
    T12 = "nrc_event_notifications"
    ne = read(T12, usecols=["event_id", "event_date", "event_type", "x_facility", "x_unit"])
    rows = [row(T12, r.event_id, r.event_type, r.event_date, 1, "all", f"{r.x_facility} {r.x_unit}") for r in ne.itertuples()]
    rows += [row(T12, r.event_id, r.event_type, r.event_date, 1, "scram", f"{r.x_facility} {r.x_unit}") for r in ne[ne.event_type == "reactor_scram"].itertuples()]
    spec = [["count", "n_reports", "all"], ["count", "n_scram", "scram"]]
    f = answer("q411", "How many times did a US nuclear plant report an event to the regulator this year, and how many of them were a reactor shutting down?", "", spec, rows, [T12],
               f"NRC, Event Notification Reports, power reactors: the reports the table holds ({ne.event_date.min()[:10]} to {ne.event_date.max()[:10]}: one month's file of 2025 and nine daily "
               "pages of October 2026). Refused: the table is not a year's reports, so this year's count is not answered.")
    A["q411"]["sentence"] = (f"Refused: the table holds {f['n_reports']:.0f} reports from one month of 2025 and nine days of October 2026, not a year's; {f['n_scram']:.0f} of them were a reactor shutting down.")

    # ---------------- q412: hydropower licences
    T13 = "ornl_hydropower_relicensing"
    rl2 = read(T13, usecols=["event_id", "event_date", "status", "mw", "x_project_name", "x_state", "x_capacity_old_mw"])
    rl2 = rl2[rl2.status.isin(["Pending Relicense", "Submitted NOI to Relicense"])]
    rows = []
    for r in rl2.itertuples():
        mw = r.x_capacity_old_mw if r.x_capacity_old_mw == r.x_capacity_old_mw else (r.mw if r.mw == r.mw else 0)
        rows.append(row(T13, r.event_id, "in_relicensing", str(r.event_date), 1, "all", f"{r.x_project_name}; {r.x_state}; {r.status}"))
        rows.append(row(T13, r.event_id, "capacity_mw", str(r.event_date), float(mw), "mw", f"{r.x_project_name}; {r.x_state}"))
        if r.status == "Pending Relicense":
            rows.append(row(T13, r.event_id, "in_relicensing", str(r.event_date), 1, "pending", r.x_project_name))
    spec = [["count", "n_in_relicensing", "all"], ["count", "n_pending", "pending"], ["sum", "mw_in_relicensing", "mw"]]
    f = answer("q412", "How many of the country's hydropower dams need a new licence in the next ten years?", "", spec, rows, [T13],
               "Oak Ridge National Laboratory, U.S. Hydropower Relicensing and License Surrender data 2026: projects in FERC relicensing on 31 December 2025, pending or with a notice of "
               "intent filed; capacity the existing licence's where given. Refused in part: when each current licence ends is not held, so the next ten years are not answered.")
    A["q412"]["sentence"] = (f"The next ten years are not held; what is underway is: on 31 December 2025, {f['n_in_relicensing']:.0f} hydropower projects were asking FERC for a new licence ({f['n_pending']:.0f} "
                             f"applications pending, the rest with notice given), {f['mw_in_relicensing']:,.0f} MW together.")

    # ---------------- q413: platforms
    T14 = "boem_offshore_platforms"
    bp = read(T14, usecols=["entity_id", "name", "status", "x_install_date", "x_removal_date", "x_area_code"])
    rows = []
    for r in bp.itertuples():
        rows.append(row(T14, r.entity_id, "installed", r.x_install_date, 1, "inst", f"{r.name}; {r.x_area_code}"))
        if r.x_install_date[:4] == "2025":
            rows.append(row(T14, r.entity_id, "installed", r.x_install_date, 1, "inst2025", r.name))
        if r.x_removal_date == r.x_removal_date and r.x_removal_date:
            rows.append(row(T14, r.entity_id, "removed", r.x_removal_date, 1, "rem", r.name))
            if r.x_removal_date[:4] == "2025":
                rows.append(row(T14, r.entity_id, "removed", r.x_removal_date, 1, "rem2025", r.name))
        if r.status == "active":
            rows.append(row(T14, r.entity_id, "standing", "", 1, "active", r.name))
    spec = [["count", "n_installed", "inst"], ["count", "n_removed", "rem"], ["count", "n_active", "active"], ["count", "installed_2025", "inst2025"], ["count", "removed_2025", "rem2025"]]
    f = answer("q413", "How many oil and gas platforms are still standing in the Gulf, against the most there have been?", "", spec, rows, [T14],
               "BOEM, platform structures on the Outer Continental Shelf (every structure held is in its Gulf districts 1 to 5), installed and removed by date; standing at a year's end "
               "is every structure installed by then less every one removed. State waters' platforms are not in it.")
    g = A["q413"]["figures"]
    ins = bp.x_install_date.str[:4].astype(int).value_counts(); rmv = bp.x_removal_date.dropna()
    rmv = rmv[rmv != ""].str[:4].astype(int).value_counts()
    c = 0; stn = {}
    for y in range(int(ins.index.min()), 2027):
        c += int(ins.get(y, 0)) - int(rmv.get(y, 0)); stn[y] = c
    my = max(stn, key=stn.get)
    g.update({"standing_max": stn[my], "standing_max_year": my, "standing_2026": stn[2026]})
    A["q413"]["sentence"] = (f"About a third of the most: {stn[2026]:,} structures stand in BOEM's Gulf districts now, against {stn[my]:,} at the end of {my}, the most of any year held. In 2025, "
                             f"{f['installed_2025']:.0f} were put in and {f['removed_2025']:.0f} taken out.")

    # ---------------- q414: toxic releases
    T15 = "epa_tri_energy_releases_annual"
    tr = read(T15, usecols=["entity", "variable", "ts_utc", "value", "unit", "node", "x_trifd", "x_sector_code", "x_chemical"])
    tr = tr[(tr.variable == "total_releases") & (tr.x_sector_code.astype(str) == "2211") & (tr.unit == "lb") & tr.ts_utc.str[:4].isin(["2015", "2023"])]
    rows = []
    for r in tr.itertuples():
        rows.append(row(T15, r.entity, "total_releases", r.ts_utc, r.value, f"lb{r.ts_utc[:4]}", f"{r.node}; {r.x_chemical}"))
    spec = [["sum", "lb_2015", "lb2015"], ["sum", "lb_2023", "lb2023"], ["pct", "change_lb", "lb_2023", "lb_2015"]]
    f = answer("q414", "Do power plants release less toxic chemical than they used to?", "", spec, rows, [T15],
               "EPA, Toxics Release Inventory: electric utilities' (TRI sector 2211) total releases on and off site, every form in pounds (dioxins, in grams, left apart), 2015 against 2023 "
               "(the first and newest years held). Fewer plants reported in 2023; the inventory counts what is released, not the harm.")
    g = A["q414"]["figures"]
    for y in ("2015", "2023"):
        g[f"facilities_{y}"] = int(tr[tr.ts_utc.str.startswith(y)].x_trifd.nunique())
    A["q414"]["sentence"] = (f"Yes, by about half: America's electric utilities reported {f['lb_2023'] / 1e6:.0f} million pounds of toxic releases in 2023, against {f['lb_2015'] / 1e6:.0f} million in 2015 ({f['change_lb']:+.0f}%); "
                             f"{g['facilities_2023']} plants reported, against {g['facilities_2015']}.")

    # ================= DI. Contracts, seasons and efficiency
    # ---------------- q415: PPA prices
    T16 = "lbnl_ppa_prices"
    pp = read(T16, usecols=["event_id", "event_date", "mw", "price", "x_technology", "x_dollar_year"])
    rows = []; spec = []
    for r in pp.itertuples():
        y = str(r.event_date)[:4]
        rows.append(row(T16, r.event_id, "price", str(r.event_date), float(r.price), f"p_{r.x_technology}_{y}", f"{r.mw} MW; real {r.x_dollar_year} dollars"))
        rows.append(row(T16, r.event_id, "mw", str(r.event_date), float(r.mw), f"m_{r.x_technology}_{y}", f"{r.mw} MW"))
        rows.append(row(T16, r.event_id, "price_x_mw", str(r.event_date), float(r.price) * float(r.mw), f"pm_{r.x_technology}_{y}", "price times MW"))
    for t in ("wind", "solar"):
        for y in sorted(set(str(d)[:4] for d in pp[pp.x_technology == t].event_date)):
            spec += [["sum", f"pm_{t}_{y}", f"pm_{t}_{y}"], ["sum", f"mw_{t}_{y}", f"m_{t}_{y}"], ["ratio", f"usd_{t}_{y}", f"pm_{t}_{y}", f"mw_{t}_{y}"], ["count", f"n_{t}_{y}", f"p_{t}_{y}"]]
    f = answer("q415", "What do companies pay for wind and solar power on long contracts, against ten years ago?", "", spec, rows, [T16],
               "Berkeley Lab, wind and utility-scale solar power purchase agreements: the levelized price over each contract's term, weighted by contract MW, by the year it was signed; real "
               "dollars (wind 2025, solar 2024). Recent years hold few contracts (wind 5 in 2024, 1 in 2025), and Berkeley Lab's sample is of contracts it could find, not all.")
    A["q415"]["sentence"] = (f"Dearer than five years ago, after a long fall: solar contracts signed in 2024 averaged ${f['usd_solar_2024']:.0f} a MWh (real 2024 dollars, {f['n_solar_2024']:.0f} contracts), against ${f['usd_solar_2021']:.0f} in 2021 and "
                             f"${f['usd_solar_2015']:.0f} in 2015; wind ${f['usd_wind_2024']:.0f} in 2024 ({f['n_wind_2024']:.0f} contracts), ${f['usd_wind_2021']:.0f} in 2021, ${f['usd_wind_2015']:.0f} in 2015.")

    # ---------------- q416: the utilities' output
    T17 = "frb_utility_output_monthly"
    fr = read(T17, usecols=["entity", "variable", "ts_utc", "value", "node"])
    fr = fr[fr.variable == "production"]
    rows = []; spec = []
    for k, e in (("utilities", "frb_g17:G2211A2"), ("all_industry", "frb_g17:B50001"), ("electric", "frb_g17:G2211"), ("gas", "frb_g17:G2212")):
        for m in ("2025-09", "2026-09"):
            x = fr[(fr.entity == e) & fr.ts_utc.str.startswith(m)].iloc[0]
            rows.append(row(T17, x.entity, "production", x.ts_utc, x.value, f"{k}{m[:4]}", x.node))
        spec += [["val", f"i_{k}_2025", f"{k}2025"], ["val", f"i_{k}_2026", f"{k}2026"], ["pct", f"change_{k}", f"i_{k}_2026", f"i_{k}_2025"]]
    f = answer("q416", "Do the country's power and gas utilities make more in winter or in summer?", "", spec, rows, [T17],
               "Federal Reserve G.17, industrial production of electric and gas utilities (index, 2017 = 100), September 2026 (the newest month) against September 2025. Refused in part: "
               "the index the table holds is seasonally adjusted, so winter against summer is not answered.")
    A["q416"]["sentence"] = (f"Winter against summer is not held (the index is seasonally adjusted). What is: the utilities' output in September 2026 was {f['change_utilities']:+.1f}% on September 2025, "
                             f"against {f['change_all_industry']:+.1f}% for all industry; electric {f['change_electric']:+.1f}%, gas {f['change_gas']:+.1f}%.")

    # ---------------- q417: the fuel turned into electricity
    T18 = "eia_heat_rates_annual"
    hr = read(T18, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for fu in ("coal", "natural_gas", "nuclear", "petroleum"):
        for y in ("2015", "2025"):
            x = hr[(hr.entity == f"eia_epa_heat_rate:{fu}") & hr.ts_utc.str.startswith(y)].iloc[0]
            rows.append(row(T18, x.entity, "heat_rate", x.ts_utc, x.value, f"{fu}{y}", f"{fu} {y}"))
            spec += [["val", f"hr_{fu}_{y}", f"{fu}{y}"]]
    f = answer("q417", "How much of the energy in the fuel does a power plant turn into electricity, and is it better than twenty years ago?", "", spec, rows, [T18],
               "EIA, Electric Power Annual table 8.1, average operating heat rates of utility and independent power plants, 2015 and 2025 (2015 is the first year held), turned into the "
               "share of the fuel's heat sent out as electricity (3.412142 MMBtu a MWh over the heat rate). Refused in part: twenty years ago is not held.")
    g = A["q417"]["figures"]
    for fu in ("coal", "natural_gas", "nuclear", "petroleum"):
        for y in ("2015", "2025"):
            g[f"pct_{fu}_{y}"] = 3.412142 / f[f"hr_{fu}_{y}"] * 100
    f = g
    A["q417"]["sentence"] = (f"Under half: in 2025 the average gas plant turned {f['pct_natural_gas_2025']:.0f}% of its fuel's energy into electricity, coal {f['pct_coal_2025']:.0f}%, nuclear {f['pct_nuclear_2025']:.0f}%; "
                             f"in 2015, gas {f['pct_natural_gas_2015']:.0f}%, coal {f['pct_coal_2015']:.0f}%. Twenty years ago is not held.")

    # ================= DJ. Across the sea
    # ---------------- q418: Spain's sun
    T19 = "ree_spain_balance_monthly"
    sp = read(T19, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for y in ("2020", "2025"):
        for v in ("solar_photovoltaic", "renewable_generation", "non_renewable_generation", "thermal_solar"):
            for r in sp[(sp.variable == v) & sp.ts_utc.str.startswith(y)].itertuples():
                rows.append(row(T19, r.entity, v, r.ts_utc, r.value, f"{v}{y}", r.ts_utc[:7]))
                if v in ("renewable_generation", "non_renewable_generation"):
                    rows.append(row(T19, r.entity, v, r.ts_utc, r.value, f"gen{y}", r.ts_utc[:7] + "; REE's two subtotals together are generation"))
        spec += [["sum", f"pv_mwh_{y}", f"solar_photovoltaic{y}"], ["sum", f"ren_{y}", f"renewable_generation{y}"], ["sum", f"nonren_{y}", f"non_renewable_generation{y}"],
                 ["sum", f"gen_{y}", f"gen{y}"], ["sum", f"st_mwh_{y}", f"thermal_solar{y}"]]
    spec += [["share", "pv_share_2020", "pv_mwh_2020", "gen_2020"], ["share", "pv_share_2025", "pv_mwh_2025", "gen_2025"], ["ratio", "pv_times", "pv_mwh_2025", "pv_mwh_2020"]]
    f = answer("q418", "How much of Spain's electricity came from the sun this year, against five years ago?", "", spec, rows, [T19],
               "Red Electrica (REE), Spain's electrical energy balance a month: solar photovoltaic generation over all generation (REE's renewable and non-renewable subtotals, not their "
               "parts), 2025 against 2020 (the first year held); solar thermal plants apart. This year (2026) is held to September only.")
    A["q418"]["sentence"] = (f"Nearly a fifth: solar panels made {f['pv_share_2025']:.1f}% of Spain's electricity in 2025, against {f['pv_share_2020']:.1f}% in 2020, {f['pv_times']:.1f} times as much power "
                             f"({f['pv_mwh_2025'] / 1e6:.1f} TWh). Solar thermal plants made {f['st_mwh_2025'] / 1e6:.1f} TWh more.")

    # ---------------- q419: Brazil's water
    T20, T21 = "ons_brazil_balance_hourly", "eia_state_generation_monthly"
    br = read(T20, usecols=["entity", "variable", "ts_utc", "value"])
    br = br[(br.entity == "ons:SIN") & br.variable.isin(["hydro", "thermal", "wind", "solar"]) & br.ts_utc.str.startswith("2025")]
    ag = br.groupby("variable").value.agg(["sum", "count"])
    rows = [row(T20, "ons:SIN", v, "2025-01-01T00:00:00Z", float(a_["sum"]), "br", f"{v}, 2025, {int(a_['count'])} hours summed (MW an hour = MWh)") for v, a_ in ag.iterrows()]
    rows += [row(T20, "ons:SIN", "hydro", "2025-01-01T00:00:00Z", float(ag.loc["hydro", "sum"]), "brh", "hydro, 2025, the hours summed")]
    ug = read(T21, usecols=["entity", "variable", "ts_utc", "value"])
    ug = ug[ug.entity.isin(["eia:generation:US:HYC", "eia:generation:US:ALL"]) & (ug.variable == "net_generation") & ug.ts_utc.str.startswith("2025")]
    for r in ug.itertuples():
        rows.append(row(T21, r.entity, "net_generation", r.ts_utc, r.value, "ush" if r.entity.endswith("HYC") else "usall", r.ts_utc[:7]))
    spec = [["sum", "br_total", "br"], ["sum", "br_hydro", "brh"], ["share", "hydro_share_br_2025", "br_hydro", "br_total"], ["sum", "us_hydro", "ush"], ["sum", "us_all", "usall"],
            ["share", "hydro_share_us_2025", "us_hydro", "us_all"]]
    for v in ("thermal", "wind", "solar"):
        rows.append(row(T20, "ons:SIN", v, "2025-01-01T00:00:00Z", float(ag.loc[v, "sum"]), f"br_{v}", f"{v}, 2025, the hours summed"))
        spec += [["sum", f"br_{v}", f"br_{v}"], ["share", f"{v}_share_br_2025", f"br_{v}", "br_total"]]
    f = answer("q419", "How much of Brazil's electricity comes from water?", "", spec, rows, [T20, T21],
               "ONS, Brazil's national interconnected system (SIN), generation by source an hour, 2025 (UTC hours), hydro over hydro, thermal, wind and solar; against EIA-923, the US's "
               "conventional hydro over all utility-scale generation, 2025. Brazil's isolated systems, off the national grid, are not in it.")
    A["q419"]["sentence"] = (f"More than half: {f['hydro_share_br_2025']:.0f}% of the electricity on Brazil's national grid in 2025 came from water, against {f['hydro_share_us_2025']:.1f}% in the US. "
                             f"Wind made {f['wind_share_br_2025']:.0f}% and solar {f['solar_share_br_2025']:.0f}%.")

    # ---------------- q420: CO2, the US and the world
    T22 = "eia_world_energy_co2_annual"
    co = read(T22, usecols=["entity", "variable", "ts_utc", "value", "node"])
    co = co[co.entity.isin([f"eia_intl:{a}:4008" for a in ("USA", "CHN", "IND", "EU27", "WORL")]) & (co.variable == "emissions") & co.ts_utc.str[:4].isin(["2005", "2024"])]
    rows = [row(T22, r.entity, "emissions", r.ts_utc, r.value, f"{r.entity.split(':')[1]}{r.ts_utc[:4]}", r.node) for r in co.itertuples()]
    spec = []
    for a in ("USA", "CHN", "IND", "EU27", "WORL"):
        spec += [["val", f"t_{a}_2024", f"{a}2024"], ["val", f"t_{a}_2005", f"{a}2005"], ["pct", f"change_{a}_2005_2024", f"t_{a}_2024", f"t_{a}_2005"]]
    spec += [["share", "us_share_2024", "t_USA_2024", "t_WORL_2024"], ["ratio", "china_over_us_2024", "t_CHN_2024", "t_USA_2024"]]
    f = answer("q420", "Do Americans put out more CO2 for each person than people in Europe, China and India?", "", spec, rows, [T22],
               "EIA, International Energy Statistics, CO2 from energy (all fuels), million metric tons, 2005 and 2024 (the newest year held). Refused in part: no table holds the "
               "countries' populations, so CO2 for each person is not answered; the totals are.")
    A["q420"]["sentence"] = (f"For each person is not held; the totals are: the US put out {f['t_USA_2024'] / 1e9:.2f} billion tons of CO2 from energy in 2024 ({f['change_USA_2005_2024']:+.0f}% since 2005), "
                             f"China {f['t_CHN_2024'] / 1e9:.1f} billion ({f['change_CHN_2005_2024']:+.0f}%), India {f['t_IND_2024'] / 1e9:.1f} ({f['change_IND_2005_2024']:+.0f}%), the EU {f['t_EU27_2024'] / 1e9:.1f} ({f['change_EU27_2005_2024']:+.0f}%).")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_w.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersW.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
