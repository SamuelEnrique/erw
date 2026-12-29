"""Finding: "Gas sets the price less often?" (session 170).

The share of hours each year, 2019 to 2026, in which the real-time hub price was below a gas plant's fuel cost (heat
rate times Henry Hub, 7.0 MMBtu per MWh, with 6.5 and 8.0 as a sensitivity), for ERCOT, CAISO and SPP. MISO is paused
and PJM licensed: their placeholders. A grid whose history the warehouse does not hold from 1 January of a year shows
"not held" for that year, never a filled number or a part of a year (the year in course excepted, labeled so).

Tables: ercot_all_hub_prices_history and iso_rtm_hub_prices (ERCOT 15-minute, the hub), iso_hub_prices_history and
iso_rtm_hub_prices (CAISO SP15 and SPP South Hub, 15-minute means, from 2023-07-06), eia_fuel_spot_prices (Henry Hub
daily spot, monthly mean).
"""

import os

import numpy as np
import pandas as pd

from findings_common import METHOD_PAGE, METHOD_URL, NoData, callout, do_destring, do_file, do_sentinels, fmt, now_iso, read_table, to_utc

NAME = "gas_sets_price"
TITLE = "GAS SETS THE PRICE LESS OFTEN?"
KIND = "visual"
HEAT_RATES = [6.5, 7.0, 8.0]
INPUTS = {
    "heat_rate": {"label": "Heat rate (MMBtu per MWh)", "default": 7.0, "choices": HEAT_RATES},
    "first_year": {"label": "First year", "default": 2019, "choices": [2019, 2020, 2021]},
}
TABLES = ["ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_rtm_hub_prices", "eia_fuel_spot_prices"]
CSV_NAME = "erw_2026_gas_share_hours.csv"
GRIDS = [
    # grid, words, timezone, how the hourly price is made
    ("ercot", "ERCOT", "America/Chicago", "HB_HUBAVG, the mean of the four 15-minute settlement point prices in the local hour"),
    ("caiso", "CAISO", "America/Los_Angeles", "TH_SP15_GEN-APND, the mean of the four 15-minute interval means in the local hour"),
    ("spp", "SPP", "America/Chicago", "SPPSOUTH_HUB, the mean of the four 15-minute interval means in the local hour"),
]
# chain 805: CAISO's and SPP's hub in the history table (from 2023-07-06) and in the live table, one series each
HUB_HISTORY = {"caiso": ("caiso_rtm", "TH_SP15_GEN-APND"), "spp": ("spp_rtm", "SPPSOUTH_HUB")}
PLACEHOLDERS = [{"grid": "miso", "words": "MISO", "text": "paused while terms are reviewed"},
                {"grid": "pjm", "words": "PJM", "text": "licensed source needed"}]


def henry_hub_monthly(in_dir):
    g = read_table("eia_fuel_spot_prices", in_dir, usecols=["entity", "variable", "ts_utc", "value"],
                   keep=lambda c: (c["entity"] == "eia:henry_hub") & (c["variable"] == "spot_price") & (c["ts_utc"] >= "2019-01-01"))
    if g.empty:
        raise NoData("eia_fuel_spot_prices has no Henry Hub rows from 2019")
    g["value"] = g["value"].astype(float)
    g["month"] = g["ts_utc"].str[:7]
    return g.groupby("month")["value"].mean().to_dict()


def hourly(d, tz):
    """15-minute (or hourly) rows -> one mean price per local hour, with the local year and month."""
    d = d.copy()
    d["value"] = d["value"].astype(float)
    d["hour_utc"] = to_utc(d["ts_utc"]).dt.floor("h")  # floored in UTC (every grid here is a whole-hour offset), then local
    h = d.groupby("hour_utc", as_index=False)["value"].mean()
    h["hour"] = h["hour_utc"].dt.tz_convert(tz)
    h["year"] = h["hour"].dt.year
    h["month"] = h["hour"].dt.strftime("%Y-%m")
    return h


def grid_hours(grid, first_year, in_dir):
    """The grid's hourly real-time price rows the warehouse holds from first_year, and the span they cover."""
    if grid == "ercot":
        h = read_table("ercot_all_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node", "year"],
                       keep=lambda c: (c["market"] == "ercot_rtm") & (c["node"] == "HB_HUBAVG") & (c["year"].astype(int) >= first_year - 1))
        live = read_table("iso_rtm_hub_prices", in_dir, usecols=["ts_utc", "value", "market", "node"],
                          keep=lambda c: (c["market"] == "ercot_rtm") & (c["node"] == "HB_HUBAVG"))
        d = pd.concat([h[["ts_utc", "value"]], live[["ts_utc", "value"]]]).drop_duplicates("ts_utc")
    elif grid in HUB_HISTORY:
        market, node = HUB_HISTORY[grid]
        h = read_table("iso_hub_prices_history", in_dir, usecols=["ts_utc", "value", "market", "node"],
                       keep=lambda c: (c["market"] == market) & (c["node"] == node))
        live = read_table("iso_rtm_hub_prices", in_dir, usecols=["ts_utc", "value", "market", "node"],
                          keep=lambda c: (c["market"] == market) & (c["node"] == node))
        d = pd.concat([h[["ts_utc", "value"]], live[["ts_utc", "value"]]]).drop_duplicates("ts_utc")
    else:
        raise ValueError(grid)
    if d.empty:
        raise NoData(f"no real-time rows for {grid}")
    return d


def compute(params, in_dir=None):
    first_year = int(params.get("first_year", 2019))
    hh = henry_hub_monthly(in_dir)
    rows, meta = [], {"first_year": first_year, "spans": {}, "missing": []}
    whole = {}
    this_year = pd.Timestamp.now(tz="UTC").year
    for grid, words, tz, how in GRIDS:
        try:
            d = grid_hours(grid, first_year, in_dir)
        except NoData as exc:
            meta["missing"].append({"grid": grid, "reason": str(exc)})
            for y in range(first_year, this_year + 1):
                rows.append({"grid": grid, "year": y, "n_hours": None, "first_hour": None, "last_hour": None,
                             **{f"share_below_hr{hr:g}".replace(".", "p"): None for hr in HEAT_RATES}})
            continue
        h = hourly(d, tz)
        h = h[h["year"] >= first_year]
        h["hh"] = h["month"].map(hh)
        h = h[h["hh"].notna()]
        start = h["hour"].min()
        meta["spans"][grid] = {"first_hour": start.strftime("%Y-%m-%d %H:00"), "last_hour": h["hour"].max().strftime("%Y-%m-%d %H:00"),
                               "n_hours": int(len(h)), "how": how, "tz": tz}
        # chain 805 (L3): a year is drawn only when the grid's prices are held from its first hour; a year begun in
        # its middle (CAISO's and SPP's 2023, from 6 July) is not held, never a part of a year set beside whole ones
        whole_from = start.year if (start.month, start.day, start.hour) == (1, 1, 0) else start.year + 1
        if whole_from > first_year:
            meta["spans"][grid]["part_year_left_out"] = start.year
        by_year = {y: g for y, g in h.groupby("year") if y >= whole_from}
        whole[grid] = by_year.get(this_year - 1)       # chain 1010 (PRI-08): the last whole year's hours, for own_cost
        for y in range(first_year, this_year + 1):
            g = by_year.get(y)
            r = {"grid": grid, "year": y, "n_hours": int(len(g)) if g is not None else None,
                 "first_hour": g["hour"].min().strftime("%Y-%m-%d") if g is not None else None,
                 "last_hour": g["hour"].max().strftime("%Y-%m-%d") if g is not None else None}
            for hr in HEAT_RATES:
                k = f"share_below_hr{hr:g}".replace(".", "p")
                r[k] = float((g["value"] < hr * g["hh"]).mean() * 100) if g is not None and len(g) else None
            rows.append(r)
    # chain 1010 (PRI-08): the last whole year again on each grid's own cost of gas, where the warehouse holds one. It
    # adds a sentence to the card's paragraph and no row to its chart or its download; with a table missing, nothing
    try:
        o = own_cost(whole.get("ercot"), whole.get("caiso"), this_year - 1, texas_gas_monthly(in_dir), allowance_auctions(in_dir), OWN_COST_HEAT_RATE)
        if "ercot_texas_gas" in o or "caiso_with_allowance" in o:
            meta["own_cost"] = o
    except NoData as exc:
        meta["own_cost_not_held"] = str(exc)
    return rows, meta


# ---- chain 1010, item PRI-08: the share on each grid's own cost of gas ------------------------------------------------
# The card sets every grid's price against Henry Hub. Texas plants paid less than Henry Hub in 2025 (the gas of the
# Permian sells below it), so on what they paid fewer of ERCOT's hours sit below fuel cost; a California plant also buys
# a carbon allowance for the CO2 it emits, so with it more of California's hours do. One sentence says both, for the
# last whole year, at the card's own heat rate of 7.0.
OWN_COST_TABLES = ["eia_power_plant_fuel_costs", "carb_auction_allowance_prices"]
OWN_COST_HEAT_RATE = 7.0
CO2_PER_MMBTU = 0.05306   # tonnes of CO2 per MMBtu of natural gas (EPA, 40 CFR part 98, Table C-1), as warehouse/derived/board_page.py holds it


def texas_gas_monthly(in_dir):
    """{month: USD per MMBtu}: EIA's cost of natural gas delivered to Texas power plants (Form EIA-923), by month."""
    g = read_table("eia_power_plant_fuel_costs", in_dir, usecols=["entity", "variable", "ts_utc", "value"],
                   keep=lambda c: (c["entity"] == "eia:plant_fuel_cost:TX:NG") & (c["variable"] == "cost_per_mmbtu"))
    return {t[:7]: float(v) for t, v in zip(g["ts_utc"], g["value"]) if v != ""}


def allowance_auctions(in_dir):
    """[(day, USD per tonne of CO2)], oldest first: the settlement price of California's current auctions."""
    a = read_table("carb_auction_allowance_prices", in_dir, usecols=["entity", "variable", "ts_utc", "value"],
                   keep=lambda c: (c["entity"] == "carb:current_auction") & (c["variable"] == "settlement_price"))
    return sorted((t[:10], float(v)) for t, v in zip(a["ts_utc"], a["value"]) if v != "")


def own_cost(ercot_year, caiso_year, year, texas, auctions, hr=OWN_COST_HEAT_RATE):
    """The share of one whole year's hours below a gas plant's fuel cost, percent, with the plant's own cost of gas:
    ercot_texas_gas: ERCOT's hours against hr x the month's cost of gas to Texas plants (texas: {month: USD/MMBtu});
    caiso_with_allowance: California's hours against hr x Henry Hub plus the allowance of the newest auction at or
    before the hour's day x CO2_PER_MMBTU x hr (auctions: [(day, USD per tonne)]).
    ercot_year and caiso_year are the builder's frames of local hours (hour, value, month, hh), or None. A year with a
    month of Texas cost missing, or with an hour before the first auction held, has no figure: never a part of a year."""
    out = {"year": int(year), "heat_rate": float(hr)}
    if ercot_year is not None and len(ercot_year):
        cost = ercot_year["month"].map(texas)
        if cost.notna().all():
            out["ercot_texas_gas"] = float((ercot_year["value"] < hr * cost).mean() * 100)
    if caiso_year is not None and len(caiso_year) and auctions:
        days = caiso_year["hour"].dt.strftime("%Y-%m-%d")
        price = {d: next((p for a, p in reversed(auctions) if a <= d), None) for d in days.unique()}
        allowance = days.map(price).astype(float)
        if allowance.notna().all():
            out["caiso_with_allowance"] = float((caiso_year["value"] < hr * caiso_year["hh"] + allowance * CO2_PER_MMBTU * hr).mean() * 100)
    return out


def own_cost_words(o):
    """The sentence the card's paragraph ends with, from own_cost's figures; "" with none. Whole percents."""
    if not o:
        return ""
    y, e, c = o.get("year"), o.get("ercot_texas_gas"), o.get("caiso_with_allowance")
    if e is not None and c is not None:
        return f"On the gas Texas plants bought, ERCOT's {y} share is about {fmt(e, 0)}, and with the carbon allowance California's is {fmt(c, 0)}."
    if e is not None:
        return f"On the gas Texas plants bought, ERCOT's {y} share is about {fmt(e, 0)}."
    if c is not None:
        return f"With the carbon allowance California's {y} share is {fmt(c, 0)}."
    return ""


def key(hr):
    return f"share_below_hr{hr:g}".replace(".", "p")


def numbers_from_rows(rows, params=None):
    hr = float((params or {}).get("heat_rate", 7.0))
    k = key(hr)
    years = sorted({r["year"] for r in rows})
    held = [r for r in rows if r[k] is not None]
    last_full = max(y for y in years if y < years[-1])
    first = years[0]
    def at(grid, y):
        for r in rows:
            if r["grid"] == grid and r["year"] == y:
                return r[k]
        return None
    n = {"heat_rate": hr, "first_year": first, "last_full_year": last_full,
         "ercot_first": at("ercot", first), "ercot_last": at("ercot", last_full),
         "ercot_last_hr6p5": next(r[key(6.5)] for r in rows if r["grid"] == "ercot" and r["year"] == last_full),
         "ercot_last_hr8": next(r[key(8.0)] for r in rows if r["grid"] == "ercot" and r["year"] == last_full),
         "ercot_hours_last": next(r["n_hours"] for r in rows if r["grid"] == "ercot" and r["year"] == last_full),
         "n_cells_held": len(held), "n_cells": len(rows), "this_year": years[-1],
         "caiso_this": at("caiso", years[-1]), "spp_this": at("spp", years[-1]),
         "ercot_this": at("ercot", years[-1])}
    # chain 805 (L3): CAISO's and SPP's first whole year held and the last full year, from the history table
    for g in ("caiso", "spp"):
        whole = [y for y in years if y < years[-1] and at(g, y) is not None]
        n[f"{g}_first_year"] = whole[0] if whole else None
        n[f"{g}_first"] = at(g, whole[0]) if whole else None
        n[f"{g}_last"] = at(g, last_full)
        n[f"{g}_hours_this"] = next((r["n_hours"] for r in rows if r["grid"] == g and r["year"] == years[-1]), None)
    return n


def chart(rows, hr):
    years = sorted({r["year"] for r in rows})
    series = []
    for grid, words, _, _ in GRIDS:
        series.append({"name": words, "type": "bar", "unit": "percent of hours",
                       "values": [next((r[key(hr)] for r in rows if r["grid"] == grid and r["year"] == y), None) for y in years],
                       "sensitivity": {f"{h:g}": [next((r[key(h)] for r in rows if r["grid"] == grid and r["year"] == y), None) for y in years] for h in HEAT_RATES},
                       "hours": [next((r["n_hours"] for r in rows if r["grid"] == grid and r["year"] == y), None) for y in years]})
    return {"kind": "grouped_bar", "x": [str(y) for y in years], "x_label": "Year (local)", "series": series,
            "y_left_label": f"percent of hours below {hr:g} x Henry Hub", "placeholders": PLACEHOLDERS}


def swing_words(rows, hr, last):
    """The headline when the first and the last whole year are close (session 30050): the years between are in it. It said
    "the share barely moved" from its two ends alone, over a chart that runs from 33 to 52 percent. Percents are whole."""
    by = {r["year"]: r[key(hr)] for r in rows if r["grid"] == "ercot" and r["year"] <= last and r[key(hr)] is not None}
    if len(by) < 2 or max(by.values()) - min(by.values()) <= 5:
        return "In ERCOT the share barely moved"
    top = max(by, key=by.get)
    after = {y: v for y, v in by.items() if top < y < last}
    low = min(after, key=after.get) if after else None
    if low is None or last not in by or top == min(by) or not by[low] < by[last] < by[top]:
        least = min(by, key=by.get)
        return f"In ERCOT the share ran from {fmt(by[least], 0)} percent in {least} to {fmt(by[top], 0)} percent in {top}"
    # chain 1010 (PRI-07): it read "the share rose to ..., fell to ... and stood at ...". The share of what was not
    # said, and under the card's title a reader took it for the hours in which gas set the price. It counts the
    # opposite, the hours below a gas plant's fuel cost, and now says so. The title is left
    return (f"ERCOT's price sat below a gas plant's fuel cost in {fmt(by[top], 0)} percent of hours in {top}, "
            f"{fmt(by[low], 0)} in {low} and {fmt(by[last], 0)} in {last}")


def card(rows, params, meta):
    hr = float(params.get("heat_rate", 7.0))
    n = numbers_from_rows(rows, params)
    y0, y1 = n["first_year"], n["last_full_year"]
    e0, e1 = n["ercot_first"], n["ercot_last"]
    if e1 is not None and e0 is not None and e1 > e0 + 5:
        sub = "In ERCOT, yes: the hub cleared below a gas plant's fuel cost far more often"
    elif e1 is not None and e0 is not None and e1 < e0 - 5:
        sub = "In ERCOT, no: the hub cleared below a gas plant's fuel cost less often"
    else:
        sub = swing_words(rows, hr, y1)
    spans = meta.get("spans", {})
    others = [(g, w) for g, w, _, _ in GRIDS if g != "ercot" and n.get(f"{g}_first") is not None and n.get(f"{g}_last") is not None]
    other_words = "; ".join(f"{w}'s hub {fmt(n[f'{g}_first'], 1)} percent in {n[f'{g}_first_year']} and {fmt(n[f'{g}_last'], 1)} in {y1}"
                            + (f", {fmt(n[f'{g}_this'], 1)} in {n['this_year']} to date ({fmt(n[f'{g}_hours_this'], 0)} hours)" if n.get(f"{g}_this") is not None else "")
                            for g, w in others)
    part = [f"{w} from {spans[g]['first_hour'][:10]}" for g, w, _, _ in GRIDS if spans.get(g, {}).get("part_year_left_out")]
    why = (f"At {hr:g} MMBtu per MWh, ERCOT's hub average sat below a gas plant's fuel cost in {fmt(e0, 1)} percent of {y0}'s hours and "
           f"{fmt(e1, 1)} percent of {y1}'s ({fmt(n['ercot_hours_last'], 0)} hours). "
           + (f"Over the whole years held: {other_words}. " if others else "")
           + (f"Prices are held for {' and '.join(part)}, so that first part-year is not drawn. " if part else "")
           + f"The heat rate matters: at 6.5 ERCOT's {y1} share is {fmt(n['ercot_last_hr6p5'], 1)} percent and at 8.0 it is {fmt(n['ercot_last_hr8'], 1)}. "
           "An hour below fuel cost is an hour when something cheaper than gas set the price, or gas sold below its cost; the share says how "
           "often, not which. Henry Hub is the national benchmark; a hub whose gas is dearer than Henry Hub reads low.")
    foot = (f"Data: real-time prices by local hour, {y0} to {n['this_year']}: " +
            "; ".join(f"{w}: {spans[g]['how']}, {spans[g]['first_hour']} to {spans[g]['last_hour']} ({fmt(spans[g]['n_hours'], 0)} hours, {spans[g]['tz']})"
                      for g, w, _, _ in GRIDS if g in spans) +
            ". Gas: Henry Hub daily spot (EIA), the calendar month's mean applied to every hour of the month. An hour counts when its price is "
            f"below heat rate x Henry Hub; shares are percent of the year's held hours; {hr:g} MMBtu/MWh on the card, 6.5 and 8.0 in the hover. "
            f"A year a grid's history does not hold from its first hour is not held and not filled; {n['this_year']} is the year to date. "
            "MISO paused, PJM licensed: placeholders.")
    # chain 1010 (PRI-08): the last whole year on each grid's own cost of gas, when compute() worked it out for this
    # year and at this heat rate. The paragraph keeps what it said and ends with one sentence more
    o = meta.get("own_cost")
    said = own_cost_words(o) if o and o.get("year") == y1 and abs(float(o.get("heat_rate", hr)) - hr) < 1e-9 else ""
    if said:
        why += " " + said
        n["own_cost_year"] = o["year"]
        if o.get("ercot_texas_gas") is not None:
            n["ercot_last_texas_gas"] = o["ercot_texas_gas"]
            foot += (" Texas's own gas: EIA's cost of natural gas delivered to Texas power plants (Form EIA-923, eia_power_plant_fuel_costs), "
                     "each month's cost applied to every hour of the month in place of Henry Hub.")
        if o.get("caiso_with_allowance") is not None:
            n["caiso_last_with_allowance"] = o["caiso_with_allowance"]
            foot += (" California's allowance: the settlement price of the newest current auction at or before the hour's day "
                     f"(carb_auction_allowance_prices) x {CO2_PER_MMBTU} tonnes of CO2 per MMBtu x the heat rate, added to heat rate x Henry Hub.")
    return {
        "id": NAME, "title": TITLE, "kind": KIND, "subtitle": sub, "params": {"heat_rate": hr, "first_year": meta["first_year"]},
        "inputs_words": {"heat_rate": f"{hr:g} MMBtu per MWh", "first_year": str(meta["first_year"])},
        "chart": chart(rows, hr),
        "callouts": [
            callout("ERCOT hours below gas fuel cost", str(y0), f"{fmt(e0, 1)}%", str(y1), f"{fmt(e1, 1)}%"),
            callout(f"Hours below gas fuel cost, {y1}", "CAISO", f"{fmt(n['caiso_last'], 1)}%", "SPP", f"{fmt(n['spp_last'], 1)}%"),
            callout(f"ERCOT {y1}, heat rate 6.5 to 8.0", "6.5", f"{fmt(n['ercot_last_hr6p5'], 1)}%", "8.0", f"{fmt(n['ercot_last_hr8'], 1)}%"),
        ],
        "why": why, "footnote": foot, "numbers": n, "placeholders": PLACEHOLDERS,
        "source_line": "Source: ERCOT, CAISO OASIS and SPP real-time prices; EIA Henry Hub spot; ERW tables " + ", ".join(TABLES) + ".",
        "tables": TABLES, "computed_at": now_iso(), "method": METHOD_URL,
        "csv_header": [f"Energy Research Warehouse (ERW): finding {NAME}, {TITLE}", f"Computed {now_iso()} by warehouse/analysis/findings/{NAME}.py; method {METHOD_PAGE}",
                       "Rows: one per grid and local year: held hours and the percent of them with the real-time price below heat rate x Henry Hub (6.5, 7.0, 8.0)",
                       "A blank is a year the warehouse does not hold for that grid. Sources: " + ", ".join(TABLES)],
    }


def stata(params):
    V = ["year", "n_hours", key(6.5), key(7.0), key(8.0)]
    return do_file([
        f"* ERW finding {NAME}: {TITLE}. Reproduces the card's shares from {CSV_NAME}.",
        "clear all",
        f'import delimited "{CSV_NAME}", varnames(5) rowrange(6) stringcols(_all) clear',
        *do_destring(V),
        *do_sentinels(V),
        "sort grid year",
        ["foreach v in share_below_hr6p5 share_below_hr7 share_below_hr8 {",
         "    tabstat `v', by(grid) statistics(mean min max) format(%6.1f)",
         "}"],
        "list grid year n_hours share_below_hr7, sepby(grid) noobs",
    ])


SOURCE_PATH = os.path.abspath(__file__)
