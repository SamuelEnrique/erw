#!/usr/bin/env python3
"""Chain 1003, first reader: the figures of /cost-of-power (what a datacenter pays, ERCOT, LZ_NORTH, 100 MW), worked out again.

Own arithmetic from the warehouse tables; nothing of the site's or the builder's code is imported. Read only.
  datacenters_pay.py            every section
Prices: ercot_zone_prices_history (LZ_NORTH) and ercot_all_hub_prices_history (HB_NORTH, HB_HUBAVG), 15-minute real time and hourly day-ahead,
interval starts in UTC. Hours are counted in US Central STANDARD time (UTC less 6 hours all year), as the page says it does."""
import json
import os
import sys
os.environ.setdefault("POLARS_MAX_THREADS", "4")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import datetime as dt
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
ROOT = "C:/Users/Shared/Documents/erw-c1003/"
SITE = ROOT + "site/"
MW, KW_GPU, PUE = 100, 1.275, 1.56


def scan(t):
    return pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0)


def prices(table, node):
    """{(variable): {standard-time hour start: price}}; an hour of real time needs its four quarters. Doubles are counted."""
    d = scan(table).filter(pl.col("entity") == f"ercot:{node}").select("variable", "ts_utc", "value").collect(engine="streaming")
    d = d.with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ"))
    dup = d.height - d.unique(["variable", "ts_utc"]).height
    out = {}
    for v, need in (("spp_rtm", 4), ("spp_dam", 1)):
        h = (d.filter(pl.col("variable") == v).with_columns((pl.col("ts_utc") - pl.duration(hours=6)).dt.truncate("1h").alias("h"))
             .group_by("h").agg(pl.len().alias("n"), pl.col("value").mean().alias("p")).sort("h"))
        short = h.filter(pl.col("n") != need).height
        out[v] = dict(h.filter(pl.col("n") == need).select("h", "p").iter_rows())
        print(f"  {table} {node} {v}: {len(out[v]):,} hours, {min(out[v])} to {max(out[v])} (standard time), {short} hours not whole; double rows {dup}")
    return out


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else None


def month_hours(m):
    y, k = int(m[:4]), int(m[5:7])
    a, b = dt.datetime(y, k, 1), dt.datetime(y + k // 12, k % 12 + 1, 1)
    return int((b - a).total_seconds() // 3600)


def rule_off(da, held, budget, share=100 / 8760):
    """The flexible load's own rule, written from the page's words: off when the day-ahead price is at or above the k-th dearest of the
    prior 30 days' day-ahead hours (k = the share of hours to shed), dearest hours first, until the calendar year's budget is used."""
    off, day, last = {}, min(da).replace(hour=0), max(da)
    left = {}
    while day <= last:
        prior = [da[t] for i in range(1, 721) if (t := day - dt.timedelta(hours=i)) in da]
        if len(prior) >= 0.95 * 720:
            k = min(len(prior), max(1, round(share * len(prior))))
            thr = sorted(prior, reverse=True)[k - 1]
            n = left.setdefault(day.year, budget(day.year))
            hs = [t for i in range(24) if (t := day + dt.timedelta(hours=i)) in da and da[t] >= thr and t in held]
            hs.sort(key=lambda t: (-da[t], t))
            for t in hs[:n]:
                off.setdefault(day.year, []).append(t)
            left[day.year] = n - len(hs[:n])
        day += dt.timedelta(days=1)
    return off


def main():
    print("1. prices")
    z = prices("ercot_zone_prices_history", "LZ_NORTH")
    rt, da = z["spp_rtm"], z["spp_dam"]
    hub = prices("ercot_all_hub_prices_history", "HB_NORTH")["spp_rtm"]
    avg = prices("ercot_all_hub_prices_history", "HB_HUBAVG")["spp_rtm"]
    by = {}
    for t, p in rt.items():
        by.setdefault(t.strftime("%Y-%m"), []).append(p)
    whole = [m for m in sorted(by) if len(by[m]) >= 0.95 * month_hours(m)]
    l12 = whole[-12:]
    in12 = {t for t in rt if t.strftime("%Y-%m") in set(l12)}
    flat = mean(rt[t] for t in in12)
    print(f"  last twelve {l12[0]} to {l12[-1]}: {len(in12)} hours, flat {flat:.4f} USD/MWh, USD {flat * len(in12) * MW:,.0f}; GPU-hour {flat * KW_GPU * PUE / 1000:.5f}")
    hb = mean(hub[t] for t in in12)
    print(f"  HB_NORTH the same hours {hb:.4f}, USD {hb * len(in12) * MW:,.0f}; zone less hub {flat - hb:.4f}")
    print(f"  day-ahead, the same hours: {mean(da[t] for t in in12):.4f}")
    old = [m for m in whole if "2025-11" <= m <= "2026-10"]
    print(f"  November 2025 to October 2026: {mean(p for m in old for p in by[m]):.4f}")
    print("2. years")
    for y in range(2015, 2027):
        ms = [m for m in whole if m.startswith(str(y))]
        ps = [p for m in ms for p in by[m]]
        print(f"  {y}: {mean(ps):.4f} over {len(ms)} months, {len(ps)} hours; highest hour {max(ps):.2f}, lowest {min(ps):.2f}")
    ten = [p for m in whole if "2026-01" <= m <= "2026-10" for p in by[m]]
    print(f"  2026 January to October {mean(ten):.4f}; 2023 to 2025 {mean(p for m in whole if '2023' <= m[:4] <= '2025' for p in by[m]):.4f}; "
          f"2019 to 2025 {mean(p for m in whole if '2019' <= m[:4] <= '2025' for p in by[m]):.4f}; every whole month {mean(p for m in whole for p in by[m]):.4f}; "
          f"to October 2026 {mean(p for m in whole if m <= '2026-10' for p in by[m]):.4f}")
    print("3. a bad month")
    w36 = whole[-36:]
    rank = sorted(((mean(by[m]), m) for m in w36), reverse=True)
    for p, m in rank[:6]:
        print(f"  {m} {p:.4f} USD {p * len(by[m]) * MW:,.0f}")
    print("4. hours at or above USD 1,000")
    for name, s in (("LZ_NORTH", rt), ("HB_HUBAVG", avg)):
        hs = sorted(t for t in in12 if s.get(t, 0) >= 1000)
        print(f"  {name}: {len(hs)}: {[(str(t), round(s[t], 2)) for t in hs]} flat 100 MW USD {sum(s[t] for t in hs) * MW:,.0f}")
    print("5. the flexible load")
    off = rule_off(da, rt, lambda y: 100)
    n12 = [t for ts in off.values() for t in ts if t in in12]
    run = [rt[t] for t in in12 - set(n12)]
    print(f"  last twelve months: off {len(n12)} hours; price {mean(run):.4f}, GPU-hour {mean(run) * KW_GPU * PUE / 1000:.5f}; cost USD {sum(run) * MW:,.0f}")
    best = sorted(in12, key=lambda t: -rt[t])[:100]
    print(f"  the 100 dearest hours known in advance: price {mean(rt[t] for t in in12 - set(best)):.4f}; of the rule's {len(n12)} hours {len(set(n12) & set(best))} are among them")
    for y, ts in sorted(off.items()):
        ys = [t for t in rt if t.year == y]
        top = set(sorted(ys, key=lambda t: -rt[t])[:100])
        print(f"  {y}: off {len(ts)} hours, the last {max(ts)}; among the year's 100 dearest: {len(top & set(ts))}")
    cp = scan("ercot_4cp_intervals").filter(pl.col("variable") == "cp4_load_mw").select("ts_utc", "value").collect()
    alloff = {t for ts in off.values() for t in ts}
    s = {}
    for ts, v in sorted(cp.iter_rows()):
        t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ") - dt.timedelta(hours=6)
        s.setdefault(t.year, []).append((str(t), float(v), "off" if t.replace(minute=0) in alloff else "on"))
    for y, r in s.items():
        print(f"  four peaks {y}: {r}: avoided {100 * sum(q[2] == 'off' for q in r) / 4:.0f} percent")
    print("6. scenario arithmetic")
    a = (1 - 1.096 ** -20) / 0.096
    cost, gh = flat * len(in12) * MW, MW * 1000 / (KW_GPU * PUE) * 8760
    print(f"  present value USD {cost * a:,.0f}; GPUs {MW * 1000 / (KW_GPU * PUE):,.1f}; GPU-hours {gh:,.0f}")
    for g in (-0.01, 0.01):
        pv = sum(cost * (1 + g) ** k / 1.096 ** (k + 1) for k in range(20)), sum(cost * (1 + g) ** (k + 1) / 1.096 ** (k + 1) for k in range(20))
        print(f"  prices change {g:+.0%}: per GPU-hour {pv[0] / a / gh:.5f} (first year unchanged) or {pv[1] / a / gh:.5f}")
    print(f"  power per GPU 1.175 / 1.375: {flat * 1.175 * PUE / 1000:.5f} / {flat * 1.375 * PUE / 1000:.5f}; overhead 1.46 / 1.66: {flat * KW_GPU * 1.46 / 1000:.5f} / {flat * KW_GPU * 1.66 / 1000:.5f}")
    print(f"  delivery +5: {(flat + 5) * KW_GPU * PUE / 1000:.5f}; upfront USD 100 per kW: {flat * KW_GPU * PUE / 1000 + 100 * MW * 1000 / a / gh:.5f}")
    print("7. carbon, EIA-930, kg CO2 per MWh of consumed electricity")
    c = scan("carbon_intensity_monthly").filter((pl.col("entity") == "eia930:ERCO") & pl.col("variable").str.starts_with("intensity_demand")).select("variable", "ts_utc", "value").collect()
    mo = {}
    for v, t, x in c.iter_rows():
        mo.setdefault(v, {})[t[:7]] = float(x)
    full, over = mo["intensity_demand"], mo.get("intensity_demand_over_held_hours", {})
    e = {m: len(by[m]) for m in l12}
    got = [m for m in l12 if m in full]
    r = sum(full[m] * e[m] for m in got) / sum(e[m] for m in got)
    print(f"  variables {sorted(mo)}; months of the twelve held {len(got)}, missing {[m for m in l12 if m not in full]} (over held hours: {[over.get(m) for m in l12 if m not in full]})")
    print(f"  twelve months {r:.4f} kg/MWh, {r * sum(e.values()) * MW / 1000:,.0f} metric tons")
    for y in range(2018, 2027):
        ms = {m: x for m, x in {**over, **full}.items() if m.startswith(str(y))}
        print(f"  {y}: {mean(ms.values()):.4f} over {len(ms)} months; January to November alone {mean(x for m, x in ms.items() if m[5:] != '12'):.4f}")

    print("8. price_years_by_window, LZ_NORTH, real time, a flat load: each row over its own months, and the newest twelve")
    t = scan("price_years_by_window").filter((pl.col("entity") == "ercot:LZ_NORTH") & (pl.col("x_config") == "flat_rt") & (pl.col("x_tool") == "datacenter")
                                             & (pl.col("x_left_out") == "none")).select("x_window", "x_from", "x_to", "value").collect()
    for w, a0, b0, v in t.iter_rows():
        own = mean(p for m in whole if a0 <= m <= b0 for p in by[m])
        print(f"  {w}: table {float(v):.4f}, mine {own:.4f}, {a0} to {b0}{'  STALE: the newest twelve are ' + l12[0] + ' to ' + l12[-1] if w == 'last_12' and b0 != l12[-1] else ''}")
    print("9. Texas delivery, USD per MWh for a flat 100 MW: the page's file, and the Commission's rate reports of 1 December 2026")
    kw, acct = 12 * 1000 / 8760, 12 / (MW * 8760)
    d = json.load(open(SITE + "data/datacenter/texas_delivery.json", encoding="utf8"))["rows"]
    tot = {}
    for r in d:
        if (r["applies"] or "").startswith("conditional"):
            continue
        u = r["unit"].lower().replace(" ", "")
        x = r["value"] * (1000 if "kwh" in u else kw if "kw" in u or "kva" in u else acct)
        k = tot.setdefault(r["utility"], {})
        k[r["kind"]] = k.get(r["kind"], 0) + x
    # per kW or kVA a month (every demand line summed), per account a month: ftp.puc.texas.gov .../tdu/<name>_Rate_Report.pdf, transmission class
    puct = {"Oncor": (6.260839 + 0.163822, 258.80 + 321.63), "CenterPoint Energy Houston Electric": (5.659237, 190.55 + 732.35),
            "AEP Texas": (5.956038 + 0.155214, 2.39 + 1288.84), "Texas-New Mexico Power": (5.751894 - 0.036620 + 0.006520 + 0.006834, 91.60 + 2140.76)}
    for u, k in tot.items():
        print(f"  {u}: {({a: round(b, 4) for a, b in k.items()})} total {sum(k.values()):.4f}; the Commission's report {puct[u][0] * kw + puct[u][1] * acct:.4f}")
    print("10. public statements and ERCOT's reports: every row of the page against its table")
    c = pl.read_csv(ROOT + "runs/c1003/pages/cost_of_power.checks.csv", infer_schema_length=0)
    s = {r["statement_id"]: r for r in scan("large_load_public").collect().iter_rows(named=True)}
    rows = [(k, v) for k, v, _ in c.iter_rows() if k.startswith("dcll|") and "|row:" in k and k.endswith(":mw")]
    bad = [k for k, v in rows if (i := k.split("row:")[1][:-3]) not in s or float(s[i]["mw"] or "nan") != float(v)]
    print(f"  megawatt rows {len(rows)}, not equal {len(bad)} {bad[:3]}")
    ll = {(r["ts_utc"][:10], r["variable"]): float(r["value"]) for r in scan("ercot_large_load_status").collect().iter_rows(named=True)}
    names = {"approved": "approved_to_energize_mw", "running": "observed_nonsimultaneous_peak_mw", "simultaneous": "observed_simultaneous_peak_mw",
             "submissions": "new_submissions_count", "submissionsMw": "new_submissions_mw"}
    rep = {(k.split("report:")[1].split(":")[0], k.split(":")[-1], float(v)) for k, v, _ in c.iter_rows() if "ll:report:" in k}
    print(f"  report figures {len(rep)}, not equal {sum(ll.get((a0, names[b0])) != v for a0, b0, v in rep)}")


if __name__ == "__main__":
    main()
