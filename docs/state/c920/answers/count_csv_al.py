"""Chain 920, Part AL, route 2: the headline figures of q701 to q720 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAL.json).

Written from questions_al.md and the tables' shapes and parts (runs/c920/shapes_al1.txt and shapes_al2.txt, read after the
questions were committed) before route 1's code (runs/c920/body_al.py) was written, as rounds Y19 to Y35 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- Since round Y32: a count that leaves out rows without a year, a place or a cost says how many it leaves out.
- Since round Y33: a gap in dollars across years is also given as a ratio.
- Since round Y34: a rise in what a fleet does is set beside how much the fleet grew.
- Since Part AK's landing row: no answer row whose figures equal a held table's.
Refused as asked, by name, where the table does not hold what the question asks:
- q701: the storm of Christmas 2022 is not among the table's events (Uri 2021 and the eastern heat of 2025 only);
- q702: the table holds the central plains' two hubs from 1 July 2018, not the Northeast's hubs or January 2018;
- q704: the generation by fuel is held from 26 August 2026 only, not last winter;
- q706: the airport stations are held in storm and heat windows to 27 August 2025, not New Year's Day 2026;
- q707: the node prices are held from 28 September 2026 only;
- q708: the table's Texas stress days are those of 2021 to 2023; none is in 2026;
- q711: the node premiums are held for October and November 2026 only, no winter month;
- q717: the table holds Texas's delivery companies only, not other states;
- q719: the file gives Eurostat's index without its method, so no direction (fewest or most sources) is read into it.
Answered in part: q715 and q716 (only La Guardia and Logan airports are held for 2025 beside the newest weather), q718 (no state
is held for the pipelines, only each line's midpoint), q720 (the table's unallocated electricity; losses are not split from it).

Usage: python count_csv_al.py [--only q703,q705,...]   Writes count_check_al.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last full run's cache (runs/c920/count_al_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_al_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
CT, ET = ZoneInfo("America/Chicago"), ZoneInfo("America/New_York")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)


def local_date(s, tz):
    return utc(s).astimezone(tz).date().isoformat()


def span(table, key=None):
    lo = hi = None; n = collections.Counter()
    for r in rows(table):
        t = r["ts_utc"]
        if key: n[r[key]] += 1
        if lo is None or t < lo: lo = t
        if hi is None or t > hi: hi = t
    return lo, hi, n


def q701():
    lo, hi, n = span("eia930_event_hourly_interchange", "event")
    put("q701", "events_held", ",".join(sorted(n))); put("q701", "first_ts", lo); put("q701", "last_ts", hi)


def q702():
    lo, hi, n = span("iso_hub_prices_history_2018", "entity")
    put("q702", "entities_held", ",".join(sorted(n))); put("q702", "first_ts", lo)


def tex_weights():
    w = collections.defaultdict(float)
    for r in rows("noaa_region_stations"):
        if r["x_region"] == "TEX" and r["variable"] == "station_weight":
            w[r["node"]] += float(r["value"])
    return w


def region_days(years, w, keep):
    """Each Central day's weighted mean temperature over the Texas stations holding all 24 of its hours (weights renormalized);
    keep(day) chooses the days. Returns {day: (mean, stations)} and {day: lowest station hour}."""
    h = collections.defaultdict(list)
    for y in years:
        for r in rows(f"noaa_region_station_hourly_{y}"):
            st = r["entity"][5:]
            if st not in w or r["variable"] != "temperature_f": continue
            d = local_date(r["ts_utc"], CT)
            if keep(d): h[(d, st)].append(float(r["value"]))
    day = collections.defaultdict(lambda: [0.0, 0.0, 0]); low = {}
    for (d, st), v in h.items():
        low[d] = min(low.get(d, 1e9), min(v))
        if len(v) == 24:
            a = day[d]; a[0] += w[st] * sum(v) / 24; a[1] += w[st]; a[2] += 1
    return {d: (a[0] / a[1], a[2]) for d, a in day.items()}, low


def q703():
    w = tex_weights(); put("q703", "tex_stations", len(w))
    days, low = region_days(range(2018, 2026), w, lambda d: d[5:] == "12-25")
    for d, (m, n) in days.items():
        y = d[:4]; put("q703", f"xmas_mean_f_{y}", m); put("q703", f"xmas_stations_{y}", n); put("q703", f"xmas_low_f_{y}", low[d])
    c = min(days, key=lambda d: days[d][0]); x = max(days, key=lambda d: days[d][0])
    put("q703", "years_held", len(days)); put("q703", "coldest_year", c[:4]); put("q703", "warmest_year", x[:4])


def q704():
    lo, hi, _ = span("eia930_all_generation"); put("q704", "first_ts", lo); put("q704", "last_ts", hi)


def q705():
    # Each balancing area's net interchange (sum of its own rows, positive out of it), Eastern days of December 2025.
    net = collections.defaultdict(float); hours = collections.Counter()
    for r in rows("eia930_ba_interchange_hourly_2025"):
        if r["variable"] != "interchange_mw" or r["ts_utc"] < "2025-12-01" : continue
        d = local_date(r["ts_utc"], ET)
        if not ("2025-12-01" <= d <= "2025-12-25"): continue
        ba = r["entity"].split(":")[1].split("-")[0]
        net[(ba, d)] += float(r["value"]); hours[(ba, d)] += 1
    bas = sorted({b for b, _ in net})
    ordd = [f"2025-12-{k:02d}" for k in range(1, 20)]
    x = {b: net[(b, "2025-12-25")] for b in bas}
    o = {b: sum(net[(b, d)] for d in ordd) / len(ordd) for b in bas}
    put("q705", "bas", len(bas))
    top = sorted(bas, key=lambda b: -x[b])[:3]; bot = min(bas, key=lambda b: x[b])
    put("q705", "top_exporter", top[0]); put("q705", "second_exporter", top[1]); put("q705", "top_importer", bot)
    for b in top + [bot]:
        put("q705", f"xmas_net_mwh_{b}", x[b]); put("q705", f"ordinary_net_mwh_{b}", o[b])


def q706():
    lo, hi, n = span("noaa_isd_hourly", "entity")
    put("q706", "stations_held", len(n)); put("q706", "last_ts", hi)


def q707():
    lo, hi, _ = span("ercot_rtm_node_prices"); put("q707", "first_ts", lo)


def q708():
    ev = set(); ercot_last = ""; el = {}
    for r in rows("battery_stack_stress_daily"):
        if r["entity"] != "ercot:HB_HUBAVG": continue
        ev.add(r["event"]); ercot_last = max(ercot_last, r["ts_utc"])
        if r["event"] == "elliott_2022" and r["variable"] == "dayahead_2h_revenue_total_usd_per_mw":
            el[r["ts_utc"][:10]] = float(r["value"])
        if r["event"] == "elliott_2022" and r["ts_utc"][:10] == "2022-12-24" and r["variable"] in ("dayahead_2h_revenue_ancillary_usd_per_mw", "dayahead_2h_revenue_energy_usd_per_mw"):
            put("q708", "elliott_top_" + r["variable"].split("_")[3] + "_usd_per_mw", float(r["value"]))   # round Y36: the top day's reserves and energy
    put("q708", "ercot_events", ",".join(sorted(ev))); put("q708", "ercot_last_day", ercot_last[:10])
    d = max(el, key=el.get); put("q708", "elliott_top_day", d); put("q708", "elliott_top_usd_per_mw", el[d])
    put("q708", "elliott_days", len(el)); put("q708", "elliott_sum_usd_per_mw", sum(el.values()))


def q709():
    w = tex_weights()
    days, _ = region_days([2025, 2026], w, lambda d: "2025-12-01" <= d <= "2026-02-28")
    cold = min(days, key=lambda d: days[d][0])
    put("q709", "coldest_day", cold); put("q709", "coldest_day_mean_f", days[cold][0]); put("q709", "winter_days_with_temp", len(days))
    v = collections.defaultdict(dict)
    for r in rows("ercot_storage_dam_offers_daily"):
        d = r["ts_utc"][:10]
        if d <= "2026-02-28" and r["variable"] in ("energy_offer_mwh", "as_offer_mwh", "resources"):
            v[r["variable"]][d] = float(r["value"])
    for k in ("energy_offer_mwh", "as_offer_mwh", "resources"):
        put("q709", f"{k}_coldest", v[k][cold]); put("q709", f"{k}_median_winter", statistics.median(v[k].values()))
    put("q709", "offer_days_held_winter", len(v["energy_offer_mwh"])); put("q709", "first_offer_day", min(v["energy_offer_mwh"]))


def q710():
    rt = {}
    for r in rows("ercot_storage_rt_offers_monthly"):
        if r["ts_utc"][:7] == "2026-02" and r["variable"].endswith("_share_pct"):
            rt[r["variable"]] = float(r["value"])
    dam = collections.defaultdict(float); n = set()
    for r in rows("ercot_storage_dam_offers_daily"):
        if r["ts_utc"][:7] == "2026-02" and r["variable"].startswith("energy_offer_mwh") and r["variable"] != "energy_offer_mwh_at_clearing":
            dam[r["variable"]] += float(r["value"]); n.add(r["ts_utc"][:10])
    put("q710", "dam_days_feb", len(n))
    for p in (0, 25, 50, 100, 250, 1000):
        put("q710", f"rt_share_le_{p}_feb", rt[f"offered_sell_le_{p}_share_pct"])
        put("q710", f"dam_share_le_{p}_feb", 100 * dam[f"energy_offer_mwh_le_{p}"] / dam["energy_offer_mwh"])


def q711():
    m = collections.Counter(); nov = {}
    for r in rows("ercot_peak_premium_node_monthly"):
        m[r["ts_utc"][:7]] += 1
        if r["ts_utc"][:7] == "2026-11" and r["variable"] == "peak_minus_midday_median":
            nov[r["entity"]] = float(r["value"])
    put("q711", "months_held", ",".join(sorted(m)))
    t = max(nov, key=nov.get); put("q711", "nov_top_node", t); put("q711", "nov_top_usd", nov[t]); put("q711", "nov_nodes", len(nov))
    put("q711", "nov_median_node_usd", statistics.median(nov.values()))


def q712():
    # Day-ahead congestion against the price, UTC months December 2025 and July 2025, each hub and trading hub (not the DLAPs).
    a = collections.defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    for r in rows("price_congestion_hourly"):
        m = r["ts_utc"][:7]
        if m not in ("2025-07", "2025-12") or "DLAP" in r["entity"]: continue
        if r["variable"] in ("congestion_dam", "lmp_dam"):
            x = a[(r["entity"], m)]
            v = float(r["value"])
            if r["variable"] == "congestion_dam": x[0] += v; x[1] += abs(v); x[3] += 1
            else: x[2] += v
    for (e, m), x in a.items():
        k = e.split(":")[1] + "_" + m.replace("-", "")
        put("q712", f"hours_{k}", x[3]); put("q712", f"mean_cong_{k}", x[0] / x[3]); put("q712", f"mean_abs_cong_{k}", x[1] / x[3])
        put("q712", f"mean_lmp_{k}", x[2] / x[3]); put("q712", f"abs_cong_pct_of_lmp_{k}", 100 * x[1] / x[2])


def q713():
    days = collections.defaultdict(set)
    for r in rows("caiso_grid_emergencies"):
        d = r["event_date"]; m = int(d[5:7])
        s = "winter" if m in (12, 1, 2) else "summer" if m in (6, 7, 8, 9) else "other"
        days[(s, "all")].add(d)
        if r["event_type"] not in ("rmo", "transmission_emergency"):
            days[(s, "system")].add(d)
    for (s, k), v in days.items():
        put("q713", f"days_{s}_{k}", len(v))
    put("q713", "last_winter_system_day", max(days[("winter", "system")]))
    put("q713", "winter_system_days_since_2010", sum(1 for d in days[("winter", "system")] if d >= "2010"))
    put("q713", "summer_system_days_since_2010", sum(1 for d in days[("summer", "system")] if d >= "2010"))


def q714():
    mw = collections.defaultdict(float); newest = ""
    rs = [r for r in rows("generator_pipeline_by_grid") if r["variable"] == "planned_mw" and r["entity"].count(":") == 5]
    newest = max(r["ts_utc"] for r in rs)
    st = set()
    for r in rs:
        if r["ts_utc"] == newest:
            mw[(r["x_ba"], r["x_energy_source"])] += float(r["value"]); st.add(r["x_status"])
    put("q714", "newest", newest[:10]); put("q714", "statuses", ",".join(sorted(st)))
    bas = {b for b, _ in mw}
    bat = {b: mw.get((b, "MWH"), 0.0) for b in bas}; gas = {b: mw.get((b, "NG"), 0.0) for b in bas}
    t = max(bas, key=lambda b: bat[b]); put("q714", "top_battery_ba", t)
    put("q714", "top_battery_mw", bat[t]); put("q714", "top_battery_ba_gas_mw", gas[t])
    put("q714", "us_battery_mw", sum(bat.values())); put("q714", "us_gas_mw", sum(gas.values()))
    put("q714", "bas_battery_over_gas", sum(1 for b in bas if bat[b] > gas[b])); put("q714", "bas", len(bas))
    g = max(bas, key=lambda b: gas[b]); put("q714", "top_gas_ba", g); put("q714", "top_gas_mw", gas[g]); put("q714", "top_gas_ba_battery_mw", bat[g])
    # Round Y36: the country's planned MW of batteries and gas by EIA-860M status (L, P, T, TS, U, V)
    by = collections.defaultdict(float)
    for r in rs:
        if r["ts_utc"] == newest and r["x_energy_source"] in ("MWH", "NG"):
            by[(r["x_energy_source"], r["x_status"])] += float(r["value"])
    for (e_, st_), v_ in by.items():
        put("q714", f"us_{'battery' if e_ == 'MWH' else 'gas'}_mw_{st_}", v_)


AIR = {"nws:KLGA": "725030-14732", "nws:KBOS": "725090-14739"}


def station_2025(dates):
    """Each 2025 Eastern day's mean temperature at La Guardia and Logan (24 hours held), for the days asked."""
    h = collections.defaultdict(list)
    for y in (2025, 2026):
        for r in rows(f"noaa_region_station_hourly_{y}"):
            st = r["entity"][5:]
            if st not in AIR.values(): continue
            d = local_date(r["ts_utc"], ET)
            if d in dates: h[(st, d)].append(float(r["value"]))
    return {k: sum(v) / len(v) for k, v in h.items() if len(v) == 24}


def q715():
    rs = [r for r in rows("weather_forecast_hourly") if r["variable"] == "temperature_f"]
    newest = max(r["retrieved_at"] for r in rs)
    put("q715", "newest_retrieved", newest)
    # Each airport's own newest retrieval (the seven are fetched seconds apart; the table keeps each hour's latest forecast).
    own = {e: max(r["retrieved_at"] for r in rs if r["entity"] == e) for e in AIR}
    h = collections.defaultdict(list)
    for r in rs:
        if r["entity"] in AIR and r["retrieved_at"] == own[r["entity"]]:
            h[(r["entity"], local_date(r["ts_utc"], ET))].append(float(r["value"]))
    full = sorted({d for (e, d), v in h.items() if len(v) == 24 and all(len(h.get((x, d), [])) == 24 for x in AIR)})
    put("q715", "days", ",".join(full))
    old = station_2025({"2025" + d[4:] for d in full})
    for e, st in AIR.items():
        f = [sum(h[(e, d)]) / 24 for d in full]; o = [old[(st, "2025" + d[4:])] for d in full]
        put("q715", f"fc_mean_f_{e[4:]}", sum(f) / len(f)); put("q715", f"obs2025_mean_f_{e[4:]}", sum(o) / len(o))


def q716():
    h = collections.defaultdict(list)
    for r in rows("weather_obs_hourly"):
        if r["variable"] != "temperature_f" or r["value"] == "": continue
        d = local_date(r["ts_utc"], ET)
        if "2026-12-01" <= d <= "2026-12-13": h[r["entity"]].append(float(r["value"]))
    for e, v in h.items():
        put("q716", f"mean_2026_{e[4:]}", sum(v) / len(v)); put("q716", f"obs_2026_{e[4:]}", len(v))
    days = {f"2025-12-{k:02d}" for k in range(1, 14)}
    old = station_2025(days)
    for e, st in AIR.items():
        v = [old[(st, d)] for d in sorted(days) if (st, d) in old]
        put("q716", f"mean_2025_{e[4:]}", sum(v) / len(v)); put("q716", f"days_2025_{e[4:]}", len(v))


def q717():
    v = collections.defaultdict(dict); ys = set()
    for r in rows("eia861_delivery_only"):
        ys.add(r["ts_utc"][:4]); v[r["ts_utc"][:4]][(r["entity"], r["variable"])] = float(r["value"])
    y = max(ys); put("q717", "newest_year", y)
    put("q717", "states", ",".join(sorted({r["x_state"] for r in rows("eia861_delivery_only")})))
    put("q717", "companies_newest", len({e for e, _ in v[y]}))
    put("q717", "residential_customers_newest", sum(x for (e, k), x in v[y].items() if k == "residential_customers"))
    put("q717", "total_customers_newest", sum(x for (e, k), x in v[y].items() if k == "total_customers"))


def q718():
    km = {}
    for r in rows("eia_hgl_pipelines"):
        km[r["entity_id"]] = (float(r["x_length_km"]), r["name"])
    put("q718", "lines", len(km)); put("q718", "total_km", sum(k for k, _ in km.values()))
    put("q718", "total_miles", sum(k for k, _ in km.values()) / 1.609344)
    t = max(km.values()); put("q718", "longest_name", t[1]); put("q718", "longest_km", t[0])


def q719():
    v = {r["geo"]: float(r["value"]) for r in rows("eurostat_supply_diversity_annual") if r["ts_utc"][:4] == "2024"}
    s = sorted(v, key=v.get)
    put("q719", "areas_2024", len(v)); put("q719", "lowest", s[0]); put("q719", "lowest_index", v[s[0]])
    put("q719", "highest", s[-1]); put("q719", "highest_index", v[s[-1]])


def q720():
    v = collections.defaultdict(dict)
    for r in rows("statcan_power_disposition_annual"):
        if r["entity"] == "statcan_pd:ca": v[r["ts_utc"][:4]][r["variable"]] = float(r["value"])
    for y in ("2015", "2025"):
        a = v[y]["total_electricity_available_for_use_within_specific_geographic_border"]; u = v[y]["unallocated_electricity"]
        put("q720", f"available_mwh_{y}", a); put("q720", f"unallocated_mwh_{y}", u); put("q720", f"unallocated_pct_{y}", 100 * u / a)
        put("q720", f"identity_gap_mwh_{y}", a - v[y]["total_sales_of_electricity_to_ultimate_customers"] - v[y]["electricity_used_by_producers"] - u)


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(701, 721)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    for q in only:
        R2.pop(q, None)
        ALL[q]()
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAL.json")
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
    open(os.path.join(HERE, "count_check_al.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
