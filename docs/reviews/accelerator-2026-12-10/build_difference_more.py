#!/usr/bin/env python3
"""The difference, counted, part two: the ERW's public tables beside Electricity Maps and EIA's Hourly Electric Grid Monitor.

Energy Research Warehouse (ERW). Chain 830, part D, 10 December 2026. docs/reviews/accelerator-2026-12-10/.

    python docs/reviews/accelerator-2026-12-10/build_difference_more.py            # writes difference_more.csv and difference_more_totals.md beside this file
    python docs/reviews/accelerator-2026-12-10/build_difference_more.py --check    # recounts and compares with the files; writes nothing; exit 1 on a difference

It adds to build_difference.py and changes nothing of it: the tables, their kinds and the PUDL and Grid Status words
come from that script's own build(). What it reads: warehouse/metadata/coverage.csv only, through that script. It
reads no page of another project: what each one's pages say is written below as rules, each with the marker of the
page it was read from on 10 December 2026 (the markers are rows of the source list in difference.md, section 7).

The rules, and their limits:

- "electricity_maps" is by kind of data, not by table or by zone: its list of zones is drawn by script in its
  application and was not read, so the column rests on its data page [E3], whose signals are each marked "Available
  in: All zones worldwide" except the price. "describes": that page describes this kind of data for a whole grid
  (load, generation and storage by type, physical flows between zones, carbon intensity, the carbon-free share).
  "describes in part": the table holds several grid operators' prices and the page names prices for one region of
  them ("Western US: nodal prices, real-time and historical (no forecast)"). "not found": not found on the pages read.
  A table of demand inside a grid operator (zones, subregions) is "not found": the pages describe whole zones.
- "eia_grid_monitor" is exact, because the ERW reads EIA: "is its data": the table's source report is EIA-930, the
  data the Hourly Electric Grid Monitor publishes [H7], read from EIA's API or its six-month and emissions files.
  "computed from its data": a table the ERW computes from those. "not found": not a data element its About page lists.

"Does not" means "was not found on the pages read". A page not read may say otherwise.
"""
import argparse
import collections
import csv
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_difference as base  # noqa: E402  (the first count: the same tables, kinds and words)

ROOT = base.ROOT
OUT_CSV = os.path.join(HERE, "difference_more.csv")
OUT_MD = os.path.join(HERE, "difference_more_totals.md")

# Electricity Maps, by kind of data: (pattern, word, marker, note). First match wins.
EMAPS = [
    (r"^(eia930_(all_demand|ba_demand_hourly|daily_demand|all_history|region_hourly)|caiso_outlook_demand|bpa_ba_hourly|"
     r"aeso_alberta_load_hourly|ieso_ontario_demand_hourly|elexon_gb_demand_daily)$", "describes", "E3",
     "Load: \"electricity consumption in a grid\", real-time, forecast and historical, \"All zones worldwide\""),
    (r"^(eia930_(all_generation|generation_latest|ba_supply_hourly|ba_wind_solar_hourly|region_fuel_hourly)|caiso_fuel_supply|"
     r"caiso_fuel_supply_history|ercot_wind_solar_output_hourly|ieso_generation_fuel_hourly|energinet_dk_production_hourly|"
     r"energy_charts_(belgium_hourly|central_europe|italy_power|portugal_power|southeast_europe_daily)|ons_brazil_balance_hourly|"
     r"rte_eco2mix_france_halfhourly|ree_spain_balance_monthly|smard_germany_monthly|emi_nz_generation_demand_monthly)$", "describes", "E3",
     "Generation and storage by type: \"how much each energy source generates, including battery and hydro storage\""),
    (r"^(eia930_(all_interchange|ba_interchange_hourly_\d{4}|daily_interchange|daily_total_interchange|event_hourly_interchange)|"
     r"caiso_tie_flows_5min)$", "describes", "E3",
     "Cross-border physical flows: \"physical imports and exports on each border\", flows \"not commercial schedules\""),
    (r"^(carbon_intensity_(hourly|daily|monthly)|eia930_all_emissions|eia930_more_emissions)$", "describes", "E3",
     "Carbon intensity per kWh, imports included, by its own flow tracing and emission factors [E2]; EIA's estimates in tons, which the ERW's tables hold or are computed from, are another publisher's method"),
    (r"^clean_energy_(hourly|summary)$", "describes", "E3",
     "The carbon-free and the renewable percentage, \"including imports\""),
    (r"^(caiso_battery_storage|eia930_all_storage)$", "describes", "E3",
     "Battery storage as a type under generation and storage by type"),
    (r"^(caiso_dam_alert_day_hub_prices)$", "describes", "E3",
     "\"Western US: nodal prices, real-time and historical (no forecast)\"; which nodes was not read"),
    (r"^(iso_dam_hub_prices|iso_rtm_hub_prices|iso_hub_prices_history|iso_zone_prices_history)$", "describes in part", "E3",
     "\"Western US: nodal prices, real-time and historical (no forecast)\": the table's CAISO part only; its other grid operators' prices were not found"),
]

# EIA's Hourly Electric Grid Monitor: a table whose source report is EIA-930 is its data
MONITOR_SOURCE = r"(eia:electricity/rto/|eia:gridmonitor/|eia930:)"
MONITOR_COMPUTED = [
    (r"^(clean_energy_|carbon_intensity_|cost_of_power_carbon$|ai_power_regions$)",
     "computed from EIA's hourly CO2 estimates and EIA-930 generation; the Monitor's About page says EIA itself computes an emissions intensity of generation and of load for each balancing authority"),
    (r"^(ba_supply_monthly$|ba_trade_partners$|interchange_|eia930_demand_growth$|eia930_demand_weather$|eia930_forecast_error_|"
     r"generation_mix_|subregion_demand_growth$|grid_network_|grid_peak_vs_capacity$|eia_annual_crosscheck_ba$|predict_demand_|"
     r"eia930_region_pair_hourly$)",
     "computed from EIA-930 demand, generation, forecast or interchange"),
]


def classify(r):
    t = r["table"]
    word, marker, note = base.first(EMAPS, t, 3)
    if word is None:
        word, marker, note = "not found", "", ""
    if re.search(MONITOR_SOURCE, r["source_report"]):
        mon, mnote = "is its data", "EIA-930, the data the Monitor publishes: " + r["source_report"]
    else:
        hit = base.first(MONITOR_COMPUTED, t, 1)[0]
        mon, mnote = ("computed from its data", hit) if hit else ("not found", "")
    return {
        "table": t,
        "kind": r["kind"],
        "computed_by_erw": r["computed_by_erw"],
        "source_report": r["source_report"],
        "interval": r["interval"],
        "n_rows": r["n_rows"],
        "pudl": r["pudl"],
        "gridstatus": r["gridstatus"],
        "electricity_maps": word,
        "electricity_maps_marker": marker,
        "electricity_maps_note": note,
        "eia_grid_monitor": mon,
        "eia_grid_monitor_marker": "H7" if mon != "not found" else "",
        "eia_grid_monitor_note": mnote,
    }


def build():
    first_rows, _ = base.build()
    rows = [classify(r) for r in first_rows]
    buf = io.StringIO()
    buf.write("# The difference, counted, part two: one row a public table of the ERW, beside Electricity Maps and EIA's Hourly Electric Grid Monitor\n")
    buf.write("# Written by docs/reviews/accelerator-2026-12-10/build_difference_more.py from build_difference.py's rows (coverage.csv); the rules and their page markers are in that script\n")
    buf.write("# electricity_maps is by kind of data for a whole grid (its zone list was not read); eia_grid_monitor says whether the table is EIA-930 itself; \"not found\" means not found on the pages read on 10 December 2026 (difference.md, section 7)\n")
    w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return rows, buf.getvalue()


def n(x):
    return f"{x:,}"


def rows_of(grp):
    return sum(int(r["n_rows"] or 0) for r in grp)


def totals(rows):
    out = []
    T, R = len(rows), rows_of(rows)
    out.append("# The difference, counted, part two: totals")
    out.append("")
    out.append("Energy Research Warehouse (ERW). Written by `build_difference_more.py`; recount with `python docs/reviews/accelerator-2026-12-10/build_difference_more.py --check`. What each word means is in `difference.md`, section 7.")
    out.append("")
    out.append(f"Public tables: {n(T)}. Rows: {n(R)}.")
    out.append("")

    def table(title, col, words):
        out.append(f"## {title}")
        out.append("")
        out.append("| | Tables | Share of tables | Rows | Share of rows |")
        out.append("|---|---:|---:|---:|---:|")
        for k in words:
            grp = [r for r in rows if r[col] == k]
            if grp:
                out.append(f"| {k} | {n(len(grp))} | {100 * len(grp) / T:.1f}% | {n(rows_of(grp))} | {100 * rows_of(grp) / R:.1f}% |")
        out.append(f"| All | {n(T)} | 100.0% | {n(R)} | 100.0% |")
        out.append("")

    ew = ["describes", "describes in part", "not found"]
    mw = ["is its data", "computed from its data", "not found"]
    table("1. Beside Electricity Maps, every public table", "electricity_maps", ew)
    table("2. Beside EIA's Hourly Electric Grid Monitor, every public table", "eia_grid_monitor", mw)

    out.append("## 3. By kind")
    out.append("")
    out.append("| Kind | Tables | Electricity Maps describes | in part | Grid Monitor: is its data | computed from its data | Found beside none of the four |")
    out.append("|---|---:|---:|---:|---:|---:|---:|")

    def none(r):
        return (r["pudl"] == "not listed" and r["gridstatus"] == "not found" and r["electricity_maps"] == "not found"
                and r["eia_grid_monitor"] == "not found")

    kinds = collections.Counter(r["kind"] for r in rows)
    for k, cnt in sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0])):
        grp = [r for r in rows if r["kind"] == k]
        e = collections.Counter(r["electricity_maps"] for r in grp)
        m = collections.Counter(r["eia_grid_monitor"] for r in grp)
        out.append(f"| {k} | {n(cnt)} | {n(e['describes'])} | {n(e['describes in part'])} | {n(m['is its data'])} | {n(m['computed from its data'])} | {n(sum(1 for r in grp if none(r)))} |")
    e = collections.Counter(r["electricity_maps"] for r in rows)
    m = collections.Counter(r["eia_grid_monitor"] for r in rows)
    alone = [r for r in rows if none(r)]
    out.append(f"| All | {n(T)} | {n(e['describes'])} | {n(e['describes in part'])} | {n(m['is its data'])} | {n(m['computed from its data'])} | {n(len(alone))} |")
    out.append("")

    us = [r for r in rows if r["kind"] != "outside the United States"]
    alone_us = [r for r in alone if r["kind"] != "outside the United States"]
    out.append("## 4. Found beside none of the four")
    out.append("")
    out.append(f"Tables that are \"not listed\" beside PUDL and \"not found\" beside Grid Status, Electricity Maps and the Grid Monitor: {n(len(alone))} of {n(T)} "
               f"({n(rows_of(alone))} rows); about the United States only, {n(len(alone_us))} of {n(len(us))}.")
    out.append("")
    src = [r for r in rows if r["eia_grid_monitor"] == "is its data"]
    comp = [r for r in rows if r["eia_grid_monitor"] == "computed from its data"]
    both = [r for r in src if r["electricity_maps"] != "not found"]
    out.append("## 5. The ERW's debt to EIA-930")
    out.append("")
    out.append(f"Tables that are EIA-930's own data: {n(len(src))}, with {n(rows_of(src))} rows ({100 * rows_of(src) / R:.1f}% of the ERW's public rows). "
               f"Tables the ERW computes from them: {n(len(comp))}. Of the {n(len(src))}, {n(len(both))} are also of a kind Electricity Maps' data page describes.")
    out.append("")
    outside = [r for r in rows if r["kind"] == "outside the United States"]
    eo = sum(1 for r in outside if r["electricity_maps"] != "not found")
    out.append("## 6. Outside the United States")
    out.append("")
    out.append(f"Of the ERW's {n(len(outside))} tables about other countries, {n(eo)} are of a kind Electricity Maps' data page describes for a whole grid; the Grid Monitor covers the Lower 48 states only [H7].")
    out.append("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="The ERW's public tables beside Electricity Maps and EIA's Hourly Electric Grid Monitor (chain 830, part D)")
    ap.add_argument("--check", action="store_true", help="recount and compare with the files; write nothing")
    a = ap.parse_args(argv)
    rows, text = build()
    md = totals(rows) + "\n"
    if a.check:
        bad = []
        for path, want in ((OUT_CSV, text), (OUT_MD, md)):
            try:
                with open(path, encoding="utf-8", newline="") as f:
                    have = f.read().replace("\r\n", "\n")
            except OSError:
                have = None
            if have != want:
                bad.append(os.path.basename(path))
        if bad:
            print("differs from a fresh count (coverage.csv has moved, or a file was edited): " + ", ".join(bad))
            return 1
        print(f"the files agree with a fresh count: {len(rows)} tables")
        return 0
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(OUT_MD, "w", encoding="utf-8", newline="") as f:
        f.write(md)
    print(f"wrote {len(rows)} rows to {os.path.relpath(OUT_CSV, ROOT)} and the totals to {os.path.relpath(OUT_MD, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
