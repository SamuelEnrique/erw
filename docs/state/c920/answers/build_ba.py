"""Chain 920, Part BA, route 1: answer the twenty questions of questions_ba.md (q1001 to q1020) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q1001.csv to q1020.csv,
their .py and .do files, and answersBA.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_ba.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(1001, 1021)]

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
PADD = {"1": "East Coast", "2": "Midwest", "3": "Gulf Coast", "4": "Rocky Mountains", "5": "West Coast"}


def main():
    import calendar
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def pc(a, b):
        return float(100 * (a / b - 1))

    def ndays(ym):
        return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]

    def span_days(y, mm):
        return sum(ndays(f"{y}-{m:02d}") for m in range(1, mm + 1))

    def ysum(s, mm):
        z = s[s.index.str[5:7].astype(int) <= mm]
        g = z.groupby(z.index.str[:4]).agg(["count", "sum"])
        g = g[g["count"] == mm]["sum"]
        return {y: float(v) for y, v in g.items()}

    def yrate(s, mm):
        w = pd.Series([float(v) * ndays(k) for k, v in s.items()], index=s.index)
        return {y: v / span_days(y, mm) for y, v in ysum(w, mm).items()}

    def rank(d, y, high=True):
        order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
        return order.index(y) + 1, order[0]

    def years_(q, f, d, key):
        for y in sorted(d):
            set_(q, f, f"{key}_{y}", d[y])
        set_(q, f, "first_year", min(d)); set_(q, f, "years", len(d))

    def series(T, ent, var, extra=()):
        d = read(T, usecols=["entity", "variable", "ts_utc", "value"] + list(extra))
        d = d[(d.entity == ent) & (d.variable == var) & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
        return d.drop_duplicates("ym", keep="last").set_index("ym").value

    # ================= BA1
    # ---------------- q1001
    T = "eia_gas_storage_state_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    d = d[(d.variable == "working_gas") & d.value.notna() & d.ts_utc.str[:7].isin(["2025-07", "2026-07"])].copy()
    d["c"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    W = d.pivot_table(index="c", columns="y", values="value", aggfunc="last")
    nm = d.drop_duplicates("c", keep="last").set_index("c").node.str.split(" Natural Gas").str[0]
    st = sorted(c for c in W.index if c.startswith("S") and W.loc[c].notna().all())
    rows = []
    f = answer("q1001", "Which state held the most more natural gas in underground storage at the end of July 2026 than at the end of July 2025?", "", [], rows, [T],
               "EIA's working gas in underground storage by state (million cubic feet), at the end of July 2026 against the end of July 2025; the states "
               "holding both months.")
    for c in st + ["NUS", "R48"]:
        for y in YRS:
            set_("q1001", f, f"{c}_mmcf_{y}", float(W.loc[c, y]))
            rows.append(row(T, f"eia_gas_storage:SAO:{c}", "working_gas", f"{y}-07-01T00:00:00Z", float(W.loc[c, y]), "end of July (MMcf)", nm[c]))
    ch = {c: float(W.loc[c, "2026"] - W.loc[c, "2025"]) for c in st}
    t_ = max(ch, key=lambda c: (ch[c], c)); l_ = min(ch, key=lambda c: (ch[c], c))
    set_("q1001", f, "states", len(st)); set_("q1001", f, "top_add", nm[t_]); set_("q1001", f, "top_add_mmcf", ch[t_]); set_("q1001", f, "top_add_pct", pc(W.loc[t_, "2026"], W.loc[t_, "2025"]))
    set_("q1001", f, "top_fall", nm[l_]); set_("q1001", f, "top_fall_mmcf", ch[l_]); set_("q1001", f, "states_up", sum(1 for c in st if ch[c] > 0))
    set_("q1001", f, "us_change_pct", pc(W.loc["NUS", "2026"], W.loc["NUS", "2025"]))
    big = max(st, key=lambda c: (W.loc[c, "2026"], c)); set_("q1001", f, "largest_2026", nm[big]); set_("q1001", f, "largest_2026_mmcf", float(W.loc[big, "2026"]))
    A["q1001"]["sentence"] = (f"{f['top_add']} held the most more: {f['top_add_mmcf'] / 1e3:.1f} billion cubic feet more working gas at the end of July 2026 than a year before "
                              f"({f['top_add_pct']:.0f}% more); {f['top_fall']} held the most less ({abs(f['top_fall_mmcf']) / 1e3:.1f} billion cubic feet less), and the country as a whole "
                              f"{abs(f['us_change_pct']):.1f}% less.")

    # ---------------- q1002
    T = "eia_gas_prices_state_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "geo"])
    d = d[(d.variable == "price_residential") & d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["ym"] = d.ts_utc.str[:7]; d = d.drop_duplicates(["geo", "ym"], keep="last")
    cnt = d.groupby("geo").ym.nunique(); full = sorted(cnt[cnt == 14].index)
    mean = d[d.geo.isin(full)].groupby(["geo", d.ym.str[:4]]).value.mean()
    rows = []
    f = answer("q1002", "In which state did the price homes pay for natural gas rise the most from January to July 2026, against the same months of 2025?", "", [], rows, [T],
               "In part: EIA's price of natural gas delivered to homes (dollars per thousand cubic feet), the simple mean of January to July (no volumes "
               "are held to weight it), the states holding all fourteen months.")
    for g in full:
        for y in YRS:
            set_("q1002", f, f"{g}_usd_mcf_{y}", float(mean[(g, y)]))
            rows.append(row(T, f"eia_gas_price:PRS:{g}", "price_residential, mean", f"{y}-01-01T00:00:00Z", float(mean[(g, y)]), "January to July (USD per Mcf)", g))
    stt = [g for g in full if g != "US"]
    ch = {g: pc(mean[(g, "2026")], mean[(g, "2025")]) for g in stt}
    t_ = max(ch, key=lambda g: (ch[g], g)); l_ = min(ch, key=lambda g: (ch[g], g))
    set_("q1002", f, "states_held", len(stt)); set_("q1002", f, "states_left_out", ",".join(sorted(g for g in d.geo.unique() if g not in full)))
    set_("q1002", f, "top_rise", t_); set_("q1002", f, "top_rise_pct", ch[t_]); set_("q1002", f, "least_rise", l_); set_("q1002", f, "least_rise_pct", ch[l_])
    set_("q1002", f, "states_up", sum(1 for g in stt if ch[g] > 0)); set_("q1002", f, "us_change_pct", pc(mean[("US", "2026")], mean[("US", "2025")]))
    hi = max(stt, key=lambda g: (mean[(g, "2026")], g)); set_("q1002", f, "dearest_2026", hi); set_("q1002", f, "dearest_2026_usd_mcf", float(mean[(hi, "2026")]))
    A["q1002"]["sentence"] = (f"In part (a simple mean of the months, {f['states_held']} states): homes in {f['top_rise'][3:]} saw the largest rise, {f['top_rise_pct']:.0f}% from "
                              f"January to July 2026 against the same months of 2025; homes across the country paid {f['us_change_pct']:.1f}% more, "
                              f"${f['US_usd_mcf_2026']:.2f} per thousand cubic feet; {f['states_up']} states rose.")

    # ---------------- q1003
    T = "eia_gas_trade_country_monthly"
    m = series(T, "eia_gas_trade:N9132MX2", "volume")
    s = ysum(m, 7)
    rows = []
    f = answer("q1003", "How much natural gas did the US send to Mexico by pipeline from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "EIA's US natural gas pipeline exports to Mexico (million cubic feet), January to July of each year from 1973.")
    years_("q1003", f, s, "mmcf")
    for y in sorted(s):
        set_("q1003", f, f"bcf_d_{y}", s[y] / span_days(y, 7) / 1e3)
        rows.append(row(T, "eia_gas_trade:N9132MX2", "volume, sum", f"{y}-01-01T00:00:00Z", s[y], "January to July (MMcf)", y))
    set_("q1003", f, "rank_2026", rank(s, "2026")[0]); set_("q1003", f, "max_year", rank(s, "2026")[1]); set_("q1003", f, "change_pct", pc(s["2026"], s["2025"]))
    set_("q1003", f, "times_2015", s["2026"] / s["2015"]); set_("q1003", f, "jul_2026_mmcf", float(m["2026-07"]))
    o = sorted(s, key=lambda y: (-s[y], y)); set_("q1003", f, "second_year", o[1]); set_("q1003", f, "years_rising_since_2015", sum(1 for y in range(2016, 2027) if s[str(y)] > s[str(y - 1)]))
    A["q1003"]["sentence"] = (f"The US sent Mexico {f['bcf_d_2026']:.2f} billion cubic feet a day of natural gas by pipeline from January to July 2026, {f['change_pct']:.1f}% more than "
                              f"in the same months of 2025 and the most of the {f['years']} years held, {f['times_2015']:.1f} times 2015's.")
    assert f["max_year"] == "2026"

    # ---------------- q1004
    T = "onrr_production_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value", "x_land_class"])
    d = d[(d.x_land_class == "Federal") & d.value.notna() & (d.ts_utc.str[5:7] <= "07")].copy(); d["y"] = d.ts_utc.str[:4]
    ok = d[d.entity.isin(["onrr_production:federal:offshore:gas", "onrr_production:federal:onshore:gas"])].groupby(["y", "entity"]).ts_utc.nunique().unstack()
    yy = sorted(ok[(ok == 7).all(axis=1)].index)
    G = {y: float(d[(d.y == y) & d.entity.str.endswith(":gas")].value.sum()) for y in yy}
    off = {y: float(d[(d.y == y) & (d.entity == "onrr_production:federal:offshore:gas")].value.sum()) for y in yy}
    O = {y: float(d[(d.y == y) & d.entity.str.endswith(":oil")].value.sum()) for y in yy}
    rows = []
    f = answer("q1004", "How much natural gas came from federal land and offshore leases from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "In part: ONRR's production on federal land and offshore (Native American land left out), gas (thousand cubic feet), January to July of "
               "each year from 2003; oil beside.")
    years_("q1004", f, G, "gas_mcf")
    for y in yy:
        set_("q1004", f, f"gas_offshore_mcf_{y}", off[y]); set_("q1004", f, f"oil_bbl_{y}", O[y])
        rows.append(row(T, "onrr_production:federal:gas", "production, sum", f"{y}-01-01T00:00:00Z", G[y], "January to July (Mcf)", y))
    set_("q1004", f, "rank_2026", rank(G, "2026")[0]); set_("q1004", f, "max_year", rank(G, "2026")[1]); set_("q1004", f, "change_pct", pc(G["2026"], G["2025"]))
    set_("q1004", f, "oil_change_pct", pc(O["2026"], O["2025"])); set_("q1004", f, "oil_rank_2026", rank(O, "2026")[0])
    set_("q1004", f, "bcf_d_2026", G["2026"] / 1e6 / span_days("2026", 7))
    A["q1004"]["sentence"] = (f"In part (federal land and offshore): {f['bcf_d_2026']:.1f} billion cubic feet a day of natural gas from January to July 2026, {f['change_pct']:.1f}% more "
                              f"than in 2025 but only the {f['rank_2026']}th most of the {f['years']} years held (the most in 2003); oil from the same leases was the most held, "
                              f"{f['oil_change_pct']:.1f}% more.")

    # ---------------- q1005
    T = "eia_gas_heat_content_monthly"
    m = series(T, "eia_gas_heat_content:NGA_EPG0_VGTH_NUS_BTUCF", "heat_content")
    s = {y: v / 7 for y, v in ysum(m, 7).items()}
    rows = []
    f = answer("q1005", "How much heat did a cubic foot of America's natural gas carry from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "EIA's heat content of natural gas delivered to consumers in the US (Btu per cubic foot), the simple mean of January to July of each year from 2013.")
    years_("q1005", f, s, "btu_cf")
    for y in sorted(s):
        rows.append(row(T, "eia_gas_heat_content:NGA_EPG0_VGTH_NUS_BTUCF", "heat_content, mean", f"{y}-01-01T00:00:00Z", s[y], "January to July (Btu per cubic foot)", y))
    set_("q1005", f, "rank_2026", rank(s, "2026")[0]); set_("q1005", f, "max_year", rank(s, "2026")[1]); set_("q1005", f, "min_year", rank(s, "2026", high=False)[1])
    set_("q1005", f, "change_pct", pc(s["2026"], s["2025"])); set_("q1005", f, "change_btu", s["2026"] - s["2025"])
    A["q1005"]["sentence"] = (f"A cubic foot of the gas delivered to American consumers carried {f['btu_cf_2026']:,.0f} Btu on average from January to July 2026, against "
                              f"{f['btu_cf_2025']:,.0f} in 2025, the {f['years'] + 1 - f['rank_2026']}rd least of the {f['years']} years held since 2013 (the most in {f['max_year']}).")
    assert f["years"] + 1 - f["rank_2026"] == 3

    # ---------------- q1006
    T = "eia_crude_imports_detail_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value", "node"])
    d = d[d.entity.str.split(":").str[2].str.startswith("PT_") & d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["port"] = d.entity.str.split(":").str[2]; d["org"] = d.entity.str.split(":").str[1]; d["y"] = d.ts_utc.str[:4]
    nm = d.drop_duplicates("port", keep="last").set_index("port").node.str.split(" to ", n=1).str[1].str.split(" \\(Port\\)").str[0]
    p = d.groupby(["y", "port"]).value.sum().unstack(0).fillna(0.0)
    rows = []
    f = answer("q1006", "Which company brought the most crude oil into the US from January to July 2026, and which brought the most more than in the same months of 2025?", "", [], rows, [T],
               "Refused as asked: EIA's crude oil imports table holds each import by country of origin, port and grade, not by company. The ports of "
               "entry are given instead (the port rows alone, so no barrel is counted twice), thousand barrels, January to July.")
    set_("q1006", f, "refused", "eia_crude_imports_detail_monthly holds imports by country of origin, port and grade, not by company")
    for y in YRS:
        set_("q1006", f, f"all_ports_kbbl_{y}", float(p[y].sum()))
        t_ = max(p.index, key=lambda k: (p.loc[k, y], k)); set_("q1006", f, f"top_port_{y}", nm[t_]); set_("q1006", f, f"top_port_kbbl_{y}", float(p.loc[t_, y]))
    ch = {k: float(p.loc[k, "2026"] - p.loc[k, "2025"]) for k in p.index}
    a_ = max(ch, key=lambda k: (ch[k], k)); set_("q1006", f, "top_add_port", nm[a_]); set_("q1006", f, "top_add_kbbl", ch[a_])
    f_ = min(ch, key=lambda k: (ch[k], k)); set_("q1006", f, "top_fall_port", nm[f_]); set_("q1006", f, "top_fall_kbbl", ch[f_])
    t6 = max(p.index, key=lambda k: (p.loc[k, "2026"], k)); o6 = d[(d.y == "2026") & (d.port == t6)].groupby("org").value.sum()
    c_ = max(o6.index, key=lambda c: (o6[c], c)); set_("q1006", f, "top_port_top_origin_2026", c_.replace("CTY_", "")); set_("q1006", f, "top_port_top_origin_kbbl_2026", float(o6[c_]))
    set_("q1006", f, "ports_2026", int((p["2026"] > 0).sum()))
    for k in p.index:
        for y in YRS:
            rows.append(row(T, f"eia_crude_imports:port:{k}", "imports, sum", f"{y}-01-01T00:00:00Z", float(p.loc[k, y]), "January to July (thousand barrels)", nm[k]))
    A["q1006"]["sentence"] = ("Refused as asked: the table holds imports by country, port and grade, not by company. By port: Chicago took the most crude from abroad "
                              f"from January to July 2026, {f['top_port_kbbl_2026'] / 1e3:.0f} million barrels, all of it from Canada, though {abs(f['top_fall_kbbl']) / 1e3:.0f} "
                              f"million fewer than in 2025; Peoria took the most more ({f['top_add_kbbl'] / 1e3:.0f} million).")
    A["q1006"]["refused"] = True
    assert (f["top_port_2026"], f["top_add_port"], f["top_fall_port"], f["top_port_top_origin_2026"]) == ("Chicago, IL", "Peoria, IL", "Chicago, IL", "CA")
    assert f["top_port_top_origin_kbbl_2026"] == f["top_port_kbbl_2026"]

    # ---------------- q1007
    T = "boem_ogor_lease_production_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"], chunks=True)
    d = pd.concat([c_[(c_.variable == "oil_production") & c_.value.notna() & (c_.ts_utc.str[5:7] <= "06")] for c_ in d])
    d["y"] = d.ts_utc.str[:4]
    nmo = d.groupby("y").ts_utc.nunique(); al = {y: float(v) for y, v in d.groupby("y").value.sum().items() if nmo[y] == 6}
    d = d[d.y.isin(YRS)]
    assert all(d.groupby("y").ts_utc.nunique() == 6)
    per = d.groupby(["y", "entity"]).value.sum(); tot = d.groupby("y").value.sum(); nm = d.drop_duplicates("entity", keep="last").set_index("entity").node
    rows = []
    f = answer("q1007", "Which offshore lease produced the most oil from January to June 2026, and what share of all federal offshore oil was that?", "", [], rows, [T],
               "In part: BOEM's oil production by lease in the Gulf of America (OGOR-A, thousand barrels), January to June, the newest month held.")
    for y in YRS:
        py = per[y]; e = max(py.index, key=lambda k: (py[k], k))
        set_("q1007", f, f"total_kbbl_{y}", float(tot[y])); set_("q1007", f, f"total_kbbl_d_{y}", float(tot[y]) / span_days(y, 6))
        set_("q1007", f, f"top_lease_{y}", e.split(":")[1]); set_("q1007", f, f"top_lease_kbbl_{y}", float(py[e])); set_("q1007", f, f"top_lease_share_pct_{y}", 100 * float(py[e] / tot[y]))
        set_("q1007", f, f"top_lease_operators_{y}", nm[e]); set_("q1007", f, f"leases_producing_{y}", int((py > 0).sum()))
        set_("q1007", f, f"top10_share_pct_{y}", 100 * float(py.sort_values(ascending=False).iloc[:10].sum() / tot[y]))
        rows.append(row(T, "boem:gulf", "oil_production, sum", f"{y}-01-01T00:00:00Z", float(tot[y]), "January to June (thousand barrels)", "all leases"))
        rows.append(row(T, e, "oil_production, sum", f"{y}-01-01T00:00:00Z", float(py[e]), "January to June (thousand barrels)", f"lease {e.split(':')[1]}"))
    set_("q1007", f, "change_pct", pc(tot["2026"], tot["2025"]))
    for y in sorted(al):
        set_("q1007", f, f"jan_jun_kbbl_{y}", al[y])
        if y not in YRS:
            rows.append(row(T, "boem:gulf", "oil_production, sum", f"{y}-01-01T00:00:00Z", al[y], "January to June (thousand barrels)", "all leases"))
    set_("q1007", f, "years", len(al)); set_("q1007", f, "first_year", min(al)); set_("q1007", f, "rank_2026", rank(al, "2026")[0])
    o = sorted(al, key=lambda y: (-al[y], y)); set_("q1007", f, "second_year", o[1]); set_("q1007", f, "second_kbbl", al[o[1]]); set_("q1007", f, "change_vs_second_pct", pc(al["2026"], al[o[1]]))
    A["q1007"]["sentence"] = (f"In part (the Gulf of America): lease {f['top_lease_2026']} produced the most oil from January to June 2026, {f['top_lease_kbbl_2026'] / 1e3:.1f} million "
                              f"barrels, {f['top_lease_share_pct_2026']:.1f}% of the {f['total_kbbl_2026'] / 1e3:.0f} million the federal offshore leases produced, which was "
                              f"{f['change_pct']:.0f}% more than in 2025; no lease holds more than a twenty-fifth of it.")

    # ---------------- q1008
    T = "eia_petroleum_snd_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "product_supplied_per_day") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    S = lambda code: d[d.entity == f"eia_petroleum_snd:{code}"].drop_duplicates("ym", keep="last").set_index("ym").value
    s = yrate(S("MTTUPUS2"), 7)
    rows = []
    f = answer("q1008", "How much oil of all kinds did the US use from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "EIA's product supplied of crude oil and petroleum products in the US (thousand barrels a day), January to July of each year from 2015, "
               "weighted by each month's days.")
    years_("q1008", f, s, "kbbl_d")
    for y in sorted(s):
        rows.append(row(T, "eia_petroleum_snd:MTTUPUS2", "product_supplied_per_day, mean", f"{y}-01-01T00:00:00Z", s[y], "January to July (thousand barrels a day)", y))
    set_("q1008", f, "rank_2026", rank(s, "2026")[0]); set_("q1008", f, "max_year", rank(s, "2026")[1]); set_("q1008", f, "change_pct", pc(s["2026"], s["2025"]))
    for code, tag in (("MGFUPUS2", "gasoline"), ("MDIUPUS2", "distillate"), ("MKJUPUS2", "jet"), ("MNGUPUS2", "hgl")):
        z = yrate(S(code), 7)
        for y in YRS:
            set_("q1008", f, f"{tag}_kbbl_d_{y}", z[y])
        set_("q1008", f, f"{tag}_change_pct", pc(z["2026"], z["2025"]))
    A["q1008"]["sentence"] = (f"The US used {f['kbbl_d_2026'] / 1e3:.2f} million barrels a day of oil and its products from January to July 2026, the same as in 2025 "
                              f"({f['change_pct']:.2f}%) and the second most of the {f['years']} years held; gasoline fell {abs(f['gasoline_change_pct']):.1f}% and gas liquids rose "
                              f"{f['hgl_change_pct']:.1f}%.")

    # ---------------- q1009
    T = "eia_padd_crude_pipeline_flows"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "pipeline_receipts") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]

    def label(e):
        c = e.split(":")[1]
        if c.startswith("MCRMP_R"):
            a, b = c[7:].split("_")[0].split("-R")
            return f"{PADD[b[0]]} to {PADD[a[0]]}"
        return f"{PADD[c[8]]} to {PADD[c[6]]}"
    out = {}
    for e in sorted(d.entity.unique()):
        z = ysum(d[d.entity == e].drop_duplicates("ym", keep="last").set_index("ym").value, 9)
        if "2025" in z and "2026" in z:
            out[e] = z
    rows = []
    f = answer("q1009", "Which route between US regions carried the most more crude oil by pipeline from January to September 2026 than in the same months of 2025?", "", [], rows, [T],
               "EIA's crude oil receipts by pipeline between the five PAD districts (thousand barrels), January to September; each route named from where "
               "the oil came to where it was received.")
    for e in sorted(out):
        for y in YRS:
            set_("q1009", f, f"{label(e)}_kbbl_{y}", out[e][y])
            rows.append(row(T, e, "pipeline_receipts, sum", f"{y}-01-01T00:00:00Z", out[e][y], "January to September (thousand barrels)", label(e)))
    ch = {e: out[e]["2026"] - out[e]["2025"] for e in out}
    t_ = max(ch, key=lambda e: (ch[e], e)); l_ = min(ch, key=lambda e: (ch[e], e))
    set_("q1009", f, "routes", len(out)); set_("q1009", f, "top_add", label(t_)); set_("q1009", f, "top_add_kbbl", ch[t_]); set_("q1009", f, "top_add_pct", pc(out[t_]["2026"], out[t_]["2025"]))
    set_("q1009", f, "top_add_kbbl_d", ch[t_] / 273); set_("q1009", f, "top_fall", label(l_)); set_("q1009", f, "top_fall_kbbl", ch[l_])
    big = max(out, key=lambda e: (out[e]["2026"], e)); set_("q1009", f, "largest_2026", label(big)); set_("q1009", f, "largest_2026_kbbl_d", out[big]["2026"] / 273)
    A["q1009"]["sentence"] = (f"The pipelines from the Gulf Coast to the Midwest carried the most more crude oil from January to September 2026, {f['top_add_kbbl_d']:.0f} thousand barrels "
                              f"a day more than in 2025 ({f['top_add_pct']:.1f}%); the largest route, the Midwest to the Gulf Coast ({f['largest_2026_kbbl_d'] / 1e3:.1f} million a day), "
                              f"carried the most less.")
    assert f["top_add"] == "Gulf Coast to Midwest" and f["top_fall"] == "Midwest to Gulf Coast"

    # ---------------- q1010
    T = "eia_crude_quality_monthly"
    a = {y: v / 7 for y, v in ysum(series(T, "eia_crude_quality:MCRAPUS2", "api_gravity"), 7).items()}
    s = {y: v / 7 for y, v in ysum(series(T, "eia_crude_quality:MCRS1US2", "sulfur_content"), 7).items()}
    rows = []
    f = answer("q1010", "How heavy and how sour was the crude oil America's refineries ran from January to July 2026, against the same months of each year held?", "", [], rows, [T],
               "In part: the simple mean of EIA's monthly weighted averages of the API gravity (higher is lighter) and sulfur content (percent) of crude "
               "oil input to US refineries, January to July of each year from 1985.")
    years_("q1010", f, a, "api")
    for y in sorted(s):
        set_("q1010", f, f"sulfur_pct_{y}", s[y])
        rows.append(row(T, "eia_crude_quality:MCRAPUS2", "api_gravity, mean", f"{y}-01-01T00:00:00Z", a[y], "January to July (degrees API)", y))
    set_("q1010", f, "api_rank_2026", rank(a, "2026")[0]); set_("q1010", f, "api_max_year", rank(a, "2026")[1]); set_("q1010", f, "api_min_year", rank(a, "2026", high=False)[1])
    set_("q1010", f, "sulfur_rank_low_2026", rank(s, "2026", high=False)[0]); set_("q1010", f, "sulfur_min_year", rank(s, "2026", high=False)[1]); set_("q1010", f, "sulfur_max_year", rank(s, "2026")[1])
    set_("q1010", f, "api_change", a["2026"] - a["2025"]); set_("q1010", f, "sulfur_change", s["2026"] - s["2025"])
    A["q1010"]["sentence"] = (f"In part (a simple mean of the months): the crude America's refineries ran from January to July 2026 averaged {f['api_2026']:.1f} degrees API, "
                              f"a little heavier than 2025's {f['api_2025']:.1f}, the lightest of the {f['years']} years held, and still the second lightest; its sulfur, "
                              f"{f['sulfur_pct_2026']:.2f}%, was about as in 2025.")

    # ---------------- q1011
    T = "eia_refinery_inputs_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "net_input_per_day") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    out = {code: yrate(d[d.entity == f"eia_refinery_inputs:{code}"].drop_duplicates("ym", keep="last").set_index("ym").value, 7)
           for code in ("MCRRIP12", "MCRRIP22", "MCRRIP32", "MCRRIP42", "MCRRIP52", "MCRRIUS2")}
    rows = []
    f = answer("q1011", "Which region's refineries took in the most more crude oil from January to July 2026 than in the same months of 2025?", "", [], rows, [T],
               "EIA's refinery and blender net input of crude oil by PAD district (thousand barrels a day), January to July, weighted by each month's days.")
    for code, z in out.items():
        for y in YRS:
            set_("q1011", f, f"{code}_kbbl_d_{y}", z[y])
            rows.append(row(T, f"eia_refinery_inputs:{code}", "net_input_per_day, mean", f"{y}-01-01T00:00:00Z", z[y], "January to July (thousand barrels a day)",
                            "US" if code.endswith("US2") else PADD[code[6]]))
    pad = [c for c in out if c != "MCRRIUS2"]
    ch = {c: out[c]["2026"] - out[c]["2025"] for c in pad}
    t_ = max(ch, key=lambda c: (ch[c], c)); l_ = min(ch, key=lambda c: (ch[c], c))
    set_("q1011", f, "top_add", PADD[t_[6]]); set_("q1011", f, "top_add_kbbl_d", ch[t_]); set_("q1011", f, "top_add_pct", pc(out[t_]["2026"], out[t_]["2025"]))
    set_("q1011", f, "top_fall", PADD[l_[6]]); set_("q1011", f, "top_fall_kbbl_d", ch[l_]); set_("q1011", f, "us_change_kbbl_d", out["MCRRIUS2"]["2026"] - out["MCRRIUS2"]["2025"])
    set_("q1011", f, "us_rank_2026", rank(out["MCRRIUS2"], "2026")[0]); set_("q1011", f, "us_first_year", min(out["MCRRIUS2"]))
    A["q1011"]["sentence"] = (f"The Gulf Coast's refineries took in the most more crude oil from January to July 2026, {f['top_add_kbbl_d']:.0f} thousand barrels a day more than in "
                              f"2025 ({f['top_add_pct']:.1f}%), nearly all of the country's rise; the West Coast's took in the most less ({abs(f['top_fall_kbbl_d']):.0f} thousand).")

    # ---------------- q1012
    T = "eia_petroleum_exports_by_destination"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value", "node"])
    d = d[(d.variable == "exports") & d.value.notna() & d.ts_utc.str[:4].isin(YRS) & (d.ts_utc.str[5:7] <= "07")].copy()
    d["dst"] = d.entity.str.split(":").str[1]; d["prod"] = d.entity.str.split(":").str[2]; d["y"] = d.ts_utc.str[:4]
    d = d[d["prod"].isin(["EPC0", "EPP0"])]; d["name"] = d.node.str.split(",").str[0]
    assert all(d[d.dst == "NUS-Z00"].groupby("y").ts_utc.nunique() == 7)
    w = d[d.dst == "NUS-Z00"].groupby(["y", "prod"]).value.sum()
    c = d[d.dst != "NUS-Z00"].groupby(["name", "y"]).value.sum().unstack(fill_value=0.0)
    rows = []
    f = answer("q1012", "Which country took the most more American crude oil and fuels from January to July 2026 than in the same months of 2025?", "", [], rows, [T],
               "In part: EIA's exports of crude oil and of total petroleum products by country of destination (thousand barrels), January to July.")
    for y in YRS:
        set_("q1012", f, f"world_crude_kbbl_{y}", float(w[(y, "EPC0")])); set_("q1012", f, f"world_products_kbbl_{y}", float(w[(y, "EPP0")]))
    ch = {k: float(c.loc[k, "2026"] - c.loc[k, "2025"]) for k in c.index}
    o = sorted(ch, key=lambda k: (-ch[k], k))
    for i, k in enumerate(o[:3]):
        set_("q1012", f, f"rise{i + 1}", k); set_("q1012", f, f"rise{i + 1}_kbbl", ch[k]); set_("q1012", f, f"rise{i + 1}_kbbl_2026", float(c.loc[k, "2026"]))
    for i, k in enumerate(o[::-1][:3]):
        set_("q1012", f, f"fall{i + 1}", k); set_("q1012", f, f"fall{i + 1}_kbbl", ch[k])
    for y in YRS:
        t_ = max(c.index, key=lambda k: (c.loc[k, y], k)); set_("q1012", f, f"top_dest_{y}", t_); set_("q1012", f, f"top_dest_kbbl_{y}", float(c.loc[t_, y]))
    set_("q1012", f, "world_change_pct", pc(w[("2026", "EPC0")] + w[("2026", "EPP0")], w[("2025", "EPC0")] + w[("2025", "EPP0")]))
    for k in o[:10]:
        for y in YRS:
            rows.append(row(T, f"eia_petroleum_exports:{k}", "exports of crude oil and products, sum", f"{y}-01-01T00:00:00Z", float(c.loc[k, y]), "January to July (thousand barrels)", k))
    A["q1012"]["sentence"] = (f"In part (crude oil and products together): Japan took the most more, {f['rise1_kbbl'] / 1e3:.0f} million barrels more from January to July 2026 than in 2025, "
                              f"then the Netherlands, still the largest buyer ({f['top_dest_kbbl_2026'] / 1e3:.0f} million), and South Korea; US exports rose "
                              f"{f['world_change_pct']:.0f}%, while Canada, Nigeria and Mexico took less.")
    assert (f["rise1"], f["rise2"], f["rise3"], f["top_dest_2026"]) == ("JPN", "NLD", "KOR", "NLD") and (f["fall1"], f["fall2"], f["fall3"]) == ("CAN", "NGA", "MEX")

    # ================= BA2
    # ---------------- q1013
    T = "eia_power_fuel_stocks_monthly"
    d = read(T, usecols=["entity", "ts_utc", "value"])
    rows = []
    f = answer("q1013", "How much coal did America's power plants hold at the end of July 2026, against the end of July of each year held?", "", [], rows, [T],
               "In part: EIA's stocks of coal (short tons) held by the electric power sector at the end of July of each year from 2008; all sectors beside.")
    for sec, tag in (("98", "power"), ("99", "all")):
        z = d[(d.entity == f"eia_power_stocks:US:{sec}:COL") & d.value.notna() & (d.ts_utc.str[5:7] == "07")]
        m = {t[:4]: float(v) for t, v in zip(z.ts_utc, z.value)}
        for y in sorted(m):
            set_("q1013", f, f"{tag}_tons_{y}", m[y])
            if tag == "power":
                rows.append(row(T, "eia_power_stocks:US:98:COL", "stocks", f"{y}-07-01T00:00:00Z", m[y], "end of July (short tons)", y))
        set_("q1013", f, f"{tag}_years", len(m)); set_("q1013", f, f"{tag}_first_year", min(m))
        set_("q1013", f, f"{tag}_rank_low_2026", rank(m, "2026", high=False)[0]); set_("q1013", f, f"{tag}_min_year", rank(m, "2026", high=False)[1])
        set_("q1013", f, f"{tag}_max_year", rank(m, "2026")[1]); set_("q1013", f, f"{tag}_change_pct", pc(m["2026"], m["2025"]))
    A["q1013"]["sentence"] = (f"In part (the electric power sector): America's power plants held {f['power_tons_2026'] / 1e6:.1f} million tons of coal at the end of July 2026, "
                              f"as much as a year before and the third least of the {f['power_years']} years held (the least in 2022), "
                              f"{100 * (1 - f['power_tons_2026'] / f['power_tons_2009']):.0f}% less than in 2009.")

    # ---------------- q1014
    T = "ba_supply_monthly"
    d = read(T, usecols=["variable"])
    rows = []
    f = answer("q1014", "Which American grid made the most more electricity from coal from January to September 2026 than in the same months of 2025?", "", [], rows, [T],
               "Refused as asked: ba_supply_monthly holds each grid's trade with its neighbours and its demand, not its generation by fuel.")
    set_("q1014", f, "refused", "ba_supply_monthly holds each grid's trade and demand, not its generation by fuel")
    set_("q1014", f, "variables_held", ",".join(sorted(d.variable.dropna().unique())))
    A["q1014"]["sentence"] = "Refused as asked: the table holds each grid's trade and demand, not its generation by fuel."
    A["q1014"]["refused"] = True

    # ---------------- q1015
    T = "eia860m_retired_generators_all"
    d = read(T, usecols=["status_date", "nameplate_mw", "net_summer_mw", "technology_group"])
    d["y"] = d.status_date.fillna("").astype(str).str[:4]; d = d[d.y != ""].copy(); d["mw"] = pd.to_numeric(d.nameplate_mw, errors="coerce").fillna(0.0)
    d["ns"] = pd.to_numeric(d.net_summer_mw, errors="coerce").fillna(0.0)
    mw = d.groupby("y").mw.sum(); n = d.groupby("y").size(); g = d[d.y.isin(YRS)].groupby(["y", "technology_group"]).mw.sum()
    yy = [y for y in sorted(mw.index) if y <= "2025"]
    rows = []
    f = answer("q1015", "How many megawatts of American generators were retired in 2025, against each year held, and which fuel lost the most?", "", [], rows, [T],
               "In part: EIA-860M's list of retired generators of August 2026, by the year each retired, nameplate megawatts; the list holds the generators "
               "EIA still lists, so early years are thin.")
    for y in yy:
        set_("q1015", f, f"mw_{y}", float(mw[y])); set_("q1015", f, f"generators_{y}", int(n[y]))
        rows.append(row(T, "eia860m:retired", "nameplate_mw, sum", f"{y}-01-01T00:00:00Z", float(mw[y]), "retired that year (MW)", y))
    set_("q1015", f, "first_year", yy[0]); set_("q1015", f, "years", len(yy))
    M = {y: float(mw[y]) for y in yy}; set_("q1015", f, "rank_2025", rank(M, "2025")[0]); set_("q1015", f, "max_year", rank(M, "2025")[1]); set_("q1015", f, "min_year", rank(M, "2025", high=False)[1])
    set_("q1015", f, "change_pct_vs_2024", pc(mw["2025"], mw["2024"]))
    set_("q1015", f, "last_smaller_year", max(y for y in yy if y < "2025" and mw[y] < mw["2025"]))
    set_("q1015", f, "max_mw", float(max(mw[y] for y in yy)))
    ns = d.groupby("y").ns.sum()
    for y in yy:
        set_("q1015", f, f"ns_mw_{y}", float(ns[y]))
    N = {y: float(ns[y]) for y in yy}
    set_("q1015", f, "ns_last_smaller_year", max(y for y in yy if y < "2025" and ns[y] < ns["2025"])); set_("q1015", f, "ns_change_pct_vs_2024", pc(ns["2025"], ns["2024"]))
    set_("q1015", f, "ns_max_year", rank(N, "2025")[1]); set_("q1015", f, "ns_max_mw", max(N.values())); set_("q1015", f, "ns_mw_2026_so_far", float(ns["2026"]))
    e = d[(d.y >= "2005") & (d.y <= "2025")]
    for (y, k), v in e.groupby(["y", "technology_group"]).ns.sum().items():
        set_("q1015", f, f"ns_{k}_mw_{y}", float(v))
        rows.append(row(T, f"eia860m:retired:{k}", "net_summer_mw, sum", f"{y}-01-01T00:00:00Z", float(v), "retired that year (MW, net summer)", k))
    for (y, k), v in g.items():
        set_("q1015", f, f"{k}_mw_{y}", float(v))
    g5 = g["2025"]; t_ = max(g5.index, key=lambda k: (g5[k], k)); set_("q1015", f, "top_group_2025", t_); set_("q1015", f, "top_group_2025_mw", float(g5[t_]))
    set_("q1015", f, "mw_2026_so_far", float(mw["2026"])); set_("q1015", f, "generators_2026_so_far", int(n["2026"]))
    A["q1015"]["sentence"] = (f"In part (EIA's list of retired generators): {f['mw_2025']:,.0f} MW retired in 2025, {abs(f['change_pct_vs_2024']):.0f}% less than in 2024, and coal "
                              f"lost the most, {f['coal_mw_2025']:,.0f} MW; the most retired in one year was {f['max_year']}'s {M[f['max_year']]:,.0f} MW.")
    assert f["top_group_2025"] == "coal"

    # ---------------- q1016
    T = "ercot_large_load_status"
    d = read(T, usecols=["variable", "ts_utc", "value"])
    d["d"] = d.ts_utc.str[:10]; d = d.drop_duplicates(["variable", "d"], keep="last")
    m = {v: dict(zip(z.d, z.value.astype(float))) for v, z in d.groupby("variable")}
    a = m["approved_to_energize_mw"]; p = m["observed_simultaneous_peak_mw"]; d0, d1 = min(a), max(a)
    rows = []
    f = answer("q1016", "How many gigawatts of large new users, such as data centres, had Texas's grid connected and switched on by June 2026, the newest month held, against the first month held?", "", [], rows, [T],
               "In part: ERCOT's large-load reports give the capacity approved to energize and the largest load observed at once, not what is switched "
               "on; both are given, from the report of 28 May 2025 to that of 19 June 2026.")
    set_("q1016", f, "first_report", d0); set_("q1016", f, "last_report", d1); set_("q1016", f, "reports", len(a))
    set_("q1016", f, "approved_mw_first", a[d0]); set_("q1016", f, "approved_mw_last", a[d1]); set_("q1016", f, "approved_change_mw", a[d1] - a[d0])
    mx = max(a, key=lambda k: (a[k], k)); set_("q1016", f, "approved_max_mw", a[mx]); set_("q1016", f, "approved_max_report", mx)
    set_("q1016", f, "peak_mw_first", p[min(p)]); set_("q1016", f, "peak_mw_last", p[max(p)]); mp = max(p, key=lambda k: (p[k], k)); set_("q1016", f, "peak_max_mw", p[mp]); set_("q1016", f, "peak_max_report", mp)
    set_("q1016", f, "peak_share_of_approved_last_pct", 100 * p[max(p)] / a[d1])
    for k, v in m["new_submissions_mw"].items():
        set_("q1016", f, "new_submissions_mw", v); set_("q1016", f, "new_submissions_report", k)
    for k, v in m["new_submissions_count"].items():
        set_("q1016", f, "new_submissions_count", v)
    o = m["observed_nonsimultaneous_peak_mw"]
    for k in sorted(a):
        set_("q1016", f, f"approved_mw_{k}", a[k]); set_("q1016", f, f"sim_mw_{k}", p[k]); set_("q1016", f, f"nonsim_mw_{k}", o[k])
        rows.append(row(T, "ercot:large_load", "observed_nonsimultaneous_peak_mw", f"{k}T00:00:00Z", o[k], "report (MW)", k))
    set_("q1016", f, "nonsim_mw_first", o[d0]); set_("q1016", f, "nonsim_mw_last", o[d1]); set_("q1016", f, "nonsim_change_mw", o[d1] - o[d0])
    mo = max(o, key=lambda k: (o[k], k)); set_("q1016", f, "nonsim_max_mw", o[mo]); set_("q1016", f, "nonsim_max_report", mo)
    set_("q1016", f, "nonsim_share_first_pct", 100 * o[d0] / a[d0]); set_("q1016", f, "nonsim_share_last_pct", 100 * o[d1] / a[d1])
    set_("q1016", f, "approved_change_pct", pc(a[d1], a[d0])); set_("q1016", f, "nonsim_change_pct", pc(o[d1], o[d0]))
    for k in sorted(a):
        rows.append(row(T, "ercot:large_load", "approved_to_energize_mw", f"{k}T00:00:00Z", a[k], "report (MW)", k))
        rows.append(row(T, "ercot:large_load", "observed_simultaneous_peak_mw", f"{k}T00:00:00Z", p[k], "report (MW)", k))
    A["q1016"]["sentence"] = (f"In part: by ERCOT's report of 19 June 2026, {f['approved_mw_last'] / 1e3:.1f} GW of large loads were approved to switch on, against "
                              f"{f['approved_mw_first'] / 1e3:.1f} GW in May 2025; the most they drew at once in that report was {f['peak_mw_last'] / 1e3:.1f} GW, "
                              f"{f['peak_share_of_approved_last_pct']:.0f}% of that (the most in any report, {f['peak_max_mw'] / 1e3:.1f} GW, in February 2026).")
    assert f["peak_max_report"][:7] == "2026-02"

    # ================= BA3
    # ---------------- q1017
    T = "emi_nz_generation_demand_monthly"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[(d.variable == "demand") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    out = {e: ysum(d[d.entity == e].drop_duplicates("ym", keep="last").set_index("ym").value, 9) for e in ("emi:nz", "emi:ni", "emi:si")}
    s = out["emi:nz"]
    rows = []
    f = answer("q1017", "How much electricity did New Zealand use from January to September 2026, against the same months of each year held?", "", [], rows, [T],
               "The Electricity Authority's demand (MWh), New Zealand and each island, January to September of each year from 2015.")
    years_("q1017", f, s, "demand_mwh")
    for y in sorted(s):
        rows.append(row(T, "emi:nz", "demand, sum", f"{y}-01-01T00:00:00Z", s[y], "January to September (MWh)", y))
    set_("q1017", f, "rank_2026", rank(s, "2026")[0]); set_("q1017", f, "max_year", rank(s, "2026")[1]); set_("q1017", f, "change_pct", pc(s["2026"], s["2025"]))
    for e in ("emi:ni", "emi:si"):
        set_("q1017", f, f"{e[4:]}_change_pct", pc(out[e]["2026"], out[e]["2025"]))
        for y in YRS:
            set_("q1017", f, f"{e[4:]}_demand_mwh_{y}", out[e][y])
    A["q1017"]["sentence"] = (f"New Zealand used {f['demand_mwh_2026'] / 1e6:.1f} TWh from January to September 2026, {f['change_pct']:.1f}% more than in the same months of 2025 "
                              f"and the most of the {f['years']} years held; the South Island's use rose {f['si_change_pct']:.1f}%, the North Island's {f['ni_change_pct']:.1f}%.")
    assert f["max_year"] == "2026"

    # ---------------- q1018
    T = "eurostat_gas_balance_monthly"
    d = read(T, usecols=["variable", "ts_utc", "value", "x_geo_code"])
    d = d[(d.x_geo_code == "EU27_2020") & (d.variable == "inland_consumption_observed") & d.value.notna()].copy(); d["ym"] = d.ts_utc.str[:7]
    m = d.drop_duplicates("ym", keep="last").set_index("ym").value
    last = m.index.max(); mm = int(last[5:7]); s = ysum(m, mm)
    rows = []
    f = answer("q1018", "How much natural gas did the European Union use from January 2026 to the newest month its total holds, against the same months of each year held?", "", [], rows, [T],
               "Eurostat's inland consumption of natural gas observed for the EU27 (MWh), January to August, the newest month the EU total holds, of each "
               "year from 2015; billion cubic metres at 10.55 MWh each.")
    set_("q1018", f, "last_month", last)
    years_("q1018", f, s, "mwh")
    for y in sorted(s):
        rows.append(row(T, "eurostat_gas_balance:EU27_2020", "inland_consumption_observed, sum", f"{y}-01-01T00:00:00Z", s[y], "January to August (MWh)", y))
    set_("q1018", f, "rank_2026", rank(s, "2026")[0]); set_("q1018", f, "max_year", rank(s, "2026")[1]); set_("q1018", f, "min_year", rank(s, "2026", high=False)[1])
    set_("q1018", f, "change_pct", pc(s["2026"], s["2025"])); set_("q1018", f, "change_pct_vs_2021", pc(s["2026"], s["2021"])); set_("q1018", f, "bcm_2026", s["2026"] / 1e6 / 10.55)
    A["q1018"]["sentence"] = (f"The European Union used {f['mwh_2026'] / 1e6:,.0f} TWh of natural gas from January to August 2026, about as much as in 2025 "
                              f"({f['change_pct']:.1f}%) and {abs(f['change_pct_vs_2021']):.0f}% less than in 2021, the most of the {f['years']} years held.")
    assert f["max_year"] == "2021"

    # ---------------- q1019
    T = "energy_charts_southeast_europe_daily"
    d = read(T, usecols=["entity", "variable", "ts_utc", "value"])
    d = d[d.entity.str.endswith(":solar") & (d.variable == "public_net_energy") & d.value.notna() & (d.ts_utc.str[5:10] <= "10-22")].copy()
    d["c"] = d.entity.str.split(":").str[1]; d["day"] = d.ts_utc.str[:10]; d = d.drop_duplicates(["c", "day"], keep="last")
    rows = []
    f = answer("q1019", "Which country of southeast Europe made the most more electricity from the sun from 1 January to 22 October 2026 than in the same span of 2025?", "", [], rows, [T],
               "In part: Energy-Charts' daily public net generation from the sun (MWh) for the four countries the table holds, Bulgaria, Greece, Hungary "
               "and Romania, 1 January to 22 October, each compared over the calendar days it holds in both years.")
    cs = sorted(d.c.unique()); ch = {}; chp = {}
    for c in cs:
        z = d[d.c == c].set_index("day").value
        both = sorted(set(k[5:] for k in z.index if k[:4] == "2025") & set(k[5:] for k in z.index if k[:4] == "2026"))
        tot = {y: float(sum(z[f"{y}-{md}"] for md in both)) for y in YRS}
        for y in YRS:
            set_("q1019", f, f"{c}_mwh_{y}", tot[y]); set_("q1019", f, f"{c}_days_held_{y}", int(sum(1 for k in z.index if k[:4] == y)))
            rows.append(row(T, f"energy_charts:{c}:solar", "public_net_energy, sum", f"{y}-01-01T00:00:00Z", tot[y], "1 January to 22 October, days held in both years (MWh)", c.upper()))
        set_("q1019", f, f"{c}_days_compared", len(both))
        ch[c] = tot["2026"] - tot["2025"]; chp[c] = pc(tot["2026"], tot["2025"])
        set_("q1019", f, f"{c}_change_mwh", ch[c]); set_("q1019", f, f"{c}_change_pct", chp[c])
    t_ = max(ch, key=lambda c: (ch[c], c)); set_("q1019", f, "countries", ",".join(cs)); set_("q1019", f, "top_add", t_); set_("q1019", f, "top_add_mwh", ch[t_])
    b_ = max(chp, key=lambda c: (chp[c], c)); set_("q1019", f, "top_pct", b_); set_("q1019", f, "top_pct_value", chp[b_])
    A["q1019"]["sentence"] = (f"In part (four countries held): Romania made the most more power from the sun, {f['ro_change_mwh'] / 1e6:.2f} TWh more than in the same days of 2025 "
                              f"({f['ro_change_pct']:.0f}% more, over the {f['ro_days_compared']} days held in both years), just ahead of Bulgaria ({f['bg_change_mwh'] / 1e6:.2f} TWh) "
                              f"and Greece ({f['gr_change_mwh'] / 1e6:.2f} TWh).")
    assert t_ == "ro"

    # ---------------- q1020
    T = "desnz_uk_power_stations"
    d = read(T, usecols=["capacity_mw", "primary_fuel", "technology", "status_date"])
    d["mw"] = pd.to_numeric(d.capacity_mw, errors="coerce").fillna(0.0)
    cap = d.groupby("primary_fuel").mw.sum(); n = d.groupby("primary_fuel").size(); tech = d.groupby("technology").mw.sum()
    rows = []
    f = answer("q1020", "In the UK's list of major power stations of October 2026, which fuel holds the most capacity, and how many coal stations are left?", "", [], rows, [T],
               "In part: DUKES table 5.11 (the UK's major power stations) as held, its list dated 31 May 2026; capacity as given, by primary fuel.")
    for k in sorted(cap.index):
        set_("q1020", f, f"fuel_{k}_mw", float(cap[k])); set_("q1020", f, f"fuel_{k}_stations", int(n[k]))
        rows.append(row(T, f"dukes:{k}", "capacity_mw, sum", "2026-05-31T00:00:00Z", float(cap[k]), "the list of 31 May 2026 (MW)", k))
    for k in sorted(tech.index):
        set_("q1020", f, f"technology_{k}_mw", float(tech[k]))
    t_ = max(cap.index, key=lambda k: (cap[k], k)); set_("q1020", f, "top_fuel", t_); set_("q1020", f, "top_fuel_mw", float(cap[t_])); set_("q1020", f, "total_mw", float(cap.sum()))
    set_("q1020", f, "stations", int(n.sum())); set_("q1020", f, "coal_stations", int(sum(v for k, v in n.items() if "coal" in k.lower())))
    set_("q1020", f, "status_dates", ",".join(sorted(d.status_date.dropna().astype(str).unique())))
    A["q1020"]["sentence"] = (f"In part (the list of 31 May 2026): natural gas holds the most capacity among the UK's major power stations, {f['top_fuel_mw'] / 1e3:.1f} GW in "
                              f"{f['fuel_Natural Gas_stations']} stations, just ahead of wind ({f['fuel_Wind_mw'] / 1e3:.1f} GW); no coal station is left on the list.")
    assert f["top_fuel"] == "Natural Gas" and f["coal_stations"] == 0
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_ba.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersBA.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
