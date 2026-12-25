"""Chain 1003: seven of Research's daily findings (11 to 17 December) counted again from the warehouse tables (first helper, slug findings_b).
Own code; the builder's (docs/reviews/scv-2026-12-04/research-queue/build_queue.py) is not imported.
    python findings_b.py [finding id ...]      prints, for each, the points compared, those that differ, and side checks
"""
import json, sys
from pathlib import Path
import polars as pl

sys.stdout.reconfigure(encoding="utf-8")
pl.Config.set_tbl_rows(80); pl.Config.set_tbl_cols(20); pl.Config.set_fmt_str_lengths(70); pl.Config.set_tbl_width_chars(220)
W = Path("C:/Users/Shared/Documents/erw/warehouse/output")
F = {f["id"]: f for f in json.load(open(Path(__file__).resolve().parents[4] / "site/data/findings/daily/findings.json", encoding="utf-8"))}


def scan(t):
    return pl.scan_csv(W / f"{t}.csv", comment_prefix="#", infer_schema_length=0)


def num(d):
    return d.with_columns(pl.col("value").cast(pl.Float64), y=pl.col("ts_utc").str.slice(0, 4))


def compare(name, page, mine, half):
    gaps = {k: abs(page[k] - mine[k]) for k in page if k in mine}
    bad = {k: (page[k], round(mine[k], 4)) for k, g in gaps.items() if g > half}
    print(f"{name}: {len(page)} points, {len(gaps)} worked again, {len(gaps) - len(bad)} agree, largest gap {max(gaps.values()):.5f}")
    print("   differ:", bad or "none", "| not in mine:", [k for k in page if k not in mine])


def rows(i, col=1):
    """The finding's values as a table: {first column: column col}."""
    return {r[0]: r[col] for r in F[i]["csv"]["rows"]}


def chart_equals_table(i):
    c = F[i]["chart"]; r = F[i]["csv"]["rows"]
    if "points" in c: a = [[p["label"], p["value"]] for p in c["points"]]
    elif "x" in c: a = [[x, u, l, round(u - l, 2)] for x, u, l in zip(c["x"], c["upper"]["values"], c["lower"]["values"])]
    elif c["type"] == "slope": a = [[p["label"], p["a"], p["b"]] for p in c["rows"]]
    else: a = [[p["label"], p["value"]] for p in c["rows"]]
    print("   chart equals its table of values:", all(x == list(y[:len(x)]) for x, y in zip(a, r)), len(a), "of", len(r), "rows")


def dup(d, keys):
    n = d.height - d.select(keys).unique().height
    print("   rows", d.height, "doubled on", keys, n)


def generation(states=None):
    q = scan("eia_state_generation_monthly").filter(pl.col("entity").str.starts_with("eia:generation:") & (pl.col("variable") == "net_generation")).select("entity", "ts_utc", "value", "retrieved_at")
    d = num(q.collect()).with_columns(st=pl.col("entity").str.split(":").list.get(2), fuel=pl.col("entity").str.split(":").list.get(3))
    return d


def power_co2_per_mwh():
    i = "power_co2_per_mwh"
    c = num(scan("eia_co2_state_annual").filter(pl.col("entity").str.starts_with("eia_co2:US:EC:") & (pl.col("ts_utc") >= "2001")).select("entity", "variable", "unit", "ts_utc", "value").collect())
    t = c.pivot(on="entity", index="y", values="value").sort("y")
    print(t.with_columns(pl.exclude("y") / 1e6).filter(pl.col("y").is_in(["2001", "2021", "2022"])))
    print("   parts less total, most:", t.select((pl.col("eia_co2:US:EC:CO") + pl.col("eia_co2:US:EC:NG") + pl.col("eia_co2:US:EC:PE") - pl.col("eia_co2:US:EC:TO")).abs().max()).item())
    st = num(scan("eia_co2_state_annual").filter(pl.col("entity").str.contains(":EC:TO$") & (pl.col("ts_utc") >= "2001")).select("entity", "ts_utc", "value").collect())
    s = st.filter(~pl.col("entity").str.contains(":US:")).group_by("y").agg(pl.col("value").sum() / 1e6, pl.len().alias("n")).sort("y")
    print("   states summed, Mt, 2001 and 2022:", s.rows()[0], s.rows()[-1])
    g = generation(); u = g.filter((pl.col("st") == "US") & (pl.col("fuel") == "ALL"))
    dup(u, ["ts_utc"])
    m = u.group_by("y").agg(pl.col("value").sum(), pl.len().alias("n")).sort("y")
    print("   US net generation, TWh and months:", [(r[0], round(r[1] / 1e6, 1), r[2]) for r in m.rows()])
    co2 = dict(t.select("y", "eia_co2:US:EC:TO").rows()); mwh = {r[0]: r[1] for r in m.rows() if r[2] == 12}
    compare(i, rows(i), {y: 1000 * co2[y] / mwh[y] for y in co2 if y in mwh}, 0.0051)
    chart_equals_table(i)


def regional_net_interchange():
    i = "regional_net_interchange"
    R = dict(CAL="California", CAR="Carolinas", CENT="Central", FLA="Florida", MIDA="Mid-Atlantic", MIDW="Midwest", NE="New England", NW="Northwest", NY="New York", SE="Southeast", SW="Southwest", TEN="Tennessee", TEX="Texas")
    d = num(scan("eia930_daily_total_interchange").filter((pl.col("variable") == "total_interchange_mwh") & pl.col("entity").is_in([f"eia930:{k}" for k in [*R, "US48", "CISO"]])).select("entity", "ts_utc", "value", "retrieved_at").collect())
    dup(d, ["entity", "ts_utc"])
    s = d.filter(pl.col("y") == "2024")
    g = s.group_by("entity").agg((pl.col("value").sum() / pl.len() / 24).alias("mw"), pl.len().alias("n"), pl.col("value").min().alias("lo"), pl.col("value").max().alias("hi"), (pl.col("value") == 0).sum().alias("zeros"), pl.col("retrieved_at").max()).sort("mw")
    print(g)
    v = {r[0].split(":")[1]: r[1] for r in g.rows()}
    compare(i, rows(i), {n: v[k] for k, n in R.items()}, 0.051)
    print("   thirteen summed:", round(sum(v[k] for k in R), 1), "MW; EIA's own US48:", round(v.get("US48", float("nan")), 1))
    a = d.group_by("entity", "y").agg((pl.col("value").sum() / pl.len() / 24).round(0).alias("mw"), pl.len().alias("n"))
    print(a.pivot(on="y", index="entity", values="mw", sort_columns=True).sort("entity"))
    print(a.pivot(on="y", index="entity", values="n", sort_columns=True).sort("entity"))
    chart_equals_table(i)


def region_pairs():
    """The regions' totals against EIA's own flows between regions (daily interchange), 2024; and the Northwest's ties as its neighbours report them."""
    R = "CAL CAR CENT FLA MIDA MIDW NE NW NY SE SW TEN TEX".split()
    IN = "AVA AVRN BPAT CHPD DOPD GCPD GRID GWA IPCO NEVP NWMT PACE PACW PGE PSCO PSEI SCL TPWR WACM WAUW WWA".split()
    up = pl.col("ba").str.to_uppercase()
    d = scan("eia930_daily_interchange").select("ts_utc", "value", "ba", "x_to_ba").filter(pl.col("ts_utc").str.starts_with("2024")).with_columns(pl.col("value").cast(pl.Float64), up, to=pl.col("x_to_ba").str.to_uppercase()).collect()
    t = scan("eia930_daily_total_interchange").select("ts_utc", "value", "ba").filter(pl.col("ts_utc").str.starts_with("2024")).with_columns(pl.col("value").cast(pl.Float64).alias("total"), up).collect()
    p = d.filter(pl.col("ba").is_in(R)).group_by("ba", "ts_utc").agg(pl.col("value").sum().alias("ties"))
    print(p.join(t, on=["ba", "ts_utc"]).group_by("ba").agg((pl.col("total").mean() / 24).round(0), (pl.col("ties").mean() / 24).round(0), pl.len().alias("days")).sort("total", descending=True))
    a = {(x, y): v for x, y, v in d.group_by("ba", "to").agg(pl.col("value").sum() / 366 / 24).rows()}
    print("   the Northwest's ties, its own report:", {y: round(v) for (x, y), v in a.items() if x == "NW"})
    print("   the same ties as the neighbours report them (Canada files nothing):", round(-sum(v for (x, y), v in a.items() if y in IN and x not in IN + R + ["US48"])))
    inside = {(x, y): v + a.get((y, x), 0) for (x, y), v in a.items() if x in IN and y in IN and x < y}
    print("   flows inside the Northwest that do not cancel, MW:", round(sum(inside.values())), {k: round(v) for k, v in sorted(inside.items(), key=lambda r: -abs(r[1]))[:4]})


def queue_wait_to_operation():
    i = "queue_wait_to_operation"
    q = scan("lbnl_interconnection_queue").select("entity_id", "q_id", "status", "q_status", "q_date", "on_date", "region", "lbnl_entity", "state", "county", "project_type", "service", "type_clean", "capacity_mw", "poi_name").filter(pl.col("status") == "operating").collect()
    print("   operating:", q.height, "| with both dates:", q.filter(pl.col("q_date").is_not_null() & pl.col("on_date").is_not_null()).height)
    q = q.with_columns(a=pl.col("q_date").str.slice(0, 10).str.to_date(strict=False), b=pl.col("on_date").str.slice(0, 10).str.to_date(strict=False)).drop_nulls(["a", "b"])
    q = q.with_columns(w=(pl.col("b") - pl.col("a")).dt.total_days() / 365.25, y=pl.col("b").dt.year().cast(pl.String))
    print("   operation before the request, left out:", q.filter(pl.col("w") < 0).height)
    q = q.filter(pl.col("w") >= 0)
    g = q.group_by("y").agg(pl.col("w").median().alias("median"), pl.len().alias("n"), pl.col("w").mean().alias("mean"), pl.col("b").max().alias("last"), pl.col("capacity_mw").cast(pl.Float64).sum().round(0).alias("mw")).sort("y").filter(pl.col("y") >= "2008")
    print(g)
    compare(i, rows(i), {r[0]: r[1] for r in g.rows()}, 0.0051)
    compare(i + " (count)", rows(i, 2), {r[0]: r[2] for r in g.rows()}, 0.1)
    k = q.filter(pl.col("y") >= "2014")
    print(k.group_by("y", "region").len().pivot(on="region", index="y", values="len", sort_columns=True).sort("y"))
    print(k.group_by("y", "region").agg(pl.col("w").median().round(2)).pivot(on="region", index="y", values="w", sort_columns=True).sort("y"))
    # the same request twice: same place, size, type and dates
    keys = ["region", "lbnl_entity", "state", "county", "type_clean", "capacity_mw", "a", "b", "q_id"]
    u = k.unique(subset=keys); print("   the same request more than once, from 2014:", k.height - u.height)
    x = k.unique(subset=["region", "lbnl_entity", "q_id", "a", "b"]).group_by("y").agg(pl.col("w").median().round(3), pl.len()).sort("y"); print("   one row a request:", x.rows())
    one = k.unique(subset=["region", "lbnl_entity", "poi_name", "state", "county", "a", "b"]).group_by("y").agg(pl.col("w").median().round(3), pl.len()).sort("y"); print("   one row a place and pair of dates:", one.rows())
    print("   project types:", k.group_by("project_type").len().rows(), "| 2025 months:", sorted(k.filter(pl.col("y") == "2025").group_by(pl.col("b").dt.month()).len().rows()))
    print("   1 January as the date, by operation year:", sorted(k.filter((pl.col("b").dt.month() == 1) & (pl.col("b").dt.day() == 1)).group_by("y").len().rows()))
    print(k.group_by("y", "type_clean").len().filter(pl.col("len") > 5).pivot(on="type_clean", index="y", values="len", sort_columns=True).sort("y"))
    lost = scan("lbnl_interconnection_queue").select("status", "q_date", "on_date", "region").filter((pl.col("status") == "operating")).collect().group_by("region").agg(pl.len().alias("operating"), pl.col("on_date").is_not_null().sum().alias("dated"))
    print(lost)
    chart_equals_table(i)


def gasoline_over_crude():
    i = "gasoline_over_crude"
    g = num(scan("eia_product_spot_prices").filter(pl.col("entity") == "eia:EER_EPMRU_PF4_RGC_DPG").select("ts_utc", "value", "unit").collect())
    w = num(scan("eia_fuel_spot_prices").filter(pl.col("entity") == "eia:wti_cushing").select("ts_utc", "value", "unit").collect())
    dup(g, ["ts_utc"]); dup(w, ["ts_utc"]); print("   units", g["unit"].unique().to_list(), w["unit"].unique().to_list(), "first", g["ts_utc"].min(), w["ts_utc"].min())
    gy = g.group_by("y").agg((pl.col("value").mean() * 42).alias("g_all"), pl.len().alias("ng")); wy = w.group_by("y").agg(pl.col("value").mean().alias("w_all"), pl.len().alias("nw"))
    j = g.join(w, on="ts_utc", suffix="_w").group_by("y").agg((pl.col("value").mean() * 42).alias("g"), pl.col("value_w").mean().alias("w"), pl.len().alias("n"))
    t = j.join(gy, on="y").join(wy, on="y").sort("y").with_columns(gap=pl.col("g") - pl.col("w"), gap_all=pl.col("g_all") - pl.col("w_all"))
    print(t.with_columns(pl.selectors.float().round(3)))
    for c, k in ((1, "g"), (2, "w"), (3, "gap")): compare(f"{i} {k}", rows(i, c), dict(t.select("y", k).rows()), 0.0051 if c < 3 else 0.0101)
    print("   rank of the gap:", t.filter(pl.col("n") > 200).select("y", "gap").sort("gap", descending=True).head(6).rows())
    b = num(scan("eia_fuel_spot_prices").filter(pl.col("entity") == "eia:brent").select("ts_utc", "value").collect())
    bj = g.join(b, on="ts_utc", suffix="_b").group_by("y").agg((pl.col("value") * 42 - pl.col("value_b")).mean().round(2).alias("over Brent")).sort("y"); print("   gasoline over Brent:", bj.rows())
    chart_equals_table(i)


def gas_share_by_state():
    i = "gas_share_by_state"
    d = generation().filter(pl.col("y").is_in(["2001", "2025"]) & (pl.col("st").str.len_chars() == 2) & (pl.col("st") != "US"))
    n0 = d.height; d = d.sort("retrieved_at").unique(subset=["st", "fuel", "ts_utc"], keep="last"); print("   doubled rows in the two years:", n0 - d.height, "| codes:", d["st"].n_unique())
    print("   fuels:", sorted(d["fuel"].unique().to_list()))
    t = d.group_by("st", "y", "fuel").agg(pl.col("value").sum(), pl.len().alias("n")).pivot(on="fuel", index=["st", "y"], values="value")
    n = d.filter(pl.col("fuel") == "ALL").group_by("st", "y").len(); print("   states and years without twelve months:", n.filter(pl.col("len") != 12).rows())
    t = t.with_columns(s=100 * pl.col("NG").fill_null(0) / pl.col("ALL"), twh=pl.col("ALL") / 1e6, dpv=pl.col("DPV").fill_null(0) / 1e6)
    b = t.filter(pl.col("y") == "2025").sort("ALL", descending=True); a = t.filter(pl.col("y") == "2001").sort("ALL", descending=True)
    print("   2025, largest twelve:", [(r[0], round(r[1], 1), round(r[2], 2), round(r[3], 1)) for r in b.select("st", "twh", "s", "dpv").head(12).rows()])
    print("   2001, largest twelve:", [(r[0], round(r[1], 1), round(r[2], 2)) for r in a.select("st", "twh", "s").head(12).rows()])
    print("   highest shares of any state, 2025:", [(r[0], round(r[1], 1)) for r in b.sort("s", descending=True).select("st", "s").head(8).rows()])
    N = dict(TX="Texas", FL="Florida", PA="Pennsylvania", CA="California", IL="Illinois", AL="Alabama", OH="Ohio", GA="Georgia", NC="North Carolina", NY="New York")
    print("   the page's order:", list(rows(i)), "| mine:", [N.get(x) for x in b["st"].head(10)])
    for c, x in ((1, a), (2, b)): compare(f"{i} {x['y'][0]}", rows(i, c), {N[r[0]]: r[1] for r in x.select("st", "s").rows() if r[0] in N}, 0.0051)
    chart_equals_table(i)


def commercial_sales_by_state():
    i = "commercial_sales_by_state"
    d = num(scan("eia_retail_sales_monthly").filter(pl.col("entity").str.starts_with("eia:retail_sales:") & (pl.col("variable") == "retail_sales") & (pl.col("ts_utc") >= "2023")).select("entity", "ts_utc", "value", "unit").collect())
    d = d.with_columns(st=pl.col("entity").str.split(":").list.get(2), sec=pl.col("entity").str.split(":").list.get(3))
    dup(d, ["entity", "ts_utc"]); print("   units", d["unit"].unique().to_list(), "codes", sorted(d["st"].unique().to_list()))
    c = d.filter((pl.col("sec") == "COM") & (pl.col("y") == "2025"))
    n = c.group_by("st").len().filter(pl.col("len") != 12); print("   without twelve months:", n.rows())
    v = dict(c.group_by("st").agg(pl.col("value").sum() / 1e6).rows())
    S = {k: x for k, x in v.items() if len(k) == 2 and k != "US"}
    o = sorted(S.items(), key=lambda r: -r[1]); print("   states:", len(S), "summed", round(sum(S.values()), 2), "US", round(v["US"], 2), "| ranks", [(k, round(x, 2)) for k, x in o[:14]])
    N = dict(TX="Texas", CA="California", FL="Florida", VA="Virginia", NY="New York", OH="Ohio", GA="Georgia", NC="North Carolina", IL="Illinois", PA="Pennsylvania", AZ="Arizona")
    m = {N[k]: x for k, x in S.items() if k in N}; m["Other states"] = sum(x for k, x in S.items() if k not in N); m["United States"] = v["US"]
    compare(i, rows(i), m, 0.0051)
    e = d.filter(pl.col("st").is_in(["US", "TX", "VA", "OR", "SD", "OH", "PA"]) & (pl.col("y") < "2026")).group_by("st", "sec", "y").agg((pl.col("value").sum() / 1e6).round(2)); print(e.pivot(on="y", index=["st", "sec"], values="value", sort_columns=True).sort("st", "sec"))
    tx = d.filter((pl.col("st") == "TX") & pl.col("sec").is_in(["COM", "IND"]) & (pl.col("ts_utc") >= "2024-07") & (pl.col("ts_utc") < "2026-03")).with_columns((pl.col("value") / 1e6).round(2)).pivot(on="sec", index="ts_utc", values="value").sort("ts_utc"); print(tx)
    chart_equals_table(i)


def coal_consumption_by_country():
    i = "coal_consumption_by_country"
    d = num(scan("eia_world_coal_annual").filter((pl.col("variable") == "consumption") & (pl.col("ts_utc") >= "2021")).select("entity", "ts_utc", "value", "unit", "node", "x_area").collect())
    d = d.with_columns(iso=pl.col("entity").str.split(":").list.get(1), p=pl.col("entity").str.split(":").list.get(2))
    t = d.filter((pl.col("p") == "7") & (pl.col("y") == "2024")).sort("value", descending=True); dup(t, ["iso"])
    print(t.select("iso", "node", "x_area", (pl.col("value") / 1e6).round(2), "unit").head(28))
    c = t.filter(pl.col("x_area") == "country"); w = t.filter(pl.col("iso") == "WORL")["value"].item() / 1e6
    print("   countries summed", round(c["value"].sum() / 1e6, 2), "of", c.height, "| world", round(w, 2), "| India's rank", c["iso"].to_list().index("IND") + 1)
    N = dict(CHN="China", IND="India", USA="United States", IDN="Indonesia", RUS="Russia", JPN="Japan", ZAF="South Africa", DEU="Germany")
    m = {N[r[0]]: r[1] / 1e6 for r in c.select("iso", "value").rows() if r[0] in N}; m["World"] = w
    compare(i, rows(i), m, 0.0051)
    k = d.filter(pl.col("iso").is_in(["CHN", "IND", "USA", "IDN", "RUS", "JPN", "ZAF", "DEU", "TUR", "KOR", "POL", "WORL"]) & (pl.col("p") == "7")).with_columns((pl.col("value") / 1e6).round(1)); print(k.pivot(on="y", index="iso", values="value", sort_columns=True))
    x = d.filter(pl.col("iso").is_in(["IND", "USA", "DEU", "WORL"]) & (pl.col("y") == "2024")).with_columns((pl.col("value") / 1e6).round(1)); print(x.pivot(on="p", index="iso", values="value"))
    chart_equals_table(i)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["power_co2_per_mwh", "regional_net_interchange", "region_pairs", "queue_wait_to_operation", "gasoline_over_crude", "gas_share_by_state", "commercial_sales_by_state", "coal_consumption_by_country"]:
        print("=====", n); globals()[n]()
