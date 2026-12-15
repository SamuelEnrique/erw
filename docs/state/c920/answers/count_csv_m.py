"""Chain 920, Part M, route 2: recount the headline figures of q201 to q220 from the source tables
with the csv module alone (no pandas, no numpy), and set them beside route 1 (answersM.json).

Written separately from build_m.py: it reads the tables in warehouse/output directly, not the answers' csv files.
Usage: python count_csv_m.py   Writes count_check_m.txt beside it; exit 1 if any figure differs.
"""
import csv, json, os, sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
csv.field_size_limit(10 ** 9)
R2 = {}
STATES = sorted("AK AL AR AZ CA CO CT DC DE FL GA HI IA ID IL IN KS KY LA MA MD ME MI MN MO MS MT NC ND NE NH NJ NM NV NY OH OK OR PA RI SC SD TN TX UT VA VT WA WI WV WY".split())


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def mean(v):
    return sum(v) / len(v)


def pct(a, b):
    return (a / b - 1) * 100


def ranks(v):
    idx = sorted(range(len(v)), key=lambda i: v[i]); out = [0.0] * len(v); i = 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and v[idx[j + 1]] == v[idx[i]]:
            j += 1
        for k in range(i, j + 1):
            out[idx[k]] = (i + j) / 2 + 1
        i = j + 1
    return out


def rho(a, b):
    ra, rb = ranks(a), ranks(b); n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((ra[i] - ma) * (rb[i] - mb) for i in range(n))
    return num / (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5


def thanksgiving(y):
    d = date(y, 11, 1)
    while d.weekday() != 3:
        d += timedelta(days=1)
    return d + timedelta(days=21)


def main():
    # retail sales: (state, sector, month) -> MWh
    sales = {}
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if p[1] == "retail_sales" and r["value"] != "":
            sales.setdefault((p[2], p[3], r["ts_utc"][:7]), float(r["value"]))
    lm = max(int(k[2][5:]) for k in sales if k[0] == "US" and k[2][:4] == "2026")

    # q201
    yrs = [y for y in range(2001, 2026) if ("US", "RES", f"{y}-11") in sales and ("US", "RES", f"{y}-12") in sales]
    pcts = {}
    for y in yrs:
        n_, d_ = sales[("US", "RES", f"{y}-11")], sales[("US", "RES", f"{y}-12")]
        pcts[y] = pct(d_, n_)
        put("q201", f"pct_{y}", pcts[y]); put("q201", f"pctd_{y}", pct(d_ / 31, n_ / 30))
    put("q201", "n_dec_more", sum(1 for y in yrs if pcts[y] > 0)); put("q201", "mean_pct", mean(list(pcts.values())))
    put("q201", "min_pct_year", min(yrs, key=lambda y: pcts[y])); put("q201", "max_pct_year", max(yrs, key=lambda y: pcts[y]))

    # q202
    rt, da = {}, {}
    for r in rows("ercot_hub_prices_daily"):
        if r["entity"] == "ercot:HB_BUSAVG" and r["value"] != "":
            if r["variable"] == "rt_mean":
                rt.setdefault(r["ts_utc"][:10], float(r["value"]))
            elif r["variable"] == "da_mean":
                da.setdefault(r["ts_utc"][:10], float(r["value"]))
    cheaper = 0; held = 0
    for y in range(2015, 2027):
        t = thanksgiving(y); ar = [str(t + timedelta(days=7 * k)) for k in (-2, -1, 1, 2)]
        if str(t) in rt and all(a in rt for a in ar):
            held += 1; tv, av = rt[str(t)], mean([rt[a] for a in ar])
            cheaper += tv < av
            if y == 2026:
                put("q202", "t_2026", tv); put("q202", "a_2026", av); put("q202", "pct_2026", pct(tv, av))
                put("q202", "da_t_2026", da[str(t)]); put("q202", "da_a_2026", mean([da[a] for a in ar]))
                five = [str(t + timedelta(days=7 * k)) for k in (-2, -1, 0, 1, 2)]
                put("q202", "cheapest_thursday_2026", min(five, key=lambda d: rt[d]))
    put("q202", "n_cheaper", cheaper); put("q202", "years_held", held)

    # q203
    def jan_to(st, sec, y, m_last):
        return sum(sales[(st, sec, f"{y}-{m:02d}")] for m in range(1, m_last + 1))
    ahead = 0
    for y in range(2001, 2027):
        al = jan_to("US", "ALL", y, lm); sh = {s: jan_to("US", s, y, lm) / al * 100 for s in ("RES", "COM", "IND")}
        ahead += sh["RES"] > sh["COM"]
        if y in (2001, 2026):
            for s in sh:
                put("q203", f"{s}_share_{y}", sh[s])
    put("q203", "n_years_res_ahead_of_com", ahead)
    put("q203", "COM_pct", pct(jan_to("US", "COM", 2026, lm), jan_to("US", "COM", 2001, lm)))

    # q204
    pop = {}
    for r in rows("census_county_population"):
        if r["variable"] == "population_estimate" and r["x_product"] == "vintage 2025" and r["ts_utc"] == "2025-07-01T00:00:00Z":
            pop[r["geo"][3:]] = pop.get(r["geo"][3:], 0.0) + float(r["value"])
    per = {}; per_r = {}; ua = ur = up = 0.0
    for s in STATES:
        if all((s, sec, f"2025-{m:02d}") in sales for sec in ("ALL", "RES") for m in range(1, 13)) and s in pop:
            a = jan_to(s, "ALL", 2025, 12); b = jan_to(s, "RES", 2025, 12)
            per[s] = a / pop[s]; per_r[s] = b / pop[s]; ua += a; ur += b; up += pop[s]
    od = sorted(per, key=lambda s: -per[s]); odr = sorted(per_r, key=lambda s: -per_r[s])
    put("q204", "top", od[0]); put("q204", "bottom", od[-1]); put("q204", "top_res", odr[0]); put("q204", "bottom_res", odr[-1])
    put("q204", "ca_rank", od.index("CA") + 1); put("q204", f"{od[0]}_mwh_pp", per[od[0]]); put("q204", "us_mwh_pp", ua / up); put("q204", "us_res_mwh_pp", ur / up); put("q204", "top_over_ca", per[od[0]] / per["CA"])

    # q205, q206, q208: gas prices and volumes, US
    gpr, gvol = {}, {}
    for r in rows("eia_gas_prices_state_monthly"):
        p = r["entity"].split(":")
        if p[2] == "NUS" and r["value"] != "":
            gpr.setdefault((p[1], r["ts_utc"][:7]), float(r["value"]))
    for r in rows("eia_gas_consumption_state_monthly"):
        p = r["entity"].split(":")
        if p[2] == "NUS" and r["value"] != "":
            gvol.setdefault((p[1], r["ts_utc"][:7]), float(r["value"]))
    lmg = max(int(k[1][5:]) for k in gpr if k[0] == "PRS" and k[1][:4] == "2026")
    m26 = [f"2026-{m:02d}" for m in range(1, lmg + 1)]; m25 = [f"2025-{m:02d}" for m in range(1, 13)]
    res26, pow26, ind26 = (mean([gpr[(c, m)] for m in m26]) for c in ("PRS", "PEU", "PIN"))
    put("q205", "res_2026", res26); put("q205", "pow_2026", pow26); put("q205", "ind_2026", ind26); put("q205", "res_over_pow_2026", res26 / pow26)
    put("q205", "res_over_pow_2025", mean([gpr[("PRS", m)] for m in m25]) / mean([gpr[("PEU", m)] for m in m25]))
    rr = [gpr[("PRS", m)] / gpr[("PEU", m)] for m in m26]
    put("q205", "gate_2026", mean([gpr[("PG1", m)] for m in m26]))
    put("q205", "gate_w_res_2026", sum(gpr[("PG1", m)] * gvol[("VRS", m)] for m in m26) / sum(gvol[("VRS", m)] for m in m26))
    rw = sum(gpr[("PRS", m)] * gvol[("VRS", m)] for m in m26) / sum(gvol[("VRS", m)] for m in m26)
    pw = sum(gpr[("PEU", m)] * gvol[("VEU", m)] for m in m26) / sum(gvol[("VEU", m)] for m in m26)
    put("q205", "res_w_2026", rw); put("q205", "pow_w_2026", pw); put("q205", "res_over_pow_w_2026", rw / pw)
    put("q205", "res_jan_vol_share", gvol[("VRS", m26[0])] / sum(gvol[("VRS", m)] for m in m26) * 100)
    put("q205", "ratio_min_month", min(rr)); put("q205", "ratio_max_month", max(rr))
    for tag, ms in (("01", [f"2001-{m:02d}" for m in range(1, 13)]), ("25", m25), ("26", m26)):
        tot = sum(gvol[("VC0", m)] for m in ms)
        for c, k in (("VRS", "res"), ("VCS", "com"), ("VIN", "ind"), ("VEU", "pow")):
            put("q206", f"{k}_share_{tag}", sum(gvol[(c, m)] for m in ms) / tot * 100)
    eprice = {}
    for r in rows("eia_retail_electricity_prices"):
        p = r["entity"].split(":")
        if p[3] == "RES" and r["value"] != "":
            eprice.setdefault((p[2], r["ts_utc"][:7]), float(r["value"]))
    gas_usd = {}; el_usd = {}
    for y in range(2001, 2027):
        ms = [f"{y}-{m:02d}" for m in range(1, lmg + 1)]
        if all(("PRS", m) in gpr and ("VRS", m) in gvol and ("US", "RES", m) in sales and ("US", m) in eprice for m in ms):
            gas_usd[y] = sum(gpr[("PRS", m)] * gvol[("VRS", m)] * 1000 for m in ms)
            el_usd[y] = sum(sales[("US", "RES", m)] * eprice[("US", m)] for m in ms)
    put("q208", "gas_usd_2026", gas_usd[2026]); put("q208", "gas_usd_2025", gas_usd[2025]); put("q208", "elec_usd_2026", el_usd[2026])
    put("q208", "gas_rank_2026", sorted(gas_usd, key=lambda y: -gas_usd[y]).index(2026) + 1); put("q208", "elec_over_gas_2026", el_usd[2026] / gas_usd[2026])
    put("q208", "gas_pct_2025", pct(gas_usd[2026], gas_usd[2025]))
    v26, v25 = (sum(gvol[("VRS", f"{y}-{m:02d}")] for m in range(1, lmg + 1)) for y in (2026, 2025))
    put("q208", "vol_pct_2025", pct(v26, v25)); put("q208", "price_pct_2025", pct(gas_usd[2026] / v26, gas_usd[2025] / v25))

    # q207, q210: propane and jet fuel
    exp, use, jet = {}, {}, {}
    for r in rows("eia_petroleum_exports_by_destination"):
        if r["entity"] == "eia_petroleum_exports:NUS-Z00:EPLLPA" and r["variable"] == "exports" and r["value"] != "":
            exp.setdefault(r["ts_utc"][:7], float(r["value"]))
    for r in rows("eia_product_supplied_monthly"):
        if r["variable"] == "product_supplied" and r["value"] != "":
            if r["entity"] == "eia_product_supplied:M_EPLLPA_VPP_NUS_MBBL":
                use.setdefault(r["ts_utc"][:7], float(r["value"]))
            elif r["entity"] == "eia_product_supplied:MKJUPUS1":
                jet.setdefault(r["ts_utc"][:7], float(r["value"]))
    lmp = min(max(int(m[5:]) for m in exp if m[:4] == "2026"), max(int(m[5:]) for m in use if m[:4] == "2026"))
    more = 0
    for y in range(2017, 2027):
        ms = [f"{y}-{m:02d}" for m in range(1, lmp + 1)]
        if all(m in exp and m in use for m in ms):
            e_, u_ = sum(exp[m] for m in ms), sum(use[m] for m in ms)
            more += e_ > u_
            if y in (2017, 2026):
                put("q207", f"exp_{y}", e_); put("q207", f"use_{y}", u_); put("q207", f"ratio_{y}", e_ / u_)
    put("q207", "n_exports_more", more)
    lmj = max(int(m[5:]) for m in jet if m[:4] == "2026")
    js = {y: sum(jet[f"{y}-{m:02d}"] for m in range(1, lmj + 1)) for y in (2019, 2020, 2025, 2026)}
    put("q210", "jet_2026", js[2026]); put("q210", "pct_2019", pct(js[2026], js[2019])); put("q210", "pct_2025", pct(js[2026], js[2025])); put("q210", "pct_2020_2019", pct(js[2020], js[2019]))

    # q209
    wti, brent = {}, {}
    for r in rows("eia_fuel_spot_prices"):
        if r["value"] == "":
            continue
        if r["entity"] == "eia:wti_cushing":
            wti.setdefault(r["ts_utc"][:10], float(r["value"]))
        elif r["entity"] == "eia:brent":
            brent.setdefault(r["ts_utc"][:10], float(r["value"]))
    days = sorted(set(wti) & set(brent)); gap = {}
    for y in range(1988, 2027):
        ds = [d for d in days if d[:4] == str(y)]
        if ds:
            gap[y] = mean([brent[d] for d in ds]) - mean([wti[d] for d in ds])
            if y == 2026:
                put("q209", "wti_2026", mean([wti[d] for d in ds])); put("q209", "brent_2026", mean([brent[d] for d in ds]))
    put("q209", "gap_2026", gap[2026]); put("q209", "gap_2025", gap[2025]); put("q209", "widest_year", max(gap, key=lambda y: gap[y]))
    put("q209", "n_years_wti_dearer", sum(1 for y in gap if gap[y] < 0)); put("q209", "rank_2026_from_widest", sorted(gap, key=lambda y: -gap[y]).index(2026) + 1)
    put("q209", "mean_gap_1988_2010", mean([gap[y] for y in range(1988, 2011)])); put("q209", "last_day", days[-1])

    # q211
    prod = {}
    for r in rows("eia_crude_production_state_monthly"):
        if r["variable"] == "field_production" and r["entity"] != "eia_crude_production:SAK:MANFPAK" and r["value"] != "":
            prod.setdefault((r["entity"].split(":")[1], r["ts_utc"][:7]), []).append(float(r["value"]))
    lmo = max(int(k[1][5:]) for k in prod if k[0] == "NUS" and k[1][:4] == "2026")
    def ytd(a, y):
        v = [prod[(a, f"{y}-{m:02d}")] for m in range(1, lmo + 1) if (a, f"{y}-{m:02d}") in prod]
        return sum(x for l in v for x in l) if len(v) == lmo and all(len(l) == 1 for l in v) else None
    areas = [a for a in {k[0] for k in prod} if a in ("R3FM", "R5F") or (a[0] == "S" and a[1:] in STATES)]
    sh = {a: ytd(a, 2026) / ytd("NUS", 2026) * 100 for a in areas if ytd(a, 2026) is not None}
    od = sorted(sh, key=lambda a: -sh[a])
    put("q211", "STX_share_26", sh["STX"]); put("q211", "R3FM_share_26", sh["R3FM"]); put("q211", "texas_rank", od.index("STX") + 1); put("q211", "NUS_26", ytd("NUS", 2026))
    put("q211", "STX_share_01", ytd("STX", 2001) / ytd("NUS", 2001) * 100); put("q211", "R3FM_share_01", ytd("R3FM", 2001) / ytd("NUS", 2001) * 100)
    put("q211", "SAK_share_26", sh["SAK"]); put("q211", "SAK_share_01", ytd("SAK", 2001) / ytd("NUS", 2001) * 100)

    # q212
    imp = {}; rac = {}
    for r in rows("eia_crude_imports_detail_monthly"):
        if r["entity"].split(":")[2] == "US" and r["value"] != "":
            imp[r["ts_utc"][:7]] = imp.get(r["ts_utc"][:7], 0.0) + float(r["value"])
    for r in rows("eia_crude_stream_prices"):
        if r["entity"] == "eia:R1300____3" and r["variable"] == "refiner_acquisition_cost" and r["value"] != "":
            rac.setdefault(r["ts_utc"][:7], float(r["value"]))
    lmi = max(int(m[5:]) for m in imp if m[:4] == "2026")
    usd = {y: sum(imp[f"{y}-{m:02d}"] * 1000 * rac[f"{y}-{m:02d}"] for m in range(1, lmi + 1)) for y in (2022, 2026)}
    put("q212", "usd_2026", usd[2026]); put("q212", "usd_2022", usd[2022]); put("q212", "pct_vs_2022", pct(usd[2026], usd[2022]))
    put("q212", "bbl_2026", sum(imp[f"2026-{m:02d}"] for m in range(1, lmi + 1)))
    put("q212", "bbl_per_day_2026", sum(imp[f"2026-{m:02d}"] for m in range(1, lmi + 1)) / (date(2026, lmi + 1, 1) - date(2026, 1, 1)).days)

    # q213, q214
    off = on = ph = bt = bt15 = bmwh = 0.0; offn = 0; byy = {}
    for r in rows("eia860m_operating_generators"):
        if r["eia_status"] != "OP":
            continue
        t, mw = r["technology"], float(r["nameplate_mw"])
        if t == "Offshore Wind Turbine":
            off += mw; offn += 1
        elif t == "Onshore Wind Turbine":
            on += mw
        elif t == "Hydroelectric Pumped Storage":
            ph += mw
        elif t == "Batteries":
            bt += mw; y = int(float(r["operating_year"])); byy[y] = byy.get(y, 0.0) + mw
            bt15 += mw if y >= 2015 else 0.0
            if r["energy_capacity_mwh"] not in ("", None):
                bmwh += float(r["energy_capacity_mwh"])
    plan = sum(float(r["nameplate_mw"]) for r in rows("eia860m_planned_generators") if r["technology"] == "Offshore Wind Turbine")
    put("q213", "off_mw", off); put("q213", "off_n", offn); put("q213", "on_mw", on); put("q213", "plan_mw", plan)
    c = 0.0; passed = None
    for y in sorted(byy):
        c += byy[y]
        if passed is None and c > ph:
            passed = y
    put("q214", "ph_mw", ph); put("q214", "bt_mw", bt); put("q214", "bt15_mw", bt15); put("q214", "bt_mwh", bmwh); put("q214", "year_batteries_passed", passed)

    # q215
    seen = set(); regs = {}; stor = {}; tot = {}
    for r in rows("eia930_region_fuel_hourly"):
        ts = r["ts_utc"]
        if not ("2025-01-01T06" <= ts < "2026-12-16") or r["value"] == "":
            continue
        k = (r["entity"], r["variable"], ts)
        if k in seen:
            continue
        seen.add(k); v = float(r["value"])
        regs.setdefault(ts, set()).add(r["entity"]); tot[ts] = tot.get(ts, 0.0) + v
        if r["variable"] == "net_generation_storage_mw":
            stor[ts] = stor.get(ts, 0.0) + v
    for y, lo, hi in ((2025, "2025-01-01T06", "2026-01-01T06"), (2026, "2026-01-01T06", "2027-01-01T06")):
        hs = sorted(ts for ts in stor if lo <= ts < hi and len(regs[ts]) == 13)
        h = max(hs, key=lambda ts: (stor[ts], -hs.index(ts)))
        put("q215", f"hour_{y}", h); put("q215", f"stor_{y}", stor[h]); put("q215", f"all_{y}", tot[h]); put("q215", f"share_{y}", stor[h] / tot[h] * 100)

    # q216
    REG = ["CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"]
    ti, dm = {}, {}
    for r in rows("eia930_daily_total_interchange"):
        e = r["entity"][7:]
        if e in REG and r["ts_utc"][:4] == "2026" and r["value"] != "":
            ti.setdefault((e, r["ts_utc"]), float(r["value"]))
    for r in rows("eia930_daily_demand"):
        e = r["entity"][7:]
        if e in REG and r["variable"] == "demand_mwh" and r["ts_utc"][:4] == "2026" and r["value"] != "":
            dm.setdefault((e, r["ts_utc"]), float(r["value"]))
    shr = {}
    for e in REG:
        ks = [k for k in ti if k[0] == e and k in dm]
        shr[e] = sum(ti[k] for k in ks) / sum(dm[k] for k in ks) * 100
        put("q216", f"{e}_ti_share", shr[e])
    put("q216", "most_importing", min(shr, key=lambda e: shr[e])); put("q216", "most_exporting", max(shr, key=lambda e: shr[e])); put("q216", "n_importers", sum(1 for e in REG if shr[e] < 0))

    # q217
    wc = {}
    for r in rows("eia_world_coal_annual"):
        if r["entity"] in ("eia_intl:USA:7", "eia_intl:USA:130") and r["value"] != "":
            wc.setdefault((r["entity"][13:], r["variable"], int(r["ts_utc"][:4])), float(r["value"]))
    ly = max(k[2] for k in wc if k[0] == "7" and k[1] == "exports")
    put("q217", f"prod_{ly}", wc[("7", "production", ly)]); put("q217", f"exp_{ly}", wc[("7", "exports", ly)]); put("q217", f"cons_{ly}", wc[("7", "consumption", ly)])
    put("q217", f"exp_share_{ly}", wc[("7", "exports", ly)] / wc[("7", "production", ly)] * 100); put("q217", "exp_share_2001", wc[("7", "exports", 2001)] / wc[("7", "production", 2001)] * 100)
    put("q217", "met_share_of_exp", wc[("130", "exports", ly)] / wc[("7", "exports", ly)] * 100)
    put("q217", "highest_share_year", max(range(2001, ly + 1), key=lambda y: wc[("7", "exports", y)] / wc[("7", "production", y)]))

    # q218
    mx, ca = {}, {}
    for r in rows("eia930_daily_interchange"):
        if r["value"] == "":
            continue
        if r["entity"] == "eia930:US48-MEX":
            mx.setdefault(r["ts_utc"], float(r["value"]))
        elif r["entity"] == "eia930:US48-CAN" and r["ts_utc"][:4] == "2026":
            ca.setdefault(r["ts_utc"], float(r["value"]))
    for y in range(2019, 2027):
        put("q218", f"mex_{y}", sum(v for t, v in mx.items() if t[:4] == str(y)))
    put("q218", "days_out_2026", sum(1 for t, v in mx.items() if t[:4] == "2026" and v > 0)); put("q218", "can_2026", sum(ca.values()))

    # q219
    cg, pg = {}, {}
    for s in STATES + ["US"]:
        ms = [f"{y}-{m:02d}" for y in (2021, 2026) for m in range(1, lm + 1)]
        if all((s, "COM", m) in sales for m in ms) and all((s, m) in eprice for m in ms):
            cg[s] = pct(sum(sales[(s, "COM", m)] for m in ms if m[:4] == "2026"), sum(sales[(s, "COM", m)] for m in ms if m[:4] == "2021"))
            pg[s] = pct(mean([eprice[(s, m)] for m in ms if m[:4] == "2026"]), mean([eprice[(s, m)] for m in ms if m[:4] == "2021"]))
    sts = [s for s in cg if s != "US"]; oc = sorted(sts, key=lambda s: -cg[s])
    put("q219", "top10_mean_price_pct", mean([pg[s] for s in oc[:10]])); put("q219", "bottom10_mean_price_pct", mean([pg[s] for s in oc[-10:]]))
    put("q219", "spearman", rho([cg[s] for s in sts], [pg[s] for s in sts])); put("q219", "US_ppct", pg["US"]); put("q219", "US_cpct", cg["US"])
    put("q219", "mid_mean_price_pct", mean([pg[s] for s in oc[10:-10]]))
    p21 = {s: mean([eprice[(s, f"2021-{m:02d}")] for m in range(1, lm + 1)]) for s in sts}
    put("q219", "top10_mean_p21", mean([p21[s] for s in oc[:10]])); put("q219", "bottom10_mean_p21", mean([p21[s] for s in oc[-10:]])); put("q219", "va_rank_growth", oc.index("VA") + 1)
    k = [s for s in sts if s not in ("CT", "ME", "MA", "NH", "RI", "VT", "DC", "HI", "AK", "CA")]
    put("q219", "spearman_wo_ne_dc_hi_ak_ca", rho([cg[s] for s in k], [pg[s] for s in k]))

    # q220
    gen = {}
    for r in rows("eia_state_generation_monthly"):
        p = r["entity"].split(":")
        if r["ts_utc"][:4] == "2025" and p[3] in ("ALL", "WND") and r["value"] != "":
            gen.setdefault((p[2], p[3]), []).append(float(r["value"]))
    ws, pr = {}, {}
    for s in STATES:
        if len(gen.get((s, "ALL"), [])) == 12 and all((s, f"2025-{m:02d}") in eprice for m in range(1, 13)):
            ws[s] = sum(gen.get((s, "WND"), [])) / sum(gen[(s, "ALL")]) * 100
            pr[s] = mean([eprice[(s, f"2025-{m:02d}")] for m in range(1, 13)])
    ow = sorted(ws, key=lambda s: -ws[s]); low = [s for s in ws if ws[s] < 1]
    l48 = [s for s in ws if s not in ("AK", "HI")]
    put("q220", "top10_mean_price", mean([pr[s] for s in ow[:10]])); put("q220", "low_wind_mean_price", mean([pr[s] for s in low])); put("q220", "n_low_wind", len(low))
    put("q220", "spearman", rho([ws[s] for s in ws], [pr[s] for s in ws])); put("q220", "spearman_l48", rho([ws[s] for s in l48], [pr[s] for s in l48]))
    put("q220", "IA_ws", ws["IA"])

    # compare
    r1 = {a_["id"]: a_ for a_ in json.load(open(os.path.join(HERE, "answersM.json"), encoding="utf-8"))["answers"]}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1[q]["figures"].get(k)
            n_ += 1
            if isinstance(v, str) or isinstance(e_, str):
                ok = e_ == v
            else:
                ok = e_ is not None and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_m.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
