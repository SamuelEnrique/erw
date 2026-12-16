"""Chain 920, Part AW, route 2: the headline figures of q921 to q940 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAW.json).

Written from questions_aw.md and the tables' shapes (runs/c920/shapes_aw1.txt to shapes_aw5.txt, read after the questions were
committed) before route 1's code was written, as rounds Y19 to Y46 asked: each figure defined on its own, every series matched to the
header's name for it, no total row summed with its parts, this December set against the same days of 2025 over the hours held in both.
Refused as asked, each by name:
- q925: ercot_interconnection_queue holds active and completed positions only; no position is withdrawn and withdrawn_date is empty.
- q940: ercot_transmission_projects is ERCOT's no-cost TPIT file; it holds no cost.
Answered in part, each by name:
- q926: the named table holds wind and solar only; the share is EIA-930's Texas region (TEX) from eia930_region_fuel_hourly, wind over
  the sum of its fuels (storage left out), with ERCO's wind from eia930_ba_wind_solar_hourly given beside it.
- q927: the 2026 table ends 27 November 07:00 UTC: 1 to 26 November (UTC days) in both years; subregions EIA names (utility zones,
  weather zones), not cities; those with every hour of the 26 days in both years.
- q930: the 13 EIA-930 regions summed (the lower 48 as EIA's regions hold it), each over the hours it holds in both years.
- q931: SEC filers with SIC 4911, 4931 or 4932 (electric services) in equity_universe; a parent and a subsidiary that both file are
  each counted, so the change is given per company (median) and the total is named as such.
- q933: projects with year in service 2027 not cancelled, denied or on hold, by the state where the project ends (x_end_state).
- q935: the table is EIA's International Energy Outlook 2023 (Reference case) and holds generation, not use: net generation.
- q937: the table gives renewable sources together, no solar: the renewable share of total generation.
- q938: FERC-714's latest filings (report year 2025), each planning area's winter peak forecast for 2026 against 2030, the areas
  holding both, summed (planning areas do not overlap in the form, but a utility's area and its holding company's may: named).
- q936, q937, q939: AEO2026's Counterfactual Baseline case (cb2026), the only case of the regional table; prices in 2025 dollars (the tables also hold
  a nominal series, given beside it for q936).

Usage: python count_csv_aw.py [--only q921,q925,...]   Writes count_check_aw.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_aw_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_aw_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def shift(ts, hours):
    t = datetime.datetime.strptime(ts[:16], "%Y-%m-%dT%H:%M") + datetime.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H:%M")


def num(x):
    try:
        return float(x)
    except ValueError:
        return None


# ---------------- AW1. The plants of 2026 and 2027
def q921():
    st = collections.Counter(); kind = collections.defaultdict(collections.Counter); n = 0
    for r in rows("eia860m_planned_generators"):
        if r["planned_operation_date"][:4] == "2027" and num(r["capacity_mw"]) is not None:
            c = float(r["capacity_mw"]); st[r["state"]] += c; kind[r["state"]][r["technology_group"]] += c; n += 1
    tot = sum(st.values()); top = max(st, key=lambda s: (st[s], s))
    put("q921", "generators", n); put("q921", "total_mw", tot); put("q921", "states", len(st))
    put("q921", "top_state", top); put("q921", "top_state_mw", st[top]); put("q921", "top_state_share_pct", 100 * st[top] / tot)
    for i, s in enumerate(sorted(st, key=lambda s: (-st[s], s))[:5]):
        put("q921", f"rank{i + 1}_state", s); put("q921", f"rank{i + 1}_mw", st[s])
        k = max(kind[s], key=lambda g: (kind[s][g], g)); put("q921", f"rank{i + 1}_lead_kind", k); put("q921", f"rank{i + 1}_lead_kind_mw", kind[s][k])
    for g, v in kind[top].items():
        put("q921", f"top_state_{g or 'none'}_mw", v)


def q922():
    st = collections.defaultdict(collections.Counter)
    for r in rows("eia860m_retired_generators"):
        y = r["retirement_date"][:4]
        if y in YRS and num(r["capacity_mw"]) is not None:
            st[y][(r["state"], r["technology_group"])] += float(r["capacity_mw"])
    for y in YRS:
        bys = collections.Counter()
        for (s, g), v in st[y].items():
            bys[s] += v
        put("q922", f"total_mw_{y}", sum(bys.values())); put("q922", f"states_{y}", len(bys))
        top = max(bys, key=lambda s: (bys[s], s)); put("q922", f"top_state_{y}", top); put("q922", f"top_state_mw_{y}", bys[top])
        g = max((gg for (s, gg) in st[y] if s == top), key=lambda gg: (st[y][(top, gg)], gg)); put("q922", f"top_state_lead_kind_{y}", g); put("q922", f"top_state_lead_kind_mw_{y}", st[y][(top, g)])
        byg = collections.Counter()
        for (s, gg), v in st[y].items():
            byg[gg] += v
        for gg, v in byg.items():
            put("q922", f"kind_{gg}_mw_{y}", v)
    put("q922", "last_month_2026", max(r["retirement_date"][:7] for r in rows("eia860m_retired_generators")))


def q923():
    mo = collections.Counter(); kind = collections.defaultdict(collections.Counter)
    for r in rows("eia860m_planned_generators"):
        d = r["planned_operation_date"]
        if d[:4] == "2027" and num(r["capacity_mw"]) is not None:
            mo[d[:7]] += float(r["capacity_mw"]); kind[d[:7]][r["technology_group"]] += float(r["capacity_mw"])
    for m in sorted(mo):
        put("q923", f"month_mw_{m}", mo[m])
    top = max(mo, key=lambda m: (mo[m], m)); put("q923", "top_month", top); put("q923", "top_month_mw", mo[top])
    put("q923", "top_month_share_pct", 100 * mo[top] / sum(mo.values())); put("q923", "months", len(mo))
    g = max(kind[top], key=lambda x: (kind[top][x], x)); put("q923", "top_month_lead_kind", g); put("q923", "top_month_lead_kind_mw", kind[top][g])
    put("q923", "december_mw", mo.get("2027-12", 0.0))


def q924():
    sh = collections.defaultdict(dict); name = {}; last = "0"
    for r in rows("eia_nuclear_outages_generator_daily"):
        if r["variable"] == "outage_share" and r["value"] != "":
            sh[r["entity"]][r["ts_utc"][:10]] = float(r["value"]); name[r["entity"]] = r["node"]; last = max(last, r["ts_utc"][:10])
    put("q924", "last_day", last)
    live = [e for e in sh if last in sh[e]]
    put("q924", "reactors_on_last_day", len(live)); put("q924", "fully_off_on_last_day", sum(sh[e][last] >= 0.999 for e in live))
    runs = {}; rel = {}
    for e in live:
        ds = sorted(sh[e]); i = len(ds) - 1
        if sh[e][ds[i]] < 0.999:
            continue
        # a day missing from the table (EIA skipped 26 November 2026) does not break a run; an absence of more than 7 days does
        while i > 0 and sh[e][ds[i - 1]] >= 0.999 and (datetime.date.fromisoformat(ds[i]) - datetime.date.fromisoformat(ds[i - 1])).days <= 7:
            i -= 1
        relisted = i > 0 and (datetime.date.fromisoformat(ds[i]) - datetime.date.fromisoformat(ds[i - 1])).days > 7
        runs[e] = ds[i]; rel[e] = (relisted, ds[i - 1] if relisted else "")
    rk = sorted(runs, key=lambda e: (runs[e], e))
    for i, e in enumerate(rk[:5]):
        put("q924", f"rank{i + 1}_relisted", rel[e][0]); put("q924", f"rank{i + 1}_last_day_before_absence", rel[e][1])
        put("q924", f"rank{i + 1}_reactor", name[e]); put("q924", f"rank{i + 1}_off_since", runs[e])
        put("q924", f"rank{i + 1}_days", (datetime.date.fromisoformat(last) - datetime.date.fromisoformat(runs[e])).days + 1)
    put("q924", "reactors_fully_off_now", len(runs))


def q925():
    put("q925", "refused", "ercot_interconnection_queue holds no withdrawn position")
    st = collections.Counter(r["status"] for r in rows("ercot_interconnection_queue")); put("q925", "statuses", ",".join(sorted(st)))


# ---------------- AW2. The grid this December
def q926():
    v = collections.defaultdict(dict)
    for r in rows("eia930_region_fuel_hourly"):
        if r["entity"] == "eia930:TEX" and r["value"] != "" and r["ts_utc"][:4] in YRS and r["ts_utc"][5:10] >= "12-01" and r["ts_utc"][5:10] <= "12-15":
            v[r["ts_utc"][:13]][r["variable"]] = float(r["value"])
    F = ("coal", "hydro", "natural_gas", "nuclear", "other", "solar", "wind")
    full = {t for t in v if all(f"net_generation_{f}_mw" in v[t] for f in F)}
    both = sorted(t[4:] for t in full if t[:4] == "2026" and "2025" + t[4:] in full)
    for y in YRS:
        tot = sum(sum(v[y + t][f"net_generation_{f}_mw"] for f in F) for t in both)
        for f in F:
            s = sum(v[y + t][f"net_generation_{f}_mw"] for t in both); put("q926", f"{f}_mwh_{y}", s); put("q926", f"{f}_share_pct_{y}", 100 * s / tot)
        put("q926", f"total_mwh_{y}", tot)
        put("q926", f"best_hour_wind_share_pct_{y}", max(100 * v[y + t]["net_generation_wind_mw"] / sum(v[y + t][f"net_generation_{f}_mw"] for f in F) for t in both))
    put("q926", "hours", len(both))
    w = collections.Counter()
    for r in rows("eia930_ba_wind_solar_hourly"):
        if r["entity"] == "eia930:ERCO" and r["variable"] == "net_generation_wind_mw" and r["value"] != "" and r["ts_utc"][:4] + r["ts_utc"][4:13] in {y + t for y in YRS for t in both}:
            w[r["ts_utc"][:4]] += float(r["value"])
    for y in YRS:
        put("q926", f"erco_wind_mwh_{y}", w[y])


def q927():
    v = {}; nm = {}
    for t in ("eia930_subba_demand_hourly_2025", "eia930_subba_demand_hourly_2026"):
        for r in rows(t):
            if r["value"] != "" and r["ts_utc"][5:7] == "11" and r["ts_utc"][8:10] <= "26":
                v[(r["entity"], r["ts_utc"][:13])] = float(r["value"]); nm[r["entity"]] = r["node"]
    hrs = {f"{d:02d}T{h:02d}" for d in range(1, 27) for h in range(24)}
    out = {}
    for e in sorted(nm):
        if all((e, f"{y}-11-{k}") in v for y in YRS for k in hrs):
            out[e] = [sum(v[(e, f"{y}-11-{k}")] for k in hrs) for y in YRS]
    put("q927", "areas", len(out)); put("q927", "hours", len(hrs))
    ch = {e: pct(b, a) for e, (a, b) in out.items()}
    big = [e for e in out if out[e][0] >= 1e6]          # areas that used at least 1 million MWh in the 26 days of 2025
    put("q927", "areas_1m", len(big))
    top = max(big, key=lambda e: (ch[e], e)); put("q927", "top_area", nm[top]); put("q927", "top_area_id", top)
    put("q927", "top_change_pct", ch[top]); put("q927", "top_mwh_2025", out[top][0]); put("q927", "top_mwh_2026", out[top][1])
    topa = max(out, key=lambda e: (out[e][1] - out[e][0], e)); put("q927", "top_abs_area", nm[topa]); put("q927", "top_abs_mwh", out[topa][1] - out[topa][0])
    low = min(big, key=lambda e: (ch[e], e)); put("q927", "low_area", nm[low]); put("q927", "low_change_pct", ch[low])
    a = sum(x[0] for x in out.values()); b = sum(x[1] for x in out.values()); put("q927", "all_change_pct", pct(b, a))
    put("q927", "rising_areas", sum(ch[e] > 0 for e in out))
    for i, e in enumerate(sorted(big, key=lambda e: (-ch[e], e))[:5]):
        put("q927", f"rank{i + 1}_area", nm[e]); put("q927", f"rank{i + 1}_change_pct", ch[e])


def q928():
    n = collections.Counter(); tot = collections.Counter(); low = {}
    for r in rows("ercot_all_hub_prices_history"):
        if r["variable"] != "spp_rtm" or r["value"] == "":
            continue
        lt = shift(r["ts_utc"], -6)
        y = lt[:4]
        if y in YRS and lt[5:10] <= "12-15":
            h = r["entity"][6:]; x = float(r["value"]); tot[(h, y)] += 1; n[(h, y)] += x < 0
            if (h, y) not in low or x < low[(h, y)][0]:
                low[(h, y)] = (x, lt)
    hubs = sorted({h for h, _ in tot})
    for h in hubs:
        for y in YRS:
            put("q928", f"{h}_neg_intervals_{y}", n[(h, y)]); put("q928", f"{h}_intervals_{y}", tot[(h, y)])
            put("q928", f"{h}_neg_hours_{y}", n[(h, y)] / 4); put("q928", f"{h}_neg_share_pct_{y}", 100 * n[(h, y)] / tot[(h, y)])
            put("q928", f"{h}_min_{y}", low[(h, y)][0]); put("q928", f"{h}_min_at_{y}", low[(h, y)][1])
    put("q928", "most_neg_hub_2026", max(hubs, key=lambda h: (n[(h, "2026")], h)))


def q929():
    m = collections.Counter()
    for r in rows("spp_curtailment_daily"):
        if r["entity"] == "spp:SPP" and r["variable"] == "curtailed_wind_mwh" and r["value"] != "":
            m[r["ts_utc"][:7]] += float(r["value"])
    ms = sorted(k for k in m if k[:4] == "2026")
    for k in ms:
        put("q929", f"month_mwh_{k}", m[k]); put("q929", f"month_mwh_2025-{k[5:]}", m.get("2025-" + k[5:], 0.0))
    top = max(ms, key=lambda k: (m[k], k)); put("q929", "top_month", top); put("q929", "top_month_mwh", m[top])
    put("q929", "same_month_2025_mwh", m["2025-" + top[5:]]); put("q929", "top_change_pct", pct(m[top], m["2025-" + top[5:]]))
    put("q929", "jan_nov_2026_mwh", sum(m[k] for k in ms if k[5:] <= "11")); put("q929", "jan_nov_2025_mwh", sum(m[f"2025-{i:02d}"] for i in range(1, 12)))
    put("q929", "first_month", min(m)); put("q929", "top_month_ever", max(m, key=lambda k: (m[k], k))); put("q929", "top_month_ever_mwh", max(m.values()))


def q930():
    v = collections.Counter(); hrs = collections.defaultdict(set)
    for r in rows("eia930_region_fuel_hourly"):
        if r["variable"] == "net_generation_solar_mw" and r["value"] != "" and r["ts_utc"][:4] in YRS and "12-01" <= r["ts_utc"][5:10] <= "12-15":
            v[(r["entity"], r["ts_utc"][:13])] = float(r["value"]); hrs[r["entity"]].add(r["ts_utc"][:13])
    regs = sorted(hrs)
    keys = [f"12-{d:02d}T{h:02d}" for d in range(1, 16) for h in range(24)]
    kk = {e: [k for k in keys if all((e, f"{y}-{k}") in v for y in YRS)] for e in regs}   # the hours each region holds in both years
    ok = [e for e in regs if kk[e]]
    put("q930", "regions", len(regs)); put("q930", "regions_full", sum(len(kk[e]) == len(keys) for e in regs)); put("q930", "hours_min", min(len(kk[e]) for e in ok))
    for e in ok:
        put("q930", f"{e[7:]}_hours", len(kk[e]))
    for y in YRS:
        put("q930", f"solar_mwh_{y}", sum(v[(e, f"{y}-{k}")] for e in ok for k in kk[e]))
        for e in ok:
            put("q930", f"{e[7:]}_mwh_{y}", sum(v[(e, f"{y}-{k}")] for k in kk[e]))
    put("q930", "change_pct", pct(R2["q930"]["solar_mwh_2026"], R2["q930"]["solar_mwh_2025"]))
    put("q930", "top_rise_region", max((e[7:] for e in ok), key=lambda e: (R2["q930"][f"{e}_mwh_2026"] - R2["q930"][f"{e}_mwh_2025"], e)))


# ---------------- AW3. Money at the year's end
def q931():
    uni = {r["entity_id"]: (r["name"], r["ticker"]) for r in rows("equity_universe") if r["sic"] in ("4911", "4931", "4932")}
    best = {}
    for r in rows("equity_fundamentals_quarterly"):
        if r["entity"] in uni and r["variable"] == "revenue_3m_usd" and r["value"] != "":
            k = (r["entity"], r["ts_utc"][:10])
            if k not in best or r["vintage"] > best[k][0]:
                best[k] = (r["vintage"], float(r["value"]))
    q = max(d for _, d in best); put("q931", "latest_quarter_end", q)
    yb = str(int(q[:4]) - 1) + q[4:]; put("q931", "year_before_quarter_end", yb)
    es = sorted(e for e in uni if (e, q) in best and (e, yb) in best and best[(e, yb)][1] > 0)
    put("q931", "companies", len(es)); put("q931", "companies_in_universe", len(uni))
    ch = [pct(best[(e, q)][1], best[(e, yb)][1]) for e in es]
    put("q931", "median_change_pct", statistics.median(ch)); put("q931", "rising", sum(c > 0 for c in ch))
    put("q931", "sum_now_usd", sum(best[(e, q)][1] for e in es)); put("q931", "sum_before_usd", sum(best[(e, yb)][1] for e in es))
    put("q931", "sum_change_pct", pct(R2["q931"]["sum_now_usd"], R2["q931"]["sum_before_usd"]))
    top = max(es, key=lambda e: (best[(e, q)][1], e)); put("q931", "largest", uni[top][0]); put("q931", "largest_now_usd", best[(top, q)][1]); put("q931", "largest_before_usd", best[(top, yb)][1])


def q932():
    v = {}
    for r in rows("imf_commodity_prices"):
        if r["entity"] == "imf:PCPS:PCOPP" and r["value"] != "":
            v[r["ts_utc"][:7]] = float(r["value"])
    last = max(v); yb = str(int(last[:4]) - 1) + last[4:]
    put("q932", "last_month", last); put("q932", "now_usd_t", v[last]); put("q932", "year_before_usd_t", v[yb]); put("q932", "change_pct", pct(v[last], v[yb]))
    top = max(v, key=lambda k: (v[k], k)); put("q932", "max_usd_t", v[top]); put("q932", "max_month", top); put("q932", "first_month", min(v))
    put("q932", "rank_now_of_months", sorted(v, key=lambda k: -v[k]).index(last) + 1); put("q932", "months", len(v))


def q933():
    st = collections.Counter(); n = collections.Counter(); miles = collections.Counter(); bad = ("cancelled", "denied", "on hold", "cancelled/on hold")
    for r in rows("eia_gas_pipeline_projects"):
        if r["x_year_in_service"] == "2027" and r["status"] not in bad:
            s = r["x_end_state"]; c = num(r["x_capacity_mmcfd"]) or 0.0; st[s] += c; n[s] += 1; miles[s] += num(r["x_miles"]) or 0.0
    put("q933", "projects", sum(n.values())); put("q933", "capacity_mmcfd", sum(st.values())); put("q933", "states", len(st))
    rk = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(rk[:5]):
        put("q933", f"rank{i + 1}_state", s); put("q933", f"rank{i + 1}_mmcfd", st[s]); put("q933", f"rank{i + 1}_projects", n[s])
    put("q933", "top_share_pct", 100 * st[rk[0]] / sum(st.values()))


# ---------------- AW4. Further ahead
def q934():
    v = collections.defaultdict(dict); case = collections.Counter()
    for r in rows("nlr_atb_electricity_costs"):
        if r["node"] == "Utility-Scale Battery Storage - 4Hr" and r["x_scenario"] == "Moderate" and r["variable"] == "occ" and r["value"] != "":
            v[r["x_case"]][r["ts_utc"][:4]] = float(r["value"]); case[r["x_case"]] += 1
            put("q934", "dollar_year", r["x_dollar_year"]); put("q934", "atb_version", r["x_atb_version"])
    c = "Market" if "Market" in v else sorted(v)[0]; put("q934", "case", c); put("q934", "cases", ",".join(sorted(v)))
    for y in ("2023", "2026", "2030", "2035"):
        put("q934", f"occ_usd_kw_{y}", v[c][y])
    put("q934", "change_2026_2030_pct", pct(v[c]["2030"], v[c]["2026"]))


def q935():
    g = {}
    for r in rows("eia_ieo_projections"):
        if r["variable"] == "generation" and r["x_scenario"] == "Reference" and r["node"].startswith("Net generation : Total : ") and r["value"] != "":
            g[(r["node"][25:], r["ts_utc"][:4])] = float(r["value"])
    C = ("Brazil", "Canada", "China", "India", "Japan", "Mexico", "Russia", "South Korea", "United States")
    cs = [c for c in C if (c, "2026") in g and (c, "2030") in g]
    put("q935", "countries", len(cs))
    for c in cs:
        put("q935", f"{c}_add_mwh", g[(c, "2030")] - g[(c, "2026")]); put("q935", f"{c}_change_pct", pct(g[(c, "2030")], g[(c, "2026")]))
    rk = sorted(cs, key=lambda c: (-(g[(c, "2030")] - g[(c, "2026")]), c))
    for i, c in enumerate(rk[:3]):
        put("q935", f"rank{i + 1}", c)
    if ("Total World", "2026") in g:
        put("q935", "world_add_mwh", g[("Total World", "2030")] - g[("Total World", "2026")])


def aeo(table, region=None):
    v = {}
    for r in rows(table):
        if r["x_scenario"] == "cb2026" and r["value"] != "" and r["x_dollar_year"] in ("2025", ""):   # prices in 2025 dollars (the nominal series set aside)
            v[(r.get("x_region", ""), r["node"].split(": ", 1)[-1] if table == "eia_aeo_emm_regions" else r["node"], r["ts_utc"][:4])] = (float(r["value"]), r["x_dollar_year"])
    return v


def q936():
    v = aeo("eia_aeo_electricity")
    nom = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_aeo_electricity") if r["x_scenario"] == "cb2026" and r["x_dollar_year"] == "nominal" and r["node"] == "Electricity : End-Use Prices : Residential"}
    put("q936", "nominal_usd_kwh_2026", nom["2026"]); put("q936", "nominal_usd_kwh_2030", nom["2030"]); put("q936", "nominal_change_2026_2030_pct", pct(nom["2030"], nom["2026"]))
    k = ("0-0", "Electricity : End-Use Prices : Residential")
    vals = {y: v[k + (y,)] for y in ("2025", "2026", "2030", "2035", "2050") if k + (y,) in v}
    for y, (x, dy) in vals.items():
        put("q936", f"residential_usd_kwh_{y}", x); put("q936", "dollar_year", dy)
    put("q936", "change_2026_2030_pct", pct(vals["2030"][0], vals["2026"][0])); put("q936", "case", "cb2026")
    ks = [kk for kk in v if kk[1] == k[1] and kk[2] == "2026"]; put("q936", "rows_2026", len(ks))


def q937():
    v = aeo("eia_aeo_electricity")
    for y in ("2026", "2030", "2050"):
        ren = v[("0-0", "Electricity : Total Electricity Generation by Fuel : Renewable Sources", y)][0]
        tot = v[("0-0", "Electricity : Total Electricity Generation", y)][0]
        put("q937", f"renewable_mwh_{y}", ren); put("q937", f"total_mwh_{y}", tot); put("q937", f"renewable_share_pct_{y}", 100 * ren / tot)


def q938():
    v = collections.defaultdict(dict); rep = collections.Counter()
    for r in rows("ferc714_planning_area_forecasts"):
        if r["variable"] == "winter_peak_forecast_mw" and r["value"] != "":
            v[(r["x_report_year"], r["entity"])][r["ts_utc"][:4]] = float(r["value"]); rep[r["x_report_year"]] += 1
    ry = max(rep); put("q938", "report_year", ry)
    es = sorted(e for (y, e) in v if y == ry)
    first = "2026"; put("q938", "first_forecast_year", first)   # the latest filings (report year 2025) forecast 2026 onward; one area also 2024
    put("q938", "areas_in_report", len(es))
    ok = [e for e in es if first in v[(ry, e)] and "2030" in v[(ry, e)] and v[(ry, e)][first] > 0]
    put("q938", "areas", len(ok))
    a = sum(v[(ry, e)][first] for e in ok); b = sum(v[(ry, e)]["2030"] for e in ok)
    put("q938", "winter_first_mw", a); put("q938", "winter_2030_mw", b); put("q938", "winter_growth_pct", pct(b, a))
    put("q938", "median_area_growth_pct", statistics.median(pct(v[(ry, e)]["2030"], v[(ry, e)][first]) for e in ok))
    sv = collections.defaultdict(dict)
    for r in rows("ferc714_planning_area_forecasts"):
        if r["variable"] == "summer_peak_forecast_mw" and r["value"] != "" and r["x_report_year"] == ry:
            sv[r["entity"]][r["ts_utc"][:4]] = float(r["value"])
    s1 = sum(sv[e][first] for e in ok if first in sv[e] and "2030" in sv[e]); s2 = sum(sv[e]["2030"] for e in ok if first in sv[e] and "2030" in sv[e])
    put("q938", "summer_growth_pct", pct(s2, s1))


def q939():
    v = aeo("eia_aeo_emm_regions")
    nm = {}
    for r in rows("eia_aeo_emm_regions"):
        nm[r["x_region"]] = r["x_region_name"]
    node = "Electricity : End-Use Prices : All Sectors Average"
    regs = sorted({k[0] for k in v if k[1].endswith(node)})
    ch = {}
    for g in regs:
        kk = [k for k in v if k[0] == g and k[1].endswith(node)]
        a = [v[k][0] for k in kk if k[2] == "2026"]; b = [v[k][0] for k in kk if k[2] == "2030"]
        if a and b:
            ch[g] = (a[0], b[0], pct(b[0], a[0]))
    reg = [g for g in ch if g != "5-0"]
    put("q939", "regions", len(reg))
    top = max(reg, key=lambda g: (ch[g][2], g)); low = min(reg, key=lambda g: (ch[g][2], g))
    put("q939", "top_region", nm[top]); put("q939", "top_2026", ch[top][0]); put("q939", "top_2030", ch[top][1]); put("q939", "top_change_pct", ch[top][2])
    put("q939", "low_region", nm[low]); put("q939", "low_change_pct", ch[low][2])
    put("q939", "us_2026", ch["5-0"][0]); put("q939", "us_2030", ch["5-0"][1]); put("q939", "us_change_pct", ch["5-0"][2])
    put("q939", "rising_regions", sum(ch[g][2] > 0 for g in reg))
    # extended after round Y47 (kept as Y41): each year for the Texas region and the US; the price by service category; the gas price
    for g, tag in (("5-1", "tre"), ("5-0", "us")):
        for k in sorted(v):
            if k[0] == g and k[1].endswith(node):
                put("q939", f"{tag}_all_{k[2]}", v[k][0])
        for cat in ("Generation", "Transmission", "Distribution"):
            kk = [k for k in v if k[0] == g and k[1].endswith("Electricity : Prices by Service Category : " + cat)]
            for y in ("2026", "2030"):
                put("q939", f"{tag}_{cat.lower()}_{y}", [v[k][0] for k in kk if k[2] == y][0])
            put("q939", f"{tag}_{cat.lower()}_change", R2["q939"][f"{tag}_{cat.lower()}_2030"] - R2["q939"][f"{tag}_{cat.lower()}_2026"])
        kk = [k for k in v if k[0] == g and k[1].endswith("Electricity : Fuel Prices : Natural Gas")]
        for y in ("2026", "2030"):
            put("q939", f"{tag}_gas_{y}", [v[k][0] for k in kk if k[2] == y][0])
    put("q939", "tre_all_change", R2["q939"]["top_2030"] - R2["q939"]["top_2026"])


def q940():
    put("q940", "refused", "ercot_transmission_projects holds no cost")


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(921, 941)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAW.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, (str, bool)):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, (str, bool)) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_aw.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
