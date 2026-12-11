# `eia861_energy_efficiency`

One utility's figure for its energy efficiency programs (savings, costs or average life) in one state, balancing authority and customer sector, for one year, from Form EIA-861's energy efficiency file.

| | |
|---|---|
| Shape | series (eia861 family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the data year's 1 January at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2015-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 187,850 in the staged file; 187,850 in coverage.csv; 187,850 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T16:56:34Z to 2026-10-21T17:49:02Z (each row's retrieved_at); header: Retrieved: 20261023T042716Z (UTC) by warehouse/connectors/eia861_efficiency.py (the zips as saved by earlier runs) |
| Revisions | A run reads the years given with --years and writes the table whole; vintage is not filled. EIA's aggregates 88888 and 99999 left out; a '.' cell has no row. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; year |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Form EIA-861 Annual Electric Power Industry Report, energy efficiency, https://www.eia.gov/electricity/data/eia861/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Form EIA-861"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia861_efficiency.md |

## Cite

U.S. Energy Information Administration (EIA). Form EIA-861 Annual Electric Power Industry Report, energy efficiency. Via the Energy Research Warehouse (ERW), table `eia861_energy_efficiency`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia861_ee:<utility number>:<state>:<balancing authority>; ends in a colon where EIA gives no balancing authority. Type: text. for example eia861_ee:10000:KS:SWPP, eia861_ee:10000:MO:SWPP, eia861_ee:10005:KS:SWPP; 794 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 13059429670.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, year (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AK, US-AL, US-AR; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The utility's name, not a pricing node. Type: text. for example AEP Texas Central Company, AEP Texas North Company, AES Indiana; 801 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:eia861:energy_efficiency (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612015.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612016.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612017.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612018.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612019.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612020.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612021.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612022.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612023.zip, https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip, https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T16:56:34Z, 2026-10-21T17:48:28Z, 2026-10-21T17:48:31Z, 2026-10-21T17:48:34Z, 2026-10-21T17:48:37Z, 2026-10-21T17:48:40Z, 2026-10-21T17:48:44Z, 2026-10-21T17:48:48Z, 2026-10-21T17:48:52Z, 2026-10-21T17:48:57Z, 2026-10-21T17:49:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_utility_number` | EIA's utility identifier | none | Type: integer. lowest 122, highest 66867; 734 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_state` | The state, two-letter postal code | none | Type: text. for example AK, AL, AR; 52 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_ba_code` | The balancing authority (the grid operator of the area) code EIA gives for the row | none | Type: text. for example AEC, AECI, AVA; 51 distinct values (read 2026-11-20). An empty cell: EIA gives no balancing authority. |
| `x_website` | The web address EIA gives for the utility's efficiency programs, as written | none | Type: text. for example (BPA) https://customerportal.bpa.gov/spring/pages/dashboard.aspx Clearesult (PECI) https://na33.salesforce.com/home/home.jsp, **FOOTNOTE** The one-time incentive payments are made at the time of installation. No additional payments are made by East River Electric Power Coop., Inc. during the life cycle of the equipment., 0; 683 distinct values (read 2026-11-20). An empty cell: EIA gives none, or the year's sheet has no Website column. The source's name: Website. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `annual_customer_incentives_commercial` | Customer incentives in the reporting year (incremental), commercial sector, USD | USD | 5,011 |
| `annual_customer_incentives_industrial` | Customer incentives in the reporting year (incremental), industrial sector, USD | USD | 3,481 |
| `annual_customer_incentives_residential` | Customer incentives in the reporting year (incremental), residential sector, USD (EIA's thousand dollars times 1,000) | USD | 5,605 |
| `annual_customer_incentives_total` | Customer incentives in the reporting year (incremental), all sectors, USD | USD | 5,707 |
| `annual_customer_incentives_transportation` | Customer incentives in the reporting year (incremental), transportation sector, USD | USD | 2,230 |
| `annual_energy_savings_commercial` | Energy savings in the reporting year (incremental), commercial sector, MWh | MWh | 5,078 |
| `annual_energy_savings_industrial` | Energy savings in the reporting year (incremental), industrial sector, MWh | MWh | 3,526 |
| `annual_energy_savings_residential` | Energy savings in the reporting year (incremental), residential sector, MWh | MWh | 5,659 |
| `annual_energy_savings_total` | Energy savings in the reporting year (incremental), all sectors, MWh | MWh | 5,761 |
| `annual_energy_savings_transportation` | Energy savings in the reporting year (incremental), transportation sector, MWh | MWh | 2,271 |
| `annual_other_costs_commercial` | All other costs in the reporting year (incremental), commercial sector, USD | USD | 4,659 |
| `annual_other_costs_industrial` | All other costs in the reporting year (incremental), industrial sector, USD | USD | 3,311 |
| `annual_other_costs_residential` | All other costs in the reporting year (incremental), residential sector, USD (EIA's thousand dollars times 1,000) | USD | 5,165 |
| `annual_other_costs_total` | All other costs in the reporting year (incremental), all sectors, USD | USD | 5,250 |
| `annual_other_costs_transportation` | All other costs in the reporting year (incremental), transportation sector, USD | USD | 2,197 |
| `annual_peak_savings_commercial` | Peak demand savings in the reporting year (incremental), commercial sector, MW | MW | 4,767 |
| `annual_peak_savings_industrial` | Peak demand savings in the reporting year (incremental), industrial sector, MW | MW | 3,367 |
| `annual_peak_savings_residential` | Peak demand savings in the reporting year (incremental), residential sector, MW | MW | 5,249 |
| `annual_peak_savings_total` | Peak demand savings in the reporting year (incremental), all sectors, MW | MW | 5,376 |
| `annual_peak_savings_transportation` | Peak demand savings in the reporting year (incremental), transportation sector, MW | MW | 2,223 |
| `life_customer_incentives_commercial` | Customer incentives over the programs' life (incremental life cycle), commercial sector, USD | USD | 5,002 |
| `life_customer_incentives_industrial` | Customer incentives over the programs' life (incremental life cycle), industrial sector, USD | USD | 3,474 |
| `life_customer_incentives_residential` | Customer incentives over the programs' life (incremental life cycle), residential sector, USD (EIA's thousand dollars times 1,000) | USD | 5,597 |
| `life_customer_incentives_total` | Customer incentives over the programs' life (incremental life cycle), all sectors, USD | USD | 5,697 |
| `life_customer_incentives_transportation` | Customer incentives over the programs' life (incremental life cycle), transportation sector, USD | USD | 2,225 |
| `life_energy_savings_commercial` | Energy savings of the year's programs over their life (incremental life cycle), commercial sector, MWh | MWh | 5,066 |
| `life_energy_savings_industrial` | Energy savings of the year's programs over their life (incremental life cycle), industrial sector, MWh | MWh | 3,510 |
| `life_energy_savings_residential` | Energy savings of the year's programs over their life (incremental life cycle), residential sector, MWh | MWh | 5,657 |
| `life_energy_savings_total` | Energy savings of the year's programs over their life (incremental life cycle), all sectors, MWh | MWh | 5,759 |
| `life_energy_savings_transportation` | Energy savings of the year's programs over their life (incremental life cycle), transportation sector, MWh | MWh | 2,251 |
| `life_other_costs_commercial` | All other costs over the programs' life (incremental life cycle), commercial sector, USD | USD | 4,658 |
| `life_other_costs_industrial` | All other costs over the programs' life (incremental life cycle), industrial sector, USD | USD | 3,310 |
| `life_other_costs_residential` | All other costs over the programs' life (incremental life cycle), residential sector, USD (EIA's thousand dollars times 1,000) | USD | 5,165 |
| `life_other_costs_total` | All other costs over the programs' life (incremental life cycle), all sectors, USD | USD | 5,245 |
| `life_other_costs_transportation` | All other costs over the programs' life (incremental life cycle), transportation sector, USD | USD | 2,196 |
| `life_peak_savings_commercial` | Peak demand savings over the programs' life (incremental life cycle), commercial sector, MW | MW | 4,755 |
| `life_peak_savings_industrial` | Peak demand savings over the programs' life (incremental life cycle), industrial sector, MW | MW | 3,356 |
| `life_peak_savings_residential` | Peak demand savings over the programs' life (incremental life cycle), residential sector, MW | MW | 5,247 |
| `life_peak_savings_total` | Peak demand savings over the programs' life (incremental life cycle), all sectors, MW | MW | 5,377 |
| `life_peak_savings_transportation` | Peak demand savings over the programs' life (incremental life cycle), transportation sector, MW | MW | 2,203 |
| `weighted_average_life_commercial` | EIA's weighted average life of the programs, commercial sector, years | year | 5,014 |
| `weighted_average_life_industrial` | EIA's weighted average life of the programs, industrial sector, years | year | 3,418 |
| `weighted_average_life_residential` | EIA's weighted average life of the programs, residential sector, years | year | 5,637 |
| `weighted_average_life_transportation` | EIA's weighted average life of the programs, transportation sector, years | year | 2,138 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia861_energy_efficiency.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
