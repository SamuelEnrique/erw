"""Chain 920, Part AY, route 1: answer the twenty questions of questions_ay.md (q961 to q980) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q961.csv to q980.csv,
their .py and .do files, and answersAY.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ay.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(961, 981)]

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
    import calendar
    import re as re_
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def pc(a, b):
        return float(100 * (a / b - 1))

    def hshift(s, h):
        return (pd.to_datetime(s.str[:16], format="%Y-%m-%dT%H:%M") + pd.Timedelta(hours=h)).dt.strftime("%Y-%m-%dT%H:%M")

    def ndays(ym):
        return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]

    def span_days(y, mm):
        return sum(ndays(f"{y}-{m:02d}") for m in range(1, mm + 1))

    def ytd_frame(df, mm, years=None):
        """df with columns ym, value (one row a month); the sum over months 01..mm of each year that holds all of them."""
        z = df[df.ym.str[5:7].astype(int) <= mm].copy(); z["y"] = z.ym.str[:4]
        g = z.groupby("y").agg(n=("ym", "nunique"), s=("value", "sum"))
        g = g[g.n == mm]
        if years is not None:
            g = g[g.index.isin(years)]
        return {y: float(v) for y, v in g.s.items()}

    # ================= AY1. Fuel bought and sold
    # ---------------- q961
    T = "eia_crude_imports_by_country"
    ci = read(T, usecols=["entity", "ts_utc", "value"]); ci = ci[ci.entity.isin(["eia:MCRIMUSCA2", "eia:MCRIMUS2"]) & ci.value.notna()].copy()
    ci["ym"] = ci.ts_utc.str[:7]; ci["value"] = ci.value * ci.ym.map(ndays)
    c = ytd_frame(ci[ci.entity == "eia:MCRIMUSCA2"][["ym", "value"]], 9); u = ytd_frame(ci[ci.entity == "eia:MCRIMUS2"][["ym", "value"]], 9)
    ys = sorted(set(c) & set(u)); sh = {y: 100 * c[y] / u[y] for y in ys}
    rows = []
    f = answer("q961", "What share of the crude oil the US imported from January to September 2026 came from Canada, against the same months of each year held?", "", [], rows, [T],
               "In part: EIA's monthly imports of crude oil by country of origin (thousand barrels a day, weighted by each month's days), "
               "January to September of each year from 1973; Canada's series MCRIMUSCA2 over the US total MCRIMUS2.")
    set_("q961", f, "first_year", ys[0]); set_("q961", f, "years", len(ys))
    for y in ys:
        set_("q961", f, f"canada_share_pct_{y}", sh[y]); rows.append(row(T, "eia:MCRIMUSCA2", "Canada's share of crude imports", f"{y}-01-01T00:00:00Z", sh[y], "January to September (%)", y))
    for y in YRS:
        set_("q961", f, f"canada_kbbl_d_{y}", c[y] / span_days(y, 9)); set_("q961", f, f"total_kbbl_d_{y}", u[y] / span_days(y, 9))
    set_("q961", f, "record_year", max(ys, key=lambda y: (sh[y], y))); set_("q961", f, "rank_2026", sorted(ys, key=lambda y: -sh[y]).index("2026") + 1)
    set_("q961", f, "share_change_pt", sh["2026"] - sh["2025"])
    A["q961"]["sentence"] = (f"Canada sent {f['canada_share_pct_2026']:.1f}% of the crude oil the US imported from January to September 2026 "
                             f"({f['canada_kbbl_d_2026']:,.0f} thousand barrels a day of {f['total_kbbl_d_2026']:,.0f}), the largest share in those months of any of the "
                             f"{f['years']} years held since 1973; {f['canada_share_pct_2025']:.1f}% in 2025.")
    assert f["record_year"] == "2026"

    # ---------------- q962
    T = "eia_power_plant_fuel_costs"
    fc = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    fc = fc[fc.entity.isin(["eia:plant_fuel_cost:US:NG", "eia:plant_fuel_cost:US:COW"]) & (fc.variable == "cost_per_mmbtu") & fc.value.notna()].copy()
    fc["fu"] = fc.entity.str.split(":").str[-1]; fc["ym"] = fc.ts_utc.str[:7]; fc = fc.drop_duplicates(["fu", "ym"], keep="last")
    rows = []
    f = answer("q962", "What did America's power plants pay for natural gas and for coal from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: EIA's average cost of fuel delivered to power plants, US total, USD per MMBtu; the simple mean of the nine monthly "
               "figures (the table holds no quantities to weight them); the table begins in January 2019.")
    for fu in ("NG", "COW"):
        z = fc[fc.fu == fu]; z9 = z[z.ym.str[5:7] <= "09"].copy(); z9["y"] = z9.ym.str[:4]
        g = z9.groupby("y").agg(n=("ym", "nunique"), m=("value", "mean")); g = g[g.n == 9]
        for y, v_ in g.m.items():
            set_("q962", f, f"{fu}_usd_mmbtu_{y}", float(v_)); rows.append(row(T, f"eia:plant_fuel_cost:US:{fu}", "cost_per_mmbtu, mean", f"{y}-01-01T00:00:00Z", float(v_), "January to September (USD/MMBtu)", y))
        set_("q962", f, f"{fu}_change_pct", pc(f[f"{fu}_usd_mmbtu_2026"], f[f"{fu}_usd_mmbtu_2025"]))
        set_("q962", f, f"{fu}_years", int(len(g))); set_("q962", f, f"{fu}_max_year", max(g.index, key=lambda y: (g.m[y], y)))
        zz = z.set_index("ym").value; set_("q962", f, f"{fu}_sep_2026", float(zz["2026-09"])); set_("q962", f, f"{fu}_sep_2025", float(zz["2025-09"]))
    set_("q962", f, "gas_over_coal_2026", f["NG_usd_mmbtu_2026"] / f["COW_usd_mmbtu_2026"])
    A["q962"]["sentence"] = (f"From January to September 2026 America's power plants paid on average ${f['NG_usd_mmbtu_2026']:.2f} per MMBtu for natural gas, "
                             f"{f['NG_change_pct']:.0f}% more than the ${f['NG_usd_mmbtu_2025']:.2f} of the same months of 2025, and ${f['COW_usd_mmbtu_2026']:.2f} for coal, "
                             f"{f['COW_change_pct']:.0f}% more.")

    # ---------------- q963
    T = "eia_petroleum_exports_by_destination"
    pe = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    pe = pe[pe.entity.str.endswith(":EPLLPA") & (pe.variable == "exports") & pe.value.notna() & pe.ts_utc.str[:4].isin(YRS) & (pe.ts_utc.str[5:7] <= "07")].copy()
    pe["y"] = pe.ts_utc.str[:4]
    tot = pe[pe.entity == "eia_petroleum_exports:NUS-Z00:EPLLPA"].groupby("y").value.sum()
    cc = pe[pe.entity != "eia_petroleum_exports:NUS-Z00:EPLLPA"].copy(); cc["c"] = cc.node.str.split(",").str[0]
    by = cc.groupby(["c", "y"]).value.sum().unstack(fill_value=0.0)
    for y in YRS:
        if y not in by.columns:
            by[y] = 0.0
    rows = []
    f = answer("q963", "How much propane did the US send abroad from January to July 2026, against the same months of 2025, and to which country most?", "", [], rows, [T],
               "In part: EIA's exports of propane (product EPLLPA) by country of destination, thousand barrels, January to July of each year; "
               "the U.S. total series beside the countries' sum, as a check.")
    for y in YRS:
        b = by[y]; b = b[b.index.isin(cc[cc.y == y].c.unique())]
        set_("q963", f, f"total_kbbl_{y}", float(tot[y])); set_("q963", f, f"countries_sum_kbbl_{y}", float(b.sum())); set_("q963", f, f"countries_{y}", int((b > 0).sum()))
        top = max(b.index, key=lambda k: (b[k], k)); set_("q963", f, f"top_country_{y}", top); set_("q963", f, f"top_kbbl_{y}", float(b[top])); set_("q963", f, f"top_share_pct_{y}", float(100 * b[top] / tot[y]))
        for k in ("JPN", "CHN", "KOR", "IND", "MEX", "CAN"):
            set_("q963", f, f"{k}_kbbl_{y}", float(by[y].get(k, 0.0)))
        rows.append(row(T, "eia_petroleum_exports:NUS-Z00:EPLLPA", "exports, sum", f"{y}-01-01T00:00:00Z", float(tot[y]), "January to July (thousand barrels)", "US total"))
    for k in by.index:
        for y in YRS:
            rows.append(row(T, f"country:{k}", "propane exports, sum", f"{y}-01-01T00:00:00Z", float(by.loc[k, y]), "January to July (thousand barrels)", k))
    set_("q963", f, "total_change_pct", pc(tot["2026"], tot["2025"]))
    set_("q963", f, "CHN_change_pct", pc(by.loc["CHN", "2026"], by.loc["CHN", "2025"])); set_("q963", f, "JPN_change_pct", pc(by.loc["JPN", "2026"], by.loc["JPN", "2025"]))
    ch = {k: float(by.loc[k, "2026"] - by.loc[k, "2025"]) for k in by.index}
    set_("q963", f, "top_rise_country", max(ch, key=lambda k: (ch[k], k))); set_("q963", f, "top_rise_kbbl", max(ch.values()))
    set_("q963", f, "top_fall_country", min(ch, key=lambda k: (ch[k], k))); set_("q963", f, "top_fall_kbbl", min(ch.values()))
    A["q963"]["sentence"] = (f"The US sent abroad {f['total_kbbl_2026'] / 1e3:.0f} million barrels of propane from January to July 2026, {f['total_change_pct']:.0f}% more than "
                             f"the {f['total_kbbl_2025'] / 1e3:.0f} million of the same months of 2025; Japan took the most, {f['top_share_pct_2026']:.0f}%, while China took "
                             f"{abs(f['CHN_change_pct']):.0f}% less and India more than three times as much.")
    assert f["top_country_2026"] == "JPN" and f["top_rise_country"] == "IND" and f["IND_kbbl_2026"] > 3 * f["IND_kbbl_2025"]

    # ---------------- q964
    T = "eia_world_oil_monthly"
    wo = chunks(T, ["entity", "variable", "ts_utc", "value", "node", "x_area"], lambda ch_: ch_[ch_.entity.str.endswith(":57") & (ch_.variable == "production") & ch_.value.notna()])
    wo["code"] = wo.entity.str.split(":").str[1]; wo = wo[(wo.x_area == "country") | (wo.code == "WORL")].copy(); wo["ym"] = wo.ts_utc.str[:7]
    nmw = wo.drop_duplicates("code", keep="last").set_index("code").node.str.split(",").str[0]
    last = wo[wo.code == "USA"].ym.max(); mm = int(last[5:7])
    z = wo[wo.ym.str[:4].isin(YRS) & (wo.ym.str[5:7].astype(int) <= mm)].drop_duplicates(["code", "ym"], keep="last").copy()
    z["w"] = z.value * z.ym.map(ndays); z["y"] = z.ym.str[:4]
    g = z.groupby(["code", "y"]).agg(n=("ym", "nunique"), w=("w", "sum")).reset_index()
    full = g[g.n == mm].groupby("code").y.nunique(); full = full[full == 2].index
    av = g[g.code.isin(full)].set_index(["code", "y"]).w
    avg = {k: {y: float(av[(k, y)]) / span_days(y, mm) for y in YRS} for k in full}
    cs = [k for k in avg if k != "WORL"]
    rows = []
    f = answer("q964", "Which country added the most oil output from January to July 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: the newest month held is June 2026, so January to June. EIA's international statistics, crude oil including lease "
               "condensate (product 57), thousand barrels a day weighted by each month's days; countries only, with EIA's world total beside.")
    set_("q964", f, "last_month", last); set_("q964", f, "countries", len(cs))
    ch = {k: avg[k]["2026"] - avg[k]["2025"] for k in cs}
    order = sorted(cs, key=lambda k: (-ch[k], k))
    for i, k in enumerate(order[:5]):
        set_("q964", f, f"rise{i + 1}_country", nmw[k]); set_("q964", f, f"rise{i + 1}_kbbl_d", ch[k]); set_("q964", f, f"rise{i + 1}_2026_kbbl_d", avg[k]["2026"])
    for i, k in enumerate(order[::-1][:3]):
        set_("q964", f, f"fall{i + 1}_country", nmw[k]); set_("q964", f, f"fall{i + 1}_kbbl_d", ch[k])
    for k in ("USA", "SAU", "RUS", "CAN", "GUY", "BRA", "WORL"):
        for y in YRS:
            set_("q964", f, f"{k}_kbbl_d_{y}", avg[k][y])
    set_("q964", f, "world_change_kbbl_d", avg["WORL"]["2026"] - avg["WORL"]["2025"])
    # Round Y49 (Y43): the fall month by month, the eight Gulf producers, its rank in the record
    WM = wo.drop_duplicates(["code", "ym"], keep="last").pivot(index="ym", columns="code", values="value").sort_index()
    GULF = ["IRQ", "SAU", "KWT", "ARE", "QAT", "IRN", "OMN", "BHR"]
    ww = WM["WORL"].dropna(); g8 = WM[GULF].sum(axis=1)
    set_("q964", f, "world_first_month", ww.index[0])
    for k in ww.index[ww.index >= "2025-01"]:
        set_("q964", f, f"world_kbbl_d_{k}", float(ww[k])); set_("q964", f, f"gulf8_kbbl_d_{k}", float(g8[k]))
    for c_ in GULF:
        for k in ("2026-02", "2026-05", "2026-06"):
            set_("q964", f, f"{c_}_kbbl_d_{k}", float(WM.loc[k, c_]))
    d3 = (ww - ww.shift(3)).dropna(); st = pd.Series(ww.index, index=ww.index).shift(3)
    t1 = min(d3.index, key=lambda k: (d3[k], k))
    set_("q964", f, "fall3m_1_kbbl_d", float(d3[t1])); set_("q964", f, "fall3m_1_from", st[t1]); set_("q964", f, "fall3m_1_to", t1)
    t2 = min([k for k in d3.index if st[k][:4] != st[t1][:4]], key=lambda k: (d3[k], k))
    set_("q964", f, "fall3m_other_year_kbbl_d", float(d3[t2])); set_("q964", f, "fall3m_other_year_from", st[t2]); set_("q964", f, "fall3m_other_year_to", t2)
    d1 = (ww - ww.shift(1)).dropna().sort_values()
    for i in range(2):
        set_("q964", f, f"fall1m_{i + 1}_kbbl_d", float(d1.iloc[i])); set_("q964", f, f"fall1m_{i + 1}_month", d1.index[i])
    set_("q964", f, "may_2026_lowest_since", max(k for k in ww.index if k < "2026-05" and ww[k] <= ww["2026-05"]))
    set_("q964", f, "gulf8_feb_may_change_kbbl_d", float(g8["2026-05"] - g8["2026-02"]))
    set_("q964", f, "rest_feb_may_change_kbbl_d", float((ww["2026-05"] - g8["2026-05"]) - (ww["2026-02"] - g8["2026-02"])))
    wd = pd.DataFrame({"v": ww}); wd["y"] = wd.index.str[:4].astype(int); wd["m"] = wd.index.str[5:7].astype(int); wd["d"] = [ndays(k) for k in wd.index]
    wd = wd[wd.m <= 6]; gg = wd.groupby("y").apply(lambda z: pd.Series({"n": len(z), "a": (z.v * z.d).sum() / z.d.sum()}))
    gg = gg[gg.n == 6].a
    hc = {y: float(gg[y] - gg[y - 1]) for y in gg.index if y - 1 in gg.index}
    set_("q964", f, "h1_years_compared", len(hc)); set_("q964", f, "h1_rank_2026", sorted(hc, key=lambda y: hc[y]).index(2026) + 1)
    set_("q964", f, "h1_larger_falls", ",".join(str(y) for y in sorted(hc) if hc[y] < hc[2026])); set_("q964", f, "h1_change_2020_kbbl_d", hc[2020])
    for k in ww.index[ww.index >= "2025-01"]:
        rows.append(row(T, "eia_intl:WORL:57", "production", f"{k}-01T00:00:00Z", float(ww[k]), "world, each month (thousand barrels a day)", k))
        rows.append(row(T, "eia_intl:GULF8:57", "production, sum of eight", f"{k}-01T00:00:00Z", float(g8[k]), "Iraq, Saudi Arabia, Kuwait, UAE, Qatar, Iran, Oman, Bahrain (thousand barrels a day)", k))
    for k in order[:10] + order[::-1][:10] + ["WORL"]:
        for y in YRS:
            rows.append(row(T, f"eia_intl:{k}:57", "production, mean", f"{y}-01-01T00:00:00Z", avg[k][y], "January to June (thousand barrels a day)", nmw[k]))
    A["q964"]["sentence"] = (f"In part (January to June, the newest months held): Brazil added the most crude oil, {f['rise1_kbbl_d']:,.0f} thousand barrels a day more than in "
                             f"the same months of 2025, then Guyana and the US; the world made {abs(f['world_change_kbbl_d']):,.0f} thousand barrels a day less, with Iraq, "
                             f"Saudi Arabia and Kuwait down the most.")
    assert f["rise1_country"] == "Brazil" and f["rise2_country"] == "Guyana" and f["rise3_country"] == "United States" and f["world_change_kbbl_d"] < 0
    assert [f["fall1_country"], f["fall2_country"], f["fall3_country"]] == ["Iraq", "Saudi Arabia", "Kuwait"]

    # ---------------- q965
    T = "eia_gas_production_state_monthly"
    gp = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo", "node"])
    gp = gp[(gp.variable == "marketed_production") & gp.value.notna() & gp.ts_utc.str[:4].isin(YRS) & (gp.ts_utc.str[5:7] <= "07")].copy()
    gp["geo"] = gp.geo.fillna("").astype(str)
    gp = gp[gp.geo.str.startswith("US-") | gp.entity.str.endswith("N9050US")].copy()
    gp["k"] = gp.geo.where(gp.geo.str.startswith("US-"), "US"); gp["y"] = gp.ts_utc.str[:4]
    nmg = gp.drop_duplicates("k", keep="last").set_index("k").node.str.split(" Natural Gas").str[0]
    G = gp.groupby(["k", "y"]).value.sum().unstack(fill_value=0.0)
    sts = [s for s in G.index if s != "US" and G.loc[s, "2025"] > 0 and G.loc[s, "2026"] > 0]
    rows = []
    f = answer("q965", "Which state added the most natural gas output from January to July 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: EIA's marketed production by state (MMcf), January to July of each year; the states whose monthly series reach 2026; "
               "the federal offshore Gulf is not a state and is left out (the US total includes it).")
    set_("q965", f, "states", len(sts))
    for y in YRS:
        set_("q965", f, f"us_mmcf_{y}", float(G.loc["US", y])); set_("q965", f, f"states_sum_mmcf_{y}", float(sum(G.loc[s, y] for s in sts)))
    set_("q965", f, "us_change_pct", pc(G.loc["US", "2026"], G.loc["US", "2025"]))
    ch = {s: float(G.loc[s, "2026"] - G.loc[s, "2025"]) for s in sts}
    order = sorted(sts, key=lambda s: (-ch[s], s))
    for i, s in enumerate(order[:3]):
        set_("q965", f, f"rise{i + 1}_state", nmg[s]); set_("q965", f, f"rise{i + 1}_mmcf", ch[s]); set_("q965", f, f"rise{i + 1}_pct", pc(G.loc[s, "2026"], G.loc[s, "2025"]))
    for i, s in enumerate(order[::-1][:2]):
        set_("q965", f, f"fall{i + 1}_state", nmg[s]); set_("q965", f, f"fall{i + 1}_mmcf", ch[s])
    set_("q965", f, "top_state_2026", nmg[max(sts, key=lambda s: (G.loc[s, "2026"], s))])
    for s in ("US-TX", "US-PA", "US-LA", "US-WV", "US-NM"):
        for y in YRS:
            set_("q965", f, f"{s}_mmcf_{y}", float(G.loc[s, y]))
    for s in sts + ["US"]:
        for y in YRS:
            rows.append(row(T, f"state:{s}", "marketed_production, sum", f"{y}-01-01T00:00:00Z", float(G.loc[s, y]), "January to July (MMcf)", nmg[s]))
    A["q965"]["sentence"] = (f"Texas added the most natural gas, {f['rise1_mmcf'] / 1e3:,.0f} billion cubic feet more from January to July 2026 than in the same months of 2025 "
                             f"({f['rise1_pct']:.1f}% more), then New Mexico and Louisiana; US marketed production rose {f['us_change_pct']:.1f}%.")
    assert f["rise1_state"] == "Texas" and f["rise2_state"] == "New Mexico" and f["rise3_state"] == "Louisiana"

    # ---------------- q966, q967
    for q, T, e, what, careful in (("q966", "eia_ngl_production_monthly", "eia_ngl_production:M_EPL2_FPF_NUS_MBBL", "natural gas liquids",
                                     "EIA's US field production of natural gas liquids (thousand barrels), January to July of each year from 1981."),
                                    ("q967", "eia_oxygenate_production_monthly", "eia_oxygenate_production:M_EPOOXE_YOP_NUS_1", "fuel ethanol",
                                     "EIA's US oxygenate plant production of fuel ethanol (thousand barrels), January to July of each year from 1981.")):
        d = read(T, usecols=["entity", "ts_utc", "value"]); d = d[(d.entity == e) & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
        s = ytd_frame(d.drop_duplicates("ym", keep="last")[["ym", "value"]], 7); ys = sorted(s)
        rows = []
        qt = ("Did the US make more natural gas liquids from January to July 2026 than in the same months of any year held?" if q == "q966" else
              "Did the US make more fuel ethanol from January to July 2026 than in the same months of 2025?")
        f = answer(q, qt, "", [], rows, [T], careful)
        set_(q, f, "first_year", ys[0]); set_(q, f, "years", len(ys))
        for y in ys:
            set_(q, f, f"kbbl_{y}", s[y]); rows.append(row(T, e, "sum", f"{y}-01-01T00:00:00Z", s[y], "January to July (thousand barrels)", y))
        set_(q, f, "record_year", max(ys, key=lambda y: (s[y], y))); set_(q, f, "change_pct", pc(s["2026"], s["2025"]))
        if q == "q966":
            set_(q, f, "kbbl_d_2026", s["2026"] / span_days("2026", 7)); set_(q, f, "kbbl_d_2025", s["2025"] / span_days("2025", 7))
            set_(q, f, "kbbl_2016", s["2016"]); set_(q, f, "times_2016", s["2026"] / s["2016"])
            A[q]["sentence"] = (f"Yes: the US made {f['kbbl_d_2026']:,.0f} thousand barrels a day of natural gas liquids from January to July 2026, {f['change_pct']:.1f}% more "
                                f"than in the same months of 2025 and the most of the {f['years']} years held since 1981, {f['times_2016']:.1f} times 2016's.")
        else:
            set_(q, f, "rank_2026", sorted(ys, key=lambda y: -s[y]).index("2026") + 1); set_(q, f, "kbbl_d_2026", s["2026"] / span_days("2026", 7))
            A[q]["sentence"] = (f"Yes: the US made {f['kbbl_2026'] / 1e3:.0f} million barrels of fuel ethanol from January to July 2026, {f['change_pct']:.1f}% more than in the "
                                f"same months of 2025, the most in those months of any of the {f['years']} years held since 1981.")
        assert f["record_year"] == "2026"

    # ---------------- q968
    T = "eia_padd_rail_barge_movements_monthly"
    rr = read(T, usecols=["entity", "ts_utc", "value", "node"])
    rr = rr[rr.entity.str.match(r"^eia_padd_movements:ESM_EPC0_RAIL_R\d0-R\d0_MBBL$") & rr.value.notna()].copy(); rr["ym"] = rr.ts_utc.str[:7]
    s = ytd_frame(rr.groupby("ym").value.sum().reset_index(), 7); ys = sorted(s)
    rows = []
    f = answer("q968", "How much crude oil moved by rail from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "In part: EIA's receipts of crude oil by rail between the five PADD regions of the US (thousand barrels), January to July of each "
               "year from 2011, the first year whose seven months are held; imports by rail from Canada are not in it.")
    set_("q968", f, "first_year", ys[0]); set_("q968", f, "years", len(ys))
    for y in ys:
        set_("q968", f, f"kbbl_{y}", s[y]); rows.append(row(T, "rail:PADD to PADD", "crude oil by rail, sum", f"{y}-01-01T00:00:00Z", s[y], "January to July (thousand barrels)", y))
    set_("q968", f, "peak_year", max(ys, key=lambda y: (s[y], y))); set_("q968", f, "low_year", min(ys, key=lambda y: (s[y], y)))
    set_("q968", f, "change_pct", pc(s["2026"], s["2025"])); set_("q968", f, "share_of_peak_pct", 100 * s["2026"] / max(s.values()))
    set_("q968", f, "kbbl_d_2026", s["2026"] / span_days("2026", 7))
    r26 = rr[(rr.ym.str[:4] == "2026") & (rr.ym.str[5:7] <= "07")].groupby("node").value.sum()
    top = max(r26.index, key=lambda k: (r26[k], k)); set_("q968", f, "top_route_2026", top); set_("q968", f, "top_route_kbbl_2026", float(r26[top]))
    A["q968"]["sentence"] = (f"In part (between US regions): {f['kbbl_2026'] / 1e3:.1f} million barrels of crude oil moved by rail from January to July 2026, {f['change_pct']:.0f}% more "
                             f"than in the same months of 2025 but a third of 2014's peak; most of it went from the Midwest to the West Coast.")
    assert f["peak_year"] == "2014" and 30 <= f["share_of_peak_pct"] <= 36 and top.startswith("West Coast (PADD 5) Receipts by Rail from Midwest")

    # ---------------- q969
    T = "eia_crude_stream_prices"
    sp = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"]); sp = sp[sp.value.notna()].copy(); sp["ym"] = sp.ts_utc.str[:7]
    sp = sp.drop_duplicates(["entity", "variable", "ym"], keep="last")
    nms = sp.drop_duplicates(["entity", "variable"], keep="last").set_index(["entity", "variable"]).node
    z = sp[sp.ym.str[:4].isin(YRS) & (sp.ym.str[5:7] <= "09")].copy(); z["y"] = z.ym.str[:4]
    g = z.groupby(["entity", "variable", "y"]).agg(n=("ym", "nunique"), m=("value", "mean")).reset_index()
    ok = g[g.n == 9].groupby(["entity", "variable"]).y.nunique(); ok = ok[ok == 2].index
    gm = g.set_index(["entity", "variable", "y"]).m
    avg = {k: {y: float(gm[(k[0], k[1], y)]) for y in YRS} for k in ok}
    rows = []
    f = answer("q969", "Which crude oil's price fell the most from January to October 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: January to September, the months every stream holds in 2026; the simple mean of EIA's monthly prices (USD a barrel). "
               "First purchase prices, landed and free-on-board costs of imports and refiners' acquisition costs are each a stream's own measure.")
    set_("q969", f, "streams", len(avg))
    ch = {k: pc(avg[k]["2026"], avg[k]["2025"]) for k in avg}
    lo = min(ch, key=lambda k: (ch[k], k)); hi = max(ch, key=lambda k: (ch[k], k))
    set_("q969", f, "least_rise_stream", f"{nms[lo]} ({lo[1]})"); set_("q969", f, "least_rise_pct", ch[lo])
    set_("q969", f, "most_rise_stream", f"{nms[hi]} ({hi[1]})"); set_("q969", f, "most_rise_pct", ch[hi])
    set_("q969", f, "streams_fell", sum(1 for k in ch if ch[k] < 0))
    for e, var, tag in (("eia:F003048623", "first_purchase_price", "wti"), ("eia:R0000____3", "refiner_acquisition_cost", "rac"), ("eia:ICA2440008", "landed_cost", "bow_river"),
                        ("eia:F005071__3", "first_purchase_price", "ans")):
        for y in YRS:
            set_("q969", f, f"{tag}_usd_{y}", avg[(e, var)][y])
        set_("q969", f, f"{tag}_change_pct", ch[(e, var)])
    for k in sorted(avg):
        for y in YRS:
            rows.append(row(T, k[0], f"{k[1]}, mean", f"{y}-01-01T00:00:00Z", avg[k][y], "January to September (USD a barrel)", nms[k]))
    w = sp[(sp.entity == "eia:F003048623") & (sp.variable == "first_purchase_price")].set_index("ym").value
    set_("q969", f, "wti_sep_2026", float(w["2026-09"])); set_("q969", f, "wti_sep_2025", float(w["2025-09"]))
    set_("q969", f, "wti_max_month", max(w.index, key=lambda k: (w[k], k))); set_("q969", f, "wti_max_usd", float(w.max())); set_("q969", f, "wti_first_month", w.index.min())
    A["q969"]["sentence"] = (f"None fell: every one of the {f['streams']} crude oil prices EIA holds for each month rose from January to September 2026, by "
                             f"{f['least_rise_pct']:.0f}% to {f['most_rise_pct']:.0f}%; West Texas Intermediate at the wellhead averaged ${f['wti_usd_2026']:.2f} a barrel "
                             f"against ${f['wti_usd_2025']:.2f}, {f['wti_change_pct']:.0f}% more, and ${f['wti_sep_2026']:.2f} in September.")
    assert f["streams_fell"] == 0

    # ---------------- q970
    T = "eia_refinery_weekly"
    rw = read(T, usecols=["node"])
    rows = []
    f = answer("q970", "How much gasoline did America's refineries make in the weeks of 2026 held, against the same weeks of 2025?", "", [], rows, [T],
               "Refused as asked: the table holds refinery inputs (crude oil, gasoline blending components, ethanol), no gasoline produced.")
    set_("q970", f, "refused", "eia_refinery_weekly holds refinery inputs, no gasoline produced"); set_("q970", f, "us_series", int(rw.node.dropna()[rw.node.dropna().str.startswith("U.S.")].nunique()))
    A["q970"]["sentence"] = "Refused as asked: the table holds refinery inputs (crude oil, gasoline blending components, ethanol), no gasoline produced."
    A["q970"]["refused"] = True

    # ================= AY2. Power at home
    # ---------------- q971
    T = "eia_nuclear_outages_daily"
    no = read(T, usecols=["variable", "ts_utc", "value"]); no = no[no.value.notna()].copy(); no["d"] = no.ts_utc.str[:10]
    V = no.drop_duplicates(["variable", "d"], keep="last").pivot(index="d", columns="variable", values="value")
    lastd = V.outage.dropna().index.max()
    rows = []
    f = answer("q971", "How much of America's nuclear capacity was out of service, on average, from 1 to 16 December 2026, against the same days of each year held?", "", [], rows, [T],
               "EIA's daily estimate, from the NRC's reactor status reports, of the US nuclear fleet's capacity and the capacity out of service "
               "(MW), 1 to 16 December of each year from 2007.")
    set_("q971", f, "last_day", lastd)
    mo = {}; sh = {}; cap = {}
    for y in sorted({d[:4] for d in V.outage.dropna().index}):
        ds = [f"{y}-12-{k:02d}" for k in range(1, 17)]
        z = V.reindex(ds)
        if z[["outage", "capacity", "outage_share"]].notna().all().all():
            mo[y] = float(z.outage.mean()); sh[y] = float(100 * z.outage_share.mean()); cap[y] = float(z.capacity.mean())
    yy = sorted(mo); set_("q971", f, "years", len(yy)); set_("q971", f, "first_year", yy[0])
    for y in yy:
        set_("q971", f, f"outage_mw_{y}", mo[y]); set_("q971", f, f"outage_pct_{y}", sh[y]); set_("q971", f, f"capacity_mw_{y}", cap[y])
        rows.append(row(T, "eia_nuclear_outages:US", "outage, mean", f"{y}-12-01T00:00:00Z", mo[y], "1 to 16 December (MW)", y))
    set_("q971", f, "rank_low_2026", sorted(yy, key=lambda y: mo[y]).index("2026") + 1)
    set_("q971", f, "lowest_year", min(yy, key=lambda y: (mo[y], y))); set_("q971", f, "highest_year", max(yy, key=lambda y: (mo[y], y)))
    set_("q971", f, "mean_other_years_mw", float(sum(mo[y] for y in yy if y != "2026") / (len(yy) - 1)))
    d26 = V.outage[(V.index >= "2026-12-01") & (V.index <= "2026-12-16")].dropna()
    md = max(d26.index, key=lambda d: (d26[d], d)); set_("q971", f, "max_day_2026", md); set_("q971", f, "max_day_2026_mw", float(d26[md])); set_("q971", f, "min_day_2026_mw", float(d26.min()))
    A["q971"]["sentence"] = (f"About {f['outage_mw_2026'] / 1e3:.1f} GW, {f['outage_pct_2026']:.1f}% of the fleet, was out of service on an average day from 1 to 16 December 2026, "
                             f"more than twice the {f['outage_mw_2025'] / 1e3:.1f} GW of those days of 2025 and a little above the {f['mean_other_years_mw'] / 1e3:.1f} GW average "
                             f"of the {f['years'] - 1} years before since 2007.")

    # ---------------- q972
    T = "eia_sector_energy_consumption_monthly"
    se = read(T, usecols=["entity", "ts_utc", "value"]); se = se[se.value.notna()].copy(); se["ym"] = se.ts_utc.str[:7]
    rows = []
    f = answer("q972", "Which part of America's economy used the most more energy from January to August 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: the table holds the industrial and commercial sectors only, EIA's Monthly Energy Review series TNICBUS and TNCCBUS (total "
               "energy consumed by the sector, TBtu), with end use (TEICBUS, TECCBUS) and electricity sales (ESICBUS, ESCCBUS) beside; homes and "
               "transport are not in it.")
    for e, tag in (("eia:TNICBUS", "industrial"), ("eia:TNCCBUS", "commercial"), ("eia:TEICBUS", "industrial_end_use"), ("eia:TECCBUS", "commercial_end_use"),
                   ("eia:ESICBUS", "industrial_electricity"), ("eia:ESCCBUS", "commercial_electricity")):
        s = ytd_frame(se[se.entity == e].drop_duplicates("ym", keep="last")[["ym", "value"]], 8, YRS)
        for y in YRS:
            set_("q972", f, f"{tag}_tbtu_{y}", s[y]); rows.append(row(T, e, "energy_consumption, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (TBtu)", tag))
        set_("q972", f, f"{tag}_change_pct", pc(s["2026"], s["2025"]))
    set_("q972", f, "last_month", se[se.entity == "eia:TNICBUS"].ym.max())
    set_("q972", f, "more", "industrial" if f["industrial_tbtu_2026"] - f["industrial_tbtu_2025"] > f["commercial_tbtu_2026"] - f["commercial_tbtu_2025"] else "commercial")
    A["q972"]["sentence"] = (f"In part (industry and commerce only): both used about the same as a year before from January to August 2026, industry "
                             f"{f['industrial_change_pct']:.1f}% more and commerce {f['commercial_change_pct']:.1f}% more; the electricity commerce bought rose "
                             f"{f['commercial_electricity_change_pct']:.1f}%, industry's {f['industrial_electricity_change_pct']:.1f}%.")

    # ---------------- q973
    T = "aeso_alberta_load_hourly"
    ab = read(T, usecols=["variable", "ts_utc", "value"]); ab = ab[(ab.variable == "ail_demand") & ab.value.notna()].copy()
    ab["loct"] = hshift(ab.ts_utc, -7); ab = ab[ab.loct.str[:4].isin(YRS) & (ab.loct.str[5:10] <= "10-22")].copy(); ab["h"] = ab.loct.str[:13]
    ab = ab.drop_duplicates("h", keep="last"); ab["y"] = ab.h.str[:4]
    rows = []
    f = answer("q973", "What was Alberta's busiest hour from 1 January to 23 October 2026, against the same span of 2025?", "", [], rows, [T],
               "In part: AESO's Alberta internal load (MW), hours in Mountain Standard Time (UTC less 7 hours, the hour's start), 1 January to "
               "22 October of each year, the whole days held.")
    for y in YRS:
        z = ab[ab.y == y]; top = max(zip(z.value, z.h))
        set_("q973", f, f"peak_mw_{y}", float(top[0])); set_("q973", f, f"peak_hour_mst_{y}", top[1]); set_("q973", f, f"hours_{y}", int(len(z)))
        set_("q973", f, f"mean_mw_{y}", float(z.value.mean())); set_("q973", f, f"energy_mwh_{y}", float(z.value.sum()))
        rows.append(row(T, "aeso:alberta", "ail_demand, highest hour", top[1] + ":00:00Z", float(top[0]), "1 January to 22 October (MST)", y))
    set_("q973", f, "peak_change_pct", pc(f["peak_mw_2026"], f["peak_mw_2025"])); set_("q973", f, "mean_change_pct", pc(f["mean_mw_2026"], f["mean_mw_2025"]))
    A["q973"]["sentence"] = (f"Alberta's busiest hour of 2026 to 22 October came at 6 pm on 17 February, {f['peak_mw_2026']:,.0f} MW, {f['peak_change_pct']:.1f}% above 2025's "
                             f"{f['peak_mw_2025']:,.0f} MW at 6 pm on 3 February; on average it used {f['mean_change_pct']:.1f}% more each hour.")
    assert f["peak_hour_mst_2026"] == "2026-02-17T18" and f["peak_hour_mst_2025"] == "2025-02-03T18"

    # ---------------- q974
    T = "bpa_ba_hourly"
    bp = read(T, usecols=["variable", "ts_utc", "value"]); bp = bp[bp.value.notna() & (bp.ts_utc.str[5:10] <= "10-22")].copy(); bp["y"] = bp.ts_utc.str[:4]
    Bp = bp.groupby(["y", "variable"]).value.sum(); nh = bp[bp.variable == "hydro_generation"].groupby("y").size()
    ys = sorted(nh.index)
    rows = []
    f = answer("q974", "How much power did the Northwest's federal grid make from water from 1 January to 22 October 2026, against the same span of 2025?", "", [], rows, [T],
               "The Bonneville Power Administration's balancing authority, hydro generation each hour (MW, so MWh), UTC days 1 January to "
               "22 October of each year from 2020; load, wind, nuclear and net interchange (out positive) beside.")
    for y in ys:
        set_("q974", f, f"hydro_mwh_{y}", float(Bp[(y, "hydro_generation")])); set_("q974", f, f"hours_{y}", int(nh[y]))
        rows.append(row(T, "bpa:bpat", "hydro_generation, sum", f"{y}-01-01T00:00:00Z", float(Bp[(y, "hydro_generation")]), "1 January to 22 October (MWh)", y))
    for y in YRS:
        for k in ("load", "wind_generation", "nuclear_generation", "net_interchange"):
            set_("q974", f, f"{k}_mwh_{y}", float(Bp[(y, k)]))
    set_("q974", f, "hydro_change_pct", pc(Bp[("2026", "hydro_generation")], Bp[("2025", "hydro_generation")]))
    set_("q974", f, "lowest_year", min(ys, key=lambda y: (Bp[(y, "hydro_generation")], y))); set_("q974", f, "years", len(ys))
    set_("q974", f, "net_export_change_pct", pc(Bp[("2026", "net_interchange")], Bp[("2025", "net_interchange")]))
    A["q974"]["sentence"] = (f"The Bonneville Power Administration's dams made {f['hydro_mwh_2026'] / 1e6:.1f} million MWh from 1 January to 22 October 2026, {f['hydro_change_pct']:.0f}% "
                             f"more than the {f['hydro_mwh_2025'] / 1e6:.1f} million of the same days of 2025, and it sent its neighbours {f['net_export_change_pct']:.0f}% more, net.")

    # ================= AY3. Power abroad
    # ---------------- q975, q976
    T = "emi_nz_generation_demand_monthly"
    nz = read(T, usecols=["variable"])
    rows = []
    f = answer("q975", "How much of New Zealand's electricity came from water from January to September 2026, against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: the table holds New Zealand's generation and demand in total and by island, no source.")
    set_("q975", f, "refused", "emi_nz_generation_demand_monthly holds no source"); set_("q975", f, "variables", ",".join(sorted(nz.variable.unique())))
    A["q975"]["sentence"] = "Refused as asked: the table holds New Zealand's generation and demand in total and by island, no source."
    A["q975"]["refused"] = True
    T = "destatis_de_electricity_monthly"
    de = read(T, usecols=["ts_utc"])
    rows = []
    f = answer("q976", "How much electricity did Germany make from coal from January to July 2026, against the same months of 2025?", "", [], rows, [T],
               "Refused as asked: the table holds July 2026 alone, nothing of 2025.")
    set_("q976", f, "refused", "destatis_de_electricity_monthly holds July 2026 alone"); set_("q976", f, "months", ",".join(sorted(de.ts_utc.str[:7].unique())))
    A["q976"]["sentence"] = "Refused as asked: the table holds July 2026 alone, nothing of 2025."
    A["q976"]["refused"] = True

    # ---------------- q977
    T = "energy_charts_central_europe"
    ce = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda ch_: ch_[(ch_.variable == "public_net_power") & ch_.value.notna() & ch_.ts_utc.astype(str).str[:4].isin(YRS)
                                                                               & (ch_.ts_utc.astype(str).str[5:10] <= "10-21")])
    ce["c"] = ce.entity.str.split(":").str[1]; ce["t"] = ce.entity.str.split(":").str[2]; ce["y"] = ce.ts_utc.str[:4]
    sol = ce[ce.t == "solar"].groupby(["c", "y"]).value.sum(); tt = ce[~ce.t.str.contains("consumption")].groupby(["c", "y"]).value.sum()
    rows = []
    f = answer("q977", "In which central European country did power from the sun grow the most from 1 January to 21 October 2026, against the same span of 2025?", "", [], rows, [T],
               "In part: Energy-Charts' public net production of Austria, Switzerland and Czechia, the three central European countries it holds "
               "here, hourly MW (so MWh), UTC days 1 January to 21 October; the share is over every producing type (pumping left out).")
    cs = sorted(sol.index.get_level_values(0).unique())
    for c_ in cs:
        for y in YRS:
            set_("q977", f, f"{c_}_solar_mwh_{y}", float(sol[(c_, y)])); set_("q977", f, f"{c_}_solar_share_pct_{y}", float(100 * sol[(c_, y)] / tt[(c_, y)]))
            rows.append(row(T, f"energy_charts:{c_}:solar", "public_net_power, sum", f"{y}-01-01T00:00:00Z", float(sol[(c_, y)]), "1 January to 21 October (MWh)", c_))
        set_("q977", f, f"{c_}_change_pct", pc(sol[(c_, "2026")], sol[(c_, "2025")]))
    set_("q977", f, "top_country", max(cs, key=lambda c_: (pc(sol[(c_, "2026")], sol[(c_, "2025")]), c_)))
    set_("q977", f, "top_add_country", max(cs, key=lambda c_: (sol[(c_, "2026")] - sol[(c_, "2025")], c_)))
    A["q977"]["sentence"] = (f"In part (Austria, Switzerland and Czechia): Switzerland, whose public grid took {f['ch_change_pct']:.0f}% more from the sun from 1 January to "
                             f"21 October 2026 than in the same days of 2025, {f['ch_solar_share_pct_2026']:.1f}% of its public output; Austria {f['at_change_pct']:.0f}% more, "
                             f"Czechia {f['cz_change_pct']:.0f}%.")
    assert f["top_country"] == "ch"

    # ---------------- q978
    T = "bfe_switzerland_electricity_monthly"
    sw = read(T, usecols=["variable", "ts_utc", "value"]); sw = sw[sw.value.notna()].copy(); sw["ym"] = sw.ts_utc.str[:7]; sw = sw.drop_duplicates(["variable", "ym"], keep="last")
    Y8 = {k: ytd_frame(sw[sw.variable == k][["ym", "value"]], 8) for k in ("imports", "exports", "national_consumption", "nuclear_generation", "storage_hydro_generation",
                                                                         "run_of_river_generation", "solar_generation")}
    ys = sorted(set(Y8["imports"]) & set(Y8["exports"])); net = {y: Y8["imports"][y] - Y8["exports"][y] for y in ys}
    rows = []
    f = answer("q978", "Did Switzerland bring in more electricity than it sent out from January to August 2026, against the same months of 2025?", "", [], rows, [T],
               "The Swiss Federal Office of Energy's monthly balance (MWh), January to August of each year from 2000.")
    set_("q978", f, "first_year", ys[0]); set_("q978", f, "years", len(ys))
    for y in ys:
        set_("q978", f, f"net_import_mwh_{y}", net[y]); rows.append(row(T, "bfe:ch", "imports less exports", f"{y}-01-01T00:00:00Z", net[y], "January to August (MWh)", y))
    for y in YRS:
        set_("q978", f, f"imports_mwh_{y}", Y8["imports"][y]); set_("q978", f, f"exports_mwh_{y}", Y8["exports"][y]); set_("q978", f, f"use_mwh_{y}", Y8["national_consumption"][y])
        set_("q978", f, f"nuclear_mwh_{y}", Y8["nuclear_generation"][y]); set_("q978", f, f"hydro_mwh_{y}", Y8["storage_hydro_generation"][y] + Y8["run_of_river_generation"][y])
        set_("q978", f, f"solar_mwh_{y}", Y8["solar_generation"][y])
    set_("q978", f, "net_export_years", sum(1 for y in ys if net[y] < 0)); set_("q978", f, "most_net_export_year", min(ys, key=lambda y: (net[y], y)))
    set_("q978", f, "rank_net_export_2026", sorted(ys, key=lambda y: net[y]).index("2026") + 1)
    mi = sw[sw.variable == "imports"].set_index("ym").value; me = sw[sw.variable == "exports"].set_index("ym").value
    for y in YRS:
        set_("q978", f, f"net_import_months_{y}", ",".join(f"{y}-{k:02d}" for k in range(1, 9) if mi[f"{y}-{k:02d}"] > me[f"{y}-{k:02d}"]))
    A["q978"]["sentence"] = (f"Yes, just: from January to August 2026 Switzerland brought in {f['net_import_mwh_2026'] / 1e3:,.0f} thousand MWh more than it sent out, against a "
                             f"net {abs(f['net_import_mwh_2025']) / 1e6:.1f} million MWh sent out in the same months of 2025; its hydro plants made "
                             f"{100 * (1 - f['hydro_mwh_2026'] / f['hydro_mwh_2025']):.0f}% less and its nuclear plants {100 * (1 - f['nuclear_mwh_2026'] / f['nuclear_mwh_2025']):.0f}% less.")
    assert f["net_import_mwh_2026"] > 0 > f["net_import_mwh_2025"]

    # ---------------- q979
    T = "dfe_ni_electricity_monthly"
    ni = read(T, usecols=["entity", "variable", "ts_utc", "value"]); ni = ni[ni.value.notna() & (ni.ts_utc.str[5:7] <= "06")].copy()
    ni["y"] = ni.ts_utc.str[:4]; ni["k"] = ni.entity.str.split(":").str[-1]
    N = ni.groupby(["y", "k", "variable"]).value.sum()
    ys = sorted(y for y in ni.y.unique() if (y, "wind", "renewable_generation") in N.index)
    rows = []
    f = answer("q979", "How much of Northern Ireland's electricity came from the wind from January to June 2026, against the same months of 2025?", "", [], rows, [T],
               "Northern Ireland's Department for the Economy, electricity generated in Northern Ireland (GWh, here MWh), January to June of "
               "each year from 2018; the share is wind over renewable and non-renewable generation together.")
    gv = lambda y, k, v_: float(N.get((y, k, v_), 0.0))
    for y in ys:
        gen = gv(y, "total", "renewable_generation") + gv(y, "total", "non_renewable_generation")
        set_("q979", f, f"wind_share_pct_{y}", 100 * gv(y, "wind", "renewable_generation") / gen); set_("q979", f, f"wind_mwh_{y}", gv(y, "wind", "renewable_generation"))
        set_("q979", f, f"generation_mwh_{y}", gen); set_("q979", f, f"renewable_share_pct_{y}", 100 * gv(y, "total", "renewable_generation") / gen)
        set_("q979", f, f"net_imports_mwh_{y}", gv(y, "total", "net_imports"))
        rows.append(row(T, "dfe_ni:gb-nir:wind", "wind share of generation", f"{y}-01-01T00:00:00Z", f[f"wind_share_pct_{y}"], "January to June (%)", y))
    set_("q979", f, "first_year", ys[0]); set_("q979", f, "wind_change_pct", pc(f["wind_mwh_2026"], f["wind_mwh_2025"]))
    set_("q979", f, "wind_share_max_year", max(ys, key=lambda y: (f[f"wind_share_pct_{y}"], y))); set_("q979", f, "wind_share_min_year", min(ys, key=lambda y: (f[f"wind_share_pct_{y}"], y)))
    A["q979"]["sentence"] = (f"The wind made {f['wind_share_pct_2026']:.0f}% of the electricity generated in Northern Ireland from January to June 2026, against "
                             f"{f['wind_share_pct_2025']:.0f}% in the same months of 2025, the most of the years held since 2018; {f['wind_change_pct']:.0f}% more wind power.")
    assert f["wind_share_max_year"] == "2026"

    # ---------------- q980
    T = "bcrp_peru_electricity_monthly"
    pe_ = read(T, usecols=["entity", "variable", "ts_utc", "value"]); pe_ = pe_[(pe_.variable == "production") & pe_.value.notna()].copy(); pe_["ym"] = pe_.ts_utc.str[:7]
    s = ytd_frame(pe_[pe_.entity == "bcrp_pe:total"].groupby("ym").value.sum().reset_index(), 6); ys = sorted(s)
    rg = pe_[(pe_.entity != "bcrp_pe:total") & pe_.ym.str[:4].isin(YRS) & (pe_.ym.str[5:7] <= "06")].copy(); rg["y"] = rg.ym.str[:4]
    Rg = rg.groupby(["entity", "y"]).value.sum().unstack(fill_value=0.0)
    rows = []
    f = answer("q980", "Did Peru make more electricity from January to June 2026 than in the same months of 2025?", "", [], rows, [T],
               "The Central Reserve Bank of Peru's monthly electricity production (MWh): the national total (bcrp_pe:total), January to June of each "
               "year from 2005; the 24 regions beside it, their sum checked against it.")
    set_("q980", f, "first_year", ys[0]); set_("q980", f, "years", len(ys))
    for y in ys:
        set_("q980", f, f"mwh_{y}", s[y]); rows.append(row(T, "bcrp_pe:total", "production, sum", f"{y}-01-01T00:00:00Z", s[y], "January to June (MWh)", y))
    set_("q980", f, "change_pct", pc(s["2026"], s["2025"])); set_("q980", f, "record_year", max(ys, key=lambda y: (s[y], y)))
    set_("q980", f, "regions", int(len(Rg))); set_("q980", f, "regions_sum_mwh_2026", float(Rg["2026"].sum()))
    top = max(Rg.index, key=lambda e: (Rg.loc[e, "2026"], e)); set_("q980", f, "top_region", top); set_("q980", f, "top_region_share_pct", float(100 * Rg.loc[top, "2026"] / s["2026"]))
    chg = {e: float(Rg.loc[e, "2026"] - Rg.loc[e, "2025"]) for e in Rg.index}
    set_("q980", f, "top_rise_region", max(chg, key=lambda e: (chg[e], e))); set_("q980", f, "top_rise_mwh", max(chg.values()))
    A["q980"]["sentence"] = (f"Yes: Peru made {f['mwh_2026'] / 1e6:.1f} million MWh from January to June 2026, {f['change_pct']:.1f}% more than in the same months of 2025 "
                             f"and the most of the {f['years']} years held since 2005; Lima made {f['top_region_share_pct']:.0f}% of it, and Arequipa added the most.")
    assert f["top_region"] == "bcrp_pe:lima" and f["top_rise_region"] == "bcrp_pe:arequipa" and f["record_year"] == "2026"
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ay.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAY.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
