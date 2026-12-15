"""Research answer: for the same flat load, how far apart the cheapest and the dearest public grid are this year.

A flat load takes 1 MW in every hour. Its price at a hub is the plain mean of the day-ahead hourly price over the same
hours, and its price on a grid the plain mean of that grid's main hubs (ERCOT publishes its own hub average); the hours run from 1 January of this year (00:00 UTC) to the latest hour every hub holds.
Chain 910 (session 23061): a whole year named in the question is read instead, from 1 January (00:00 UTC) to the end of 31 December. The public
grids are those whose prices the ERW may show: ERCOT (hub average HB_HUBAVG), CAISO (SP15 and NP15) and SPP (North and
South hubs). NYISO, ISO-NE and MISO are held under a license the ERW does not have and are not compared; PJM's prices are
not in the warehouse. Hours are joined on their UTC start, so every hub is priced over exactly the same hours; an hour
a hub lacks is left out for all of them, and the count of hours used is written.
"""

import os
import re

import pandas as pd

from research_common import NoData, callout, do_file, fmt, read_table, refuse_part_of_year, table_line

NAME = "flat_load_spread_grids"
TITLE = "THE SAME FLAT LOAD, CHEAPEST AND DEAREST GRID"
ASKS = "For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?"
MATCH = [("flat", "same load", "baseload", "round-the-clock", "around the clock", "24/7", "average price"), ("grid", "market", "cheapest", "dearest", "expensive")]
# chain 825 (the laptop's row FV7): the places and the measures this answer covers; a question naming another is refused (engine.pick)
PLACES = {"texas", "ercot", "caiso", "california", "spp", "southwest power pool"}
COVERS = {"price", "cost", "pay", "load"}
# chain 910 (session 23059, the seventh thirty's ic04): "Which month of 2025 was cheapest for a flat 100 MW load at day-ahead prices in
# CAISO?" was picked here by "flat" and "cheapest" and refused for its year. A month of a load's year is the flat-load answer's, by month
# (q_flat_load_dollars_tons, BY_MONTH); this answer reads one figure a grid over this year
AVOID = ("which month", "what month", "each month", "by month", "every month", "month by month", "cheapest month", "dearest month",
         "costliest month", "priciest month", "month of")
# chain 910 (session 23061, the seventh thirty's id06): "Which grid had the lowest average day-ahead price in 2025: ERCOT, CAISO or SPP?" was
# given the answer for CAISO's hubs and refused for the other two grids. A flat load's price on a grid is the grid's mean day-ahead price, so
# this answer takes the words of a mean day-ahead price, and reads a whole year named (this year, to the latest hour every hub holds, if none)
MATCH[0] = MATCH[0] + ("average day-ahead price", "average day ahead price", "mean day-ahead price", "mean day ahead price")
TAKES_QUESTION = True
ANY_YEAR = True
TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices"]
HUBS = [("ERCOT hub average", "ercot", "ercot_dam", "HB_HUBAVG"), ("CAISO SP15", "caiso", "caiso_dam", "TH_SP15_GEN-APND"),
        ("CAISO NP15", "caiso", "caiso_dam", "TH_NP15_GEN-APND"), ("SPP North hub", "spp", "spp_dam", "SPPNORTH_HUB"),
        ("SPP South hub", "spp", "spp_dam", "SPPSOUTH_HUB")]
CSV_NAME = "erw_2026_research_flat_load_spread_grids.csv"
# the publishers whose rows are read from the price tables that also hold a held grid's rows (engine: common.may_read)
READS = {"iso_hub_prices_history": ["CAISO", "SPP"], "iso_dam_hub_prices": ["CAISO", "ERCOT", "SPP"]}


def _year(question):
    # chain 910 (session 23068): a quarter, a half or a season is refused by name (this year so far is read)
    refuse_part_of_year(re.sub(r"(?i)year[- ]to[- ]date|so far", " ", question or ""), "a calendar year named, or this year so far")
    """(the year read, whether it is this year): a year named in the question, or this year. Session 23061."""
    now = pd.Timestamp.now(tz="UTC").year
    years = sorted(set(re.findall(r"(?<![0-9])((?:19|20)\d\d)(?![0-9])", question or "")))
    if len(years) > 1:
        raise NoData("the question names more than one year; this answer reads one whole year, or this year to the latest hour every hub holds")
    year = int(years[0]) if years else now
    if year > now:
        raise NoData(f"{year} has not begun")
    return year, year == now


def compute(in_dir=None, question=None):
    year, this_year = _year(question)
    start, end = f"{year}-01-01T00:00:00Z", f"{year + 1}-01-01T00:00:00Z"
    parts = []
    for words, grid, market, node in HUBS:
        got = []
        if grid == "ercot":
            got.append(read_table("ercot_all_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "year", "retrieved_at"],
                                  keep=lambda c: (c["market"] == market) & (c["node"] == node) & c["year"].isin([str(year - 1), str(year)]) & (c["ts_utc"] >= start) & (c["ts_utc"] < end))[["ts_utc", "value", "retrieved_at"]].assign(table="ercot_all_hub_prices_history"))
        else:
            got.append(read_table("iso_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "retrieved_at"],
                                  keep=lambda c: (c["market"] == market) & (c["node"] == node) & (c["ts_utc"] >= start) & (c["ts_utc"] < end))[["ts_utc", "value", "retrieved_at"]].assign(table="iso_hub_prices_history"))
        got.append(read_table("iso_dam_hub_prices", in_dir, usecols=["ts_utc", "value", "market", "node", "retrieved_at"],
                              keep=lambda c: (c["market"] == market) & (c["node"] == node) & (c["ts_utc"] >= start) & (c["ts_utc"] < end))[["ts_utc", "value", "retrieved_at"]].assign(table="iso_dam_hub_prices"))
        d = pd.concat(got).drop_duplicates("ts_utc", keep="first")
        d = d[(d["ts_utc"] >= start) & (d["ts_utc"] < end) & d["ts_utc"].str.endswith(":00:00Z")]
        if d.empty:
            raise NoData(f"no day-ahead rows for {node} in {year}")
        parts.append(d.assign(hub=words, grid=grid, node=node))
    allp = pd.concat(parts)
    allp["value"] = allp["value"].astype(float)
    counts = allp.groupby("ts_utc")["hub"].nunique()
    common_hours = set(counts[counts == len(HUBS)].index)
    year_hours = int((pd.Timestamp(end) - pd.Timestamp(start)) / pd.Timedelta(hours=1))
    if not this_year and len(common_hours) < 0.95 * year_hours:
        # session 23061: a past year's mean over part of it is not set against another grid's (the floor of q_grid_co2_rate, 95 percent)
        per_hub = allp.groupby("hub")["ts_utc"].nunique()
        raise NoData(f"the five hubs together hold {len(common_hours):,} of the {year_hours:,} hours of {year} (under 95 percent; the fewest, "
                     f"{per_hub.idxmin()}, {int(per_hub.min()):,}); a grid's mean over part of a year is not set against another's")
    allp = allp[allp["ts_utc"].isin(common_hours)]
    first, last = min(common_hours), max(common_hours)
    rows = []
    for words, grid, market, node in HUBS:
        g = allp[allp["hub"] == words]
        by_table = g.groupby("table")["ts_utc"].count().to_dict()
        rows.append({"hub": words, "grid": grid.upper(), "node": node, "market": market, "hours": int(len(g)), "mean_usd_mwh": round(float(g["value"].mean()), 6),
                     "sum_usd": round(float(g["value"].sum()), 4), "first_hour_utc": first, "last_hour_utc": last,
                     "tables": "; ".join(f"{t} {n} hours" for t, n in sorted(by_table.items())), "read": g["retrieved_at"].max()})
    meta = {"tables": [table_line(t, in_dir) for t in TABLES], "first": first, "last": last, "year": year, "this_year": this_year,
            "year_hours": year_hours}
    return rows, meta


def numbers(rows):
    grids = {}
    for r in rows:
        grids.setdefault(r["grid"], []).append(r["mean_usd_mwh"])
    gm = {g: sum(v) / len(v) for g, v in grids.items()}
    cheap_g, dear_g = min(gm, key=gm.get), max(gm, key=gm.get)
    cheap = min(rows, key=lambda r: r["mean_usd_mwh"])
    dear = max(rows, key=lambda r: r["mean_usd_mwh"])
    out = {"hours": rows[0]["hours"], "first_hour_utc": rows[0]["first_hour_utc"], "last_hour_utc": rows[0]["last_hour_utc"],
           "cheapest_grid": cheap_g, "cheapest_grid_usd_mwh": round(gm[cheap_g], 2), "dearest_grid": dear_g, "dearest_grid_usd_mwh": round(gm[dear_g], 2),
           "grid_spread_usd_mwh": round(gm[dear_g] - gm[cheap_g], 2),
           "cheapest_hub": cheap["hub"], "cheapest_hub_usd_mwh": round(cheap["mean_usd_mwh"], 2), "dearest_hub": dear["hub"],
           "dearest_hub_usd_mwh": round(dear["mean_usd_mwh"], 2), "hub_spread_usd_mwh": round(dear["mean_usd_mwh"] - cheap["mean_usd_mwh"], 2)}
    for g, v in gm.items():
        out[f"{g.lower()}_usd_mwh"] = round(v, 2)
    return out


def card(rows, meta, n):
    this_year = meta.get("this_year", True)      # session 23061: a whole year named, or this year to the latest hour every hub holds
    when = "this year" if this_year else f"in {meta['year']}"
    of_year = "" if this_year else f" (of the year's {fmt(meta['year_hours'], 0)})"
    sub = (f"For the same flat load bought day-ahead {when}, {n['dearest_grid']} cost USD {fmt(n['dearest_grid_usd_mwh'], 2)} per MWh and "
           f"{n['cheapest_grid']} USD {fmt(n['cheapest_grid_usd_mwh'], 2)}, USD {fmt(n['grid_spread_usd_mwh'], 2)} apart, over the same {fmt(n['hours'], 0)} hours"
           f"{of_year}")
    grids = sorted({r["grid"] for r in rows}, key=lambda g: n[f"{g.lower()}_usd_mwh"])
    why = (f"Mean day-ahead price over every hour from {n['first_hour_utc'][:13]}:00 UTC to {n['last_hour_utc'][:13]}:00 UTC that all five hubs hold, "
           "each grid the plain mean of its main hubs: " + "; ".join(f"{g} USD {fmt(n[g.lower() + '_usd_mwh'], 2)}" for g in grids)
           + ". By hub: " + "; ".join(f"{r['hub']} USD {fmt(r['mean_usd_mwh'], 2)}" for r in sorted(rows, key=lambda r: r["mean_usd_mwh"]))
           + f". Within one grid the hubs can sit further apart than the grids do: {n['dearest_hub']} and {n['cheapest_hub']} are USD "
           f"{fmt(n['hub_spread_usd_mwh'], 2)} apart. Only the grids whose prices the ERW may show are compared: NYISO, ISO-NE and MISO are held under a "
           "license the ERW does not have, and PJM's prices are not in the warehouse. Day-ahead energy only: no transmission, capacity or delivery charge.")
    order = sorted(rows, key=lambda r: r["mean_usd_mwh"])
    chart = {"kind": "bars_free", "x": [r["hub"] for r in order], "x_label": "Hub (day-ahead)",
             "series": [{"name": "Mean day-ahead price, flat load, USD/MWh", "type": "bar", "unit": "USD/MWh", "values": [round(r["mean_usd_mwh"], 2) for r in order]}],
             "y_left_label": "USD/MWh", "decimals": 2}
    return {"title": TITLE, "subtitle": sub, "why": why, "chart": chart,
            "callouts": [callout("Cheapest and dearest grid", n["cheapest_grid"], f"USD {fmt(n['cheapest_grid_usd_mwh'], 2)}", n["dearest_grid"],
                                 f"USD {fmt(n['dearest_grid_usd_mwh'], 2)}", "per MWh"),
                         callout("Grids apart", "USD per MWh", fmt(n["grid_spread_usd_mwh"], 2), "hours compared", fmt(n["hours"], 0)),
                         callout("Hubs apart", n["cheapest_hub"], f"USD {fmt(n['cheapest_hub_usd_mwh'], 2)}", n["dearest_hub"], f"USD {fmt(n['dearest_hub_usd_mwh'], 2)}", "per MWh")]}


PY = """\"\"\"Reproduces the card's numbers from its CSV (ERW Research, flat_load_spread_grids). Python 3, pandas.\"\"\"
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "%s"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
d["mean"] = d["sum_usd"] / d["hours"]
g = d.groupby("grid")["mean"].mean()
print("hours=%%d" %% d["hours"].iloc[0])
print("cheapest_grid=%%s" %% g.idxmin())
print("cheapest_grid_usd_mwh=%%.2f" %% g.min())
print("dearest_grid=%%s" %% g.idxmax())
print("dearest_grid_usd_mwh=%%.2f" %% g.max())
print("grid_spread_usd_mwh=%%.2f" %% (g.max() - g.min()))
print("hub_spread_usd_mwh=%%.2f" %% (d["mean"].max() - d["mean"].min()))
""" % CSV_NAME


def stata(nhead):
    return do_file([
        "* ERW Research, flat_load_spread_grids: reproduces the card's numbers from its CSV",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames({nhead + 1}) rowrange({nhead + 2}) stringcols(_all) clear',
        "destring hours sum_usd, replace force",
        "gen double mean = sum_usd / hours",
        "quietly summarize mean",
        "display \"hub_spread_usd_mwh=\" %9.2f r(max) - r(min)",
        "collapse (mean) mean (first) hours, by(grid)",
        "sort mean",
        "display \"hours=\" hours[1]",
        "display \"cheapest_grid=\" grid[1]",
        "display \"cheapest_grid_usd_mwh=\" %9.2f mean[1]",
        "display \"dearest_grid=\" grid[_N]",
        "display \"dearest_grid_usd_mwh=\" %9.2f mean[_N]",
        "display \"grid_spread_usd_mwh=\" %9.2f mean[_N] - mean[1]",
    ])


SOURCE_PATH = os.path.abspath(__file__)
