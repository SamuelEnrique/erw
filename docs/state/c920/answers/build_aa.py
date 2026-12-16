"""Chain 920, Part AA, route 1: answer the twenty questions of questions_aa.md (q481 to q500) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q481.csv to q500.csv,
their .py and .do files, and answersAA.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_aa.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(481, 501)]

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


def main():
    import collections
    import datetime
    import pandas as pd

    def num(s):
        return pd.to_numeric(s, errors="coerce")

    # ================= EA. Winter and the holidays
    # ---------------- q481: the demand forecast on Christmas Day
    T = "eia930_forecast_error_hourly"
    parts = []
    for ch in read(T, usecols=["entity", "variable", "ts_utc", "value", "x_level", "x_demand_mw", "x_screened"], chunks=True):
        ch = ch[(ch.x_level == "region") & (ch.ts_utc.str[5:7] == "12") & ch.value.notna()]
        ch = ch[num(ch.x_screened) == 0]
        parts.append(ch)
    g = pd.concat(parts)
    t = pd.to_datetime(g.ts_utc.str[:13], format="%Y-%m-%dT%H") - pd.Timedelta(hours=5)
    g = g.assign(day=t.dt.strftime("%Y-%m-%d"), mo=t.dt.month, dd=t.dt.day, yr=t.dt.year, miss=g.value.astype(float).abs(), dem=num(g.x_demand_mw))
    g = g[(g.mo == 12) & (g.dd <= 25)]
    dsum = g.groupby(["entity", "day"]).agg(n=("miss", "size"), ab=("miss", "sum"), dm=("dem", "sum"), yr=("yr", "first"), dd=("dd", "first")).reset_index()
    dsum = dsum[(dsum.n == 24) & (dsum.dm > 0)]
    dsum["pct"] = 100 * dsum.ab / dsum.dm
    xs, ms_, keep = [], [], []
    for (e, y), grp in dsum.groupby(["entity", "yr"]):
        if not (2018 <= y <= 2025):
            continue
        x = grp[grp.dd == 25]; o = grp[grp.dd <= 24]
        if len(x) == 0 or len(o) < 20:
            continue
        xs.append(float(x.pct.iloc[0])); ms_.append(float(o.pct.median()))
        keep.append((e, y))
    ks = set(keep)
    used = {(e, d) for e, d, y in zip(dsum.entity, dsum.day, dsum.yr) if (e, y) in ks}
    gu = g[[(e, d) in used for e, d in zip(g.entity, g.day)]]
    rows = []
    for r in gu.itertuples():
        k = "xmas" if r.dd == 25 else "ord"
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"miss_{k}", f"{r.entity[7:]} {r.day}"))
        rows.append(row(T, r.entity, "x_demand_mw", r.ts_utc, r.dem, f"demand_{k}", f"{r.entity[7:]} {r.day}"))
    spec = [["count", "hours_xmas", "miss_xmas"], ["count", "hours_ord", "miss_ord"]]
    f = answer("q481", "How far off is the grid's forecast of demand on Christmas Day, against an ordinary day?", "", spec, rows, [T],
               "EIA-930's day-ahead demand forecast of each of EIA's 13 regions of the lower 48 beside the demand that came (the ERW's derived table), December 2018 to 2025. "
               "The table holds no lower-48 row, and an hour with all 13 regions unscreened is rare, so each region is taken alone. A day is the Eastern day; its miss is the sum "
               "of the hours' absolute misses over the hours' demand, unscreened hours only; a day with fewer than 24 such hours is left out, and a December with fewer than 20 "
               "ordinary days (1 to 24 December). The CSV holds each hour's signed miss and its demand: the absolute value is taken in the code.")
    g_ = A["q481"]["figures"]
    s1 = pd.Series(xs); s2 = pd.Series(ms_)
    g_["region_decembers"] = float(len(xs)); g_["xmas_worse"] = float(sum(a > b for a, b in zip(xs, ms_)))
    g_["xmas_miss_median_pct"] = float(s1.median()); g_["ordinary_miss_median_pct"] = float(s2.median())
    A["q481"]["sentence"] = (f"On Christmas Day the grids' day-ahead demand forecast misses by more than on an ordinary December day: in {g_['xmas_worse']:.0f} of "
                             f"{g_['region_decembers']:.0f} region-Decembers from 2018 to 2025, with a median miss of {g_['xmas_miss_median_pct']:.1f}% of the day's demand "
                             f"against {g_['ordinary_miss_median_pct']:.1f}% on the median ordinary day.")

    # ---------------- q482: enough for winter's coldest hour
    T1, T2 = "iso_reserve_margin_reports", "eia411_capacity_margins_annual"
    rows = []; spec = []
    for r in read(T1, usecols=["entity", "variable", "ts_utc", "value"]).itertuples():
        rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, "caiso_" + r.variable, "CAISO summer 2026")); spec.append(["val", "caiso_" + r.variable, "caiso_" + r.variable])
    e4 = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    e4 = e4[(e4.entity == "eia411:contiguous_u_s") & (e4.variable == "winter_capacity_margin") & e4.ts_utc.str[:4].isin(["2015", "2026"])]
    for r in e4.itertuples():
        k = "eia411_us_winter_margin_" + r.ts_utc[:4]
        rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, k, r.ts_utc[:4])); spec.append(["val", k, k])
    f = answer("q482", "Does the grid expect enough power for this winter's coldest hour?", "", spec, rows, [T1, T2],
               "Refused as asked: no table held gives any grid's assessment of the 2026-27 winter. Held instead: CAISO's own assessment of summer 2026 (the only grid report held), "
               "and EIA-411's last release (November 2016), in which the contiguous US winter capacity margin of 2026 is a projection made ten years ago, not a forecast of this winter.")
    A["q482"]["sentence"] = ("Refused as asked: no grid's assessment of this winter is held. Held: CAISO's summer 2026 assessment, a reserve of "
                             f"{f['caiso_prm_achieved_pct']:.1f}% against {f['caiso_prm_required_pct']:.0f}% required; EIA-411's projection, made in 2016, of the "
                             f"country's 2026 winter margin, {f['eia411_us_winter_margin_2026']:.1f}%.")

    # ---------------- q483: room in gas storage
    T = "eia_gas_storage_capacity_monthly"
    gs = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    ENT = {"working": "eia_gas_storage_capacity:NGA_EPG0_SACW0_NUS_MMCF", "total": "eia_gas_storage_capacity:N5290US2", "fields": "eia_gas_storage_capacity:NA1394_NUS_8"}
    rows = []; spec = []
    for nm, ent in ENT.items():
        s = gs[(gs.entity == ent) & gs.value.notna()]
        for r in s.itertuples():
            m = r.ts_utc[:7]
            if m in ("2026-07", "2016-07"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}_{m.replace('-', '_')}", m))
            if nm == "working":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, "working_all", m))
        spec += [["val", f"{nm}_2026_07", f"{nm}_2026_07"], ["val", f"{nm}_2016_07", f"{nm}_2016_07"]]
    spec += [["max", "working_max", "working_all"], ["argmax", "working_max_month", "working_all"], ["pct", "working_change", "working_2026_07", "working_2016_07"]]
    f = answer("q483", "How much room is there in the country's gas storage fields, against ten years ago?", "", spec, rows, [T],
               "EIA's underground natural gas storage capacity, the US: working gas capacity (the gas that can be drawn), total capacity (with the base gas that stays) in MMcf, "
               "and the count of fields; July 2026 (the newest month) against July 2016. Room, not the gas in store.")
    A["q483"]["sentence"] = (f"The country's gas storage fields can hold {f['working_2026_07'] / 1e6:.2f} trillion cubic feet of working gas, July 2026, against "
                             f"{f['working_2016_07'] / 1e6:.2f} trillion in July 2016 ({f['working_change']:+.1f}%), from {f['fields_2026_07']:.0f} fields against {f['fields_2016_07']:.0f}.")

    # ================= EB. Where the oil and gas come from
    # ---------------- q484: the Permian's share
    T1, T2 = "eia_basin_production_monthly", "eia_petroleum_snd_monthly"
    bp = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    bp = bp[(bp.entity == "eia:COPRPM") & (bp.variable == "crude_production") & bp.value.notna()]
    sn = pd.concat([c[c.entity.isin(["eia_petroleum_snd:MCRFPUS2", "eia_petroleum_snd:MCRFPUS1"]) & c.value.notna()]
                    for c in read(T2, usecols=["entity", "variable", "ts_utc", "value"], chunks=True)])
    usd = sn[(sn.entity == "eia_petroleum_snd:MCRFPUS2") & (sn.variable == "field_production_per_day")]
    usm = sn[(sn.entity == "eia_petroleum_snd:MCRFPUS1") & (sn.variable == "field_production")]
    m26 = sorted(set(usd.ts_utc[usd.ts_utc.str[:4] == "2026"].str[:7]) & set(bp.ts_utc.str[:7]))
    rows = []; spec = []
    for y in ("2026", "2016"):
        ms = {y + m[4:] for m in m26}
        for r in bp[bp.ts_utc.str[:7].isin(ms)].itertuples():
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"permian_{y}", r.ts_utc[:7]))
        for r in usd[usd.ts_utc.str[:7].isin(ms)].itertuples():
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"us_{y}", r.ts_utc[:7]))
        spec += [["count", f"months_{y}", f"us_{y}"], ["mean", f"permian_kbd_{y}", f"permian_{y}"], ["mean", f"us_kbd_{y}", f"us_{y}"],
                 ["share", f"share_pct_{y}", f"permian_kbd_{y}", f"us_kbd_{y}"]]
    # extended for round Y25's kept finding (Y5): the same months of each year 2015 to 2026, and each state's crude, 2016 and 2026
    ms7 = [m[5:] for m in m26]
    for y in range(2015, 2027):
        mm = {f"{y}-{m}" for m in ms7}
        for r in bp[bp.ts_utc.str[:7].isin(mm)].itertuples():
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"yrp_{y}", r.ts_utc[:7]))
        for r in usd[usd.ts_utc.str[:7].isin(mm)].itertuples():
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"yru_{y}", r.ts_utc[:7]))
        spec += [["mean", f"yr_permian_kbd_{y}", f"yrp_{y}"], ["sum", f"yrp_sum_{y}", f"yrp_{y}"], ["sum", f"yru_sum_{y}", f"yru_{y}"],
                 ["share", f"yr_share_pct_{y}", f"yrp_sum_{y}", f"yru_sum_{y}"]]
    T3 = "eia_crude_production_state_monthly"
    cs = read(T3, usecols=["entity", "variable", "ts_utc", "value"])
    ar = cs.entity.str.split(":")
    cs = cs[(cs.variable == "field_production_per_day") & cs.value.notna() & ar.str[1].str.match(r"^S[A-Z]{2}$") & (ar.str[2] != "MANFPAK")
            & cs.ts_utc.str[:4].isin(["2016", "2026"]) & cs.ts_utc.str[5:7].isin(ms7)]
    cs = cs.assign(st=cs.entity.str.split(":").str[1].str[1:], yr=cs.ts_utc.str[:4])
    nst = cs.groupby(["st", "yr"]).size().unstack(fill_value=0)
    full_st = [x for x in nst.index if nst.loc[x].get("2016", 0) == len(ms7) and nst.loc[x].get("2026", 0) == len(ms7)]
    for r in cs[cs.st.isin(full_st)].itertuples():
        rows.append(row(T3, r.entity, r.variable, r.ts_utc, r.value, f"st{r.yr[2:]}_{r.st}", r.st))
    for x in sorted(full_st):
        spec += [["mean", f"st_kbd_2016_{x}", f"st16_{x}"], ["mean", f"st_kbd_2026_{x}", f"st26_{x}"]]
    f = answer("q484", "How much of America's oil comes from one basin in Texas and New Mexico, the Permian?", "", spec, rows, [T1, T2, T3],
               f"The Permian's crude oil (EIA's Short-Term Energy Outlook basin series, kbbl/d) over the country's field production of crude (EIA's supply and disposition, kbbl/d), "
               f"the months both hold of 2026 ({m26[0][5:]} to {m26[-1][5:]}) against the same months of 2016. The basin series is EIA's estimate; lease condensate is in both.")
    f["states_left_out"] = float(len(nst) - len(full_st))
    A["q484"]["sentence"] = (f"The Permian basin of West Texas and New Mexico gave {f['share_pct_2026']:.0f}% of the country's crude oil in the first {f['months_2026']:.0f} months "
                             f"of 2026, {f['permian_kbd_2026'] / 1000:.1f} million barrels a day, against {f['share_pct_2016']:.0f}% in the same months of 2016.")

    # ---------------- q485: federal land and water
    T1 = "onrr_production_monthly"
    on = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    on = on[on.entity.str.endswith(":oil") & on.value.notna()]
    rows = []; spec = []
    for y in ("2025", "2015"):
        for r in on[on.ts_utc.str[:4] == y].itertuples():
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"onrr_{y}", r.entity.split(":")[1] + " " + r.entity.split(":")[2]))
            if ":offshore:" in r.entity:
                rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"off_{y}", "offshore"))
        u = usm[usm.ts_utc.str[:4] == y]
        assert len(u) == 12, (y, len(u))
        for r in u.itertuples():
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"us_{y}", r.ts_utc[:7]))
        spec += [["sum", f"onrr_oil_bbl_{y}", f"onrr_{y}"], ["sum", f"off_bbl_{y}", f"off_{y}"], ["sum", f"us_kbbl_{y}", f"us_{y}"],
                 ["scale", f"us_oil_bbl_{y}", f"us_kbbl_{y}", 1000], ["share", f"share_pct_{y}", f"onrr_oil_bbl_{y}", f"us_oil_bbl_{y}"],
                 ["share", f"offshore_share_pct_{y}", f"off_bbl_{y}", f"us_oil_bbl_{y}"]]
    f = answer("q485", "How much of America's oil and gas comes from federal land and water?", "", spec, rows, [T1, T2],
               "ONRR's production on federal and Native American land and water (oil, barrels: federal onshore, federal offshore and Native American onshore), over the country's "
               "field production of crude oil (EIA, thousand barrels times 1,000), 2025 and 2015. Oil only: gas is held by ONRR too but is not set against a US total here. "
               "ONRR counts oil reported for royalties (with condensate); EIA's is crude with lease condensate, so the share is near, not exact.")
    A["q485"]["sentence"] = (f"About {f['share_pct_2025']:.0f}% of the country's oil in 2025 came from federal and Native American land and water, against "
                             f"{f['share_pct_2015']:.0f}% in 2015; federal waters offshore gave {f['offshore_share_pct_2025']:.0f}%.")

    # ---------------- q486: gas liquids
    T1 = "eia_ngl_production_monthly"
    ng = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    ng = ng[(ng.entity == "eia_ngl_production:M_EPL2_FPF_NUS_MBBLD") & (ng.variable == "field_production_per_day") & ng.value.notna()]
    rows = []; spec = []
    for r in ng[ng.ts_utc.str[:4] == "2010"].itertuples():
        rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, "ngl_2010", r.ts_utc[:7]))
    spec.append(["mean", "ngl_kbd_2010", "ngl_2010"])
    for y in ("2025", "2015"):
        a = ng[ng.ts_utc.str[:4] == y]; c = usd[usd.ts_utc.str[:4] == y]
        assert len(a) == 12 and len(c) == 12, y
        for r in a.itertuples():
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"ngl_{y}", r.ts_utc[:7]))
            rows.append(row(T1, r.entity, r.variable, r.ts_utc, r.value, f"both_{y}", r.ts_utc[:7]))
        for r in c.itertuples():
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"crude_{y}", r.ts_utc[:7]))
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"both_{y}", r.ts_utc[:7]))
        spec += [["mean", f"ngl_kbd_{y}", f"ngl_{y}"], ["mean", f"crude_kbd_{y}", f"crude_{y}"], ["sum", f"ngl_sum_{y}", f"ngl_{y}"], ["sum", f"both_sum_{y}", f"both_{y}"],
                 ["share", f"ngl_share_pct_{y}", f"ngl_sum_{y}", f"both_sum_{y}"]]
    spec.append(["ratio", "ngl_x_2010", "ngl_kbd_2025", "ngl_kbd_2010"])
    f = answer("q486", "How much of what the country counts as oil is natural gas liquids, against 2010?", "", spec, rows, [T1, T2],
               "EIA's field production of natural gas plant liquids (ethane, propane, butanes, natural gasoline) beside field production of crude oil with lease condensate, both in "
               "kbbl/d, the year's mean of months, 2025 and 2015; crude is held from 2015 only, so 2010 is given for the liquids alone. A barrel of liquids holds less energy than "
               "one of crude; the share is of barrels.")
    A["q486"]["sentence"] = (f"Natural gas liquids were {f['ngl_share_pct_2025']:.0f}% of the barrels of crude and gas liquids the country produced in 2025, against "
                             f"{f['ngl_share_pct_2015']:.0f}% in 2015; the liquids alone rose from {f['ngl_kbd_2010'] / 1000:.1f} million barrels a day in 2010 to "
                             f"{f['ngl_kbd_2025'] / 1000:.1f} million.")

    # ---------------- q487: the top coal state
    T = "eia_coal_production_annual"
    co = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    co = co[(co.variable == "production") & co.ts_utc.str[:4].isin(["2024", "2001"])]
    e_ = co.entity.str.split(":")
    stt = co[(e_.str[2] == "TOT") & (e_.str[3] == "ALL") & (e_.str[1].str.len() == 2) & (e_.str[1] != "US") & co.geo.fillna("").str.startswith("US-")]
    usr = co[co.entity == "eia_coal_production:US:TOT:ALL"]
    rows = []; spec = []
    for y in ("2024", "2001"):
        for r in stt[stt.ts_utc.str[:4] == y].itertuples():
            stn = r.entity.split(":")[1]
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"st_{y}", stn))
            if stn in ("WY", "WV", "KY"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{stn.lower()}_{y}", stn))
        for r in usr[usr.ts_utc.str[:4] == y].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"usrow_{y}", "US"))
        spec += [["sum", f"us_tons_{y}", f"st_{y}"], ["val", f"wy_tons_{y}", f"wy_{y}"], ["val", f"wv_tons_{y}", f"wv_{y}"], ["val", f"ky_tons_{y}", f"ky_{y}"],
                 ["share", f"wy_share_pct_{y}", f"wy_tons_{y}", f"us_tons_{y}"], ["argmax", f"top_{y}", f"st_{y}"], ["val", f"us_row_tons_{y}", f"usrow_{y}"]]
    f = answer("q487", "Which state digs the most coal, and what share of the country's coal is it?", "", spec, rows, [T],
               "EIA's coal production by state, every rank and mine type (each state's total row), short tons, 2024 (the newest year held) and 2001 (the first). The share is of the "
               "states' sum; EIA's own US row (which counts refuse recovery the states' rows may withhold) is given beside it.")
    for y in ("2024", "2001"):
        f[f"top_is_wy_{y}"] = 1.0 if f[f"top_{y}"] == "WY" else 0.0
    A["q487"]["sentence"] = (f"Wyoming mined {f['wy_share_pct_2024']:.0f}% of the country's coal in 2024, {f['wy_tons_2024'] / 1e6:.0f} million short tons, more than West Virginia "
                             f"({f['wv_tons_2024'] / 1e6:.0f} million) and Kentucky ({f['ky_tons_2024'] / 1e6:.0f} million) together; in 2001 it was {f['wy_share_pct_2001']:.0f}%.")

    # ---------------- q488: lighter crude
    T = "eia_crude_quality_monthly"
    cq = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for nm, ent in (("api", "eia_crude_quality:MCRAPUS2"), ("sulfur", "eia_crude_quality:MCRS1US2")):
        for y in ("2025", "2015", "2008"):
            s = cq[(cq.entity == ent) & (cq.ts_utc.str[:4] == y) & cq.value.notna()]
            assert len(s) == 12, (nm, y)
            for r in s.itertuples():
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}_{y}", r.ts_utc[:7]))
            spec.append(["mean", f"{nm}_{y}", f"{nm}_{y}"])
    f = answer("q488", "Is the crude oil America's refineries run getting lighter?", "", spec, rows, [T],
               "EIA's weighted average API gravity (degrees; higher is lighter) and sulfur content (percent) of the crude oil input to US refineries, the mean of the months, "
               "2025, 2015 and 2008. A mean of monthly averages, not weighted by each month's runs.")
    A["q488"]["sentence"] = (f"The crude oil US refineries run has grown lighter: an API gravity of {f['api_2025']:.1f} degrees in 2025, against {f['api_2015']:.1f} in 2015 "
                             f"and {f['api_2008']:.1f} in 2008, and less sulfur, {f['sulfur_2025']:.2f}% against {f['sulfur_2008']:.2f}%.")

    # ---------------- q489: the Gulf of Mexico
    T = "boem_ogor_lease_production_monthly"
    bo = pd.concat([c[(c.variable == "oil_production") & c.value.notna()] for c in read(T, usecols=["entity", "variable", "ts_utc", "value"], chunks=True)])
    yr = bo.groupby(bo.ts_utc.str[:4]).value.sum()
    full = yr[(yr.index >= "1996") & (yr.index <= "2025")]
    rows = []
    for y in ("2025", "2015"):
        for r in bo[bo.ts_utc.str[:4] == y].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"gulf_{y}", r.ts_utc[:7]))
        for r in usm[usm.ts_utc.str[:4] == y].itertuples():
            rows.append(row(T2, r.entity, r.variable, r.ts_utc, r.value, f"us_{y}", r.ts_utc[:7]))
    spec = [["sum", "gulf_kbbl_2025", "gulf_2025"], ["sum", "gulf_kbbl_2015", "gulf_2015"], ["sum", "us_kbbl_2025", "us_2025"], ["sum", "us_kbbl_2015", "us_2015"],
            ["share", "gulf_share_pct_2025", "gulf_kbbl_2025", "us_kbbl_2025"], ["share", "gulf_share_pct_2015", "gulf_kbbl_2015", "us_kbbl_2015"]]
    f = answer("q489", "How much oil comes from under the Gulf of Mexico now, against ten years ago?", "", spec, rows, [T, T2],
               "BOEM's OGOR-A production on the federal leases of the Gulf (every lease, kbbl), each year 1996 (the first held) to 2025, over the country's field production of "
               "crude (EIA). The CSV holds 2025's and 2015's lease-months; the most of the 30 years and its year are counted in the code from every year. State waters are not in it.")
    f["gulf_kbbl_max"] = float(full.max()); f["gulf_max_year"] = float(full.idxmax())
    f["gulf_rank_2025"] = float(1 + (full > full["2025"]).sum()); f["years_held"] = float(len(full))
    A["q489"]["sentence"] = (f"Federal waters of the Gulf of Mexico gave {f['gulf_kbbl_2025'] / 1e3:.0f} million barrels of oil in 2025, the most of any year since 1996 (the first "
                             f"held), against {f['gulf_kbbl_2015'] / 1e3:.0f} million in 2015: {f['gulf_share_pct_2025']:.0f}% of the country's crude.")
    assert f["gulf_max_year"] == 2025.0, f["gulf_max_year"]

    # ================= EC. Abroad
    # ---------------- q490: Europe's crude suppliers
    T = "eurostat_crude_imports_monthly"
    AGG = {"TOTAL", "EU27_2020", "EU28", "EA19", "EA20", "AFR_OTH", "AME_LAT", "AME_OTH", "ASI_NME", "ASI_NME_OTH", "ASI_OTH", "CN_X_HK",
           "EUR_OTH", "EXT_EU27_2020", "EXT_EU28", "INTRA_EU27_2020", "INTRA_EU28", "NSP", "OPEC", "NOPEC", "EUR_OTH_X_EU", "OCE_OTH", "NAFTA",
           "AFR_N_OTH", "AFR_S_OTH", "ME_OTH", "OTH", "UNK"}
    ei = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_geo_code", "x_partner", "x_partner_name"])
    ei = ei[(ei.x_geo_code == "EU27_2020") & ei.ts_utc.str[:4].isin(["2025", "2021"]) & ei.value.notna()]
    rows = []; spec = []
    for y in ("2025", "2021"):
        e1 = ei[ei.ts_utc.str[:4] == y]
        by = e1.groupby("x_partner").value.sum()
        cand = by[[p not in AGG and not p.startswith(("EXT_", "INTRA_", "EU", "EA")) for p in by.index]]
        top = cand.idxmax()
        for r in e1.itertuples():
            p = r.x_partner
            if p == "TOTAL":
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"total_{y}", "TOTAL"))
            if p in ("RU", "US", "NO"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"{p.lower()}_{y}", p))
            if p == top:
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"top_{y}", p))
        spec += [["sum", f"total_t_{y}", f"total_{y}"]]
        for p in ("ru", "us", "no", "top"):
            spec += [["sum", f"{p}_t_{y}", f"{p}_{y}"], ["share", f"{p}_share_pct_{y}", f"{p}_t_{y}", f"total_t_{y}"]]
        spec.append(["argmax", f"top_partner_{y}", f"top_{y}"])
        print("q490", y, top, cand.sort_values(ascending=False).head(6).to_dict())
    f = answer("q490", "Which country sells Europe the most crude oil now, against 2021?", "", spec, rows, [T],
               "Eurostat's monthly crude oil imports of the EU (EU27_2020) by partner country, tonnes, 2025 and 2021, each year's twelve months summed. Eurostat's groups of "
               "partners are not counted as partners; the share is of Eurostat's own total of all partners. The UK is outside the EU in both years. Tonnes, not barrels.")
    A["q490"]["sentence"] = (f"Norway sold the EU the most crude oil in 2025, {f['no_share_pct_2025']:.0f}% of its imports, with the United States close behind at "
                             f"{f['us_share_pct_2025']:.0f}%; in 2021 Russia sold the most, {f['ru_share_pct_2021']:.0f}%, and in 2025 it sold {f['ru_share_pct_2025']:.0f}%.")
    assert f["top_partner_2025"] == "NO" and f["top_partner_2021"] == "RU", (f["top_partner_2025"], f["top_partner_2021"])

    # ---------------- q491: Europe's import dependency
    T = "eurostat_import_dependency_annual"
    idp = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    idp = idp[(idp.entity == "eurostat_import_dependency:EU27_2020:TOTAL") & idp.value.notna()]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, "all", r.ts_utc[:4]) for r in idp.itertuples()]
    spec = [["max", "eu_max", "all"], ["argmax", "eu_max_year", "all"]]
    for y in ("2024", "2022", "2014"):
        rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"eu_{y}", y) for r in idp[idp.ts_utc.str[:4] == y].itertuples()]
        spec.append(["val", f"eu_{y}", f"eu_{y}"])
    f = answer("q491", "How much of its energy does Europe buy from abroad, against ten years ago?", "", spec, rows, [T],
               "Eurostat's energy import dependency of the EU (EU27_2020), all products: net imports over gross available energy, percent, 2024 (the newest year held), 2022 "
               "and 2014. Net imports: a country that exports as much as it imports scores zero.")
    A["q491"]["sentence"] = (f"The EU bought {f['eu_2024']:.0f}% of its energy from abroad (net) in 2024, against {f['eu_2014']:.0f}% in 2014; the most since 1990 was "
                             f"{f['eu_max']:.1f}% in {f['eu_max_year']}.")

    # ---------------- q492: Britain against America, CO2 a kWh
    T1, T2 = "desnz_uk_co2_intensity_annual", "carbon_intensity_monthly"
    uk = read(T1, usecols=["entity", "variable", "ts_utc", "value"])
    uk = uk[(uk.entity == "desnz_ci:all_fuels") & uk.ts_utc.str[:4].isin(["2025", "2015"])]
    ci = read(T2, usecols=["entity", "variable", "ts_utc", "value"])
    ci = ci[(ci.entity == "eia930:US48") & (ci.variable == "intensity_generation") & (ci.ts_utc.str[:4] == "2025") & ci.value.notna()]
    assert len(ci) == 12
    rows = [row(T1, r.entity, r.variable, r.ts_utc, r.value, f"uk_{r.ts_utc[:4]}", r.ts_utc[:4]) for r in uk.itertuples()]
    rows += [row(T2, r.entity, r.variable, r.ts_utc, r.value, "us48", r.ts_utc[:7]) for r in ci.itertuples()]
    spec = [["val", "uk_2025", "uk_2025"], ["val", "uk_2015", "uk_2015"], ["mean", "us48_2025_mean_of_months", "us48"], ["ratio", "us_over_uk", "us48_2025_mean_of_months", "uk_2025"]]
    f = answer("q492", "Is Britain's electricity cleaner than America's now, for each kilowatt-hour?", "", spec, rows, [T1, T2],
               "The UK: DESNZ's CO2 for each MWh of electricity supplied, all fuels, 2025 and 2015 (DUKES). The lower 48: the ERW's carbon intensity of generation (EIA-930's CO2 "
               "over net generation), the mean of 2025's twelve months. Not the same measure: supplied against generated, and the UK figure counts only fuel burned in plants; "
               "near enough to compare, not exact. kg of CO2 a MWh equals grams a kWh.")
    A["q492"]["sentence"] = (f"Britain's electricity put out {f['uk_2025']:.0f} grams of CO2 for each kilowatt-hour in 2025, against {f['uk_2015']:.0f} in 2015; the lower 48's "
                             f"generation put out about {f['us48_2025_mean_of_months']:.0f}, {f['us_over_uk']:.1f} times as much.")

    # ---------------- q493: Canada's dams
    T = "statcan_electricity_generation_monthly"
    sc = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    rows = []; spec = []
    for y in ("2026", "2025", "2024"):
        ms = [f"{y}-{m:02d}" for m in range(1, 8)]
        for nm, ent in (("hydro", "statcan_gen:ca:all:hydraulic_turbine"), ("total", "statcan_gen:ca:all:total_all_types_of_electricity_generation")):
            s = sc[(sc.entity == ent) & sc.ts_utc.str[:7].isin(ms) & sc.value.notna()]
            assert len(s) == 7, (y, nm)
            rows += [row(T, r.entity, r.variable, r.ts_utc, r.value, f"{nm}_{y}", r.ts_utc[:7]) for r in s.itertuples()]
            spec.append(["sum", f"{nm}_mwh_{y}", f"{nm}_{y}"])
        spec.append(["share", f"hydro_share_pct_{y}", f"hydro_mwh_{y}", f"total_mwh_{y}"])
    spec.append(["pct", "hydro_change_26_25", "hydro_mwh_2026", "hydro_mwh_2025"])
    f = answer("q493", "How much of Canada's electricity comes from dams, and did it fall this year?", "", spec, rows, [T],
               "Statistics Canada's monthly generation, all classes of producer, hydraulic turbines and the total of all types, January to July (the newest month held) of 2026, "
               "2025 and 2024.")
    A["q493"]["sentence"] = (f"Dams made {f['hydro_share_pct_2026']:.0f}% of Canada's electricity from January to July 2026, and they made {f['hydro_change_26_25']:.1f}% more "
                             f"than in the same months of 2025: it did not fall.")

    # ================= ED. Nuclear and water
    # ---------------- q494: licences to 80 years
    T1, T2 = "nrc_license_actions", "nrc_power_reactors"
    la = read(T1)
    la = la[la.event_type == "license_renewal"]
    rows = []
    for r in la.itertuples():
        rows.append(row(T1, r.event_id, "license_renewal", r.event_date, 1, f"renewal_{r.status}", r.x_plant))
        if r.status == "issued":
            xe = "" if pd.isna(r.x_extended_operation) else str(r.x_extended_operation)
            rows.append(row(T1, r.event_id, "units_in_x_extended_operation", r.event_date, max(1, xe.count("(Unit")), "units", r.x_plant))
            if "permanently shut" in ("" if pd.isna(r.x_note) else str(r.x_note)):
                rows.append(row(T1, r.event_id, "x_note_permanently_shut", r.event_date, 1, "shut", r.x_plant))
    pr = read(T2)
    for r in pr[pr.status == "operating"].itertuples():
        rows.append(row(T2, r.entity_id, "status_operating", "", 1, "operating", r.name))
    spec = [["count", f"renewals_{s}", f"renewal_{s}"] for s in sorted(la.status.unique())]
    spec += [["sum", "units_renewed", "units"], ["count", "renewed_plants_shut", "shut"], ["count", "operating_units", "operating"]]
    f = answer("q494", "How many of the country's reactors are licensed to run for 80 years?", "", spec, rows, [T1, T2],
               "Refused as asked: the NRC table held lists initial renewals only (a 40-year licence renewed to 60 years); the subsequent renewals to 80 years are not taken. Held: "
               "each initial renewal (a row is a plant's application), the units it covers (each unit named in its extended-operation dates, else one), those whose plant the NRC "
               "notes as permanently shut down, and the units the NRC lists as operating. A unit counted as renewed may since have closed.")
    A["q494"]["sentence"] = (f"Refused as asked: the licences to 80 years are not held. Held: the NRC has renewed {f['renewals_issued']:.0f} plants' licences from 40 years to 60, "
                             f"covering {f['units_renewed']:.0f} units, {f['renewed_plants_shut']:.0f} plants of which have since shut; {f['operating_units']:.0f} units run today.")

    # ---------------- q495: new reactor applications
    T = "nrc_new_reactor_applications"
    na = read(T)
    rows = [row(T, r.event_id, r.event_type, r.event_date, 1, "app", r.parties) for r in na.itertuples()]
    rows += [row(T, r.event_id, r.event_type, r.event_date, 1, f"kind_{r.event_type}", r.parties) for r in na.itertuples()]
    spec = [["count", "applications", "app"]] + [["count", f"kind_{k}", f"kind_{k}"] for k in sorted(na.event_type.unique())]
    f = answer("q495", "How many new reactors have companies asked the regulator to build, against ten years ago?", "", spec, rows, [T],
               "Refused in part: the NRC table held lists the advanced reactor applications under review now (construction permits, early site permits, limited work "
               "authorizations), dated 2025 and 2026; the applications of ten years ago, and large light-water reactor applications, are not in it. An application is not a reactor: "
               "one application may cover several units, and an early site permit asks only for the site.")
    A["q495"]["sentence"] = (f"Refused as to ten years ago, which is not held. Held: the NRC is reviewing {f['applications']:.0f} applications for advanced reactors, "
                             f"{f['kind_construction_permit_application']:.0f} of them to build, all filed in 2025 or 2026.")

    # ---------------- q496: new hydropower
    T = "ornl_hydropower_pipeline"
    hp = read(T)
    rows = []
    for r in hp.itertuples():
        mw = 0.0 if pd.isna(r.capacity_mw) else float(r.capacity_mw)
        rows.append(row(T, r.entity_id, "capacity_mw", r.status_date, mw, f"type_{r.project_type}", r.name))
        if r.status == "under_construction":
            rows.append(row(T, r.entity_id, "capacity_mw", r.status_date, mw, "type_uc", r.name))
    spec = []
    for k in sorted(set(hp.project_type)) + ["uc"]:
        spec += [["count", f"n_{k}", f"type_{k}"], ["sum", f"mw_{k}", f"type_{k}"]]
    f = answer("q496", "How much new hydropower is being built or planned in the US?", "", spec, rows, [T],
               "ORNL's US hydropower development pipeline (as of 31 December 2025): each project with a FERC permit, licence or exemption in process, by type (HY conventional "
               "hydropower, PSH pumped storage), capacity in MW, and those under construction. Upgrades at existing plants are not in it; a planned project may never be built.")
    A["q496"]["sentence"] = (f"Only {f['n_uc']:.0f} new hydropower projects are under construction in the US, {f['mw_uc']:.0f} MW in all; {f['n_HY']:.0f} conventional "
                             f"projects ({f['mw_HY']:,.0f} MW) and {f['n_PSH']:.0f} pumped-storage projects ({f['mw_PSH'] / 1000:.1f} GW) are planned.")

    # ================= EE. Bills, choices and use
    # ---------------- q497: homes on a supplier other than their utility
    T = "eia861_utility_sales"
    es = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_part", "x_state"])
    es = es[(es.variable == "residential_customers") & es.ts_utc.str[:4].isin(["2025", "2015"]) & es.value.notna()]
    rows = []; spec = []
    for y in ("2025", "2015"):
        e1 = es[es.ts_utc.str[:4] == y]
        for r in e1.itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"part_{r.x_part}_{y}", r.x_state))
            if r.x_part in ("B", "D"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"sup_{y}", r.x_state))
            if r.x_part in ("A", "B", "D"):
                rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"homes_{y}", r.x_state))
        spec += [["sum", f"part_{p}_{y}", f"part_{p}_{y}"] for p in "ABCD"]
        spec += [["sum", f"sup_homes_{y}", f"sup_{y}"], ["sum", f"all_homes_{y}", f"homes_{y}"], ["share", f"supplier_share_pct_{y}", f"sup_homes_{y}", f"all_homes_{y}"]]
    f = answer("q497", "How many American homes buy their electricity from a company other than their utility?", "", spec, rows, [T],
               "EIA-861's residential customers, each utility by state and part, observed rows only (EIA's imputed rows are not taken, so the totals are a little short), 2025 and "
               "2015. Part A: a utility selling power and delivery together; B: energy only, from a supplier that is not the wires utility; C: delivery only (the same homes as B, "
               "not added); D: Texas retail providers in the ERCOT market, which sell both. A home buying from a supplier is counted in B or D.")
    A["q497"]["sentence"] = (f"About {f['sup_homes_2025'] / 1e6:.0f} million American homes bought their electricity from a company other than their utility in 2025, "
                             f"{f['supplier_share_pct_2025']:.0f}% of all homes, against {f['supplier_share_pct_2015']:.0f}% in 2015; {f['part_D_2025'] / 1e6:.1f} million of them in Texas.")

    # ---------------- q498: efficiency programs
    T = "eia_energy_efficiency_state_annual"
    ee = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    p_ = ee.entity.str.split(":")
    ee = ee[(p_.str[2] == "reporting_year") & (p_.str[3] == "TOT") & ee.value.notna()]
    rows = []; spec = []
    for y in ("2019", "2013"):
        e1 = ee[ee.ts_utc.str[:4] == y]
        for r in e1[e1.variable == "energy_savings"].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"sav_{y}", r.entity.split(":")[1]))
        for r in e1[e1.variable.isin(["customer_incentive", "all_other_costs"])].itertuples():
            rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, f"cost_{y}", r.entity.split(":")[1]))
        spec += [["sum", f"savings_mwh_{y}", f"sav_{y}"], ["sum", f"cost_usd_{y}", f"cost_{y}"], ["count", f"states_{y}", f"sav_{y}"]]
    spec.append(["pct", "savings_change", "savings_mwh_2019", "savings_mwh_2013"])
    f = answer("q498", "How much electricity did utilities' efficiency programs save last year, against ten years before?", "", spec, rows, [T],
               "EIA-861's demand-side management: energy savings of the year's programs (MWh, reporting-year savings, all sectors) and their cost (customer incentives and all "
               "other costs, USD), summed over the states, for 2019 (the newest year held) and 2013 (the first). Last year is not held: the table ends in 2019. Savings are the "
               "utilities' own estimates.")
    sy = ee[ee.variable == "energy_savings"].groupby(ee.ts_utc.str[:4]).value.sum()
    f["savings_max"] = float(sy.max()); f["savings_max_year"] = float(sy.idxmax())
    A["q498"]["sentence"] = (f"Refused as to last year: the table ends in 2019. In 2019 utilities' efficiency programs saved {f['savings_mwh_2019'] / 1e6:.0f} million MWh, "
                             f"against {f['savings_mwh_2013'] / 1e6:.0f} million in 2013 (the first year held), at a cost of ${f['cost_usd_2019'] / 1e9:.1f} billion.")

    # ---------------- q499: fuel cost a MWh
    T = "eia_power_costs_annual"
    pc = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pc = pc[(pc.variable == "fuel_expense") & pc.ts_utc.str[:4].isin(["2025", "2015"])]
    rows = []; spec = []
    for r in pc.itertuples():
        k = r.entity.split(":")[-1] + "_" + r.ts_utc[:4]
        rows.append(row(T, r.entity, r.variable, r.ts_utc, r.value, k, k)); spec.append(["val", k, k])
    spec.append(["ratio", "gas_over_nuclear_2025", "gas_turbine_and_small_scale_2025", "nuclear_2025"])
    f = answer("q499", "What does a power plant pay in fuel for each megawatt-hour it makes, gas against coal against nuclear?", "", spec, rows, [T],
               "EIA's Electric Power Annual, investor-owned utilities' plants: fuel expense in USD a MWh by plant type, 2025 and 2015. Fossil steam plants are mostly coal, with "
               "some gas and oil; gas turbine and small scale plants are mostly gas. Investor-owned utilities' plants only; independent plants are not in it.")
    A["q499"]["sentence"] = (f"In 2025 a utility's gas turbine plants paid ${f['gas_turbine_and_small_scale_2025']:.2f} in fuel for each MWh, its steam plants (mostly coal) "
                             f"${f['fossil_steam_2025']:.2f}, and its nuclear plants ${f['nuclear_2025']:.2f}.")

    # ---------------- q500: record energy use
    T = "eia_primary_energy_monthly"
    pe = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    pe = pe[(pe.entity == "eia:TETCBUS") & (pe.variable == "consumption") & pe.value.notna()]
    pe = pe[pe.ts_utc.str[5:7].astype(int) <= 8]
    cnt = pe.groupby(pe.ts_utc.str[:4]).size()
    pe = pe[pe.ts_utc.str[:4].isin(cnt[cnt == 8].index)]
    rows = [row(T, r.entity, r.variable, r.ts_utc, r.value, f"y{r.ts_utc[:4]}", r.ts_utc[:7]) for r in pe.itertuples()]
    spec = [["sum", "jan_aug_2026", "y2026"], ["sum", "jan_aug_2025", "y2025"], ["sum", "jan_aug_2007", "y2007"], ["pct", "change_26_25", "jan_aug_2026", "jan_aug_2025"]]
    f = answer("q500", "Did the country use more energy this year than in any year before?", "", spec, rows, [T],
               "EIA's Monthly Energy Review: the country's total primary energy consumption, TBtu, January to August (the newest month held) of each year from 1973. A year is "
               "compared only on the same eight months. Primary energy counts the fuel; electricity's losses in plants are in it.")
    ys = pe.groupby(pe.ts_utc.str[:4]).value.sum()
    f["jan_aug_max"] = float(ys.max()); f["jan_aug_max_year"] = float(ys.idxmax())
    f["rank_2026"] = float(1 + (ys > ys["2026"]).sum()); f["years_held"] = float(len(ys))
    A["q500"]["sentence"] = (f"No: from January to August 2026 the country used {f['jan_aug_2026'] / 1000:.1f} quadrillion Btu of energy, {-f['change_26_25']:.1f}% less than in 2025 "
                             f"and below {f['jan_aug_max_year']:.0f}'s {f['jan_aug_max'] / 1000:.1f}; 2026 ranks {f['rank_2026']:.0f} of {f['years_held']:.0f} years.")
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_aa.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAA.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
