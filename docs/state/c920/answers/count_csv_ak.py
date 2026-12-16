"""Chain 920, Part AK, route 2: the headline figures of q681 to q700 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAK.json).

Written from questions_ak.md and the tables' shapes and parts (runs/c920/shapes_ak1.txt to shapes_ak5.txt, read after the questions
were committed) before route 1's code (runs/c920/body_ak.py) was written, as rounds Y19 to Y34 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- The first year held is named as such; a stock is not set beside a flow.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- Since round Y32: a count that leaves out rows without a year, a place or a cost says how many it leaves out.
- Since round Y33: a gap in dollars across years is also given as a ratio.
- Since round Y34: a rise in what a fleet does is set beside how much the fleet grew; a turn in a series that has turned before
  says how often.
Refused as asked, by name, where the table does not hold what the question asks: q685 (no refinery output of jet fuel is held, only
inputs and utilization), q686 (day-ahead awards held from 6 December 2025 only), q691 (day-ahead purchases held from 23 September 2026
only), q696 (wind and solar limits held from 28 September 2026 only); answered in part: q681 (no temperature by city), q693 (no
generation in the table, so CO2 in tons, not per unit of power), q695 (the table's comparison days, not the days before each alert).

Usage: python count_csv_ak.py [--only q681,q693,...]   Writes count_check_ak.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last full run's cache (runs/c920/count_ak_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_ak_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
CT, PT = ZoneInfo("America/Chicago"), ZoneInfo("America/Los_Angeles")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)


def local_date(s, tz):
    return utc(s).astimezone(tz).date()


def q681():
    # Each sub-region's highest hour of January and February 2026 (UTC months) over its mean hour of December 2025 (UTC month).
    # Only sub-regions holding at least 90% of the hours of both spans are compared; the others are counted.
    dec = collections.defaultdict(lambda: [0.0, 0]); name = {}
    for r in rows("eia930_subba_demand_hourly_2025"):
        if r["ts_utc"][:7] == "2025-12" and r["variable"] == "demand_mw":
            d = dec[r["entity"]]; d[0] += float(r["value"]); d[1] += 1
    win = collections.defaultdict(lambda: [-1e18, "", 0])
    for r in rows("eia930_subba_demand_hourly_2026"):
        if r["ts_utc"][:7] in ("2026-01", "2026-02") and r["variable"] == "demand_mw":
            w = win[r["entity"]]; v = float(r["value"]); w[2] += 1
            if v > w[0]:
                w[0] = v; w[1] = r["ts_utc"]
            name[r["entity"]] = r["node"]
    ok = [e for e in win if e in dec and dec[e][1] >= 0.9 * 744 and win[e][2] >= 0.9 * 1416]
    pct = {e: 100 * (win[e][0] / (dec[e][0] / dec[e][1]) - 1) for e in ok}
    top = sorted(pct, key=pct.get, reverse=True)
    put("q681", "subregions_compared", len(ok)); put("q681", "subregions_left_out", len(set(win) | set(dec)) - len(ok))
    for i, e in enumerate(top[:3]):
        put("q681", f"top{i + 1}_entity", e); put("q681", f"top{i + 1}_pct", pct[e])
        put("q681", f"top{i + 1}_peak_mw", win[e][0]); put("q681", f"top{i + 1}_peak_hour", win[e][1])
        put("q681", f"top{i + 1}_dec_mean_mw", dec[e][0] / dec[e][1])
    put("q681", "top1_name", name[top[0]])
    put("q681", "median_pct", statistics.median(pct.values()))


def q682_683():
    # q682: each grid's coldest hour (temperature_f, the grid's weighted five stations) of winter 2025-26 (UTC 2025-12-01 to
    # 2026-03-01) and of winter 2024-25 (2024-12-01 to 2025-03-01), and the hours held in each.
    lo = collections.defaultdict(lambda: [1e18, "", 0])
    for r in rows("noaa_grid_weather_hourly"):
        if r["variable"] != "temperature_f":
            continue
        ts = r["ts_utc"]
        w = "w2526" if "2025-12-01" <= ts < "2026-03-01" else "w2425" if "2024-12-01" <= ts < "2025-03-01" else None
        if w:
            x = lo[(r["entity"], w)]; v = float(r["value"]); x[2] += 1
            if v < x[0]:
                x[0] = v; x[1] = ts
    grids = sorted({e for e, w in lo})
    put("q682", "grids", ",".join(grids))
    for e in grids:
        g = e.split(":")[1]
        for w in ("w2526", "w2425"):
            if (e, w) in lo:
                put("q682", f"min_f_{g}_{w}", lo[(e, w)][0]); put("q682", f"min_hour_{g}_{w}", lo[(e, w)][1]); put("q682", f"hours_{g}_{w}", lo[(e, w)][2])
    coldest = min(grids, key=lambda e: lo[(e, "w2526")][0])
    put("q682", "coldest_grid_w2526", coldest)
    # q683: ERCOT's coldest hour of winter 2025-26 (above); its week: the seven Central days from three before its Central day to three
    # after. Each service's mean day-ahead capacity price over the week's hours against the other hours of 1 December 2025 to 28
    # February 2026 (Central days).
    ch = lo[("iso:ercot", "w2526")][1]; cd = local_date(ch, CT)
    wk = {cd + datetime.timedelta(days=i) for i in range(-3, 4)}
    put("q683", "coldest_hour", ch); put("q683", "coldest_f", lo[("iso:ercot", "w2526")][0]); put("q683", "week_first_day", str(min(wk)))
    s = collections.defaultdict(lambda: [0.0, 0])
    for r in rows("ercot_as_prices"):
        d = local_date(r["ts_utc"], CT)
        if datetime.date(2025, 12, 1) <= d <= datetime.date(2026, 2, 28):
            k = (r["entity"][6:], "week" if d in wk else "rest"); s[k][0] += float(r["value"]); s[k][1] += 1
    for sv in ("REGUP", "REGDN", "RRS", "NSPIN", "ECRS"):
        a, b = s[(sv, "week")], s[(sv, "rest")]
        put("q683", f"{sv}_week_mean", a[0] / a[1]); put("q683", f"{sv}_rest_mean", b[0] / b[1]); put("q683", f"{sv}_ratio", (a[0] / a[1]) / (b[0] / b[1]))
        put("q683", f"{sv}_week_hours", a[1])


def q684():
    # Canada's deliveries to the United States (statcan_trade:ca, deliveries_us) and its purchased receipts from it, MWh a month:
    # winter (December, January, February) against summer (June, July, August), the mean month of 2016 to 2025, and the newest
    # winter held (December 2025 to February 2026) against summer 2025.
    m = {}
    for r in rows("statcan_electricity_trade_monthly"):
        if r["entity"] == "statcan_trade:ca" and r["variable"] in ("deliveries_us", "receipts_us_purchased"):
            m[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    for v, ab in (("deliveries_us", "exp"), ("receipts_us_purchased", "imp")):
        wi = [m[(v, k)] for (vv, k) in m if vv == v and "2016-01" <= k <= "2025-12" and k[5:] in ("12", "01", "02")]
        su = [m[(v, k)] for (vv, k) in m if vv == v and "2016-01" <= k <= "2025-12" and k[5:] in ("06", "07", "08")]
        put("q684", f"{ab}_winter_months", len(wi)); put("q684", f"{ab}_summer_months", len(su))
        put("q684", f"{ab}_winter_mean", statistics.mean(wi)); put("q684", f"{ab}_summer_mean", statistics.mean(su))
        put("q684", f"{ab}_winter_over_summer", statistics.mean(wi) / statistics.mean(su))
        w26 = [m.get((v, k)) for k in ("2025-12", "2026-01", "2026-02")]; s25 = [m.get((v, k)) for k in ("2025-06", "2025-07", "2025-08")]
        if None not in w26 and None not in s25:
            put("q684", f"{ab}_winter2526", sum(w26)); put("q684", f"{ab}_summer2025", sum(s25))
    put("q684", "newest_month", max(k for (vv, k) in m))
    # Round Y35 (kept, Y20): each winter held whole (December of the year before, January, February), deliveries, purchased
    # receipts and the net, named by the year of its January.
    nets = {}
    for y in range(2000, 2027):
        ks = (f"{y - 1}-12", f"{y}-01", f"{y}-02")
        if all(("deliveries_us", k) in m and ("receipts_us_purchased", k) in m for k in ks):
            e = sum(m[("deliveries_us", k)] for k in ks); i = sum(m[("receipts_us_purchased", k)] for k in ks)
            put("q684", f"exp_w{y}", e); put("q684", f"imp_w{y}", i); put("q684", f"net_w{y}", e - i); nets[y] = e - i
    put("q684", "winters_held", len(nets)); put("q684", "first_winter", min(nets)); put("q684", "least_net_winter", min(nets, key=nets.get))


def q685():
    # Refused as asked: no output of jet fuel is held (the variables are inputs, capacity and utilization; utilization by PADD only,
    # no U.S. row). In part: the U.S. refiners' net input of crude oil (eia_refinery:WCRRIUS2, thousand barrels a day) in the weeks
    # ending 1 to 24 December 2025, against the same weeks of 2024.
    var = set(); u = collections.defaultdict(list); nm = ""
    for r in rows("eia_refinery_weekly"):
        var.add(r["variable"])
        if r["entity"] == "eia_refinery:WCRRIUS2":
            nm = r["node"]
            if "12-01" <= r["ts_utc"][5:10] <= "12-24":
                u[r["ts_utc"][:4]].append(float(r["value"]))
    put("q685", "variables_held", ",".join(sorted(var))); put("q685", "us_series", nm)
    for y in ("2024", "2025"):
        put("q685", f"crude_in_dec_{y}", statistics.mean(u[y])); put("q685", f"weeks_dec_{y}", len(u[y]))
    put("q685", "pct", 100 * (statistics.mean(u["2025"]) / statistics.mean(u["2024"]) - 1))


def q686():
    # Refused as asked (2025 against 2026: the awards are held from 6 December 2025 to 2 September 2026). In part: the energy
    # Texas's storage resources sold (positive day-ahead energy awards, MWh) and bought (negative), by Central month held.
    s = collections.Counter(); b = collections.Counter(); days = collections.defaultdict(set)
    for r in rows("ercot_dam_esr_awards"):
        a = r["x_energy_award_mw"]
        d = local_date(r["ts_utc"], CT); m = f"{d.year}-{d.month:02d}"; days[m].add(d)
        if a:
            x = float(a)
            if x > 0:
                s[m] += x
            elif x < 0:
                b[m] -= x
    for m in sorted(days):
        put("q686", f"sold_mwh_{m}", s[m]); put("q686", f"bought_mwh_{m}", b[m]); put("q686", f"days_{m}", len(days[m]))
    whole = [m for m in days if "2026-01" <= m <= "2026-08"]
    put("q686", "top_sold_month", max(whole, key=lambda m: s[m])); put("q686", "sold_mwh_jan_aug_2026", sum(s[m] for m in whole))


def q687():
    # The share of the energy Texas's storage offered a day ahead (energy_offer_mwh) at or under each price step: winter (December
    # 2025 from the 6th, January and February 2026) against summer (June, July and August 2026).
    m = collections.defaultdict(dict)
    for r in rows("ercot_storage_dam_offers_monthly"):
        m[r["ts_utc"][:7]][r["variable"]] = float(r["value"])
    for sea, ms in (("winter", ("2025-12", "2026-01", "2026-02")), ("summer", ("2026-06", "2026-07", "2026-08"))):
        tot = sum(m[k]["energy_offer_mwh"] for k in ms)
        put("q687", f"offer_mwh_{sea}", tot); put("q687", f"sold_mwh_{sea}", sum(m[k]["energy_sold_mwh"] for k in ms))
        for st in ("le_0", "le_25", "le_50", "le_100", "le_250", "le_1000"):
            put("q687", f"share_{st}_{sea}", sum(m[k][f"energy_offer_mwh_{st}"] for k in ms) / tot)
        put("q687", f"days_{sea}", sum(m[k]["days_held"] for k in ms))


def q688():
    # A 2-hour battery at ERCOT's hub average on the day-ahead schedule (dayahead_2h, per MW): each Central month of 2026, its
    # total and its parts; and the same with perfect foresight (foresight_2h).
    m = collections.defaultdict(dict)
    for r in rows("battery_stack_monthly"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["ts_utc"][:4] == "2026":
            m[r["ts_utc"][:7]][r["variable"]] = float(r["value"])
    ms = sorted(m)
    for st in ("dayahead", "foresight"):
        tot = {k: m[k][f"{st}_2h_revenue_total_usd_per_mw"] for k in ms}
        top = max(tot, key=tot.get)
        put("q688", f"{st}_top_month", top); put("q688", f"{st}_top_usd_per_mw", tot[top]); put("q688", f"{st}_year_usd_per_mw", sum(tot.values()))
        for part in ("energy", "ancillary", "regup", "regdn", "rrs", "ecrs", "nspin", "nonspin"):
            k = f"{st}_2h_revenue_{part}_usd_per_mw"
            if k in m[top]:
                put("q688", f"{st}_top_{part}", m[top][k])
    put("q688", "months_2026", len(ms)); put("q688", "last_month", ms[-1]); put("q688", "last_month_days_held", m[ms[-1]]["dayahead_2h_days_held"])
    # Round Y35 (kept, Y21): January to October of each year held, day-ahead schedule, total, and the months held.
    jo = collections.defaultdict(list)
    for r in rows("battery_stack_monthly"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["variable"] == "dayahead_2h_revenue_total_usd_per_mw" and "01" <= r["ts_utc"][5:7] <= "10":
            jo[r["ts_utc"][:4]].append(float(r["value"]))
    for y in sorted(jo):
        put("q688", f"dayahead_janoct_{y}", sum(jo[y])); put("q688", f"dayahead_janoct_months_{y}", len(jo[y]))
    whole = {y: sum(v) for y, v in jo.items() if len(v) == 10}
    put("q688", "janoct_years", len(whole)); put("q688", "janoct_least_year", min(whole, key=whole.get)); put("q688", "janoct_most_year", max(whole, key=whole.get))


def q689():
    # Hours bound in 2026 (Pacific or Central months of 2026 held) by constraint and contingency (the table's entity), and by
    # constraint alone (the sum over its contingencies, so an hour can count twice), each market.
    e = collections.Counter(); c = collections.Counter(); months = collections.defaultdict(set)
    for r in rows("constraints_binding_monthly"):
        if r["variable"] == "hours_bound" and r["ts_utc"][:4] == "2026":
            e[(r["market"], r["entity"])] += float(r["value"]); c[(r["market"], r["x_constraint"])] += float(r["value"])
            months[r["market"]].add(r["ts_utc"][:7])
    for mk in sorted(months):
        te = max((k for k in e if k[0] == mk), key=e.get); tc = max((k for k in c if k[0] == mk), key=c.get)
        put("q689", f"{mk}_top_pair", te[1]); put("q689", f"{mk}_top_pair_hours", e[te])
        put("q689", f"{mk}_top_constraint", tc[1]); put("q689", f"{mk}_top_constraint_hours", c[tc])
        put("q689", f"{mk}_months", len(months[mk])); put("q689", f"{mk}_last_month", max(months[mk]))


def q690():
    # Each storage settlement point's mean real-time price against the hub average's over the same intervals (mean_node, mean_hub).
    v = collections.defaultdict(dict)
    for r in rows("ercot_storage_node_basis"):
        v[r["entity"]][r["variable"]] = float(r["value"])
    d = {e: x["mean_node"] - x["mean_hub"] for e, x in v.items() if "mean_node" in x and "mean_hub" in x}
    put("q690", "points", len(d)); put("q690", "below_hub", sum(1 for x in d.values() if x < 0)); put("q690", "above_hub", sum(1 for x in d.values() if x > 0))
    put("q690", "median_diff", statistics.median(d.values())); put("q690", "mean_diff", statistics.mean(d.values()))
    put("q690", "min_diff", min(d.values())); put("q690", "max_diff", max(d.values()))


def q691():
    # Refused as asked (held from 23 September 2026). In part: the mean Central day of October and of November 2026, whole days.
    d = collections.defaultdict(lambda: [0.0, 0]); first = "~"
    for r in rows("ercot_dam_cleared_energy"):
        first = min(first, r["ts_utc"])
        k = local_date(r["ts_utc"], CT); d[k][0] += float(r["value"]); d[k][1] += 1
    put("q691", "first_hour", first)
    for mo in (10, 11):
        ds = [v[0] for k, v in d.items() if k.year == 2026 and k.month == mo and v[1] == 24]
        put("q691", f"days_2026_{mo}", len(ds)); put("q691", f"mean_day_mwh_2026_{mo}", statistics.mean(ds))


def q692():
    # SPP's own region (spp:SPP; SWPW, in the files from 1 April 2026, apart): MW-hours of each reserve cleared a day ahead, Central
    # days 1 January to 4 October, 2025 against 2026.
    s = collections.Counter()
    for r in rows("spp_as_quantities"):
        if r["entity"] != "spp:SPP":
            continue
        d = local_date(r["ts_utc"], CT)
        if (d.month, d.day) <= (10, 4) and d.year in (2025, 2026):
            s[(r["variable"][16:], d.year)] += float(r["value"])
    ps = sorted({p for p, y in s})
    put("q692", "products", ",".join(ps))
    for p in ps:
        put("q692", f"{p}_2025", s[(p, 2025)]); put("q692", f"{p}_2026", s[(p, 2026)])
    t5 = sum(s[(p, 2025)] for p in ps); t6 = sum(s[(p, 2026)] for p in ps)
    put("q692", "total_2025", t5); put("q692", "total_2026", t6); put("q692", "total_pct", 100 * (t6 / t5 - 1))


def q693():
    # In part (the table holds CO2, not power): CO2 generated (tCO2) by each of EIA's 13 regions (ba r_<region>) and 17 authorities,
    # 2026 against 2025 over the calendar days both years hold for that area (a day is written only with all 24 hours), from
    # 1 January to the newest day of 2026; an area is compared only when it holds at least 95% of those days in both years.
    d = collections.Counter(); reg = {}; last = ""
    for r in rows("eia930_more_emissions"):
        if r["variable"] != "co2_emissions_generated":
            continue
        y = r["ts_utc"][:4]
        if y in ("2025", "2026"):
            d[(r["entity"], y, r["ts_utc"][5:10])] += float(r["value"]); reg[r["entity"]] = r["ba"].startswith("r_")
            if y == "2026":
                last = max(last, r["ts_utc"][5:10])
    put("q693", "last_day_2026", "2026-" + last)
    n = (datetime.date(2026, int(last[:2]), int(last[3:])) - datetime.date(2026, 1, 1)).days + 1
    want = {(datetime.date(2026, 1, 1) + datetime.timedelta(days=i)).strftime("%m-%d") for i in range(n)}
    put("q693", "days_in_span", n)
    pct = {}
    for e in sorted(reg):
        both = {md for (e2, y, md) in d if e2 == e and y == "2026" and md in want} & {md for (e2, y, md) in d if e2 == e and y == "2025"}
        if len(both) >= 0.95 * n:
            t5 = sum(d[(e, "2025", md)] for md in both); t6 = sum(d[(e, "2026", md)] for md in both)
            pct[e] = 100 * (t6 / t5 - 1)
            put("q693", f"pct_{e}", pct[e]); put("q693", f"t_{e}_2026", t6); put("q693", f"t_{e}_2025", t5); put("q693", f"days_{e}", len(both))
    put("q693", "areas", len(reg)); put("q693", "areas_compared", len(pct)); put("q693", "regions", ",".join(sorted(e for e in reg if reg[e])))
    rg = [e for e in pct if reg[e]]
    put("q693", "top_cut_region", min(rg, key=pct.get)); put("q693", "top_rise_region", max(rg, key=pct.get))
    put("q693", "top_cut_any", min(pct, key=pct.get)); put("q693", "top_rise_any", max(pct, key=pct.get))
    put("q693", "regions_down", sum(1 for e in rg if pct[e] < 0)); put("q693", "regions_n", len(rg))


def q694():
    # EIA-923's annual net generation by balancing authority (eia923:none, plants with no code, apart): the most in 2025, and the
    # most growth from 2024, in MWh and (authorities of at least 10 TWh in 2024) in percent.
    g = {}
    for r in rows("eia_annual_generation_ba"):
        if r["variable"] == "net_generation_mwh":
            g[(r["entity"], r["ts_utc"][:4])] = float(r["value"])
    e25 = {e: v for (e, y), v in g.items() if y == "2025" and e != "eia923:none"}
    top = max(e25, key=e25.get); put("q694", "top_2025", top); put("q694", "top_2025_mwh", e25[top]); put("q694", "authorities_2025", len(e25))
    gr = {e: e25[e] - g[(e, "2024")] for e in e25 if (e, "2024") in g}
    tg = max(gr, key=gr.get); put("q694", "top_growth_mwh", tg); put("q694", "top_growth_mwh_value", gr[tg])
    gp = {e: 100 * (e25[e] / g[(e, "2024")] - 1) for e in gr if g[(e, "2024")] >= 1e7}
    tp = max(gp, key=gp.get); put("q694", "top_growth_pct", tp); put("q694", "top_growth_pct_value", gp[tp])
    put("q694", "none_2025_mwh", g.get(("eia923:none", "2025"), 0.0)); put("q694", "us_2025_mwh", sum(v for (e, y), v in g.items() if y == "2025"))


def q695():
    # In part: CAISO's day-ahead price at SP15 on the notice days the table holds (any notice in caiso_grid_emergencies that Pacific
    # day) against the table's other days (the Flex Alert scorecard's comparison days): the mean of each day's mean.
    nd = {r["event_date"] for r in rows("caiso_grid_emergencies")}
    d = collections.defaultdict(list)
    for r in rows("caiso_dam_alert_day_hub_prices"):
        if r["entity"] == "caiso:TH_SP15_GEN-APND":
            d[str(local_date(r["ts_utc"], PT))].append(float(r["value"]))
    dm = {k: statistics.mean(v) for k, v in d.items() if len(v) >= 23}
    a = [v for k, v in dm.items() if k in nd]; o = [v for k, v in dm.items() if k not in nd]
    put("q695", "alert_days", len(a)); put("q695", "other_days", len(o)); put("q695", "days_short", len(d) - len(dm))
    put("q695", "alert_mean", statistics.mean(a)); put("q695", "other_mean", statistics.mean(o)); put("q695", "ratio", statistics.mean(a) / statistics.mean(o))
    put("q695", "first_day", min(d)); put("q695", "last_day", max(d))


def q696():
    # Refused as asked (held from 28 September 2026). In part: the hour of least wind and solar High Sustained Limit together
    # (ercot:system), of the hours holding both.
    w = {}; s = {}
    for r in rows("ercot_wind_solar_hsl_hourly"):
        if r["entity"] == "ercot:system":
            if r["variable"] == "wind_hsl_mw":
                w[r["ts_utc"]] = float(r["value"])
            elif r["variable"] == "solar_hsl_mw":
                s[r["ts_utc"]] = float(r["value"])
    both = {k: w[k] + s[k] for k in w if k in s}
    lo = min(both, key=both.get)
    put("q696", "hours_both", len(both)); put("q696", "first_hour", min(both)); put("q696", "last_hour", max(both))
    put("q696", "min_hour", lo); put("q696", "min_mw", both[lo]); put("q696", "min_wind_mw", w[lo]); put("q696", "min_solar_mw", s[lo])
    put("q696", "mean_mw", statistics.mean(both.values()))


def q697():
    # The CER's province-to-state exports of 2025 (P1Y rows), summed by province; Canada's monthly exports to the U.S. of 2025 beside.
    p = collections.Counter(); ca = 0.0; cam = 0
    for r in rows("cer_electricity_trade"):
        if r["ts_utc"][:4] == "2025" and r["variable"] == "exports":
            parts = r["entity"].split(":")
            if len(parts) == 3:
                p[parts[1]] += float(r["value"])
            elif r["entity"] == "cer_trade:CA":
                ca += float(r["value"]); cam += 1
    top = max(p, key=p.get)
    put("q697", "top_province", top); put("q697", "top_mwh", p[top]); put("q697", "provinces_sum_mwh", sum(p.values()))
    put("q697", "top_share", p[top] / sum(p.values())); put("q697", "canada_monthly_2025_mwh", ca); put("q697", "canada_months_2025", cam)
    for k in sorted(p):
        put("q697", f"mwh_{k}", p[k])


def q698():
    # ANEEL's plants in operation whose date of entry into operation falls in 2026 (the list of 1 October 2026), and in 2025;
    # solar (UFV) among them; plants in operation with no date counted.
    n = collections.Counter(); mw = collections.Counter(); und = 0
    for r in rows("aneel_siga_plants"):
        if r["status"] != "operating":
            continue
        if not r["status_date"]:
            und += 1
            continue
        y = r["status_date"][:4]
        if y in ("2025", "2026"):
            sol = r["x_generation_type"] == "UFV"
            n[(y, "all")] += 1; mw[(y, "all")] += float(r["capacity_mw"] or 0)
            if sol:
                n[(y, "solar")] += 1; mw[(y, "solar")] += float(r["capacity_mw"] or 0)
    for y in ("2025", "2026"):
        for k in ("all", "solar"):
            put("q698", f"n_{k}_{y}", n[(y, k)]); put("q698", f"mw_{k}_{y}", mw[(y, k)])
    put("q698", "operating_undated", und)


def q699():
    # DESNZ ET 5.1: net imports (electricity supplied), the newest quarter held against the same quarter a year earlier; the
    # total supplied by all generating companies beside it.
    v = {}; prov = {}
    for r in rows("desnz_uk_electricity_quarterly"):
        # all generating companies only: DESNZ repeats net imports under the major power producers
        if r["variable"] == "supplied" and r["x_generator_type"] == "All generating companies" and r["x_fuel"] in ("Net imports", "Total all generating companies"):
            v[(r["x_fuel"], r["ts_utc"][:7])] = float(r["value"]); prov[r["ts_utc"][:7]] = r["x_provisional"]
    q = max(k for f, k in v if f == "Net imports"); q0 = f"{int(q[:4]) - 1}{q[4:]}"
    put("q699", "quarter", q); put("q699", "net_imports", v[("Net imports", q)]); put("q699", "net_imports_year_before", v[("Net imports", q0)])
    put("q699", "pct", 100 * (v[("Net imports", q)] / v[("Net imports", q0)] - 1)); put("q699", "provisional", prov[q])
    put("q699", "total_supplied", v[("Total all generating companies", q)])


def q700():
    # STATEC: Luxembourg's solar power stations (ssl03), net maximum power and number, 2024 (the newest year) against 2014.
    v = {}
    for r in rows("statec_lu_power_capacity_annual"):
        v[(r["entity"], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2014", "2024"):
        put("q700", f"solar_mw_{y}", v[("statec_cap:lu:ssl03", "net_maximum_power", y)]); put("q700", f"solar_stations_{y}", v[("statec_cap:lu:ssl03", "power_stations", y)])
    put("q700", "total_mw_2024", v[("statec_cap:lu:l01", "net_maximum_power", "2024")])
    put("q700", "newest_year", max(y for (e, x, y) in v))


ALL = {"q681": q681, "q682": q682_683, "q684": q684, "q685": q685, "q686": q686, "q687": q687, "q688": q688, "q689": q689,
       "q690": q690, "q691": q691, "q692": q692, "q693": q693, "q694": q694, "q695": q695, "q696": q696, "q697": q697, "q698": q698,
       "q699": q699, "q700": q700}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    for q in only:
        if q == "q683":
            q = "q682"
        for k in ([q, "q683"] if q == "q682" else [q]):
            R2.pop(k, None)
        ALL[q]()
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAK.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, str):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, str) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_ak.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
