"""Energy Research Warehouse (ERW), chain 810 (session 12610, portable-laptop, 4 December 2026): a second builder for
Research's queue. Seven more daily findings, one for each day from 18 to 24 December 2026 (part D of the chain), by
the rules of build_queue.py beside it, whose reading, checking and testing this file imports and uses unchanged:

  way A   the shortlisted draft's own reproduce script (docs/findings/<family>/<slug>.reproduce.py), run here on the
          table as read today; or, where no draft's script covers the cut, a second computation written apart from the
          first (named in the check's line)
  way B   this file's own computation

and the two must agree or no finding is written. None is about a battery or storage. No held grid's figure is read.
Each of the seven takes a chart form the first fourteen do not have (scatter, waterfall, ring, range bars, rank lines,
year lines, band), so none of these is drawn by the page's motion frame yet: stills2.py beside this file draws each
finding's last frame without a browser.

The tables are the warehouse of record's draft on Redivis, read into a cache by runs/c810/wh.py. No model is called.
No table is written. Nothing under site/ is written: the findings go to findings2.json beside this file.

    python docs/reviews/scv-2026-12-04/research-queue/build_queue2.py --cache <folder of <table>.next.csv files> [--first N]

Writes findings2.json (every one approved: false) and checks2.json beside this file.
"""
import argparse
import datetime
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("build_queue", HERE / "build_queue.py")
bq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bq)
EIA, agree, reproduce, read, facts, r, rows_csv, year_of = bq.EIA, bq.agree, bq.reproduce, bq.read, bq.facts, bq.r, bq.rows_csv, bq.year_of
START = datetime.date(2026, 12, 18)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

EU27 = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain",
        "FI": "Finland", "FR": "France", "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta",
        "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia"}


def f_eu_wind():
    fid, table = "eu_wind_share_by_country", "eurostat_electricity_monthly"
    a = reproduce("world_power/eu-share-wind-eu-fi.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: c["entity"].isin([f"eurostat_elec:{k}" for k in EU27]) & c["variable"].isin(["net_production:RA300", "net_production:TOTAL"]))
    d["year"], d["geo"] = year_of(d), d["entity"].str.split(":").str[1]
    first, last = min(a), max(a)             # Finland's first and last full years, as the draft's script gives them
    g = d[d["year"].isin([first, last])].groupby(["geo", "variable", "year"])["value"].agg(["sum", "size"]).reset_index()
    g = g[g["size"] == 12]
    w = g.pivot_table(index=["geo", "year"], columns="variable", values="sum").dropna()
    share = 100.0 * w["net_production:RA300"] / w["net_production:TOTAL"]
    pts, left_out = [], []
    for k, name in EU27.items():
        if (k, first) not in share.index or (k, last) not in share.index:
            left_out.append(name)
            continue
        for y in (first, last):
            x = d[(d["geo"] == k) & (d["year"] == y)]
            second = 100.0 * x.loc[x["variable"] == "net_production:RA300", "value"].sum() / x.loc[x["variable"] == "net_production:TOTAL", "value"].sum()
            agree(fid, f"{name} {y}", second, share[(k, y)], "this file: the year's rows summed, one country at a time", "this file: a pivot by country and year")
        pts.append({"label": name, "x": r(share[(k, first)], 2), "y": r(share[(k, last)], 2)})
    fi = next(p for p in pts if p["label"] == "Finland")
    agree(fid, f"Finland {first}, the draft", a[first][0], share[("FI", first)], "the draft's reproduce script (Finland)", "this file")
    agree(fid, f"Finland {last}, the draft", a[last][0], share[("FI", last)], "the draft's reproduce script (Finland)", "this file")
    if max(pts, key=lambda p: p["y"] - p["x"])["label"] != "Finland":
        raise SystemExit(f"{fid}: Finland's rise is not the largest; the sentence would be wrong")
    named = [p["label"] for p in sorted(pts, key=lambda p: -p["y"])[:5]]
    if "Finland" not in named:
        named.append("Finland")
    members = "the European Union's 27 members" if not left_out else f"{len(pts)} of the European Union's 27 members"
    among = "the European Union's 27 countries" if not left_out else f"the {len(pts)} European Union countries held"
    out = "" if not left_out else f" Left out for a year not held in full: {', '.join(left_out)}."
    f = facts(table)
    return {
        "id": fid, "topic": "Europe's power", "years": None, "series": None,
        "title": f"Wind's share of power in EU countries, {first} and {last}",
        "chart": {"type": "scatter", "fmt": {"decimals": 0, "suffix": "%"}, "xname": f"share in {first}", "yname": f"share in {last}", "points": pts, "named": named, "mark": "Finland", "line": "no change"},
        "source": f"Source: Eurostat, monthly electricity statistics, net electricity production from wind and in total. ERW table {table}. Wind's share of each country's net production, the twelve months of the year summed, for {members}; a point above the line had a higher share in {last} than in {first}.{out}",
        "sentence": f"Wind generated {fi['y']:.1f} percent of Finland's electricity in {last}, against {fi['x']:.1f} percent in {first}, the largest rise in percentage points among {among}.",
        "table": [table], "publisher": "Eurostat", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["country", f"wind_share_pct_{first}", f"wind_share_pct_{last}"], [[p["label"], p["x"], p["y"]] for p in pts]),
    }


def f_oppd_sales():
    fid, table, ent = "omaha_utility_sales_by_class", "eia861m_utility_sales_monthly", "eia861m:14127:NE"
    a = reproduce("other_us/util-commercial-u861-14127-ne.reproduce.py", bq.path_of(table))
    classes = [("residential_sales", "Residential"), ("commercial_sales", "Commercial"), ("industrial_sales", "Industrial"), ("transportation_sales", "Transportation")]
    d = read(table, cols=("entity", "variable", "ts_utc", "value", "node", "x_data_status"), keep=lambda c: (c["entity"] == ent) & c["variable"].isin([k for k, _ in classes] + ["total_sales"]))
    if set(d["node"]) != {"Omaha Public Power District"}:
        raise SystemExit(f"{fid}: the utility's name is not the one the title gives: {set(d['node'])}")
    d["year"] = year_of(d)
    months = d[d["variable"] == "total_sales"].groupby("year")["ts_utc"].nunique()
    years = sorted(int(y) for y in months.index if months[y] == 12)
    t = d[d["year"].isin(years)].pivot_table(index="year", columns="variable", values="value", aggfunc="sum") / 1e6
    for y in years:
        agree(fid, f"commercial {y}", a[y][0], t.loc[y, "commercial_sales"], "the draft's reproduce script", "this file: a pivot by class and year")
        agree(fid, f"total {y}", sum(t.loc[y, k] for k, _ in classes), t.loc[y, "total_sales"], "this file: the four classes summed", "this file: the utility's own total", tol=1e-6)
    first, last = years[0], years[-1]
    steps = [{"label": str(first), "value": r(t.loc[first, "total_sales"], 3), "kind": "total"}]
    for k, name in classes:
        ch = t.loc[last, k] - t.loc[first, k]
        x = d[(d["variable"] == k)]
        second = (x.loc[x["year"] == last, "value"].sum() - x.loc[x["year"] == first, "value"].sum()) / 1e6
        agree(fid, f"{name}, change {first} to {last}", second, ch, "this file: the two years' rows summed and subtracted", "this file: a pivot by class and year")
        if abs(t.loc[last, k]) < 1e-9 and abs(t.loc[first, k]) < 1e-9:
            continue                          # a class with no sales in either year is not drawn
        steps.append({"label": name, "value": r(ch, 3), "kind": "change"})
    steps.append({"label": str(last), "value": r(t.loc[last, "total_sales"], 3), "kind": "total"})
    status = set(d.loc[d["year"] == last, "x_data_status"])
    prelim = f" The {last} figures are preliminary." if status == {"Preliminary"} else ""
    # the year in which the classes moved most against each other, said in the review file and claimed nowhere
    ci = t["commercial_sales"].diff().dropna()
    yb = int(ci.abs().idxmax())
    note = (f"In {yb} the utility's commercial sales changed by {t.loc[yb, 'commercial_sales'] - t.loc[yb - 1, 'commercial_sales']:+.2f} TWh and its industrial sales by "
            f"{t.loc[yb, 'industrial_sales'] - t.loc[yb - 1, 'industrial_sales']:+.2f} TWh in the same year: part of the commercial rise may be customers counted in another class from that year. The finding names no cause.")
    f = facts(table)
    c0, c1 = t.loc[first, "commercial_sales"], t.loc[last, "commercial_sales"]
    return {
        "id": fid, "topic": "utilities", "years": len(years), "series": [r(t.loc[y, "total_sales"], 3) for y in years], "note": note,
        "title": f"Omaha Public Power District sales by class, {first}-{last}",
        "chart": {"type": "waterfall", "fmt": {"decimals": 1, "suffix": " TWh"}, "steps": steps, "mark": "Commercial"},
        "source": f"Source: {EIA}, Form EIA-861M, monthly sales to ultimate customers by utility. ERW table {table}. Omaha Public Power District, Nebraska (utility 14127): the twelve months of each year summed; the bars between the two totals are each customer class's change from {first} to {last}.{prelim}",
        "sentence": f"Omaha Public Power District sold {steps[-1]['value']:.1f} TWh of electricity in {last}, against {steps[0]['value']:.1f} TWh in {first}; its sales to commercial customers were {c1:.1f} TWh in {last}, against {c0:.1f} TWh in {first}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "residential_twh", "commercial_twh", "industrial_twh", "transportation_twh", "total_twh"],
                        [[str(y)] + [r(t.loc[y, k], 3) for k, _ in classes] + [r(t.loc[y, "total_sales"], 3)] for y in years]),
    }


COUNTRIES2 = {**bq.COUNTRIES, "MNG": "Mongolia", "COL": "Colombia", "CAN": "Canada", "MOZ": "Mozambique"}


def f_coal_exports():
    fid, table = "world_coal_exports_by_country", "eia_world_coal_annual"
    a = reproduce("coal_uranium_metals/wc-exports-wc-idn.reproduce.py", bq.path_of(table))
    d = read(table, cols=("entity", "variable", "ts_utc", "value", "x_area"), keep=lambda c: (c["variable"] == "exports") & c["entity"].str.endswith(":7"))
    d["year"], d["iso"] = year_of(d), d["entity"].str.split(":").str[1]
    year = int(d["year"].max())
    c = d[(d["x_area"] == "country") & (d["year"] == year)]
    s = c.groupby("iso")["value"].sum().sort_values(ascending=False) / 1e6
    world = float(d.loc[(d["iso"] == "WORL") & (d["year"] == year), "value"].sum() / 1e6)
    agree(fid, f"World {year}", float(s.sum()), world, "this file: every country's exports summed", "the table's own world row", tol=2e-3)
    top = s.head(5)
    rows = []
    for iso, v in top.items():
        if iso not in COUNTRIES2:
            raise SystemExit(f"{fid}: no name for the country {iso}")
        one = c.loc[c["iso"] == iso, "value"]
        agree(fid, f"{COUNTRIES2[iso]} {year}", float(one.iloc[0]) / 1e6 if len(one) == 1 else float("nan"), v, "this file: the country's one row", "this file: a grouped sum")
        rows.append({"label": COUNTRIES2[iso], "value": r(v, 2), "share": r(100.0 * v / world, 2)})
    rest = world - float(top.sum())
    rows.append({"label": "Other countries", "value": r(rest, 2), "share": r(100.0 * rest / world, 2)})
    if rows[0]["label"] != "Indonesia":
        raise SystemExit(f"{fid}: Indonesia is not the first; the sentence would be wrong")
    agree(fid, f"Indonesia {year}, the draft", a[year][0], top.iloc[0], "the draft's reproduce script (Indonesia)", "this file")
    agree(fid, f"Indonesia's share {year}", 100.0 * a[year][0] / float(s.sum()), rows[0]["share"], "the draft's figure over the countries summed", "this file: over the world row", tol=2e-3)
    f = facts(table)
    return {
        "id": fid, "topic": "coal trade", "years": None, "series": None,
        "title": f"World coal exports by country, {year}",
        "chart": {"type": "ring", "fmt": {"decimals": 0, "suffix": "%"}, "rows": rows, "mark": "Indonesia", "total": r(world, 1), "unit": "million short tons"},
        "source": f"Source: {EIA}, International Energy Statistics, coal exports by country. ERW table {table}. The five countries that exported the most coal in {year} and every other country together, as shares of the world's {world:,.0f} million short tons.",
        "sentence": f"Indonesia exported {rows[0]['value']:,.0f} million short tons of coal in {year}, {rows[0]['share']:.1f} percent of the world's coal exports and the most of any country.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["country", f"coal_exports_million_short_tons_{year}", "pct_of_world_exports"], [[q["label"], q["value"], q["share"]] for q in rows] + [["World", r(world, 2), 100.0]]),
    }


def f_ercot_range():
    fid, table = "ercot_west_daily_price_range", "ercot_zone_prices_history"
    small = bq.CACHE / f"{table}.rtm4.next.csv"       # the four load zones' real-time rows, the small file the first builder keeps
    if not small.exists():
        d = read(table, cols=("ts_utc", "value", "market", "node"), keep=lambda c: (c["market"] == "ercot_rtm") & c["node"].isin([z for z, _ in bq.ZONES]))
        d.to_csv(small, index=False)
    a = reproduce("prices/wide-spread-days-ercot-lz-west.reproduce.py", small)
    d = pd.read_csv(small, dtype=str, keep_default_na=False)
    d = d[d["node"] == "LZ_WEST"].copy()
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    d = d.dropna(subset=["value"])
    d["hour"] = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.floor("h")
    h = d.groupby("hour", as_index=False)["value"].mean()
    local = h["hour"].dt.tz_convert("America/Chicago")
    h["day"], h["year"] = local.dt.strftime("%Y-%m-%d"), local.dt.year.to_numpy()
    # way B, apart from the draft's grouped frame: each local day's hours gathered one by one
    lo, hi, n = {}, {}, {}
    for day, v in zip(h["day"].to_numpy(), h["value"].to_numpy()):
        lo[day] = v if day not in lo else min(lo[day], v)
        hi[day] = v if day not in hi else max(hi[day], v)
        n[day] = n.get(day, 0) + 1
    days = [k for k in sorted(n) if n[k] >= 20]
    by = {}
    for k in days:
        by.setdefault(int(k[:4]), []).append((lo[k], hi[k]))
    fullest = max(a[y][1] for y in a)
    this = datetime.date.today().year
    years = [y for y in sorted(a) if a[y][1] >= 0.9 * fullest and y < this]
    rows = []
    g = h[h.groupby("day")["value"].transform("size") >= 20].groupby("day").agg(year=("year", "first"), pmax=("value", "max"), pmin=("value", "min"))
    for y in years:
        pairs = np.array(by[y])
        share = 100.0 * float(((pairs[:, 1] - pairs[:, 0]) >= 50.0).mean())
        agree(fid, f"{y} share of days", a[y][0], share, "the draft's reproduce script", "this file: each day's hours gathered one by one")
        agree(fid, f"{y} days", a[y][1], len(pairs), "the draft's reproduce script", "this file", tol=0)
        s = g[g["year"] == y]
        agree(fid, f"{y} median daily low", float(s["pmin"].median()), float(np.median(pairs[:, 0])), "this file: a grouped frame", "this file: each day's hours gathered one by one")
        agree(fid, f"{y} median daily high", float(s["pmax"].median()), float(np.median(pairs[:, 1])), "this file: a grouped frame", "this file: each day's hours gathered one by one")
        rows.append({"label": str(y), "low": r(np.median(pairs[:, 0]), 2), "high": r(np.median(pairs[:, 1]), 2), "note": r(share, 1)})
    f = facts(table)
    return {
        "id": fid, "topic": "power price spreads", "years": len(years), "series": [q["note"] for q in rows],
        "title": f"ERCOT West daily low and high power price, {years[0]}-{years[-1]}",
        "chart": {"type": "range", "fmt": {"decimals": 0}, "unit": "USD per MWh", "rows": rows, "mark": str(years[-1]), "note": "% of days with a gap of USD 50 or more"},
        "source": f"Source: ERCOT, historical real-time settlement point prices, West load zone. ERW table {table}. Each bar runs from the median of the days' lowest hourly price to the median of their highest, in USD per MWh, by Central-time day; the percent above a bar is the share of the year's days whose highest hour was at least USD 50 per MWh above the lowest.",
        "sentence": f"On {rows[-1]['note']:.0f} percent of the days of {years[-1]} the highest hourly real-time price in ERCOT's West load zone was at least USD 50 per MWh above the day's lowest, against {rows[0]['note']:.0f} percent of days in {years[0]}.",
        "table": [table], "publisher": "Electric Reliability Council of Texas (ERCOT)", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "median_daily_low_usd_per_mwh", "median_daily_high_usd_per_mwh", "pct_of_days_gap_50_or_more"], [[q["label"], q["low"], q["high"], q["note"]] for q in rows]),
    }


SOURCES = [("COW", "Coal"), ("NG", "Natural gas"), ("NUC", "Nuclear"), ("HYC", "Hydro"), ("SUN", "Solar"), ("BIO", "Biomass")]
ORDINAL = {1: "largest", 2: "second largest", 3: "third largest", 4: "fourth largest", 5: "fifth largest", 6: "sixth largest"}


def f_southeast_ranks():
    fid, table, sts = "georgia_alabama_power_by_rank", "eia_state_generation_monthly", ["GA", "AL"]
    a = reproduce("regions/coal-share-st-se-cow.reproduce.py", bq.path_of(table))
    want = [f"eia:generation:{s}:{k}" for s in sts for k in [c for c, _ in SOURCES] + ["ALL"]]
    d = read(table, keep=lambda c: (c["variable"] == "net_generation") & c["entity"].isin(want))
    p = d["entity"].str.split(":", expand=True)
    d["state"], d["fuel"], d["year"] = p[2], p[3], year_of(d)
    years = sorted(a)
    t = d[d["year"].isin(years)].pivot_table(index="year", columns="fuel", values="value", aggfunc="sum").reindex(columns=[c for c, _ in SOURCES] + ["ALL"]).fillna(0.0)
    share = {name: [100.0 * t.loc[y, code] / t.loc[y, "ALL"] for y in years] for code, name in SOURCES}
    for i, y in enumerate(years):
        agree(fid, f"Coal {y}, the draft", a[y][0], share["Coal"][i], "the draft's reproduce script", "this file: a pivot by source")
        x = d[d["year"] == y]
        for code, name in SOURCES:
            second = 100.0 * x.loc[x["fuel"] == code, "value"].sum() / x.loc[x["fuel"] == "ALL", "value"].sum()
            agree(fid, f"{name} {y}", second, share[name][i], "this file: the year's rows summed", "this file: a pivot by source")
    ranks = {name: [] for _, name in SOURCES}
    for i in range(len(years)):
        order = sorted(ranks, key=lambda nm: -share[nm][i])
        for k, nm in enumerate(order):
            ranks[nm].append(k + 1)
    series = [{"name": name, "ranks": ranks[name], "first": r(share[name][0], 1), "last": r(share[name][-1], 1)} for _, name in SOURCES]
    series.sort(key=lambda q: q["ranks"][-1])
    coal = next(q for q in series if q["name"] == "Coal")
    ahead = [q["name"].lower() for q in series if q["ranks"][-1] < coal["ranks"][-1]]
    after = "" if not ahead else " after " + " and ".join(ahead)
    f = facts(table)
    return {
        "id": fid, "topic": "Southeast power", "years": len(years), "series": [r(v, 3) for v in share["Coal"]],
        "title": f"Georgia and Alabama power sources by rank, {years[0]}-{years[-1]}",
        "chart": {"type": "ranks", "fmt": {"decimals": 0, "suffix": "%"}, "x": [str(y) for y in years], "series": series, "mark": "Coal"},
        "source": f"Source: {EIA}, Electric Power Monthly, net generation by state and energy source, all sectors. ERW table {table}. Georgia and Alabama together: each source's place by its share of the two states' net generation in the year, among six sources; the percent beside a name is its share; solar is utility-scale.",
        "sentence": f"Coal generated {coal['last']:.1f} percent of the electricity of Georgia and Alabama in {years[-1]}, the {ORDINAL[coal['ranks'][-1]]} source{after}, against {coal['first']:.1f} percent in {years[0]}, when it was the {ORDINAL[coal['ranks'][0]]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year"] + [f"{n.lower().replace(' ', '_')}_pct" for _, n in SOURCES], [[str(y)] + [r(share[n][i], 2) for _, n in SOURCES] for i, y in enumerate(years)]),
    }


def f_greece_coal():
    fid, table, ent = "greece_coal_share_by_month", "eurostat_electricity_monthly", "eurostat_elec:EL"
    a = reproduce("world_power/eu-share-coal-eu-el.reproduce.py", bq.path_of(table))
    d = read(table, keep=lambda c: (c["entity"] == ent) & c["variable"].isin(["net_production:C0000", "net_production:TOTAL"]))
    d["year"], d["month"] = year_of(d), d["ts_utc"].str[5:7].astype(int)
    years = sorted(a)
    t = d[d["year"].isin(years)].pivot_table(index=["year", "month"], columns="variable", values="value", aggfunc="sum")
    lines = []
    for y in years:
        yr = 100.0 * t.loc[y, "net_production:C0000"].sum() / t.loc[y, "net_production:TOTAL"].sum()
        agree(fid, f"{y}", a[y][0], yr, "the draft's reproduce script", "this file: a pivot by year and month, the months summed")
        vals = []
        for m in range(1, 13):
            x = d[(d["year"] == y) & (d["month"] == m)]
            second = 100.0 * x.loc[x["variable"] == "net_production:C0000", "value"].sum() / x.loc[x["variable"] == "net_production:TOTAL", "value"].sum()
            first = 100.0 * t.loc[(y, m), "net_production:C0000"] / t.loc[(y, m), "net_production:TOTAL"]
            agree(fid, f"{MONTHS[m - 1]} {y}", second, first, "this file: the month's two rows read alone", "this file: a pivot by year and month")
            vals.append(r(first, 2))
        lines.append({"name": str(y), "values": vals, "year": r(yr, 2)})
    f = facts(table)
    return {
        "id": fid, "topic": "Europe's coal", "years": len(years), "series": [q["year"] for q in lines],
        "title": f"Coal share of power in Greece by month, {years[0]}-{years[-1]}",
        "chart": {"type": "yearlines", "fmt": {"decimals": 0, "suffix": "%"}, "x": MONTHS, "lines": lines, "mark": str(years[-1]), "base": str(years[0])},
        "source": f"Source: Eurostat, monthly electricity statistics, net electricity production from coal and manufactured gases and in total. ERW table {table}. Coal's share of Greece's net production in each month, one line a year; {years[0]} and {years[-1]} are named.",
        "sentence": f"Coal and manufactured gases generated {lines[-1]['year']:.1f} percent of Greece's electricity in {years[-1]}, against {lines[0]['year']:.1f} percent in {years[0]}.",
        "table": [table], "publisher": "Eurostat", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year"] + [m.lower() + "_pct" for m in MONTHS] + ["year_pct"], [[q["name"]] + q["values"] + [q["year"]] for q in lines]),
    }


def f_texas_cold():
    fid, table, ent = "texas_january_2026_daily_demand", "eia930_daily_demand", "eia930:TEX"
    d = read(table, keep=lambda c: (c["entity"] == ent) & (c["variable"] == "demand_mwh"))
    d["year"], d["md"] = year_of(d), d["ts_utc"].str[5:10]
    lo_day, hi_day, event = "01-23", "02-02", 2026          # the days /events gives to the late January 2026 cold (the shortlist's draft cold-2026-tex)
    x = d[(d["md"] >= lo_day) & (d["md"] <= hi_day)]
    n = x.groupby("year")["md"].nunique()
    years = sorted(int(y) for y in n.index if n[y] == 11)
    if event not in years:
        raise SystemExit(f"{fid}: the table does not hold the eleven days of {event}")
    others = [y for y in years if y != event]
    t = x[x["year"].isin(years)].pivot_table(index="md", columns="year", values="value", aggfunc="sum") / 24.0
    days = list(t.index)
    # a second way: each day's one row read alone, MWh over 24 hours
    for y in years:
        for md in days:
            one = d.loc[(d["ts_utc"].str[:10] == f"{y}-{md}"), "value"]
            agree(fid, f"{y}-{md}", float(one.iloc[0]) / 24.0 if len(one) == 1 else float("nan"), t.loc[md, y], "this file: the day's one row read alone", "this file: a pivot by day and year")
    peak = {y: float(t[y].max()) for y in years}
    mean_others = float(np.mean([peak[y] for y in others]))
    second_mean = sum(max(float(d.loc[d["ts_utc"].str[:10] == f"{y}-{md}", "value"].iloc[0]) for md in days) for y in others) / 24.0 / len(others)
    agree(fid, f"mean of the other {len(others)} years' highest days", second_mean, mean_others, "this file: each year's highest row, summed and divided", "this file: a pivot's column maxima averaged")
    pk_day = t[event].idxmax()
    lab = lambda md: f"{int(md[3:])} {MONTHS[int(md[:2]) - 1]}"  # noqa: E731
    f = facts(table)
    above = 100.0 * (peak[event] / mean_others - 1.0)
    return {
        "id": fid, "topic": "cold weather demand", "years": None, "series": None,
        "title": f"Texas daily power demand, late January {event}",
        "chart": {"type": "band", "fmt": {"decimals": 0, "suffix": " MW"}, "x": [lab(md) for md in days], "line": {"name": str(event), "values": [r(t.loc[md, event], 0) for md in days]},
                  "low": [r(t.loc[md, others].min(), 0) for md in days], "high": [r(t.loc[md, others].max(), 0) for md in days], "band": f"{others[0]} to {others[-1]}, lowest to highest"},
        "source": f"Source: {EIA}, Hourly Electric Grid Monitor (Form EIA-930), daily demand, Texas region. ERW table {table}. Each day's demand as an average rate in MW (the day's MWh over 24 hours); the band runs from the lowest to the highest of the same calendar day in {others[0]} to {others[-1]}.",
        "sentence": f"Demand in Texas (EIA's region) averaged {peak[event]:,.0f} MW on {lab(pk_day)} {event}, its highest day from {lab(lo_day)} to {lab(hi_day)}, {above:.1f} percent above the mean of the same days' highest in {others[0]} to {others[-1]} ({mean_others:,.0f} MW).",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["day"] + [f"mean_mw_{y}" for y in years], [[lab(md)] + [r(t.loc[md, y], 0) for y in years] for md in days]),
    }


# the chart forms of the first fourteen (build_queue.py): none is taken again here
FIRST_FORMS = {"columns", "area", "stairs", "multiples", "heat", "stack", "grid100", "line", "diverging", "dots", "ribbon", "slope", "blocks", "bars"}
MAKERS = [f_eu_wind, f_oppd_sales, f_coal_exports, f_ercot_range, f_southeast_ranks, f_greece_coal, f_texas_cold]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--first", type=int, default=len(MAKERS), help="build only the first N of the seven")
    args = ap.parse_args()
    bq.CACHE = Path(args.cache)
    tests, findings = {}, []
    for i, make in enumerate(MAKERS[:args.first]):
        f = make()
        years, series = f.pop("years"), f.pop("series")
        if years is not None:
            if years < bq.MIN_YEARS:
                raise SystemExit(f"{f['id']}: a finding over time on {years} full years; the floor is {bq.MIN_YEARS}")
            tests[f["id"]] = {"years": years, **bq.sign_flip(series)}
        if not f["source"].startswith("Source: "):
            raise SystemExit(f"{f['id']}: the source line does not begin with its label")
        for word in ("battery", "batteries", "storage"):
            if word in (f["title"] + f["sentence"]).lower():
                raise SystemExit(f"{f['id']}: the words name {word}")
        if f["chart"]["type"] in FIRST_FORMS or f["chart"]["type"] in [x["chart"]["type"] for x in findings]:
            raise SystemExit(f"{f['id']}: the chart form {f['chart']['type']} is already in the queue")
        retrieved = f.pop("retrieved")
        one = {"id": f["id"], "date": (START + datetime.timedelta(days=i)).isoformat(), "approved": False, "topic": f["topic"], "title": f["title"], "chart": f["chart"],
               "source": f["source"], "sentence": f["sentence"], "table": f["table"], "publisher": f["publisher"], "read": f["read"], "retrieved": retrieved, "csv": f["csv"]}
        if f.get("note"):
            one["note"] = f["note"]
        findings.append(one)
    (HERE / "findings2.json").write_text(json.dumps(findings, indent=1, ensure_ascii=True) + "\n", encoding="utf-8")
    (HERE / "checks2.json").write_text(json.dumps({"built": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "tests": tests, "drafts_then_and_today": bq.THEN, "checks": bq.CHECKS}, indent=1) + "\n", encoding="utf-8")
    for m in bq.THEN:
        if m["moved"]:
            print(f"moved since the draft: {m['draft']} {m['year']}: the draft gave {m['draft_gave']}, its script gives {m['today']} on the table as read today")
    by = {}
    for c in bq.CHECKS:
        by[c["finding"]] = by.get(c["finding"], 0) + 1
    for f in findings:
        t = tests.get(f["id"])
        print(f"{f['date']} {f['id']:34s} {f['chart']['type']:10s} {by.get(f['id'], 0):4d} figures agree both ways" + (f"; sign-flip p {t['p']} on {t['changes']} yearly changes ({t['how']})" if t else ""))
        print("   ", f["title"])
        print("   ", f["sentence"])
    print(f"{len(findings)} findings, {len(bq.CHECKS)} figures checked both ways, written to {HERE / 'findings2.json'}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
