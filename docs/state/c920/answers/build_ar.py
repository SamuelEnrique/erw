"""Chain 920, Part AR, route 1: answer the twenty questions of questions_ar.md (q821 to q840) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q821.csv to q840.csv,
their .py and .do files, and answersAR.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ar.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(821, 841)]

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


ISO7 = ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]
GRID = {"CISO": "California (CAISO)", "ERCO": "Texas (ERCOT)", "ISNE": "New England (ISO-NE)", "MISO": "the Midwest (MISO)",
        "NYIS": "New York (NYISO)", "PJM": "the Mid-Atlantic (PJM)", "SWPP": "the central plains (SPP)", "US48": "the lower 48"}
ZONE = {"COAST": "Coast (Houston)", "EAST": "East", "FWEST": "Far West", "NCENT": "North Central (Dallas-Fort Worth)", "NORTH": "North",
        "SCENT": "South Central (Austin, San Antonio)", "SOUTH": "South", "WEST": "West", "system": "all of ERCOT"}


def main():
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def local(s, tz):
        return pd.to_datetime(s, utc=True).dt.tz_convert(tz)

    # ================= AR1. Fuel and money going into the winter
    # ---------------- q821
    T = "eia_product_spot_prices"
    p = read(T, usecols=["entity", "ts_utc", "value"]); p = p[(p.entity == "eia:EER_EPJK_PF4_RGC_DPG") & p.value.notna()].copy()
    p["d"] = p.ts_utc.str[:10]; v = dict(zip(p.d, p.value.astype(float)))
    last = max(v); md = last[5:]
    rows = []
    f = answer("q821", "What did a gallon of jet fuel cost on the Gulf Coast in the first weeks of December 2026, before the holiday flights, against the same weeks of 2025?",
               "", [], rows, [T],
               "EIA's daily spot price of kerosene-type jet fuel, US Gulf Coast, USD per gallon: the mean of the trading days from 1 December to the "
               "last day held (8 December), each year from 1990, the same calendar days each year.")
    set_("q821", f, "last_day", last); set_("q821", f, "first_day", min(v))
    mean = {}
    for y in sorted({int(d[:4]) for d in v}):
        ds = [d for d in v if d[:4] == str(y) and "12-01" <= d[5:] <= md]
        if ds:
            mean[y] = float(sum(v[d] for d in ds) / len(ds))
            set_("q821", f, f"mean_{y}", mean[y]); set_("q821", f, f"days_{y}", len(ds))
            rows.append(row(T, "eia:EER_EPJK_PF4_RGC_DPG", "spot_price_mean_1_to_8_december", f"{y}-12-01T00:00:00Z", mean[y], "dec_mean", str(y)))
    for d in sorted(v):
        if d[:4] in ("2025", "2026") and "12-01" <= d[5:] <= md:
            rows.append(row(T, "eia:EER_EPJK_PF4_RGC_DPG", "spot_price", f"{d}T00:00:00Z", v[d], "daily", d))
    set_("q821", f, "change_pct_2026_vs_2025", 100 * (mean[2026] / mean[2025] - 1))
    od = sorted(mean, key=lambda y: -mean[y])
    set_("q821", f, "rank_2026_dearest", od.index(2026) + 1); set_("q821", f, "years", len(mean)); set_("q821", f, "second_dearest_year", od[1])
    set_("q821", f, "last_price", v[last])
    A["q821"]["sentence"] = (f"Jet fuel on the Gulf Coast averaged ${mean[2026]:.2f} a gallon from 1 to 8 December 2026, {f['change_pct_2026_vs_2025']:.0f}% more "
                             f"than in the same days of 2025 (${mean[2025]:.2f}), and the dearest for those days in the {len(mean)} years held "
                             f"(next {od[1]}, ${mean[od[1]]:.2f}).")

    # ---------------- q822
    T = "cftc_cot_positions"
    c = read(T, usecols=["entity", "variable", "ts_utc", "value"]); c = c[(c.entity == "cftc:023651") & c.value.notna()].copy(); c["d"] = c.ts_utc.str[:10]
    v = c.set_index(["variable", "d"]).value; ds = sorted(c.d.unique())
    rows = []
    f = answer("q822", "Are the funds that trade natural gas futures betting on a higher or a lower price going into this winter, against last December and every December held?",
               "", [], rows, [T],
               "CFTC's disaggregated Commitments of Traders, NYMEX natural gas (contract 023651): managed money (funds) long, short and net "
               "(long less short) contracts, and open interest, in the first report dated in December of each year, 2015 to 2026.")
    set_("q822", f, "last_report", ds[-1])
    ys = []
    for y in range(2015, 2027):
        dec = [d for d in ds if d[:7] == f"{y}-12"]
        if not dec:
            continue
        d = dec[0]; ys.append(y)
        set_("q822", f, f"first_dec_report_{y}", d)
        for k in ("managed_money_net", "managed_money_long", "managed_money_short", "open_interest"):
            set_("q822", f, f"{k}_{y}", float(v[(k, d)]))
            rows.append(row(T, "cftc:023651", k, f"{d}T00:00:00Z", v[(k, d)], k, str(y)))
        set_("q822", f, f"net_pct_oi_{y}", float(100 * v[("managed_money_net", d)] / v[("open_interest", d)]))
    set_("q822", f, "years", len(ys))
    od = sorted(ys, key=lambda y: -f[f"managed_money_net_{y}"])
    set_("q822", f, "rank_2026_most_long", od.index(2026) + 1)
    set_("q822", f, "years_net_long", sum(f[f"managed_money_net_{y}"] > 0 for y in ys))
    n26, n25 = f["managed_money_net_2026"], f["managed_money_net_2025"]
    A["q822"]["sentence"] = (f"On {ds[-1]} funds held {abs(n26):,.0f} more natural gas futures {'bought than sold' if n26 > 0 else 'sold than bought'} "
                             f"(a bet on a {'higher' if n26 > 0 else 'lower'} price), against {abs(n25):,.0f} {'long' if n25 > 0 else 'short'} in the first "
                             f"report of December 2025; of the {len(ys)} first-December reports held, 2026's is the {'most short' if f['rank_2026_most_long'] == len(ys) else 'rank ' + str(f['rank_2026_most_long']) + ' by net long'}, and funds were "
                             f"net long in {f['years_net_long']}.")

    # ---------------- q823
    T = "eia_petroleum_trade_weekly"
    w = read(T, usecols=["entity", "ts_utc", "value"]); w = w[w.entity.isin(["eia:WRPEXUS2", "eia:WTTEXUS2", "eia:WCREXUS2"]) & w.value.notna() & (w.ts_utc.str[5:7] == "11")].copy()
    w["e"] = w.entity.str.split(":").str[1]; w["y"] = w.ts_utc.str[:4]
    rows = [row(T, r.entity, "flow", r.ts_utc, r.value, "week_in_november", r.e) for r in w[w.y.isin(["2025", "2026"])].itertuples()]
    f = answer("q823", "How much distillate (diesel and heating oil) did America ship abroad each week in November 2026, against November 2025?", "", [], rows, [T],
               "In part: the weekly table holds no distillate series. EIA's weekly exports of all petroleum products (WRPEXUS2), thousand barrels "
               "a day, the mean of the weeks ending in November, with crude oil (WCREXUS2) and the total (WTTEXUS2) beside it.")
    g = w.groupby(["e", "y"]).value
    for e in ("WRPEXUS2", "WTTEXUS2", "WCREXUS2"):
        for y in ("2025", "2026"):
            set_("q823", f, f"{e}_nov_{y}_kbd", float(g.mean()[(e, y)])); set_("q823", f, f"{e}_nov_{y}_weeks", int(g.count()[(e, y)]))
    set_("q823", f, "products_change_pct", 100 * (f["WRPEXUS2_nov_2026_kbd"] / f["WRPEXUS2_nov_2025_kbd"] - 1))
    m = g.mean()["WRPEXUS2"]
    set_("q823", f, "products_top_nov_year", max(m.index, key=lambda y: (m[y], y))); set_("q823", f, "products_nov_years", int(len(m)))
    A["q823"]["sentence"] = (f"In part (no distillate series is held): America shipped {f['WRPEXUS2_nov_2026_kbd'] / 1e3:.2f} million barrels a day of oil products "
                             f"abroad in the weeks ending in November 2026, {f['products_change_pct']:.1f}% more than in November 2025 "
                             f"({f['WRPEXUS2_nov_2025_kbd'] / 1e3:.2f} million), the most of any November in {f['products_nov_years']} held.")

    # ---------------- q824
    T = "eia930_all_demand"
    dm = read(T, usecols=["entity", "variable", "ts_utc", "value"]); dm = dm[(dm.variable == "demand_mw") & dm.value.notna()].copy()
    dm["b"] = dm.entity.str.split(":").str[1]; dm["d"] = dm.ts_utc.str[:10]
    rows = []
    f = answer("q824", "In the first two weeks of December 2026, which of the country's large grids used the most more power than in the same days of 2025?", "", [], rows, [T],
               "In part: eia930_all_demand holds 26 August to 15 December 2026 only, so no December 2025. EIA-930 hourly demand, MW: the mean of the "
               "hours held from 1 to 15 December 2026 (UTC days) against 1 to 15 November 2026, for the seven ISO grids and the lower 48.")
    set_("q824", f, "last_hour", dm.ts_utc.max())
    for b in sorted(dm.b.unique()):
        x = dm[dm.b == b]
        dec = x[(x.d >= "2026-12-01") & (x.d <= "2026-12-15")].value.astype(float); nov = x[(x.d >= "2026-11-01") & (x.d <= "2026-11-15")].value.astype(float)
        set_("q824", f, f"{b}_dec_hours", int(len(dec))); set_("q824", f, f"{b}_nov_hours", int(len(nov)))
        set_("q824", f, f"{b}_dec_mean_mw", float(dec.mean())); set_("q824", f, f"{b}_nov_mean_mw", float(nov.mean()))
        set_("q824", f, f"{b}_change_pct", float(100 * (dec.mean() / nov.mean() - 1))); set_("q824", f, f"{b}_dec_peak_mw", float(dec.max()))
        rows.append(row(T, f"eia930:{b}", "demand_mw_mean_1_to_15_december", "2026-12-01T00:00:00Z", dec.mean(), "dec_mean", b))
        rows.append(row(T, f"eia930:{b}", "demand_mw_mean_1_to_15_november", "2026-11-01T00:00:00Z", nov.mean(), "nov_mean", b))
    iso = [b for b in dm.b.unique() if b != "US48"]
    t = max(iso, key=lambda b: (f[f"{b}_change_pct"], b)); lo = min(iso, key=lambda b: (f[f"{b}_change_pct"], b))
    set_("q824", f, "top_rise", t); set_("q824", f, "least_rise", lo)
    A["q824"]["sentence"] = (f"In part (no December 2025 held): from 1 to 15 December 2026, {GRID[t]} used {f[f'{t}_change_pct']:.1f}% more power an hour than in the "
                             f"first half of November, the most of the seven big grids, and {GRID[lo]} the least, {f[f'{lo}_change_pct']:.1f}%; the lower 48 "
                             f"{f['US48_change_pct']:.1f}%.")

    # ---------------- q825
    T = "carb_auction_allowance_prices"
    a = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"]); a = a[(a.entity == "carb:current_auction") & a.value.notna()].copy(); a["m"] = a.ts_utc.str[:7]
    v = a.set_index(["variable", "m"]).value; node = dict(zip(a.m, a.node)); ms = sorted(a.m.unique())
    rows = [row(T, "carb:current_auction", r.variable, r.ts_utc, r.value, r.variable, r.node) for r in a.itertuples()]
    f = answer("q825", "At California's newest carbon allowance auction, how far above the floor price did allowances sell, and how much of what was offered sold, against the same auction a year earlier?",
               "", [], rows, [T],
               "In part: the table holds no floor (reserve) price. CARB's quarterly auction results, the current-vintage auction: the settlement "
               "price (USD per allowance, a metric ton of CO2), the allowances offered and sold; November 2026 against November 2025.")
    set_("q825", f, "last_auction", ms[-1]); set_("q825", f, "last_auction_name", node[ms[-1]]); set_("q825", f, "auctions", len(ms))
    for m in ("2025-11", "2026-11"):
        for k in ("settlement_price", "allowances_offered", "allowances_sold"):
            set_("q825", f, f"{k}_{m}", float(v[(k, m)]))
        set_("q825", f, f"sold_pct_{m}", float(100 * v[("allowances_sold", m)] / v[("allowances_offered", m)]))
    hi = max(ms, key=lambda m: (v[("settlement_price", m)], m)); set_("q825", f, "top_price_auction", hi); set_("q825", f, "top_price", float(v[("settlement_price", hi)]))
    set_("q825", f, "auctions_undersold", int(sum(v[("allowances_sold", m)] < v[("allowances_offered", m)] for m in ms)))
    A["q825"]["sentence"] = (f"In part (no floor price held): at California's November 2026 auction every one of the {f['allowances_offered_2026-11'] / 1e6:.1f} million "
                             f"allowances offered sold, at ${f['settlement_price_2026-11']:.2f} a ton, against ${f['settlement_price_2025-11']:.2f} in November 2025 "
                             f"(also all sold); the highest was ${f['top_price']:.2f} in {hi}, and {f['auctions_undersold']} of {len(ms)} auctions did not sell out.")

    # ---------------- q826
    T = "carb_lcfs_credit_prices"
    l = read(T, usecols=["variable", "ts_utc", "value"]); l = l[l.value.notna()].copy(); l["d"] = l.ts_utc.str[:10]
    vv = {k: dict(zip(x.d, x.value.astype(float))) for k, x in l.groupby("variable")}
    last = max(vv["credit_volume"]); md = last[5:]
    rows = []
    f = answer("q826", "How many California low-carbon fuel credits changed hands in 2026 so far, and at what average price, against the same months of 2025?", "", [], rows, [T],
               "CARB's weekly LCFS credit activity: credit_volume (credits, a ton of CO2 each) and the Type 1 weekly average price, USD per credit, "
               "both from 21 October 2019; each year the weeks dated 1 January to 9 November (the last week held); the price is weighted by the "
               "week's credits.")
    set_("q826", f, "last_week", last)
    for y in range(2020, 2027):
        ws = [d for d in vv["credit_volume"] if d[:4] == str(y) and d[5:] <= md]
        pw = [d for d in ws if d in vv["credit_price_type1_weekly_avg"]]
        vol = float(sum(vv["credit_volume"][d] for d in ws))
        set_("q826", f, f"volume_{y}", vol); set_("q826", f, f"weeks_{y}", len(ws))
        set_("q826", f, f"vw_price_{y}", float(sum(vv["credit_price_type1_weekly_avg"][d] * vv["credit_volume"][d] for d in pw) / sum(vv["credit_volume"][d] for d in pw)))
        rows.append(row(T, "carb:lcfs_credit", "credit_volume_to_9_november", f"{y}-01-01T00:00:00Z", vol, "volume", str(y)))
        rows.append(row(T, "carb:lcfs_credit", "volume_weighted_type1_price", f"{y}-01-01T00:00:00Z", f[f"vw_price_{y}"], "price", str(y)))
    set_("q826", f, "volume_change_pct", 100 * (f["volume_2026"] / f["volume_2025"] - 1)); set_("q826", f, "price_change_pct", 100 * (f["vw_price_2026"] / f["vw_price_2025"] - 1))
    A["q826"]["sentence"] = (f"From 1 January to 9 November 2026, {f['volume_2026'] / 1e6:.1f} million California low-carbon fuel credits changed hands at "
                             f"${f['vw_price_2026']:.2f} on average, against {f['volume_2025'] / 1e6:.1f} million at ${f['vw_price_2025']:.2f} in the same span of 2025: "
                             f"{f['volume_change_pct']:.0f}% more credits, at a price {f['price_change_pct']:.0f}% higher (still far below 2020's ${f['vw_price_2020']:.0f}).")

    # ---------------- q827
    T = "imf_commodity_prices"
    im = read(T, usecols=["entity", "ts_utc", "value"]); im = im[im.entity.isin(["imf:PCPS:PNGASEU", "imf:PCPS:PNGASJP"]) & im.value.notna()].copy()
    im["e"] = im.entity.str.split(":").str[2]; im["m"] = im.ts_utc.str[:7]; v = im.set_index(["e", "m"]).value.astype(float)
    rows = [row(T, r.entity, "price", r.ts_utc, r.value, r.e, r.m) for r in im.itertuples()]
    f = answer("q827", "In November 2026, how much more did gas cost in Europe and in Asia than in the United States, against November 2025?", "", [], rows, [T],
               "In part: the IMF's table holds no US gas price. IMF Primary Commodity Prices, USD per million Btu, monthly: Natural gas, EU "
               "(PNGASEU) and LNG, Asia (PNGASJP), November 2026 against November 2025, each against every month from January 2019.")
    set_("q827", f, "last_month", im.m.max())
    for e in ("PNGASEU", "PNGASJP"):
        x = v[e]
        for m in ("2025-11", "2026-11"):
            set_("q827", f, f"{e}_{m}", float(x[m]))
        set_("q827", f, f"{e}_change_pct", float(100 * (x["2026-11"] / x["2025-11"] - 1)))
        set_("q827", f, f"{e}_low_month", min(x.index, key=lambda m: (x[m], m)))
        hi = max(x.index, key=lambda m: (x[m], m)); set_("q827", f, f"{e}_top_month", hi); set_("q827", f, f"{e}_top", float(x[hi]))
        set_("q827", f, f"{e}_rank_2026_11", sorted(x.index, key=lambda m: -x[m]).index("2026-11") + 1)
    set_("q827", f, "asia_over_eu_2026_11", float(v[("PNGASJP", "2026-11")] - v[("PNGASEU", "2026-11")]))
    A["q827"]["sentence"] = (f"In part (no US price held): gas cost ${f['PNGASEU_2026-11']:.2f} per million Btu in Europe in November 2026 and ${f['PNGASJP_2026-11']:.2f} "
                             f"as LNG in Asia, {f['PNGASEU_change_pct']:.0f}% and {f['PNGASJP_change_pct']:.0f}% more than in November 2025 "
                             f"(${f['PNGASEU_2025-11']:.2f} and ${f['PNGASJP_2025-11']:.2f}), though below August 2022's ${f['PNGASEU_top']:.2f} in Europe.")

    # ================= AR2. The grid's year, to November
    # ---------------- q828
    T = "iso_curtailment_monthly"
    cu = read(T, usecols=["entity", "variable", "ts_utc", "value"]); cu = cu[cu.variable.isin(["curtailed_wind_mwh", "curtailed_solar_mwh"]) & cu.value.notna()].copy()
    cu["m"] = cu.ts_utc.str[:7]; v = cu.set_index(["entity", "variable", "m"]).value.astype(float)
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, r.variable, r.m) for r in cu[cu.m.str[:4].isin(["2025", "2026"]) & (cu.m.str[5:] <= "11")].itertuples()]
    f = answer("q828", "Which grid held back the most wind and solar power from January to November 2026, and did it hold back more than in the same months of 2025?", "", [], rows, [T],
               "In part: the monthly table holds two grids, CAISO and SPP. Wind and solar curtailed (held back), MWh, every kind together, January "
               "to November of each year.")
    for e in ("caiso:ISO", "spp:SPP"):
        k = e.split(":")[0]
        for y in (2025, 2026):
            ms = [f"{y}-{mm:02d}" for mm in range(1, 12)]
            set_("q828", f, f"{k}_months_{y}", int(sum((e, "curtailed_wind_mwh", m) in v.index and (e, "curtailed_solar_mwh", m) in v.index for m in ms)))
            for fu in ("wind", "solar"):
                set_("q828", f, f"{k}_{fu}_{y}_mwh", float(sum(v.get((e, f"curtailed_{fu}_mwh", m), 0.0) for m in ms)))
            set_("q828", f, f"{k}_both_{y}_mwh", f[f"{k}_wind_{y}_mwh"] + f[f"{k}_solar_{y}_mwh"])
        set_("q828", f, f"{k}_change_pct", 100 * (f[f"{k}_both_2026_mwh"] / f[f"{k}_both_2025_mwh"] - 1))
    set_("q828", f, "top_2026", max(("caiso", "spp"), key=lambda k: f[f"{k}_both_2026_mwh"]))
    A["q828"]["sentence"] = (f"In part (CAISO and SPP held): the central plains' grid (SPP) held back {f['spp_both_2026_mwh'] / 1e6:.1f} million MWh of wind and solar "
                             f"from January to November 2026, {abs(f['spp_change_pct']):.1f}% less than in 2025; California held back {f['caiso_both_2026_mwh'] / 1e6:.1f} "
                             f"million, {f['caiso_change_pct']:.0f}% more than in 2025.")

    # ---------------- q829
    T = "interchange_pair_monthly"
    ip = read(T, usecols=["entity", "ts_utc", "value", "x_level", "x_hours_both", "x_direction"])
    ip = ip[(ip.x_level == "ba") & ip.ts_utc.str[:7].isin(["2025-11", "2026-11"]) & ip.value.notna() & (ip.x_hours_both.fillna(0) >= 684)].copy()
    ip["p"] = ip.entity.str.split(":").str[1]; ip["y"] = ip.ts_utc.str[:4]
    v = ip.set_index(["p", "y"]).value.astype(float); dr = ip.set_index(["p", "y"]).x_direction
    rows = []
    f = answer("q829", "Which pair of neighbouring grids traded the most power in November 2026, and how did it compare with November 2025?", "", [], rows, [T],
               "EIA-930 interchange between pairs of balancing authorities (x_level ba), the month's net flow, MWh; a pair counts in a November "
               "when both sides reported at least 95% of the month's hours. Negative: power flows from the second named to the first.")
    for y in ("2025", "2026"):
        x = v.xs(y, level="y"); od = sorted(x.index, key=lambda p: (-abs(x[p]), p))
        set_("q829", f, f"pairs_{y}", int(len(x))); set_("q829", f, f"top_{y}", od[0]); set_("q829", f, f"top_{y}_mwh", float(x[od[0]]))
        set_("q829", f, f"second_{y}", od[1]); set_("q829", f, f"second_{y}_mwh", float(x[od[1]]))
        for p in od[:5]:
            rows.append(row(T, f"eia930:{p}", "interchange_mwh", f"{y}-11-01T00:00:00Z", x[p], "top5", f"{y} {p}"))
    t = f["top_2026"]; set_("q829", f, "top_2026_in_2025_mwh", float(v.get((t, "2025"), 0.0))); set_("q829", f, "top_2026_direction", dr[(t, "2026")])
    assert t == "AZPS-SRP" and f["top_2026_direction"] == "b_to_a", (t, f["top_2026_direction"])
    A["q829"]["sentence"] = (f"Arizona Public Service's grid took {abs(f['top_2026_mwh']) / 1e6:.2f} million MWh net from the Salt River Project's (AZPS-SRP) in November 2026, "
                             f"the most of {f['pairs_2026']} pairs and {100 * (abs(f['top_2026_mwh']) / abs(f['top_2026_in_2025_mwh']) - 1):.0f}% more than in November 2025 "
                             f"({abs(f['top_2026_in_2025_mwh']) / 1e6:.2f} million, also first); MISO to TVA was second, {f['second_2026_mwh'] / 1e6:.2f} million.")

    # ---------------- q830
    T = "ercot_zone_load_hourly"
    zl = chunks(T, ["entity", "ts_utc", "value"], lambda ch: ch[ch.value.notna() & ch.ts_utc.str[:4].isin(["2024", "2025", "2026"])])
    lt = local(zl.ts_utc, "America/Chicago"); zl = zl.assign(y=lt.dt.year.values, mo=lt.dt.month.values)
    zl = zl[zl.y.isin([2025, 2026]) & (zl.mo <= 11)].copy(); zl["z"] = zl.entity.str.split(":").str[1]
    g = zl.groupby(["z", "y"]).value
    s, n = g.sum(), g.count()
    rows = []
    f = answer("q830", "Which of Texas's weather zones used the most more power from January to November 2026 than in the same months of 2025?", "", [], rows, [T],
               "ERCOT's hourly native load by weather zone, MW, summed over the hours of 1 January to 30 November (Central time) of each year, as TWh; "
               "the eight zones and the system.")
    zs = sorted(zl.z.unique())
    for z in zs:
        for y in (2025, 2026):
            set_("q830", f, f"{z}_hours_{y}", int(n[(z, y)])); set_("q830", f, f"{z}_twh_{y}", float(s[(z, y)] / 1e6))
            rows.append(row(T, f"ercot:{z}", "load_twh_january_to_november", f"{y}-01-01T00:00:00Z", s[(z, y)] / 1e6, "twh", f"{z} {y}"))
        set_("q830", f, f"{z}_change_twh", float((s[(z, 2026)] - s[(z, 2025)]) / 1e6)); set_("q830", f, f"{z}_change_pct", float(100 * (s[(z, 2026)] / s[(z, 2025)] - 1)))
    zz = [z for z in zs if z != "system"]
    t = max(zz, key=lambda z: (f[f"{z}_change_twh"], z)); tp = max(zz, key=lambda z: (f[f"{z}_change_pct"], z))
    set_("q830", f, "top_twh", t); set_("q830", f, "top_pct", tp); set_("q830", f, "zones_down", sum(f[f"{z}_change_twh"] < 0 for z in zz))
    set_("q830", f, "top_twh_share_of_system_growth_pct", 100 * f[f"{t}_change_twh"] / f["system_change_twh"])
    # round Y42 (Y34's charts): each zone's month, 2026 against 2025, Central time
    sm = zl.assign(mo_=zl.mo).groupby(["z", "y", "mo_"]).value.sum()
    for z in zs:
        for m in range(1, 12):
            a_, b_ = float(sm[(z, 2025, m)]), float(sm[(z, 2026, m)])
            set_("q830", f, f"{z}_m{m:02d}_twh_2025", a_ / 1e6); set_("q830", f, f"{z}_m{m:02d}_twh_2026", b_ / 1e6)
            set_("q830", f, f"{z}_m{m:02d}_change_pct", 100 * (b_ / a_ - 1))
            rows.append(row(T, f"ercot:{z}", "load_change_pct_month", f"2026-{m:02d}-01T00:00:00Z", 100 * (b_ / a_ - 1), "month_change_pct", f"{z} {m:02d}"))
    A["q830"]["sentence"] = (f"The {ZONE[t]} zone: it used {f[f'{t}_change_twh']:.1f} TWh more from January to November 2026 than in 2025 ({f[f'{t}_change_pct']:.1f}%), "
                             f"{f['top_twh_share_of_system_growth_pct']:.0f}% of ERCOT's rise of {f['system_change_twh']:.1f} TWh ({f['system_change_pct']:.1f}%); the "
                             f"fastest was the {ZONE[tp]} zone, {f[f'{tp}_change_pct']:.0f}% more.")

    # ================= AR3. This December, day by day
    # ---------------- q831
    T = "caiso_battery_storage"
    bt = read(T, usecols=["variable", "ts_utc", "value"]); bt = bt[(bt.variable == "batteries_mw") & bt.value.notna()].copy()
    last = bt.ts_utc.max(); bt = bt[bt.ts_utc.str[5:7] == "12"].copy(); lt = local(bt.ts_utc, "America/Los_Angeles")
    bt = bt.assign(y=lt.dt.year.values, mo=lt.dt.month.values, dd=lt.dt.day.values, hh=lt.dt.hour.values)
    bt = bt[(bt.mo == 12) & (bt.dd <= 15) & (bt.hh >= 16) & (bt.hh < 21)].copy(); bt["dis"] = bt.value.clip(lower=0) * 5 / 60
    rows = []
    f = answer("q831", "How much power did California's batteries send to the grid in the evening peak of the first two weeks of December 2026, against the same days of 2025?", "", [], rows, [T],
               "CAISO's Today's Outlook, batteries (five-minute MW, positive when sending power to the grid): the energy sent in the evening, "
               "16:00 to 21:00 Pacific, of 1 to 15 December, MWh, and the highest five-minute output, each year.")
    set_("q831", f, "last_interval", last)
    for y in (2025, 2026):
        x = bt[bt.y == y]
        set_("q831", f, f"evening_discharge_mwh_{y}", float(x.dis.sum())); set_("q831", f, f"evening_max_mw_{y}", float(max(x.value.max(), 0.0)))
        set_("q831", f, f"intervals_{y}", int(len(x)))
        dd = x.groupby("dd").dis.sum()
        for d_, e_ in dd.items():
            rows.append(row(T, "caiso:ISO", "batteries_evening_discharge_mwh", f"{y}-12-{d_:02d}T00:00:00Z", e_, "evening_discharge", str(y)))
    set_("q831", f, "change_pct", 100 * (f["evening_discharge_mwh_2026"] / f["evening_discharge_mwh_2025"] - 1))
    A["q831"]["sentence"] = (f"California's batteries sent {f['evening_discharge_mwh_2026'] / 1e3:,.0f} thousand MWh to the grid between 4 and 9 pm from 1 to 15 December "
                             f"2026, {f['change_pct']:.0f}% more than in the same evenings of 2025 ({f['evening_discharge_mwh_2025'] / 1e3:,.0f} thousand), and at most "
                             f"{f['evening_max_mw_2026']:,.0f} MW at once, against {f['evening_max_mw_2025']:,.0f}.")

    # ---------------- q832
    T = "eia930_all_storage"
    sg = read(T, usecols=["entity", "ts_utc", "value"]); sg = sg[sg.value.notna() & sg.ts_utc.str[:4].isin(["2025", "2026"]) & (sg.ts_utc.str[5:10] >= "12-01") & (sg.ts_utc.str[5:10] <= "12-14")].copy()
    sg["b"] = sg.entity.str.split(":").str[1]; sg["y"] = sg.ts_utc.str[:4]; sg["t"] = sg.ts_utc.str[5:13]
    sg = sg.drop_duplicates(["b", "y", "t"], keep="last"); sg["value"] = sg.value.astype(float)
    rows = []
    f = answer("q832", "Which grids' batteries sent out the most power in the first days of December 2026, and by how much more than in the same days of 2025?", "", [], rows, [T],
               "In part: EIA-930's battery series is held for ERCOT, ISO New England, MISO, SPP (from 2026) and the lower 48 only, not California. "
               "Net generation of batteries, hourly MW: the sum of the hours sending power (discharge, MWh), 1 to 14 December (UTC), only the hours "
               "held in both years. ERCOT's 2025 hours hold no negative value (no charging shown); its 2026 hours do.")
    for (b, y), x in sg.groupby(["b", "y"]):
        set_("q832", f, f"{b}_negative_hours_{y}", int((x.value < 0).sum()))
    both = sg.pivot_table(index=["b", "t"], columns="y", values="value", aggfunc="first").dropna()
    bs = sorted(both.index.get_level_values(0).unique()); set_("q832", f, "grids_in_both", ",".join(bs))
    for b in bs:
        x = both.loc[b]
        for y in ("2025", "2026"):
            set_("q832", f, f"{b}_discharge_mwh_{y}", float(x[y].clip(lower=0).sum())); set_("q832", f, f"{b}_net_mwh_{y}", float(x[y].sum()))
            set_("q832", f, f"{b}_hours_{y}", int(len(x)))
            rows.append(row(T, f"eia930:{b}", "battery_discharge_mwh_1_to_14_december", f"{y}-12-01T00:00:00Z", x[y].clip(lower=0).sum(), "discharge", f"{b} {y}"))
        set_("q832", f, f"{b}_change_pct", 100 * (f[f"{b}_discharge_mwh_2026"] / f[f"{b}_discharge_mwh_2025"] - 1))
    gg = [b for b in bs if b != "US48"]; t = max(gg, key=lambda b: (f[f"{b}_discharge_mwh_2026"], b))
    set_("q832", f, "top_2026", t); set_("q832", f, "top_2026_share_us48_pct", 100 * f[f"{t}_discharge_mwh_2026"] / f["US48_discharge_mwh_2026"])
    A["q832"]["sentence"] = (f"In part (no California series): Texas's batteries sent out {f['ERCO_discharge_mwh_2026'] / 1e3:,.0f} thousand MWh in the hours held of "
                             f"1 to 14 December 2026, {f['ERCO_change_pct']:.0f}% more than in the same hours of 2025 and {f['top_2026_share_us48_pct']:.0f}% of the lower 48's; "
                             f"New England's sent {f['ISNE_change_pct']:.0f}% more and MISO's {f['MISO_change_pct']:.0f}% more, from far less.")

    # ---------------- q833
    T = "spp_curtailment_daily"
    sp = read(T, usecols=["entity", "variable", "ts_utc", "value"]); sp = sp[sp.value.notna() & (sp.ts_utc.str[5:7] == "12") & (sp.ts_utc.str[8:10] <= "15")].copy()
    sp["e"] = sp.entity.str.split(":").str[1]; sp["d"] = sp.ts_utc.str[:10]; sp["y"] = sp.d.str[:4]
    rows = []
    f = answer("q833", "How much wind power did the central plains grid hold back in the first half of December 2026, against the same days of 2025?", "", [], rows, [T],
               "SPP's daily curtailment of wind and solar (every kind together), MWh, 1 to 15 December of each year, SPP's own footprint (spp:SPP); "
               "its western part (spp:SWPW) apart, from 2026.")
    for e in ("SPP", "SWPW"):
        for y in ("2025", "2026"):
            x = sp[(sp.e == e) & (sp.y == y)]
            dw = x[x.variable == "curtailed_wind_mwh"].d.unique(); set_("q833", f, f"{e}_days_{y}", int(len(dw)))
            for fu in ("wind", "solar"):
                set_("q833", f, f"{e}_{fu}_{y}_mwh", float(x[(x.variable == f"curtailed_{fu}_mwh") & x.d.isin(dw)].value.sum()) if len(dw) else 0)
    set_("q833", f, "SPP_wind_change_pct", 100 * (f["SPP_wind_2026_mwh"] / f["SPP_wind_2025_mwh"] - 1))
    # round Y42 (Y33's charts): each day's wind curtailed, 1 to 15 December, 2025 and 2026
    for r_ in sp[(sp.e == "SPP") & (sp.variable == "curtailed_wind_mwh")].itertuples():
        set_("q833", f, f"SPP_wind_day_{r_.d}", float(r_.value))
        if r_.y in ("2025", "2026"):
            rows.append(row(T, "spp:SPP", "curtailed_wind_mwh", r_.ts_utc, r_.value, "day", r_.d))
    yr = sp[(sp.e == "SPP") & (sp.variable == "curtailed_wind_mwh")].groupby("y").value.sum()
    for y, x in yr.items():
        rows.append(row(T, "spp:SPP", "curtailed_wind_mwh_1_to_15_december", f"{y}-12-01T00:00:00Z", x, "wind_curtailed", y))
    set_("q833", f, "years", int(len(yr))); set_("q833", f, "top_year", max(yr.index, key=lambda y: (yr[y], y)))
    for y, x in yr.items():
        set_("q833", f, f"SPP_wind_1_to_15_dec_{y}_mwh", float(x))
    set_("q833", f, "rank_2026", sorted(yr.index, key=lambda y: -yr[y]).index("2026") + 1)
    A["q833"]["sentence"] = (f"The central plains' grid (SPP) held back {f['SPP_wind_2026_mwh'] / 1e3:,.0f} thousand MWh of wind power from 1 to 15 December 2026, "
                             f"{f['SPP_wind_change_pct'] / 100 + 1:.1f} times the same days of 2025 ({f['SPP_wind_2025_mwh'] / 1e3:,.0f} thousand), and the most for those "
                             f"days in the {f['years']} years held.")

    # ---------------- q834
    T = "caiso_curtailment_daily"
    cc = read(T, usecols=["variable", "ts_utc", "value"]); cc = cc[cc.value.notna()].copy(); cc["d"] = cc.ts_utc.str[:10]
    vv = {k: dict(zip(x.d, x.value.astype(float))) for k, x in cc.groupby("variable")}
    last = max(vv["curtailed_solar_mwh"]); md = last[5:]
    rows = []
    f = answer("q834", "How much solar and wind power did California hold back in 2026 so far, against the same span of 2025, and how much of it in December?", "", [], rows, [T],
               "CAISO's daily production and curtailment data, MWh: solar and wind curtailed together, 1 January to 14 December (the last day held) "
               "and 1 to 14 December of each year; the share is curtailed over curtailed plus produced, over the days holding both (2026's "
               "generation rows miss 67 of the 348 days its curtailment rows hold; round Y42).")
    set_("q834", f, "last_day", last)
    for y in ("2025", "2026"):
        for span, lo in (("ytd", "01-01"), ("dec", "12-01")):
            ds = [d for d in vv["curtailed_solar_mwh"] if d[:4] == y and lo <= d[5:] <= md]
            c_ = float(sum(vv["curtailed_solar_mwh"][d] + vv["curtailed_wind_mwh"].get(d, 0.0) for d in ds))
            set_("q834", f, f"days_{span}_{y}", len(ds)); set_("q834", f, f"curtailed_{span}_{y}_mwh", c_)
            rows.append(row(T, "caiso:ISO", f"curtailed_solar_and_wind_mwh_{span}", f"{y}-{lo}T00:00:00Z", c_, span, y))
            if span == "ytd":
                db = [d for d in ds if d in vv["solar_generation_mwh"] and d in vv["wind_generation_mwh"] and d in vv["curtailed_wind_mwh"]]
                cb = sum(vv["curtailed_solar_mwh"][d] + vv["curtailed_wind_mwh"][d] for d in db)
                g_ = sum(vv["solar_generation_mwh"][d] + vv["wind_generation_mwh"][d] for d in db)
                set_("q834", f, f"days_with_generation_ytd_{y}", len(db)); set_("q834", f, f"share_of_output_ytd_{y}_pct", 100 * cb / (cb + g_))
    set_("q834", f, "ytd_change_pct", 100 * (f["curtailed_ytd_2026_mwh"] / f["curtailed_ytd_2025_mwh"] - 1))
    set_("q834", f, "dec_share_of_ytd_2026_pct", 100 * f["curtailed_dec_2026_mwh"] / f["curtailed_ytd_2026_mwh"])
    A["q834"]["sentence"] = (f"California held back {f['curtailed_ytd_2026_mwh'] / 1e6:.2f} million MWh of solar and wind from 1 January to 14 December 2026, "
                             f"{f['ytd_change_pct']:.0f}% more than in the same span of 2025; on the {f['days_with_generation_ytd_2026']} days holding output too, "
                             f"{f['share_of_output_ytd_2026_pct']:.1f}% of what they could have made (2025: {f['share_of_output_ytd_2025_pct']:.1f}%); the first 14 days of December held back {f['curtailed_dec_2026_mwh'] / 1e3:,.0f} thousand "
                             f"MWh, against {f['curtailed_dec_2025_mwh'] / 1e3:,.1f} thousand in 2025.")

    # ---------------- q835
    T = "generation_outages_hourly"
    go = chunks(T, ["entity", "variable", "ts_utc", "value"],
                lambda ch: ch[ch.value.notna() & (ch.ts_utc.str[5:7] == "12") & (ch.ts_utc.str[8:10] <= "14") & ch.ts_utc.str[:4].isin(["2025", "2026"])])
    go["e"] = go.entity.str.split(":").str[1]; go["y"] = go.ts_utc.str[:4]
    rows = []
    f = answer("q835", "How much generating capacity was out of service in the first half of December 2026, against the same days of 2025, in each grid held?", "", [], rows, [T],
               "In part: the outage table holds CAISO and SPP. Generating capacity on outage, MW, hourly: the mean and the most of the hours of "
               "1 to 14 December (UTC), each year; SPP's own footprint (spp:SPP) compared, its western part (spp:SWPW, from April 2026) apart; "
               "SPP's by fuel.")
    tot = go[go.variable == "outage_mw_total"]
    for e in ("ISO", "SPP", "SWPW"):
        for y in ("2025", "2026"):
            x = tot[(tot.e == e) & (tot.y == y)].value
            if len(x):
                set_("q835", f, f"{e}_mean_mw_{y}", float(x.mean())); set_("q835", f, f"{e}_max_mw_{y}", float(x.max())); set_("q835", f, f"{e}_hours_{y}", int(len(x)))
                rows.append(row(T, f"{'caiso' if e == 'ISO' else 'spp'}:{e}", "outage_mw_total_mean_1_to_14_december", f"{y}-12-01T00:00:00Z", x.mean(), "mean", f"{e} {y}"))
    for e in ("ISO", "SPP"):
        set_("q835", f, f"{e}_change_pct", 100 * (f[f"{e}_mean_mw_2026"] / f[f"{e}_mean_mw_2025"] - 1))
    fu_ = go[(go.e == "SPP") & ~go.variable.isin(["outage_mw_total", "outage_mw_forced", "outage_mw_planned"])].copy(); fu_["k"] = fu_.variable.str[10:]
    fs = fu_.groupby(["k", "y"]).value.sum()
    ks = sorted(fu_.k.unique())
    set_("q835", f, "SPP_top_fuel_2026", max(ks, key=lambda k: (fs.get((k, "2026"), 0.0), k)))
    for k in ks:
        for y in ("2026", "2025"):
            set_("q835", f, f"SPP_{k}_mean_mw_{y}", float(fs.get((k, y), 0.0) / f[f"SPP_hours_{y}"]))
            rows.append(row(T, "spp:SPP", f"outage_mw_{k}_mean_1_to_14_december", f"{y}-12-01T00:00:00Z", f[f"SPP_{k}_mean_mw_{y}"], "fuel_mean", f"{k} {y}"))
    A["q835"]["sentence"] = (f"In part (CAISO and SPP held): from 1 to 14 December 2026 SPP had {f['SPP_mean_mw_2026'] / 1e3:.1f} GW of generating capacity out of service "
                             f"in the average hour, {f['SPP_change_pct']:.0f}% more than in the same days of 2025 ({f['SPP_mean_mw_2025'] / 1e3:.1f} GW), "
                             f"{f['SPP_gas_mean_mw_2026'] / 1e3:.1f} GW of it gas; California's grid {f['ISO_mean_mw_2026'] / 1e3:.1f} GW, {f['ISO_change_pct']:.0f}% more.")

    # ---------------- q836
    T = "eia930_forecast_error_hourly"
    fe = chunks(T, ["entity", "ts_utc", "value", "x_level", "x_demand_mw", "x_screened"],
                lambda ch: ch[(ch.x_level == "ba") & (pd.to_numeric(ch.x_screened, errors="coerce") == 0) & (ch.ts_utc.str[5:7] == "12")
                              & ch.ts_utc.str[:4].isin(["2025", "2026"]) & (ch.ts_utc.str[8:10] <= "14")
                              & ch.entity.isin([f"eia930:{b}" for b in ISO7])])
    fe = fe[fe.x_demand_mw.astype(float) > 0].copy(); fe["b"] = fe.entity.str.split(":").str[1]; fe["y"] = fe.ts_utc.str[:4]
    fe["ape"] = fe.value.astype(float).abs() / fe.x_demand_mw.astype(float)
    g = fe.groupby(["b", "y"]).ape
    rows = []
    f = answer("q836", "Which grid's own day-ahead forecast of demand missed by the most in the first days of December 2026, and was it further off than in the same days of 2025?", "", [], rows, [T],
               "EIA-930: each grid's own day-ahead forecast of demand against its demand, the seven ISO grids, unscreened hours; the miss is the "
               "mean of |forecast less demand| over demand, percent, 1 to 14 December (UTC), each year. ERCOT's 2025 span holds 288 hours.")
    for b in ISO7:
        for y in ("2025", "2026"):
            set_("q836", f, f"{b}_mape_{y}", float(100 * g.mean()[(b, y)])); set_("q836", f, f"{b}_hours_{y}", int(g.count()[(b, y)]))
            rows.append(row(T, f"eia930:{b}", "mean_absolute_miss_pct_1_to_14_december", f"{y}-12-01T00:00:00Z", 100 * g.mean()[(b, y)], "mape", f"{b} {y}"))
    t = max(ISO7, key=lambda b: (f[f"{b}_mape_2026"], b)); lo = min(ISO7, key=lambda b: (f[f"{b}_mape_2026"], b))
    set_("q836", f, "top_2026", t); set_("q836", f, "least_2026", lo); set_("q836", f, "worse_than_2025", sum(f[f"{b}_mape_2026"] > f[f"{b}_mape_2025"] for b in ISO7))
    A["q836"]["sentence"] = (f"{GRID[t][0].upper() + GRID[t][1:]}: its own day-ahead forecast missed demand by {f[f'{t}_mape_2026']:.1f}% in the average hour of 1 to 14 "
                             f"December 2026, against {f[f'{t}_mape_2025']:.1f}% in the same days of 2025; the central plains' grid improved most "
                             f"({f['SWPP_mape_2025']:.1f}% to {f['SWPP_mape_2026']:.1f}%) and Texas's missed least ({f['ERCO_mape_2026']:.1f}%).")

    # ---------------- q837
    T = "carbon_intensity_hourly"
    ci = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda ch: ch[(ch.variable == "intensity_demand") & ch.value.notna()])
    last = ci.ts_utc.max(); ci = ci[(ci.ts_utc.str[5:7] == "11") & (ci.ts_utc.str[8:10] <= "29") & ci.ts_utc.str[:4].isin(["2025", "2026"])].copy()
    ci["b"] = ci.entity.str.split(":").str[1]; ci["y"] = ci.ts_utc.str[:4]; g = ci.groupby(["b", "y"]).value
    rows = []
    f = answer("q837", "Which grid's power gave off the least carbon dioxide for each MWh in the first days of December 2026, and which the most, against the same days of 2025?", "", [], rows, [T],
               "In part: carbon_intensity_hourly ends 29 November 2026, so no December. The ERW's hourly carbon intensity of the power used in each "
               "grid (intensity_demand, imports counted), kg CO2 per MWh, the mean of the hours of 1 to 29 November (UTC), 2026 against 2025.")
    set_("q837", f, "last_hour", last)
    bs = sorted(ci.b.unique())
    for b in bs:
        for y in ("2025", "2026"):
            set_("q837", f, f"{b}_kg_{y}", float(g.mean()[(b, y)])); set_("q837", f, f"{b}_hours_{y}", int(g.count()[(b, y)]))
            rows.append(row(T, f"eia930:{b}", "intensity_demand_mean_1_to_29_november", f"{y}-11-01T00:00:00Z", g.mean()[(b, y)], "mean", f"{b} {y}"))
        set_("q837", f, f"{b}_change_pct", float(100 * (g.mean()[(b, "2026")] / g.mean()[(b, "2025")] - 1)))
    gg = [b for b in bs if b != "US48"]
    cl = min(gg, key=lambda b: (f[f"{b}_kg_2026"], b)); di = max(gg, key=lambda b: (f[f"{b}_kg_2026"], b))
    set_("q837", f, "cleanest_2026", cl); set_("q837", f, "dirtiest_2026", di)
    A["q837"]["sentence"] = (f"In part (held to 29 November): in November 2026 the power used in {GRID[cl]} gave off {f[f'{cl}_kg_2026']:.0f} kg of CO2 a MWh, the least of seven "
                             f"grids and {abs(f[f'{cl}_change_pct']):.0f}% less than in November 2025; in {GRID[di]} the most, {f[f'{di}_kg_2026']:.0f} kg; Texas's rose "
                             f"{f['ERCO_change_pct']:.0f}%, to {f['ERCO_kg_2026']:.0f} kg.")

    # ---------------- q838
    T = "ercot_rtm_price_adders"
    ad = chunks(T, ["variable", "ts_utc", "value"],
                lambda ch: ch[ch.variable.isin(["rtorpa_mean", "rtordpa_mean", "rtrdpa_mean"]) & ch.value.notna() & ch.ts_utc.str[:4].isin(["2024", "2025", "2026"])])
    h = ad.groupby("ts_utc").value.sum(); lt = local(pd.Series(h.index), "America/Chicago")
    hh = pd.DataFrame({"v": h.values, "y": lt.dt.year.values, "k": lt.dt.strftime("%m-%d %H").values})
    last = hh[hh.y == 2026].k.max()
    rows = []
    f = answer("q838", "How much did Texas's reserve price adder add to its real-time power price in 2026 so far, against the same span of 2025?", "", [], rows, [T],
               "ERCOT's real-time price adders (NP6-792-ER), hourly means, USD/MWh. ERCOT replaced its ORDC adders with real-time co-optimisation "
               "on 5 December 2025: in 2025 the adder in the energy price is the online reserve adder (RTORPA) plus the reliability deployment "
               "adder (RTORDPA), to 4 December, and the new reliability deployment adder (RTRDPA) from 5 December; in 2026 RTRDPA alone. Each hour "
               "from 1 January to the last hour held (22:00 Central on 12 December), 2026 against the same span of 2025.")
    set_("q838", f, "last_hour_central_2026", last)
    for y in (2025, 2026):
        x = hh[(hh.y == y) & (hh.k <= last)].v
        set_("q838", f, f"hours_{y}", int(len(x))); set_("q838", f, f"mean_adder_{y}", float(x.mean()))
        set_("q838", f, f"hours_above_zero_{y}", int((x > 0).sum())); set_("q838", f, f"max_adder_{y}", float(x.max()))
        set_("q838", f, f"hours_at_or_above_100_{y}", int((x >= 100).sum()))
        rows.append(row(T, "ercot:system", "price_adder_mean_ytd", f"{y}-01-01T00:00:00Z", x.mean(), "mean", str(y)))
        rows.append(row(T, "ercot:system", "price_adder_hours_above_zero_ytd", f"{y}-01-01T00:00:00Z", (x > 0).sum(), "hours_above_zero", str(y)))
    set_("q838", f, "mean_adder_2025_to_4_december", float(hh[(hh.y == 2025) & (hh.k < "12-05")].v.mean()))
    A["q838"]["sentence"] = (f"Less: Texas's price adder averaged ${f['mean_adder_2026']:.2f}/MWh across the hours of 2026 to 12 December, against "
                             f"${f['mean_adder_2025']:.2f} in the same span of 2025, and was above zero in {f['hours_above_zero_2026']:,} hours against "
                             f"{f['hours_above_zero_2025']:,}; ERCOT's reserve (ORDC) adders ended on 5 December 2025, when real-time co-optimisation began.")

    # ---------------- q839
    T = "caiso_as_prices"
    ap = read(T, usecols=["entity", "variable", "ts_utc", "value"]); ap = ap[(ap.entity == "caiso:AS_CAISO_EXP") & ap.value.notna() & ap.ts_utc.str[:4].isin(["2024", "2025", "2026"])].copy()
    lt = local(ap.ts_utc, "America/Los_Angeles"); ap = ap.assign(y=lt.dt.year.values, md=lt.dt.strftime("%m-%d").values)
    ap = ap[ap.y.isin([2025, 2026]) & (ap.md <= "12-15")].copy(); ap["k"] = ap.variable.str[-2:]; g = ap.groupby(["k", "y"]).value
    rows = []
    f = answer("q839", "What did California pay for its regulation reserves in 2026 so far, against the same span of 2025?", "", [], rows, [T],
               "CAISO's day-ahead ancillary service prices, the expanded system region (AS_CAISO_EXP), which carries the prices (the system region "
               "is 0 in nearly every hour), USD per MW of capacity held for an hour: the mean of the hours of 1 January to 15 December (Pacific), "
               "each year; regulation up (RU) and down (RD), spinning (SR) and non-spinning (NR) reserve.")
    for k in ("ru", "rd", "sr", "nr"):
        for y in (2025, 2026):
            set_("q839", f, f"{k}_mean_{y}", float(g.mean()[(k, y)])); set_("q839", f, f"{k}_hours_{y}", int(g.count()[(k, y)]))
            rows.append(row(T, "caiso:AS_CAISO_EXP", f"as_price_dam_{k}_mean_ytd", f"{y}-01-01T00:00:00Z", g.mean()[(k, y)], "mean", f"{k} {y}"))
        if g.mean()[(k, 2025)] > 0:
            set_("q839", f, f"{k}_change_pct", float(100 * (g.mean()[(k, 2026)] / g.mean()[(k, 2025)] - 1)))
    A["q839"]["sentence"] = (f"From 1 January to 15 December 2026 California paid ${f['ru_mean_2026']:.2f} a MW-hour on average for regulation up, "
                             f"{f['ru_change_pct']:.0f}% more than in 2025 (${f['ru_mean_2025']:.2f}), and ${f['rd_mean_2026']:.2f} for regulation down, "
                             f"{abs(f['rd_change_pct']):.0f}% less (${f['rd_mean_2025']:.2f}); spinning reserve rose {f['sr_change_pct']:.0f}%.")

    # ---------------- q840
    T = "weather_obs_hourly"
    wo = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"]); wo = wo[(wo.variable == "temperature_f") & wo.value.notna()].copy()
    wo["s"] = wo.entity.str.split(":").str[1]; wo["d"] = wo.ts_utc.str[:10]
    rows = []
    f = answer("q840", "How cold was the coldest hour of the first two weeks of December 2026 at the airports beside each grid, against the same days of 2025?", "", [], rows, [T],
               "In part: weather_obs_hourly begins 21 September 2026, so no December 2025. The National Weather Service's hourly temperature, "
               "degrees F, at the seven airports the ERW reads for the grids: the lowest of 1 to 15 December 2026 (UTC days) against the lowest of "
               "1 to 15 November 2026.")
    dec = wo[(wo.d >= "2026-12-01") & (wo.d <= "2026-12-15")]; nov = wo[(wo.d >= "2026-11-01") & (wo.d <= "2026-11-15")]
    ss = sorted(wo.s.unique())
    for s_ in ss:
        x = dec[dec.s == s_]; lo = float(x.value.min())
        set_("q840", f, f"{s_}_grid", x.node.iloc[0]); set_("q840", f, f"{s_}_dec_min_f", lo)
        set_("q840", f, f"{s_}_dec_min_hour", x[x.value == lo].ts_utc.min()); set_("q840", f, f"{s_}_nov_min_f", float(nov[nov.s == s_].value.min()))
        set_("q840", f, f"{s_}_dec_hours", int(len(x)))
        rows.append(row(T, f"nws:{s_}", "temperature_f_min_1_to_15_december", f[f"{s_}_dec_min_hour"], lo, "dec_min", f"{s_} {x.node.iloc[0]}"))
        rows.append(row(T, f"nws:{s_}", "temperature_f_min_1_to_15_november", "2026-11-01T00:00:00Z", f[f"{s_}_nov_min_f"], "nov_min", f"{s_} {x.node.iloc[0]}"))
    cs = min(ss, key=lambda s_: (f[f"{s_}_dec_min_f"], s_)); ms_ = max(ss, key=lambda s_: (f[f"{s_}_dec_min_f"], s_))
    set_("q840", f, "coldest_station", cs); set_("q840", f, "mildest_station", ms_)
    A["q840"]["sentence"] = (f"In part (no December 2025 held): Oklahoma City (SPP) had the coldest hour of 1 to 15 December 2026, {f['KOKC_dec_min_f']:.1f}°F, against "
                             f"{f['KOKC_nov_min_f']:.1f}°F in the first half of November; Indianapolis (MISO) {f['KIND_dec_min_f']:.1f}°F, Dallas-Fort Worth (ERCOT) "
                             f"{f['KDFW_dec_min_f']:.1f}°F, Los Angeles {f['KLAX_dec_min_f']:.1f}°F.")
    assert cs == "KOKC" and ms_ == "KLAX", (cs, ms_)
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ar.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAR.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
