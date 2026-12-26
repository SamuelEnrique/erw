#!/usr/bin/env python3
"""Chain 1003, page research_page: the Digest's charts of the day and the charts of the week, each worked again from the
warehouse's tables with this file's own sums. Run: python docs/state/c1003/code/research_page.py [daily|weekly]
For every chart: the points it keeps against the table, the value and the value before it, the count of earlier moves as
large, and for a record: the highest or lowest of all months held before the month, whether the months are continuous and
whether a value of the held months has been revised since."""
import datetime as dt, glob, json, os, re, sys
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import polars as pl
sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
CACHE = {}


def rows(table, entity, variables):
    key = (table, entity, variables)
    if key not in CACHE:
        d = (pl.scan_csv(f"{OUT}{table}.csv", comment_prefix="#", infer_schema_length=0)
             .filter((pl.col("entity") == entity) & pl.col("variable").is_in(list(variables)))
             .select("ts_utc", "variable", "value", "node", "freq", "unit").collect())
        d = d.with_columns(pl.col("value").cast(pl.Float64, strict=False), pl.col("ts_utc").str.slice(0, 10).alias("day"))
        if d.height != d.unique(["day", "variable", "node", "ts_utc"]).height:
            print("      DOUBLE ROWS in", key)
        CACHE[key] = d
    return CACHE[key]


def monday(day):
    d = dt.date.fromisoformat(day)
    return (d - dt.timedelta(days=d.weekday())).isoformat()


def series(table, entity, variables, how):
    """how: week_mean, week_value or month; the parts of a sum of variables must all be there"""
    d = rows(table, entity, variables)
    if d.height == 0:
        return {}, {}
    by = d.group_by("day").agg(pl.col("value").sum(), pl.len().alias("n")).sort("day")
    if len(variables) > 1:
        by = by.filter(pl.col("n") == len(variables))
    out, n = {}, {}
    for day, v, _ in by.iter_rows():
        k = day[:7] if how == "month" else monday(day)
        out.setdefault(k, []).append(v)
    n = {k: len(v) for k, v in out.items()}
    return {k: sum(v) / len(v) for k, v in out.items()}, n


def before(k, compare):
    if len(k) == 7:
        y, m = int(k[:4]), int(k[5:])
        if compare == "year":
            return f"{y - 1}-{m:02d}"
        return f"{y - (m == 1)}-{(m - 2) % 12 + 1:02d}"
    return (dt.date.fromisoformat(k) - dt.timedelta(days=7)).isoformat()


def moves(s, k, compare, window):
    d = s[k] - s[before(k, compare)]
    earlier = [s[x] - s[before(x, compare)] for x in sorted(s) if x < k and before(x, compare) in s][-window:]
    return d, sum(abs(round(e, 2)) >= abs(round(d, 2)) for e in earlier), len(earlier)


def words(fact):
    m = re.search(r": (?:USD )?(-?[\d,.]+) ?(.*?) in (?:the week of )?([\w-]+(?: \d{4})?)", fact)
    return m.group(1) if m else ""


def points(s, x, values, how):
    bad = []
    for k, v in zip(x, values):
        key = k[:7] if how == "month" else k
        w = s.get(key)
        if v is None and w is None:
            continue
        if w is None or v is None or abs(w - v) > max(0.0051, abs(v) * 2e-6):
            bad.append((k, v, None if w is None else round(w, 3)))
    return bad


def watch(name, fact, table, entity, variables, x, values, unit, stamp):
    how = "month" if len(x[-1]) == 7 else ("week_mean" if "daily mean" in fact or "weekly mean" in fact else "week_value")
    s, n = series(table, entity, tuple(variables), how)
    k = x[-1]
    compare = "year" if "a year earlier" in fact else "previous"
    print(f"\n{name} {table} {entity} [{unit}]\n   says: {fact}")
    if k not in s or before(k, compare) not in s:
        print("   NOT IN TABLE", k); return
    d, large, of = moves(s, k, compare, 36 if how == "month" else 104)
    print(f"   now : {s[k]:,.4f} ({n[k]} rows); before {before(k, compare)} {s[before(k, compare)]:,.4f} ({n[before(k, compare)]}); change {d:,.4f}; as large {large} of {of}")
    bad = points(s, x, values, how)
    print(f"   points {len(x)}, differ {len(bad)}: {bad[:6]}")
    ks = sorted(s)
    gaps = [b for a, b in zip([z for z in ks if z >= x[0]], [z for z in ks if z >= x[0]][1:]) if before(b, "previous") != a]
    short = [q for q in ks if q >= x[0] and how == "week_mean" and n[q] < 5 and "spot" in fact] if how == "week_mean" else []
    print(f"   gaps after {gaps[:5]}; weeks of fewer than 5 days {len(short)}: {short[-6:]}; highest in chart {max(s[z] for z in ks if z >= x[0]):,.2f}")


def record(name, c):
    f = c["flag"]
    ser = f["series"]
    d = rows(f["table"], ser["entity"], (ser["variable"],))
    if ser["node"]:
        d = d.filter(pl.col("node") == ser["node"])
    d = d.filter(pl.col("freq") == ser["freq"]).sort("day")
    v = dict(zip(d["day"].to_list(), d["value"].to_list()))
    day, low = f["date"], f["direction"] == "low"
    print(f"\n{name} {f['table']} {f['series_key']}\n   says: {c['fact']}")
    past = {k: q for k, q in v.items() if k < day and q is not None}
    if not past or day not in v:
        print("   NOT IN TABLE", len(v)); return
    pick = (min if low else max)(past, key=past.get)
    y0, y1 = min(past), max(past)
    months = (int(day[:4]) - int(y0[:4])) * 12 + int(day[5:7]) - int(y0[5:7])
    top = sorted(past.items(), key=lambda q: q[1], reverse=not low)[:4]
    print(f"   now : {v[day]:,.2f} on {day}; best before {pick} {past[pick]:,.2f}; first {y0}; {len(past)} of {months} months held; zeros {sum(q == 0 for q in past.values())}")
    print(f"   best four before: {[(k[:7], round(q, 1)) for k, q in top]}; two months before: {[(k[:7], round(past[k], 1)) for k in sorted(past)[-2:]]}; after: {[(k[:7], round(v[k], 1)) for k in sorted(v) if k > day]}")
    p = c.get("points") or {}
    if p.get("x"):
        bad = [(x, a, v.get(x)) for x, a in zip(p["x"], p["series"][0]["values"]) if a is not None and (v.get(x) is None or abs(v[x] - a) > 0.51)]
        print(f"   points {len(p['x'])}, differ {len(bad)}: {bad[:5]}")


def main():
    what = sys.argv[1:] or ["daily", "weekly"]
    if "daily" in what:
        for f in sorted(glob.glob("docs/digest/charts/2026-*.json")):
            c = json.load(open(f, encoding="utf-8"))
            if c.get("flag"):
                record(c["date"], c)
            else:
                k = dict(p.split("=", 1) for p in c["series_key"].split("|"))
                p = c["points"]
                watch(c["date"], c["fact"], c["table"], k["entity"], k["variable"].split("+"), p["x"], p["series"][0]["values"], "", c["rendered_at"])


main() if __name__ == "__main__" else None
