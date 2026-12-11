# `desnz_uk_gas_quarterly`

One line of the UK's natural gas balance (supply, demand and the consuming sectors) in one quarter, 1998 to 2026 (Energy Trends table 4.1).

| | |
|---|---|
| Shape | series (desnz family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the quarter's first day at 00:00:00Z; freq P3M. |
| Span | 1998-01-01T00:00:00Z to 2026-04-01T00:00:00Z (P3M) |
| Rows | 2,394 in the staged file; 2,394 in coverage.csv; 2,394 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T02:17:00Z to 2026-10-24T02:17:00Z (each row's retrieved_at); header: Retrieved: 20261024T022020Z (UTC) by warehouse/connectors/desnz_gas.py; the workbook retrieved 2026-10-24T02:17:00Z |
| Revisions | Merged by (entity, variable, ts_utc), a row of the new issue replacing the same row and a row the new issue no longer gives kept; vintage is the workbook's last-modified time; a quarter DESNZ marks provisional carries x_provisional yes. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | UK Department for Energy Security and Net Zero (DESNZ) |
| Source | UK Department for Energy Security and Net Zero (DESNZ), Energy Trends section 4: gas (table ET 4.1, natural gas supply and consumption), https://www.gov.uk/government/statistics/gas-section-4-energy-trends |
| License | public (the Open Government Licence v3.0). Contains public sector information licensed under the Open Government Licence v3.0. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/desnz_uk_gas_quarterly.md |

## Cite

UK Department for Energy Security and Net Zero (DESNZ). Energy Trends section 4: gas (table ET 4.1, natural gas supply and consumption). Via the Energy Research Warehouse (ERW), table `desnz_uk_gas_quarterly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: Always desnz_et41:uk. Type: text. values: desnz_et41:uk (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1998-01-01T00:00:00Z, latest 2026-04-01T00:00:00Z; 114 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -24960040.0, highest 376669000.0; 2263 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P3M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always GB, standing for the UK. Type: text. values: GB (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The balance line as DESNZ writes it, notes included, not a pricing node. Type: text. values: Domestic, Electricity generation, Energy industry use, Exports [note 2], Final Consumption, Heat generation [note 7], Imports [note 2], Imports of Liquefied Natural Gas [note 3], Indigenous production, Iron & steel, Losses [note 8], Non energy use, Other final users, Other industries, Statistical difference, Stock change [note 4] [note 5], Total demand, Total supply, Transfers [note 6], Transformation, Transport (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: desnz:energy_trends_4_1 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://assets.publishing.service.gov.uk/media/6aba6b15fceb6fb3a65012ba/ET_4.1_SEP_26.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T02:17:00Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time. Type: utc time. values: 2026-09-28T13:26:45Z (read 2026-11-20). |
| `x_provisional` | yes for a quarter DESNZ marks provisional (revised in a later issue), else no | none | Type: text. values: no, yes (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `domestic` | Final consumption by households (domestic), MWh | MWh | 114 |
| `electricity_generation` | Gas used for electricity generation, MWh | MWh | 114 |
| `energy_industry_use` | Gas used by the energy industries themselves, MWh | MWh | 114 |
| `exports` | Gas exports, MWh (positive, subtracted in the balance) | MWh | 114 |
| `final_consumption` | Final consumption of gas, MWh | MWh | 114 |
| `heat_generation` | Gas used for heat generation, MWh (the latest year estimated from the previous year's, note 7) | MWh | 114 |
| `imports` | Gas imports, MWh (physical flows from 2000, DESNZ's note 2) | MWh | 114 |
| `imports_of_liquefied_natural_gas` | Imports of liquefied natural gas (LNG), part of imports, MWh (cargoes counted from 2016, note 3) | MWh | 114 |
| `indigenous_production` | Gas produced in the UK in the quarter, MWh (DESNZ's GWh times 1,000) | MWh | 114 |
| `iron_steel` | Final consumption by iron and steel, MWh | MWh | 114 |
| `losses` | Gas losses, MWh (revised from 2013, note 8) | MWh | 114 |
| `non_energy_use` | Gas used for non-energy purposes, MWh | MWh | 114 |
| `other_final_users` | Final consumption by other final users, MWh | MWh | 114 |
| `other_industries` | Final consumption by other industries, MWh | MWh | 114 |
| `statistical_difference` | Statistical difference between supply and demand, DESNZ's line, MWh | MWh | 114 |
| `stock_change` | Stock change, MWh: positive a draw from stocks, negative a build (DESNZ's note 4) | MWh | 114 |
| `total_demand` | Total gas demand, DESNZ's line, MWh | MWh | 114 |
| `total_supply` | Total gas supply, DESNZ's line, MWh | MWh | 114 |
| `transfers` | Transfers, MWh (biomethane transfers may be estimated, note 6) | MWh | 114 |
| `transformation` | Gas used in transformation (to make electricity and heat), MWh | MWh | 114 |
| `transport` | Final consumption by transport, MWh | MWh | 114 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/desnz_uk_gas_quarterly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
