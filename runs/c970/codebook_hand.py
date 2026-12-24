"""Chain 970: the written fields of the codebook files of thirteen new tables and two extended ones, from their method notes.
   codebook_hand.py <out.yaml> <table> [...]     then build_variables.py --apply <out.yaml>"""
import sys, yaml
SNAP = "Rewritten whole by each run (write_snapshot). "
NOV = "vintage is not filled."
M = "ts_utc is the first day of the month at 00:00:00Z (freq P1M)"
Y = "ts_utc is 1 January of the year at 00:00:00Z (freq P1Y)"
def tb(row, time, vint, variables, **cols): return dict(row=row, time=time, vintage_rule=vint, columns={k: v for k, v in cols.items()}, variables=variables)
def p(x): return {"particular": x}
NOT = p("Not filled: no cell holds a value")
H = {}
S = {"withdrawn": "withdrawn", "operating": "operating", "active": "still active", "suspended": "suspended"}
q = {"cohort_requests": "Requests that entered a queue in the year", "cohort_mw": "Capacity of the requests that entered a queue in the year, MW",
     "cohort_regions_held": "How many of the nine regions hold at least ten requests that entered in the year",
     "withdrawn_dated_requests": "Requests withdrawn in the year that give a withdrawal date (64 percent of withdrawn requests give one)",
     "withdrawn_dated_mw": "Capacity of the requests withdrawn in the year that give a withdrawal date, MW; less than the year's whole",
     "withdrawn_dated_regions_held": "How many of the nine regions hold at least ten dated withdrawals in the year",
     "withdrawn_implied_mw": "Berkeley Lab's estimate of all the capacity withdrawn in 2025, a balance of the queues' totals, MW",
     "active_year_end_mw": "Capacity active in the queues at the end of the year, MW", "suspended_year_end_mw": "Capacity suspended in the queues at the end of the year, MW",
     "entered_mw": "Capacity of the requests of the year, as Berkeley Lab's balance of 2025 counts it, MW", "online_mw": "Capacity that came online in the year, as Berkeley Lab's balance of 2025 counts it, MW"}
for k, w in S.items():
    q[f"cohort_{k}_requests"] = f"Of the requests that entered in the year, those {w} at the end of 2025"
    q[f"cohort_{k}_mw"] = f"Of the capacity that entered in the year, the part {w} at the end of 2025, MW"
    q[f"cohort_{k}_requests_pct"] = f"Share of the year's requests {w} at the end of 2025, percent"
    q[f"cohort_{k}_mw_pct"] = f"Share of the year's requested capacity {w} at the end of 2025, percent"
H["queue_outcomes_annual"] = tb("One measure of one grid's interconnection requests in one year: by the year they entered (cohort_...), or by the year they were withdrawn (withdrawn_dated_...).",
    Y + ": the year of entry or of withdrawal, as the variable says.", SNAP + NOV, q, entity=p("queue:<grid>:all, the grids us, ercot, caiso, west and southeast (the last two outside the grid operators)"),
    geo=p("US, US-TX for ERCOT, US-CA for CAISO; the West and the Southeast carry US"), market=NOT, node=NOT, vintage=NOT)
H["home_solar_net_metering_annual"] = tb("One count of homes with solar on net metering in the US or a state, in one year.", Y + "; a value is of the end of that year.", SNAP + NOV,
    {"systems": "Homes with solar panels on a net metering tariff at the end of the year, the sum of the utilities' reports",
     "systems_added": "Change of that count from the end of the year before, net of systems taken off"},
    entity=p("home_solar:US or home_solar:US-<state>"), market=NOT, node=NOT, vintage=NOT)
C = {"russia": "Russia", "france": "France", "germany": "Germany", "netherlands": "the Netherlands", "united_kingdom": "the United Kingdom", "united_states": "the United States"}
e = {"us_production": "Uranium concentrate (U3O8) produced at US mills and in-situ plants in the year, pounds", "enrichment_total": "Enrichment services bought in the year by owners and operators of US reactors, all countries, SWU",
     "enrichment_foreign_total": "The same, enriched outside the United States, as EIA totals it, SWU"}
e.update({f"enrichment_from_{k}": f"Enrichment services bought in the year by owners and operators of US reactors, enriched in {v}, SWU" for k, v in C.items()})
H["eia_uranium_supply_annual"] = tb("One yearly figure of US uranium supply: concentrate produced, or enrichment services bought by US reactors from one country.", Y + ".",
    SNAP + "vintage is the time EIA last saved the file a row was read from; empty on the rows of the Monthly Energy Review.", e, entity=p("eia_uranium_supply:us on every row"), market=NOT, node=p("EIA's row name in the publication"), vintage=p("The file's last-modified time from EIA's server"))
H["eia_biofuels_supply_monthly"] = tb("One month's net production, or imports, of biodiesel or of renewable diesel fuel in the United States.", M + ".", SNAP + NOV,
    {"biofuels_plant_net_production": "Net production of the fuel by US biofuels plants in the month, thousand barrels; node says which fuel", "imports": "Imports of the fuel in the month, thousand barrels; node says which fuel"},
    entity=p("eia_biofuels_supply:<EIA's series id>"), market=NOT, node=p("EIA's name of the series, word for word"), vintage=NOT)
H["eia_net_metering_monthly"] = tb("One monthly measure of homes with solar on net metering in the US or a state, from EIA's sample of utilities.", M + "; a value is of the end of that month.",
    SNAP + "vintage is the workbook's last-modified time.",
    {"homes": "Residential customers with solar panels on net metering at the end of the month, in the utilities EIA samples", "homes_added": "Change of that count from the month before",
     "homes_added_steps_out": "The same change for the US without a utility whose own count stepped in the month", "capacity": "Capacity of their panels, MW in alternating current, with EIA's estimate for utilities outside the sample",
     "capacity_added": "Change of that capacity from the month before, MW", "third_party_homes": "Homes whose panels belong to a company that files the form as a third party owner",
     "third_party_homes_added": "Change of that count from the month before", "third_party_homes_added_steps_out": "The same change for the US without an owner whose own count stepped in the month"},
    entity=p("home_solar_monthly:US or home_solar_monthly:<state>"), market=NOT, node=NOT, vintage=p("The workbook's last-modified time from EIA's server"))
s = {f"{k}_capacity": f"Capacity of {w} solar in systems under 1 MW at the end of the month, EIA's estimate, MW (net summer)" for k, w in (("residential", "residential"), ("commercial", "commercial"), ("industrial", "industrial"), ("total", "all"))}
s["residential_capacity_added"] = "Change of the residential capacity from the month before, MW; no row in a January"
H["eia_small_scale_solar_monthly"] = tb("One month's estimate of US small-scale solar capacity in one sector, or of the residential capacity added.", M + "; a value is of the end of that month.", SNAP + "vintage is the workbook's last-modified time.", s,
    entity=p("small_scale_solar:US on every row"), market=NOT, node=NOT, vintage=p("The workbook's last-modified time from EIA's server"))
G = {"caiso": "CAISO", "ercot": "ERCOT", "other_grid_operators": "the other five grid operators", "southeast": "the Southeast outside them", "west": "the West outside them"}
i = {}
for a, w in (("request_to_agreement", "from the interconnection request to the signed agreement"), ("agreement_to_operation", "from the signed agreement to commercial operation")):
    i[f"{a}_median_months"] = f"Median months {w}, of the projects that finished the phase in the year"
    i[f"{a}_p25_months"] = f"25th percentile of the months {w}"; i[f"{a}_p75_months"] = f"75th percentile of the months {w}"
    i[f"{a}_median_months_outside_ercot"] = f"Median months {w}, the projects outside ERCOT"
    i[f"{a}_projects"] = f"Projects the median {w} rests on"
    for g, n in G.items():
        i[f"{a}_projects_{g}"] = f"Of the projects the US median {w} rests on, those of {n}"
        i[f"{a}_dated_requests_{g}"] = f"Requests of {n} in the file's rows that give both dates {w} and finished in the year, a guide to the sample before 2018"
H["interconnection_phases_annual"] = tb("One yearly measure of how long one phase of a grid connection took, for the US, ERCOT or CAISO.", Y + ": the year the agreement was signed (request_to_agreement_...) or operation began (agreement_to_operation_...).", SNAP + NOV, i,
    entity=p("queue:<grid>:all, the grids us, ercot and caiso"), geo=p("US, US-TX for ERCOT, US-CA for CAISO"), market=NOT, node=NOT, vintage=NOT)
H["caiso_curtailment_causes_monthly"] = tb("The local part of CAISO's curtailed solar output in one month, or in the year up to it.", M + ".", SNAP + NOV,
    {"solar_local_share_pct": "Part of the month's curtailed solar output that CAISO puts down to local congestion, percent", "solar_local_share_ytd_pct": "The same over the months of the year up to that one, weighted by their output, percent"},
    entity=p("caiso:ISO on every row"), market=p("CAISO on every row"), node=NOT, vintage=NOT)
H["census_wood_pellet_exports_monthly"] = tb("One month's US exports of wood pellets (Schedule B 4401.31.0000) to one country, or to all, by quantity or value.", M + ".", SNAP + "vintage is when the Bureau last saved the month's file.",
    {"export_quantity": "Wood pellets that left the United States in the month for the country, metric tons", "export_value": "Their value at the US port of export, loading and ocean freight not included, USD", "domestic_export_quantity": "The quantity for all countries without foreign goods brought in and sent on, metric tons"},
    entity=p("census_wood_pellets:<the Bureau's country code>, or census_wood_pellets:all"), market=NOT, node=p("The country's name as the Bureau writes it"), vintage=p("When the Bureau last saved the month's file"),
    x_quantity_kg=dict(label="The quantity as the Bureau gives it, in kilograms", unit="kg", missing_meaning="The row is a value in USD, not a quantity", source_name="the quantity field of the Bureau's Merchandise Trade Exports file", documented_by="docs/methods/census_wood_pellet_exports.md"))
H["us_lng_capacity_annual"] = tb("One measure of US LNG export capacity (baseload nameplate), for a year or for the day of EIA's file.", Y + ", the value being of the year's end; the rows of the file's own day carry freq P1D.", SNAP + NOV,
    {"baseload_shipping": "Baseload capacity at the year's end of trains in commercial operation today and trains commissioning, from their first cargo", "baseload_shipping_added": "What that capacity gained in the year",
     "baseload_in_operation": "Baseload capacity at the year's end of the trains in commercial operation today, from their first cargo", "baseload_in_operation_added": "What that capacity gained in the year",
     "baseload_operating_at_file_date": "Baseload capacity in commercial operation on the day of EIA's file", "baseload_commissioning_at_file_date": "Baseload capacity of trains commissioning on the day of EIA's file",
     "baseload_under_construction_at_file_date": "Baseload capacity under construction on the day of EIA's file", "approved_not_begun_at_file_date": "Design capacity of projects fully approved without a final investment decision on the day of EIA's file"},
    entity=p("lng_capacity:us on every row"), market=NOT, node=NOT, vintage=NOT)
H["crude_price_gap_monthly"] = tb("One month's mean of Brent less WTI, of either price, or the days they rest on.", M + ".", SNAP + NOV,
    {"brent_over_wti": "Mean of the days' differences, Brent less WTI at Cushing, USD per barrel", "brent": "Mean Brent spot price on the days with both prices, USD per barrel", "wti": "Mean WTI spot price at Cushing on the same days, USD per barrel", "days": "Days with both prices in the month"},
    entity=p("crude_price_gap:brent_wti on every row"), geo=NOT, market=NOT, node=NOT, vintage=NOT)
DOC = "docs/methods/epa_rin_prices_weekly.md"; ALL = "The row is of all vintages together, or of traded volume, which is not split"
H["epa_rin_prices_weekly"] = tb("One week's average price, or volume traded, of one type of Renewable Fuel Standard credit (RIN).", "ts_utc is the Monday the week begins on at 00:00:00Z, as EPA dates it (freq P1W).", SNAP + "vintage is the time EPA last refreshed the data.",
    {"price_weekly_avg": "EPA's volume-weighted average price of one RIN in the week's trades of separated RINs, USD", "price_weekly_avg_new_year": "The same over the days from 1 January of a week EPA splits there, for one vintage, USD",
     "volume_separated": "RINs traded on their own in the week, every trade counted", "volume_assigned": "RINs traded with their fuel in the week, every trade counted"},
    entity=p("epa_rin:d<code>, all vintages, the series to draw; or epa_rin:d<code>:rin<year>:<QAP type>, one vintage"), market=NOT, node=p("The D code, D3 to D6"), vintage=p("The time EPA last refreshed the data behind its dashboard"),
    x_rin_year=dict(label="The RIN's vintage, the year it was generated", unit="year", missing_meaning=ALL, source_name="RIN Year", documented_by=DOC),
    x_qap_type=dict(label="Whether the RIN was verified under a quality assurance plan (Q-RIN) or not (Unverified)", unit="none", missing_meaning=ALL, source_name="QAP Service Type", documented_by=DOC))
H["geothermal_additions_annual"] = tb("The US geothermal generating units that started in one year: their capacity, or their number.", Y + ": the year the units started.", SNAP + "vintage is the month of EIA's list.",
    {"added_mw": "Nameplate capacity of the geothermal units that started in the year, units since retired included, MW", "units": "How many units that is"},
    entity=p("geothermal_additions:US on every row"), market=NOT, node=NOT, vintage=p("The month of EIA's list of operating generators"))
H["eia_wood_pellets_monthly"] = dict(row="One month's figure from EIA's Monthly Densified Biomass Fuel Report (wood pellets) for a region, the U.S., a feedstock type or a fuel type (a price, a feedstock cost, export or production tonnage, facilities or employees).",
    vintage_rule=SNAP + "vintage is filled only on the rows read from the report's own pages: the date EIA saved or released the page.",
    columns=dict(entity=p("eia_wood_pellets:<sales|export|capacity|feedstocks>:<region or fuel type>, or eia_wood_pellets:production:<region>:<fuel type>"), node=p("EIA's region, feedstock or fuel type name"), vintage=p("The date EIA saved or released the report page; empty on the rows of its data service")),
    variables={"export_quantity": "Densified biomass that US manufacturers sold for export in the month, short tons", "production": "Densified biomass produced in the region in the month, of the fuel type, short tons"})
H["eia_capacity_factors_monthly"] = dict(row="One energy source and technology's monthly capacity factor or time adjusted capacity for U.S. utility-scale generators, from EIA's Electric Power Annual Tables 4.8.A and 4.8.B, and for the months after them from its Electric Power Monthly Tables 6.07.A and 6.07.B.")
if __name__ == "__main__":
    yaml.safe_dump({t: H[t] for t in sys.argv[2:]}, open(sys.argv[1], "w", encoding="utf-8", newline="\n"), allow_unicode=True, sort_keys=False, width=100)
