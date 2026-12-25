#!/usr/bin/env python3
"""Chain 1003: the figures of /conditions worked out again from the warehouse tables, with no code of the site or the builder.
Reads the extracts runs/c1003/tmp/conditions/{dem,out,cons,scar}.parquet (rows and columns of the four tables, unchanged) and
grid_all_alerts.csv; compares with every daily and hourly figure of site/data/conditions/<operator>.json. Prints only."""
import csv
import json
import os
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

os.environ.setdefault("POLARS_MAX_THREADS", "2")
import polars as pl

ROOT = "C:/Users/Shared/Documents/erw-c1003/"
X = ROOT + "runs/c1003/tmp/conditions/"
ALERTS = "C:/Users/Shared/Documents/erw/warehouse/output/grid_all_alerts.csv"
H = timedelta(hours=1)
F = "%Y-%m-%dT%H:%M:%SZ"
OPS = {"caiso": ("ciso", "America/Los_Angeles", "caiso:ISO", "caiso_dam"), "ercot": ("erco", "America/Chicago", None, None),
       "spp": ("swpp", "America/Chicago", "spp:SPP", "spp_dam"), "miso": ("miso", "America/Chicago", None, None),
       "pjm": ("pjm", "America/New_York", None, None), "nyiso": ("nyis", "America/New_York", None, None),
       "isone": ("isne", "America/New_York", None, None)}


def P(s):
    return datetime.strptime(s, F).replace(tzinfo=timezone.utc)


def screen(d):
    """The rule for an hour of demand, from the words of docs/methods/impossible_hours.md (A, tests 1 to 4)."""
    ok = {}
    for t, v in d.items():
        if v is None or v <= 0:
            continue
        near = [d.get(t + k * H) for k in (-2, -1, 1, 2)]
        near = [n for n in near if n is not None and n > 0]
        if near:
            m = statistics.median(near)
            if abs(v - m) > 0.25 * m:
                continue
        ok[t] = v
    m = statistics.median(ok.values())
    return {t: v for t, v in ok.items() if m / 3 <= v <= 3 * m}


def main():
    dem, out, cons, scar = (pl.read_parquet(X + n + ".parquet") for n in ("dem", "out", "cons", "scar"))
    alerts = defaultdict(Counter)
    with open(ALERTS, encoding="utf-8") as fh:
        for r in csv.DictReader(l for l in fh if not l.startswith("#")):
            alerts[r["x_grid"]][r["event_date"]] += 1
    for op, (ba, tz, oe, mk) in OPS.items():
        z = ZoneInfo(tz)
        page = json.load(open(ROOT + f"site/data/conditions/{op}.json", encoding="utf-8"))
        day = lambda t: t.astimezone(z).strftime("%Y-%m-%d")
        q = dem.filter(pl.col("ba") == ba)
        raw = {P(t): v for t, v in q.filter(pl.col("variable") == "demand_mw").select("ts_utc", "value").iter_rows()}
        fc = {P(t): v for t, v in q.filter(pl.col("variable") == "demand_forecast_mw").select("ts_utc", "value").iter_rows()}
        d = screen(raw)
        S = {"demand": d, "forecast": fc}
        if oe:
            for c, v in (("out_total", "outage_mw_total"), ("out_planned", "outage_mw_planned"), ("out_forced", "outage_mw_forced")):
                S[c] = {P(t): x for t, x in out.filter((pl.col("entity") == oe) & (pl.col("variable") == v)).select("ts_utc", "value").iter_rows()}
            g = cons.filter(pl.col("market") == mk).group_by("ts_utc").agg(pl.len().alias("n"), pl.col("value").abs().max().alias("m"), (pl.col("value") == 0).sum().alias("z"), pl.col("x_constraint").n_unique().alias("u"))
            S["cons_n"] = {P(t): n for t, n in g.select("ts_utc", "n").iter_rows()}
            S["cons_max"] = {P(t): m for t, m in g.select("ts_utc", "m").iter_rows()}
            zero = {P(t): m for t, m in g.select("ts_utc", "z").iter_rows()}
            uniq = {P(t): m for t, m in g.select("ts_utc", "u").iter_rows()}
        if op == "ercot":
            S["adder"] = {P(t): v for t, v in scar.iter_rows()}
        by = {c: defaultdict(list) for c in S}
        for c, s in S.items():
            for t, v in s.items():
                if v is not None:
                    by[c][day(t)].append(v)
        mine = {"demand_peak": lambda k: max(by["demand"][k]), "demand_min": lambda k: min(by["demand"][k]), "forecast_peak": lambda k: max(by["forecast"][k]),
                "out_mean": lambda k: sum(by["out_total"][k]) / len(by["out_total"][k]), "out_max": lambda k: max(by["out_total"][k]),
                "cons_hours": lambda k: sum(by["cons_n"][k]), "cons_max": lambda k: max(by["cons_max"][k]),
                "adder_hours": lambda k: sum(v > 0 for v in by["adder"][k]), "adder_max": lambda k: max(by["adder"][k]), "alerts": lambda k: alerts[op][k] if op in ("caiso", "ercot") else None}
        n = same = 0
        diff = []
        for r in page["daily"]:
            for c, v in zip(page["daily_columns"][1:], r[1:]):
                try:
                    w = mine[c](r[0]) if c not in ("adder_hours", "cons_hours") or by[{"adder_hours": "adder", "cons_hours": "cons_n"}[c]].get(r[0]) else None
                except (KeyError, ValueError, ZeroDivisionError):
                    w = None
                if v is None and w is None:
                    continue
                n += 1
                if v is not None and w is not None and abs(v - w) < 0.0501 + 1e-6:
                    same += 1
                else:
                    diff.append((r[0], c, v, None if w is None else round(w, 2)))
        print(f"\n== {op}: built {page['built']}; daily figures {n}, equal {same}, differ {len(diff)}; days {page['daily'][0][0]} to {page['daily'][-1][0]}")
        print("   differ:", Counter(x[1] for x in diff), diff[:6], diff[-8:])
        hn = hs = 0
        hd = []
        for win, rows in page["hourly"].items():
            for r in rows:
                for c, v in zip(page["hourly_columns"][1:], r[1:]):
                    w = S.get(c, {}).get(P(r[0]))
                    if v is None and w is None:
                        continue
                    hn += 1
                    if v is not None and w is not None and abs(v - w) < 0.0501 + 1e-6:
                        hs += 1
                    else:
                        hd.append((win, r[0], c, v, w))
        print(f"   hourly figures {hn}, equal {hs}, differ {len(hd)}", Counter((x[0], x[2]) for x in hd), hd[:3], hd[-3:])
        days = [r[0] for r in page["daily"]]
        # what a day's peak rests on: hours held, hours screened out, forecast oddities
        exp = lambda k: round(((datetime.strptime(k, "%Y-%m-%d") + timedelta(days=1)).replace(tzinfo=z).astimezone(timezone.utc) - datetime.strptime(k, "%Y-%m-%d").replace(tzinfo=z).astimezone(timezone.utc)) / H)
        short = {k: len(by["demand"][k]) for k in days if k in by["demand"] and 0 < len(by["demand"][k]) < exp(k)}
        print("   days whose peak rests on fewer hours than the day has:", len(short), "; fewer than 18:", {k: v for k, v in short.items() if v < 18}, "; newest short:", list(short.items())[-4:])
        fshort = {k: len(by["forecast"][k]) for k in days if k in by["forecast"] and 0 < len(by["forecast"][k]) < 23}
        print("   forecast days short:", len(fshort), list(fshort.items())[-4:])
        odd = [(k, max(by["demand"][k]), max(by["forecast"][k])) for k in days if by["demand"].get(k) and by["forecast"].get(k) and not 0.7 < max(by["forecast"][k]) / max(by["demand"][k]) < 1.35]
        print("   forecast peak off the demand peak by over a third:", len(odd), odd[:4], sorted(odd, key=lambda x: -x[2] / x[1])[:6])
        ev = {w["id"]: (w["start"], w["end"]) for w in page["windows"]}
        for i, (a, b) in ev.items():
            o2 = [x for x in odd if a <= x[0] <= b]
            s2 = {k: v for k, v in short.items() if a <= k <= b}
            if o2 or s2:
                print("   in window", i, "forecast odd:", o2[:6], "short days:", dict(list(s2.items())[:8]), len(s2))
        for i, (a, b) in ev.items():
            top = lambda c: max(((mine[c](k), k) for k in days if a <= k <= b and by[{"demand_peak": "demand", "out_max": "out_total", "cons_hours": "cons_n", "adder_hours": "adder"}[c]].get(k)), key=lambda x: (x[0], [-ord(ch) for ch in x[1]]), default=None)
            print("   glance", i, a, b, [(c, top(c)) for c in ("demand_peak", "out_max", "cons_hours", "adder_hours") if {"demand_peak": "demand", "out_max": "out_total", "cons_hours": "cons_n", "adder_hours": "adder"}[c] in by],
                  "alerts", sum(v for k, v in alerts[op].items() if a <= k <= b) if op in ("caiso", "ercot") else "")
        if oe:
            tot, pl_, fo = S["out_total"], S["out_planned"], S["out_forced"]
            if pl_:
                print("   out: hours where planned plus forced is not the total by over 0.2 MW:", sum(abs(tot[t] - pl_[t] - fo[t]) > 0.2 for t in tot if t in pl_ and t in fo))
            print("   binding rows at a price of zero:", sum(zero.values()), "of", sum(S["cons_n"].values()), "; in the newest window:", sum(v for t, v in zero.items() if day(t) >= ev["recent"][0]), "of", sum(v for t, v in S["cons_n"].items() if day(t) >= ev["recent"][0]),
                  "; separate constraints an hour, summed, newest window:", sum(v for t, v in uniq.items() if day(t) >= ev["recent"][0]))
            zd = defaultdict(int)
            for t, v in zero.items():
                zd[day(t)] += v
            print("   days with most zero-price rows:", sorted(((v, k, sum(by['cons_n'][k])) for k, v in zd.items()), reverse=True)[:5])
            print("   outage days held short:", [(k, len(v)) for k, v in by["out_total"].items() if len(v) != exp(k)][:6], "; days of the page from the strip's first day with none:", sum(1 for k in days if k >= min(by["out_total"]) and k not in by["out_total"]), [k for k in days if k >= min(by["out_total"]) and k not in by["out_total"]][-6:])
            print("   days since the first with no binding row:", [k for k in days if k not in by["cons_n"]][-8:], sum(1 for k in days if k not in by["cons_n"]))


def findings():
    """What the report's faults rest on: SPP's frozen hours, the adder's median, and the rows priced at zero by month."""
    z = ZoneInfo("America/Chicago")
    q = pl.read_parquet(X + "dem.parquet").filter((pl.col("ba") == "swpp") & (pl.col("variable") == "demand_mw"))
    d = screen({P(t): v for t, v in q.select("ts_utc", "value").iter_rows()})
    s, i, frozen = sorted(d), 0, []
    while i < len(s):
        j = i
        while j + 1 < len(s) and d[s[j + 1]] == d[s[i]] and s[j + 1] - s[j] == H:
            j += 1
        if j - i + 1 >= 5:
            frozen += s[i:j + 1]
        i = j + 1
    c = Counter(t.astimezone(z).strftime("%Y-%m-%d") for t in frozen)
    print("SPP: hours in runs of five or more at one value", len(frozen), "; days touched", len(c), "; days wholly at one value", sum(v >= 23 for v in c.values()), "; of 2026", sum(t.year == 2026 for t in frozen))
    a = [(t, v) for t, v in pl.read_parquet(X + "scar.parquet").iter_rows() if v > 0]
    print("ERCOT adder, median of the hours above zero: from June 2014", statistics.median(v for _, v in a), "; from July 2018", statistics.median(v for t, v in a if t >= "2018-07-01T05"))
    m = pl.read_parquet(X + "cons.parquet").filter(pl.col("market") == "caiso_dam").group_by(pl.col("ts_utc").str.slice(0, 7).alias("m")).agg(pl.len(), (pl.col("value") == 0).sum().alias("zero")).sort("m")
    print("CAISO: month, rows, rows at a price of zero", m.tail(14).rows())


if __name__ == "__main__":
    main()
    findings()
