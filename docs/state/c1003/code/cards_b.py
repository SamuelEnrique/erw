"""Chain 1003, slug cards_b: seven of Research's cards worked again from the warehouse tables. Own code; nothing of the
cards' builders is imported. Run: python cards_b.py extract | peak | below | solar | flows | swing | siting   (one part at a time)

Reads warehouse/output of the main checkout with polars, only the columns and rows needed. Compares with
site/data/findings/<card>.json (computed 25 December 2026, 01:17 UTC). No figure of a held grid is read or printed.
"""
import json
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import numpy as np
import pandas as pd
import polars as pl

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
ROOT = "C:/Users/Shared/Documents/erw-c1003/"
TMP = ROOT + "runs/c1003/tmp/cards_b/"
os.makedirs(TMP, exist_ok=True)
ERCOT = {"HB_WEST": "ercot_west", "HB_HOUSTON": "ercot_houston", "HB_NORTH": "ercot_north", "HB_SOUTH": "ercot_south", "HB_HUBAVG": "avg"}
TZ = {"ercot": "America/Chicago", "caiso": "America/Los_Angeles", "spp": "America/Chicago"}
TALLY = {}


def scan(t):
    return pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0)


def card(name):
    return json.load(open(ROOT + "site/data/findings/" + name + ".json", encoding="utf-8"))


def same(name, what, mine, theirs, tol=1e-6):
    ok = (mine is None and theirs is None) or (mine is not None and theirs is not None and abs(mine - theirs) <= tol * max(1.0, abs(theirs)))
    t = TALLY.setdefault(name, [0, 0])
    t[0] += 1
    t[1] += ok
    if not ok:
        print("  DIFFERS", name, what, "mine", mine, "card", theirs)


def tally():
    for k, (n, ok) in TALLY.items():
        print(f"{k}: {n} compared, {ok} agree, {n - ok} differ")


# ------------------------------------------------------------ prices
def extract():
    c = ["ts_utc", "value", "node"]
    eh, oh = list(ERCOT), ["TH_SP15_GEN-APND", "SPPNORTH_HUB"]
    rt = pl.col("market").is_in(["ercot_rtm", "caiso_rtm", "spp_rtm"])
    parts = [scan("ercot_all_hub_prices_history").filter(pl.col("node").is_in(eh) & rt).select(c).with_columns(src=pl.lit(0)).collect(engine="streaming"),
             scan("iso_hub_prices_history").filter(pl.col("node").is_in(oh) & rt).select(c).with_columns(src=pl.lit(0)).collect(engine="streaming"),
             scan("iso_rtm_hub_prices").filter(pl.col("node").is_in(eh + oh) & rt).select(c).with_columns(src=pl.lit(1)).collect(engine="streaming")]
    d = pl.concat(parts).with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").alias("t"))
    two = d.group_by(["node", "t"]).agg(pl.len().alias("n"), (pl.col("value").max() - pl.col("value").min()).alias("gap"))
    print("intervals in both tables:", two.filter(pl.col("n") > 1).height, " of them with two values:", two.filter(pl.col("gap") > 0.005).height)
    d = d.sort(["node", "t", "src"]).unique(["node", "t"], keep="first").select(["node", "t", "value"])
    d.write_parquet(TMP + "rt.parquet")
    print(d.group_by("node").agg(pl.len(), pl.col("t").min().alias("a"), pl.col("t").max().alias("b")))


def hours(node, tz, last_day):
    d = pl.read_parquet(TMP + "rt.parquet").filter(pl.col("node") == node)
    d = d.with_columns(pl.col("t").dt.convert_time_zone(tz).alias("loc"), pl.col("t").dt.truncate("1h").alias("h"))
    d = d.with_columns(pl.col("loc").dt.date().cast(pl.String).alias("day")).filter((pl.col("day") >= "2019-01-01") & (pl.col("day") <= last_day))
    return d, d.group_by("h").agg(pl.col("value").mean(), pl.col("value").max().alias("top"), pl.len().alias("n"), pl.col("day").first(), pl.col("loc").min().dt.hour().alias("hr")).sort("h")


def peak():
    A, B = card("peak_hour_moved"), card("peak_hour_grids")
    P = {p["grid"]: p for p in B["chart"]["panels"]}
    for g, node, last in (("ercot", "HB_HUBAVG", "2026-12-23"), ("caiso", "TH_SP15_GEN-APND", "2026-12-23"), ("spp", "SPPNORTH_HUB", "2026-12-22")):
        d, h = hours(node, TZ[g], last)
        print("==", g, "intervals", d.height, "hours not of four intervals", h.filter(pl.col("n") != 4).height)
        nh = h.group_by("day").len()
        print("   days", nh.height, "days not of 24 hours", nh.filter(pl.col("len") != 24).height, "days under 20", nh.filter(pl.col("len") < 20).height)
        top = h.sort(["value", "h"], descending=[True, False]).group_by("day", maintain_order=True).first().sort("day").with_columns(pl.col("day").str.slice(0, 4).alias("y"))
        ties = h.join(top.select("day", pl.col("value").alias("m")), on="day").filter(pl.col("value") == pl.col("m")).group_by("day").len().filter(pl.col("len") > 1).height
        print("   days whose dearest hour is tied", ties)
        for (y,), q in sorted(top.group_by(["y"])):
            hr = q["hr"].to_numpy()
            n = len(hr)
            ev, mid, med = float(((hr >= 17) & (hr <= 21)).mean() * 100), float(((hr >= 10) & (hr <= 15)).mean() * 100), float(np.median(hr))
            c = np.bincount(hr, minlength=24) / n * 100
            night, morn = c[[22, 23, 0, 1, 2, 3, 4]].sum(), c[5:10].sum()
            print(f"   {y} n {n} evening {ev:.2f} midday {mid:.2f} median {med} mode {c.argmax()} ({c.max():.2f}) night 22-04 {night:.1f} morning 5-9 {morn:.1f}")
            i = int(y) - 2019
            pan = P[g]
            same("peak_hour_grids", (g, y, "evening"), ev, pan["values"]["share_evening_pct"][i])
            same("peak_hour_grids", (g, y, "midday"), mid, pan["values"]["share_midday_pct"][i])
            same("peak_hour_grids", (g, y, "median"), med, pan["values"]["median_peak_hour"][i])
            same("peak_hour_grids", (g, y, "days"), n, pan["days"][i])
            for name, sers in (("peak_hour_grids", pan["single"]["series"]), ("peak_hour_moved", A["chart"]["series"])):
                for s in sers:
                    if s["name"].split(" (")[0] == f"{g.upper()} {y}":
                        for k in range(24):
                            same(name, (s["name"], k), float(c[k]), s["values"][k])
            for tag in ("first", "last", "this"):
                for name, N in (("peak_hour_grids", B["numbers"]), ("peak_hour_moved", A["numbers"])):
                    if N.get(f"{g}_{tag}_year") == int(y):
                        for k, v in (("median_hour", med), ("evening_pct", ev), ("midday_pct", mid), ("days", n), ("modal_hour", int(c.argmax())), ("modal_pct", float(c.max()))):
                            same(name, (g, y, tag, k), v, N[f"{g}_{tag}_{k}"])
        # the same span of every year, and by season
        cut = last[5:]
        s = top.filter(pl.col("day").str.slice(5) <= cut)
        print("   1 January to", cut, [(y, x.height, round(float(x["hr"].is_between(17, 21).mean() * 100), 1)) for (y,), x in sorted(s.group_by(["y"]))])
        # how large the day's margin is: hour 0 days
        z = top.filter(pl.col("hr") == 0)
        zz = h.filter(pl.col("day").is_in(z["day"].to_list()))
        sec = zz.filter(pl.col("hr") != 0).group_by("day").agg(pl.col("value").max().alias("second"))
        z = z.join(sec, on="day").with_columns((pl.col("value") - pl.col("second")).alias("lead"))
        if g == "caiso":
            q = d.with_columns((pl.col("loc").dt.replace_time_zone(None) - pl.duration(hours=12)).alias("s")).with_columns(pl.col("s").dt.date().alias("sd"), pl.col("s").dt.hour().alias("sh"))
            q = q.group_by(["sd", "sh"]).agg(pl.col("value").mean()).sort(["value", "sh"], descending=[True, False]).group_by("sd", maintain_order=True).first()
            for (y,), x in sorted(q.with_columns(pl.col("sd").dt.year().alias("y")).group_by(["y"])):
                print("   a day from noon to noon", y, "median dearest hour", (float(np.median(x["sh"].to_numpy())) + 12) % 24)
            print("   hour-0 days by month", z.with_columns(pl.col("day").str.slice(0, 7).alias("m")).group_by("m").len().sort("m").rows())
            print("   lead of hour 0 over the next hour: median", z["lead"].median(), " days led by under 5 dollars", z.filter(pl.col("lead") < 5).height, "of", z.height)
    tally()


# ------------------------------------------------------------ hours below zero
def below():
    C = card("negative_prices_west")
    ser = {s["name"]: s for s in C["chart"]["series"]}
    N = C["numbers"]
    for node, key, words, last in (("HB_WEST", "ercot_west", "ERCOT West", "2026-12-23"), ("HB_HOUSTON", "ercot_houston", "ERCOT Houston", "2026-12-23"), ("HB_NORTH", "ercot_north", "ERCOT North", "2026-12-23"),
                                   ("HB_SOUTH", "ercot_south", "ERCOT South", "2026-12-23"), ("SPPNORTH_HUB", "spp_north", "SPP North", "2026-12-22")):
        d, h = hours(node, "America/Chicago", last)
        same("negative_prices_west", (key, "n_intervals"), d.height, C["meta"]["spans"][key]["n_intervals"])
        print("==", words, "first interval's local day", d["day"].min(), "intervals", d.height, "| the card's first day", C["meta"]["spans"][key]["first"])
        yh = h.with_columns(pl.col("day").str.slice(0, 4).alias("y"))
        yd = d.with_columns(pl.col("day").str.slice(0, 4).alias("y"))
        for (y,), q in sorted(yh.group_by(["y"])):
            neg, n = q.filter(pl.col("value").round(6) < 0).height, q.height   # a mean of exactly zero is not below zero
            iv = yd.filter((pl.col("y") == y) & (pl.col("value") < 0)).height
            i = int(y) - 2019
            same("negative_prices_west", (key, y), neg, ser[words]["values"][i])
            same("negative_prices_west", (key, y, "hours"), n, ser[words]["hours"][i])
            for tag, yy in (("first", "2019"), ("last", "2025"), ("this", "2026")):
                if y == yy:
                    same("negative_prices_west", (key, y, "share"), 100 * neg / n, N[f"{key}_{tag}_share"])
                    same("negative_prices_west", (key, y, "intervals"), iv, N[f"{key}_{tag}_intervals"])
            print(f"   {y}: {neg} of {n} hours ({100 * neg / n:.2f}%), {iv} intervals, zero exactly {q.filter(pl.col('value') == 0).height}, days held {q['day'].n_unique()}")
        w = yh.filter(pl.col("value").round(6) < 0).with_columns(pl.col("day").str.slice(5).alias("md")).filter(pl.col("md") <= last[5:])
        print("   1 January to", last[5:], w.group_by("y").len().sort("y").rows())
    tally()

# ------------------------------------------------------------ solar fleet
def solar():
    c = ["entity_id", "balancing_authority", "state", "technology", "nameplate_mw", "net_summer_mw", "eia_status", "operating_year", "operating_month", "vintage"]
    op = scan("eia860m_operating_generators").select(c).filter(pl.col("technology").str.contains("(?i)solar")).collect().to_pandas()
    rt = scan("eia860m_retired_generators_all").select([*c, "retirement_date"]).filter(pl.col("technology").str.contains("(?i)solar")).collect().to_pandas()
    print("vintage", set(op.vintage), set(rt.vintage), "technologies", op.technology.value_counts().to_dict(), "| doubled ids", op.entity_id.duplicated().sum(), "| ids in both lists", len(set(op.entity_id) & set(rt.entity_id)))
    for f in (op, rt):
        f["mw"] = pd.to_numeric(f.nameplate_mw)
        f["y"] = pd.to_numeric(f.operating_year)
        f["m"] = pd.to_numeric(f.operating_month)
    rt["ry"] = pd.to_numeric(rt.retirement_date.str[:4])
    B = card("peak_hour_grids")
    P = {p["grid"]: p for p in B["chart"]["panels"]}
    for g, ba in (("ercot", "ERCO"), ("caiso", "CISO"), ("spp", "SWPP")):
        o, r = op[(op.balancing_authority == ba) & (op.technology == "Solar Photovoltaic")], rt[(rt.balancing_authority == ba) & (rt.technology == "Solar Photovoltaic")]
        print("==", g, "status", o.groupby("eia_status").mw.sum().round(0).to_dict(), "units in 2026 by month", o[o.y == 2026].groupby("m").mw.sum().round(0).to_dict())
        for i, y in enumerate(range(2019, 2027)):
            mine = o[o.y <= y].mw.sum() + r[(r.y <= y) & (r.ry > y)].mw.sum()
            th = P[g]["fleet"][i]
            print("  ", y, round(mine, 1), "card", th, "retired part", round(r[(r.y <= y) & (r.ry > y)].mw.sum(), 1), "to August 2026" if y == 2026 else "", round(o[(o.y < 2026) | (o.m <= 8)].mw.sum(), 1) if y == 2026 else "")
            if th is not None:
                same("peak_hour_grids", (g, y, "solar"), mine, th)
    same("peak_hour_moved", "ercot 2019 solar", op[(op.balancing_authority == "ERCO") & (op.technology == "Solar Photovoltaic") & (op.y <= 2019)].mw.sum() + rt[(rt.balancing_authority == "ERCO") & (rt.y <= 2019) & (rt.ry > 2019) & (rt.technology == "Solar Photovoltaic")].mw.sum(), card("peak_hour_moved")["numbers"]["ercot_first_solar_mw"])
    tally()

# ------------------------------------------------------------ flows in the storm
REG = {"cal", "car", "cent", "fla", "mida", "midw", "ne", "nw", "ny", "se", "sw", "ten", "tex", "us48", "can", "mex"}


def span(a, n):
    return [str(x.date()) for x in pd.date_range(a, periods=n)]


def net_of(d, days, how):
    """Mean net exports a day of each authority over the days. how: mean (both reports averaged), own (its own report only),
    other (its neighbours' reports only)."""
    q = d[d.day.isin(days)]
    own = q.rename(columns={"ba": "a", "x_to_ba": "b"})[["a", "b", "day", "value"]]
    oth = q.rename(columns={"ba": "b", "x_to_ba": "a"})[["a", "b", "day", "value"]].assign(value=lambda x: -x.value)
    both = {"own": own, "other": oth, "mean": pd.concat([own, oth])}[how]
    return both.groupby(["a", "b", "day"]).value.mean().groupby(["a", "day"]).sum().unstack("a")


def flows():
    f = TMP + "ix.parquet"
    win, base = span("2021-02-07", 18), span("2020-02-09", 18) + span("2019-02-10", 18)
    cal = span("2020-02-07", 18) + span("2019-02-07", 18)
    if not os.path.exists(f):
        day = pl.col("ts_utc").str.slice(0, 10)
        scan("eia930_daily_interchange").with_columns(day.alias("day")).filter(pl.col("day").str.slice(0, 7).is_in(["2019-02", "2020-02", "2021-01", "2021-02", "2021-03", "2022-02"])).select("day", "value", "ba", "x_to_ba").collect(engine="streaming").write_parquet(f)
    d = pl.read_parquet(f).select("day", "value", "ba", "x_to_ba").to_pandas()
    d["value"] = pd.to_numeric(d.value)
    d["ba"], d["x_to_ba"] = d.ba.str.lower(), d.x_to_ba.str.lower()
    print("doubled rows", d.duplicated(["day", "ba", "x_to_ba"]).sum())
    d = d[~d.ba.isin(REG) & ~d.x_to_ba.isin(REG)]
    C = card("who_rescues_whom")
    N = C["numbers"]
    w, b, bc = net_of(d, win, "mean"), net_of(d, base, "mean"), net_of(d, cal, "mean")
    t = pd.DataFrame({"base": b.mean(), "event": w.mean(), "nb": b.count(), "nw": w.count(), "base_cal": bc.mean(), "own_base": net_of(d, base, "own").mean(), "own_event": net_of(d, win, "own").mean(),
                      "oth_base": net_of(d, base, "other").mean(), "oth_event": net_of(d, win, "other").mean()}).dropna(subset=["base", "event"])

    def flip(x, y):
        return "small" if abs(x) < 1000 and abs(y) < 1000 else "to_export" if x < 0 <= y else "to_import" if x >= 0 > y else "same"
    t["flip"] = [flip(x, y) for x, y in zip(t.base, t.event)]
    t["flip_cal"] = [flip(x, y) for x, y in zip(t.base_cal, t.event)]
    t["flip_own"] = [flip(x, y) if x == x and y == y else "-" for x, y in zip(t.own_base, t.own_event)]
    for k, v in (("n_bas", len(t)), ("n_to_export", (t.flip == "to_export").sum()), ("n_to_import", (t.flip == "to_import").sum()), ("n_same", (t.flip == "same").sum()), ("n_small", (t.flip == "small").sum()),
                 ("grid_baseline", t.base["erco"]), ("grid_event", t.event["erco"]), ("big_exp_baseline", t.base["pace"]), ("big_exp_event", t.event["pace"]), ("big_imp_baseline", t.base["swpp"]), ("big_imp_event", t.event["swpp"])):
        same("who_rescues_whom", k, float(v), N[k])
    m = t[t.flip.isin(["to_export", "to_import"])].assign(sw=lambda x: (x.event - x.base).abs()).sort_values("sw", ascending=False)
    for i, k in enumerate(m.index):
        same("who_rescues_whom", ("bar", k, "base"), m.base[k], C["chart"]["series"][0]["values"][i])
        same("who_rescues_whom", ("bar", k, "event"), m.event[k], C["chart"]["series"][1]["values"][i])
    print(t[(t.flip != "same") | (t.flip_cal != t.flip) | (t.flip_own != t.flip)].round(0).to_string())
    print("with the same calendar days:", t.flip_cal.value_counts().to_dict(), "| on the authority's own report:", t.flip_own.value_counts().to_dict())
    # did the sign already differ between the two baseline years, and what was it in January 2021, before the storm?
    y0, y1, jan = net_of(d, base[18:], "mean").mean(), net_of(d, base[:18], "mean").mean(), net_of(d, span("2021-01-10", 22), "mean").mean()
    k = pd.DataFrame({"feb 2019": y0, "feb 2020": y1, "10-31 jan 2021": jan, "window": w.mean()}).loc[m.index]
    k["storm against both years"] = (k["feb 2019"] * k["feb 2020"] > 0) & (k["feb 2020"] * k.window < 0)
    print(k.round(0).to_string())
    # the days of the widest fall and of the largest new exporter, pair by pair
    for k in ("azps", "pace", "swpp", "erco"):
        for nm, days in (("base19", base[18:]), ("base20", base[:18]), ("event", win)):
            q = d[d.day.isin(days)]
            o = q[q.ba == k].groupby("x_to_ba").value.mean()
            r = -q[q.x_to_ba == k].groupby("ba").value.mean()
            print(k, nm, pd.DataFrame({"own": o, "other": r}).round(0).T.to_string())
        print(k, "by day", w[k].round(0).to_dict())
    # the storm's own days, 14 to 19 February, against the window
    s = net_of(d, span("2021-02-14", 6), "mean").mean()
    print("14 to 19 February only:", {k: round(s[k]) for k in m.index})
    tally()

# ------------------------------------------------------------ a battery's day
def swing():
    f = TMP + "sw.parquet"
    if not os.path.exists(f):
        scan("node_basis_daily").filter(pl.col("variable") == "dam_spread_4h").select("ts_utc", "value", "node", "x_class").collect(engine="streaming").write_parquet(f)
    d = pl.read_parquet(f).select("ts_utc", "value", "node", "x_class").to_pandas()
    d["value"], d["day"] = pd.to_numeric(d.value), d.ts_utc.str[:10]
    w = d[(d.day >= "2025-10-01") & (d.day <= "2026-09-30")]
    C = card("siting_battery_swing")
    N = C["numbers"]
    s = w[w.x_class == "storage"]
    g = s.groupby("node").value.agg(["mean", "median", "count", lambda x: x.quantile(.1), lambda x: x.quantile(.9)])
    g.columns = ["mean", "median", "n", "p10", "p90"]
    print("storage nodes", len(g), "days the table holds", w.day.nunique(), "doubled node-days", s.duplicated(["node", "day"]).sum(), "missing days", sorted(set(span("2025-10-01", 365)) - set(w.day))[:2], sorted(set(span("2025-10-01", 365)) - set(w.day))[-2:])
    k = g[g.n >= 0.9 * w.groupby("node").day.nunique().max()].sort_values("mean")
    n = "siting_battery_swing"
    same(n, "nodes", len(k), N["nodes"])
    for a, b in (("narrowest", k["mean"].iloc[0]), ("widest", k["mean"].iloc[-1]), ("median", k["mean"].median()), ("widest_p10", k.p10.iloc[-1]), ("widest_p90", k.p90.iloc[-1])):
        same(n, a, float(b), N[a], 1e-4)
    for i, x in enumerate(C["chart"]["x"]):
        same(n, ("bar", x), int(((k["mean"] >= int(x)) & (k["mean"] < int(x) + 10)).sum()), C["chart"]["series"][0]["values"][i])
    print(k.iloc[[0, -8, -7, -6, -5, -4, -3, -2, -1]].round(2).to_string())
    print("nodes with the same mean to 4 places as another", k["mean"].round(4).duplicated(keep=False).sum(), "| mean above its own 90th percentile at", (k["mean"] > k.p90).sum(), "nodes")
    top = s[s.node == N["widest_node"]].sort_values("value", ascending=False)
    print("widest node's dearest days", top.head(12)[["day", "value"]].round(1).values.tolist(), "| mean without the 5 widest", round(top.value.iloc[5:].mean(), 2), "| rank by the middle day", int((k["median"] > k["median"][N["widest_node"]]).sum()) + 1, "of", len(k), "| widest middle day", k["median"].idxmax(), round(k["median"].max(), 2))
    one = s[s.day != "2026-01-26"].groupby("node").value.mean().reindex(k.index).sort_values(ascending=False)
    print("without 26 January 2026 alone:", N["widest_node"], round(one[N["widest_node"]], 2), "rank", one.index.get_loc(N["widest_node"]) + 1, "| widest then", one.index[0], round(one.iloc[0], 2))
    # one storm's share of every node's mean
    st = s[~s.day.between("2026-01-23", "2026-02-02")].groupby("node").value.mean().reindex(k.index)
    print("without 23 January to 2 February: median", round(st.median(), 2), "widest", st.idxmax(), round(st.max(), 2), "narrowest", st.idxmin(), round(st.min(), 2))
    out = pd.read_csv(ROOT + "site/public/findings/siting_battery_swing.csv", comment="#").set_index("node")
    j = out.join(k)
    print("file rows", len(out), "largest gap of mean, 10th, 90th:", (j["mean"] - j.swing_mean_usd_mwh).abs().max(), (j.p10 - j.swing_p10_usd_mwh).abs().max(), (j.p90 - j.swing_p90_usd_mwh).abs().max())
    tally()

# ------------------------------------------------------------ a gigawatt, flat and flexible
def siting():
    f = TMP + "da.parquet"
    if not os.path.exists(f):
        c = ["ts_utc", "value", "node"]
        w = (pl.col("market") == "ercot_dam") & (pl.col("ts_utc") >= "2024-12-01") & (pl.col("ts_utc") < "2026-12-02")
        pl.concat([scan(t).filter(w).select(c).with_columns(tab=pl.lit(t)).collect(engine="streaming") for t in ("ercot_zone_prices_history", "ercot_all_hub_prices_history")]).write_parquet(f)
    d = pl.read_parquet(f).to_pandas()
    d["value"], d["t"] = pd.to_numeric(d.value), pd.to_datetime(d.ts_utc, utc=True)
    d["loc"] = d.t.dt.tz_convert("Etc/GMT+6")   # the site keeps hours in Central standard time
    d["mon"] = d["loc"].dt.strftime("%Y-%m")
    print("doubled hours", d.duplicated(["node", "t"]).sum())
    tx = scan("texas_transmission_matrix").filter(pl.col("quantity") == "postage_stamp_rate").select("year", "matrix", "status", "amount", "docket").collect().to_pandas()
    print(tx.to_string())
    rate = float(tx[(tx.year == "2026") & (tx.matrix == "A")].amount.iloc[0])
    G, F = card("siting_gigawatt"), card("siting_flexible")
    w = d[(d.mon >= "2025-12") & (d.mon <= "2026-11")]
    r = {}
    for n, q in w.groupby("node"):
        if n.startswith("HB_"):   # the site holds a hub's November 2026 as not whole (7 and 8 November are empty), so its twelve months are another twelve
            q = d[(d.node == n) & (d.mon >= "2025-11") & (d.mon <= "2026-10")]
            alt = w[(w.node == n)]
            print("  ", n, "on December to November, as the card says:", len(alt), "hours, flat", round(alt.value.mean() + rate * 1000 / 8760, 2), "flexible", round(alt[alt.value < 1000].value.mean(), 2))
        flat = q.value.mean() + rate * 1000 / 8760
        on = q[q.value < 1000]
        r[n] = dict(hours=len(q), energy=q.value.mean(), flat=flat, flex=on.value.mean(), lost=len(q) - len(on), days=sorted({str(x.date()) for x in q[q.value >= 1000]["loc"]}), top=q.value.max(),
                    no_storm=q[~q["loc"].dt.strftime("%Y-%m-%d").between("2026-01-23", "2026-02-02")].value.mean())
    t = pd.DataFrame(r).T
    t["saved"] = t.flat - t.flex
    print(t.sort_values("saved").to_string())
    N = G["numbers"]
    e, x = G["chart"]["series"][0]["values"], G["chart"]["series"][1]["values"]
    for i, z in enumerate(G["chart"]["x"]):
        same("siting_gigawatt", (z, "energy"), t.energy[z], e[i])
        same("siting_gigawatt", (z, "wires"), rate * 1000 / 8760, x[i])
    z = t[t.index.str.startswith("LZ_")].flat.sort_values()
    print("cheapest and dearest zone", z.index[0], z.index[-1], "order as the card's", list(z.index) == G["chart"]["x"])
    same("siting_gigawatt", "least", z.iloc[0], N["least_allin"])
    same("siting_gigawatt", "most", z.iloc[-1], N["most_allin"])
    same("siting_gigawatt", "year, least", z.iloc[0] * 7884000, N["least_year_usd"])
    same("siting_gigawatt", "year, most", z.iloc[-1] * 7884000, N["most_year_usd"])
    for i, z in enumerate(F["chart"]["x"]):
        same("siting_flexible", (z, "flat"), t.flat[z], F["chart"]["series"][0]["values"][i])
        same("siting_flexible", (z, "flexible"), t.flex[z], F["chart"]["series"][1]["values"][i])
    M = F["numbers"]
    for k, v in (("saved_least", t.saved.min()), ("saved_most", t.saved.max()), ("lost_fewest", t.lost.min()), ("lost_most", t.lost.max()), ("hub_flat", t.flat["HB_HUBAVG"]), ("hub_flex", t.flex["HB_HUBAVG"])):
        same("siting_flexible", k, float(v), M[k])
    print("the year before, zones' energy by calendar twelve months:", d[(d.mon >= "2024-12") & (d.mon <= "2025-11")].groupby("node").value.mean().round(2).to_dict())
    q = scan("interconnection_durations").select("grid", "months_to_operation", "operation_year", "request_year", "fuel", "capacity_mw", "queue_id", "status", "operation_date").collect().to_pandas()
    q["m"], q["y"] = pd.to_numeric(q.months_to_operation), pd.to_numeric(q.operation_year)
    z = q[(q.y >= 2023) & (q.y <= 2025)]
    print("months to operation, online 2023 to 2025", z.groupby("grid").m.agg(["median", "count"]).to_string(), "doubled requests", z.duplicated(["grid", "queue_id"]).sum())
    same("siting_gigawatt", "ERCOT months", z[z.grid.str.lower() == "ercot"].m.median(), N["connect_least"])
    same("siting_gigawatt", "CAISO months", z[z.grid.str.lower() == "caiso"].m.median(), N["connect_most"])
    print("one row a request:", z.drop_duplicates(["grid", "queue_id"]).groupby("grid").m.median().to_dict())
    tally()


if __name__ == "__main__":
    {k: v for k, v in globals().items() if callable(v)}[sys.argv[1]]()
