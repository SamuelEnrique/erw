"""Chain 920, Part N, route 1: answer the twenty questions of questions_n.md (q221 to q240) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q221.csv to q240.csv,
their .py and .do files, and answersN.json beside this file. Reads warehouse/output read-only; every table read
has the verdict public in docs/licenses.md ("Public now").
Usage: python build_n.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(221, 241)]
ET = "America/New_York"
STATES = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DC', 'DE', 'FL', 'GA', 'HI', 'IA', 'ID', 'IL', 'IN', 'KS', 'KY', 'LA', 'MA', 'MD', 'ME', 'MI', 'MN', 'MO', 'MS',
          'MT', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC', 'SD', 'TN', 'TX', 'UT', 'VA', 'VT', 'WA', 'WI', 'WV', 'WY']


def row(table, entity, variable, ts, value, role, label=""):
    return {"table": table, "entity": entity, "variable": variable, "ts_utc": ts, "value": float(value), "role": role, "label": str(label)}


def wmean(pairs):
    """Volume-weighted mean of (price, volume) pairs."""
    return sum(p * v for p, v in pairs) / sum(v for _, v in pairs)


def median(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


SOUTH = ["DE", "MD", "DC", "VA", "WV", "NC", "SC", "GA", "FL", "KY", "TN", "AL", "MS", "AR", "LA", "OK", "TX"]
NENG = ["CT", "ME", "MA", "NH", "RI", "VT"]
MWH_MMBTU = 3.412   # MMBtu in a MWh (3,412,000 Btu, EIA's conversion)


def main():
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

    # ---------------- q221: a year's household bill, South against New England (2025)
    m25 = [f"2025-{mm:02d}" for mm in range(1, 13)]
    rows = []; spec = []; have = []
    for s_ in STATES:
        if not all((s_, "RES", m_) in SAL and (s_, "RES", m_) in CUS and (s_, "RES", m_) in PRI for m_ in m25):
            continue
        have.append(s_)
        for m_ in m25:
            a_, c_, p0 = SAL[(s_, "RES", m_)], CUS[(s_, "RES", m_)], PRI[(s_, "RES", m_)]
            rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"{s_}_mwh", m_), row(T1, c_.entity, "customers", c_.ts_utc, c_.value, f"{s_}_cus", m_),
                     row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"{s_}_p", m_)]
        spec += [["sum", f"{s_}_mwh", f"{s_}_mwh"], ["mean", f"{s_}_cus", f"{s_}_cus"], ["ratio", f"{s_}_mwh_home", f"{s_}_mwh", f"{s_}_cus"]]
    for m_ in m25:
        a_, c_, p0 = SAL[("US", "RES", m_)], CUS[("US", "RES", m_)], PRI[("US", "RES", m_)]
        rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, "US_mwh", m_), row(T1, c_.entity, "customers", c_.ts_utc, c_.value, "US_cus", m_),
                 row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, "US_p", m_)]
    spec += [["sum", "US_mwh", "US_mwh"], ["mean", "US_cus", "US_cus"], ["ratio", "US_mwh_home", "US_mwh", "US_cus"]]
    T2s = "eia_seds_residential_annual"
    sx = read(T2s, usecols=["entity", "variable", "ts_utc", "value"])
    sx = sx[sx.ts_utc.str[:4] == "2024"]
    SX = {tuple(r.entity.split(":")[1:3]): r for r in sx.itertuples()}
    m24 = [f"2024-{mm:02d}" for mm in range(1, 13)]
    for k, grp in (("south", SOUTH), ("neng", NENG)):
        for s_ in grp:
            assert all((s_, "RES", m_) in CUS for m_ in m24), s_
            for code_, kk in (("TERCV", "all"), ("ESRCV", "el"), ("NGRCV", "gas"), ("PARCV", "oil")):
                r = SX[(code_, s_)]; rows.append(row(T2s, r.entity, "expenditures", r.ts_utc, r.value, f"{k}_{kk}24", s_))
            for m_ in m24:
                c_ = CUS[(s_, "RES", m_)]; rows.append(row(T1, c_.entity, "customers", c_.ts_utc, c_.value, f"{k}_cus24", m_))
        spec += [["sum", f"{k}_cus24_sum", f"{k}_cus24"], ["scale", f"{k}_homes24", f"{k}_cus24_sum", 1 / 12]]
        for kk in ("all", "el", "gas", "oil"):
            spec += [["sum", f"{k}_{kk}24_usd", f"{k}_{kk}24"], ["ratio", f"{k}_{kk}24_home", f"{k}_{kk}24_usd", f"{k}_homes24"]]
    spec += [["ratio", "neng_over_south_all24", "neng_all24_home", "south_all24_home"], ["share", "south_el_share24", "south_el24_usd", "south_all24_usd"], ["share", "neng_el_share24", "neng_el24_usd", "neng_all24_usd"]]
    f = answer("q221", "Does a home in the South pay more for electricity over a year than a home in New England, though its kilowatt-hour is cheaper?", "", spec, rows, [T1, T8],
               "EIA-861M, the residential sector, each state and DC, the twelve months of 2025 (the newest full year): sales (MWh), customers (the mean of the months) and EIA's average price (USD per MWh). "
               "A year's bill = the sum over the months of sales times price, over the customers; the price over the year = that sum over the sales. Before taxes EIA does not count; a customer is an account, most of them homes. "
               "The South is the Census Bureau's South (DE, MD, DC, VA, WV, NC, SC, GA, FL, KY, TN, AL, MS, AR, LA, OK, TX); New England is CT, ME, MA, NH, RI and VT. "
               "Beside it, after round Y12: all the energy homes buy (EIA SEDS residential expenditures, all sources, electricity, natural gas and petroleum, 2024, the newest year held) over the residential customers of 2024 (the mean of the months), for the two regions.")
    g = A["q221"]["figures"]
    for s_ in have:
        usd = sum(SAL[(s_, "RES", m_)].value * PRI[(s_, "RES", m_)].value for m_ in m25)
        g[f"{s_}_usd"] = usd; g[f"{s_}_bill"] = usd / f[f"{s_}_cus"]; g[f"{s_}_cents"] = usd / f[f"{s_}_mwh"] / 10
    for k, grp in (("south", SOUTH), ("neng", NENG)):
        gg = [s_ for s_ in grp if s_ in have]
        assert len(gg) == len(grp), (k, gg)
        usd = sum(g[f"{s_}_usd"] for s_ in gg); mwh = sum(f[f"{s_}_mwh"] for s_ in gg); cus = sum(f[f"{s_}_cus"] for s_ in gg)
        g.update({f"{k}_bill": usd / cus, f"{k}_cents": usd / mwh / 10, f"{k}_mwh_home": mwh / cus})
    usd_us = sum(SAL[("US", "RES", m_)].value * PRI[("US", "RES", m_)].value for m_ in m25)
    g.update({"US_usd": usd_us, "US_bill": usd_us / f["US_cus"], "US_cents": usd_us / f["US_mwh"] / 10})
    ob = sorted(have, key=lambda s_: -g[f"{s_}_bill"]); oc = sorted(have, key=lambda s_: -g[f"{s_}_cents"])
    g.update({"states_held": len(have), "bill_order": ob, "cents_order": oc, "south_over_neng_bill": g["south_bill"] / g["neng_bill"], "neng_over_south_cents": g["neng_cents"] / g["south_cents"],
              "ma_bill_rank": ob.index("MA") + 1, "ma_cents_rank": oc.index("MA") + 1, "ga_bill_rank": ob.index("GA") + 1, "ga_cents_rank": oc.index("GA") + 1})
    A["q221"]["sentence"] = (("Yes" if g["south_bill"] > g["neng_bill"] else "Not quite, but nearly") + f": over 2025 a home in the South paid ${g['south_bill']:,.0f} for electricity at {g['south_cents']:.1f} cents a kWh, a home in New England ${g['neng_bill']:,.0f} at {g['neng_cents']:.1f} cents. "
                             f"New England's kilowatt-hour cost {g['neng_over_south_cents']:.1f} times as much, but the Southern home used {g['south_mwh_home'] / g['neng_mwh_home']:.1f} times as much ({g['south_mwh_home']:.1f} MWh against {g['neng_mwh_home']:.1f}), "
                             f"so its bill came to {g['south_over_neng_bill'] * 100:.0f}% of New England's. The largest bills: {ob[0]} (${g[ob[0] + '_bill']:,.0f}), {ob[1]}, {ob[2]}; the smallest, {ob[-1]} (${g[ob[-1] + '_bill']:,.0f}).")

    # ---------------- q224: homes' kilowatt-hour against factories' (January to the newest month, 2026)
    m26e = [f"2026-{mm:02d}" for mm in range(1, lme + 1)]
    rows = []; spec = []; have4 = []
    for s_ in ["US"] + STATES:
        if not all((s_, c_, m_) in SAL and (s_, c_, m_) in PRI for c_ in ("RES", "COM", "IND") for m_ in m26e):
            continue
        have4.append(s_)
        for c_ in ("RES", "COM", "IND"):
            for m_ in m26e:
                a_, p0 = SAL[(s_, c_, m_)], PRI[(s_, c_, m_)]
                rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"{s_}_{c_}_mwh", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"{s_}_{c_}_p", m_)]
            spec += [["sum", f"{s_}_{c_}_mwh", f"{s_}_{c_}_mwh"], ["mean", f"{s_}_{c_}_pmean", f"{s_}_{c_}_p"]]
        spec += [["ratio", f"{s_}_res_over_ind_plain", f"{s_}_RES_pmean", f"{s_}_IND_pmean"]]
    f = answer("q224", "How much more does a home pay for a kilowatt-hour than a factory does?", "", spec, rows, [T1, T8],
               f"EIA-861M, January to {MON[lme - 1]} 2026: average price (USD per MWh) of the residential, commercial and industrial sectors, each state, DC and the US, "
               "weighted by the sector's own monthly sales (each price weighted like its own buyers' purchases), and the plain mean of the months beside it. "
               "The industrial sector is EIA's: factories, mines and other industry; many buy at high voltage, without the local wires a home needs.")
    g = A["q224"]["figures"]
    for s_ in have4:
        for c_ in ("RES", "COM", "IND"):
            g[f"{s_}_{c_}_w"] = wmean([(PRI[(s_, c_, m_)].value, SAL[(s_, c_, m_)].value) for m_ in m26e])
        g[f"{s_}_res_over_ind"] = g[f"{s_}_RES_w"] / g[f"{s_}_IND_w"]; g[f"{s_}_res_over_com"] = g[f"{s_}_RES_w"] / g[f"{s_}_COM_w"]
    st4 = [s_ for s_ in have4 if s_ != "US"]
    o4 = sorted(st4, key=lambda s_: -g[f"{s_}_res_over_ind"])
    g.update({"states_held": len(st4), "order": o4, "months": lme, "n_over_2": sum(1 for s_ in st4 if g[f"{s_}_res_over_ind"] >= 2), "n_home_cheaper": sum(1 for s_ in st4 if g[f"{s_}_res_over_ind"] < 1)})
    A["q224"]["sentence"] = (f"January to {MON[lme - 1]} 2026 a US home paid {g['US_RES_w'] / 10:.1f} cents a kWh and a factory {g['US_IND_w'] / 10:.1f}: {g['US_res_over_ind']:.1f} times as much (businesses {g['US_COM_w'] / 10:.1f} cents). "
                             f"The gap is widest in {o4[0]} ({g[o4[0] + '_res_over_ind']:.1f} times), {o4[1]} and {o4[2]}, narrowest in {o4[-1]} ({g[o4[-1] + '_res_over_ind']:.1f}); homes pay at least twice the factory price in {g['n_over_2']} of {len(st4)} states.")

    # ---------------- q225: Texas homes' price against ERCOT's wholesale price
    T9, T10 = "ercot_hub_prices_daily", "eia930_daily_demand"
    hp = read(T9, usecols=["entity", "variable", "ts_utc", "value"])
    hp = hp[(hp.entity == "ercot:HB_BUSAVG") & (hp.variable == "rt_mean")].assign(d=lambda x: x.ts_utc.str[:10]).drop_duplicates("d").set_index("d")
    dd = read(T10, usecols=["entity", "variable", "ts_utc", "value"])
    dd = dd.assign(d=dd.ts_utc.str[:10])
    de = dd[dd.entity == "eia930:ERCO"].drop_duplicates("d").set_index("d")
    rows = []; spec = []; yrs5 = []
    for y in (2024, 2025, 2026):
        days = [d_.strftime("%Y-%m-%d") for d_ in pd.date_range(f"{y}-01-01", (pd.Timestamp(f"{y}-{lme:02d}-01") + pd.offsets.MonthEnd(0)).strftime("%Y-%m-%d"))]
        ms = [f"{y}-{mm:02d}" for mm in range(1, lme + 1)]
        if not all(d_ in hp.index and d_ in de.index for d_ in days) or not all(("TX", "RES", m_) in PRI and ("TX", "RES", m_) in SAL for m_ in ms):
            continue
        yrs5.append(y)
        for d_ in days:
            rows += [row(T9, "ercot:HB_BUSAVG", "rt_mean", hp.loc[d_].ts_utc, hp.loc[d_].value, f"w{y}", d_), row(T10, "eia930:ERCO", "demand_mwh", de.loc[d_].ts_utc, de.loc[d_].value, f"l{y}", d_)]
        for m_ in ms:
            a_, p0 = SAL[("TX", "RES", m_)], PRI[("TX", "RES", m_)]
            rows += [row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"s{y}", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"p{y}", m_)]
        spec += [["mean", f"whole_plain_{y}", f"w{y}"], ["mean", f"home_plain_{y}", f"p{y}"], ["share", f"share_plain_{y}", f"whole_plain_{y}", f"home_plain_{y}"]]
    f = answer("q225", "Of what a Texan household pays for a kilowatt-hour, how much is the wholesale power itself?", "", spec, rows, [T8, T1, T9, T10],
               f"January to {MON[lme - 1]} of each year: EIA's average residential price in Texas (USD per MWh), weighted by Texas homes' monthly sales (EIA-861M); "
               "ERCOT's real-time hub average price (HB_BUSAVG), each day's mean, weighted by ERCOT's daily demand (EIA-930, ERCO), so both are weighted by what is bought. "
               "Texas's residential price covers the whole state, about a tenth of which is outside ERCOT; the wholesale price is the hub average, not any one home's node; ERCOT's days are Central and EIA's Eastern. "
               "Plain means beside them. The rest of the bill is wires, the retailer's costs and margin, and charges the table does not divide.")
    g = A["q225"]["figures"]
    for y in yrs5:
        days = [r["label"] for r in rows if r["role"] == f"w{y}"]
        g[f"whole_w_{y}"] = wmean([(hp.loc[d_].value, de.loc[d_].value) for d_ in days])
        g[f"home_w_{y}"] = wmean([(PRI[("TX", "RES", f"{y}-{mm:02d}")].value, SAL[("TX", "RES", f"{y}-{mm:02d}")].value) for mm in range(1, lme + 1)])
        g[f"share_w_{y}"] = g[f"whole_w_{y}"] / g[f"home_w_{y}"] * 100
    g.update({"years": yrs5, "months": lme})
    A["q225"]["sentence"] = (f"About {g['share_w_2026']:.0f}%: January to {MON[lme - 1]} 2026 Texas homes paid {g['home_w_2026'] / 10:.1f} cents a kWh, while ERCOT's wholesale power averaged {g['whole_w_2026'] / 10:.1f} cents, weighted by demand. "
                             f"In the same months of 2025 it was {g['share_w_2025']:.0f}% ({g['whole_w_2025'] / 10:.1f} of {g['home_w_2025'] / 10:.1f} cents), in 2024 {g['share_w_2024']:.0f}%. The rest is wires, the retailer and charges the tables do not divide.")

    # ================= gas by state: prices, consumption, heat content
    T4, T5, T6 = "eia_gas_prices_state_monthly", "eia_gas_consumption_state_monthly", "eia_gas_heat_content_monthly"
    gp = read(T4, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    gc = read(T5, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    hc = read(T6, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    GP = {(r.entity, r.m): r for r in gp[gp.entity.str.startswith("eia_gas_price:PRS:")].itertuples()}
    GV = {(r.entity, r.m): r for r in gc[gc.entity.str.startswith("eia_gas_consumption:VRS:")].itertuples()}
    HC = {(r.entity, r.m): r for r in hc.itertuples()}
    lmg = max(int(m_[5:7]) for (e_, m_) in GP if e_ == "eia_gas_price:PRS:NUS" and m_[:4] == "2026")
    code = {s_: f"S{s_}" for s_ in STATES}; code["US"] = "NUS"

    # ---------------- q222: homes' gas price by state, 2026 against 2025
    rows = []; spec = []; have2 = []
    for s_ in ["US"] + STATES:
        ep_, ev_ = f"eia_gas_price:PRS:{code[s_]}", f"eia_gas_consumption:VRS:{code[s_]}"
        ms = [f"{y}-{mm:02d}" for y in (2025, 2026) for mm in range(1, lmg + 1)]
        if not all((ep_, m_) in GP and (ev_, m_) in GV for m_ in ms):
            continue
        have2.append(s_)
        for m_ in ms:
            a_, b_ = GP[(ep_, m_)], GV[(ev_, m_)]
            rows += [row(T4, ep_, a_.variable, a_.ts_utc, a_.value, f"{s_}_p{m_[:4]}", m_), row(T5, ev_, b_.variable, b_.ts_utc, b_.value, f"{s_}_v{m_[:4]}", m_)]
        spec += [["mean", f"{s_}_plain_2026", f"{s_}_p2026"], ["mean", f"{s_}_plain_2025", f"{s_}_p2025"], ["pct", f"{s_}_plain_pct", f"{s_}_plain_2026", f"{s_}_plain_2025"]]
    f = answer("q222", "In which state did homes' natural gas get dearer fastest this year, and did it get cheaper anywhere?", "", spec, rows, [T4, T5],
               f"EIA natural gas prices delivered to residential consumers (USD per thousand cubic feet), January to {MON[lmg - 1]} 2026 against the same months of 2025, each state with every month of both years "
               "(EIA withholds some), weighted by homes' monthly consumption in that state (MMcf), so a winter month counts for more; the plain mean of the months beside it. Before inflation.")
    g = A["q222"]["figures"]
    for s_ in have2:
        for y in (2025, 2026):
            g[f"{s_}_w_{y}"] = wmean([(GP[(f"eia_gas_price:PRS:{code[s_]}", f"{y}-{mm:02d}")].value, GV[(f"eia_gas_consumption:VRS:{code[s_]}", f"{y}-{mm:02d}")].value) for mm in range(1, lmg + 1)])
        g[f"{s_}_w_pct"] = (g[f"{s_}_w_2026"] / g[f"{s_}_w_2025"] - 1) * 100
    st2 = [s_ for s_ in have2 if s_ != "US"]
    o2 = sorted(st2, key=lambda s_: -g[f"{s_}_w_pct"])
    fell = [s_ for s_ in o2 if g[f"{s_}_w_pct"] < 0]
    g.update({"states_held": len(st2), "order": o2, "fell": fell, "n_fell": len(fell), "n_up_20": sum(1 for s_ in st2 if g[f"{s_}_w_pct"] >= 20), "months": lmg,
              "dearest_2026": max(st2, key=lambda s_: g[f"{s_}_w_2026"]), "cheapest_2026": min(st2, key=lambda s_: g[f"{s_}_w_2026"])})
    A["q222"]["sentence"] = (f"Homes' gas rose fastest in {o2[0]} ({g[o2[0] + '_w_pct']:+.0f}%, to ${g[o2[0] + '_w_2026']:.2f} a thousand cubic feet), then {o2[1]} ({g[o2[1] + '_w_pct']:+.0f}%) and {o2[2]} ({g[o2[2] + '_w_pct']:+.0f}%), January to {MON[lmg - 1]} 2026 on 2025, weighted by homes' use; "
                             + (f"it fell in {len(fell)} state{'s' if len(fell) != 1 else ''} ({', '.join(fell)}; most in {fell[-1]}, {g[fell[-1] + '_w_pct']:+.0f}%). " if fell else "it fell in none of the states held. ")
                             + f"The US: {g['US_w_pct']:+.0f}%, to ${g['US_w_2026']:.2f}. {len(st2)} states held.")

    # ---------------- q223: a unit of heat from gas against electricity, by state, 2026
    rows = []; spec = []; have3 = []
    ms = [f"2026-{mm:02d}" for mm in range(1, lmg + 1)]
    for s_ in ["US"] + STATES:
        ep_, ev_, eh_ = f"eia_gas_price:PRS:{code[s_]}", f"eia_gas_consumption:VRS:{code[s_]}", f"eia_gas_heat_content:NGA_EPG0_VGTH_{code[s_]}_BTUCF"
        if not all((ep_, m_) in GP and (ev_, m_) in GV and (eh_, m_) in HC and (s_, "RES", m_) in PRI and (s_, "RES", m_) in SAL for m_ in ms):
            continue
        have3.append(s_)
        for m_ in ms:
            a_, b_, h_, p0, s0 = GP[(ep_, m_)], GV[(ev_, m_)], HC[(eh_, m_)], PRI[(s_, "RES", m_)], SAL[(s_, "RES", m_)]
            rows += [row(T4, ep_, a_.variable, a_.ts_utc, a_.value, f"{s_}_gp", m_), row(T5, ev_, b_.variable, b_.ts_utc, b_.value, f"{s_}_gv", m_),
                     row(T6, eh_, "heat_content", h_.ts_utc, h_.value, f"{s_}_hc", m_), row(T8, p0.entity, "retail_price", p0.ts_utc, p0.value, f"{s_}_ep", m_),
                     row(T1, s0.entity, "retail_sales", s0.ts_utc, s0.value, f"{s_}_es", m_)]
        spec += [["mean", f"{s_}_hc_mean", f"{s_}_hc"], ["mean", f"{s_}_gp_plain", f"{s_}_gp"], ["mean", f"{s_}_ep_plain", f"{s_}_ep"]]
    f = answer("q223", "Is it cheaper to heat a home with gas or with electricity, counted for the same amount of heat?", "", spec, rows, [T4, T5, T6, T8, T1],
               f"January to {MON[lmg - 1]} 2026, each state with every month held: homes' gas price (USD per thousand cubic feet) over the gas's heat content that month (EIA, Btu per cubic foot), "
               "weighted by homes' gas consumption; homes' electricity price (USD per MWh) over 3.412 MMBtu a MWh, weighted by homes' electricity sales. Both are dollars per million Btu delivered to the home. "
               "That is energy bought, not heat in the room: the tables hold no efficiency of furnaces or heat pumps, and a heat pump gives several units of heat for each unit of electricity it uses, so the ratio below is not the cost of heating.")
    g = A["q223"]["figures"]
    for s_ in have3:
        e_ = f"eia_gas_price:PRS:{code[s_]}"; v_ = f"eia_gas_consumption:VRS:{code[s_]}"; h_ = f"eia_gas_heat_content:NGA_EPG0_VGTH_{code[s_]}_BTUCF"
        gas_usd = sum(GP[(e_, m_)].value * GV[(v_, m_)].value for m_ in ms); gas_mmbtu = sum(GV[(v_, m_)].value * HC[(h_, m_)].value / 1000 for m_ in ms)
        el_usd = sum(PRI[(s_, "RES", m_)].value * SAL[(s_, "RES", m_)].value for m_ in ms); el_mmbtu = sum(SAL[(s_, "RES", m_)].value * MWH_MMBTU for m_ in ms)
        g[f"{s_}_gas_mmbtu"] = gas_usd / gas_mmbtu; g[f"{s_}_el_mmbtu"] = el_usd / el_mmbtu; g[f"{s_}_el_over_gas"] = g[f"{s_}_el_mmbtu"] / g[f"{s_}_gas_mmbtu"]
    st3 = [s_ for s_ in have3 if s_ != "US"]
    o3 = sorted(st3, key=lambda s_: -g[f"{s_}_el_over_gas"])
    g.update({"states_held": len(st3), "order": o3, "n_el_cheaper": sum(1 for s_ in st3 if g[f"{s_}_el_over_gas"] < 1), "months": lmg})
    A["q223"]["sentence"] = (f"Counted per unit of energy bought, gas was cheaper in all {len(st3)} states held: January to {MON[lmg - 1]} 2026 a US home paid ${g['US_gas_mmbtu']:.2f} per million Btu of gas and ${g['US_el_mmbtu']:.2f} of electricity, {g['US_el_over_gas']:.1f} times as much. "
                             if g["n_el_cheaper"] == 0 else
                             f"Counted per unit of energy bought, electricity was cheaper in {g['n_el_cheaper']} of {len(st3)} states. ") + \
        (f"The gap is widest in {o3[0]} ({g[o3[0] + '_el_over_gas']:.1f} times) and narrowest in {o3[-1]} ({g[o3[-1] + '_el_over_gas']:.1f}). "
         "A heat pump turns one unit of electricity into several units of heat, which the tables do not hold, so this is not the cost of heating.")

    # ---------------- q233: gas shipped abroad by sea against all homes' gas
    T11 = "eia_gas_trade_monthly"
    gt = read(T11, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    lng = gt[gt.entity == "eia:N9133US2"].drop_duplicates("m").set_index("m")
    vr = {m_: GV[("eia_gas_consumption:VRS:NUS", m_)] for (e_, m_) in GV if e_ == "eia_gas_consumption:VRS:NUS"}
    rows = []; spec = []; yrs33 = []
    for y in range(2016, 2026):
        ms = [f"{y}-{mm:02d}" for mm in range(1, 13)]
        if all(m_ in lng.index and m_ in vr for m_ in ms):
            yrs33.append(y)
            for m_ in ms:
                rows += [row(T11, "eia:N9133US2", "export_volume", lng.loc[m_].ts_utc, lng.loc[m_].value, f"l{y}", m_), row(T5, "eia_gas_consumption:VRS:NUS", vr[m_].variable, vr[m_].ts_utc, vr[m_].value, f"h{y}", m_)]
            spec += [["sum", f"lng_{y}", f"l{y}"], ["sum", f"home_{y}", f"h{y}"], ["ratio", f"lng_over_home_{y}", f"lng_{y}", f"home_{y}"]]
    ms = [f"2026-{mm:02d}" for mm in range(1, lmg + 1)]
    for y in (2025, 2026):
        for m_ in [f"{y}-{mm:02d}" for mm in range(1, lmg + 1)]:
            rows += [row(T11, "eia:N9133US2", "export_volume", lng.loc[m_].ts_utc, lng.loc[m_].value, f"lj{y}", m_), row(T5, "eia_gas_consumption:VRS:NUS", vr[m_].variable, vr[m_].ts_utc, vr[m_].value, f"hj{y}", m_)]
        spec += [["sum", f"lng_jan_{y}", f"lj{y}"], ["sum", f"home_jan_{y}", f"hj{y}"], ["ratio", f"lng_over_home_jan_{y}", f"lng_jan_{y}", f"home_jan_{y}"]]
    f = answer("q233", "Does the US ship more natural gas abroad by sea than all its homes burn?", "", spec, rows, [T11, T5],
               f"EIA: liquefied natural gas exports, US total (N9133US2, million cubic feet as gas), against natural gas delivered to residential consumers, US (MMcf). Each full year 2016 to 2025, and January to {MON[lmg - 1]} of 2025 and 2026 "
               "(home consumption is held to that month). January to July holds the winter months, when homes burn most, so the part year favours homes.")
    g = A["q233"]["figures"]
    first = next((y for y in yrs33 if f[f"lng_over_home_{y}"] > 1), None)
    g.update({"years": yrs33, "first_year_lng_more": first, "months": lmg})
    A["q233"]["sentence"] = (f"Yes: in 2025 the US shipped {f['lng_2025'] / 1e6:.2f} trillion cubic feet of gas abroad as LNG, {f['lng_over_home_2025']:.2f} times the {f['home_2025'] / 1e6:.2f} trillion all its homes burned; "
                             + (f"the first year it shipped more was {first}. " if first else "")
                             + f"In 2016 it was {f['lng_over_home_2016']:.2f} times. January to {MON[lmg - 1]} 2026, winter included: {f['lng_jan_2026'] / 1e6:.2f} trillion abroad against {f['home_jan_2026'] / 1e6:.2f} trillion in homes ({f['lng_over_home_jan_2026']:.2f} times).")

    # ================= AX. The winter grid
    # ---------------- q226: Christmas Eve against Christmas Day, lower 48
    du = dd[dd.entity == "eia930:US48"].drop_duplicates("d").set_index("d")
    rows = []; spec = []; yrs6 = []
    for y in range(2019, 2026):
        days = [f"{y}-12-{dd_:02d}" for dd_ in range(1, 26)]
        if not all(d_ in du.index for d_ in days):
            continue
        yrs6.append(y)
        for d_ in days:
            role = f"eve{y}" if d_.endswith("12-24") else f"day{y}" if d_.endswith("12-25") else f"ord{y}"
            rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, role, d_))
        spec += [["val", f"eve_{y}", f"eve{y}"], ["val", f"day_{y}", f"day{y}"], ["pct", f"day_vs_eve_{y}", f"day_{y}", f"eve_{y}"], ["mean", f"ord_mean_{y}", f"ord{y}"]]
    for dd_ in range(26, 32):
        d_ = f"2025-12-{dd_:02d}"
        rows.append(row(T10, "eia930:US48", "demand_mwh", du.loc[d_].ts_utc, du.loc[d_].value, "after2025", d_))
    spec += [["min", "after_min_2025", "after2025"], ["max", "after_max_2025", "after2025"]]
    f = answer("q226", "Did the lower 48 use more electricity on Christmas Eve or on Christmas Day last year?", "", spec, rows, [T10],
               "EIA-930, demand of the lower 48 states (EIA's US48), MWh over EIA's Eastern day, 24 and 25 December of each year 2019 to 2025, against an ordinary December day: the median of 1 to 23 December "
               "(the mean of those days beside it). The days of the week differ from year to year.")
    g = A["q226"]["figures"]
    for y in yrs6:
        od = [du.loc[f"{y}-12-{dd_:02d}"].value for dd_ in range(1, 24)]
        g[f"ord_med_{y}"] = median(od); g[f"eve_vs_ord_{y}"] = (f[f"eve_{y}"] / g[f"ord_med_{y}"] - 1) * 100; g[f"day_vs_ord_{y}"] = (f[f"day_{y}"] / g[f"ord_med_{y}"] - 1) * 100
        g[f"eve_dow_{y}"] = pd.Timestamp(f"{y}-12-24").day_name()
    more = [y for y in yrs6 if f[f"eve_{y}"] > f[f"day_{y}"]]
    g.update({"years": yrs6, "n_eve_more": len(more), "years_eve_more": more})
    A["q226"]["sentence"] = (f"On Christmas Eve: on 24 December 2025 the lower 48 used {f['eve_2025'] / 1e6:.2f} million MWh, on Christmas Day {f['day_2025'] / 1e6:.2f} million ({f['day_vs_eve_2025']:+.1f}%). "
                             if f["eve_2025"] > f["day_2025"] else
                             f"On Christmas Day: on 25 December 2025 the lower 48 used {f['day_2025'] / 1e6:.2f} million MWh, on Christmas Eve {f['eve_2025'] / 1e6:.2f} million. ") + \
        (f"Against an ordinary December day ({g['ord_med_2025'] / 1e6:.2f} million): Eve {g['eve_vs_ord_2025']:+.1f}%, Day {g['day_vs_ord_2025']:+.1f}%. Christmas Eve used more in {len(more)} of the {len(yrs6)} years {yrs6[0]} to {yrs6[-1]}.")

    # ---------------- q227: coal on last winter's coldest day
    T12, T13 = "noaa_cpc_degree_days_daily", "eia930_region_fuel_hourly"
    cd = read(T12, usecols=["entity", "variable", "ts_utc", "value"])
    cd = cd[(cd.entity == "cpc_dd:conus") & (cd.variable == "hdd")].assign(d=lambda x: x.ts_utc.str[:10])
    cd = cd[(cd.d >= "2025-12-01") & (cd.d <= "2026-02-28")].drop_duplicates("d").sort_values(["value", "d"])
    assert len(cd) == 90, len(cd)
    coldest = cd.iloc[-1]; mids = [cd.iloc[44], cd.iloc[45]]
    parts = []
    lo = (pd.Timestamp("2025-12-01", tz=ET)).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ"); hi = (pd.Timestamp("2026-03-01", tz=ET)).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
    for ch in read(T13, usecols=["entity", "variable", "ts_utc", "value"], chunks=True):
        parts.append(ch[(ch.ts_utc >= lo) & (ch.ts_utc < hi)])
    rf = pd.concat(parts)
    rf["day"] = pd.to_datetime(rf.ts_utc, utc=True).dt.tz_convert(ET).dt.strftime("%Y-%m-%d")
    pick = {coldest.d: "cold"}
    for mrow in mids:
        pick[mrow.d] = "ord"
    allreg = sorted(rf.entity.unique()); nvar = rf.variable.nunique()
    def complete(d_):
        x_ = rf[rf.day == d_]; c_ = x_.groupby(["entity", "variable"]).size()
        return {e_ for e_ in allreg if len(c_.get(e_, [])) == nvar and c_[e_].min() == 24 and c_[e_].max() == 24}
    regs = sorted(set.intersection(*[complete(d_) for d_ in pick]))
    gone = [e_.split(":")[1] for e_ in allreg if e_ not in regs]
    assert len(regs) >= 12, regs
    rows = [row(T12, "cpc_dd:conus", "hdd", r.ts_utc, r.value, "hdd_all", r.d) for r in cd.itertuples()]
    rows += [row(T12, "cpc_dd:conus", "hdd", coldest.ts_utc, coldest.value, "hdd_cold", coldest.d)] + [row(T12, "cpc_dd:conus", "hdd", mrow.ts_utc, mrow.value, "hdd_ord", mrow.d) for mrow in mids]
    x = rf[rf.day.isin(pick) & rf.entity.isin(regs)]
    for r in x.itertuples():
        k = pick[r.day]
        rows.append(row(T13, r.entity, r.variable, r.ts_utc, r.value, f"all_{k}", r.day))
        if r.variable == "net_generation_coal_mw":
            rows.append(row(T13, r.entity, r.variable, r.ts_utc, r.value, f"coal_{k}", r.day))
        if r.variable == "net_generation_natural_gas_mw":
            rows.append(row(T13, r.entity, r.variable, r.ts_utc, r.value, f"gas_{k}", r.day))
    spec = [["max", "hdd_max", "hdd_all"], ["val", "hdd_cold", "hdd_cold"], ["mean", "hdd_ord", "hdd_ord"],
            ["sum", "coal_cold_mwh", "coal_cold"], ["sum", "all_cold_mwh", "all_cold"], ["share", "coal_cold_pct", "coal_cold_mwh", "all_cold_mwh"],
            ["sum", "coal_ord2_mwh", "coal_ord"], ["sum", "all_ord2_mwh", "all_ord"], ["share", "coal_ord_pct", "coal_ord2_mwh", "all_ord2_mwh"],
            ["scale", "coal_ord_mwh", "coal_ord2_mwh", 0.5], ["pct", "coal_mwh_pct", "coal_cold_mwh", "coal_ord_mwh"],
            ["sum", "gas_cold_mwh", "gas_cold"], ["share", "gas_cold_pct", "gas_cold_mwh", "all_cold_mwh"], ["sum", "gas_ord2_mwh", "gas_ord"], ["share", "gas_ord_pct", "gas_ord2_mwh", "all_ord2_mwh"],
            ["scale", "all_ord_mwh", "all_ord2_mwh", 0.5], ["pct", "all_mwh_pct", "all_cold_mwh", "all_ord_mwh"]]
    f = answer("q227", "On last winter's coldest day, how much of the country's power came from coal, against an ordinary winter day?", "", spec, rows, [T12, T13],
               f"The coldest day is the one with the most heating degree days in NOAA CPC's population-weighted figure for the contiguous US (CONUS), 1 December 2025 to 28 February 2026: {coldest.d}. "
               f"The ordinary winter day is the median of those 90 days: the 45th and 46th by degree days ({mids[0].d} and {mids[1].d}), their mean. "
               f"Generation: EIA-930, net generation by fuel, hourly, summed over Eastern days, the {len(regs)} of its {len(allreg)} lower-48 regions with every hour on all three days "
               f"({', '.join(gone) if gone else 'none'} left out of all three: {'the Carolinas have no rows on the coldest day' if gone == ['CAR'] else 'hours missing'}); all fuels in the table, storage included.")
    g = A["q227"]["figures"]
    g.update({"cold_day": coldest.d, "ord_days": [mids[0].d, mids[1].d], "regions_used": [e_.split(":")[1] for e_ in regs], "regions_left_out": gone})
    A["q227"]["sentence"] = (f"On {pd.Timestamp(coldest.d).day} {pd.Timestamp(coldest.d).month_name()} {coldest.d[:4]}, last winter's coldest day ({f['hdd_cold']:.0f} heating degree days, against {f['hdd_ord']:.0f} on an ordinary winter day), "
                             f"coal made {f['coal_cold_pct']:.1f}% of the lower 48's power, against {f['coal_ord_pct']:.1f}% on an ordinary day: {f['coal_mwh_pct']:.0f}% more coal power, while all power rose {f['all_mwh_pct']:.0f}%. "
                             f"Gas made {f['gas_cold_pct']:.1f}%, against {f['gas_ord_pct']:.1f}%. ({len(regs)} of {len(allreg)} regions: the Carolinas report nothing for that day.)" if gone == ["CAR"] else f"Gas made {f['gas_cold_pct']:.1f}%, against {f['gas_ord_pct']:.1f}%.")

    # ---------------- q228: which states lean most on gas in winter (EIA-923 by state)
    T14 = "state_generation_mix_monthly"
    sg = read(T14, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    sg = sg.assign(st=sg.entity.str.split(":").str[1])
    W = ["2025-12", "2026-01", "2026-02"]; S = ["2025-06", "2025-07", "2025-08"]
    SG = {(r.st, r.variable, r.m): r for r in sg[sg.m.isin(W + S)].itertuples()}
    vars8 = sorted(sg[sg.m.isin(W + S)].variable.unique())
    rows = []; spec = []; have8 = []
    for s_ in ["US"] + STATES:
        if not all((s_, "net_generation_natural_gas_mwh", m_) in SG for m_ in W + S):
            continue
        have8.append(s_)
        for m_ in W + S:
            k = "w" if m_ in W else "s"
            for v_ in vars8:
                if (s_, v_, m_) in SG:
                    r = SG[(s_, v_, m_)]
                    rows.append(row(T14, r.entity, v_, r.ts_utc, r.value, f"{s_}_all_{k}", m_))
                    if v_ == "net_generation_natural_gas_mwh":
                        rows.append(row(T14, r.entity, v_, r.ts_utc, r.value, f"{s_}_gas_{k}", m_))
        spec += [["sum", f"{s_}_gas_w", f"{s_}_gas_w"], ["sum", f"{s_}_all_w", f"{s_}_all_w"], ["share", f"{s_}_gas_w_pct", f"{s_}_gas_w", f"{s_}_all_w"],
                 ["sum", f"{s_}_gas_s", f"{s_}_gas_s"], ["sum", f"{s_}_all_s", f"{s_}_all_s"], ["share", f"{s_}_gas_s_pct", f"{s_}_gas_s", f"{s_}_all_s"],
                 ["diff", f"{s_}_pts", f"{s_}_gas_w_pct", f"{s_}_gas_s_pct"]]
    f = answer("q228", "Which part of the country leans most on natural gas for its power in winter?", "", spec, rows, [T14],
               "EIA-923 net generation by state and grouped source (the ERW's state generation mix), MWh: winter is December 2025 to February 2026, summer June to August 2025. "
               "Gas's share of all the generation in the state, which counts power made in the state, not power used there (a state that imports power can lean on gas made next door).")
    g = A["q228"]["figures"]
    st8 = [s_ for s_ in have8 if s_ != "US"]
    o8 = sorted(st8, key=lambda s_: -f[f"{s_}_gas_w_pct"]); o8p = sorted(st8, key=lambda s_: -f[f"{s_}_pts"])
    g.update({"states_held": len(st8), "order_winter": o8, "order_rise": o8p, "n_winter_more": sum(1 for s_ in st8 if f[f"{s_}_pts"] > 0), "n_over_half_winter": sum(1 for s_ in st8 if f[f"{s_}_gas_w_pct"] > 50)})
    A["q228"]["sentence"] = (f"Last winter gas made the largest share of the power in {o8[0]} ({f[o8[0] + '_gas_w_pct']:.0f}%), {o8[1]} ({f[o8[1] + '_gas_w_pct']:.0f}%) and {o8[2]} ({f[o8[2] + '_gas_w_pct']:.0f}%); over half in {g['n_over_half_winter']} states. "
                             f"But in most states gas's share is higher in summer: it rose from summer to winter in {g['n_winter_more']} of {len(st8)}, most in {o8p[0]} ({f[o8p[0] + '_pts']:+.0f} points). "
                             f"The US: {f['US_gas_w_pct']:.0f}% in winter, {f['US_gas_s_pct']:.0f}% in summer.")

    # ---------------- q229: carbon intensity by month, lower 48
    T15 = "carbon_intensity_monthly"
    ci = read(T15, usecols=["entity", "variable", "ts_utc", "value"])
    ci = ci[(ci.entity == "eia930:US48") & (ci.variable == "intensity_generation")].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    rows = []; spec = []; yrs9 = []
    for y in range(2019, 2026):
        ms = [f"{y}-{mm:02d}" for mm in range(1, 13)]
        if not all(m_ in ci.index for m_ in ms):
            continue
        yrs9.append(y)
        for m_ in ms:
            mm = int(m_[5:7]); k = "w" if mm in (1, 2, 12) else "s" if mm in (6, 7, 8) else "o"
            rows.append(row(T15, "eia930:US48", "intensity_generation", ci.loc[m_].ts_utc, ci.loc[m_].value, f"{k}{y}", m_))
            rows.append(row(T15, "eia930:US48", "intensity_generation", ci.loc[m_].ts_utc, ci.loc[m_].value, f"all{y}", m_))
        spec += [["mean", f"winter_{y}", f"w{y}"], ["mean", f"summer_{y}", f"s{y}"], ["pct", f"w_vs_s_{y}", f"winter_{y}", f"summer_{y}"],
                 ["argmax", f"dirtiest_{y}", f"all{y}"], ["argmin", f"cleanest_{y}", f"all{y}"], ["max", f"max_{y}", f"all{y}"], ["min", f"min_{y}", f"all{y}"]]
    f = answer("q229", "Is a unit of the country's electricity dirtier in winter than in summer?", "", spec, rows, [T15],
               "The ERW's carbon intensity of the lower 48's generation (EIA-930: CO2 emitted by generation over net generation), kg CO2 a MWh, a month, each full year 2019 to 2025. "
               "Winter is January, February and December of the same calendar year; summer June to August; the plain mean of the months.")
    g = A["q229"]["figures"]
    wins = [y for y in yrs9 if f[f"w_vs_s_{y}"] > 0]
    g.update({"years": yrs9, "n_winter_dirtier": len(wins), "years_winter_dirtier": wins})
    A["q229"]["sentence"] = (f"In 2025, {'yes' if f['w_vs_s_2025'] > 0 else 'no'}: the lower 48's power averaged {f['winter_2025']:.0f} kg of CO2 a MWh in winter months and {f['summer_2025']:.0f} in summer ({f['w_vs_s_2025']:+.0f}%). "
                             f"The dirtiest month was {MON[int(f['dirtiest_2025'][5:7]) - 1]} ({f['max_2025']:.0f}), the cleanest {MON[int(f['cleanest_2025'][5:7]) - 1]} ({f['min_2025']:.0f}). "
                             + (f"Winter was dirtier than summer in {len(wins)} of the {len(yrs9)} years {yrs9[0]} to {yrs9[-1]}." if wins else f"Winter months were not dirtier than summer ones in any of the {len(yrs9)} years {yrs9[0]} to {yrs9[-1]}."))

    # ---------------- q230: December's sun, 2025 against 2020
    sus = sg[(sg.st == "US") & (sg.variable == "net_generation_solar_mwh")].drop_duplicates("m").set_index("m")
    sco = sg[(sg.st == "US") & (sg.variable == "net_generation_coal_mwh")].drop_duplicates("m").set_index("m")
    rows = []; spec = []
    for m_ in [f"{y}-12" for y in range(2015, 2026)] + ["2025-06"]:
        rows.append(row(T14, "eia:US", "net_generation_solar_mwh", sus.loc[m_].ts_utc, sus.loc[m_].value, f"sol_{m_}", m_))
        spec.append(["val", f"sol_{m_.replace('-', '_')}", f"sol_{m_}"])
    rows.append(row(T14, "eia:US", "net_generation_coal_mwh", sco.loc["2025-12"].ts_utc, sco.loc["2025-12"].value, "coal_2025-12", "2025-12"))
    spec += [["val", "coal_2025_12", "coal_2025-12"], ["ratio", "dec25_over_dec20", "sol_2025_12", "sol_2020_12"], ["ratio", "dec25_over_jun25", "sol_2025_12", "sol_2025_06"],
             ["ratio", "dec25_over_dec15", "sol_2025_12", "sol_2015_12"], ["ratio", "sol_over_coal_dec25", "sol_2025_12", "coal_2025_12"]]
    f = answer("q230", "How much more electricity did the sun make in December 2025 than in December 2020?", "", spec, rows, [T14],
               "EIA-923 net generation, US, solar (utility-scale and the larger plants EIA counts monthly; rooftop panels are not in this table), MWh, each December 2015 to 2025 and June 2025; coal in December 2025 beside it. "
               "December 2025 is the newest December held.")
    A["q230"]["sentence"] = (f"{f['dec25_over_dec20']:.1f} times as much: {f['sol_2025_12'] / 1e6:.1f} million MWh in December 2025 against {f['sol_2020_12'] / 1e6:.1f} million in December 2020 "
                             f"(and {f['sol_2015_12'] / 1e6:.2f} million in December 2015). December's sun was {f['dec25_over_jun25'] * 100:.0f}% of June 2025's, and {f['sol_over_coal_dec25'] * 100:.0f}% of what coal made that December.")

    # ================= AY. Fuels, and across borders
    # ---------------- q231: gasoline in January against July
    T16 = "eia_product_supplied_monthly"
    ps = read(T16, usecols=["entity", "variable", "ts_utc", "value"])
    ps = ps[ps.entity == "eia_product_supplied:MGFUPUS2"].assign(m=lambda x: x.ts_utc.str[:7]).drop_duplicates("m").set_index("m")
    lmp = max(m_ for m_ in ps.index)
    rows = []; spec = []; yrs1 = []
    for y in range(2017, 2027):
        ms = [f"{y}-{mm:02d}" for mm in range(1, 13) if f"{y}-{mm:02d}" <= lmp]
        if f"{y}-01" not in ps.index or f"{y}-07" not in ps.index:
            continue
        yrs1.append(y)
        for m_ in ms:
            rows.append(row(T16, "eia_product_supplied:MGFUPUS2", "product_supplied_per_day", ps.loc[m_].ts_utc, ps.loc[m_].value, f"all{y}", m_))
        spec += [["val", f"jan_{y}", f"all{y}", ], ["argmin", f"low_{y}", f"all{y}"], ["argmax", f"high_{y}", f"all{y}"], ["min", f"min_{y}", f"all{y}"], ["max", f"max_{y}", f"all{y}"]]
    spec = [s for s in spec if s[0] != "val"]
    for y in yrs1:
        rows += [row(T16, "eia_product_supplied:MGFUPUS2", "product_supplied_per_day", ps.loc[f"{y}-01"].ts_utc, ps.loc[f"{y}-01"].value, f"jan{y}", f"{y}-01"),
                 row(T16, "eia_product_supplied:MGFUPUS2", "product_supplied_per_day", ps.loc[f"{y}-07"].ts_utc, ps.loc[f"{y}-07"].value, f"jul{y}", f"{y}-07")]
        spec += [["val", f"jan_{y}", f"jan{y}"], ["val", f"jul_{y}", f"jul{y}"], ["pct", f"jan_vs_jul_{y}", f"jan_{y}", f"jul_{y}"]]
    f = answer("q231", "How much less gasoline do Americans buy in January than in July?", "", spec, rows, [T16],
               f"EIA, product supplied of finished motor gasoline, US, thousand barrels a day (a month's daily average, so months of different lengths compare), January against July of each year 2017 to {lmp[:4]} "
               f"({lmp} the newest month held); the year's lowest and highest month among those held. Product supplied is EIA's measure of what is used. 2020 has the pandemic's spring.")
    g = A["q231"]["figures"]
    pcts = [f[f"jan_vs_jul_{y}"] for y in yrs1]
    lows = [y for y in yrs1 if f[f"low_{y}"][5:7] == "01" or (y < int(lmp[:4]) and f[f"low_{y}"][5:7] in ("01", "02"))]
    g.update({"years": yrs1, "mean_pct": sum(pcts) / len(pcts), "min_pct": min(pcts), "max_pct": max(pcts), "n_low_jan_feb": len(lows), "gal_per_bbl": 42,
              "gap_gal_day_2026": (f["jul_2026"] - f["jan_2026"]) * 1000 * 42 if "jul_2026" in f else None})
    A["q231"]["sentence"] = (f"About {-g['mean_pct']:.0f}% less: in January 2026 Americans used {f['jan_2026'] / 1e3:.2f} million barrels of gasoline a day, in July {f['jul_2026'] / 1e3:.2f} million ({f['jan_vs_jul_2026']:+.0f}%), "
                             f"{(f['jul_2026'] - f['jan_2026']) * 42 / 1e3:.0f} million more gallons a day in July. January was below July in {sum(1 for y in yrs1 if f[f'jan_vs_jul_{y}'] < 0)} of the {len(yrs1)} years 2017 to {yrs1[-1]}, by up to {-g['min_pct']:.0f}%"
                             + (("; in 2020, the pandemic's year, it was above." if [y for y in yrs1 if f[f'jan_vs_jul_{y}'] >= 0] == [2020] else f"; in {', '.join(str(y) for y in yrs1 if f[f'jan_vs_jul_{y}'] >= 0)} it was above.") if g['max_pct'] >= 0 else "."))

    # ---------------- q232: where imported crude comes from
    T17 = "eia_crude_imports_by_country"
    ci2 = read(T17, usecols=["entity", "variable", "ts_utc", "value"]).assign(m=lambda x: x.ts_utc.str[:7])
    lmc = max(m_ for m_ in ci2[ci2.entity == "eia:MCRIMUS2"].m)
    nmc = int(lmc[5:7])
    names = {"MCRIMUS2": "total", "MCRIMUSPG2": "gulf", "MCRIMUSCA2": "canada", "MCRIMUSMX2": "mexico", "MCRIMXX2": "opec", "MCRIMUSSA2": "saudi", "MCRIMIZ2": "iraq", "MCRIMUSVE2": "venezuela", "MCRIMUSBR2": "brazil", "MCRIMUSCO2": "colombia"}
    CI = {(r.entity, r.m): r for r in ci2[ci2.entity.isin([f"eia:{k}" for k in names])].itertuples()}
    rows = []; spec = []; yrs2 = []
    for y in range(2001, 2027):
        ms = [f"{y}-{mm:02d}" for mm in range(1, nmc + 1)]
        yrs2.append(y)
        for k, nm in names.items():
            e_ = f"eia:{k}"
            got = [m_ for m_ in ms if (e_, m_) in CI]
            for m_ in got:
                r = CI[(e_, m_)]; rows.append(row(T17, e_, "imports", r.ts_utc, r.value, f"{nm}{y}", m_))
            if got:
                spec.append(["sum", f"{nm}_sum_{y}", f"{nm}{y}"])
        for nm in names.values():
            if nm != "total" and any(s[1] == f"{nm}_sum_{y}" for s in spec):
                spec.append(["share", f"{nm}_pct_{y}", f"{nm}_sum_{y}", f"total_sum_{y}"])
    f = answer("q232", "Where does the crude oil the US imports come from: does most of it come from the Middle East?", "", spec, rows, [T17],
               f"EIA, US imports of crude oil by country of origin, thousand barrels a day, January to {MON[nmc - 1]} of each year 2001 to 2026 ({lmc} the newest month held). "
               "Shares are of the sum of the months' daily rates (months weigh alike). 'Persian Gulf' is EIA's own group (Bahrain, Iran, Iraq, Kuwait, Qatar, Saudi Arabia, the United Arab Emirates); a country with no imports in a month has no row, counted as none.")
    g = A["q232"]["figures"]
    g.update({"months": nmc, "total_kbd_2026": f["total_sum_2026"] / nmc, "years": yrs2,
              "canada_over_gulf_first": next(y for y in yrs2 if f[f"canada_pct_{y}"] > f[f"gulf_pct_{y}"]),
              "gulf_pct_max_year": max(yrs2, key=lambda y: f[f"gulf_pct_{y}"]), "canada_over_half_first": next((y for y in yrs2 if f[f"canada_pct_{y}"] > 50), None)})
    A["q232"]["sentence"] = (f"No: January to {MON[nmc - 1]} 2026, {f['canada_pct_2026']:.0f}% of the crude the US imported came from Canada and {f['mexico_pct_2026']:.0f}% from Mexico; the Persian Gulf gave {f['gulf_pct_2026']:.0f}% "
                             f"(Saudi Arabia {f['saudi_pct_2026']:.0f}%, Iraq {f['iraq_pct_2026']:.0f}%). In the same months of 2001 the Gulf gave {f['gulf_pct_2001']:.0f}% and Canada {f['canada_pct_2001']:.0f}%. "
                             f"Imports averaged {g['total_kbd_2026'] / 1e3:.1f} million barrels a day.")

    # ---------------- q234: the US share of the world's coal
    T18 = "eia_world_coal_annual"
    wc = read(T18, usecols=["entity", "variable", "ts_utc", "value"])
    wc = wc[wc.entity.isin(["eia_intl:USA:7", "eia_intl:WORL:7", "eia_intl:CHN:7", "eia_intl:IND:7"]) & (wc.variable == "production")].assign(y=lambda x: x.ts_utc.str[:4])
    yrs4 = sorted(set(wc[wc.entity == "eia_intl:USA:7"].y) & set(wc[wc.entity == "eia_intl:WORL:7"].y))
    rows = []; spec = []
    nm4 = {"eia_intl:USA:7": "us", "eia_intl:WORL:7": "world", "eia_intl:CHN:7": "china", "eia_intl:IND:7": "india"}
    for r in wc[wc.y.isin(yrs4)].itertuples():
        rows.append(row(T18, r.entity, "production", r.ts_utc, r.value, f"{nm4[r.entity]}{r.y}", r.y))
        if nm4[r.entity] == "us":
            rows.append(row(T18, r.entity, "production", r.ts_utc, r.value, "us_all", r.y))
    for y in yrs4:
        spec += [["val", f"us_{y}", f"us{y}"], ["val", f"world_{y}", f"world{y}"], ["share", f"us_pct_{y}", f"us_{y}", f"world_{y}"]]
    for y in ("2008", yrs4[-1]):
        spec += [["val", f"china_{y}", f"china{y}"], ["share", f"china_pct_{y}", f"china_{y}", f"world_{y}"], ["val", f"india_{y}", f"india{y}"], ["share", f"india_pct_{y}", f"india_{y}", f"world_{y}"]]
    spec += [["argmax", "us_peak_year", "us_all"], ["max", "us_peak", "us_all"]]
    f = answer("q234", "What share of the world's coal does the US mine now, against 2008?", "", spec, rows, [T18],
               f"EIA International Energy Statistics, coal production (all kinds, product 7), short tons, the United States, China, India and the world, each year {yrs4[0]} to {yrs4[-1]} ({yrs4[-1]} the newest held).")
    g = A["q234"]["figures"]; ly4 = yrs4[-1]
    rk = sorted([e_ for e_ in wc[wc.y == ly4].entity if e_ != "eia_intl:WORL:7"], key=lambda e_: -float(wc[(wc.y == ly4) & (wc.entity == e_)].value.iloc[0]))
    pk = max(yrs4, key=lambda y: f[f"us_pct_{y}"])
    g.update({"last_year": ly4, "us_pct_peak_year": pk, "us_pct_peak": f[f"us_pct_{pk}"], "us_tons_pct_since_2008": (f[f"us_{ly4}"] / f["us_2008"] - 1) * 100})
    A["q234"]["sentence"] = (f"In {ly4} the US mined {f[f'us_pct_{ly4}']:.1f}% of the world's coal ({f[f'us_{ly4}'] / 1e6:,.0f} million short tons), against {f['us_pct_2008']:.1f}% in 2008; its tonnage fell {-g['us_tons_pct_since_2008']:.0f}%. "
                             f"China mined {f[f'china_pct_{ly4}']:.0f}% (from {f['china_pct_2008']:.0f}%) and India {f[f'india_pct_{ly4}']:.0f}% (from {f['india_pct_2008']:.0f}%). The US share was highest in {pk} ({g['us_pct_peak']:.0f}%).")

    # ---------------- q235: electricity for each American, 2001 to 2024
    T19 = "eia_seds_residential_annual"
    sp = read(T19, usecols=["entity", "variable", "ts_utc", "value"])
    sp = sp[sp.entity == "eia_seds_res:TPOPP:US"].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates("y").set_index("y")
    rows = []; spec = []; yrs35 = []
    for y in range(2001, 2026):
        ms = [f"{y}-{mm:02d}" for mm in range(1, 13)]
        if str(y) not in sp.index or not all(("US", c_, m_) in SAL for c_ in ("ALL", "RES") for m_ in ms):
            continue
        yrs35.append(y)
        rows.append(row(T19, "eia_seds_res:TPOPP:US", "population", sp.loc[str(y)].ts_utc, sp.loc[str(y)].value, f"pop{y}", str(y)))
        for m_ in ms:
            for c_ in ("ALL", "RES"):
                a_ = SAL[("US", c_, m_)]; rows.append(row(T1, a_.entity, "retail_sales", a_.ts_utc, a_.value, f"{c_.lower()}{y}", m_))
        spec += [["val", f"pop_{y}", f"pop{y}"], ["sum", f"all_{y}", f"all{y}"], ["sum", f"res_{y}", f"res{y}"], ["ratio", f"all_pp_{y}", f"all_{y}", f"pop_{y}"], ["ratio", f"res_pp_{y}", f"res_{y}", f"pop_{y}"]]
    ly5 = yrs35[-1]
    spec += [["pct", "all_pp_pct", f"all_pp_{ly5}", "all_pp_2001"], ["pct", "res_pp_pct", f"res_pp_{ly5}", "res_pp_2001"], ["pct", "all_pct", f"all_{ly5}", "all_2001"], ["pct", "pop_pct", f"pop_{ly5}", "pop_2001"]]
    f = answer("q235", "Does each American use more electricity than in 2001?", "", spec, rows, [T1, T19],
               f"EIA-861M retail sales of electricity, US, all sectors and the residential sector, MWh, the twelve months of each year 2001 to {ly5}, over EIA SEDS's resident population of the year (including the armed forces); "
               f"{ly5} is the newest year with a population held. Sales to customers only: power made and used on site (rooftop panels, factories' own plants) is not in it.")
    g = A["q235"]["figures"]
    pk5 = max(yrs35, key=lambda y: f[f"all_pp_{y}"]); pkr = max(yrs35, key=lambda y: f[f"res_pp_{y}"])
    g.update({"years": yrs35, "peak_year_all": pk5, "peak_all_pp": f[f"all_pp_{pk5}"], "peak_year_res": pkr, "peak_res_pp": f[f"res_pp_{pkr}"], "last_year": ly5})
    A["q235"]["sentence"] = (f"{'No' if f['all_pp_pct'] < 0 else 'Yes'}: in {ly5} the US sold {f[f'all_pp_{ly5}']:.1f} MWh of electricity for each resident, against {f['all_pp_2001']:.1f} in 2001 ({f['all_pp_pct']:+.1f}%), "
                             f"though the total grew {f['all_pct']:.0f}% and the people {f['pop_pct']:.0f}%. The most was in {pk5} ({g['peak_all_pp']:.1f}). Homes alone: {f[f'res_pp_{ly5}']:.2f} MWh a person, against {f['res_pp_2001']:.2f} in 2001 ({f['res_pp_pct']:+.1f}%).")

    # ================= AZ. Across the country, and the year to come
    # ---------------- q236: electric cars for each public charging port
    T20, T21 = "afdc_vehicle_registrations_annual", "afdc_ev_charging_state_annual"
    vr2 = read(T20, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    yv = vr2[vr2.variable == "registrations_ev"].ts_utc.max()
    vr2 = vr2[(vr2.variable == "registrations_ev") & (vr2.ts_utc == yv)].assign(st=lambda x: x.geo.str[3:])
    ch = read(T21, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    yc = ch[ch.variable == "ev_ports"].ts_utc.max()
    ch = ch[(ch.variable == "ev_ports") & (ch.ts_utc == yc)].assign(st=lambda x: x.geo.str[3:])
    rows = []; spec = []; have6 = []
    for s_ in STATES:
        a_ = vr2[vr2.st == s_]; b_ = ch[ch.st == s_]
        if len(a_) != 1 or len(b_) != 1:
            continue
        have6.append(s_); a_ = a_.iloc[0]; b_ = b_.iloc[0]
        rows += [row(T20, a_.entity, "registrations_ev", a_.ts_utc, a_.value, f"{s_}_ev", s_), row(T21, b_.entity, "ev_ports", b_.ts_utc, b_.value, f"{s_}_ports", s_),
                 row(T20, a_.entity, "registrations_ev", a_.ts_utc, a_.value, "us_ev", s_), row(T21, b_.entity, "ev_ports", b_.ts_utc, b_.value, "us_ports", s_)]
        spec += [["val", f"{s_}_ev", f"{s_}_ev"], ["val", f"{s_}_ports", f"{s_}_ports"], ["ratio", f"{s_}_ev_per_port", f"{s_}_ev", f"{s_}_ports"]]
    spec += [["sum", "us_ev", "us_ev"], ["sum", "us_ports", "us_ports"], ["ratio", "us_ev_per_port", "us_ev", "us_ports"]]
    f = answer("q236", "In which state are there most electric cars for each public charger, and in which fewest?", "", spec, rows, [T20, T21],
               f"AFDC (DOE): light-duty battery electric vehicles registered in each state (with Experian; the table's {yv[:4]} row), over public EV charging ports (Level 1, Level 2 and DC fast) in its {yc[:4]} row, 50 states and DC. "
               "Plug-in hybrids are not counted; ports, not stations; most electric cars charge at home, which the tables do not count.")
    g = A["q236"]["figures"]
    o6 = sorted(have6, key=lambda s_: -f[f"{s_}_ev_per_port"])
    g.update({"states_held": len(have6), "order": o6, "ca_rank": o6.index("CA") + 1, "ev_year": yv[:4], "ports_year": yc[:4]})
    A["q236"]["sentence"] = (f"Most in {o6[0]} ({f[o6[0] + '_ev_per_port']:.0f} electric cars for each public charging port), {o6[1]} ({f[o6[1] + '_ev_per_port']:.0f}) and {o6[2]} ({f[o6[2] + '_ev_per_port']:.0f}); "
                             f"fewest in {o6[-1]} ({f[o6[-1] + '_ev_per_port']:.1f}), {o6[-2]} ({f[o6[-2] + '_ev_per_port']:.1f}) and {o6[-3]} ({f[o6[-3] + '_ev_per_port']:.1f}). "
                             f"The US: {f['us_ev_per_port']:.0f} ({f['us_ev'] / 1e6:.1f} million cars, {f['us_ports'] / 1e3:,.0f} thousand ports); California ranks {g['ca_rank']} of {len(have6)}.")

    # ---------------- q237: electricity that never reaches a customer
    T22 = "eia_state_source_disposition_annual"
    sd = read(T22, usecols=["entity", "variable", "ts_utc", "value"])
    sd = sd[sd.entity == "eia_state_disposition:US"].assign(y=lambda x: x.ts_utc.str[:4])
    SD = {(r.variable, r.y): r for r in sd.itertuples()}
    yrs7 = sorted({y for (v_, y) in SD if v_ == "estimated_losses"} & {y for (v_, y) in SD if v_ == "total_disposition"})
    rows = []; spec = []
    for y in yrs7:
        for v_, k in (("estimated_losses", "loss"), ("total_disposition", "tot"), ("direct_use", "direct"), ("unaccounted", "unacc"), ("total_elect_indust", "sold")):
            if (v_, y) in SD:
                r = SD[(v_, y)]; rows.append(row(T22, r.entity, v_, r.ts_utc, r.value, f"{k}{y}", y))
                if k == "loss":
                    rows.append(row(T22, r.entity, v_, r.ts_utc, r.value, "loss_all", y))
        spec += [["val", f"loss_{y}", f"loss{y}"], ["val", f"tot_{y}", f"tot{y}"], ["share", f"loss_pct_{y}", f"loss_{y}", f"tot_{y}"]]
        for k in ("direct", "unacc", "sold"):
            if any(r["role"] == f"{k}{y}" for r in rows):
                spec += [["val", f"{k}_{y}", f"{k}{y}"], ["share", f"{k}_pct_{y}", f"{k}_{y}", f"tot_{y}"]]
    f = answer("q237", "How much of the electricity the country makes never reaches a paying customer?", "", spec, rows, [T22],
               f"EIA state electricity profiles, supply and disposition, the United States, MWh, each year {yrs7[0]} to {yrs7[-1]}: estimated losses (on the lines and transformers), direct use (power used where it is made, never sold), "
               "and unaccounted, each as a share of total disposition (all the power made or imported in the year). Total retail sales to customers ('total elect indust') beside them.")
    g = A["q237"]["figures"]; ly7 = yrs7[-1]
    lp = [f[f"loss_pct_{y}"] for y in yrs7]
    g.update({"years": yrs7, "last_year": ly7, "loss_min": min(lp), "loss_max": max(lp), "loss_max_year": yrs7[lp.index(max(lp))], "loss_min_year": yrs7[lp.index(min(lp))],
              "never_sold_pct_last": f[f"loss_pct_{ly7}"] + f.get(f"direct_pct_{ly7}", 0) + f.get(f"unacc_pct_{ly7}", 0)})
    A["q237"]["sentence"] = (f"About {f[f'loss_pct_{ly7}']:.1f}% is lost on the wires: in {ly7} the US lost an estimated {f[f'loss_{ly7}'] / 1e6:.0f} million MWh of {f[f'tot_{ly7}'] / 1e6:,.0f} million, "
                             f"and {f[f'direct_pct_{ly7}']:.1f}% more was used where it was made, never sold. Since {yrs7[0]} losses have run from {g['loss_min']:.1f}% ({g['loss_min_year']}) to {g['loss_max']:.1f}% ({g['loss_max_year']}).")

    # ---------------- q238: power plants' CO2 for each American
    T23 = "eia_power_co2_state_annual"
    pc = read(T23, usecols=["entity", "variable", "ts_utc", "value"])
    pc = pc[(pc.entity == "eia_power_co2:US:ALL") & (pc.variable == "co2")].assign(y=lambda x: x.ts_utc.str[:4]).drop_duplicates("y").set_index("y")
    yrs8 = [y for y in pc.index if y in sp.index]
    rows = []; spec = []
    for y in yrs8:
        rows += [row(T23, "eia_power_co2:US:ALL", "co2", pc.loc[y].ts_utc, pc.loc[y].value, f"co2{y}", y), row(T19, "eia_seds_res:TPOPP:US", "population", sp.loc[y].ts_utc, sp.loc[y].value, f"pop{y}", y)]
        spec += [["val", f"co2_{y}", f"co2{y}"], ["val", f"pop_{y}", f"pop{y}"], ["ratio", f"t_pp_{y}", f"co2_{y}", f"pop_{y}"]]
    ly8 = yrs8[-1]; fy8 = yrs8[0]
    spec += [["pct", "t_pp_pct_first", f"t_pp_{ly8}", f"t_pp_{fy8}"], ["pct", "co2_pct_first", f"co2_{ly8}", f"co2_{fy8}"]]
    f = answer("q238", "How many tons of CO2 did the country's power plants put out for each American in 2026?", "", spec, rows, [T23, T19],
               f"EIA state electricity profiles, CO2 of US power plants, all fuels, metric tons, each year {fy8} to {ly8}, over EIA SEDS's resident population. {ly8} is the newest year held: 2026 is not in the annual tables yet, "
               "so the question's year is answered with the newest full year.")
    g = A["q238"]["figures"]
    pk8 = max(yrs8, key=lambda y: f[f"t_pp_{y}"])
    g.update({"years": yrs8, "peak_year": pk8, "peak_t_pp": f[f"t_pp_{pk8}"], "last_year": ly8, "first_year": fy8, "t_pp_pct_peak": (f[f"t_pp_{ly8}"] / f[f"t_pp_{pk8}"] - 1) * 100})
    A["q238"]["sentence"] = (f"2026 is not held yet; in {ly8} US power plants put out {f[f't_pp_{ly8}']:.1f} metric tons of CO2 for each American ({f[f'co2_{ly8}'] / 1e9:.2f} billion tons in all), "
                             f"against {f[f't_pp_{fy8}']:.1f} in {fy8} and {g['peak_t_pp']:.1f} at the most, in {pk8}: {-g['t_pp_pct_peak']:.0f}% less.")

    # ---------------- q239: electricity per person by country: refused
    refuse("q239", "Which country uses the most electricity for each person, and where does the US rank?",
           "Refused: owid_ember_electricity_annual (Ember's electricity demand, 239 countries and regions, to 2025) and eia_world_electricity_annual (EIA's consumption, to 2024) hold each country's total, "
           "but no table of the warehouse holds any country's population: the world tables hold none, census_county_population is the US only and EIA SEDS's population is the US states. As in q140, totals alone are q116's answer.",
           ["owid_ember_electricity_annual", "eia_world_electricity_annual"])

    # ---------------- q240: the month new solar is switched on
    T24 = "eia860m_operating_generators"
    og = read(T24, usecols=["entity_id", "name", "state", "technology_group", "capacity_mw", "operating_year", "operating_month", "vintage"])
    vint = og.vintage.max()
    og = og[(og.technology_group == "solar") & og.operating_year.isin([2023, 2024, 2025, 2026])].copy()
    lm0 = int(og[og.operating_year == 2026].operating_month.max())
    rows = []
    for r in og.itertuples():
        y, mm = int(r.operating_year), int(r.operating_month)
        ts = f"{y}-{mm:02d}-01T00:00:00Z"
        rows.append(row(T24, r.entity_id, "capacity_mw (nameplate)", ts, r.capacity_mw, f"y{y}m{mm:02d}", f"{r.state} {r.name}"))
        if y <= 2025:
            rows.append(row(T24, r.entity_id, "capacity_mw (nameplate)", ts, r.capacity_mw, f"m{mm:02d}", f"{r.state} {r.name}"))
            rows.append(row(T24, r.entity_id, "capacity_mw (nameplate)", ts, r.capacity_mw, "y3", f"{r.state} {r.name}"))
    spec = [["sum", "all3_mw", "y3"]]
    for mm in range(1, 13):
        spec += [["sum", f"m{mm:02d}_mw", f"m{mm:02d}"], ["count", f"m{mm:02d}_units", f"m{mm:02d}"], ["share", f"m{mm:02d}_pct", f"m{mm:02d}_mw", "all3_mw"]]
        for y in (2023, 2024, 2025):
            spec.append(["sum", f"y{y}m{mm:02d}_mw", f"y{y}m{mm:02d}"])
    spec = [s for s in spec if any(r["role"] == s[2] for r in rows) or s[0] in ("share",)]
    f = answer("q240", "In which month of the year are most new solar farms switched on?", "", spec, rows, [T24],
               f"EIA-860M, the solar generators operating in its {vint} edition, by the month each began operating, nameplate MW, 2023 to 2025 (whole years) and 2026 to {MON[lm0 - 1]}; utility-scale only (1 MW and up), rooftop panels are not in it. "
               "A unit switched on and since retired is not counted. Month of first operation as EIA records it.")
    g = A["q240"]["figures"]
    om = sorted(range(1, 13), key=lambda mm: -f[f"m{mm:02d}_mw"])
    for y in (2023, 2024, 2025):
        tot = sum(f.get(f"y{y}m{mm:02d}_mw", 0) for mm in range(1, 13))
        g[f"tot_{y}"] = tot; g[f"dec_pct_{y}"] = f.get(f"y{y}m12_mw", 0) / tot * 100
        g[f"top_month_{y}"] = max(range(1, 13), key=lambda mm: f.get(f"y{y}m{mm:02d}_mw", 0))
    g.update({"order_months": om, "vintage": vint, "lm_2026": lm0, "fair_share_pct": 100 / 12})
    A["q240"]["sentence"] = (f"December, by far: of the solar farms switched on in 2023 to 2025, {f['m12_pct']:.0f}% of the capacity began in December ({f['m12_mw'] / 1e3:.1f} GW of {f['all3_mw'] / 1e3:.1f} GW), against {100 / 12:.0f}% if the months were even; "
                             if om[0] == 12 else f"{MON[om[0] - 1]}: of the solar farms switched on in 2023 to 2025, {f['m{:02d}_pct'.format(om[0])]:.0f}% of the capacity began then; ") + \
        (f"next came {MON[om[1] - 1]} ({f['m{:02d}_pct'.format(om[1])]:.0f}%) and {MON[om[2] - 1]} ({f['m{:02d}_pct'.format(om[2])]:.0f}%). December's share: {g['dec_pct_2023']:.0f}% in 2023, {g['dec_pct_2024']:.0f}% in 2024, {g['dec_pct_2025']:.0f}% in 2025.")

    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_n.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersN.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
