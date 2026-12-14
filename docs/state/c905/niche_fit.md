# Niches ranked by fit to the warehouse (chain 905, 14 December 2026)

Written by `runs/c905/niche_fit_md.py` from the fit check's own ranking (`warehouse/thesis/fit.py --rank`), no model call and
no request: the tables on the data machine as they stood today, under `coverage.csv` as committed there today (`1319ce38b`,
02:35 PST). A niche fits when at least two current, moving series that measure its own question can be drawn by a run
(one a measure, at most two from one table). Its question and the series that answer it are written in `fit.py`, judged
from each table's header and rows; the count is the check's. Best fit first: series a run can draw, then tables, then
the latest value.

| # | Niche | Its own question | Series a run can draw | Tables | Latest value | Fit | Notes |
|---:|---|---|---:|---:|---|---|---|
| 1 | Merchant battery storage in ERCOT | How much battery storage operates in ERCOT, and what do ERCOT's markets pay it for energy and reserves? | 5 | 3 | 2026-10 | fits | Three tables: the fleet (EIA-860M), what it earned day-ahead (ERCOT's 60-day disclosures, December 2025 to September 2026) and the reserve prices it sells into. Bar line 7 names "a trend or title about batteries or storage": every reader of the six storage tries of 10 December recorded it and did not count it for a storage niche; it stays a risk |
| 2 | Time to connect new power plants to the grid | How long does a new power plant wait from its interconnection request to operation, and how much capacity enters and leaves the wait? | 4 | 4 | 2025-01 | fits | Berkeley Lab's yearly summaries end with 2025; ERCOT's and CAISO's own queues add MW entered. The writer drew power plants' waits for the datacenter niche, where readers failed them as a neighbour; here they are the niche's own |
| 3 | Projects that leave the interconnection queue | How many interconnection requests withdraw from the queues each year, and how many reach operation instead? | 4 | 2 | 2025-01 | fits | Two series new on 14 December: Berkeley Lab's withdrawals by year of withdrawal (a third of withdrawn requests carry no date and are in no year) and CAISO's own withdrawals and completions by year (to 2025) |
| 4 | Curtailed wind and solar power and where the surplus goes | How much wind and solar output do the grids curtail, and what takes up the surplus (batteries charging, exports, flexible load)? | 3 | 2 | 2026-11 | fits | CAISO only: SPP is a held grid, and ERCOT's output below its limits is held from September 2026 (two months, too short). The surplus side is CAISO's batteries charging (September 2025 on); exports are not held as a series |
| 5 | US LNG export terminals | How much liquefied natural gas do US terminals export, and at what price? | 3 | 2 | 2026-09 | fits | Strong series, but the companies are mostly listed (Cheniere, Venture Global, NextDecade): bar line 3's rounds are few |
| 6 | Public EV fast charging in the US | How many public fast-charging ports does the US have each year, and how many electric vehicles do they serve? | 3 | 2 | 2025-01 | fits | Yearly to 2025 (DOE AFDC, counted near each December's end): the newest year is a year back |
| 7 | Renewable natural gas for transport (D3 RINs) | How much biogas-based fuel is produced for transport under the Renewable Fuel Standard, and what credits does it earn? | 2 | 2 | 2026-11 | fits | EPA moved renewable natural gas from fuel category 190 to 215 in 2025, so the yearly series by category break; the monthly D3 total and the LCFS price fit |
| 8 | Geothermal power in the US | How much geothermal power does the US generate and have in operation, and is it growing? | 2 | 2 | 2025-12 | fits | EIA's US geothermal generation (an outside series, read at the run) and the fleet's capacity factor; the fleet's capacity is level since 2025 and does not fit. Next-generation geothermal has no series of its own |
| 9 | US wood pellet production for export | How much wood pellet capacity operates in the US, and what do pellets sell for at home and abroad? | 2 | 1 | 2026-05 | fits | One table (EIA's monthly densified biomass survey): two charts at most |
| 10 | Uranium and enrichment for US reactors | Where does the uranium and enrichment US reactors buy come from, and at what price? | 2 | 1 | 2025-01 | fits | One table, yearly to 2025 (EIA's Uranium Marketing Annual): two charts at most |
| 11 | Datacenter time to power | How many months does a data center wait from its request for power to its connection? | 0 | 0 | none | refused | Refused: no series counts the months a data center waits. ERCOT's large-load report counts loads approved and their peaks (to 19 June 2026 in the warehouse); the ERW's own table of waits is internal |
| 12 | Gas plants beside data centers | How many megawatts of gas-fired plants are built or planned on or beside data center sites, year by year? | 0 | 0 | none | refused | Refused: the generator inventory and the data center tables are snapshots; no series pairs a gas plant with a data center site |
| 13 | Large-load waits for power, where they are measured | How many months does a large load (a data center, a plant) wait from its request for power to its connection, where a grid or a utility measures it? | 0 | 0 | none | refused | Refused, as datacenter time to power: where waits are measured, the ERW holds them only in an internal table (large_load_waits) |
| 14 | Nuclear restarts and uprates | How many megawatts of uprates and restarts are approved and added to the US fleet, year by year? | 0 | 0 | none | refused | Refused: the NRC's approved uprates are level since 2021, so they measure no change of the last years; restarts have no series. What readers failed in nine tries |

## Each niche's series

### 1. Merchant battery storage in ERCOT (fits)

- Drawn: `erw:storage_buildout_monthly|iso:ercot|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in ERCOT at each month's end, MW (EIA-860M)
- Drawn: `erw:storage_buildout_monthly|iso:ercot|battery_operating_mwh` (2015-01-01 to 2026-10-01): battery storage operating in ERCOT at each month's end, MWh (EIA-860M)
- Drawn: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_total_usd_per_mw` (2025-12-01 to 2026-09-01): what ERCOT's battery fleet was awarded day-ahead, per MW, each month (ERCOT's 60-day disclosures)
- Drawn: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_ancillary_usd_per_mw` (2025-12-01 to 2026-09-01): the fleet's day-ahead ancillary service revenue per MW
- Drawn: `erw:ercot_as_prices_monthly|ercot:ECRS|mcpc_dam_mean` (2023-06-01 to 2026-10-01): ERCOT's day-ahead clearing prices for reserve capacity, the services batteries sell, by month
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:storage_buildout_monthly|iso:ercot|battery_operating_mw_net_added_12m`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_energy_usd_per_mw`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:ercot_as_prices_monthly|ercot:NSPIN|mcpc_dam_mean`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:ercot_as_prices_monthly|ercot:REGDN|mcpc_dam_mean`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:ercot_as_prices_monthly|ercot:REGUP|mcpc_dam_mean`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:ercot_as_prices_monthly|ercot:RRS|mcpc_dam_mean`
- Held nearest: `erw:storage_buildout_monthly|us:total|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in the United States
- Held nearest: `erw:storage_buildout_monthly|iso:caiso|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in CAISO
- Held nearest: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|mw` (2025-12-01 to 2026-09-01): shares the niche's words

### 2. Time to connect new power plants to the grid (fits)

- Drawn: `erw:interconnection_durations_summary|lbnl_durations:caiso|median_months` (2006-01-01 to 2025-01-01): median months from interconnection request to operation, by the year projects began operating (Berkeley Lab)
- Drawn: `erw:interconnection_queue_summary|queue:ercot:all|mw_entered` (2002-01-01 to 2025-01-01): MW of requests entering the interconnection queues in the year
- Drawn: `erw:interconnection_agreements_by_grid|interconnection_agreements:caiso|mw_signed_in_year` (2017-01-01 to 2025-01-01): MW of interconnection agreements signed in the year
- Drawn: `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw` (2000-01-01 to 2025-01-01): MW withdrawn from US queues in the year
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_durations_summary|lbnl_durations:ercot|median_months`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_durations_summary|lbnl_durations:southeast|median_months`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_durations_summary|lbnl_durations:us|median_months`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_durations_summary|lbnl_durations:west|median_months`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_queue_summary|queue:us:all|mw_entered`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_agreements_by_grid|interconnection_agreements:ercot|mw_signed_in_year`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_agreements_by_grid|interconnection_agreements:us|mw_signed_in_year`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:interconnection_agreements_by_grid|interconnection_agreements:west|mw_signed_in_year`
- Does not fit: `erw:interconnection_queue_summary|queue:caiso:all|mw_entered`: its last value is for 2023

### 3. Projects that leave the interconnection queue (fits)

- Drawn: `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_count` (2000-01-01 to 2025-01-01): requests withdrawn from US queues in the year (Berkeley Lab, by withdrawal date)
- Drawn: `erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw` (2000-01-01 to 2025-01-01): MW withdrawn from US queues in the year (Berkeley Lab, by withdrawal date)
- Drawn: `erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count` (2006-01-01 to 2025-01-01): requests withdrawn from CAISO's queue in the year, by its own dates
- Drawn: `erw:iso_queue_snapshot_summary|iso_queue:caiso|completed_count` (2005-01-01 to 2025-01-01): requests in CAISO's or ERCOT's queue that reached operation in the year
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:iso_queue_snapshot_summary|iso_queue:ercot|completed_count`
- Held nearest: `erw:interconnection_queue_summary|queue:us:all|mw_entered` (1995-01-01 to 2025-01-01): MW entering US queues in the year
- Held nearest: `erw:interconnection_durations_summary|lbnl_durations:us|median_months` (1999-01-01 to 2025-01-01): median months from request to operation, US

### 4. Curtailed wind and solar power and where the surplus goes (fits)

- Drawn: `erw:iso_curtailment_monthly|caiso:ISO|curtailed_solar_mwh` (2014-06-01 to 2026-11-01): CAISO's solar output curtailed in the month, MWh
- Drawn: `erw:iso_curtailment_monthly|caiso:ISO|share_curtailed_pct` (2014-05-01 to 2026-10-01): the share of CAISO's wind and solar output curtailed in the month
- Drawn: `erw:caiso_curtailment_profile|caiso:ISO|battery_charging_mwh` (2025-09-01 to 2026-11-01): the energy CAISO's batteries charged in the month: where midday surplus goes
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:iso_curtailment_monthly|caiso:ISO|curtailed_wind_mwh`
- Held nearest: `erw:storage_buildout_monthly|iso:caiso|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in CAISO

### 5. US LNG export terminals (fits)

- Drawn: `erw:eia_gas_trade_monthly|eia:N9133US2|export_volume` (2015-01-01 to 2026-09-01): US LNG exports in the month, all terminals (EIA)
- Drawn: `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCAM-Z00_MMCF|export_volume` (2019-05-01 to 2026-09-01): LNG exports of one terminal in the month (EIA)
- Drawn: `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCAM-Z00_DMCF|export_price` (2022-01-01 to 2026-09-01): the price of one terminal's LNG exports in the month (EIA)
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCCPL-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCPT-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YCRP-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YELBA-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YFPT-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YPLAQ-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_ENG_YSPL-Z00_MMCF|export_volume`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCCPL-Z00_DMCF|export_price`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCPT-Z00_DMCF|export_price`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YCRP-Z00_DMCF|export_price`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YELBA-Z00_DMCF|export_price`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YFPT-Z00_DMCF|export_price`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YPLAQ-Z00_DMCF|export_price`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_lng_exports_monthly|eia:NGM_EPG0_PNG_YSPL-Z00_DMCF|export_price`

### 6. Public EV fast charging in the US (fits)

- Drawn: `erw:afdc_station_counts_annual|afdc_st:US|ev_ports_dc_fast` (2014-01-01 to 2025-01-01): public DC fast charging ports in the US near each year's end (DOE AFDC)
- Drawn: `erw:afdc_station_counts_annual|afdc_st:US|ev_locations` (2007-01-01 to 2025-01-01): public EV charging locations in the US near each year's end
- Drawn: `erw:afdc_vehicle_registrations_annual|afdc_reg:US|registrations_ev` (2016-01-01 to 2025-01-01): battery electric vehicles registered in the US (DOE AFDC)
- Held nearest: `erw:afdc_station_counts_annual|afdc_st:US|ev_ports_level2` (2014-01-01 to 2025-01-01): public Level 2 ports

### 7. Renewable natural gas for transport (D3 RINs) (fits)

- Drawn: `erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated` (2012-04-01 to 2026-09-01): cellulosic (D3) RINs generated each month (EPA EMTS); in 2025, 1,206 million of the 1,291 million were from renewable natural gas, CNG or LNG
- Drawn: `erw:carb_lcfs_credit_prices|carb:lcfs_credit|credit_price_weekly_avg` (2022-04-11 to 2026-11-09): California's Low Carbon Fuel Standard credit price, weekly (a second credit RNG earns)
- Held nearest: `erw:epa_rfs_rins_monthly|epa_rfs:d6|rins_generated` (2010-07-01 to 2026-09-01): conventional (D6) RINs, mostly corn ethanol
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|capacity_factor` (2023-01-01 to 2025-12-01): shares the niche's words
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|time_adjusted_capacity` (2023-01-01 to 2025-12-01): shares the niche's words
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:gas_turbine|capacity_factor` (2023-01-01 to 2025-12-01): shares the niche's words

### 8. Geothermal power in the US (fits)

- Drawn: `eia:generation:GEO` (): US net generation from geothermal, all sectors (EIA)
- Drawn: `erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|capacity_factor` (2023-01-01 to 2025-12-01): US geothermal capacity factor, monthly (EIA)
- Does not fit: `erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|time_adjusted_capacity`: level since 2025: it measures no change of the last years
- Held nearest: `erw:epa_ghg_inventory_annual|epa_ghgi:electric_power_industry|power:co2:geothermal` (1990-01-01 to 2022-01-01): shares the niche's words

### 9. US wood pellet production for export (fits)

- Drawn: `erw:eia_wood_pellets_monthly|eia_wood_pellets:export:US|export_price` (2016-01-01 to 2026-05-01): the price of US wood pellet exports (EIA)
- Drawn: `erw:eia_wood_pellets_monthly|eia_wood_pellets:sales:US-TOTAL|domestic_price` (2016-01-01 to 2026-05-01): the price of wood pellets sold in the US (EIA)
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:US-TOTAL|facilities`
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:US-TOTAL|fte_employees` (2016-01-01 to 2026-05-01): shares the niche's words
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:EAST|facilities` (2016-01-01 to 2026-05-01): shares the niche's words
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:EAST|fte_employees` (2016-01-01 to 2026-05-01): shares the niche's words
- Held nearest: `erw:eia_wood_pellets_monthly|eia_wood_pellets:capacity:SOUTH|facilities` (2016-01-01 to 2026-05-01): shares the niche's words

### 10. Uranium and enrichment for US reactors (fits)

- Drawn: `erw:eia_uranium_marketing_annual|eia_uranium:us|purchased_foreign_origin` (2003-01-01 to 2025-01-01): uranium of foreign origin bought by US reactor owners and operators (EIA)
- Drawn: `erw:eia_uranium_marketing_annual|eia_uranium:us|price_purchased_total` (2003-01-01 to 2025-01-01): the weighted price US owners and operators paid for uranium (EIA)
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_foreign_origin`
- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_price`
- Held nearest: `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_total` (2003-01-01 to 2025-01-01): shares the niche's words
- Held nearest: `erw:eia_uranium_marketing_annual|eia_uranium:us|enrichment_us_origin` (2003-01-01 to 2025-01-01): shares the niche's words

### 11. Datacenter time to power (refused)

- Held nearest: `erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw` (2025-05-28 to 2026-06-19): large loads with ERCOT's approval to energize, MW (not a wait)
- Held nearest: `erw:interconnection_durations_summary|lbnl_durations:us|median_months` (1999-01-01 to 2025-01-01): power plants' months from request to operation, not loads'
- The refusal a run gives: Thesis Builder does not write "Datacenter time to power": the warehouse holds 0 current series that measure its own question (How many months does a data center wait from its request for power to its connection?), and a report needs 2. Held nearest: large loads with ERCOT's approval to energize (2025-05-28 to 2026-06-19); median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab), United States (1999-01-01 to 2025-01-01).

### 12. Gas plants beside data centers (refused)

- Held nearest: `erw:interconnection_queue_summary|queue:ercot:gas|mw_entered` (2002-01-01 to 2025-01-01): gas-fired requests entering the queue (any buyer)
- Held nearest: `erw:interconnection_queue_summary|queue:us:gas|mw_entered` (1997-01-01 to 2025-01-01): gas-fired requests entering the queue (any buyer)
- Held nearest: `erw:eia_capacity_factors_monthly|eia_epa_cf:natural_gas:combined_cycle|capacity_factor` (2023-01-01 to 2025-12-01): the gas fleet's capacity factor
- The refusal a run gives: Thesis Builder does not write "Gas plants beside data centers": the warehouse holds 0 current series that measure its own question (How many megawatts of gas-fired plants are built or planned on or beside data center sites, year by year?), and a report needs 2. Held nearest: MW of requests entering the interconnection queue in the year, ercot, gas (2002-01-01 to 2025-01-01); MW of requests entering the interconnection queue in the year, us, gas (1997-01-01 to 2025-01-01); capacity factor, natural gas, combined cycle (2023-01-01 to 2025-12-01).

### 13. Large-load waits for power, where they are measured (refused)

- Held nearest: `erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw` (2025-05-28 to 2026-06-19): large loads with ERCOT's approval to energize, MW (not a wait)
- Held nearest: `erw:ercot_large_load_status|ercot:large_load|observed_simultaneous_peak_mw` (2025-05-28 to 2026-06-19): ERCOT's approved large loads at their highest hour together (not a wait)
- Held nearest: `erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw` (2025-05-28 to 2026-06-19): shares the niche's words
- The refusal a run gives: Thesis Builder does not write "Large-load waits for power, where they are measured": the warehouse holds 0 current series that measure its own question (How many months does a large load (a data center, a plant) wait from its request for power to its connection, where a grid or a utility measures it?), and a report needs 2. Held nearest: large loads with ERCOT's approval to energize (2025-05-28 to 2026-06-19); ERCOT's approved large loads at their highest hour together (2025-05-28 to 2026-06-19); ERCOT's approved large loads' own monthly peaks added together, as ERCOT reported them on each date (2025-05-28 to 2026-06-19).

### 14. Nuclear restarts and uprates (refused)

- Does not fit: `erw:nrc_license_actions|nrc_uprates:US|approved_mwt_cumulative`: level since 2021: it measures no change of the last years
- Does not fit: `erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative`: level since 2021: it measures no change of the last years
- Held nearest: `erw:nuclear_fleet_status|nuclear_fleet:US|capacity_mw` (2007-01-01 to 2026-01-01): the whole fleet's capacity
- Held nearest: `erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|capacity_factor` (2015-01-01 to 2025-01-01): the whole fleet's capacity factor
- The refusal a run gives: Thesis Builder does not write "Nuclear restarts and uprates": the warehouse holds 0 current series that measure its own question (How many megawatts of uprates and restarts are approved and added to the US fleet, year by year?), and a report needs 2. Held nearest: nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day), United States (2007-01-01 to 2026-01-01); US nuclear capacity factor (2015-01-01 to 2025-01-01).

## What Part C takes from this

- The order of Part C is this table's order among the niches that fit: one niche until two fresh readers each give 7 or
  more, or three failures, then the next.
- The four refused niches are not written; each refusal is what a run of it now prints, before any call is paid for.
