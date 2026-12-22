#!/usr/bin/env python3
"""Thesis Builder's fit check (chain 905, 14 December 2026). INTERNAL. No model call, no request.

Energy Research Warehouse (ERW), Thesis Builder. The bar of 6 December 2026, line 2: "Every trend has a real number, a
chart from a real series and its source", and the series must bear "on THIS niche rather than on a neighbouring
subject". From 4 to 11 December twenty-seven tries of two niches (nuclear restarts and uprates; datacenter time to power)
failed that line with nearly every reader: the warehouse held no series of either niche's own question, and no rule of
the writer can draw a chart the warehouse does not hold (docs/reviews/review-2026-12-11-thesis.md). So the niche has to
fit the warehouse, and that is checked before the writer starts, before any dollar is spent.

WHAT IT CHECKS
  A niche is matched to the list below (NICHES) by its name or one of its other names. Each listed niche carries its
  own question, written in one sentence, and the series that answer that question, each judged by hand against the
  table's own header when it was listed (OWN rules: a table, an entity, a variable, and the measure it gives). A series
  fits when it is in the run's catalog (a public table held on this machine, a grid held for a license taken out), holds
  at least MIN_POINTS values, is current (a monthly or weekly series has a value within CURRENT_MONTHS months; a yearly
  one a value for one of the last two ended years) and has moved in its last values (a series level for its last
  LEVEL_POINTS values says nothing of what is changing: the NRC's approved uprates, level since 2021, were that).
  Fits are counted by measure (two ways of counting one thing are one measure) and at most two from one table, as the
  run draws them (series.one_chart_a_measure). With fewer than MIN_FIT, the builder refuses the niche by name and says
  what the warehouse holds nearest (NEAR rules, then the catalog's nearest by words).
  A niche not in the list is checked by its words alone: a series fits when its table, entity, variable or title holds
  two of the niche's words or more; the result says so, and the run is not limited to those series.

  The list is the judgment; the check is the arithmetic. A niche is added by writing its question and the series that
  answer it, never by loosening the check.

  python warehouse/thesis/fit.py --niche "merchant battery storage in ERCOT" --in-dir <tables>
  python warehouse/thesis/fit.py --rank --in-dir <tables> [--md docs/state/c905/niche_fit.md]
"""

import argparse
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _series():
    """series.py under the name run.py loads it by ("erw_thesis_series"), so that a run and its fit check share one module."""
    import importlib.util
    if "erw_thesis_series" in sys.modules:
        return sys.modules["erw_thesis_series"]
    spec = importlib.util.spec_from_file_location("erw_thesis_series", os.path.join(HERE, "series.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["erw_thesis_series"] = mod
    spec.loader.exec_module(mod)
    return mod


sr = _series()

MIN_FIT = 2                 # the line of 14 December 2026: "With fewer than two, the builder refuses the niche"
MIN_POINTS = sr.MIN_POINTS  # 8
CURRENT_MONTHS = 15         # a monthly or weekly series: a value in the last fifteen months
LEVEL_POINTS = 4            # a series whose last four values are equal has not moved
PER_TABLE = 2               # at most two charts from one table (series.one_chart_a_measure)
# the grids whose figures the ERW may not show (run.HELD_SERIES; test_session22000_fit checks the two agree)
HELD = re.compile(r"(?:^|[:_|/\s,(])(?:pjm|miso|nyiso|nyis|isone|isne|iso-ne|iso_ne|spp|swpp)(?:[:_|.\-/\s,)]|$)", re.I)


BATTERY = re.compile(r"\b(?:batter(?:y|ies)(?![ -]electric)|(?<!gas )(?<!natural gas )(?<!underground )storage)\b", re.I)      # not a battery electric vehicle, not gas in storage


def own(table, entity, variable, measure, what, order=None):
    """A series that answers a niche's question: the table, regular expressions for the entity and the variable (whole
    match), the measure it gives (two rules of one measure count once) and what it is, in words. order "grew_most"
    (chain 930): of the series the rule matches, the one whose value rose most over its last twelve values comes first."""
    rule = {"table": table, "entity": entity, "variable": variable, "measure": measure, "what": what}
    if order:
        rule["order"] = order
    return rule


def grew_most(hits, points_of):
    """Chain 930 (both readers of LNG try 1 of chain 930: two of three trends on Sabine Pass, flat, while the year's
    growth was at Plaquemines and Corpus Christi): the hits ordered by the rise of their latest value over the value
    twelve points before it (monthly: the same month a year before), largest first; a series with fewer than thirteen
    values, or none read, last, in the catalog's order."""
    def rise(e):
        pts = [q for q in (points_of(e) or []) if q[1] is not None]
        return pts[-1][1] - pts[-13][1] if len(pts) >= 13 else None
    scored = [(rise(e), i, e) for i, e in enumerate(hits)]
    return [e for r_, i, e in sorted(scored, key=lambda x: (x[0] is None, -(x[0] or 0), x[1]))]


def outside(sid, measure, what):
    """A series of the outside catalog (series.OUTSIDE) by its id."""
    return {"id": sid, "measure": measure, "what": what}


# The niches, each with its question and its series. Judged on 14 December 2026 from each table's header and its rows on
# the data machine (runs/c905/cand_tables.txt, table_vars1.txt, table_vars2.txt). The order of OWN is the order a run
# offers them.
NICHES = [
    {"key": "ercot_merchant_storage", "name": "Merchant battery storage in ERCOT",
     "names": ["merchant battery storage in ercot", "merchant storage in ercot", "battery storage in ercot", "ercot battery storage",
               "merchant battery storage in texas", "battery storage in texas"],
     "question": "How much battery storage operates in ERCOT, and what do ERCOT's markets pay it for energy and reserves?",
     "own": [own("storage_buildout_monthly", r"iso:ercot", r"battery_operating_mw", "ERCOT battery fleet operating", "battery storage operating in ERCOT at each month's end, MW (EIA-860M)"),
             own("storage_buildout_monthly", r"iso:ercot", r"battery_operating_mwh", "ERCOT battery fleet operating", "battery storage operating in ERCOT at each month's end, MWh (EIA-860M)"),
             own("storage_buildout_monthly", r"iso:ercot", r"battery_operating_mw_net_added_12m", "ERCOT battery fleet operating", "battery power added in ERCOT, net, in the twelve months to each month"),
             own("ercot_as_prices_monthly", r"ercot:RRS", r"mcpc_dam_mean", "ERCOT reserve prices", "ERCOT's day-ahead price of Responsive Reserve capacity, by month (a service batteries sell)"),
             own("ercot_as_prices_monthly", r"ercot:ECRS", r"mcpc_dam_mean", "ERCOT reserve prices", "ERCOT's day-ahead price of Contingency Reserve capacity, by month (a service batteries sell)"),
             own("ercot_as_prices_monthly", r"ercot:(REGUP|REGDN|NSPIN)", r"mcpc_dam_mean", "ERCOT reserve prices", "ERCOT's day-ahead prices of regulation and non-spinning reserve capacity, by month"),
             own("ercot_storage_dam_awards_monthly", r"ercot:esr_fleet", r"revenue_total_usd_per_mw", "ERCOT battery revenue per MW", "what ERCOT's battery fleet was awarded day-ahead, per MW, each month (ERCOT's 60-day disclosures)"),
             own("ercot_storage_dam_awards_monthly", r"ercot:esr_fleet", r"revenue_ancillary_usd_per_mw", "ERCOT battery reserve revenue per MW", "the fleet's day-ahead ancillary service revenue per MW"),
             own("ercot_storage_dam_awards_monthly", r"ercot:esr_fleet", r"revenue_energy_usd_per_mw", "ERCOT battery energy revenue per MW", "the fleet's day-ahead energy revenue per MW")],
     "near": [own("storage_buildout_monthly", r"us:total", r"battery_operating_mw", "US battery power", "battery storage operating in the United States"),
              own("storage_buildout_monthly", r"iso:caiso", r"battery_operating_mw", "CAISO battery power", "battery storage operating in CAISO")]},
    {"key": "curtailment_surplus", "name": "Curtailed wind and solar power and where the surplus goes",
     "names": ["curtailed power and where surplus goes", "curtailed power and where the surplus goes", "curtailed wind and solar power",
               "curtailment and where surplus goes", "curtailed wind and solar power and where the surplus goes", "curtailment"],
     "question": "How much wind and solar output do the grids curtail, and what takes up the surplus (batteries charging, exports, flexible load)?",
     "own": [own("iso_curtailment_monthly", r"caiso:ISO", r"curtailed_solar_mwh", "CAISO solar curtailed", "CAISO's solar output curtailed in the month, MWh"),
             # chain 975 (curtailment try 3, reader A: both charts were CAISO solar and nearly one number, 192,592 and 192,495 MWh
             # in November 2026): wind stands second, the local part of solar after it
             # chain 975 (session 31021, both readers of curtailment try 4: "use the local and system split as a trend")
             own("caiso_curtailment_causes_monthly", r"caiso:ISO", r"solar_local_share_pct", "local congestion's share of curtailed solar", "the share of CAISO's curtailed solar output put down to local congestion, lines too full to carry it, in the month; the rest is a surplus of the whole area"),
             own("iso_curtailment_monthly", r"caiso:ISO", r"curtailed_wind_mwh", "CAISO wind curtailed", "CAISO's wind output curtailed in the month, MWh"),
             own("iso_curtailment_monthly", r"caiso:ISO", r"share_curtailed_pct", "CAISO share curtailed", "the share of CAISO's wind and solar output curtailed in the month"),
             own("caiso_curtailment_profile", r"caiso:ISO", r"battery_charging_mwh", "CAISO battery charging", "the energy CAISO's batteries charged in the month: where midday surplus goes")],
     "near": [own("storage_buildout_monthly", r"iso:caiso", r"battery_operating_mw", "CAISO battery power", "battery storage operating in CAISO")]},
    {"key": "queue_withdrawals", "name": "Projects that leave the interconnection queue",
     "names": ["projects that leave the interconnection queue", "projects leaving the interconnection queue", "interconnection queue withdrawals",
               "withdrawals from the interconnection queue", "projects that leave the queue"],
     "question": "How many interconnection requests withdraw from the queues each year, and how many reach operation instead?",
     # chain 905: the requests and their MW are one count of one set of requests (as a fleet's MW and MWh), one measure;
     # the MW first, the size a reader compares with Berkeley Lab's own figure
     # chain 930 (all four readers of queue try 2 of chain 930: CAISO's withdrawn count fell while its Cluster 15 scoring
     # cut 541 requests to 177 before they reached the queue report the series counts, and its completions stood flat):
     # the nation's flows of one publisher, Berkeley Lab: MW withdrawn, MW entering, and the projects that reached operation
     # (its own sample's count; the durations' MW is not offered, series.DERIVED_OK)
     # chain 930 (C32, both readers of queue try 3 of chain 930, 5 and 5: the lead chart's 429,419 MW withdrawn in 2025,
     # summed by withdrawal date, stood beside Berkeley Lab's own "more than 750 GW"; the public file dates no withdrawal of
     # many requests, so a sum by date leaves them out of every year, and the readers' arithmetic (the active queue's fall
     # plus the MW entering) agrees with the publisher. Until a table holds Berkeley Lab's yearly withdrawn total, the dated
     # sums are near, not the niche's own; the sample of projects that reached operation is a sample's size, near too)
     # chain 975 (session 31002): the table C32 asked for: every request of Berkeley Lab's file by the year it entered and
     # what became of it, so the share that withdrew and the share that reached operation, the niche's two halves, lead
     "own": [own("queue_outcomes_annual", r"queue:us:all", r"cohort_withdrawn_mw_pct", "share withdrawn", "share of the MW that entered US queues in each year and had withdrawn by the end of 2025, to the last settled year (Berkeley Lab)"),
             own("queue_outcomes_annual", r"queue:us:all", r"cohort_operating_mw_pct", "share reaching operation", "share of the MW that entered US queues in each year and had reached operation by the end of 2025, to the last settled year (Berkeley Lab)"),
             own("interconnection_queue_summary", r"queue:us:all", r"mw_entered", "US MW entering", "MW of requests entering US queues in the year (Berkeley Lab)")],
     "near": [own("lbnl_interconnection_queue", r"lbnl_withdrawn:US", r"withdrawn_mw", "US requests withdrawn (dated only)", "MW withdrawn from US queues in the year, requests with a withdrawal date only (Berkeley Lab's file dates many withdrawals not at all)"),
              own("lbnl_interconnection_queue", r"lbnl_withdrawn:US", r"withdrawn_count", "US requests withdrawn (dated only)", "requests withdrawn from US queues in the year, requests with a withdrawal date only"),
              own("interconnection_durations_summary", r"lbnl_durations:us", r"projects", "projects in Berkeley Lab's sample", "projects that began operating in the year in Berkeley Lab's sample, US (a sample's size)"),
              own("iso_queue_snapshot_summary", r"iso_queue:caiso", r"withdrawn_count", "CAISO requests withdrawn", "requests withdrawn from CAISO's queue in the year, by its own dates"),
              own("interconnection_durations_summary", r"lbnl_durations:us", r"median_months", "median months to operation", "median months from request to operation, US")]},
    {"key": "generator_time_to_connect", "name": "Time to connect new power plants to the grid",
     "names": ["time to connect new power plants", "time to connect new power plants to the grid", "generator interconnection delays",
               "interconnection queue delays", "generator interconnection", "time to interconnect"],
     "question": "How long does a new power plant wait from its interconnection request to operation, and how much capacity enters and leaves the wait?",
     # chain 905 (both readers of time to connect try 1): the nation's series, not one grid's (California's median of 110
     # months stood beside the nation's 61 unnamed); and not Berkeley Lab's withdrawals by withdrawal date, which count
     # only the requests that carry one (429 GW in 2025, where Berkeley Lab's report says more than 750)
     # chain 975 (all four readers of tries 2 and 3: "the wait is never split into study time and building time, though the cited
     # report gives both"): Berkeley Lab's own yearly medians of the two parts, after the whole; ERCOT's stays below
     "own": [own("interconnection_durations_summary", r"lbnl_durations:us", r"median_months", "median months to operation", "median months from interconnection request to operation, US, by the year projects began operating (Berkeley Lab)"),
             own("interconnection_phases_annual", r"queue:us:all", r"request_to_agreement_median_months", "median months from request to agreement", "median months from interconnection request to signed interconnection agreement, US, by the year of the agreement (Berkeley Lab): the studies' part of the wait"),
             own("interconnection_phases_annual", r"queue:us:all", r"agreement_to_operation_median_months", "median months from agreement to operation", "median months from signed interconnection agreement to operation, US, by the year operation began (Berkeley Lab): the building part of the wait"),
             own("interconnection_queue_summary", r"queue:us:all", r"mw_entered", "MW entering the queue", "MW of requests entering US interconnection queues in the year"),
             # chain 930 (C36, both readers of time to connect try 1 of chain 930: "the wait by region, ERCOT and CAISO at
             # least", "ERCOT and CAISO durations against the national median"): ERCOT's own median, named as ERCOT's, after
             # the nation's (ERCOT's figures may be shown; the grids held for a license are never drawn)
             own("interconnection_durations_summary", r"lbnl_durations:ercot", r"median_months", "ERCOT median months to operation", "median months from interconnection request to operation, ERCOT, by the year projects began operating (Berkeley Lab)")],
     # chain 905 (both readers of time to connect try 2: "875 MW in 2015" of agreements for the whole country): the
     # agreements by year count the requests whose agreement date Berkeley Lab's file records, few in the early years;
     # not the nation's agreements, and not drawn as such
     "near": []},
    {"key": "large_load_waits", "name": "Large-load waits for power, where they are measured",
     "names": ["large-load waits where they are measured", "large load waits", "large-load waits for power", "large-load waits for power, where they are measured",
               "large load interconnection waits"],
     "question": "How many months does a large load (a data center, a plant) wait from its request for power to its connection, where a grid or a utility measures it?",
     "own": [],      # ERCOT's large-load report counts loads approved and their peaks, not a wait; the ERW's table of waits is internal
     "near": [own("ercot_large_load_status", r"ercot:large_load", r"approved_to_energize_mw", "ERCOT loads approved", "large loads with ERCOT's approval to energize, MW (not a wait)"),
              own("ercot_large_load_status", r"ercot:large_load", r"observed_simultaneous_peak_mw", "ERCOT approved loads' peak", "ERCOT's approved large loads at their highest hour together (not a wait)")]},
    {"key": "datacenter_time_to_power", "name": "Datacenter time to power",
     "names": ["datacenter time to power", "data center time to power", "datacenter grid access", "data center grid access", "time to power for data centers"],
     "question": "How many months does a data center wait from its request for power to its connection?",
     "own": [],
     "near": [own("ercot_large_load_status", r"ercot:large_load", r"approved_to_energize_mw", "ERCOT loads approved", "large loads with ERCOT's approval to energize, MW (not a wait)"),
              own("interconnection_durations_summary", r"lbnl_durations:us", r"median_months", "median months to operation (power plants)", "power plants' months from request to operation, not loads'")]},
    {"key": "nuclear_restarts_uprates", "name": "Nuclear restarts and uprates",
     "names": ["nuclear restarts and uprates", "nuclear uprates and restarts", "nuclear uprates", "nuclear restarts"],
     "question": "How many megawatts of uprates and restarts are approved and added to the US fleet, year by year?",
     "own": [own("nrc_license_actions", r"nrc_uprates:US", r"approved_mwt_cumulative", "NRC approved uprates", "megawatts thermal of uprates the NRC has approved in total"),
             own("nrc_license_actions", r"nrc_uprates:US", r"approved_count_cumulative", "NRC approved uprates", "uprates the NRC has approved in total (the same approvals counted)")],
     "near": [own("nuclear_fleet_status", r"nuclear_fleet:US", r"capacity_mw", "US nuclear capacity", "the whole fleet's capacity"),
              own("eia_capacity_factors_annual", r"eia_epa_cf:nuclear:all", r"capacity_factor", "US nuclear capacity factor", "the whole fleet's capacity factor")]},
    {"key": "gas_beside_datacenters", "name": "Gas plants beside data centers",
     "names": ["gas plants beside data centers", "gas plants beside datacenters", "on-site gas power for data centers", "behind-the-meter gas for data centers"],
     "question": "How many megawatts of gas-fired plants are built or planned on or beside data center sites, year by year?",
     "own": [],      # the generator inventory and the data center tables are snapshots; no series pairs a plant with a site
     "near": [own("interconnection_queue_summary", r"queue:(us|ercot):gas", r"mw_entered", "gas MW entering the queue", "gas-fired requests entering the queue (any buyer)"),
              own("eia_capacity_factors_monthly", r"eia_epa_cf:natural_gas:combined_cycle", r"capacity_factor", "gas combined cycle capacity factor", "the gas fleet's capacity factor")]},
    {"key": "rng_transport", "name": "Renewable natural gas for transport (D3 RINs)",
     "names": ["renewable natural gas for transport", "renewable natural gas", "rng for transport", "biogas for transport", "renewable natural gas for transport (d3 rins)"],
     "question": "How much biogas-based fuel is produced for transport under the Renewable Fuel Standard, and what credits does it earn?",
     # chain 975 (session 31019, both readers of RNG try 3: the price of the credit, which decides what a project earns, is not drawn)
     "own": [own("epa_rin_prices_weekly", r"epa_rin:d3", r"price_weekly_avg", "D3 RIN price", "the week's average price of a cellulosic (D3) RIN, USD per RIN, from the trades reported to EPA"),
             own("epa_rfs_rins_monthly", r"epa_rfs:d3", r"rins_generated", "D3 RINs generated", "cellulosic (D3) RINs generated each month (EPA EMTS); since 1 January 2025 a RIN is generated when the gas enters the pipeline, before its use as fuel is proven, so the months before and after that day are not counted alike; in 2025, 1,206 million of the 1,291 million were from renewable natural gas, CNG or LNG"),
             # not the yearly rows by EPA's fuel category: EPA moved renewable natural gas from category 190 (688 million D3 RINs
             # in 2023, 1.9 million in 2025) to 215 (1,204 million in 2025), so each category's series breaks where the code changed
             own("carb_lcfs_credit_prices", r"carb:lcfs_credit", r"credit_price_weekly_avg", "LCFS credit price", "California's Low Carbon Fuel Standard credit price, weekly (a second credit RNG earns)")],
     "near": [own("epa_rfs_rins_monthly", r"epa_rfs:d6", r"rins_generated", "D6 RINs", "conventional (D6) RINs, mostly corn ethanol")]},
    {"key": "lng_exports", "name": "US LNG export terminals",
     "names": ["us lng export terminals", "lng exports", "us lng exports", "lng export terminals"],
     "question": "How much liquefied natural gas do US terminals export, and at what price?",
     "own": [own("eia_gas_trade_monthly", r"eia:N9133US2", r"export_volume", "US LNG exports", "US LNG exports in the month, all terminals (EIA)"),
             # chain 975 (both readers of LNG try 3: "the report never says how much US capacity runs"): from EIA's own list of trains
             own("us_lng_capacity_annual", r"lng_capacity:us", r"baseload_shipping", "US LNG capacity", "how much LNG the US plants that have begun shipping could make in normal running, at each year's end (EIA)"),
             # chain 905 (both readers of LNG try 1: two trends on "Cameron, LA", a terminal whose owner the report never
             # named, picked as the catalog's first): the terminal series are Sabine Pass's, the first US export terminal
             # and Cheniere's, a company every LNG report names
             # chain 930 (both readers of LNG try 1 of chain 930: Sabine Pass twice, flat, and the year's growth at Plaquemines
             # and Corpus Christi not drawn): the terminal whose exports rose most over the year, and the price still Sabine
             # Pass's, the longest price series, so that no two trends are on one terminal
             own("eia_lng_exports_monthly", r"eia:NGM_EPG0_ENG_Y[A-Z]+-Z00_MMCF", r"export_volume", "LNG exports by terminal",
                 "LNG exports from the terminal whose exports rose most over the last twelve months (EIA, point of exit)", order="grew_most"),
             own("eia_lng_exports_monthly", r"eia:NGM_EPG0_PNG_YSPL-Z00_DMCF", r"export_price", "LNG export price", "the price of LNG exported from Sabine Pass, LA (Cheniere's terminal) in the month (EIA)")],
     "near": []},
    {"key": "ev_fast_charging", "name": "Public EV fast charging in the US",
     "names": ["public ev fast charging in the us", "public ev fast charging", "ev fast charging", "electric vehicle fast charging", "ev charging networks"],
     "question": "How many public fast-charging ports does the US have each year, and how many electric vehicles do they serve?",
     "own": [own("afdc_station_counts_annual", r"afdc_st:US", r"ev_ports_dc_fast", "US DC fast ports", "DC fast charging ports in the US near each year's end, public ones and the few private ones outside homes that DOE lists (DOE AFDC): its own count of public ports alone is a little lower"),
             own("afdc_vehicle_registrations_annual", r"afdc_reg:US", r"registrations_ev", "US EV registrations", "battery electric vehicles registered in the US (DOE AFDC)")],
     # chain 930 (both readers of EV try 2 of chain 930: trend 2 counted every public charging location, mostly Level 2,
     # which the report's own scope leaves out; AFDC's table gives no count of fast charging locations): near, not drawn
     "near": [own("afdc_station_counts_annual", r"afdc_st:US", r"ev_ports_level2", "US Level 2 ports", "Level 2 ports, public and private outside homes"),
              own("afdc_station_counts_annual", r"afdc_st:US", r"ev_locations", "US charging locations", "EV charging locations in the US, public and private outside homes, Level 2 among them")]},
    {"key": "wood_pellets", "name": "US wood pellet production for export",
     "names": ["us wood pellet production for export", "wood pellets", "wood pellet exports", "us wood pellets"],
     "question": "How much wood pellet do US mills sell abroad, and at what price?",
     # chain 975: the export tonnage C38 asked for, and the output of the grade power plants burn (EIA's utility pellets)
     # chain 975 (session 31014, both readers of pellets try 3: "to whom the pellets go is never drawn", charts to May 2026): the
     # customs record, to October 2026, the whole and the United Kingdom's part; EIA's own count of export sales, in short
     # tons and lower, is near and not drawn beside it, so that one quantity does not stand at two levels
     "per_table": 2,
     "own": [own("census_wood_pellet_exports_monthly", r"census_wood_pellets:all", r"export_quantity", "pellet exports", "wood pellets exported from the US in the month, tonnes, by the customs record (US Census Bureau)"),
             own("census_wood_pellet_exports_monthly", r"census_wood_pellets:4120", r"export_quantity", "pellet exports to the United Kingdom", "wood pellets exported from the US to the United Kingdom, the largest buyer, in the month, tonnes, by the customs record (US Census Bureau)"),
             own("eia_wood_pellets_monthly", r"eia_wood_pellets:production:US-TOTAL:WPU", r"production", "utility pellet output", "utility wood pellets, the grade power plants burn, made in the US in the month, short tons (EIA)"),
             own("eia_wood_pellets_monthly", r"eia_wood_pellets:export:US", r"export_price", "pellet export price", "the price of US wood pellet exports (EIA)"),
             ],
     # chain 930 (wood pellets try 1 of chain 930, the agent writer: the plants operating, the niche's own production, not
     # drawn, since at most two charts come from one table and the domestic price stood before it: C20 put the plants
     # second); C38 (both readers of wood pellets try 2 of chain 930, 5 and 4: "Trend 2 is off the niche", the plants
     # counted are every US pellet plant, mostly mills of heating pellets for the home market, and export tonnage, the
     # niche's measure, is not a series the warehouse holds): the plants and the price at home are near, not drawn
     "near": [own("eia_wood_pellets_monthly", r"eia_wood_pellets:export:US", r"export_quantity", "pellet export sales", "wood pellets US manufacturers sold for export in the month, short tons (EIA)"),
              own("census_wood_pellet_exports_monthly", r"census_wood_pellets:5880", r"export_quantity", "pellet exports to Japan", "wood pellets exported from the US to Japan in the month, tonnes (US Census Bureau)"),
              own("eia_wood_pellets_monthly", r"eia_wood_pellets:capacity:US-TOTAL", r"facilities", "pellet plants", "US wood pellet plants operating, every plant (EIA)"),
              own("eia_wood_pellets_monthly", r"eia_wood_pellets:sales:US-TOTAL", r"domestic_price", "pellet domestic price", "the price of wood pellets sold in the US (EIA)")]},
    # chain 930 (uranium try 1 of chain 930, the agent writer: enrichment, half the niche, never drawn: its two series sit
    # in the one table that holds the uranium series, and at most two charts came from one table): every series of this
    # niche's own is in EIA's one Uranium Marketing Annual table, so three charts may come from it
    {"key": "uranium_fuel", "name": "Uranium and enrichment for US reactors", "per_table": 4,
     "names": ["uranium and enrichment for us reactors", "uranium supply", "nuclear fuel supply", "uranium enrichment", "haleu"],
     "question": "Where does the uranium and enrichment US reactors buy come from, and at what price?",
     # chain 975: where it comes from is Russia's enrichment by name and what the US makes itself, before the sum of all others
     "own": [own("eia_uranium_supply_annual", r"eia_uranium_supply:us", r"enrichment_from_russia", "enrichment bought from Russia", "enrichment services from Russia bought by US reactor owners and operators (EIA, SWU)"),
             own("eia_uranium_supply_annual", r"eia_uranium_supply:us", r"us_production", "US uranium output", "uranium concentrate produced in the United States (EIA)"),
             # both readers of uranium try 5: the price of enrichment, the half of the question no chart measured
             own("eia_uranium_marketing_annual", r"eia_uranium:us", r"enrichment_price", "enrichment price", "the weighted price of enrichment services bought (EIA)"),
             own("eia_uranium_marketing_annual", r"eia_uranium:us", r"price_purchased_total", "uranium price paid", "the weighted price US owners and operators paid for uranium (EIA)"),
             own("eia_uranium_marketing_annual", r"eia_uranium:us", r"purchased_foreign_origin", "uranium of foreign origin bought", "uranium of foreign origin bought by US reactor owners and operators (EIA)"),
             own("eia_uranium_marketing_annual", r"eia_uranium:us", r"enrichment_foreign_origin", "enrichment of foreign origin", "enrichment services of foreign origin bought (EIA, SWU)")],
     "near": []},
    {"key": "geothermal_power", "name": "Geothermal power in the US",
     "names": ["geothermal power in the us", "geothermal power", "geothermal", "next-generation geothermal", "enhanced geothermal"],
     "question": "How much geothermal power does the US generate and have in operation, and is it growing?",
     # chain 975 (session 31022, both readers of geothermal try 2: "all three trends describe the old conventional fleet"): what is newly built
     "own": [own("lbnl_interconnection_queue", r"lbnl_geothermal:US", r"geothermal_requested_mw", "geothermal grid requests", "geothermal capacity that asked for a grid connection in each year (Berkeley Lab)"),
             own("onrr_revenue_monthly", r"onrr_geothermal_bonus:US", r"geothermal_bonus_bids", "bids for geothermal leases", "what companies paid for new federal geothermal leases in each year (ONRR)"),
             own("geothermal_additions_annual", r"geothermal_additions:US", r"added_mw", "new geothermal capacity", "capacity of the geothermal units that started in each year (EIA)"),
             outside("eia:generation:GEO", "US geothermal generation", "US net generation from geothermal, all sectors (EIA)"),
             own("eia_capacity_factors_monthly", r"eia_epa_cf:geothermal:all", r"time_adjusted_capacity", "US geothermal capacity", "US geothermal capacity in operation, monthly (EIA)"),
             # chain 930 (geothermal try 1 of chain 930, the agent writer: "call A asks for three trends where the list allows;
             # the list holds the capacity in operation, but the packet gives no values for it"): the monthly capacity stands
             # level from May to December 2025 (2,683.9 MW) and is not drawn, while EIA's yearly figure of the same measure
             # moves (2,523.0 MW in 2015, 2,681.2 MW in 2025); one measure counts once, so the yearly series is drawn only
             # when the monthly one is not
             own("eia_capacity_factors_annual", r"eia_epa_cf:geothermal:all", r"time_adjusted_capacity", "US geothermal capacity", "US geothermal capacity in operation, yearly (EIA)"),
             own("eia_capacity_factors_monthly", r"eia_epa_cf:geothermal:all", r"capacity_factor", "US geothermal capacity factor", "US geothermal capacity factor, monthly (EIA)")],
     "near": []},
]
BY_KEY = {n["key"]: n for n in NICHES}


def _norm(text):
    return re.sub(r"[^a-z0-9]+", " ", str(text or "").lower().replace("-", " ")).strip()


def stored(folder=None):
    """Chain 975: the niches the stage for a new one framed (new_niche.py), each series marked by a second reader as a
    measure of the niche's own question: lists/store/niches/."""
    folder = folder or os.path.join(os.path.dirname(os.path.abspath(__file__)), "lists", "store", "niches")
    out = []
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else ():
        if name.endswith(".json"):
            with open(os.path.join(folder, name), encoding="utf-8") as f:
                out.append(json.load(f))
    return out


def match(niche):
    """The listed niche a niche's name names (its name or one of its other names, letter case and punctuation aside),
    or None."""
    want = _norm(niche)
    for n in NICHES + stored():
        if want in {_norm(n["name"])} | {_norm(x) for x in n["names"]}:
            return n
    return None


def rule_matches(rule, e):
    if "id" in rule:
        return e.get("id") == rule["id"]
    return (e.get("source") == "ERW" and e.get("table") == rule["table"] and re.fullmatch(rule["entity"], str(e.get("entity", "")))
            and re.fullmatch(rule["variable"], str(e.get("variable", ""))))


def _last_period(span):
    m = re.search(r"(\d{4}-\d{2}-\d{2})\s*$", str(span or ""))
    return m.group(1) if m else ""


def currency(e, today, points=None):
    """("current", "") or (state, why). points: the series' values as pulled ([[period, value]]), when read."""
    last = points[-1][0][:10] if points else _last_period(e.get("span"))
    freq = str(e.get("freq") or "")
    if "P1Y" in freq.split(";") or e.get("table") in sr.YEARLY_ROWS_ONLY:      # a table of snapshot and yearly rows: its yearly rows
        freq = "P1Y"
    if not last:
        return ("current", "") if e.get("source") != "ERW" or e.get("table") in sr.EVENT_TABLES else ("stale", "no last value")
    y, m = int(last[:4]), int(last[5:7])
    if e.get("table") in sr.SETTLED_TO:      # chain 975: drawn to its last settled entry year, by design some years back
        return ("current", "") if y >= sr.SETTLED_TO[e["table"]] else ("stale", f"its last value is for {y}")
    if freq in ("P1Y", "annual"):
        if y < today.year - 2:
            return ("stale", f"its last value is for {y}")
        return ("current", "")
    months = (today.year - y) * 12 + (today.month - m)
    if months > CURRENT_MONTHS:
        return ("stale", f"its last value is for {last[:7]}")
    return ("current", "")


def level(points):
    """The period from which a series has stood level (its last LEVEL_POINTS values or more equal), else ""."""
    vals = [v for _, v in points if v is not None]
    if len(vals) < LEVEL_POINTS:
        return ""
    tail = vals[-LEVEL_POINTS:]
    if max(tail) - min(tail) > 1e-9 * max(1.0, abs(tail[-1])):
        return ""
    i = len(points) - 1
    while i > 0 and points[i - 1][1] is not None and abs(points[i - 1][1] - points[-1][1]) <= 1e-9 * max(1.0, abs(points[-1][1])):
        i -= 1
    return str(points[i][0])[:4]


def _points(e, table_dir):
    """The series' values read from its table on this machine (no request): [[period, value]], or None."""
    if e.get("source") != "ERW" or not table_dir:
        return None
    try:
        return sr.pull(e, sr.Count(None), table_dir, None)["points"]
    except Exception:      # noqa: BLE001  a series that cannot be read is not counted as fitting
        return []


def offered(cat):
    """The catalog as a run offers it: no series of a grid held for a license."""
    return [e for e in cat if not HELD.search(f"{e['id']} {e.get('title', '')}")]


def _count(fits, per_table=PER_TABLE):
    """The fits a run can draw: one a measure, at most per_table from one table, in the order given."""
    out, measures, tables = [], set(), {}
    for f in fits:
        t = f.get("table") or f["id"]
        if f["measure"] in measures or tables.get(t, 0) >= per_table:
            continue
        measures.add(f["measure"])
        tables[t] = tables.get(t, 0) + 1
        out.append(f)
    return out


def check(niche, cat, today=None, table_dir=None):
    """The fit of a niche to the catalog cat. Returns a dict: niche, key (None when not listed), how ("listed" or
    "words"), question, fits (each fitting series: id, title, measure, what, span), drawable (the fits a run can draw),
    unfit (series of the niche's own rules that do not fit, each with why), near (what the warehouse holds nearest),
    ok, and refusal (the sentence a refused run gives; "" when ok)."""
    today = today or dt.date.today()
    cat = offered(cat)
    entry = match(niche)
    fits, unfit, near = [], [], []
    if entry is not None:
        for rule in entry["own"]:
            hits = [e for e in cat if rule_matches(rule, e)]
            if rule.get("order") == "grew_most" and table_dir:      # chain 930
                hits = grew_most(hits, lambda e: _points(e, table_dir))
            if not hits:
                unfit.append({"rule": rule.get("id") or f"{rule['table']}|{rule['entity']}|{rule['variable']}", "measure": rule["measure"],
                              "why": "not in the catalog on this machine (the table is not held, not public, or too short)"})
            for e in hits:
                pts = _points(e, table_dir)
                why = ""
                least = sr.least_points(e.get("table"), e.get("variable"))      # chain 975
                if pts is not None and len(pts) < least and e.get("table") not in sr.EVENT_TABLES:
                    why = f"{len(pts)} values, fewer than {least}"
                if not why:
                    state, why = currency(e, today, pts)
                    why = why if state != "current" else ""
                # chain 905 (both readers of curtailment try 1: "Battery charging energy in CAISO is higher than a year earlier"):
                # the readers' bar (line 7) admits no trend or title about batteries or storage, so no such series is drawn
                if not why and BATTERY.search(f"{rule['measure']} {rule['what']} {e.get('variable', '')} {e.get('title', '')}"):
                    why = "about batteries or storage: the readers' bar admits no trend about them"
                if not why and pts:
                    since = level(pts)
                    if since:
                        why = f"level since {since}: it measures no change of the last years"
                row = {"id": e["id"], "title": e.get("title", ""), "measure": rule["measure"], "what": rule["what"], "table": e.get("table"),
                       "span": (f"{pts[0][0][:10]} to {pts[-1][0][:10]}" if pts else e.get("span", "")), "n": len(pts) if pts else e.get("n", 0)}
                (unfit if why else fits).append(dict(row, why=why) if why else row)
        for rule in entry.get("near") or []:
            for e in [e for e in cat if rule_matches(rule, e)][:2]:
                near.append({"id": e["id"], "title": e.get("title", ""), "what": rule["what"], "span": e.get("span", "")})
        how, question = "listed", entry["question"]
    else:
        words = sr._words(niche) - sr.PLACE_WORDS
        for e in cat:
            have = sr._words(f"{e.get('table', '')} {e.get('entity', '')} {e.get('variable', '')} {e.get('title', '')}")
            hit = words & have
            if len(hit) >= min(2, len(words)) and hit:
                state, why = currency(e, today)
                if state == "current" and (e.get("n") or 0) >= MIN_POINTS or e.get("source") != "ERW":
                    fits.append({"id": e["id"], "title": e.get("title", ""), "measure": sr.measure_key(e), "what": "shares the words " + ", ".join(sorted(hit)),
                                 "table": e.get("table"), "span": e.get("span", ""), "n": e.get("n", 0)})
        how, question = "words", ""
    per_table = (entry or {}).get("per_table", PER_TABLE)      # chain 930 (C21)
    drawable = _count(fits, per_table)
    if len(near) < 3:      # then the catalog's nearest by the niche's words, not already named, from a US publisher's table
        named = {x["id"] for x in fits + near} | {u.get("id") for u in unfit}
        want = sr._words(niche) - sr.PLACE_WORDS
        for e in sr.narrow(cat, niche, n=40, primary=niche):
            have = sr._words(f"{e.get('table', '')} {e.get('entity', '')} {e.get('variable', '')} {e.get('title', '')}")
            if len(want & have) < min(2, len(want)):      # one loose word ("plant", "power") is not near
                continue
            if e.get("source") == "ERW" and sr.is_us(e.get("table")) and e["id"] not in named and len(near) < 4:
                near.append({"id": e["id"], "title": e.get("title", ""), "what": "shares the niche's words", "span": e.get("span", "")})
                named.add(e["id"])
    ok = len(drawable) >= MIN_FIT
    refusal = ""
    if not ok:
        name = entry["name"] if entry else niche
        held = "; ".join(f"{x['title']} ({x['span']})" for x in near[:3]) or "nothing near it"
        if entry is not None:
            refusal = (f"Thesis Builder does not write \"{name}\": the warehouse holds {len(drawable)} current series that measure its own "
                       f"question ({question}), and a report needs {MIN_FIT}. Held nearest: {held}.")
        else:
            refusal = (f"Thesis Builder does not write \"{name}\": it is not among the niches whose own question is written down, and "
                       f"{len(drawable)} current series of the warehouse share two of its words. Held nearest: {held}.")
    return {"niche": niche, "key": entry["key"] if entry else None, "name": entry["name"] if entry else niche, "how": how, "question": question,
            "fits": fits, "drawable": drawable, "unfit": unfit, "near": near, "ok": ok, "refusal": refusal, "per_table": per_table}


def own_ids(niche):
    """The ids of the series a listed niche's own rules name, matched against nothing: a test for one id (assembly)."""
    entry = match(niche)
    if entry is None:
        return None
    own_ = [r for r in entry["own"] if not BATTERY.search(f"{r['measure']} {r['what']}")]      # chain 905: none about batteries
    return lambda sid: any(rule_matches(r, _id_entry(sid)) for r in own_)


def _id_entry(sid):
    m = re.match(r"erw:([^|]+)\|([^|]+)\|(.+)$", str(sid))
    if m:
        return {"id": sid, "source": "ERW", "table": m.group(1), "entity": m.group(2), "variable": m.group(3)}
    return {"id": sid, "source": "outside"}


def lines(result):
    """The check's result in plain lines, for a run's log and the command line."""
    out = [f"fit check: {result['name']!r} ({'listed' if result['how'] == 'listed' else 'by its words only'}): "
           f"{len(result['drawable'])} series a run can draw of {len(result['fits'])} that fit; {'fits' if result['ok'] else 'REFUSED'}"]
    if result["question"]:
        out.append(f"  question: {result['question']}")
    for f in result["drawable"]:
        out.append(f"  fits: {f['id']} ({f['span']}): {f['what']}")
    for f in [f for f in result["fits"] if f not in result["drawable"]]:
        out.append(f"  fits, not drawn with the others (a measure counted already, or a third chart of one table): {f['id']}")
    for u in result["unfit"]:
        out.append(f"  does not fit: {u.get('id') or u.get('rule')}: {u['why']}")
    for x in result["near"]:
        out.append(f"  held nearest: {x['id']} ({x['span']}): {x['what']}")
    if result["refusal"]:
        out.append("  " + result["refusal"])
    return out


def rank(cat, today=None, table_dir=None):
    """Every listed niche checked, best fit first: drawable series, then tables, then the latest value."""
    res = [check(n["name"], cat, today, table_dir) for n in NICHES]

    def key(r):
        tables = len({f.get("table") or f["id"] for f in r["drawable"]})
        latest = max([_last_period(f["span"]) for f in r["drawable"]] or [""])
        return (-len(r["drawable"]), -tables, -int(latest.replace("-", "") or 0), r["name"])
    return sorted(res, key=key)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thesis Builder's fit check: no model call, no request")
    ap.add_argument("--niche")
    ap.add_argument("--rank", action="store_true")
    ap.add_argument("--in-dir", required=True, help="the folder of the warehouse's tables")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today, UTC)")
    a = ap.parse_args(argv)
    today = dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(dt.timezone.utc).date()
    cat = sr.catalog(a.in_dir)
    if a.niche:
        r = check(a.niche, cat, today, a.in_dir)
        print("\n".join(lines(r)))
        return 0 if r["ok"] else 4
    if a.rank:
        for i, r in enumerate(rank(cat, today, a.in_dir), 1):
            print(f"{i}. " + "\n".join(lines(r)))
        return 0
    ap.error("give --niche or --rank")


if __name__ == "__main__":
    sys.exit(main())
