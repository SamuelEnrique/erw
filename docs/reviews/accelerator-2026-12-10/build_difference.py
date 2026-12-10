#!/usr/bin/env python3
"""The difference, counted: every public table of the ERW set beside what PUDL and Grid Status say they hold.

Energy Research Warehouse (ERW). Chain 830, session 15400, 10 December 2026. docs/reviews/accelerator-2026-12-10/.

    python docs/reviews/accelerator-2026-12-10/build_difference.py            # writes difference.csv and difference_totals.md beside this file
    python docs/reviews/accelerator-2026-12-10/build_difference.py --check    # recounts and compares with the files; writes nothing; exit 1 on a difference

What it reads: warehouse/metadata/coverage.csv only (the generated list of every table, its rows and its source
report). It reads no page of another project: what each project holds is written below as rules, each with the marker
of the page it was read from on 10 December 2026 (the markers are rows of the source list in difference.md).

The rules, and their limits:

- One row a public table (license "public" in coverage.csv). Internal tables are left out: a reader cannot have them.
- "kind" is this script's own grouping of the ERW's tables, first matching rule.
- "pudl" is one of four words. "holds": PUDL's pages list this source report. "holds in part": PUDL lists the same
  form or filing with other content, or holds plant by plant the form whose state or national totals the ERW holds
  (the note says which). "planned": a PUDL page names it as wanted or not yet integrated. "not listed": not found on
  the PUDL pages read. A table the ERW computes itself is "not listed" as a table, and "pudl_holds_an_input" says
  whether PUDL holds a source it is computed from.
- "gridstatus" is by kind of data, not by report: Grid Status's catalog is drawn by script and could not be read, so
  the column rests on its own summary [G2] and the index of its documentation [G4]. "describes": those pages describe
  this kind of data for this grid operator. "not found": not found on those two pages.
- "erw_should_read_pudl" marks a table that repeats work PUDL has already done: the same federal form, cleaned and
  linked across years by PUDL, with more years than the ERW holds.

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
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
COVERAGE = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")
OUT_CSV = os.path.join(HERE, "difference.csv")
OUT_MD = os.path.join(HERE, "difference_totals.md")

OUTSIDE_US = (
    r"^(abs_|aeso_|aneel_|asli_|asub_|bcrp_|bfe_|cbs_|censtatd_|cer_|cso_|czso_|desnz_|destatis_|dfe_ni_|dosm_|dst_|"
    r"edf_sei_|elexon_|emi_|energinet_|energy_charts_|epe_|epra_|eurostat_|fbos_|hagstofa_|hagstova_|ieso_|ilr_|"
    r"ine_es_|ncsi_|nve_|ons_|owid_|ree_|rte_|scb_|singstat_|smard_|sne_|sors_|ssb_|stat_kz_|stat_tj_|statat_|"
    r"statbank_|statbel_|statcan_|statec_|statee_|statfi_|statsbots_|statsmu_|wb_electricity_|eia_world_|"
    r"eia_international_|eia_ieo_)"
)

# (pattern on the table's name, kind): the first match wins
KINDS = [
    (OUTSIDE_US, "outside the United States"),
    (r"^(large_load_|utility_large_load_|state_large_load_laws$|ercot_large_load_status$|nyiso_load_queue$|datacenter_queue_positions$)", "large-load rules and tariffs"),
    (r"(_interconnection_queue$|^interconnection_|^iso_queue_|^generator_pipeline_by_grid$)", "queues and waits"),
    (r"(_as_prices|_as_quantities$)", "ancillary services"),
    (r"^(caiso_battery_storage$|eia930_all_storage$|storage_|battery_stack|ercot_storage_|ercot_dam_esr_awards$|ercot_sced_esr_hourly$)", "storage operations and revenue"),
    (r"^(merchant_revenue_monthly$|cost_of_power_(hourly_profile|monthly)$|forecast_tool_parameters$|predict_|price_board_)", "ERW models and boards"),
    (r"(hub_prices|zone_prices|^ercot_rtm_node_prices$|^ercot_rtm_price_adders$|^node_basis_|^hub_price_comparison$|^iso_trader_daily$|"
     r"^iso_rt_top_intervals$|^ercot_peak_premium_|^grid_stress_|^scarcity_hours_by_grid$|^shoulder_hours_monthly$|^constraints_binding_|"
     r"^price_congestion_|^price_years_by_window$)", "wholesale prices and congestion"),
    (r"(interchange|^eia930_region_pair_hourly$|^ba_trade_partners$|^caiso_tie_flows_5min$|^grid_network_)", "interchange"),
    (r"^(eia930_all_emissions$|eia930_more_emissions$|carbon_intensity_|clean_energy_|egrid_|epa_ghg|epa_tri_|eia_co2_state_annual$|"
     r"eia_power_co2_state_annual$|carb_|scripps_|cost_of_power_carbon$)", "emissions"),
    (r"^(eia860|eia861|eia923|eia411|ferc714_|utility_service_territories$|eia_aeo_|epa_needs_units$)", "federal forms"),
    (r"^(policy_|grid_all_alerts$|caiso_grid_emergencies$|ercot_grid_notices$|doe_oe417_events$|event_|known_data_faults$|flex_alert_|"
     r"impact_tax_rules$|doe_grip_selections$)", "policy, alerts and events"),
    (r"^(news_index$|attention_|friction_index_weekly$|ai_energy_published$)", "news and attention"),
    (r"^(energy_deals$|deal_counterparties$|energy_companies$|company_|equity_|irs_soi_energy_credits_annual$|frb_treasury_yields$|"
     r"lbnl_ppa_prices$|lbnl_hybrid_ppa_prices$|lbnl_wind_costs$|lbnl_wind_turbine_orders$|nlr_|battery_sourced_ranges$|cftc_cot_positions$)", "capital and deals"),
    (r"^(noaa_|weather_|region_weather_hourly$|usdm_|usgs_streamflow_daily$|usgs_comcat_|wfigs_|nhc_|gfz_|usbr_|fema_)", "weather, water and hazards"),
    (r"^(eia_gas_|eia_crude_|eia_petroleum_|eia_coal_|eia_fuel_spot_prices$|eia_product_|eia_refinery_|eia_lng_|eia_ngl_|eia_oxygenate_|"
     r"eia_padd_|eia_net_imports_monthly$|eia_drilling_monthly$|eia_basin_|eia_biofuel_plants$|eia_heating_fuel_|eia_regional_retail_fuel_prices$|"
     r"eia_retail_fuel_prices$|eia_hgl_pipelines$|eia_shale_|eia_state_to_state_capacity$|eia_uranium_|eia_wood_pellets_monthly$|"
     r"eia_power_fuel_stocks_monthly$|eia_power_plant_fuel_costs$|eia_primary_energy_monthly$|eia_sector_energy_|eia_seds_|eia_mecs_|eia_recs_|"
     r"eia_cbecs_|gas_balance_weekly$|boem_ogor_|boem_offshore_platforms$|blm_oil_gas_|bsee_|onrr_|rrc_|msha_|doe_lng_export_applications$|"
     r"fhwa_motor_fuel_monthly$|usgs_mcs_critical_minerals$|epa_rfs_|imf_commodity_prices$|wb_commodity_prices_monthly$)", "fuels"),
    (r"^(datacenter_|energy_projects$|ercot_node_|ercot_cdr_units$|ercot_transmission_projects$|hifld_transmission_lines$|ba_boundaries$|"
     r"lbnl_solar_projects$|lbnl_tracking_the_sun$|lbnl_wind_capacity_factors$|ornl_|usace_nid_dams$|uspvdb_|uswtdb_|nrc_|nuclear_fleet_status$|"
     r"blm_ca_renewable_rows$|boem_renewable_leases$|resource_layer_features$|afdc_|epa_lmop_|ai_power_regions$)", "projects, plants and places"),
    (r"^(census_|doe_lead_energy_burden$|doe_useer_employment$|ntd_transit_energy_annual$|frb_utility_output_monthly$)", "people and the economy"),
    (r".", "grid operations (demand, generation, forecasts, curtailment, outages)"),
]

# PUDL, by the ERW table's name: (pattern, word, marker, note). First match wins. Markers are rows of difference.md's source list.
PUDL = [
    (r"^(eia930_all_emissions|eia930_more_emissions)$", "planned", "P4",
     "EIA's hourly CO2 estimates of the EIA-930 spreadsheets. PUDL's EIA-930 page: these spreadsheet data \"have not (yet) been integrated into PUDL\""),
    (r"^eia930_(all_demand|all_generation|all_interchange|all_storage|generation_latest|event_hourly_interchange)$", "holds", "P4",
     "EIA-930. PUDL holds the six-month files from the second half of 2015; the ERW's table here is the newest days, read from EIA's API each hour or day"),
    (r"^eia930_(all_history|ba_demand_hourly|ba_interchange_hourly_\d{4}|ba_supply_hourly|ba_wind_solar_hourly|subba_demand_hourly(_\d{4})?|"
     r"region_fuel_hourly|region_hourly|region_pair_hourly|daily_demand|daily_interchange|daily_total_interchange)$", "holds", "P4",
     "EIA-930: hourly demand, net generation by energy source, interchange and demand by subregion, from the second half of 2015"),
    (r"^eia860m_", "holds", "P5", "EIA-860M, in PUDL's generators changelog table; updated through October 2026 in its release of 8 December 2026 [P3]"),
    (r"^eia860_", "holds", "P5", "EIA-860, 2001 to 2025, cleaned and linked across years"),
    (r"^eia861m_", "holds in part", "P16", "PUDL's EIA-861 page links Form EIA-861M; whether its monthly sales are a PUDL table was not read"),
    (r"^(eia861_|utility_service_territories$)", "holds", "P16", "EIA-861, 2001 to 2025"),
    (r"^(eia923_|eia_annual_generation_ba$)", "holds", "P17", "EIA-923, 2001 to 2026, plant by plant"),
    (r"^eia_aeo_", "holds in part", "P19", "EIA's Annual Energy Outlook, 2023 to 2026: PUDL holds \"a small subset\" of its tables"),
    (r"^ferc714_planning_area_forecasts$", "holds", "P22", "FERC-714. The ERW's table is read from PUDL's own table: this one already builds on PUDL"),
    (r"^nlr_atb_electricity_costs$", "holds", "P21", "The Annual Technology Baseline for electricity"),
    (r"^battery_sourced_ranges$", "holds in part", "P21", "Battery cost ranges taken from the Annual Technology Baseline, which PUDL holds"),
    (r"^equity_(fundamentals_quarterly|universe)$", "holds in part", "P20",
     "Same filings, other content: PUDL extracts companies and ownership from SEC Form 10-K; the ERW reads reported financial figures from EDGAR"),
    (r"^census_county_population$", "holds in part", "P23", "The Census population estimates program: PUDL lists it for its county codes"),
    (r"^eia_gas_storage_(capacity_monthly|state_monthly|type_monthly)$", "holds in part", "P1",
     "EIA's state totals of underground gas storage; PUDL holds Form EIA-191, the monthly report they are compiled from"),
    (r"^(eia_state_generation_monthly|eia_power_fuel_stocks_monthly|eia_power_plant_fuel_costs|eia_capacity_factors_(annual|monthly)|eia_heat_rates_annual)$",
     "holds in part", "P17", "EIA's own totals of Form EIA-923, which PUDL holds plant by plant"),
    (r"^eia_state_capacity_annual$", "holds in part", "P5", "EIA's state totals of Form EIA-860, which PUDL holds generator by generator"),
    (r"^(eia_retail_sales_monthly|eia_retail_electricity_prices|eia_meters_state_annual|eia_net_metering_state_annual|eia_energy_efficiency_state_annual)$",
     "holds in part", "P16", "EIA's state totals of Forms EIA-861 and 861M; PUDL holds EIA-861 utility by utility"),
    (r"^msha_", "planned", "P9", "MSHA mines and production is on PUDL's page of high priority target datasets"),
    (r"^hifld_transmission_lines$", "planned", "P9",
     "PUDL's target page names transmission and distribution network descriptions as wanted and not yet found; this public lines layer is one piece of that"),
]

# For a table the ERW computes: does PUDL hold a source it is computed from? (pattern, note)
INPUT_HELD = [
    (r"^(clean_energy_|ba_supply_monthly$|ba_trade_partners$|interchange_|eia930_demand_growth$|eia930_demand_weather$|eia930_forecast_error_|"
     r"generation_mix_|state_generation_mix_monthly$|subregion_demand_growth$|grid_network_|grid_peak_vs_capacity$|eia_annual_crosscheck_ba$|"
     r"predict_demand_)", "yes: computed from EIA-930 (and EIA-923), which PUDL holds"),
    (r"^(storage_capacity$|storage_buildout_monthly$|storage_owners_monthly$|energy_projects$|generator_pipeline_by_grid$|nuclear_fleet_status$|"
     r"ercot_node_planned_generation$)", "in part: computed in part from EIA-860 and 860M, which PUDL holds"),
    (r"^ferc714_forecast_growth$", "yes: computed from the FERC-714 table the ERW reads from PUDL"),
    (r"^(carbon_intensity_|cost_of_power_carbon$|ai_power_regions$)",
     "in part: computed from EIA's hourly CO2 estimates, which PUDL's page says are not yet integrated, and from EIA-930 generation, which it holds"),
]

# The ERW tables that repeat work PUDL has done well (the reverse count's second half)
READ_PUDL = (
    r"^(eia860_|eia860m_|eia861_|eia923_plant_fuel_monthly$|eia923_fuel_receipts$|eia923_plant_fuel_annual$|eia930_all_history$|"
    r"eia930_ba_demand_hourly$|eia930_ba_interchange_hourly_\d{4}$|eia930_ba_supply_hourly$|eia930_ba_wind_solar_hourly$|"
    r"eia930_subba_demand_hourly_\d{4}$|eia_aeo_|nlr_atb_electricity_costs$|utility_service_territories$)"
)

# Grid Status, by kind of data and grid operator: (pattern, marker, note). A match is "describes"; no match is "not found".
GRIDSTATUS = [
    (r"(hub_prices|zone_prices|^ercot_rtm_node_prices$|^caiso_dam_alert_day_hub_prices$)", "G2", "locational marginal prices for nine grid operators; a nodal database"),
    (r"^(caiso_area_load_hourly|caiso_outlook_demand|caiso_fuel_supply|caiso_fuel_supply_history|caiso_wind_solar_forecast|ercot_zone_load_hourly|"
     r"ercot_wind_solar_forecast|nyiso_zone_load_hourly|spp_mtlf_hourly|ieso_generation_fuel_hourly|ieso_ontario_demand_hourly|aeso_alberta_load_hourly)$",
     "G2", "load, generation and fuel mix, and forecasts, by grid operator"),
    (r"^(caiso|ercot|isone|miso|nyiso|spp)_interconnection_queue$", "G2", "interconnection queues, and an application on them [G4]"),
    (r"^(constraints_binding_hourly|price_congestion_hourly|generation_outages_hourly)$", "G4", "constraints and outages, by grid operator"),
    (r"^(caiso_curtailment_daily|caiso_curtailment_intervals|spp_curtailment_daily)$", "G4", "a changelog entry of 28 August 2023: renewables curtailment"),
    (r"^(caiso_battery_storage|ercot_sced_esr_hourly|ercot_dam_esr_awards)$", "G4", "changelog entries on energy storage (7 December 2023, 2 March 2026); the report behind each was not read"),
    (r"^eia930_(all_|ba_|subba_|daily_|generation_latest|event_hourly|more_emissions)", "G4",
     "a changelog entry of 19 September 2023: EIA data for load, fuel mix, emissions and more"),
]


def first(rules, name, width):
    for rule in rules:
        if re.search(rule[0], name):
            return rule[1:]
    return (None,) * width


def classify(row):
    t = row["table"]
    kind = first(KINDS, t, 1)[0]
    word, marker, note = first(PUDL, t, 3)
    computed = row["tier"] != "source" or row["source_report"].startswith("erw:")
    held = ""
    if word is None:
        word, marker, note = "not listed", "", ""
        if computed:
            note = "A table the ERW computes or extracts; no such table was found on the PUDL pages read"
            held = first(INPUT_HELD, t, 1)[0] or "no"
    gs_marker, gs_note = first(GRIDSTATUS, t, 2)
    return {
        "table": t,
        "kind": kind,
        "tier": row["tier"],
        "computed_by_erw": "yes" if computed else "no",
        "source_report": row["source_report"],
        "interval": row["interval"],
        "ts_min": row["ts_min"],
        "ts_max": row["ts_max"],
        "n_rows": row["n_rows"],
        "pudl": word,
        "pudl_marker": marker,
        "pudl_note": note,
        "pudl_holds_an_input": held,
        "gridstatus": "describes" if gs_marker else "not found",
        "gridstatus_marker": gs_marker or "",
        "gridstatus_note": gs_note or "",
        "erw_should_read_pudl": "yes" if re.search(READ_PUDL, t) else "",
    }


def build():
    with open(COVERAGE, encoding="utf-8", newline="") as f:
        cov = [r for r in csv.DictReader(f) if r["license"] == "public"]
    rows = sorted((classify(r) for r in cov), key=lambda r: r["table"])
    buf = io.StringIO()
    buf.write("# The difference, counted: one row a public table of the ERW (license public in warehouse/metadata/coverage.csv)\n")
    buf.write("# Written by docs/reviews/accelerator-2026-12-10/build_difference.py from coverage.csv; the rules and their page markers are in that script\n")
    buf.write("# pudl and gridstatus say what was found on the pages read on 10 December 2026 (difference.md lists them); \"not listed\" and \"not found\" mean not found on those pages\n")
    w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return rows, buf.getvalue()


def n(x):
    return f"{x:,}"


def totals(rows):
    out = []
    T = len(rows)
    R = sum(int(r["n_rows"] or 0) for r in rows)
    out.append("# The difference, counted: totals")
    out.append("")
    out.append("Energy Research Warehouse (ERW). Written by `build_difference.py` from `difference.csv`'s rows; recount with `python docs/reviews/accelerator-2026-12-10/build_difference.py --check`. What each word means is in `difference.md`.")
    out.append("")
    out.append(f"Public tables: {n(T)}. Rows: {n(R)}.")
    out.append("")

    def table(title, key, order=None):
        c, s = collections.Counter(), collections.Counter()
        for r in rows:
            c[key(r)] += 1
            s[key(r)] += int(r["n_rows"] or 0)
        keys = order or [k for k, _ in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))]
        out.append(f"## {title}")
        out.append("")
        out.append("| | Tables | Share of tables | Rows | Share of rows |")
        out.append("|---|---:|---:|---:|---:|")
        for k in keys:
            if c[k]:
                out.append(f"| {k} | {n(c[k])} | {100 * c[k] / T:.1f}% | {n(s[k])} | {100 * s[k] / R:.1f}% |")
        out.append(f"| All | {n(T)} | 100.0% | {n(R)} | 100.0% |")
        out.append("")

    words = ["holds", "holds in part", "planned", "not listed"]
    table("1. Beside PUDL, every public table", lambda r: r["pudl"], words)
    src = [r for r in rows if r["computed_by_erw"] == "no"]
    comp = [r for r in rows if r["computed_by_erw"] == "yes"]
    out.append("## 2. Beside PUDL, by where the table comes from")
    out.append("")
    out.append("| | Tables | Rows | holds | holds in part | planned | not listed |")
    out.append("|---|---:|---:|---:|---:|---:|---:|")
    for label, grp in (("Read from a publisher", src), ("Computed or extracted by the ERW", comp)):
        c = collections.Counter(r["pudl"] for r in grp)
        out.append(f"| {label} | {n(len(grp))} | {n(sum(int(r['n_rows'] or 0) for r in grp))} | " + " | ".join(n(c[k]) for k in words) + " |")
    held = sum(1 for r in comp if r["pudl_holds_an_input"].startswith("yes"))
    part = sum(1 for r in comp if r["pudl_holds_an_input"].startswith("in part"))
    out.append("")
    out.append(f"Of the {n(len(comp))} tables the ERW computes or extracts, {n(held)} are computed from a source PUDL holds and {n(part)} more in part (column `pudl_holds_an_input`).")
    out.append("")
    us = [r for r in rows if r["kind"] != "outside the United States"]
    c = collections.Counter(r["pudl"] for r in us)
    out.append("## 3. The same count for tables about the United States only")
    out.append("")
    out.append(f"PUDL's stated subject is US energy data [P1]. Leaving out the {n(T - len(us))} tables about other countries: {n(len(us))} tables, of which "
               + ", ".join(f"{n(c[k])} {k}" for k in words) + ".")
    out.append("")
    out.append("## 4. By kind, beside PUDL and Grid Status")
    out.append("")
    out.append("| Kind | Tables | Rows | PUDL holds | holds in part | planned | not listed | Grid Status describes |")
    out.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    kinds = collections.Counter(r["kind"] for r in rows)
    for k, cnt in sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0])):
        grp = [r for r in rows if r["kind"] == k]
        c = collections.Counter(r["pudl"] for r in grp)
        g = sum(1 for r in grp if r["gridstatus"] == "describes")
        out.append(f"| {k} | {n(cnt)} | {n(sum(int(r['n_rows'] or 0) for r in grp))} | " + " | ".join(n(c[w]) for w in words) + f" | {n(g)} |")
    g = sum(1 for r in rows if r["gridstatus"] == "describes")
    c = collections.Counter(r["pudl"] for r in rows)
    out.append(f"| All | {n(T)} | {n(R)} | " + " | ".join(n(c[w]) for w in words) + f" | {n(g)} |")
    out.append("")
    both = [r for r in rows if r["pudl"] == "not listed" and r["gridstatus"] == "not found"]
    both_us = [r for r in both if r["kind"] != "outside the United States"]
    out.append("## 5. Found on neither's pages")
    out.append("")
    out.append(f"Tables that are \"not listed\" beside PUDL and \"not found\" beside Grid Status: {n(len(both))} of {n(T)} "
               f"({n(sum(int(r['n_rows'] or 0) for r in both))} rows); about the United States only, {n(len(both_us))} of {n(len(us))}.")
    out.append("")
    rp = [r for r in rows if r["erw_should_read_pudl"] == "yes"]
    out.append("## 6. Where the ERW repeats PUDL's work")
    out.append("")
    out.append(f"Tables marked `erw_should_read_pudl`: {n(len(rp))}, with {n(sum(int(r['n_rows'] or 0) for r in rp))} rows "
               f"({100 * sum(int(r['n_rows'] or 0) for r in rp) / R:.1f}% of the ERW's public rows). One table already reads PUDL: `ferc714_planning_area_forecasts`.")
    out.append("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="The ERW's public tables beside PUDL and Grid Status (chain 830)")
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
