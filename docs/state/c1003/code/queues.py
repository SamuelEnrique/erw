"""Chain 1003, /queues: every figure of the page's file (all 80 grid and technology views) counted again from the
request rows of lbnl_interconnection_queue, by the page's stated rules, in polars. No code of the site or the builder is used.
Run: python docs/state/c1003/code/queues.py [input.csv]   (default: the main checkout's table)
"""
import json, sys, datetime as dt
import polars as pl

TAB = sys.argv[1] if len(sys.argv) > 1 else "C:/Users/Shared/Documents/erw/warehouse/output/lbnl_interconnection_queue.csv"
PAGE = "C:/Users/Shared/Documents/erw-c1003/site/data/queues.json"
REG = {"CAISO": "caiso", "ERCOT": "ercot", "ISO-NE": "isone", "MISO": "miso", "NYISO": "nyiso", "PJM": "pjm", "SPP": "spp", "West": "west", "Southeast": "southeast"}
TEC = {"Solar": "solar", "Solar+Battery": "solar_battery", "Battery": "battery", "Wind": "wind", "Offshore Wind": "offshore_wind", "Gas": "gas"}


def load():
    skip = 0
    with open(TAB, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
    d = pl.read_csv(TAB, skip_rows=skip, infer_schema_length=0)
    num = lambda c: pl.col(c).cast(pl.Float64, strict=False)
    day = lambda c: pl.col(c).str.slice(0, 10).str.to_date("%Y-%m-%d", strict=False)
    d = d.with_columns(
        g=pl.col("region").replace_strict(REG, default="?"),
        t=pl.col("type_clean").replace_strict(TEC, default="other"),
        mw=pl.sum_horizontal(num("mw_1").fill_null(0), num("mw_2").fill_null(0), num("mw_3").fill_null(0)),
        cap=num("capacity_mw"), y=num("q_year").cast(pl.Int64), q=day("q_date"), on=day("on_date"), wd=day("wd_date"),
        m1=num("mw_1"), m2=num("mw_2"), m3=num("mw_3"))
    return d.with_columns(mw=pl.when(pl.col("mw") > 0).then(pl.col("mw")).otherwise(0.0),
                          wait=pl.when((pl.col("q_status") == "operational") & (pl.col("on") >= pl.col("q"))).then((pl.col("on") - pl.col("q")).dt.total_days() / 365.25))


ST = {"active": "active", "suspended": "suspended", "operational": "operating", "withdrawn": "withdrawn"}


def view(v):
    rows = v.select("q_status", "mw", "y", "on", "wait").rows()
    years, on, w = {}, {}, {}
    tot = {s: [0, 0.0] for s in ST.values()}
    past = {s: [0, 0.0] for s in ST.values()}
    noyear, allmw = 0, 0.0
    for s, mw, y, o, wait in rows:
        k = ST.get(s)
        allmw += mw
        if k:
            tot[k][0] += 1; tot[k][1] += mw
            if y is not None and 2000 <= y <= 2020:
                past[k][0] += 1; past[k][1] += mw
        if y is None:
            noyear += 1
        else:
            r = years.setdefault(str(y), {f"{a}_{b}": 0 for b in ["entered", *ST.values()] for a in ("requests", "mw")})
            for b in ("entered", k) if k else ("entered",):
                r[f"requests_{b}"] += 1; r[f"mw_{b}"] += mw
        if wait is not None:
            on.setdefault(str(o.year), []).append(wait)

    def med(a):
        a = sorted(a); n = len(a)
        return a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2
    waits = [x for a in on.values() for x in a]
    n, m = sum(p[0] for p in past.values()), sum(p[1] for p in past.values())
    w = dict(total_requests=len(rows), total_mw=allmw, requests_without_year=noyear, total_active_requests=tot["active"][0], total_active_mw=tot["active"][1],
             total_suspended_requests=tot["suspended"][0], total_suspended_mw=tot["suspended"][1], past_requests=n, past_mw=m,
             operating_requests=tot["operating"][0], years_to_operation_n=len(waits))
    if n >= 20:
        for name, ks in (("operating", ["operating"]), ("withdrawn", ["withdrawn"]), ("open", ["active", "suspended"])):
            w[f"past_{name}_share_pct"] = 100 * sum(past[k][0] for k in ks) / n
            if m > 0:
                w[f"past_mw_{name}_share_pct"] = 100 * sum(past[k][1] for k in ks) / m
    if len(waits) >= 5:
        w["median_years_to_operation"] = med(waits)
    return dict(years=years, on={y: dict(on_median_years_to_operation=med(a), on_requests_dated=len(a)) for y, a in on.items() if len(a) >= 5}, whole=w)


def once(d):
    """One row a request: Berkeley Lab's codebook says q_id with entity is unique; 138 pairs repeat. Of a pair, the row
    with a request date, then an operation date, then a county is kept."""
    k = 4 * pl.col("q").is_null().cast(pl.Int8) + 2 * pl.col("on").is_null().cast(pl.Int8) + pl.col("county").is_null().cast(pl.Int8)
    return d.with_columns(k=k).sort("k", maintain_order=True).unique(["lbnl_entity", "q_id"], keep="first", maintain_order=True)


def repeats(d):
    u = once(d)
    print("rows", d.height, "requests", u.height)
    for g in ("us", "nyiso", "southeast", "west"):
        for t in ("all", *TEC.values(), "other"):
            f = lambda x: x.filter((pl.lit(g == "us") | (pl.col("g") == g)) & (pl.lit(t == "all") | (pl.col("t") == t)))
            a, b = view(f(d))["whole"], view(f(u))["whole"]
            if a["operating_requests"] != b["operating_requests"]:
                print(g, t, {k: (round(a[k], 2), round(b[k], 2)) for k in ("operating_requests", "past_requests", "past_operating_share_pct", "past_withdrawn_share_pct", "past_mw_operating_share_pct", "past_mw_withdrawn_share_pct") if k in a})


def main():
    d = load()
    page = json.load(open(PAGE, encoding="utf-8"))
    same = diff = missing = off = 0
    for g in page["grids"]:
        for t in page["techs"]:
            v = d if g == "us" else d.filter(pl.col("g") == g)
            v = v if t == "all" else v.filter(pl.col("t") == t)
            theirs = page["views"].get(f"{g}|{t}")
            if v.height == 0:
                assert theirs is None, (g, t); continue
            mine = view(v)
            a = {("w", k): x for k, x in mine["whole"].items()} | {(p, y, k): x for p in ("years", "on") for y, r in mine[p].items() for k, x in r.items()}
            b = {("w", k): x for k, x in theirs["whole"].items() if "_parts_" not in k} | {(p, y, k): x for p in ("years", "on") for y, r in theirs[p].items() for k, x in r.items()}
            for k in set(a) | set(b):
                if k not in a or k not in b:
                    missing += 1; print("only one side", g, t, k, a.get(k), b.get(k))
                elif abs(a[k] - b[k]) <= (0.051 if "mw" in k[-1] and "share" not in k[-1] else 0.0051):
                    same += 1   # the site's copy holds MW to a tenth
                    if "mw" in k[-1] and "share" not in k[-1] and int(a[k] + 0.5) != int(b[k] + 0.5):
                        off += 1; print("printed one MW off", g, t, k, round(a[k], 2), b[k])
                else:
                    diff += 1; print("DIFFERS", g, t, k, a[k], b[k])
    act = d.filter(pl.col("q_status") == "active")
    print("figures equal", same, "differ", diff, "one side only", missing, "printed one MW off", off)
    for kind in ("Battery", "Solar", "Wind", "Offshore Wind", "Gas", "Other Storage"):
        print("active part", kind, round(sum((act.filter((pl.col(f"type_{i}") == kind) & (pl.col(f"m{i}") > 0))[f"m{i}"].sum() or 0) for i in (1, 2, 3)), 1))
    uns = act.filter(pl.any_horizontal([(pl.col(f"type_{i}") == "Battery") & ~(pl.col(f"m{i}").fill_null(0) > 0) for i in (1, 2, 3)]))
    print("active with an unsized battery part", uns.height, round(uns["mw"].sum(), 1))
    b = uns.filter(pl.col("type_1") == "Battery")
    print("of them the battery's own request, sized in mw_1:", b.height, round(b["mw"].sum(), 1), b["g"].unique().to_list())
    e = uns.filter(pl.col("g") == "ercot")
    print("of them ERCOT's:", e.height, round(e["mw"].sum(), 1))
    print("counts", page["counts"])
    repeats(d)


if __name__ == "__main__":
    main()
