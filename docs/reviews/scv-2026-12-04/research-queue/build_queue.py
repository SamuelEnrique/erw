"""Energy Research Warehouse (ERW), chain 810 (session 12600, 4 December 2026): the Research queue's builder.

Fourteen findings, one for each day from 4 to 17 December 2026, for the owner to approve or refuse
(docs/reviews/scv-2026-12-04/research-queue.md). Each figure is computed from a warehouse table and computed again a
second way, and the two must agree or the finding is not written:

  way A   the shortlisted draft's own reproduce script (docs/findings/<family>/<slug>.reproduce.py, written by the
          findings hunt on the data machine), run here on the table as read today; or, where no draft's script
          covers the cut, a second computation written apart from the first (named in the check's line)
  way B   this file's own computation

The tables are the warehouse of record's draft on Redivis, read into a cache by runs/c810/wh.py (this laptop holds
few tables; the cache is outside the repository). Nothing is typed: a figure that is not in a table is not drawn.
No model is called. No table is written.

    python docs/reviews/scv-2026-12-04/research-queue/build_queue.py --cache <folder of <table>.next.csv files>

Writes site/data/findings/daily/findings.json (the findings, each with its chart's figures, its sentence, its source
line and its data as rows) and, beside this file, checks.json (every figure both ways, and for a series over years an
exact sign-flip test of its yearly changes: finding 1 of docs/reviews/analysis-model-audit-2026-11-26.md).
"""
import argparse
import datetime
import itertools
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DRAFTS = ROOT / "docs" / "findings"
OUT = ROOT / "site" / "data" / "findings" / "daily" / "findings.json"
CACHE = Path(".")
EIA = "U.S. Energy Information Administration (EIA)"
MIN_YEARS = 8   # a finding over time rests on at least eight full years (the audit's finding 7)

CHECKS = []     # every figure both ways: {"finding", "figure", "a", "b", "how_a", "how_b"}
THEN = []       # a shortlisted draft's own first and last figures, as it gave them and as its script gives them today


# ---- reading ---------------------------------------------------------------------------------------------------------
def path_of(table):
    p = CACHE / f"{table}.next.csv"
    if not p.exists():
        raise SystemExit(f"the table {table} is not in the cache ({p}); pull it with runs/c810/wh.py first")
    return p


def read(table, cols=("entity", "variable", "ts_utc", "value"), keep=None):
    """The table's rows, the columns asked for, read in parts so a long table fits in memory."""
    parts = []
    for ch in pd.read_csv(path_of(table), usecols=list(cols), dtype=str, keep_default_na=False, chunksize=300_000):
        parts.append(ch[keep(ch)] if keep is not None else ch)
    d = pd.concat(parts, ignore_index=True)
    if "value" in d.columns:
        d["value"] = pd.to_numeric(d["value"], errors="coerce")
        d = d.dropna(subset=["value"]).copy()
    return d


def facts(table):
    """When the table was read from the warehouse, and when the warehouse last took it from its publisher."""
    where = (CACHE / f"{table}.next.where.txt").read_text(encoding="utf-8")
    read_day = where.split("Read ")[1][:10]
    newest = ""
    for ch in pd.read_csv(path_of(table), usecols=["retrieved_at"], dtype=str, keep_default_na=False, chunksize=500_000):
        newest = max(newest, ch["retrieved_at"].max())
    return {"read": read_day, "retrieved": newest[:10]}


def reproduce(script, *tables):
    """Way A: a draft's own reproduce script on the tables as read today. {year: (figure, what it rests on)}."""
    out = subprocess.run([sys.executable, str(DRAFTS / script), *[str(t) for t in tables]], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise SystemExit(f"{script} failed: {out.stderr[-600:]}")
    got = {}
    for line in out.stdout.splitlines():
        p = line.split()
        if len(p) == 3 and p[0].isdigit():
            got[int(p[0])] = (float(p[1]), float(p[2]))
    if not got:
        raise SystemExit(f"{script} printed no year")
    # what the draft itself gave when the hunt wrote it (its first line, "# Expected: 2014 1.797, 2025 49.737, ..."),
    # beside what its script gives on the table as read today: a difference is the table having moved, and is said
    head = (DRAFTS / script).read_text(encoding="utf-8").splitlines()[0]
    if head.startswith("# Expected:"):
        for piece in head[len("# Expected:"):].split(",")[:2]:
            p = piece.split()
            if len(p) >= 2 and p[0].isdigit() and int(p[0]) in got:
                now = got[int(p[0])][0]
                THEN.append({"draft": script.rsplit("/", 1)[-1].replace(".reproduce.py", ""), "year": int(p[0]), "draft_gave": float(p[1]), "today": round(now, 6),
                             "moved": bool(abs(now - float(p[1])) > 5e-4 * max(1.0, abs(now)))})
    return got


def agree(finding, figure, a, b, how_a, how_b, tol=5e-6):
    """Both ways give the figure, or the build stops: no finding is written on a figure that does not check."""
    if not (abs(a - b) <= tol * max(1.0, abs(a), abs(b))):
        raise SystemExit(f"{finding}: {figure} does not agree: {a} ({how_a}) against {b} ({how_b})")
    CHECKS.append({"finding": finding, "figure": figure, "a": round(float(a), 6), "b": round(float(b), 6), "how_a": how_a, "how_b": how_b})


def sign_flip(values):
    """A test against chance that holds for a series that wanders (the audit's finding 1): under no drift a yearly change
    is as likely up as down, so the signs of the changes are flipped every way (exactly to 20 changes, else 200,000
    draws with a fixed seed) and p is the share of flips whose total change is at least as large as the one seen."""
    d = np.diff(np.asarray(values, dtype=float))
    seen = abs(d.sum())
    if len(d) <= 20:
        signs = np.array(list(itertools.product((-1.0, 1.0), repeat=len(d))))
        how = "exact"
    else:
        signs = np.random.default_rng(810).choice((-1.0, 1.0), size=(200_000, len(d)))
        how = "200,000 draws"
    p = float((np.abs(signs @ d) >= seen - 1e-12).mean())
    return {"changes": int(len(d)), "up": int((d > 0).sum()), "p": round(p, 5), "how": how, "floor": round(2.0 / 2 ** len(d), 6) if len(d) <= 20 else None}


def year_of(d):
    return d["ts_utc"].str[:4].astype(int)


def rows_csv(name, columns, rows):
    return {"name": name, "columns": columns, "rows": rows}


def r(v, k):
    return round(float(v), k)


# ---- the findings ----------------------------------------------------------------------------------------------------
def f_datacenter_construction():
    fid, table = "datacenter_construction", "census_c30_construction_monthly"
    a = reproduce("queues_deals_datacenters/dc-construction-us-dc-build.reproduce.py", path_of(table))
    d = read(table, keep=lambda c: (c["entity"] == "census_c30:private:data_center") & (c["variable"] == "value_put_in_place"))
    d["year"] = year_of(d)
    b = d.groupby("year")["value"].agg(["sum", "size"])
    years = [int(y) for y in b.index if b.loc[y, "size"] == 12]
    for y in years:
        agree(fid, f"{y}", a[y][0], b.loc[y, "sum"] / 1e9, "the draft's reproduce script", "this file: the twelve months summed")
    pts = [{"label": str(y), "value": r(b.loc[y, "sum"] / 1e9, 3)} for y in years]
    f = facts(table)
    first, last = pts[0], pts[-1]
    return {
        "id": fid, "topic": "datacenters", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"U.S. private datacenter construction, USD billion, {first['label']}-{last['label']}",
        "chart": {"type": "columns", "fmt": {"decimals": 1}, "points": pts},
        "source": f"Source: U.S. Census Bureau, Value of Construction Put in Place (C30), private construction, data center. ERW table {table}. Yearly sums of the monthly values, in nominal dollars, not seasonally adjusted; the latest months are preliminary.",
        # session 12603 (window 3's hostile read, R5): the dollars are nominal, said in the sentence, not only in the source line
        "sentence": f"Private datacenter construction put in place in the United States was USD {last['value']:.1f} billion in {last['label']}, against USD {first['value']:.1f} billion in {first['label']}, in nominal dollars.",
        "table": [table], "publisher": "U.S. Census Bureau", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "value_put_in_place_usd_billion"], [[p["label"], p["value"]] for p in pts]),
    }


def f_lng_share():
    fid, table = "lng_share_of_gas", "gas_balance_weekly"
    a = reproduce("gas/lng-share-us-lng.reproduce.py", path_of(table))
    d = read(table, keep=lambda c: (c["entity"] == "gas_balance:US") & c["variable"].isin(["lng_exports", "dry_production"]))
    d["year"] = year_of(d)
    t = d.pivot_table(index="year", columns="variable", values="value", aggfunc="sum")
    n = d[d["variable"] == "lng_exports"].groupby("year")["ts_utc"].nunique()
    full = [int(y) for y in t.index if n.get(y, 0) == 12 and t.loc[y, "dry_production"] > 0]
    years = [y for y in full if y >= 2015]
    b = {y: 100.0 * t.loc[y, "lng_exports"] / t.loc[y, "dry_production"] for y in years}
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: a pivot of the two series, summed by year")
    pts = [{"label": str(y), "value": r(b[y], 3)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "natural gas", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"U.S. LNG exports as a share of dry gas production, {years[0]}-{years[-1]}",
        "chart": {"type": "area", "fmt": {"decimals": 1, "suffix": "%"}, "points": pts},
        "source": f"Source: {EIA}, Natural Gas Monthly (dry production; liquefied natural gas exports). ERW table {table}. Yearly LNG exports as a percent of the year's dry natural gas production.",
        "sentence": f"U.S. LNG exports were {pts[-1]['value']:.1f} percent of U.S. dry natural gas production in {years[-1]}, against {pts[0]['value']:.1f} percent in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "lng_exports_pct_of_dry_production"], [[p["label"], p["value"]] for p in pts]),
    }


def f_virginia_commercial():
    fid, table = "virginia_commercial_electricity", "eia_seds_state_energy"
    a = reproduce("demand/seds-elec-comm-sd-va.reproduce.py", path_of(table))
    d = read(table, keep=lambda c: c["entity"] == "eia_seds:ESCCB:VA")
    d["year"] = year_of(d)
    b = d.groupby("year")["value"].sum() / 3.412   # trillion Btu to TWh, at 3,412 Btu a kWh
    years = sorted(int(y) for y in b.index)
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: trillion Btu over 3.412")
    pts = [{"label": str(y), "value": r(b[y], 3)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "demand", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"Commercial electricity sales in Virginia, {years[0]}-{years[-1]}",
        "chart": {"type": "stairs", "fmt": {"decimals": 1, "suffix": " TWh"}, "points": pts, "base": str(years[0])},
        "source": f"Source: {EIA}, State Energy Data System, electricity sales to the commercial sector (series ESCCB), Virginia. ERW table {table}. Trillion Btu converted at 3,412 Btu a kWh. The commercial sector includes datacenters.",
        "sentence": f"Electricity sold to commercial customers in Virginia was {pts[-1]['value']:.1f} TWh in {years[-1]}, against {pts[0]['value']:.1f} TWh in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "commercial_electricity_sales_twh"], [[p["label"], p["value"]] for p in pts]),
    }


ZONES = [("LZ_WEST", "West"), ("LZ_NORTH", "North"), ("LZ_SOUTH", "South"), ("LZ_HOUSTON", "Houston")]


def f_ercot_midday():
    fid, table = "ercot_midday_price", "ercot_zone_prices_history"
    nodes = [z for z, _ in ZONES]
    d = read(table, cols=("ts_utc", "value", "market", "node"), keep=lambda c: (c["market"] == "ercot_rtm") & c["node"].isin(nodes))
    # the same rows, kept in a small file of their own, so the draft's script reads them without the whole table in memory
    small = CACHE / f"{table}.rtm4.next.csv"
    d.to_csv(small, index=False)
    a_west = reproduce("prices/midday-discount-ercot-lz-west.reproduce.py", small)
    a_south = reproduce("prices/midday-discount-ercot-lz-south.reproduce.py", small)
    d["hour"] = pd.to_datetime(d["ts_utc"], format="%Y-%m-%dT%H:%M:%SZ", utc=True).dt.floor("h")
    h = d.groupby(["node", "hour"], as_index=False)["value"].mean()
    local = h["hour"].dt.tz_convert("America/Chicago")
    h["year"], h["lhour"] = local.dt.year.to_numpy(), local.dt.hour.to_numpy()
    out, hours = {}, {}
    for (node, y), s in h.groupby(["node", "year"]):
        out[(node, int(y))] = 100.0 * s.loc[(s["lhour"] >= 11) & (s["lhour"] <= 15), "value"].mean() / s["value"].mean()
        hours[(node, int(y))] = len(s)
    fullest = max(hours.values())
    years = sorted({y for (_, y) in out if all(hours.get((n, y), 0) >= 0.9 * fullest for n in nodes)})
    years = [y for y in years if y < datetime.date.today().year]
    for y in years:
        agree(fid, f"West {y}", a_west[y][0], out[("LZ_WEST", y)], "the draft's reproduce script (West)", "this file: hourly means, then local hours 11 to 15 over all hours")
        agree(fid, f"South {y}", a_south[y][0], out[("LZ_SOUTH", y)], "the draft's reproduce script (South)", "this file: hourly means, then local hours 11 to 15 over all hours")
    # the two zones no draft covers: a second computation apart from the first, by sums and counts in local time
    h["mid"] = (h["lhour"] >= 11) & (h["lhour"] <= 15)
    for node in ("LZ_NORTH", "LZ_HOUSTON"):
        for y in years:
            s = h[(h["node"] == node) & (h["year"] == y)]
            second = 100.0 * (s.loc[s["mid"], "value"].sum() / int(s["mid"].sum())) / (s["value"].sum() / len(s))
            agree(fid, f"{node} {y}", second, out[(node, y)], "this file: sums over counts", "this file: means")
    panels = [{"name": name, "values": [r(out[(z, y)], 2) for y in years]} for z, name in ZONES]
    f = facts(table)
    w0, w1 = panels[0]["values"][0], panels[0]["values"][-1]
    return {
        "id": fid, "topic": "power prices", "years": len(years), "series": panels[0]["values"],
        # session 12603 (R7): the chart is a percent of the all-hours mean, not a price; the title says so (60 characters at most)
        "title": "Midday real-time price as a percent of the all-hours mean",
        "chart": {"type": "multiples", "fmt": {"decimals": 0, "suffix": "%"}, "x": [str(y) for y in years], "panels": panels, "mark": "West"},
        "source": f"Source: ERCOT, historical real-time settlement point prices by load zone. ERW table {table}. The mean real-time price from 11:00 to 15:59 Central time as a percent of the zone's mean price over all hours of the year; 100 percent is the all-hours mean.",
        "sentence": f"The midday real-time price in ERCOT's West load zone was {w1:.0f} percent of its all-hours mean in {years[-1]}, against {w0:.0f} percent in {years[0]}.",
        "table": [table], "publisher": "Electric Reliability Council of Texas (ERCOT)", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year"] + [f"{name.lower()}_midday_pct_of_all_hours_mean" for _, name in ZONES],
                        [[str(y)] + [p["values"][i] for p in panels] for i, y in enumerate(years)]),
    }


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def f_reactor_weeks():
    fid, table = "reactor_output_by_week", "nrc_reactor_status"
    a = reproduce("markets_operations/reactor-power-rp-us.reproduce.py", path_of(table))
    d = read(table, keep=lambda c: c["variable"] == "power_pct")
    d["day"] = pd.to_datetime(d["ts_utc"].str[:10])
    d["year"] = d["day"].dt.year
    this = datetime.date.today().year
    years = sorted(int(y) for y in d["year"].unique() if y < this)
    # the draft's yearly figure is the mean of every reactor-day: the same rows, read the same way
    for y in years:
        agree(fid, f"{y}, every reactor-day", a[y][0], d.loc[d["year"] == y, "value"].mean(), "the draft's reproduce script", "this file: the mean of the year's rows")
    # the week of the year: days 1 to 7 are week 1, 8 to 14 week 2, and so on; the last day or two of a year join week 52
    d["week"] = np.minimum((d["day"].dt.dayofyear - 1) // 7, 51)
    grid = d[d["year"].isin(years)].groupby(["year", "week"])["value"].mean().unstack("week")
    # a second way: sums and counts gathered row by row
    sums, counts = {}, {}
    for y, wk, v in zip(d["year"].to_numpy(), d["week"].to_numpy(), d["value"].to_numpy()):
        if y in years:
            sums[(y, wk)] = sums.get((y, wk), 0.0) + v
            counts[(y, wk)] = counts.get((y, wk), 0) + 1
    for y in years:
        for wk in range(52):
            agree(fid, f"{y} week {wk + 1}", sums[(y, wk)] / counts[(y, wk)], grid.loc[y, wk], "this file: sums over counts, row by row", "this file: a grouped mean")
    values = [[r(grid.loc[y, wk], 2) for wk in range(52)] for y in years]
    allw = d[d["year"].isin(years)].groupby("week")["value"].mean()
    lo_w, hi_w = int(allw.idxmin()), int(allw.idxmax())
    start = lambda wk: (datetime.date(2025, 1, 1) + datetime.timedelta(days=7 * wk))  # noqa: E731  a week's first day in a common year
    words = lambda wk: f"{start(wk).day} {MONTHS[start(wk).month - 1]}"  # noqa: E731
    cols = [f"week of {words(wk)}" for wk in range(52)]
    ticks = [{"at": (datetime.date(2025, m, 15).timetuple().tm_yday - 1) // 7, "label": MONTHS[m - 1]} for m in range(1, 13)]
    flat = [v for row in values for v in row]
    f = facts(table)
    return {
        "id": fid, "topic": "nuclear", "years": None, "series": None,
        # session 12603 (R6): an unweighted mean over the reactors reported, a reactor at 0 counted: the average reported
        # reactor's power level, not the fleet's output
        "title": f"U.S. reactor power level by week of the year, {years[0]}-{years[-1]}",
        "chart": {"type": "heat", "fmt": {"decimals": 0, "suffix": "%"}, "rows": [str(y) for y in years], "cols": cols, "values": values, "ticks": ticks,
                  "low": float(np.floor(min(flat))), "high": 100.0},
        "source": f"Source: U.S. Nuclear Regulatory Commission, Power Reactor Status Reports. ERW table {table}. The mean power level of every U.S. power reactor reported that day, as a percent of full power, averaged over each week of the year, unweighted, reactors at 0 percent included; a darker cell is nearer full power.",
        "sentence": f"Across {years[0]} to {years[-1]} the average reported U.S. reactor ran at {allw[hi_w]:.1f} percent of full power in the fullest week of the year (the week of {words(hi_w)}) and at {allw[lo_w]:.1f} percent in the lowest (the week of {words(lo_w)}), reactors reported at 0 percent included.",
        "table": [table], "publisher": "U.S. Nuclear Regulatory Commission (NRC)", **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year"] + [f"week_{wk + 1}" for wk in range(52)], [[str(y)] + values[i] for i, y in enumerate(years)]),
    }


FUELS = [("COW", "Coal"), ("NG", "Natural gas"), ("NUC", "Nuclear"), ("HYC", "Hydro"), ("WND", "Wind"), ("SUN", "Solar")]


def us_generation():
    d = read("eia_state_generation_monthly", keep=lambda c: (c["variable"] == "net_generation") & c["entity"].str.startswith("eia:generation:"))
    p = d["entity"].str.split(":", expand=True)
    d["state"], d["fuel"], d["year"] = p[2], p[3], year_of(d)
    return d


def f_generation_mix(gen):
    fid, table = "us_generation_mix", "eia_state_generation_monthly"
    d = gen[gen["state"] == "US"]
    months = d[d["fuel"] == "ALL"].groupby("year")["ts_utc"].nunique()
    years = sorted(int(y) for y in months.index if months[y] == 12)
    t = d.pivot_table(index="year", columns="fuel", values="value", aggfunc="sum").loc[years]
    share = {name: [100.0 * t.loc[y, code] / t.loc[y, "ALL"] for y in years] for code, name in FUELS}
    share["Other"] = [100.0 - sum(share[name][i] for _, name in FUELS) for i in range(len(years))]
    # a second way: each fuel's twelve months summed one year at a time, over the year's total
    for code, name in FUELS:
        for i, y in enumerate(years):
            s = d[(d["year"] == y)]
            second = 100.0 * s.loc[s["fuel"] == code, "value"].sum() / s.loc[s["fuel"] == "ALL", "value"].sum()
            agree(fid, f"{name} {y}", second, share[name][i], "this file: the year's rows summed", "this file: a pivot by fuel")
    order = ["Coal", "Natural gas", "Nuclear", "Hydro", "Wind", "Solar", "Other"]
    series = [{"name": name, "values": [r(v, 3) for v in share[name]]} for name in order]
    f = facts(table)
    c0, c1, g1 = share["Coal"][0], share["Coal"][-1], share["Natural gas"][-1]
    return {
        "id": fid, "topic": "generation mix", "years": len(years), "series": [r(v, 3) for v in share["Coal"]],
        "title": f"Sources of U.S. electricity generation, {years[0]}-{years[-1]}",
        "chart": {"type": "stack", "fmt": {"decimals": 1, "suffix": "%"}, "x": [str(y) for y in years], "series": series, "mark": "Coal"},
        "source": f"Source: {EIA}, Electric Power Monthly, net generation by energy source, all sectors, utility scale. ERW table {table}. Each source's share of the year's net generation; solar is utility-scale; Other is every source not named.",
        "sentence": f"Coal generated {c1:.1f} percent of U.S. electricity in {years[-1]}, against {c0:.1f} percent in {years[0]}; natural gas generated {g1:.1f} percent in {years[-1]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year"] + [f"{n.lower().replace(' ', '_')}_pct" for n in order], [[str(y)] + [s["values"][i] for s in series] for i, y in enumerate(years)]),
    }


def f_liquids_share():
    fid, table = "us_share_world_liquids", "eia_world_oil_monthly"
    a = reproduce("oil_products_world/us-liquids-share-us-world-liquids.reproduce.py", path_of(table))
    d = read(table, keep=lambda c: c["entity"].isin(["eia_intl:USA:53", "eia_intl:WORL:53"]) & (c["variable"] == "production"))
    d["year"] = year_of(d)
    t = d.pivot_table(index="year", columns="entity", values="value", aggfunc=["sum", "count"])
    years = sorted(int(y) for y in t.index if t.loc[y, ("count", "eia_intl:USA:53")] == 12 and t.loc[y, ("count", "eia_intl:WORL:53")] == 12)
    years = [y for y in years if y >= 1993]
    b = {y: 100.0 * t.loc[y, ("sum", "eia_intl:USA:53")] / t.loc[y, ("sum", "eia_intl:WORL:53")] for y in years}
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: a pivot of the two series, summed by year")
    pts = [{"label": str(y), "value": r(b[y], 3)} for y in years]
    f = facts(table)
    return {
        "id": fid, "topic": "oil", "years": len(years), "series": [p["value"] for p in pts],
        "title": f"U.S. share of world oil and liquids production, {years[0]}-{years[-1]}",
        "chart": {"type": "grid100", "fmt": {"decimals": 1, "suffix": "%"}, "steps": pts, "of": "of world production"},
        "source": f"Source: {EIA}, International Energy Statistics, total petroleum and other liquids production. ERW table {table}. U.S. production as a percent of world production, from monthly figures summed by year. Each square is one percent of world production.",
        "sentence": f"The United States produced {pts[-1]['value']:.1f} percent of the world's petroleum and other liquids in {years[-1]}, against {pts[0]['value']:.1f} percent in {years[0]}.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "us_pct_of_world_liquids_production"], [[p["label"], p["value"]] for p in pts]),
    }


def f_power_co2(gen):
    fid, t1, t2 = "power_co2_per_mwh", "eia_co2_state_annual", "eia_state_generation_monthly"
    a = reproduce("emissions_climate/power-co2-per-mwh-co2mwh-us.reproduce.py", path_of(t1), path_of(t2))
    co2 = read(t1, keep=lambda c: (c["entity"] == "eia_co2:US:EC:TO") & (c["variable"] == "co2"))
    co2["year"] = year_of(co2)
    g = gen[(gen["state"] == "US") & (gen["fuel"] == "ALL")]
    mwh, months = g.groupby("year")["value"].sum(), g.groupby("year")["ts_utc"].nunique()
    years = sorted(int(y) for y in co2["year"] if y >= 2001 and months.get(y, 0) == 12)
    b = {y: 1000.0 * co2.loc[co2["year"] == y, "value"].sum() / mwh[y] for y in years}
    for y in years:
        agree(fid, f"{y}", a[y][0], b[y], "the draft's reproduce script", "this file: tonnes of CO2 over the year's net generation")
    pts = [{"label": str(y), "value": r(b[y], 2)} for y in years]
    f1, f2 = facts(t1), facts(t2)
    return {
        "id": fid, "topic": "emissions", "years": len(years), "series": [p["value"] for p in pts],
        # session 12603 (R4): two scopes, named in the title and the sentence: the electric power sector's CO2 over every
        # sector's net generation (the generation table holds no sector-98 series, only all sectors by fuel)
        "title": f"Power-sector CO2 per MWh of all U.S. generation, {years[0]}-{years[-1]}",
        "chart": {"type": "line", "fmt": {"decimals": 0, "suffix": " kg"}, "points": pts, "zero": True},
        "source": f"Source: {EIA}, state carbon dioxide emissions (electric power sector) and Electric Power Monthly (net generation, all sectors). ERW tables {t1} and {t2}. Kilograms of power-sector CO2 per MWh of all sectors' generation; CO2 data end in {years[-1]}.",
        "sentence": f"The U.S. electric power sector emitted {pts[-1]['value']:.0f} kg of CO2 per MWh of all U.S. net generation in {years[-1]}, against {pts[0]['value']:.0f} kg in {years[0]}.",
        "table": [t1, t2], "publisher": EIA, "read": max(f1["read"], f2["read"]), "retrieved": min(f1["retrieved"], f2["retrieved"]),
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "power_sector_kg_co2_per_mwh"], [[p["label"], p["value"]] for p in pts]),
    }


REGIONS = [("CAL", "California"), ("CAR", "Carolinas"), ("CENT", "Central"), ("FLA", "Florida"), ("MIDA", "Mid-Atlantic"), ("MIDW", "Midwest"), ("NE", "New England"),
           ("NW", "Northwest"), ("NY", "New York"), ("SE", "Southeast"), ("SW", "Southwest"), ("TEN", "Tennessee"), ("TEX", "Texas")]


def f_interchange():
    fid, table = "regional_net_interchange", "eia930_daily_total_interchange"
    d = read(table, keep=lambda c: c["entity"].isin([f"eia930:{k}" for k, _ in REGIONS]) & (c["variable"] == "total_interchange_mwh"))
    d["year"], d["month"] = year_of(d), d["ts_utc"].str[:7]
    days = d.groupby(["year", "entity"])["ts_utc"].nunique().unstack("entity")
    # the latest year in which every region holds at least 360 days
    year = max(int(y) for y in days.index if days.loc[y].min() >= 360 and y < datetime.date.today().year)
    s = d[d["year"] == year]
    rows = []
    for k, name in REGIONS:
        x = s[s["entity"] == f"eia930:{k}"]
        mean_mw = x["value"].sum() / (x["ts_utc"].nunique() * 24.0)
        # a second way: month by month, each month's mean weighted by the days it holds
        m = x.groupby("month")["value"].agg(["sum", "size"])
        second = float((m["sum"] / (m["size"] * 24.0) * m["size"]).sum() / m["size"].sum())
        agree(fid, f"{name} {year}", second, mean_mw, "this file: monthly means weighted by their days", "this file: the year's MWh over its hours held")
        rows.append({"label": name, "value": r(mean_mw, 1), "days": int(x["ts_utc"].nunique())})
    rows.sort(key=lambda q: -q["value"])
    f = facts(table)
    top, low = rows[0], rows[-1]
    short = [q for q in rows if q["days"] < (366 if year % 4 == 0 else 365)]
    held = "" if not short else f" {len(short)} of the 13 regions lack one or two days of the year."
    return {
        "id": fid, "topic": "interchange", "years": None, "series": None,
        "title": f"Net electricity trade of U.S. grid regions, {year}",
        "chart": {"type": "diverging", "fmt": {"decimals": 0, "suffix": " MW"}, "rows": [{"label": q["label"], "value": q["value"]} for q in rows], "right": "Net exporter", "left": "Net importer"},
        "source": f"Source: {EIA}, Hourly Electric Grid Monitor (Form EIA-930), daily total interchange by region. ERW table {table}. The year's net flow as an average rate in MW, trade with Canada and Mexico included.{held}",
        "sentence": f"In {year} the {top['label']} sent out {top['value']:,.0f} MW on average, the most of EIA's thirteen grid regions, and {low['label']} took in {abs(low['value']):,.0f} MW, the most.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["region", "net_interchange_mean_mw", "days_held"], [[q["label"], q["value"], q["days"]] for q in rows]),
    }


def f_queue_wait():
    fid, table, rows_table = "queue_wait_to_operation", "interconnection_queue_summary", "lbnl_interconnection_queue"
    s = read(table, keep=lambda c: (c["entity"] == "queue:us:all") & c["variable"].isin(["on_median_years_to_operation", "on_requests_dated"]))
    s["year"] = year_of(s)
    t = s.pivot_table(index="year", columns="variable", values="value", aggfunc="first")
    # a second way, from the requests themselves: every request that reached operation (the table's status "operating",
    # as warehouse/derived/queue_summary.py reads it) with a request date and an operation date not before it
    q = pd.read_csv(path_of(rows_table), usecols=["status", "q_date", "on_date"], dtype=str, keep_default_na=False)
    q = q[q["status"] == "operating"].copy()
    q["q"], q["on"] = pd.to_datetime(q["q_date"], errors="coerce"), pd.to_datetime(q["on_date"], errors="coerce")
    q = q.dropna(subset=["q", "on"])
    q["wait"] = (q["on"] - q["q"]).dt.days / 365.25
    q = q[q["wait"] >= 0]
    by = q.groupby(q["on"].dt.year)["wait"].agg(["median", "size"])
    years = [int(y) for y in t.index if y in by.index and t.loc[y, "on_requests_dated"] >= 100]
    years = [y for y in years if y >= years[-1] - 11]
    for y in years:
        agree(fid, f"{y} median", by.loc[y, "median"], t.loc[y, "on_median_years_to_operation"], f"this file: the median over the rows of {rows_table}", f"the table {table}", tol=6e-3)
        agree(fid, f"{y} requests", by.loc[y, "size"], t.loc[y, "on_requests_dated"], f"this file: the rows of {rows_table} counted", f"the table {table}")
    rows = [{"label": str(y), "value": r(t.loc[y, "on_median_years_to_operation"], 2), "note": f"{int(t.loc[y, 'on_requests_dated'])} plants"} for y in years]
    f1, f2 = facts(table), facts(rows_table)
    # session 12603 (window 3's hostile read, R10): the first year shown can be a high one (2014: 3.9 years, and no later
    # year as high until 2021), so the sentence says so from the table's own medians rather than leave the span to read
    # as a steady rise; when the first year is not above the next, nothing is added
    v = [q_["value"] for q_ in rows]
    high = ""
    if len(v) > 2 and v[0] > v[1]:
        upto = next((i for i in range(1, len(v)) if v[i] >= v[0]), len(v))
        if upto > 1:
            high = f", a high year: the median was lower in every year from {years[1]} to {years[upto - 1]}"
    return {
        "id": fid, "topic": "interconnection queues", "years": len(years), "series": [q_["value"] for q_ in rows],
        "title": f"Grid connection wait before operation, {years[0]}-{years[-1]}",
        "chart": {"type": "dots", "fmt": {"decimals": 1, "suffix": " yr"}, "rows": rows, "mark": str(years[-1])},
        "source": f"Source: Lawrence Berkeley National Laboratory, Queued Up (2026 edition). ERW tables {table} and {rows_table}. The median time from a plant's interconnection request to its commercial operation, by the year operation began; at least 100 dated plants a year.",
        "sentence": f"Power plants that began operating in {years[-1]} had waited a median of {rows[-1]['value']:.1f} years since their interconnection request, against {rows[0]['value']:.1f} years for those of {years[0]}{high}.",
        "table": [table, rows_table], "publisher": "Lawrence Berkeley National Laboratory", "read": max(f1["read"], f2["read"]), "retrieved": min(f1["retrieved"], f2["retrieved"]),
        "csv": rows_csv(f"erw_research_{fid}.csv", ["operation_year", "median_years_from_request", "plants_dated"], [[q_["label"], q_["value"], int(t.loc[int(q_["label"]), "on_requests_dated"])] for q_ in rows]),
    }


def f_gasoline_crack():
    fid, t1, t2 = "gasoline_over_crude", "eia_product_spot_prices", "eia_fuel_spot_prices"
    a = reproduce("oil_products_world/gasoline-crack-crack-gasoline.reproduce.py", path_of(t1), path_of(t2))
    p = read(t1, keep=lambda c: (c["entity"] == "eia:EER_EPMRU_PF4_RGC_DPG") & (c["variable"] == "spot_price"))
    w = read(t2, keep=lambda c: (c["entity"] == "eia:wti_cushing") & (c["variable"] == "spot_price"))
    m = pd.merge(p.assign(day=p["ts_utc"].str[:10])[["day", "value"]], w.assign(day=w["ts_utc"].str[:10])[["day", "value"]], on="day", suffixes=("_gas", "_wti"))
    m["gas"], m["year"] = m["value_gas"] * 42.0, m["day"].str[:4].astype(int)
    g = m.groupby("year").agg(gas=("gas", "mean"), wti=("value_wti", "mean"), days=("day", "size"))
    this = datetime.date.today().year
    years = [int(y) for y in g.index if g.loc[y, "days"] >= 240 and y < this]
    for y in years:
        agree(fid, f"{y} gap", a[y][0], g.loc[y, "gas"] - g.loc[y, "wti"], "the draft's reproduce script", "this file: the two yearly means on the days both hold, subtracted")
    f1, f2 = facts(t1), facts(t2)
    x = [str(y) for y in years]
    up, lo = [r(g.loc[y, "gas"], 2) for y in years], [r(g.loc[y, "wti"], 2) for y in years]
    gap0, gap1 = up[0] - lo[0], up[-1] - lo[-1]
    # chain 1010, TAX-21 (29 December 2026): the first year's gap is said to be the smallest only when it is, of every
    # year's gap as rounded for the page (1987's 2.04 is, of 39; the next is 1999's 2.60)
    least = gap0 <= min(u - l for u, l in zip(up, lo))
    return {
        "id": fid, "topic": "oil products", "years": len(years), "series": [r(u - l, 2) for u, l in zip(up, lo)],
        "title": f"Gulf Coast gasoline and WTI crude, USD a barrel, {years[0]}-{years[-1]}",
        "chart": {"type": "ribbon", "fmt": {"decimals": 2}, "x": x, "upper": {"name": "Gasoline", "values": up}, "lower": {"name": "WTI crude", "values": lo}, "gap": "Gap"},
        "source": f"Source: {EIA}, spot prices of U.S. Gulf Coast regular gasoline (dollars a gallon times 42) and WTI crude at Cushing. ERW tables {t1} and {t2}. Yearly means in nominal dollars a barrel; the shaded gap is gasoline less crude.",
        "sentence": f"Gulf Coast gasoline averaged USD {gap1:.2f} a barrel above WTI crude in {years[-1]}, against USD {gap0:.2f} in {years[0]}, {'the smallest ' if least else ''}in nominal dollars.",
        "table": [t1, t2], "publisher": EIA, "read": max(f1["read"], f2["read"]), "retrieved": min(f1["retrieved"], f2["retrieved"]),
        "csv": rows_csv(f"erw_research_{fid}.csv", ["year", "gulf_coast_gasoline_usd_per_barrel", "wti_usd_per_barrel", "gap_usd_per_barrel"], [[x[i], up[i], lo[i], r(up[i] - lo[i], 2)] for i in range(len(x))]),
    }


STATES = {"TX": "Texas", "FL": "Florida", "PA": "Pennsylvania", "CA": "California", "IL": "Illinois", "AL": "Alabama", "OH": "Ohio", "GA": "Georgia", "NC": "North Carolina",
          "NY": "New York", "AZ": "Arizona", "WA": "Washington", "MI": "Michigan", "IN": "Indiana", "LA": "Louisiana", "SC": "South Carolina", "VA": "Virginia", "OK": "Oklahoma",
          "TN": "Tennessee", "MO": "Missouri", "NJ": "New Jersey", "MA": "Massachusetts", "MN": "Minnesota", "WI": "Wisconsin", "CO": "Colorado", "KY": "Kentucky", "OR": "Oregon",
          "MD": "Maryland", "NV": "Nevada", "IA": "Iowa", "KS": "Kansas", "MS": "Mississippi", "AR": "Arkansas", "UT": "Utah", "WV": "West Virginia", "NE": "Nebraska", "CT": "Connecticut"}


def f_gas_share_states(gen):
    fid, table = "gas_share_by_state", "eia_state_generation_monthly"
    a_fl = reproduce("regions/gas-share-st-fla-ng.reproduce.py", path_of(table))
    d = gen[(gen["state"] != "US") & gen["state"].str.fullmatch("[A-Z]{2}")]
    months = d[d["fuel"] == "ALL"].groupby(["state", "year"])["ts_utc"].nunique()
    this = datetime.date.today().year
    last = max(int(y) for y in d["year"].unique() if y < this and months.xs(y, level="year").min() == 12)
    first = int(d["year"].min())
    t = d[d["year"].isin([first, last])].pivot_table(index=["state", "year"], columns="fuel", values="value", aggfunc="sum").fillna(0.0)
    top = t.xs(last, level="year")["ALL"].sort_values(ascending=False).head(10).index.tolist()
    rows = []
    for st in top:
        if st not in STATES:
            raise SystemExit(f"{fid}: no name for the state {st}")
        sa, sb = 100.0 * t.loc[(st, first), "NG"] / t.loc[(st, first), "ALL"], 100.0 * t.loc[(st, last), "NG"] / t.loc[(st, last), "ALL"]
        for y, v in ((first, sa), (last, sb)):
            x = d[(d["state"] == st) & (d["year"] == y)]
            second = 100.0 * x.loc[x["fuel"] == "NG", "value"].sum() / x.loc[x["fuel"] == "ALL", "value"].sum()
            agree(fid, f"{STATES[st]} {y}", second, v, "this file: the year's rows summed", "this file: a pivot by fuel")
        rows.append({"label": STATES[st], "a": r(sa, 2), "b": r(sb, 2)})
    fl = next(q for q in rows if q["label"] == "Florida")
    if max(rows, key=lambda q: q["b"])["label"] != "Florida":
        raise SystemExit(f"{fid}: Florida's share is not the highest of the ten; the sentence would be wrong")
    agree(fid, f"Florida {first}", a_fl[first][0], fl["a"], "the draft's reproduce script (Florida)", "this file", tol=1e-4)
    agree(fid, f"Florida {last}", a_fl[last][0], fl["b"], "the draft's reproduce script (Florida)", "this file", tol=1e-4)
    f = facts(table)
    return {
        "id": fid, "topic": "natural gas", "years": None, "series": None,
        "title": f"Natural gas share of power in ten states, {first} and {last}",
        "chart": {"type": "slope", "fmt": {"decimals": 0, "suffix": "%"}, "left": str(first), "right": str(last), "rows": rows, "mark": "Florida"},
        "source": f"Source: {EIA}, Electric Power Monthly, net generation by state and energy source, all sectors. ERW table {table}. Natural gas's share of each state's net generation in the year, for the ten states that generated the most electricity in {last}.",
        "sentence": f"Natural gas generated {fl['b']:.0f} percent of Florida's electricity in {last}, against {fl['a']:.0f} percent in {first}, the highest share among the ten states that generate the most.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["state", f"gas_share_pct_{first}", f"gas_share_pct_{last}"], [[q["label"], q["a"], q["b"]] for q in rows]),
    }


def f_commercial_by_state():
    fid, table = "commercial_sales_by_state", "eia_retail_sales_monthly"
    a_us = reproduce("tariffs_policy/commercial-sales-com-sales-us.reproduce.py", path_of(table))
    d = read(table, keep=lambda c: (c["variable"] == "retail_sales") & c["entity"].str.fullmatch(r"eia:retail_sales:[A-Z0-9]{2}:COM"))
    d["state"], d["year"] = d["entity"].str.split(":").str[2], year_of(d)
    months = d.groupby(["state", "year"])["ts_utc"].nunique()
    this = datetime.date.today().year
    year = max(int(y) for y in d["year"].unique() if y < this and months.xs(y, level="year").min() == 12)
    s = d[d["year"] == year].groupby("state")["value"].sum() / 1e6
    us = float(s["US"])
    states = s.drop(labels=[k for k in s.index if k == "US" or k not in STATES and k not in ("DC",)], errors="ignore")
    every = d[(d["year"] == year) & (d["state"] != "US")].groupby("state")["value"].sum() / 1e6
    agree(fid, f"United States {year}", a_us[year][0], us, "the draft's reproduce script (the United States)", "this file: the US rows summed")
    agree(fid, f"the states summed {year}", float(every.sum()), us, "this file: every state and the District of Columbia summed", "this file: the US rows summed", tol=2e-3)
    top = every.sort_values(ascending=False).head(11)
    rows = []
    for st, v in top.items():
        if st not in STATES:
            raise SystemExit(f"{fid}: no name for the state {st}")
        rows.append({"label": STATES[st], "value": r(v, 2)})
    rows.append({"label": "Other states", "value": r(float(every.sum() - top.sum()), 2)})
    va = next(q for q in rows if q["label"] == "Virginia")
    rank = [q["label"] for q in rows].index("Virginia") + 1
    f = facts(table)
    del states
    return {
        "id": fid, "topic": "demand", "years": None, "series": None,
        "title": f"Commercial electricity sales by state, {year}",
        "chart": {"type": "blocks", "fmt": {"decimals": 0, "suffix": " TWh"}, "rows": rows, "mark": "Virginia"},
        "source": f"Source: {EIA}, Electric Power Monthly (Form EIA-861M), retail sales of electricity to the commercial sector by state. ERW table {table}. The twelve months of {year} summed; each block's area is in proportion to its TWh. The commercial sector includes datacenters.",
        "sentence": f"Commercial customers in Virginia bought {va['value']:.0f} TWh of electricity in {year}, number {rank} among the states, of {us:,.0f} TWh sold to commercial customers in the United States.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["state", f"commercial_sales_twh_{year}"], [[q["label"], q["value"]] for q in rows] + [["United States", r(us, 2)]]),
    }


COUNTRIES = {"CHN": "China", "IND": "India", "USA": "United States", "IDN": "Indonesia", "RUS": "Russia", "JPN": "Japan", "ZAF": "South Africa", "TUR": "Turkiye", "DEU": "Germany",
             "KOR": "South Korea", "VNM": "Vietnam", "AUS": "Australia", "POL": "Poland", "KAZ": "Kazakhstan", "TWN": "Taiwan"}


def f_coal_by_country():
    fid, table = "coal_consumption_by_country", "eia_world_coal_annual"
    a_ind = reproduce("coal_uranium_metals/wc-consumption-wc-ind.reproduce.py", path_of(table))
    d = read(table, cols=("entity", "variable", "ts_utc", "value", "x_area"), keep=lambda c: (c["variable"] == "consumption") & c["entity"].str.endswith(":7") & (c["x_area"] == "country"))
    d["year"], d["iso"] = year_of(d), d["entity"].str.split(":").str[1]
    year = int(d["year"].max())
    s = d[d["year"] == year].groupby("iso")["value"].sum().sort_values(ascending=False) / 1e6
    world = read(table, keep=lambda c: (c["entity"] == "eia_intl:WORL:7") & (c["variable"] == "consumption"))
    w = float(world.loc[year_of(world) == year, "value"].sum() / 1e6)
    top = s.head(8)
    rows = []
    for iso, v in top.items():
        if iso not in COUNTRIES:
            raise SystemExit(f"{fid}: no name for the country {iso}")
        # a second way: the country's one row of the year, read alone
        one = d[(d["iso"] == iso) & (d["year"] == year)]["value"]
        agree(fid, f"{COUNTRIES[iso]} {year}", float(one.iloc[0]) / 1e6 if len(one) == 1 else float("nan"), v, "this file: the country's one row", "this file: a grouped sum")
        rows.append({"label": COUNTRIES[iso], "value": r(v, 2)})
    ind = next(q for q in rows if q["label"] == "India")
    if rows[1]["label"] != "India":
        raise SystemExit(f"{fid}: India is not the second; the sentence would be wrong")
    agree(fid, f"India {year}", a_ind[year][0], ind["value"], "the draft's reproduce script (India)", "this file", tol=1e-4)
    f = facts(table)
    return {
        "id": fid, "topic": "coal", "years": None, "series": None,
        "title": f"Coal consumption by country in {year}, million short tons",
        "chart": {"type": "bars", "fmt": {"decimals": 0}, "rows": rows, "mark": "India"},
        "source": f"Source: {EIA}, International Energy Statistics, coal consumption by country. ERW table {table}. The eight countries that consumed the most coal in {year}, in million short tons; the world consumed {w:,.0f} million.",
        "sentence": f"India consumed {ind['value']:,.0f} million short tons of coal in {year}, the second most of any country, of {w:,.0f} million consumed in the world.",
        "table": [table], "publisher": EIA, **f,
        "csv": rows_csv(f"erw_research_{fid}.csv", ["country", f"coal_consumption_million_short_tons_{year}"], [[q["label"], q["value"]] for q in rows] + [["World", r(w, 2)]]),
    }


# ---- the queue: one finding a day from 4 December 2026, in this order (the owner changes it as he likes) -------------
START = datetime.date(2026, 12, 4)


def main():
    global CACHE
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    args = ap.parse_args()
    CACHE = Path(args.cache)
    gen = us_generation()
    made = [
        f_datacenter_construction(), f_lng_share(), f_virginia_commercial(), f_ercot_midday(), f_reactor_weeks(), f_generation_mix(gen), f_liquids_share(),
        f_power_co2(gen), f_interchange(), f_queue_wait(), f_gasoline_crack(), f_gas_share_states(gen), f_commercial_by_state(), f_coal_by_country(),
    ]
    tests = {}
    findings = []
    for i, f in enumerate(made):
        years, series = f.pop("years"), f.pop("series")
        if years is not None:
            if years < MIN_YEARS:
                raise SystemExit(f"{f['id']}: a finding over time on {years} full years; the floor is {MIN_YEARS}")
            tests[f["id"]] = {"years": years, **sign_flip(series)}
        if not f["source"].startswith("Source: "):
            raise SystemExit(f"{f['id']}: the source line does not begin with its label")
        retrieved = f.pop("retrieved")
        findings.append({"id": f["id"], "date": (START + datetime.timedelta(days=i)).isoformat(), "approved": False, "topic": f["topic"], "title": f["title"], "chart": f["chart"],
                         "source": f["source"], "sentence": f["sentence"], "table": f["table"], "publisher": f["publisher"], "read": f["read"], "retrieved": retrieved, "csv": f["csv"]})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(findings, indent=1, ensure_ascii=True) + "\n", encoding="utf-8")
    (HERE / "checks.json").write_text(json.dumps({"built": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "tests": tests, "drafts_then_and_today": THEN, "checks": CHECKS}, indent=1) + "\n", encoding="utf-8")
    for m in THEN:
        if m["moved"]:
            print(f"moved since the draft: {m['draft']} {m['year']}: the draft gave {m['draft_gave']}, its script gives {m['today']} on the table as read today")
    by = {}
    for c in CHECKS:
        by[c["finding"]] = by.get(c["finding"], 0) + 1
    for f in findings:
        t = tests.get(f["id"])
        print(f"{f['date']} {f['id']:34s} {f['chart']['type']:10s} {by.get(f['id'], 0):4d} figures agree both ways" + (f"; sign-flip p {t['p']} on {t['changes']} yearly changes ({t['how']})" if t else ""))
        print("   ", f["title"])
        print("   ", f["sentence"])
    print(f"{len(findings)} findings, {len(CHECKS)} figures checked both ways, written to {OUT}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
