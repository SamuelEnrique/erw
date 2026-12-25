#!/usr/bin/env python3
"""Chain 1003, first read of /supply: a recount of every row of the page's nine tables from the warehouse's tables.
Own code: nothing of the site or the builder is imported. Run: python docs/state/c1003/code/supply.py [tables|country|mix|normal]
tables   storage, petroleum, production, gas trade, positions, day-ahead cleared, each against the page file (site/data/supply.json)
country  each pair of 2025 in "The whole country", from the hourly rows as filed
mix      each region's generation shares of 2025
normal   the five-year average of gas storage by two conventions
No figure of a held grid is printed (their cleared rows carry none in the file)."""
import datetime as dt, json, os, sys
import polars as pl
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
PAGE = json.load(open(os.path.join(ROOT, "site/data/supply.json"), encoding="utf8"))
ROWS = {r["id"]: r for r in PAGE["rows"]}
sys.stdout.reconfigure(encoding="utf-8")


def table(name, cols=("entity", "variable", "ts_utc", "value", "unit", "node")):
    t = pl.scan_csv(OUT + name + ".csv", comment_prefix="#", infer_schema_length=0).select(cols).collect()
    return t.with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.slice(0, 10).str.to_date().alias("day"))


def ser(t, entity, variable=None):
    g = t.filter(pl.col("entity") == entity)
    if variable: g = g.filter(pl.col("variable") == variable)
    assert g["day"].n_unique() == g.height, f"{entity}: a date twice"
    return dict(zip(g["day"], g["value"]))


def weekly(s, d, k=0, w=0):
    """the value k times 52 weeks and w weeks before d, or the nearest within three days"""
    want = d - dt.timedelta(days=364 * k + 7 * w)
    for off in (0, -1, 1, -2, 2, -3, 3):
        x = want + dt.timedelta(days=off)
        if x in s: return s[x]


def monthly(s, d, k=0, w=0):
    m = d.year * 12 + d.month - 1 - 12 * k - w
    return s.get(dt.date(m // 12, m % 12 + 1, 1))


def work(s, freq, upto=None):
    get = weekly if freq == "W" else monthly
    if upto: s = {d: v for d, v in s.items() if d <= upto}
    d = max(s); v = s[d]; o = {"t": d.isoformat(), "v": v}
    p, y = get(s, d, 0, 1), get(s, d, 1)
    o["prev"] = None if p is None else v - p
    o["year"] = None if y is None else v - y
    five = [get(s, d, k) for k in range(1, 6)]
    o["avg5"] = None if None in five else sum(five) / 5
    ch = [None if (a := get(s, d, k)) is None or (b := get(s, d, k, 1)) is None else a - b for k in range(1, 6)]
    o["sur"] = None if p is None or None in ch else (v - p) - sum(ch) / 5
    o["outside"] = o["sur"] is not None and not (min(ch) <= v - p <= max(ch))
    return o


CHART = {"points": 0, "agree": 0}
TALLY = {"rows": 0, "cells": 0, "agree": 0}
def compare(i, s, freq, show=True):
    r = ROWS[i]; upto = dt.date.fromisoformat(r["last"]["t"]); m = work(s, freq, upto)
    page = {"t": r["last"]["t"], "v": r["last"]["v"], "prev": (r["prev"] or {}).get("ch"), "year": (r["year"] or {}).get("ch"), "avg5": (r["avg5"] or {}).get("v"),
            "sur": (r["change"] or {}).get("surprise"), "outside": (r["change"] or {}).get("outside", False)}
    TALLY["rows"] += 1; bad = []
    for k in page:
        TALLY["cells"] += 1
        a, b = page[k], m[k]
        same = a == b if k in ("t", "outside") or a is None or b is None else abs(a - b) <= 2e-4 * max(1, abs(a) ** 0)
        TALLY["agree"] += same
        if not same: bad.append(f"{k}: page {a} mine {b}")
    q, get = r["season"], weekly if freq == "W" else monthly      # the seasonal chart: this year, the year before, the mean, lowest and highest of five
    for i5, t in enumerate(q["t"]):
        d = dt.date.fromisoformat(t); five = [get(s, d, k) for k in range(1, 6)]; whole = None not in five
        for name, v in (("cur", get(s, d) if d <= upto else None), ("last", get(s, d, 1)), ("avg", sum(five) / 5 if whole else None), ("lo", min(five) if whole else None), ("hi", max(five) if whole else None)):
            CHART["points"] += 1; w = q[name][i5]
            CHART["agree"] += (w is None) == (v is None) and (w is None or abs(w - v) <= 2e-4)
    newer = max(s)
    print(f"{i:38s} {'ok' if not bad else 'DIFFERS ' + '; '.join(bad)}" + (f"   table is newer: {newer}" if newer > upto else ""))


def tables():
    both = pl.concat([table("eia_gas_storage_weekly"), table("eia_petroleum_supply_weekly")])
    import re
    slug = lambda e: re.sub(r"[^a-z0-9]+", "-", e.lower()).strip("-")
    names = {slug(e): e for e in both["entity"].unique()}
    unit = dict(zip(both["entity"], both["unit"])); node = dict(zip(both["entity"], both["node"]))
    for i, r in ROWS.items():
        if i in names and r["freq"] == "W":
            e = names[i]; k = 0.001 if unit[e] == "kbbl" else 1
            print(f"   [{node[e][:95]} | {unit[e]} | page: {r['label']}, {r['at']}, {r['unit']}]")
            compare(i, {d: v * k for d, v in ser(both, e).items()}, "W")
    b = table("eia_basin_production_monthly"); t = table("eia_gas_trade_monthly")
    for e in sorted(b["entity"].unique()):
        if slug(e) in ROWS: compare(slug(e), ser(b, e), "M")
        else: print("not on the page:", e, b.filter(pl.col("entity") == e)["node"][0])
    per = lambda s: {d: v / 1000 / ((dt.date(d.year + d.month // 12, d.month % 12 + 1, 1) - d).days) for d, v in s.items()}
    named = {}
    for e in sorted(t["entity"].unique()):
        s = ser(t, e)
        if slug(e) in ROWS:
            compare(slug(e), per(s), "M")
            if "-eng-y" in slug(e): named[e] = s
        else: print(f"   not named on the page: {e} {t.filter(pl.col('entity') == e)['node'][0][:80]} newest {max(s)} {s[max(s)]:.0f} {t.filter(pl.col('entity') == e)['unit'][0]}")
    total = ser(t, "eia:N9133US2")
    compare("erw-lng-other-points", per({d: v - sum(s.get(d, 0) for s in named.values()) for d, v in total.items()}), "M")
    c = table("cftc_cot_positions")
    for code in ("067651", "06765T", "023651", "111659"):
        n, l, s, oi = (ser(c, "cftc:" + code, v) for v in ("managed_money_net", "managed_money_long", "managed_money_short", "open_interest"))
        assert all(abs(n[d] - (l[d] - s[d])) < .5 for d in n)
        i = slug("cftc:" + code); compare(i, n, "W"); r = ROWS[i]; d = dt.date.fromisoformat(r["last"]["t"]); w = [n[x] for x in sorted(n) if x <= d][-156:]
        print(f"      long {l[d]:.0f} short {s[d]:.0f} open interest {oi[d]:.0f}; range {min(w):.0f} to {max(w):.0f}, {100*(n[d]-min(w))/(max(w)-min(w)):.1f}%; page {r['long']} {r['short']} {r['three_year']}; newest dates {sorted(n)[-6:]}")
    for i, name, ent, tz in (("cleared-ercot", "ercot_dam_cleared_energy", None, "America/Chicago"), ("cleared-caiso", "caiso_dam_cleared_energy", None, "America/Los_Angeles"),
                             ("cleared-spp", "spp_dam_cleared_energy", "spp:SPP", "America/Chicago"), ("cleared-spp-west", "spp_dam_cleared_energy", "spp:SWPW", "America/Chicago")):
        x = pl.scan_csv(OUT + name + ".csv", comment_prefix="#", infer_schema_length=0).select("entity", "ts_utc", "value").collect()
        if ent: x = x.filter(pl.col("entity") == ent)
        compare(i, weeks(x, tz), "W")
    print(TALLY, "seasonal charts", CHART)


def weeks(x, tz, factor=1.0):
    """hourly ts_utc, value: the mean of seven whole local days ending Friday"""
    x = x.with_columns(pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone(tz).alias("h"), pl.col("value").cast(pl.Float64)).drop_nulls("value")
    g = x.with_columns(pl.col("h").dt.date().alias("d")).group_by("d").agg(pl.len().alias("n"), pl.col("ts_utc").n_unique().alias("u"), pl.col("value").clip(lower_bound=0).sum())
    out = {}
    from zoneinfo import ZoneInfo
    z = ZoneInfo(tz)
    for d, n, u, v in g.iter_rows():
        m = lambda q: dt.datetime(q.year, q.month, q.day, tzinfo=z).timestamp()
        if n == u == round((m(d + dt.timedelta(days=1)) - m(d)) / 3600): out.setdefault(d + dt.timedelta(days=(4 - d.weekday()) % 7), []).append(v)
    return {d: sum(v) / 7 * factor for d, v in out.items() if len(v) == 7}


def country():
    """2025, "The whole country": every pair of authorities and of regions, and each region's mix, from the hourly rows as filed"""
    m = json.load(open(os.path.join(ROOT, "site/data/regions/trade_matrix.json"), encoding="utf8"))
    x = (pl.scan_csv([OUT + f"eia930_ba_interchange_hourly_{y}.csv" for y in (2025, 2026)], comment_prefix="#", infer_schema_length=0)
         .select("ts_utc", "value", "ba", "x_diba", "x_region", "x_diba_region").filter((pl.col("ts_utc") >= "2025-01-01T05") & (pl.col("ts_utc") < "2026-01-01T05"))
         .with_columns(pl.col("value").cast(pl.Float32), pl.col("ba").str.to_uppercase()).collect(engine="streaming"))
    print("reports read", x.height, "doubled", x.height - x.select("ts_utc", "ba", "x_diba").n_unique())
    for level, a, b in (("ba_pairs", "ba", "x_diba"), ("region_pairs", "x_region", "x_diba_region")):
        y = x if level == "ba_pairs" else x.filter(pl.col(a) != pl.col(b))
        if level == "region_pairs":      # a side counts in an hour only when it reported every tie either side reported in that hour
            t = y.with_columns(pl.min_horizontal("ba", "x_diba").alias("p"), pl.max_horizontal("ba", "x_diba").alias("q"), pl.min_horizontal(a, b).alias("r"), pl.max_horizontal(a, b).alias("s"))
            h = t.group_by("ts_utc", "r", "s").agg(pl.struct("p", "q").n_unique().alias("ties"))
            c = t.group_by("ts_utc", a, b, "r", "s").agg(pl.len().alias("n"), pl.col("value").cast(pl.Float64).sum()).join(h, on=["ts_utc", "r", "s"])
            y = c.filter(pl.col("n") == pl.col("ties"))
        g = {(r[0], r[1]): r[2] for r in y.group_by(a, b).agg(pl.col("value").cast(pl.Float64).sum()).iter_rows()}
        n = ok = 0; far = []
        for p in m[level]:
            if p["year"] != 2025: continue
            for side, key, sign in (("a_report_mwh", (p["a"], p["b"]), 1), ("b_report_mwh", (p["b"], p["a"]), -1)):
                if p[side] is None: continue
                mine = sign * g.get(key, 0.0); n += 1
                if abs(mine - p[side]) <= max(1000, .002 * abs(p[side])): ok += 1
                else: far.append((key, round(p[side] / 1000, 1), round(mine / 1000, 1)))
        print(level, "sides compared", n, "within 1 GWh or 0.2 percent", ok, "others (page, mine, GWh):", far[:14])


def mix():
    """2025: each region's shares of net generation, from the hourly rows by source; a day counts when every source named has all its hours"""
    zones = {"CAL": "America/Los_Angeles", "CAR": "America/New_York", "TEX": "America/Chicago", "MIDA": "America/New_York", "MIDW": "America/Chicago", "CENT": "America/Chicago"}
    for code, tz in zones.items():
        f = json.load(open(os.path.join(ROOT, f"site/data/regions/mix/{code.lower()}.json"), encoding="utf8"))
        x = (pl.scan_csv(OUT + "eia930_region_fuel_hourly.csv", comment_prefix="#", infer_schema_length=0).select("ba", "variable", "ts_utc", "value")
             .filter((pl.col("ba") == code.lower()) & (pl.col("ts_utc") >= "2025-01-01") & (pl.col("ts_utc") < "2026-01-02")).collect(engine="streaming"))
        x = x.with_columns(pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone(f["tz"]).alias("h"), pl.col("value").cast(pl.Float64))
        x = x.filter(pl.col("h").dt.year() == 2025).with_columns(pl.col("h").dt.date().alias("d"))
        n = x.group_by("d").agg(pl.col("ts_utc").n_unique().alias("n")).filter(pl.col("n") >= 23)
        g = x.join(n, on="d").group_by("variable").agg(pl.col("value").sum()); tot = g["value"].sum()
        mine = {v.replace("net_generation_", "").replace("_mw", ""): round(100 * w / tot, 1) for v, w in g.iter_rows()}
        y = f["years"]["2025"] if isinstance(f["years"], dict) else {}
        page = {k: round(y[k + "_share_pct"], 1) for k in f["sources"] if y.get(k + "_share_pct") is not None}
        print(code, "days", n.height, "GWh mine", round(tot / 1000, 1), "page", round((y.get("net_generation_mwh") or 0) / 1000, 1), "shares that differ by over 0.2:", {k: (page.get(k), mine.get(k)) for k in set(page) | set(mine) if abs((page.get(k) or 0) - (mine.get(k) or 0)) > .2})


def normal():
    """gas storage: the page's five-year average (52-week steps) beside the average at the same calendar date, read between the weeks as EIA publishes it"""
    t = table("eia_gas_storage_weekly")
    def between(s, d):
        a, b = max(q for q in s if q <= d), min(q for q in s if q >= d)
        return s[a] if a == b else s[a] + (s[b] - s[a]) * (d - a).days / (b - a).days
    names = {"R48": "Lower 48", "R31": "East", "R32": "Midwest", "R34": "Mountain", "R35": "Pacific", "R33": "South Central"}
    # EIA's Natural Gas Weekly Update, week ending 16 January 2026: five-year average and year ago
    eia = {"R48": (2888, 2924), "R31": (655, 621), "R32": (784, 753), "R34": (180, 231), "R35": (228, 271), "R33": (1041, 1048)}
    for d in (dt.date(2026, 1, 16), dt.date(2026, 12, 11), dt.date(2026, 12, 25), dt.date(2027, 1, 15)):
        for r, name in names.items():
            s = ser(t, f"eia:NW2_EPG0_SWO_{r}_BCF")
            page = sum(weekly(s, d, k) for k in range(1, 6)) / 5; cal = sum(between(s, dt.date(d.year - k, d.month, d.day)) for k in range(1, 6)) / 5
            print(d, name, f"52-week steps {page:.1f}, year ago {weekly(s, d, 1):.0f}; same date {cal:.1f}, year ago {between(s, dt.date(d.year - 1, d.month, d.day)):.0f}", f"EIA printed {eia[r]}" if d.month == 1 and d.year == 2026 else "")


if __name__ == "__main__":
    {"tables": tables, "country": country, "mix": mix, "normal": normal}[sys.argv[1] if len(sys.argv) > 1 else "tables"]()
