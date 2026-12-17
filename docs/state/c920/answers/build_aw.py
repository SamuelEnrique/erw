"""Chain 920, Part AW, route 1: answer the twenty questions of questions_aw.md (q921 to q940) from the ERW tables.

Uses build.py's helpers (read, header, compute, the csv, Python and Stata writers). Writes q921.csv to q940.csv,
their .py and .do files, and answersAW.json beside this file. Reads warehouse/output read-only; every table read
has the ERW verdict public in docs/licenses.md: read() refuses any other table and stops the build.
Usage: python build_aw.py
"""
import json, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

HERE = B.HERE
answer, refuse, read, A, CSVROWS = B.answer, B.refuse, B.read, B.A, B.CSVROWS
IDS = [f"q{i}" for i in range(921, 941)]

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
    import datetime
    import pandas as pd

    def set_(q, f, k, v):
        f[k] = v; A[q]["figures"][k] = v

    def chunks(T, cols, keep):
        return pd.concat([keep(ch) for ch in read(T, usecols=cols, chunks=True)])

    def pc(a, b):
        return float(100 * (a / b - 1))

    # ================= AW1. The plants of 2026 and 2027
    # ---------------- q921
    T = "eia860m_planned_generators"
    pg = read(T, usecols=["entity_id", "state", "technology_group", "capacity_mw", "planned_operation_date", "name"])
    pg["capacity_mw"] = pd.to_numeric(pg.capacity_mw, errors="coerce"); pg["technology_group"] = pg.technology_group.fillna("")
    p7 = pg[(pg.planned_operation_date.astype(str).str[:4] == "2027") & pg.capacity_mw.notna()].copy()
    rows = []
    f = answer("q921", "Which state has the most new generating capacity planned to switch on in 2027, and of what kind?", "", [], rows, [T],
               "EIA-860M (October 2026): every generator planned or under construction with a planned operation date in 2027, nameplate MW, by "
               "state and technology group. Plans move: a date is the owner's report, not a promise.")
    st = p7.groupby("state").capacity_mw.sum(); kind = p7.groupby(["state", "technology_group"]).capacity_mw.sum()
    set_("q921", f, "generators", int(len(p7))); set_("q921", f, "total_mw", float(st.sum())); set_("q921", f, "states", int(len(st)))
    rk = sorted(st.index, key=lambda s: (-st[s], s)); top = rk[0]
    set_("q921", f, "top_state", top); set_("q921", f, "top_state_mw", float(st[top])); set_("q921", f, "top_state_share_pct", float(100 * st[top] / st.sum()))
    for i, s in enumerate(rk[:5]):
        ks = kind[s]; k = max(ks.index, key=lambda g: (ks[g], g))
        set_("q921", f, f"rank{i + 1}_state", s); set_("q921", f, f"rank{i + 1}_mw", float(st[s])); set_("q921", f, f"rank{i + 1}_lead_kind", k); set_("q921", f, f"rank{i + 1}_lead_kind_mw", float(ks[k]))
    for g, v_ in kind[top].items():
        set_("q921", f, f"top_state_{g or 'none'}_mw", float(v_))
    for s in rk:
        rows.append(row(T, f"state:{s}", "capacity_mw, planned 2027", "2027-01-01T00:00:00Z", float(st[s]), "state", s))
    for g, v_ in kind[top].items():
        rows.append(row(T, f"state:{top}", f"capacity_mw, planned 2027, {g}", "2027-01-01T00:00:00Z", float(v_), "kind in the top state", g))
    A["q921"]["sentence"] = (f"Texas has {f['top_state_mw'] / 1e3:.1f} GW of new generating capacity planned to switch on in 2027, {f['top_state_share_pct']:.0f}% of "
                             f"the {f['total_mw'] / 1e3:.1f} GW planned across {f['states']} states, more than three times California's "
                             f"{f['rank2_mw'] / 1e3:.1f} GW; solar leads it ({f['top_state_solar_mw'] / 1e3:.1f} GW), then batteries "
                             f"({f['top_state_storage_mw'] / 1e3:.1f} GW) and gas ({f['top_state_natural_gas_mw'] / 1e3:.1f} GW).")
    assert top == "TX" and f["rank2_state"] == "CA" and f["top_state_mw"] > 3 * f["rank2_mw"]

    # ---------------- q922
    T = "eia860m_retired_generators"
    rg = read(T, usecols=["state", "technology_group", "capacity_mw", "retirement_date"])
    rg["capacity_mw"] = pd.to_numeric(rg.capacity_mw, errors="coerce"); rg["y"] = rg.retirement_date.astype(str).str[:4]
    rows = []
    f = answer("q922", "Which state lost the most generating capacity to closures in 2026, and what did it burn?", "", [], rows, [T],
               "EIA-860M (October 2026): generators retired, nameplate MW, by state and technology group, 2025 and 2026 (2026 to October, the "
               "last month the table holds).")
    for y in YRS:
        z = rg[(rg.y == y) & rg.capacity_mw.notna()]
        bys = z.groupby("state").capacity_mw.sum(); top = max(bys.index, key=lambda s: (bys[s], s))
        set_("q922", f, f"total_mw_{y}", float(bys.sum())); set_("q922", f, f"states_{y}", int(len(bys)))
        set_("q922", f, f"top_state_{y}", top); set_("q922", f, f"top_state_mw_{y}", float(bys[top]))
        kz = z[z.state == top].groupby("technology_group").capacity_mw.sum(); g = max(kz.index, key=lambda x: (kz[x], x))
        set_("q922", f, f"top_state_lead_kind_{y}", g); set_("q922", f, f"top_state_lead_kind_mw_{y}", float(kz[g]))
        for gg, v_ in z.groupby("technology_group").capacity_mw.sum().items():
            set_("q922", f, f"kind_{gg}_mw_{y}", float(v_))
            rows.append(row(T, "US", f"capacity_mw retired, {gg}", f"{y}-01-01T00:00:00Z", float(v_), "kind", y))
        for s, v_ in bys.items():
            rows.append(row(T, f"state:{s}", "capacity_mw retired", f"{y}-01-01T00:00:00Z", float(v_), "state", y))
    set_("q922", f, "last_month_2026", rg.retirement_date.astype(str).str[:7].max())
    A["q922"]["sentence"] = (f"Texas closed the most generating capacity in 2026 to October, {f['top_state_mw_2026']:,.0f} MW, all of it gas, of "
                             f"{f['total_mw_2026']:,.0f} MW closed across {f['states_2026']} states, less than half the {f['total_mw_2025']:,.0f} MW closed in the "
                             f"whole of 2025, when Utah led with {f['top_state_mw_2025']:,.0f} MW, nearly all coal.")
    assert f["top_state_2026"] == "TX" and f["top_state_lead_kind_mw_2026"] == f["top_state_mw_2026"] and f["top_state_2025"] == "UT"

    # ---------------- q923
    T = "eia860m_planned_generators"
    rows = []
    f = answer("q923", "In which month of 2027 is the most new generating capacity planned to switch on, and how much?", "", [], rows, [T],
               "EIA-860M (October 2026): nameplate MW by planned operation month, 2027. Owners often give December, the year's last month, "
               "for a plant due some time in the year; a month is a report, not a schedule.")
    mo = p7.groupby(p7.planned_operation_date.astype(str).str[:7]).capacity_mw.sum()
    km = p7.groupby([p7.planned_operation_date.astype(str).str[:7], "technology_group"]).capacity_mw.sum()
    for m_, v_ in mo.items():
        set_("q923", f, f"month_mw_{m_}", float(v_)); rows.append(row(T, "US", "capacity_mw, planned", m_ + "-01T00:00:00Z", float(v_), "month", m_))
    top = max(mo.index, key=lambda m_: (mo[m_], m_))
    set_("q923", f, "top_month", top); set_("q923", f, "top_month_mw", float(mo[top])); set_("q923", f, "top_month_share_pct", float(100 * mo[top] / mo.sum()))
    set_("q923", f, "months", int(len(mo))); kt = km[top]; g = max(kt.index, key=lambda x: (kt[x], x))
    set_("q923", f, "top_month_lead_kind", g); set_("q923", f, "top_month_lead_kind_mw", float(kt[g])); set_("q923", f, "december_mw", float(mo.get("2027-12", 0.0)))
    A["q923"]["sentence"] = (f"December: {f['top_month_mw'] / 1e3:.1f} GW of the {mo.sum() / 1e3:.1f} GW planned for 2027 ({f['top_month_share_pct']:.0f}%) is "
                             f"due in its last month, about half of it solar; owners often give December for a plant due some time in the year.")
    assert top == "2027-12"

    # ---------------- q924
    T = "eia_nuclear_outages_generator_daily"
    nu = chunks(T, ["entity", "variable", "ts_utc", "value", "node"], lambda ch: ch[(ch.variable == "outage_share") & ch.value.notna()])
    nu["d"] = nu.ts_utc.str[:10]; last = nu.d.max()
    rows = []
    f = answer("q924", "Which nuclear reactor has been switched off the longest as 2026 ends, and since when?", "", [], rows, [T],
               "EIA's daily nuclear outages by reactor: the share of each reactor's capacity out each day. A reactor counts as off on a day when "
               "the whole of it is out; a day missing from the table (EIA skipped 26 November 2026) does not end a run, an absence of more than "
               "seven days does. Palisades left EIA's list after May 2022 and came back in September 2025, wholly out.")
    set_("q924", f, "last_day", last)
    live = nu[nu.d == last]; set_("q924", f, "reactors_on_last_day", int(live.entity.nunique())); set_("q924", f, "fully_off_on_last_day", int((live.value >= 0.999).sum()))
    runs = {}; rel = {}; nm = {}
    for e, g in nu[nu.entity.isin(live.entity)].groupby("entity"):
        g = g.drop_duplicates("d", keep="last").sort_values("d"); ds = list(g.d); vs = list(g.value); nm[e] = g.node.iloc[-1]
        i = len(ds) - 1
        if vs[i] < 0.999:
            continue
        while i > 0 and vs[i - 1] >= 0.999 and (datetime.date.fromisoformat(ds[i]) - datetime.date.fromisoformat(ds[i - 1])).days <= 7:
            i -= 1
        r_ = i > 0 and (datetime.date.fromisoformat(ds[i]) - datetime.date.fromisoformat(ds[i - 1])).days > 7
        runs[e] = ds[i]; rel[e] = (r_, ds[i - 1] if r_ else "")
    rk = sorted(runs, key=lambda e: (runs[e], e))
    for i, e in enumerate(rk[:5]):
        set_("q924", f, f"rank{i + 1}_relisted", bool(rel[e][0])); set_("q924", f, f"rank{i + 1}_last_day_before_absence", rel[e][1])
        set_("q924", f, f"rank{i + 1}_reactor", nm[e]); set_("q924", f, f"rank{i + 1}_off_since", runs[e])
        set_("q924", f, f"rank{i + 1}_days", (datetime.date.fromisoformat(last) - datetime.date.fromisoformat(runs[e])).days + 1)
        rows.append(row(T, e, "outage_share = 1, from", runs[e] + "T00:00:00Z", 1.0, "off since", nm[e]))
    set_("q924", f, "reactors_fully_off_now", len(runs))
    A["q924"]["sentence"] = (f"Of the {f['reactors_on_last_day']} reactors EIA lists, {f['reactors_fully_off_now']} were wholly off on 16 December 2026. Palisades "
                             f"has been off since it came back onto EIA's list on 9 September 2025 (it left the list after May 2022); of the reactors "
                             f"running before, North Anna 2 has been off longest, {f['rank2_days']} days, since 6 September 2026.")
    assert rk[0].endswith(":1") and nm[rk[0]].startswith("Palisades") and f["rank1_relisted"] and nm[rk[1]].startswith("North Anna") and f["rank2_off_since"] == "2026-09-06"

    # ---------------- q925
    T = "ercot_interconnection_queue"
    qq = read(T, usecols=["status"])
    rows = []
    f = answer("q925", "How much capacity left Texas's queue to connect to the grid in 2026, without being built, against 2025?", "", [], rows, [T],
               "Refused as asked: the table holds ERCOT's active and completed positions only; no position is withdrawn and withdrawn_date is empty.")
    set_("q925", f, "refused", "ercot_interconnection_queue holds no withdrawn position"); set_("q925", f, "statuses", ",".join(sorted(qq.status.unique())))
    A["q925"]["sentence"] = "Refused as asked: the table holds ERCOT's active and completed positions only, none withdrawn."
    A["q925"]["refused"] = True

    # ================= AW2. The grid this December
    # ---------------- q926
    T = "eia930_region_fuel_hourly"; T2 = "eia930_ba_wind_solar_hourly"
    F_ = ("coal", "hydro", "natural_gas", "nuclear", "other", "solar", "wind")
    def decsel(ch):
        t = ch.ts_utc.astype(str)
        return ch[t.str[:4].isin(YRS) & (t.str[5:10] >= "12-01") & (t.str[5:10] <= "12-15") & ch.value.notna()]
    rf = chunks(T, ["entity", "variable", "ts_utc", "value"], decsel)
    tx = rf[rf.entity == "eia930:TEX"].copy(); tx["t"] = tx.ts_utc.str[:13]
    pv = tx.pivot_table(index="t", columns="variable", values="value", aggfunc="last")
    pv = pv[[f"net_generation_{x}_mw" for x in F_]].dropna(); pv["y"] = pv.index.str[:4]; pv["k"] = pv.index.str[4:]
    keep = set(pv[pv.y == "2026"].k) & set(pv[pv.y == "2025"].k); pv = pv[pv.k.isin(keep)]
    rows = []
    f = answer("q926", "What share of Texas's power came from the wind in the first half of December 2026, against the same days of 2025?", "", [], rows, [T, T2],
               "In part: the named table holds wind and solar only, so the share is EIA-930's Texas region (TEX) from eia930_region_fuel_hourly, "
               "wind over the sum of its seven fuels (storage left out), the UTC hours of 1 to 15 December held in both years; ERCOT's own wind "
               "(ERCO, eia930_ba_wind_solar_hourly) over the same hours is given beside it.")
    for y in YRS:
        z = pv[pv.y == y]; tot = float(sum(z[f"net_generation_{x}_mw"].sum() for x in F_))
        for x in F_:
            s_ = float(z[f"net_generation_{x}_mw"].sum()); set_("q926", f, f"{x}_mwh_{y}", s_); set_("q926", f, f"{x}_share_pct_{y}", 100 * s_ / tot)
            rows.append(row(T, "eia930:TEX", f"net_generation_{x}_mw, sum", f"{y}-12-01T00:00:00Z", s_, "1 to 15 December (MWh)", y))
        set_("q926", f, f"total_mwh_{y}", tot)
        set_("q926", f, f"best_hour_wind_share_pct_{y}", float((100 * z.net_generation_wind_mw / sum(z[f"net_generation_{x}_mw"] for x in F_)).max()))
    set_("q926", f, "hours", int(len(keep)))
    wsel = {y + k for y in YRS for k in keep}
    ws = chunks(T2, ["entity", "variable", "ts_utc", "value"], lambda ch: ch[(ch.entity == "eia930:ERCO") & (ch.variable == "net_generation_wind_mw") & ch.value.notna()])
    ws = ws[ws.ts_utc.str[:13].isin(wsel)]
    for y in YRS:
        set_("q926", f, f"erco_wind_mwh_{y}", float(ws[ws.ts_utc.str[:4] == y].value.sum()))
    A["q926"]["sentence"] = (f"In part (EIA's Texas region, from a second table): the wind gave Texas {f['wind_share_pct_2026']:.0f}% of its power from 1 to 15 "
                             f"December 2026, against {f['wind_share_pct_2025']:.0f}% on the same days of 2025, and gas {f['natural_gas_share_pct_2026']:.0f}% "
                             f"against {f['natural_gas_share_pct_2025']:.0f}%; in its windiest hour the wind gave {f['best_hour_wind_share_pct_2026']:.0f}%.")
    assert f["wind_share_pct_2026"] > f["wind_share_pct_2025"] and f["natural_gas_share_pct_2026"] < f["natural_gas_share_pct_2025"]

    # ---------------- q927
    T = "eia930_subba_demand_hourly_2026"; T2 = "eia930_subba_demand_hourly_2025"
    def nov(ch):
        t = ch.ts_utc.astype(str)
        return ch[(t.str[5:7] == "11") & (t.str[8:10] <= "26") & ch.value.notna()]
    sb = pd.concat([chunks(T2, ["entity", "ts_utc", "value", "node"], nov), chunks(T, ["entity", "ts_utc", "value", "node"], nov)])
    sb["t"] = sb.ts_utc.str[:13]; sb = sb.drop_duplicates(["entity", "t"], keep="last"); sb["y"] = sb.t.str[:4]
    nm = sb.drop_duplicates("entity", keep="last").set_index("entity").node
    cnt = sb.groupby(["entity", "y"]).size().unstack(fill_value=0)
    ok = [e for e in cnt.index if all(cnt.loc[e].get(y, 0) == 624 for y in YRS)]
    tot = sb[sb.entity.isin(ok)].groupby(["entity", "y"]).value.sum().unstack()
    rows = []
    f = answer("q927", "Which city's area used the most more electricity in November 2026 than in November 2025?", "", [], rows, [T, T2],
               "In part: the 2026 table ends 27 November 07:00 UTC, so 1 to 26 November (UTC days) in both years; EIA-930's subregions (a "
               "utility's own area, a grid's zone or weather zone), not cities, those holding all 624 hours in both years. Ranked among the "
               "areas that used at least 1 million MWh in those days of 2025.")
    set_("q927", f, "areas", len(ok)); set_("q927", f, "hours", 624)
    ch_ = {e: pc(tot.loc[e, "2026"], tot.loc[e, "2025"]) for e in ok}
    big = [e for e in ok if tot.loc[e, "2025"] >= 1e6]; set_("q927", f, "areas_1m", len(big))
    top = max(big, key=lambda e: (ch_[e], e)); set_("q927", f, "top_area", nm[top]); set_("q927", f, "top_area_id", top)
    set_("q927", f, "top_change_pct", ch_[top]); set_("q927", f, "top_mwh_2025", float(tot.loc[top, "2025"])); set_("q927", f, "top_mwh_2026", float(tot.loc[top, "2026"]))
    topa = max(ok, key=lambda e: (tot.loc[e, "2026"] - tot.loc[e, "2025"], e)); set_("q927", f, "top_abs_area", nm[topa]); set_("q927", f, "top_abs_mwh", float(tot.loc[topa, "2026"] - tot.loc[topa, "2025"]))
    low = min(big, key=lambda e: (ch_[e], e)); set_("q927", f, "low_area", nm[low]); set_("q927", f, "low_change_pct", ch_[low])
    set_("q927", f, "all_change_pct", pc(tot["2026"].sum(), tot["2025"].sum())); set_("q927", f, "rising_areas", int(sum(ch_[e] > 0 for e in ok)))
    for i, e in enumerate(sorted(big, key=lambda e: (-ch_[e], e))[:5]):
        set_("q927", f, f"rank{i + 1}_area", nm[e]); set_("q927", f, f"rank{i + 1}_change_pct", ch_[e])
    for e in ok:
        for y in YRS:
            rows.append(row(T if y == "2026" else T2, e, "demand_mw, sum", f"{y}-11-01T00:00:00Z", float(tot.loc[e, y]), "1 to 26 November (MWh)", f"{nm[e]} {y}"))
    A["q927"]["sentence"] = (f"In part (EIA's utility areas and zones, 1 to 26 November): the Omaha Public Power District's area used {f['top_change_pct']:.1f}% "
                             f"more electricity than a year before, the most of the {f['areas_1m']} larger areas, and Kansas City Power & Light's "
                             f"{f['rank2_change_pct']:.1f}% more; western New York used {abs(f['low_change_pct']):.1f}% less, and all {f['areas']} areas "
                             f"together {f['all_change_pct']:.1f}% more.")
    assert top.endswith("OPPD") and f["rank2_area"].startswith("Kansas City") and f["low_area"].startswith("West (New York")

    # ---------------- q928
    T = "ercot_all_hub_prices_history"
    hp = chunks(T, ["entity", "variable", "ts_utc", "value"], lambda ch: ch[(ch.variable == "spp_rtm") & ch.value.notna() & ch.ts_utc.astype(str).str[:4].isin(["2025", "2026", "2027"])])
    hp["loct"] = (pd.to_datetime(hp.ts_utc.str[:16], format="%Y-%m-%dT%H:%M") - pd.Timedelta(hours=6)).dt.strftime("%Y-%m-%dT%H:%M")
    hp = hp[hp.loct.str[:4].isin(YRS) & (hp.loct.str[5:10] <= "12-15")]; hp["h"] = hp.entity.str[6:]; hp["y"] = hp.loct.str[:4]
    rows = []
    f = answer("q928", "For how many hours of 2026 so far did Texas's wholesale power sell below zero at its hubs, against the same span of 2025?", "", [], rows, [T],
               "ERCOT's real-time settlement point prices (wholesale, USD a MWh) at its hubs, every 15 minutes, 1 January to 15 December "
               "(Central, fixed UTC-6) of each year; hours are the 15-minute intervals below zero divided by four.")
    for (h, y), g in hp.groupby(["h", "y"]):
        n_ = int((g.value < 0).sum()); set_("q928", f, f"{h}_neg_intervals_{y}", n_); set_("q928", f, f"{h}_intervals_{y}", int(len(g)))
        set_("q928", f, f"{h}_neg_hours_{y}", n_ / 4); set_("q928", f, f"{h}_neg_share_pct_{y}", 100 * n_ / len(g))
        i = g.sort_values(["value", "loct"]).iloc[0]; set_("q928", f, f"{h}_min_{y}", float(i.value)); set_("q928", f, f"{h}_min_at_{y}", i.loct)
        rows.append(row(T, f"ercot:{h}", "spp_rtm < 0, hours", f"{y}-01-01T06:00:00Z", n_ / 4, "1 January to 15 December", y))
    hubs = sorted(hp.h.unique()); set_("q928", f, "most_neg_hub_2026", max(hubs, key=lambda h: (f[f"{h}_neg_intervals_2026"], h)))
    A["q928"]["sentence"] = (f"Power at ERCOT's West hub sold below zero in real time for {f['HB_WEST_neg_hours_2026']:,.0f} hours from 1 January to 15 December "
                             f"2026, against {f['HB_WEST_neg_hours_2025']:,.0f} in the same span of 2025, far more than at any other hub (North "
                             f"{f['HB_NORTH_neg_hours_2026']:.0f}, Houston {f['HB_HOUSTON_neg_hours_2026']:.0f}); averaged over the hubs, it was "
                             f"{f['HB_HUBAVG_neg_hours_2026']:.0f} hours, against {f['HB_HUBAVG_neg_hours_2025']:.0f}.")
    assert f["most_neg_hub_2026"] == "HB_WEST" and f["HB_WEST_neg_hours_2026"] > 3 * f["HB_NORTH_neg_hours_2026"]

    # ---------------- q929
    T = "spp_curtailment_daily"
    sc = read(T, usecols=["entity", "variable", "ts_utc", "value"]); sc = sc[(sc.entity == "spp:SPP") & (sc.variable == "curtailed_wind_mwh") & sc.value.notna()]
    m = sc.groupby(sc.ts_utc.str[:7]).value.sum()
    rows = []
    f = answer("q929", "In which month of 2026 did the central plains grid (SPP) hold back the most wind power, and how did that month compare with the same month of 2025?", "", [], rows, [T],
               "SPP's reported wind curtailment (economic, manual and redispatch together), MWh by month, its own footprint (not SPP West), "
               "December 2026 to the 15th.")
    ms = [k for k in m.index if k[:4] == "2026"]
    for k in ms:
        set_("q929", f, f"month_mwh_{k}", float(m[k])); set_("q929", f, f"month_mwh_2025-{k[5:]}", float(m.get("2025-" + k[5:], 0.0)))
        for y in YRS:
            rows.append(row(T, "spp:SPP", "curtailed_wind_mwh, month", f"{y}-{k[5:]}-01T00:00:00Z", float(m.get(f"{y}-{k[5:]}", 0.0)), "month", y))
    top = max(ms, key=lambda k: (m[k], k)); set_("q929", f, "top_month", top); set_("q929", f, "top_month_mwh", float(m[top]))
    set_("q929", f, "same_month_2025_mwh", float(m["2025-" + top[5:]])); set_("q929", f, "top_change_pct", pc(m[top], m["2025-" + top[5:]]))
    set_("q929", f, "jan_nov_2026_mwh", float(sum(m[k] for k in ms if k[5:] <= "11"))); set_("q929", f, "jan_nov_2025_mwh", float(sum(m[f"2025-{i:02d}"] for i in range(1, 12))))
    set_("q929", f, "first_month", m.index.min()); tm = max(m.index, key=lambda k: (m[k], k)); set_("q929", f, "top_month_ever", tm); set_("q929", f, "top_month_ever_mwh", float(m[tm]))
    A["q929"]["sentence"] = (f"March: SPP held back {f['top_month_mwh'] / 1e6:.2f} million MWh of wind power in March 2026, the most of any month since its "
                             f"record begins ({datetime.date(int(f['first_month'][:4]), int(f['first_month'][5:]), 1):%B %Y}), and {f['top_change_pct']:.0f}% more than in March 2025; over January to November it held back "
                             f"{f['jan_nov_2026_mwh'] / 1e6:.1f} million MWh, against {f['jan_nov_2025_mwh'] / 1e6:.1f} million in 2025.")
    assert top == "2026-03" and tm == top

    # ---------------- q930
    T = "eia930_region_fuel_hourly"
    so = rf[rf.variable == "net_generation_solar_mw"].copy(); so["t"] = so.ts_utc.str[:13]; so = so.drop_duplicates(["entity", "t"], keep="last")
    so["y"] = so.t.str[:4]; so["k"] = so.t.str[5:]
    rows = []
    f = answer("q930", "How much electricity did the lower 48's solar panels make in the first half of December 2026, against the same days of 2025?", "", [], rows, [T],
               "In part: EIA-930's 13 regions summed (the lower 48 as EIA's regions hold it), each over the UTC hours of 1 to 15 December it holds in "
               "both years; some regions report few hours (the Carolinas 77 of 360), so the total is a floor.")
    regs = sorted(so.entity.unique()); set_("q930", f, "regions", len(regs))
    kk = {}
    for e in regs:
        g = so[so.entity == e]; kk[e] = sorted(set(g[g.y == "2025"].k) & set(g[g.y == "2026"].k))
    ok = [e for e in regs if kk[e]]
    set_("q930", f, "regions_full", int(sum(len(kk[e]) == 360 for e in regs))); set_("q930", f, "hours_min", min(len(kk[e]) for e in ok))
    for e in ok:
        set_("q930", f, f"{e[7:]}_hours", len(kk[e]))
    for y in YRS:
        tt = 0.0
        for e in ok:
            g = so[(so.entity == e) & (so.y == y) & so.k.isin(kk[e])]; s_ = float(g.value.sum()); tt += s_
            set_("q930", f, f"{e[7:]}_mwh_{y}", s_); rows.append(row(T, e, "net_generation_solar_mw, sum", f"{y}-12-01T00:00:00Z", s_, "1 to 15 December (MWh)", y))
        set_("q930", f, f"solar_mwh_{y}", tt)
    set_("q930", f, "change_pct", pc(f["solar_mwh_2026"], f["solar_mwh_2025"]))
    set_("q930", f, "top_rise_region", max((e[7:] for e in ok), key=lambda e: (f[f"{e}_mwh_2026"] - f[f"{e}_mwh_2025"], e)))
    A["q930"]["sentence"] = (f"In part (EIA's regions, over the hours each holds in both years): the lower 48's solar panels made at least "
                             f"{f['solar_mwh_2026'] / 1e6:.1f} million MWh from 1 to 15 December 2026, {f['change_pct']:.0f}% more than the "
                             f"{f['solar_mwh_2025'] / 1e6:.1f} million of the same days of 2025; Texas added the most.")
    assert f["top_rise_region"] == "TEX"

    # ================= AW3. Money at the year's end
    # ---------------- q931
    T = "equity_fundamentals_quarterly"; T2 = "equity_universe"
    un = read(T2, usecols=["entity_id", "name", "ticker", "sic"]); un = un[un.sic.astype(str).isin(["4911", "4931", "4932"])].set_index("entity_id")
    ef = read(T, usecols=["entity", "variable", "ts_utc", "value", "vintage"])
    ef = ef[ef.entity.isin(un.index) & (ef.variable == "revenue_3m_usd") & ef.value.notna()].copy(); ef["d"] = ef.ts_utc.str[:10]
    ef = ef.sort_values("vintage").drop_duplicates(["entity", "d"], keep="last").set_index(["entity", "d"]).value
    qd = max(d for _, d in ef.index); yb = str(int(qd[:4]) - 1) + qd[4:]
    rows = []
    f = answer("q931", "How much did the listed utilities take in revenue in the latest quarter held, against the same quarter a year before?", "", [], rows, [T, T2],
               "In part: SEC filers with SIC 4911, 4931 or 4932 (electric services) in the ERW's equity universe, revenue for the three months to "
               "30 September 2026 against the same quarter of 2025, each company's latest filing; a parent and a subsidiary that both file are "
               "each counted, so the change is given per company (the median), and the total is a sum of filings, not of distinct business.")
    es = sorted(e for e in un.index if (e, qd) in ef.index and (e, yb) in ef.index and ef[(e, yb)] > 0)
    set_("q931", f, "latest_quarter_end", qd); set_("q931", f, "year_before_quarter_end", yb); set_("q931", f, "companies", len(es)); set_("q931", f, "companies_in_universe", int(len(un)))
    chs = [pc(ef[(e, qd)], ef[(e, yb)]) for e in es]
    set_("q931", f, "median_change_pct", float(pd.Series(chs).median())); set_("q931", f, "rising", int(sum(c > 0 for c in chs)))
    set_("q931", f, "sum_now_usd", float(sum(ef[(e, qd)] for e in es))); set_("q931", f, "sum_before_usd", float(sum(ef[(e, yb)] for e in es)))
    set_("q931", f, "sum_change_pct", pc(f["sum_now_usd"], f["sum_before_usd"]))
    top = max(es, key=lambda e: (ef[(e, qd)], e)); set_("q931", f, "largest", un.loc[top, "name"]); set_("q931", f, "largest_now_usd", float(ef[(top, qd)])); set_("q931", f, "largest_before_usd", float(ef[(top, yb)]))
    for e in es:
        for d_ in (yb, qd):
            rows.append(row(T, e, "revenue_3m_usd", d_ + "T00:00:00Z", float(ef[(e, d_)]), "quarter", un.loc[e, "ticker"]))
    A["q931"]["sentence"] = (f"In part (SEC filers in electric services; a parent and its subsidiaries each counted): the median one of {f['companies']} took "
                             f"{f['median_change_pct']:.1f}% more revenue in the three months to 30 September 2026 than a year before, and "
                             f"{f['rising']} of them took more; the largest, Constellation Energy, took ${f['largest_now_usd'] / 1e9:.2f} billion, against "
                             f"${f['largest_before_usd'] / 1e9:.2f} billion.")
    assert f["largest"].startswith("Constellation")

    # ---------------- q932
    T = "imf_commodity_prices"
    cu = read(T, usecols=["entity", "ts_utc", "value"]); cu = cu[(cu.entity == "imf:PCPS:PCOPP") & cu.value.notna()].copy(); cu["m"] = cu.ts_utc.str[:7]
    V = cu.drop_duplicates("m", keep="last").set_index("m").value.sort_index(); last = V.index[-1]; yb = str(int(last[:4]) - 1) + last[4:]
    rows = []
    f = answer("q932", "What did a ton of copper, the metal of the wires, cost in November 2026, against a year before?", "", [], rows, [T],
               "The IMF's monthly world price of copper (USD a metric ton, grade A cathode, LME), January 2019 to November 2026.")
    set_("q932", f, "last_month", last); set_("q932", f, "now_usd_t", float(V[last])); set_("q932", f, "year_before_usd_t", float(V[yb])); set_("q932", f, "change_pct", pc(V[last], V[yb]))
    top = max(V.index, key=lambda k: (V[k], k)); set_("q932", f, "max_usd_t", float(V[top])); set_("q932", f, "max_month", top); set_("q932", f, "first_month", V.index[0])
    set_("q932", f, "rank_now_of_months", sorted(V.index, key=lambda k: -V[k]).index(last) + 1); set_("q932", f, "months", int(len(V)))
    for k, v_ in V.items():
        rows.append(row(T, "imf:PCPS:PCOPP", "price", k + "-01T00:00:00Z", float(v_), "month", "copper"))
    A["q932"]["sentence"] = (f"A metric ton of copper cost ${f['now_usd_t']:,.0f} on world markets in November 2026, {f['change_pct']:.0f}% more than the "
                             f"${f['year_before_usd_t']:,.0f} of November 2025, below October's ${f['max_usd_t']:,.0f}, the most of any month since 2019.")
    assert top == "2026-10"

    # ---------------- q933
    T = "eia_gas_pipeline_projects"
    gp = read(T, usecols=["status", "x_year_in_service", "x_end_state", "x_capacity_mmcfd", "x_miles", "x_project_name"])
    gp = gp[(gp.x_year_in_service.astype(str).str[:4] == "2027") & ~gp.status.isin(["cancelled", "denied", "on hold", "cancelled/on hold"])].copy()
    gp["c"] = pd.to_numeric(gp.x_capacity_mmcfd, errors="coerce").fillna(0.0)
    rows = []
    f = answer("q933", "Which state gets the most new natural gas pipeline capacity due in 2027?", "", [], rows, [T],
               "In part: EIA's natural gas pipeline projects (August 2026 file), projects with year in service 2027 not cancelled, denied or on "
               "hold, capacity in million cubic feet a day, by the state where the project ends (x_end_state; MX is Mexico).")
    stc = gp.groupby("x_end_state").c.sum(); n_ = gp.groupby("x_end_state").size()
    set_("q933", f, "projects", int(len(gp))); set_("q933", f, "capacity_mmcfd", float(stc.sum())); set_("q933", f, "states", int(len(stc)))
    rk = sorted(stc.index, key=lambda s: (-stc[s], s))
    for i, s in enumerate(rk[:5]):
        set_("q933", f, f"rank{i + 1}_state", s); set_("q933", f, f"rank{i + 1}_mmcfd", float(stc[s])); set_("q933", f, f"rank{i + 1}_projects", int(n_[s]))
    set_("q933", f, "top_share_pct", float(100 * stc[rk[0]] / stc.sum()))
    for s in rk:
        rows.append(row(T, f"state:{s}", "x_capacity_mmcfd, sum", "2027-01-01T00:00:00Z", float(stc[s]), "end state", s))
    A["q933"]["sentence"] = (f"Texas: {f['rank1_projects']} gas pipeline projects due in 2027 end there, with {f['rank1_mmcfd'] / 1e3:.1f} billion cubic feet a day of "
                             f"capacity, {f['top_share_pct']:.0f}% of the {f['capacity_mmcfd'] / 1e3:.1f} billion due that year; Louisiana is next, "
                             f"{f['rank2_mmcfd'] / 1e3:.1f} billion in {f['rank2_projects']} projects.")
    assert rk[:2] == ["TX", "LA"]

    # ================= AW4. Further ahead
    # ---------------- q934
    T = "nlr_atb_electricity_costs"
    at = read(T, usecols=["variable", "ts_utc", "value", "node", "x_scenario", "x_case", "x_dollar_year", "x_atb_version"])
    at = at[(at.node == "Utility-Scale Battery Storage - 4Hr") & (at.x_scenario == "Moderate") & (at.variable == "occ") & at.value.notna()]
    c_ = "Market" if "Market" in set(at.x_case) else sorted(at.x_case.unique())[0]; z = at[at.x_case == c_].set_index(at[at.x_case == c_].ts_utc.str[:4]).value
    rows = []
    f = answer("q934", "By the national lab's estimate, how much cheaper will a new grid battery be to build in 2030 than in 2026?", "", [], rows, [T],
               "The national lab's Annual Technology Baseline (2025 edition), utility-scale four-hour battery, Moderate scenario, overnight "
               "capital cost (USD a kW of power, in 2023 dollars); the table holds the R&D case only for batteries.")
    set_("q934", f, "dollar_year", str(at.x_dollar_year.iloc[0])); set_("q934", f, "atb_version", at.x_atb_version.iloc[0]); set_("q934", f, "case", c_); set_("q934", f, "cases", ",".join(sorted(at.x_case.unique())))
    for y in ("2023", "2026", "2030", "2035"):
        set_("q934", f, f"occ_usd_kw_{y}", float(z[y]))
    for y, v_ in z.items():
        rows.append(row(T, "nlr_atb_2025:battery 4Hr moderate", "occ", y + "-01-01T00:00:00Z", float(v_), "year", c_))
    set_("q934", f, "change_2026_2030_pct", pc(z["2030"], z["2026"]))
    A["q934"]["sentence"] = (f"By the national lab's moderate estimate, a four-hour grid battery will cost ${f['occ_usd_kw_2030']:,.0f} a kW to build in 2030, "
                             f"{abs(f['change_2026_2030_pct']):.0f}% less than the ${f['occ_usd_kw_2026']:,.0f} of 2026 (2023 dollars); it put 2023 at "
                             f"${f['occ_usd_kw_2023']:,.0f}.")

    # ---------------- q935
    T = "eia_ieo_projections"
    ie = read(T, usecols=["variable", "ts_utc", "value", "node", "x_scenario"])
    ie = ie[(ie.variable == "generation") & (ie.x_scenario == "Reference") & ie.node.str.startswith("Net generation : Total : ") & ie.value.notna()].copy()
    ie["c"] = ie.node.str[25:]; ie["y"] = ie.ts_utc.str[:4]; G = ie.drop_duplicates(["c", "y"], keep="last").set_index(["c", "y"]).value
    rows = []
    f = answer("q935", "After China, which country does the government's world outlook expect to add the most electricity use by 2030?", "", [], rows, [T],
               "In part: the table is EIA's International Energy Outlook 2023, Reference case, and holds generation, not use: each country's net "
               "generation in 2030 against 2026, the nine countries it names.")
    C = ("Brazil", "Canada", "China", "India", "Japan", "Mexico", "Russia", "South Korea", "United States")
    cs = [c for c in C if (c, "2026") in G.index and (c, "2030") in G.index]; set_("q935", f, "countries", len(cs))
    for c in cs:
        set_("q935", f, f"{c}_add_mwh", float(G[(c, "2030")] - G[(c, "2026")])); set_("q935", f, f"{c}_change_pct", pc(G[(c, "2030")], G[(c, "2026")]))
        for y in ("2026", "2030"):
            rows.append(row(T, f"ieo2023:{c}", "net generation, total", y + "-01-01T00:00:00Z", float(G[(c, y)]), "year", c))
    rk = sorted(cs, key=lambda c: (-(G[(c, "2030")] - G[(c, "2026")]), c))
    for i, c in enumerate(rk[:3]):
        set_("q935", f, f"rank{i + 1}", c)
    if ("Total World", "2026") in G.index:
        set_("q935", f, "world_add_mwh", float(G[("Total World", "2030")] - G[("Total World", "2026")]))
    A["q935"]["sentence"] = (f"India, by generation (the outlook of 2023 gives generation, not use): it adds {f['India_add_mwh'] / 1e6:.0f} TWh from 2026 to 2030, "
                             f"{f['India_change_pct']:.0f}% more, after China's {f['China_add_mwh'] / 1e6:.0f} TWh; the US adds {f['United States_add_mwh'] / 1e6:.0f} "
                             f"TWh and Japan falls by {abs(f['Japan_add_mwh']) / 1e6:.0f}.")
    assert rk[:3] == ["China", "India", "United States"]

    # ---------------- q936, q937
    T = "eia_aeo_electricity"
    ae = read(T, usecols=["ts_utc", "value", "node", "x_scenario", "x_region", "x_dollar_year"]); ae = ae[(ae.x_scenario == "cb2026") & ae.value.notna()].copy(); ae["y"] = ae.ts_utc.str[:4]
    nomr = ae[(ae.node == "Electricity : End-Use Prices : Residential") & (ae.x_dollar_year.astype(str) == "nominal")].set_index("y").value
    ae = ae[ae.x_dollar_year.fillna("").astype(str).isin(["2025", ""])]   # prices in 2025 dollars, the nominal series set aside
    res = ae[ae.node == "Electricity : End-Use Prices : Residential"].set_index("y")
    rows = []
    f = answer("q936", "What does the government's 2026 outlook expect a household to pay for a kilowatt-hour in 2030, against 2026?", "", [], rows, [T],
               "EIA's Annual Energy Outlook 2026, its Counterfactual Baseline case (cb2026), the residential end-use price of electricity, USD a kWh "
               f"in {res.x_dollar_year.iloc[0]} dollars (inflation taken out); the nominal series beside it.")
    for y in ("2025", "2026", "2030", "2035", "2050"):
        set_("q936", f, f"residential_usd_kwh_{y}", float(res.loc[y, "value"]))
    set_("q936", f, "dollar_year", str(res.x_dollar_year.iloc[0])); set_("q936", f, "change_2026_2030_pct", pc(res.loc["2030", "value"], res.loc["2026", "value"])); set_("q936", f, "case", "cb2026")
    set_("q936", f, "rows_2026", int((res.index == "2026").sum()))
    set_("q936", f, "nominal_usd_kwh_2026", float(nomr["2026"])); set_("q936", f, "nominal_usd_kwh_2030", float(nomr["2030"])); set_("q936", f, "nominal_change_2026_2030_pct", pc(nomr["2030"], nomr["2026"]))
    for y, r_ in res.iterrows():
        rows.append(row(T, "aeo2026:residential price", "value", y + "-01-01T00:00:00Z", float(r_.value), "year", "cb2026"))
    A["q936"]["sentence"] = (f"About the same, after inflation: EIA's 2026 outlook (its baseline case) puts a household's kilowatt-hour at "
                             f"{100 * f['residential_usd_kwh_2030']:.1f} cents in 2030, against {100 * f['residential_usd_kwh_2026']:.1f} cents in 2026 (2025 dollars), "
                             f"{abs(f['change_2026_2030_pct']):.1f}% less (in the dollars of each year, {f['nominal_change_2026_2030_pct']:.1f}% more), and {100 * f['residential_usd_kwh_2050']:.1f} cents in 2050.")
    rows = []
    f = answer("q937", "What share of the country's power does the government's 2026 outlook expect the sun to supply in 2030, against 2026?", "", [], rows, [T],
               "In part: the table gives renewable sources together, no solar; EIA's Annual Energy Outlook 2026, Counterfactual Baseline case "
               "(cb2026), renewable generation over total electricity generation.")
    for y in ("2026", "2030", "2050"):
        ren = float(ae[(ae.node == "Electricity : Total Electricity Generation by Fuel : Renewable Sources") & (ae.y == y)].value.iloc[0])
        tot = float(ae[(ae.node == "Electricity : Total Electricity Generation") & (ae.y == y)].value.iloc[0])
        set_("q937", f, f"renewable_mwh_{y}", ren); set_("q937", f, f"total_mwh_{y}", tot); set_("q937", f, f"renewable_share_pct_{y}", 100 * ren / tot)
        rows.append(row(T, "aeo2026:renewable share", "renewable over total generation", y + "-01-01T00:00:00Z", 100 * ren / tot, "year (%)", "cb2026"))
    A["q937"]["sentence"] = (f"In part (renewables together, no solar alone): EIA's 2026 outlook expects renewable sources to make {f['renewable_share_pct_2030']:.0f}% "
                             f"of the country's power in 2030, against {f['renewable_share_pct_2026']:.0f}% in 2026, and {f['renewable_share_pct_2050']:.0f}% in 2050.")

    # ---------------- q938
    T = "ferc714_planning_area_forecasts"
    fe = read(T, usecols=["entity", "variable", "ts_utc", "value", "x_report_year"]); fe = fe[fe.value.notna()].copy(); fe["y"] = fe.ts_utc.str[:4]
    ry = str(fe.x_report_year.astype(str).max()); fr = fe[fe.x_report_year.astype(str) == ry]
    rows = []
    f = answer("q938", "How much do the utilities forecast their winter peak to grow by 2030?", "", [], rows, [T],
               "In part: FERC Form 714's latest filings (report year 2025), each planning area's winter peak forecast for 2026 against 2030, the "
               "areas holding both. The sum is of filings: a grid's area and the utilities inside it may both file, so the median area is the "
               "headline and the sum is named as a sum of filings.")
    w = fr[fr.variable == "winter_peak_forecast_mw"].pivot_table(index="entity", columns="y", values="value", aggfunc="last")
    s_ = fr[fr.variable == "summer_peak_forecast_mw"].pivot_table(index="entity", columns="y", values="value", aggfunc="last")
    ok = [e for e in w.index if pd.notna(w.loc[e].get("2026")) and pd.notna(w.loc[e].get("2030")) and w.loc[e, "2026"] > 0]
    set_("q938", f, "report_year", ry); set_("q938", f, "first_forecast_year", "2026"); set_("q938", f, "areas_in_report", int(fr.entity.nunique())); set_("q938", f, "areas", len(ok))
    a_ = float(w.loc[ok, "2026"].sum()); b_ = float(w.loc[ok, "2030"].sum())
    set_("q938", f, "winter_first_mw", a_); set_("q938", f, "winter_2030_mw", b_); set_("q938", f, "winter_growth_pct", pc(b_, a_))
    set_("q938", f, "median_area_growth_pct", float(pd.Series([pc(w.loc[e, "2030"], w.loc[e, "2026"]) for e in ok]).median()))
    ss = [e for e in ok if e in s_.index and pd.notna(s_.loc[e].get("2026")) and pd.notna(s_.loc[e].get("2030"))]
    set_("q938", f, "summer_growth_pct", pc(s_.loc[ss, "2030"].sum(), s_.loc[ss, "2026"].sum()))
    for y in [str(x) for x in range(2026, 2036)]:
        if y in w.columns:
            rows.append(row(T, "ferc714:areas with 2026 and 2030", "winter_peak_forecast_mw, sum", y + "-01-01T00:00:00Z", float(w.loc[ok, y].sum()), "year", f"report year {ry}"))
    A["q938"]["sentence"] = (f"In part (a sum of filings, which overlap): the utilities' latest forecasts put their winter peaks "
                             f"{f['winter_growth_pct']:.0f}% higher in 2030 than in 2026, more than their summer peaks ({f['summer_growth_pct']:.0f}%); the "
                             f"median planning area of {f['areas']} expects {f['median_area_growth_pct']:.1f}%.")

    # ---------------- q939
    T = "eia_aeo_emm_regions"
    em = read(T, usecols=["ts_utc", "value", "node", "x_scenario", "x_region", "x_region_name", "x_dollar_year"])
    em = em[(em.x_scenario == "cb2026") & (em.x_dollar_year.astype(str) == "2025") & em.node.str.endswith("Electricity : End-Use Prices : All Sectors Average") & em.value.notna()].copy(); em["y"] = em.ts_utc.str[:4]
    pv = em.pivot_table(index=["x_region", "x_region_name"], columns="y", values="value", aggfunc="first")
    rows = []
    f = answer("q939", "In which region does the government's 2026 outlook expect the price of electricity to rise the most by 2030?", "", [], rows, [T],
               "EIA's Annual Energy Outlook 2026 by electricity market module region, its Counterfactual Baseline case (cb2026), the average "
               "end-use price over all sectors, USD a kWh in 2025 dollars, 2026 against 2030.")
    ch_ = {g: (float(pv.loc[(g, n), "2026"]), float(pv.loc[(g, n), "2030"]), pc(pv.loc[(g, n), "2030"], pv.loc[(g, n), "2026"]), n) for g, n in pv.index}
    reg = [g for g in ch_ if g != "5-0"]; set_("q939", f, "regions", len(reg))
    top = max(reg, key=lambda g: (ch_[g][2], g)); low = min(reg, key=lambda g: (ch_[g][2], g))
    set_("q939", f, "top_region", ch_[top][3]); set_("q939", f, "top_2026", ch_[top][0]); set_("q939", f, "top_2030", ch_[top][1]); set_("q939", f, "top_change_pct", ch_[top][2])
    set_("q939", f, "low_region", ch_[low][3]); set_("q939", f, "low_change_pct", ch_[low][2])
    set_("q939", f, "us_2026", ch_["5-0"][0]); set_("q939", f, "us_2030", ch_["5-0"][1]); set_("q939", f, "us_change_pct", ch_["5-0"][2])
    set_("q939", f, "rising_regions", int(sum(ch_[g][2] > 0 for g in reg)))
    for g in sorted(ch_):
        rows.append(row(T, f"aeo2026_emm:{g}", "all sectors average price", "2030-01-01T00:00:00Z", ch_[g][2], "change 2026 to 2030 (%)", ch_[g][3]))
    # extended after round Y47 (kept as Y41): each year for the Texas region and the US; the price by service category; the gas price
    ex = read(T, usecols=["entity", "ts_utc", "value", "node", "x_scenario", "x_region", "x_dollar_year", "unit"])
    ex = ex[(ex.x_scenario == "cb2026") & ex.x_region.isin(["5-1", "5-0"]) & ex.value.notna() & ex.x_dollar_year.fillna("").astype(str).isin(["2025", ""])].copy()
    ex["y"] = ex.ts_utc.str[:4]; ex["s"] = ex.node.str.split(": ", n=1).str[1]
    for g, tag in (("5-1", "tre"), ("5-0", "us")):
        z = ex[(ex.x_region == g) & (ex.s == "Electricity : End-Use Prices : All Sectors Average")]
        assert z.y.is_unique
        for y, v_ in zip(z.y, z.value):
            set_("q939", f, f"{tag}_all_{y}", float(v_)); rows.append(row(T, f"aeo2026_emm:{g}", "all sectors average price", y + "-01-01T00:00:00Z", float(v_), "year (USD/kWh, 2025 dollars)", tag))
        for cat in ("Generation", "Transmission", "Distribution"):
            z = ex[(ex.x_region == g) & (ex.s == "Electricity : Prices by Service Category : " + cat)].set_index("y").value
            assert z.index.is_unique
            for y in ("2026", "2030"):
                set_("q939", f, f"{tag}_{cat.lower()}_{y}", float(z[y])); rows.append(row(T, f"aeo2026_emm:{g}", f"price, {cat.lower()}", y + "-01-01T00:00:00Z", float(z[y]), "service category (USD/kWh)", tag))
            set_("q939", f, f"{tag}_{cat.lower()}_change", float(z["2030"]) - float(z["2026"]))
        z = ex[(ex.x_region == g) & (ex.s == "Electricity : Fuel Prices : Natural Gas")]
        assert z.y.is_unique and set(z.unit) == {"USD/MMBtu"}, (len(z), set(z.unit))
        z = z.set_index("y").value
        for y in ("2026", "2030"):
            set_("q939", f, f"{tag}_gas_{y}", float(z[y])); rows.append(row(T, f"aeo2026_emm:{g}", "natural gas price to power", y + "-01-01T00:00:00Z", float(z[y]), "USD/MMBtu", tag))
    set_("q939", f, "tre_all_change", f["top_2030"] - f["top_2026"])
    assert f["tre_generation_change"] > 0.75 * f["tre_all_change"] and f["us_generation_change"] < 0
    A["q939"]["sentence"] = (f"Texas: EIA's 2026 outlook (its baseline case) expects the average price of electricity there to rise {f['top_change_pct']:.0f}% from "
                             f"2026 to 2030 after inflation, from {100 * f['top_2026']:.1f} to {100 * f['top_2030']:.1f} cents a kWh, the most of "
                             f"{f['regions']} regions; for the US it expects {abs(f['us_change_pct']):.1f}% less, and {f['rising_regions']} regions rise.")
    assert f["top_region"] == "Texas Reliability Entity" and f["us_change_pct"] < 0

    # ---------------- q940
    T = "ercot_transmission_projects"
    rows = []
    f = answer("q940", "Which single transmission project does ERCOT expect to finish in 2027 at the highest cost?", "", [], rows, [T],
               "Refused as asked: the table is ERCOT's no-cost Transmission Project and Information Tracking file; it holds no cost.")
    set_("q940", f, "refused", "ercot_transmission_projects holds no cost")
    A["q940"]["sentence"] = "Refused as asked: the table is ERCOT's no-cost project file and holds no cost."
    A["q940"]["refused"] = True
    # ================= write
    meta = {}
    for k in IDS:
        for t in A[k]["tables"]:
            meta[t] = B.header(t)
    for qid in IDS:
        a = A[qid]
        if a["status"] != "answered":
            continue
        lines = [f"# Chain 920, {qid}: {a['question']}", f"# Built by docs/state/c920/answers/build_aw.py, {pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%M:%SZ')}",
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
    with open(os.path.join(HERE, "answersAW.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    for k in IDS:
        print(k, A[k]["status"], "|", A[k]["sentence"])


MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

if __name__ == "__main__":
    main()
