#!/usr/bin/env python3
"""Chain 1003, first read of /demos: every figure of the three films, worked out again. No code of the site or the builders is used.

    python docs/state/c1003/code/demos.py network | supply | uri | colors | datacenter | foreseen | grids | batteryin | battery STRAT HOURS | batteryout

Run from the worktree's root; read only. EIA's answers are in runs/c1003/tmp/demos/ (each fetched with runs/c1003/pub.py eia ...; an EIA period is
the hour's END, so the film's 18:00 Pacific on 26 November 2026, 02:00 UTC on the 27th, is period 2026-11-27T03). The battery's daily program is the one
the first reader of the battery page wrote (code/battery.py, itself free of the site's code), here run for the film's 2 hours and day-ahead schedule."""
import datetime as dt, glob, json, os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("POLARS_MAX_THREADS", "4")
import polars as pl
sys.stdout.reconfigure(encoding="utf-8")
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
T = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/tmp/demos/"
REG = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48", "CAN", "MEX"}   # EIA's sums


def scan(t): return pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)
def rows(f): return json.load(open(T + f))["response"]["data"]


def network():
    for g, films in (("ciso", {"2026-11-27T02": "17:00 Pacific", "2026-11-27T03": "18:00 Pacific"}), ("erco", {"2021-02-15T14": "07:00 Central", "2021-02-15T15": "08:00 Central"})):
        reg = {(r["period"], r["type"]): float(r["value"]) for r in rows(f"{g}_region.json") if r["value"] is not None}
        own = {(r["period"], r["toba"]): float(r["value"]) for r in rows(f"{g}_from.json") if r["value"] is not None}
        far = {(r["period"], r["fromba"]): -float(r["value"]) for r in rows(f"{g}_to.json") if r["value"] is not None}
        me = g.upper(); gap = []
        for p in sorted({k[0] for k in reg}):
            others = sorted(({b for q, b in own if q == p} | {b for q, b in far if q == p}) - REG)
            page = {b: (own.get((p, b), far.get((p, b))) if me < b else far.get((p, b), own.get((p, b)))) for b in others}
            net, ti, d = -sum(page.values()), -reg.get((p, "TI"), float("nan")), reg.get((p, "D"), float("nan"))
            gap.append((p, net, ti))
            if p in films:
                print(f"{me} {films[p]}: the film's way {net:,.0f} in, {100 * net / d:.2f}% of demand {d:,.0f}; EIA's total interchange {ti:,.0f} in, {100 * ti / d:.2f}%; own tie reports {-sum(v for (q, b), v in own.items() if q == p and b not in REG):,.0f}; balance D-NG {d - reg[(p, 'NG')]:,.0f}")
                for b in sorted(others, key=lambda b: page[b]): print(f"     {b}: film {-page[b]:,.0f}; {me} says {-own.get((p, b), float('nan')):,.0f}; {b} says {-far.get((p, b), float('nan')):,.0f}")
        print("  every hour of the day, film's way less EIA's total:", [(p[8:], round(a), round(b), round(a - b)) for p, a, b in gap])


def supply():
    """ERCOT over the twelve months the panel names."""
    d = scan("ba_supply_monthly").filter((pl.col("ba") == "erco") & (pl.col("ts_utc") >= "2025-10") & (pl.col("ts_utc") < "2026-10-02")).select("entity", "variable", "ts_utc", "value").collect()
    print(d.group_by("entity", "variable").agg(pl.len(), pl.col("value").cast(pl.Float64).sum()).sort("entity", "variable").rows())
    x = scan("eia930_daily_interchange").filter(pl.col("entity").str.contains("ERCO")).select("entity", "variable", "ts_utc", "value").collect().with_columns(pl.col("value").cast(pl.Float64))
    w = x.filter((pl.col("ts_utc") >= "2025-10-01") & (pl.col("ts_utc") < "2026-10-01")); print(w.group_by("entity", "variable").agg(pl.len(), pl.col("value").sum()).sort("entity").rows())
    print("newest day held:", x["ts_utc"].max())


def uri():
    q = scan("eia930_event_hourly_interchange").filter(pl.col("event") == "uri_2021").select("entity", "variable", "ts_utc", "value", "ba", "x_to_ba").collect(engine="streaming")
    f = q.filter((pl.col("variable") == "interchange_mw")); r = {(a, b, t): float(v) for a, b, t, v in f.with_columns(pl.col("entity").str.slice(7).str.split("-").alias("e")).select(pl.col("e").list.get(0).alias("a"), pl.col("e").list.get(1).alias("b"), "ts_utc", "value").iter_rows()}
    drop = {"AEC", "GLHB", "GRIF", "HGMA", "SPC", "WACM"} | REG
    pairs = {tuple(sorted((a, b))) for a, b, _ in r if a not in drop and b not in drop}; hours = sorted({t for _, _, t in r})
    other = sum((a, b, t) not in r and (b, a, t) in r for a, b in pairs for t in hours); none = sum((a, b, t) not in r and (b, a, t) not in r for a, b in pairs for t in hours)
    dem = q.filter(pl.col("variable").str.contains("demand")); bas = {e for e in dem["entity"].unique() if e[7:] not in drop}
    print("pairs", len(pairs), "hours", len(hours), hours[0], hours[-1], "| read from the other side", other, "| neither", none, "| demand hours missing", len(bas) * len(hours) - dem.filter(pl.col("entity").is_in(list(bas))).height, "of", len(bas))
    for h in ("2021-02-15T13", "2021-02-15T14"):
        for n in ("HB_HUBAVG", "HB_BUSAVG"):
            p = scan("ercot_all_hub_prices_history").filter((pl.col("entity") == "ercot:" + n) & (pl.col("variable") == "spp_rtm") & pl.col("ts_utc").str.starts_with(h)).select("ts_utc", "value").collect(engine="streaming")
            print(h, n, p.height, p["value"].cast(pl.Float64).mean(), p["value"].to_list())


def colors():
    c = scan("carbon_intensity_daily").filter((pl.col("variable") == "intensity_generation") & pl.col("ts_utc").str.slice(0, 10).is_in(["2021-02-07", "2021-02-15", "2026-11-26", "2026-11-27"])).select("entity", "ts_utc", "value").collect()
    for d, g in c.group_by("ts_utc", maintain_order=True): print(d, sorted((e[7:], round(float(v), 1)) for e, _, v in g.iter_rows()))


def hourly(table, node, parts=None):
    keys = [f"{x}:{node}" for x in ("ercot", "caiso")]
    d = scan(table).filter(pl.col("entity").is_in(keys) & (pl.col("ts_utc") >= "2015-01-01")).select("variable", "ts_utc", "value").collect(engine="streaming").unique(["variable", "ts_utc"])
    d = d.with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ"))
    out = {}
    for v in d["variable"].unique().sort():
        need = 4 if "rtm" in v else 1
        h = d.filter(pl.col("variable") == v).group_by(pl.col("ts_utc").dt.truncate("1h").alias("h")).agg(pl.len().alias("n"), pl.col("value").mean().alias("p"))
        out[v] = dict(h.filter(pl.col("n") == need).select("h", "p").iter_rows())
    return out


def datacenter():
    z = hourly("ercot_zone_prices_history", "LZ_NORTH"); six = dt.timedelta(hours=6)
    rt = {t - six: p for t, p in z["spp_rtm"].items()}; da = {t - six: p for t, p in z["spp_dam"].items()}
    a, b = dt.datetime(2025, 11, 1), dt.datetime(2026, 11, 1); w = {t: p for t, p in rt.items() if a <= t < b}
    m = lambda v: sum(v) / len(v)
    flat = m(list(w.values())); print("hours", len(w), "flat %.4f, USD %.0f; GPU-hour at 1.3 kW %.5f, at 1.275 %.5f" % (flat, flat * len(w) * 100, flat * 1.3 * 1.56 / 1000, flat * 1.275 * 1.56 / 1000))
    # the rule as the page's method states it: off when the day-ahead price reaches the level of the prior 30 days, dearest first, 100 hours a calendar year
    off, left, day = set(), {}, min(da).replace(hour=0)
    while day < b:
        prior = sorted((da[day - dt.timedelta(hours=i)] for i in range(1, 721) if day - dt.timedelta(hours=i) in da), reverse=True)
        if len(prior) >= 684:
            thr = prior[max(1, round(len(prior) * 100 / 8760)) - 1]; n = left.setdefault(day.year, 100)
            hs = sorted((t for i in range(24) if (t := day + dt.timedelta(hours=i)) in da and t in rt and da[t] >= thr), key=lambda t: (-da[t], t))[:n]
            off |= set(hs); left[day.year] -= len(hs)
        day += dt.timedelta(1)
    o = off & set(w); on = [p for t, p in w.items() if t not in o]; best = set(sorted(w, key=lambda t: -w[t])[:100]); bn = [p for t, p in w.items() if t not in best]
    print("rule: off %d hours, %.4f, USD %.0f, less than flat by %.4f, GPU-hour at 1.3 %.5f, at 1.275 %.5f" % (len(o), m(on), sum(on) * 100, flat - m(on), m(on) * 1.3 * 1.56 / 1000, m(on) * 1.275 * 1.56 / 1000))
    print("the 100 dearest hours of the twelve months: %.4f, less by %.4f; the rule's hours among them: %d; mean price in its hours %.2f, in the 100 dearest %.2f; its hours cheaper than the flat price: %d" % (m(bn), flat - m(bn), len(o & best), m([w[t] for t in o]), m([w[t] for t in best]), sum(w[t] < flat for t in o)))
    print("  the rule's hours by month:", {k: sum(t.strftime("%Y-%m") == k for t in o) for k in sorted({t.strftime("%Y-%m") for t in o})})
    # each calendar year's own dearest 100, as the headline's words say
    top = {y: set(sorted((t for t in rt if t.year == y), key=lambda t: -rt[t])[:100]) for y in (2025, 2026)}; s = (top[2025] | top[2026]) & set(w); sn = [p for t, p in w.items() if t not in s]
    print("the dearest 100 of each calendar year (2026 as held to the newest day): %d in the window, %.4f" % (len(s), m(sn)))
    mon = {}
    for t, p in rt.items():
        if dt.datetime(2023, 11, 1) <= t < b: mon.setdefault(t.strftime("%Y-%m"), [[], []]); mon[t.strftime("%Y-%m")][0].append(p); (t in off) or mon[t.strftime("%Y-%m")][1].append(p)
    for k, name in ((0, "flat"), (1, "rule")): print(name, "dearest months of 36:", [(x, round(m(v[k]), 2)) for x, v in sorted(mon.items(), key=lambda q: -m(q[1][k]))[:5]])
    for y in range(2015, 2027):
        f = [p for t, p in rt.items() if t.year == y and t < b]; r = [p for t, p in rt.items() if t.year == y and t < b and t not in off]; print(y, len(f), "%.2f %.2f" % (m(f), m(r)), end="; ")
    print(); print("GPUs of 100 and 500 MW at 1.3: %.0f %.0f; at 1.275: %.0f %.0f" % tuple(q * 1000 / k / 1.56 for k in (1.3, 1.275) for q in (100, 500)))


def grids():
    for t, tz, nodes in (("iso_hub_prices_history", 8, ["TH_NP15_GEN-APND", "TH_SP15_GEN-APND", "TH_ZP26_GEN-APND"]), ("ercot_all_hub_prices_history", 6, ["HB_BUSAVG", "HB_HOUSTON", "HB_HUBAVG"])):
        for n in nodes:
            for v, s in hourly(t, n).items():
                w = [p for h, p in s.items() if dt.datetime(2025, 11, 1) <= h - dt.timedelta(hours=tz) < dt.datetime(2026, 11, 1)]
                print(n, v, len(w), "%.4f" % (sum(w) / len(w)) if w else "none")
    d = scan("texas_transmission_matrix").filter(pl.col("quantity").is_in(["postage_stamp_rate", "average_4cp", "total_average_4cp", "total_transmission_cost_of_service"]) & (pl.col("entity_name").is_null() | (pl.col("quantity") == "postage_stamp_rate"))).select("year", "status", "quantity", "amount", "unit_as_written", "source_url").collect()
    for r in d.rows(): print(r)


def bat():
    sys.path.insert(0, "docs/state/c1003/code"); import battery as B
    B.TMP = T; return B


def batteryin():
    B = bat(); B.G = {"ercot": B.G["ercot"]}; B.inputs()


def battery():
    B = bat(); B.model("ercot", sys.argv[2], float(sys.argv[3]), None, dt.date(2026, 10, 31))


def batteryout():
    B = bat(); import calendar
    s = scan("battery_stack_monthly").filter((pl.col("entity") == "ercot:HB_HUBAVG")).select("variable", "ts_utc", "value").collect(); L = {(v, m[:7]): float(x) for v, m, x in s.iter_rows()}
    for st, h in (("foresight", 4), ("foresight", 2), ("dayahead", 2)):
        f = T + f"days_ercot_{st}_{h}.csv"
        f = f if os.path.exists(f) else f.replace("tmp/demos", "tmp/battery")
        d = pl.read_csv(f, infer_schema_length=None).with_columns(pl.col("day").str.slice(0, 7).alias("m")).filter(pl.col("m") <= "2026-10")
        q = {r[0]: r[1:] for r in d.group_by("m").agg((pl.col("state") == "held").sum().alias("n"), pl.col("energy").sum(), pl.col("ancillary").sum(), pl.col("regup").sum(), pl.col("regdn").sum(), pl.col("rrs").sum()).iter_rows()}
        wide = max((abs(r[1] + r[2] - L[f"{st}_{h}h_revenue_total_usd_per_mw", m]), m) for m, r in q.items()); print("==", st, h, "hours;", len(q), "months; widest gap to the table, USD per MW:", wide)
        ms = sorted(q); l12 = ms[-12:]; e, a = (sum(q[m][k] for m in l12) for k in (1, 2)); t = e + a
        print("  twelve months %s to %s: %.4f per kW, ancillary %.1f%%; energy %.0f, ancillary %.0f, regup %.0f, regdn %.0f, rrs %.0f for 100 MW" % (l12[0], l12[-1], t / 1e3, 100 * a / t, e * 100, a * 100, *(100 * sum(q[m][k] for m in l12) for k in (3, 4, 5))))
        r = sorted(ms[-36:], key=lambda m: q[m][1] + q[m][2]); print("  36 months from", ms[-36], "ranks 3 to 5:", [(m, round(100 * (q[m][1] + q[m][2]))) for m in r[2:5]])
        print("  by year:", {y: (round(sum(q[m][1] + q[m][2] for m in ms if m[:4] == y) / 1e3), round(100 * sum(q[m][1] for m in ms if m[:4] == y)), round(100 * sum(q[m][2] for m in ms if m[:4] == y))) for y in sorted({m[:4] for m in ms})})
        print("  2018 products, 100 MW:", [round(100 * sum(q[m][k] for m in ms if m[:4] == "2018")) for k in (3, 4, 5)])
        cap, fom = {4: (1110.0, 22.0), 2: (610.0, 11.2)}[h]   # Lazard, June 2025: the midpoints of the 100 MW cases, USD per kW and per kW-year
        ds = cap * 1e5 * .2 * .08 / (1 - 1.08 ** -20)
        print("  debt a year %.0f, coverage %.3f, NPV to equity after tax %.2f million" % (ds, (t * 100 - fom * 1e5) / ds, B.irr_npv(t / 1e3, capex=cap, fom=fom)[0] / 10))


def foreseen():
    """How many hours are off behind "USD 29.70 if perfectly foreseen": the 100 dearest of 2025 and the 100 dearest of 2026 to October, both inside one window."""
    six = dt.timedelta(hours=6); rt = {t - six: p for t, p in hourly("ercot_zone_prices_history", "LZ_NORTH")["spp_rtm"].items()}
    b = dt.datetime(2026, 11, 1); w = {t: p for t, p in rt.items() if dt.datetime(2025, 11, 1) <= t < b}; flat = sum(w.values()) / len(w)
    two = set().union(*(set(sorted((t for t in rt if t.year == y and t < b), key=lambda t: -rt[t])[:100]) for y in (2025, 2026))) & set(w)
    for name, off in (("two calendar years' lists", two), ("the window's own 100", set(sorted(w, key=lambda t: -w[t])[:100]))):
        on = [p for t, p in w.items() if t not in off]; print(name, len(off), "hours off, %.4f, less than flat by %.4f" % (sum(on) / len(on), flat - sum(on) / len(on)))
    v = sorted((p for t, p in rt.items() if t.year == 2015), reverse=True); print("2015, the hover: flat %.2f, foreseen %.2f" % (sum(v) / len(v), sum(v[100:]) / len(v[100:])))

if __name__ == "__main__": globals()[sys.argv[1]]()
