"""Chain 1003, slug proposed_b: findings 9 to 16 of docs/reviews/review-2026-12-22-findings.md worked again from the
warehouse tables. Own code; nothing of docs/state/c980 is imported, its figures.json is read only to compare.
Run: python proposed_b.py energy | venezuela | newpower | texas | bill | rigs | netoil | britain | clauses   (or all)
"""
import json, os, sys
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import polars as pl

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
F = json.load(open("C:/Users/Shared/Documents/erw-c1003/docs/state/c980/findings/figures.json", encoding="utf-8"))["figures"]
scan = lambda t: pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)


def series(t, ents, extra=()):
    """{entity: {yyyy-mm(-dd): value}}, refusing two rows of one key."""
    d = scan(t).filter(pl.col("entity").is_in(ents)).select("entity", "ts_utc", "value", *extra).collect()
    out = {e: {} for e in ents}
    for e, ts, v, *_ in d.iter_rows():
        k = ts[:10]
        assert k not in out[e], ("double row", e, k)
        if v not in (None, ""):
            out[e][k] = float(v)
    return out


def compare(name, mine, theirs, nd):
    bad = [(k, round(mine[k], nd + 1) if k in mine and mine[k] is not None else None, theirs[k]) for k in theirs
           if (mine.get(k) is None) != (theirs[k] is None) or (theirs[k] is not None and abs(mine[k] - theirs[k]) > 0.5000001 * 10 ** -nd + 1e-9)]
    print(f"  {name}: {len(theirs)} points, {len(theirs) - len(bad)} agree", bad[:12])


def years(m, need=12, months=None):
    y = {}
    for k, v in m.items():
        if months is None or int(k[5:7]) <= months:
            y.setdefault(k[:4], []).append(v)
    return {a: b for a, b in y.items() if len(b) == (months or need)}


def energy():
    names = {"total": "TETCBUS", "fossil": "FFTCBUS", "nuclear": "NUETBUS", "renewable": "RETCBUS", "net_electricity": None, "wind": "WYTCBUS", "solar": "SOTCBUS", "hydro": "HVTCBUS",
             "production": "TEPRBUS", "imports": "TEIMBUS", "exports": "TEEXBUS", "stock": "TEAJBUS", "coal": "CLTCBUS", "gas": "NNTCBUS", "oil": "PMTCBUS"}
    s = series("eia_primary_energy_monthly", ["eia:" + v for v in names.values() if v])
    y = {n: {a: sum(b) / 1000 for a, b in years(s["eia:" + v]).items()} for n, v in names.items() if v}
    compare("energy a year", y["total"], F["energy"], 1)
    for a in ("2000", "2007", "2020", "2024", "2025"):
        print(a, {n: round(y[n][a], 3) for n in y if a in y[n]}, "identity gap", round(y["production"][a] + y["imports"][a] - y["exports"][a] + y["stock"][a] - y["total"][a], 4))
    t = y["total"]; since = {a: v for a, v in t.items() if a >= "2000"}
    print("since 2000: most", max(since, key=since.get), "least", min(since, key=since.get), "| years above 2000:", [a for a in since if since[a] > t["2000"]])
    m = s["eia:TETCBUS"]; r = sorted(m)
    print("newest month", r[-1], "12 months to it", round(sum(m[k] for k in r[-12:]) / 1000, 3), "| Jan-Sep 2000, 2025, 2026", [round(sum(v for k, v in m.items() if k[:4] == a and int(k[5:7]) <= 9) / 1000, 3) for a in ("2000", "2025", "2026")])


def venezuela():
    d = scan("eia_crude_imports_by_country").select("entity", "variable", "unit", "node", "geo", "ts_utc", "value", "retrieved_at", "vintage").collect()
    cols = d.group_by("variable", "unit").len(); print(cols)
    g = d.filter(pl.col("node").str.contains("(?i)venezuela|saudi|canada") | pl.col("entity").str.contains("VE|SA|CA"))
    print(g.group_by("entity", "node", "geo").agg(pl.len(), pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b"), pl.col("retrieved_at").max().alias("r")))
    s = series("eia_crude_imports_by_country", ["eia:MCRIMUSVE2", "eia:MCRIMUSSA2", "eia:MCRIMUSCA2"])
    ve, sa, ca = (s["eia:MCRIMUS%s2" % c] for c in ("VE", "SA", "CA"))
    th = F["venezuela"]
    compare("Venezuela", {k[:7]: v for k, v in ve.items()}, dict(zip(th["months"], th["venezuela"])), 0)
    compare("Saudi Arabia", {k[:7]: v for k, v in sa.items()}, dict(zip(th["months"], th["saudi"])), 0)
    k = "2026-09-01"; print("Sep 2026 ve sa ca", ve[k], sa[k], ca[k], "ratio", ve[k] / sa[k], "canada/ve", ca[k] / ve[k], "newest", max(ve), max(sa))
    ahead = [m for m in sorted(ve) if m in sa and ve[m] > sa[m]]; print("months ahead", len(ahead), "before Apr 2026:", len([m for m in ahead if m < "2026-04"]), ahead[-9:], ahead[:3])
    print("months where Saudi has no row since 1990", [m for m in sorted(ve) if m not in sa and m > "1990"], "| Venezuela none", [m for m in sorted(sa) if m not in ve and m > "2018"])
    for a, n in (("2025", 12), ("2026", 9)):
        kk = [f"{a}-{i:02d}-01" for i in range(1, n + 1)]; print(a, "mean kb/d ve, sa (missing as 0)", [round(sum(x.get(i, 0) for i in kk) / n) for x in (ve, sa)])


def newpower():
    d = scan("eia860m_operating_generators").select("entity_id", "status", "status_date", "capacity_mw", "net_summer_mw", "technology", "technology_group", "state", "vintage", "prime_mover").collect()
    assert d["entity_id"].n_unique() == d.height, "double unit"
    print("vintage", d["vintage"].unique().to_list(), d.height, d.group_by("status").len().to_dicts())
    d = d.with_columns(pl.col("capacity_mw").cast(pl.Float64), pl.col("net_summer_mw").cast(pl.Float64, strict=False))
    y = d.filter(pl.col("status_date").str.starts_with("2026"))
    print(y.group_by(pl.col("status_date").str.slice(0, 7)).agg(pl.col("capacity_mw").sum(), pl.len()).sort("status_date"))
    for last in (10, 11):
        z = y.filter(pl.col("status_date").str.slice(5, 2).cast(pl.Int32) <= last); tot = z["capacity_mw"].sum()
        g = dict(z.group_by("technology_group").agg(pl.col("capacity_mw").sum() / 1000).iter_rows())
        new = sum(g.get(x, 0) for x in ("solar", "wind", "storage")); print("to month", last, "total", round(tot / 1000, 2), {a: round(b, 3) for a, b in sorted(g.items())}, "solar+wind+storage", round(new, 2), round(100 * new / tot * 1000, 2), "gas %", round(100 * g["natural_gas"] / tot * 1000, 2))
        if last == 10: compare("GW", g, F["newpower"]["gw_2026"], 2)
        ns = dict(z.group_by("technology_group").agg(pl.col("net_summer_mw").sum() / 1000).iter_rows()); print("   net summer share", round(100 * sum(ns.get(x, 0) for x in ("solar", "wind", "storage")) / sum(ns.values()), 2))
    print(y.group_by("technology", "technology_group").agg(pl.col("capacity_mw").sum(), pl.len()).sort("capacity_mw", descending=True))
    print("PR or HI/AK MW", y.filter(pl.col("state").is_in(["PR", "HI", "AK"])).group_by("state").agg(pl.col("capacity_mw").sum()).to_dicts())
    for a in range(2019, 2026):
        z = d.filter(pl.col("status_date").str.starts_with(str(a))); print(a, round(z["capacity_mw"].sum() / 1000, 1), "solar wind storage share", round(100 * z.filter(pl.col("technology_group").is_in(["solar", "wind", "storage"]))["capacity_mw"].sum() / z["capacity_mw"].sum(), 1))


def texas():
    d = scan("eia_state_generation_monthly").filter(pl.col("ts_utc").str.starts_with("2025") | pl.col("ts_utc").str.starts_with("2026")).select("entity", "geo", "variable", "unit", "ts_utc", "value").collect()
    d = d.with_columns(pl.col("value").cast(pl.Float64), pl.col("entity").str.split(":").list.get(-1).alias("fuel"), pl.col("entity").str.split(":").list.get(-2).alias("st"))
    assert d.select("entity", "variable", "ts_utc").is_duplicated().sum() == 0
    print(d["fuel"].unique().to_list(), d["unit"].unique().to_list(), "newest", d["ts_utc"].max())
    p = d.filter(pl.col("ts_utc").str.starts_with("2025")).group_by("st", "fuel").agg(pl.col("value").sum() / 1e6, pl.len().alias("n"))
    v = {(a, b): c for a, b, c, n in p.iter_rows()}; n = {(a, b): c for a, b, _, c in p.iter_rows()}
    for st in ("TX", "CA", "IA", "OK", "IL", "FL", "KS", "AZ", "NM", "US"):
        print(st, {f: (round(v[a, f], 2), n[a, f]) for a, f in sorted(v) if a == st})
    G = lambda s, f: v.get((s, f), 0.0)
    utility = {s: G(s, "WND") + G(s, "SUN") for s in {a for a, _ in v}}; roofs = {s: utility[s] + G(s, "DPV") for s in utility}
    compare("wind and large solar", utility, F["texas"]["twh_2025"], 1); compare("with rooftops", roofs, F["texas"]["with_roofs"], 1)
    top = sorted((s for s in roofs if len(s) == 2 and s not in ("US", "DC", "PR")), key=lambda s: -roofs[s])[:9]; print("ranking with rooftops", [(s, round(roofs[s], 1)) for s in top])
    for s in ("TX", "CA"):
        print(s, "share, large plants only", round(100 * utility[s] / G(s, "ALL"), 2), "| with rooftops in both", round(100 * roofs[s] / (G(s, "ALL") + G(s, "DPV")), 2))
    print("ratio with rooftops", roofs["TX"] / roofs["CA"], "without", utility["TX"] / utility["CA"])
    q = d.filter(pl.col("ts_utc").str.starts_with("2026") & pl.col("st").is_in(["TX", "CA"]) & pl.col("fuel").is_in(["WND", "SUN", "DPV", "ALL"])).group_by("st", "fuel").agg(pl.col("value").sum() / 1e6, pl.len()).sort("st", "fuel"); print(q.to_dicts())


def cpi():
    d = scan("eia_steo_forecasts").filter((pl.col("entity") == "eia_steo:CICPIUS") & (pl.col("freq") == "P1M")).select("ts_utc", "value", "vintage", "x_kind", "node").collect()
    vs = sorted(d["vintage"].unique().to_list()); print("CPI vintages", vs)
    out = {}
    for ts, v, vin, kind, _ in d.sort("vintage").iter_rows(): out[ts[:7]] = (float(v), kind, vin[:10])
    return out


def bill():
    d = scan("eia_retail_sales_monthly").filter(pl.col("entity").str.contains("US:RES")).select("entity", "variable", "unit", "ts_utc", "value").collect()
    p = scan("eia_retail_electricity_prices").filter(pl.col("entity").str.contains("US:RES")).select("entity", "variable", "unit", "ts_utc", "value").collect()
    print(d.group_by("entity", "variable", "unit").agg(pl.len(), pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b")), p.group_by("entity", "variable", "unit").agg(pl.len(), pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b")))
    get = lambda x, var: {ts[:7]: float(v) for ts, v, w in x.select("ts_utc", "value", "variable").iter_rows() if var in w and v}
    sales, cust, price = get(d, "sales"), get(d, "customers"), get(p, "price"); C = cpi()
    u = d.filter(pl.col("variable").str.contains("sales"))["unit"][0]; print("sales unit", u, sales["2026-09"], cust["2026-09"], price["2026-09"], "CPI", {k: C.get(k) for k in ("2025-09", "2025-10", "2025-11", "2026-08", "2026-09", "2026-10")})
    base = sum(C[f"2026-{m:02d}"][0] for m in range(1, 10)) / 9
    real, paid, use, rp, ann = {}, {}, {}, {}, {}
    for y in range(2008, 2027):
        k = [f"{y}-{m:02d}" for m in range(1, 10)]
        mwh = sum(sales[i] for i in k); c = sum(cust[i] for i in k)
        paid[str(y)] = sum(sales[i] * price[i] for i in k) / c
        real[str(y)] = sum(sales[i] * price[i] * base / C[i][0] for i in k) / c
        use[y] = 1000 * mwh / c; rp[y] = 100 * sum(sales[i] * price[i] * base / C[i][0] for i in k) / mwh / 1000
        # second way: whole window's bill over the window's mean index
        ann[y] = paid[str(y)] * base / (sum(C[i][0] for i in k) / 9)
    compare("bill in 2026 dollars", real, F["bill"]["jan_sep_2026_dollars"], 1); compare("bill as paid", paid, F["bill"]["jan_sep_as_paid"], 1)
    for y in (2008, 2010, 2015, 2021, 2023, 2025, 2026): print(y, "real", round(real[str(y)], 2), "by mean index", round(ann[y], 2), "paid", round(paid[str(y)], 2), "kWh", round(use[y], 1), "real c/kWh", round(rp[y], 3))
    mon = {str(y): sum(sales[f"{y}-{m:02d}"] * price[f"{y}-{m:02d}"] / cust[f"{y}-{m:02d}"] * base / C[f"{y}-{m:02d}"][0] for m in range(1, 10)) / 9 for y in range(2008, 2027)}
    monp = {str(y): sum(sales[f"{y}-{m:02d}"] * price[f"{y}-{m:02d}"] / cust[f"{y}-{m:02d}"] for m in range(1, 10)) / 9 for y in range(2008, 2027)}
    compare("plain mean of nine monthly bills, 2026 dollars", mon, F["bill"]["jan_sep_2026_dollars"], 1); compare("the same as paid", monp, F["bill"]["jan_sep_as_paid"], 1)
    print("years above 2026 in 2026 dollars", [a for a in real if real[a] > real["2026"]], "highest", max(real, key=real.get), "lowest", min(real, key=real.get))
    r = real; print("2026 on 2021 %", 100 * (r["2026"] / r["2021"] - 1), "on 2010 %", 100 * (r["2026"] / r["2010"] - 1), "use on 2010", 100 * (use[2026] / use[2010] - 1), "price on 2010", 100 * (rp[2026] / rp[2010] - 1))
    print("real price a kWh by year", {y: round(v, 2) for y, v in rp.items()})
    ks = sorted(set(sales) & set(cust) & set(price) & set(C)); kk = [k for k in ks if k <= "2026-09"][-12:]; print("last 12 months with an index", kk[0], kk[-1])


def rigs():
    s = series("eia_drilling_monthly", ["eia_drilling:E_ERTRRO_XR0_NUS_C", "eia_drilling:E_ERTRR0_XR0_NUS_C", "eia_drilling:E_ERTRRG_XR0_NUS_C"])
    oil = {a: sum(b) / 12 for a, b in years(s["eia_drilling:E_ERTRRO_XR0_NUS_C"]).items()}; al = {a: sum(b) / 12 for a, b in years(s["eia_drilling:E_ERTRR0_XR0_NUS_C"]).items()}
    d = scan("eia_crude_production_state_monthly").filter((pl.col("variable") == "field_production") & pl.col("entity").str.contains("NUS")).select("entity", "node", "ts_utc", "value").collect(); print(d.select("entity", "node").unique().to_dicts())
    m = {ts[:10]: float(v) for _, _, ts, v in d.iter_rows()}; assert len(m) == d.height
    import calendar
    pr = {a: sum(b) / (366 if calendar.isleap(int(a)) else 365) / 1000 for a, b in years(m).items()}
    compare("oil rigs", oil, F["rigs"]["rigs"], 0); compare("crude", pr, F["rigs"]["oil"], 2)
    print("2014, 2025 rigs", oil["2014"], oil["2025"], 100 * (oil["2025"] / oil["2014"] - 1), "oil", pr["2014"], pr["2025"], 100 * (pr["2025"] / pr["2014"] - 1), "all rigs", al["2014"], al["2025"], 100 * (al["2025"] / al["2014"] - 1))
    print("years with more oil rigs than 2014", [a for a in oil if oil[a] >= oil["2014"]], "newest", sorted(s["eia_drilling:E_ERTRRO_XR0_NUS_C"].items())[-4:], sorted(m)[-1])


def netoil():
    s = series("eia_petroleum_trade_weekly", ["eia:" + x for x in ("WTTIMUS2", "WTTEXUS2", "WCRIMUS2", "WCREXUS2", "WRPIMUS2", "WRPEXUS2")]); g = lambda x: s["eia:" + x]
    print("weeks where total is not crude plus products", len([k for k in g("WTTIMUS2") if abs(g("WTTIMUS2")[k] - g("WCRIMUS2").get(k, 0) - g("WRPIMUS2").get(k, 0)) > 1.5 or abs(g("WTTEXUS2")[k] - g("WCREXUS2").get(k, 0) - g("WRPEXUS2").get(k, 0)) > 1.5]))
    def net(i, e, upto="9999"):
        y = {}
        for k in g(i):
            if k in g(e) and k <= upto: y.setdefault(k[:4], []).append((g(i)[k] - g(e)[k]) / 1000)
        return {a: sum(b) / len(b) for a, b in y.items()}, {a: len(b) for a, b in y.items()}
    n, c = net("WTTIMUS2", "WTTEXUS2", "2026-12-11"); compare("net, to 11 December", n, F["netoil"]["net"], 2); print(c)
    q, _ = net("WCRIMUS2", "WCREXUS2", "2026-12-11"); compare("crude net", q, F["netoil"]["crude_net"], 2)
    n2, c2 = net("WTTIMUS2", "WTTEXUS2"); q2, _ = net("WCRIMUS2", "WCREXUS2"); print("to newest week", max(g("WTTIMUS2")), n2["2026"], c2["2026"], "crude", q2["2026"], "products", net("WRPIMUS2", "WRPEXUS2")[0]["2026"])
    print("last four weeks", [(k, round((g("WTTIMUS2")[k] - g("WTTEXUS2")[k]) / 1000, 2), round((g("WCRIMUS2")[k] - g("WCREXUS2")[k]) / 1000, 2)) for k in sorted(g("WTTIMUS2"))[-4:]], "peak year", max(n, key=n.get))


def britain():
    d = scan("desnz_uk_electricity_quarterly").filter(pl.col("variable") == "generated").select("x_generator_type", "x_fuel", "ts_utc", "value", "geo", "x_provisional").collect().with_columns(pl.col("value").cast(pl.Float64) / 1e6)
    print(d.group_by("x_generator_type").agg(pl.col("x_fuel").unique()).to_dicts())
    a = d.filter(pl.col("x_generator_type") == "All generating companies"); y = {}
    for t, f, ts, v, *_ in a.iter_rows(): y.setdefault((f, ts[:4]), []).append(v)
    full = {k: sum(v) for k, v in y.items() if len(v) == 4}; fuels = sorted({f for f, _ in full}); print(fuels)
    for yy in ("2012", "2024", "2025"): print(yy, {f: round(full[f, yy], 3) for f in fuels if (f, yy) in full})
    print("coal by quarter", [(ts[:7], v, t) for t, f, ts, v, *_ in d.sort("ts_utc").iter_rows() if "oal" in f and ts >= "2024-04"])
    tot = next(f for f in fuels if "total" in f.lower() and "wind" not in f.lower()); print("total row", tot)
    yrs = sorted({b for a_, b in full if a_ == tot}); sh = lambda f: {b: 100 * full[f, b] / full[tot, b] for b in yrs if (f, b) in full}
    for nm, key in (("coal", "coal"), ("gas", "gas"), ("bioenergy", "bioenergy")):
        f = [x for x in fuels if key in x.lower() and "total" not in x.lower()]; print(nm, f); compare(nm, sh(f[0]), F["britain"][nm], 1); print({b: round(v, 2) for b, v in sh(f[0]).items() if b in ("1998", "2006", "2012", "2025")})


def clauses():
    """What the notes say beside the headline, and what they leave out."""
    # 9: the same years with hydro, wind, sun and geothermal power counted at the heat a fossil plant would need
    s = series("eia_primary_energy_monthly", ["eia:" + x for x in ("TETCBUS", "WYTCBUS", "SOTCBUS", "HVTCBUS", "GETCBUS")])
    g = lambda e, a: sum(v for k, v in s["eia:" + e].items() if k[:4] == a) / 1000
    for a, rates in (("2000", (10201,)), ("2025", (8500, 8700, 8900))):  # EIA's fossil heat rate, Btu a kWh; 2025 as a range
        ren = sum(g(e, a) for e in ("WYTCBUS", "SOTCBUS", "HVTCBUS")); print("energy", a, "as published", round(g("TETCBUS", a), 2), "with fossil heat rate (geothermal left as is)", [round(g("TETCBUS", a) + ren * (r / 3412 - 1), 1) for r in rates])
    # 11: energy by kind at usual capacity factors, batteries left out
    d = scan("eia860m_operating_generators").filter(pl.col("status_date").str.starts_with("2026")).select("technology", "technology_group", "capacity_mw").collect().with_columns(pl.col("capacity_mw").cast(pl.Float64))
    w = {k: v for k, v in d.group_by("technology_group").agg(pl.col("capacity_mw").sum()).iter_rows()}; cc = d.filter(pl.col("technology") == "Natural Gas Fired Combined Cycle")["capacity_mw"].sum(); ot = w["natural_gas"] - cc
    for name, sun, wind, c1, c2 in (("usual", .235, .34, .58, .14), ("all gas at 60 percent", .235, .34, .60, .60)):
        r = w["solar"] * sun + w["wind"] * wind; print("solar and wind share of the energy,", name, round(100 * r / (r + cc * c1 + ot * c2), 1))
    # 15: how much of the balance is gas liquids (propane, ethane, butane), monthly figures of EIA
    e = ["eia_petroleum_snd:" + x for x in ("MTTEXUS2", "MTTIMUS2", "MNGEXUS2", "MNGIMUS2", "MCREXUS2", "MCRIMUS2", "M_EPLLEA_EEX_NUS-Z00_2")]; q = series("eia_petroleum_snd_monthly", e); print({x: len(q[x]) for x in e})
    import calendar
    def mean(x, y, upto=12):
        t = [(v, calendar.monthrange(int(k[:4]), int(k[5:7]))[1]) for k, v in q["eia_petroleum_snd:" + x].items() if k[:4] == y and int(k[5:7]) <= upto]; return sum(v * n for v, n in t) / sum(n for _, n in t) / 1000
    for y in ("2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026"):
        t = mean("MTTIMUS2", y) - mean("MTTEXUS2", y); h = mean("MNGIMUS2", y) - mean("MNGEXUS2", y); print("net bought", y, "all", round(t, 2), "gas liquids", round(h, 2), "without gas liquids", round(t - h, 2), "(2026: January to July)" if y == "2026" else "")
    # 14: this year so far
    m = {ts[:10]: float(v) for ts, v in scan("eia_crude_production_state_monthly").filter((pl.col("variable") == "field_production_per_day") & (pl.col("entity") == "eia_crude_production:NUS:MCRFPUS")).select("ts_utc", "value").collect().iter_rows()}
    print("crude 2026, months held", {k[:7]: v for k, v in m.items() if k >= "2026"})
    # 16: what Britain bought from abroad
    print("interconnector table", scan("desnz_uk_interconnector_flows_annual").select("entity", "variable", "unit", "node").unique().collect().rows()[:24])


if __name__ == "__main__":
    for w in (["energy", "venezuela", "newpower", "texas", "bill", "rigs", "netoil", "britain", "clauses"] if sys.argv[1:] in ([], ["all"]) else sys.argv[1:]):
        print("=====", w); globals()[w]()
