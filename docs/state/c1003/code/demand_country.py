"""Chain 1003, first helper, /demand?view=consumption: an own recount from the warehouse's tables, not from the site's code.
Usage: python docs/state/c1003/code/demand_country.py sales | country
sales:   every figure of the consumption view against eia_retail_sales_monthly and eia_sector_energy_consumption_monthly
country: the figures of the whole-country view (Tennessee, the Carolinas) against eia930_ba_demand_hourly and the forecast tables
"""
import re, sys, json
import polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
P = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/pages/"
num = lambda s: float(s.replace(",", "").replace("+", "").replace("%", "").strip())


def rows(table, cols):
    return pl.scan_csv(O + table + ".csv", comment_prefix="#", infer_schema_length=0).select(cols)


def months(end, n):
    y, m = map(int, end.split("-")); out = []
    for _ in range(n):
        out.append(f"{y:04d}-{m:02d}"); m -= 1
        if m == 0: y, m = y - 1, 12
    return out


def sales():
    t = (rows("eia_retail_sales_monthly", ["entity", "variable", "ts_utc", "value", "unit"]).filter(pl.col("variable") == "retail_sales").collect())
    print("units", t["unit"].unique().to_list(), "newest", t["ts_utc"].max())
    d = {(e.split(":")[2], e.split(":")[3], ts[:7]): float(v) for e, ts, v in zip(t["entity"], t["ts_utc"], t["value"])}
    print("areas", sorted({k[0] for k in d}), "sectors", sorted({k[1] for k in d}))
    cur, prev = months("2026-10", 12), months("2025-10", 12)
    def s(a, sec, w):
        v = [d.get((a, sec, m)) for m in w]
        return None if None in v else sum(v)
    def g(a, sec):
        x, y = s(a, sec, cur), s(a, sec, prev)
        return x, y, (None if x is None or y in (None, 0) else 100 * (x / y - 1))
    S = ["RES", "COM", "IND", "TRA"]
    # are ALL and its parts exclusive, and does US equal the states?
    states = sorted({k[0] for k in d if len(k[0]) == 2 and k[0] != "US"})
    print("n states", len(states))
    for sec in ["ALL"] + S:
        x, y, c = g("US", sec); st = [s(a, sec, cur) for a in states]
        print("US", sec, x, y, None if c is None else round(c, 3), "share", round(100 * x / s("US", "ALL", cur), 3), "sum of states", round(sum(v for v in st if v is not None)), "missing", [a for a, v in zip(states, st) if v is None])
    for w, n in ((cur, "cur"), (prev, "prev")):
        print(n, "sum of sectors less ALL, US", sum(s("US", q, w) for q in S) - s("US", "ALL", w))
        bad = [(a, round(sum(s(a, q, w) or 0 for q in S) - (s(a, "ALL", w) or 0))) for a in states]
        print(n, "states whose sectors do not sum to ALL (over 5 MWh)", [b for b in bad if abs(b[1]) > 5])
    for sec in ("IND", "COM"):
        r = sorted(((g(a, sec)[2], a, g(a, sec)) for a in states if (g(a, sec)[1] or 0) >= 1e6 and g(a, sec)[2] is not None), reverse=True)[:11]
        for c, a, (x, y, _) in r: print(sec, a, round(x), f"{c:+.1f}", round(x - y))
        print("  no total:", [a for a in states if g(a, sec)[2] is None])
    # the page's states table
    txt = [l.strip() for l in open(P + "demand_view_consumption.txt", encoding="utf-8")]
    i = txt.index("Sector shares and growth, by state"); j = txt.index("How to read the table", i)
    from_name = {}
    import csv
    names = dict(zip("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split(),
        "Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming".split(",")))
    from_name = {v: k for k, v in names.items()}
    body = txt[i:j]; n = bad = cells = 0; k = 0
    while k < len(body):
        a = from_name.get(body[k])
        if not a: k += 1; continue
        c = body[k + 1:k + 7]; k += 7; n += 1
        x, y, gr = g(a, "ALL")
        want = [f"{x:,.0f}", ("0.0" if abs(gr) < .05 else f"{gr:+.1f}") + "%"]
        for q in S:
            xx, yy, gg = g(a, q)
            if xx is None: want.append("no data"); continue
            sh = 100 * xx / x
            want.append((f"{sh:.1f}%" if abs(sh) >= .05 else "0.0%") + ("" if gg is None else f" ({'0.0' if abs(gg) < .05 else f'{gg:+.1f}'}%)"))
        for q, h, w in zip(["ALL", "chg"] + S, c, want):
            cells += 1
            if h != w: bad += 1; print("  differs", a, q, "page", repr(h), "mine", repr(w))
    print("states table:", n, "states", cells, "cells", bad, "differ")
    # who has gaps
    for a in states + ["US"]:
        for q in ["ALL"] + S:
            miss = [m for m in prev + cur if (a, q, m) not in d]
            if miss: print("  gap", a, q, miss)
    m = rows("eia_sector_energy_consumption_monthly", ["entity", "variable", "ts_utc", "value"]).collect()
    e = {(x.split(":")[1], ts[:7]): float(v) for x, ts, v in zip(m["entity"], m["ts_utc"], m["value"])}
    print("MER newest", m["ts_utc"].max(), sorted({k[0] for k in e}))
    A, B = months("2026-09", 12), months("2025-09", 12)
    for q in sorted({k[0] for k in e}):
        try: x, y = sum(e[q, z] for z in A), sum(e[q, z] for z in B); print(q, round(x, 2), f"{100 * (x / y - 1):+.1f}")
        except KeyError as er: print(q, "gap", er)
    # electricity bought, TBtu, against the retail sales of the same months (3,412.14 Btu a kWh)
    for q, sec in (("ESICBUS", "IND"), ("ESCCBUS", "COM")):
        print(q, "against retail sales in TBtu", round(sum(e[q, z] for z in A), 2), round(sum(d["US", sec, z] for z in A) * 3.41214e-6, 2))


if __name__ == "__main__":
    {"sales": sales}[sys.argv[1]]()
