# `lbnl_wind_costs`

One wind cost measure for one year from Berkeley Lab's Land-Based Wind Energy Technology Data Update, 2026 Edition: a turbine maker's or LBNL's average turbine price, or the installed cost or levelized cost of the projects of a commercial operation year.

| | |
|---|---|
| Shape | series (lbnl family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year (a year, not an instant); freq P1Y. For capex and lcoe the year is the projects' commercial operation year; for maker turbine prices it is from LBNL's mid-year dates. |
| Span | 1983-01-01T00:00:00Z to 2025-06-30T00:00:00Z (P1Y) |
| Rows | 119 in the staged file; 119 in coverage.csv; 119 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:30:19Z to 2026-10-23T08:30:19Z (each row's retrieved_at); header: Retrieved: 20261023T122301Z (UTC) by warehouse/connectors/lbnl_wind_costs.py; the data file retrieved 2026-10-23T08:30:19Z |
| Revisions | Rewritten whole by each run from the data file lbnl_ppa_prices.py saves; one edition. vintage is the data file's time (UTC). |
| Staged from | this machine's warehouse/output |
| Units | USD/MWh; USD/kW |
| Publishers | Berkeley Lab |
| Source | Lawrence Berkeley National Laboratory (Berkeley Lab), Land-Based Wind Energy Technology Data Update (turbine prices, CapEx, LCOE), https://eta-publications.lbl.gov/publications/land-based-wind-energy-technology-0 |
| License | CC BY 4.0, as the data file's copyright notice states; cite Berkeley Lab and the report. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/lbnl_projects.md |

## Cite

Lawrence Berkeley National Laboratory (Berkeley Lab). Land-Based Wind Energy Technology Data Update (turbine prices, CapEx, LCOE). Via the Energy Research Warehouse (ERW), table `lbnl_wind_costs`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: lbnl_wind_cost:<turbine_price/capex/lcoe>:<vestas/sgre/nordex/lbnl/us>. Type: text. values: lbnl_wind_cost:capex:us, lbnl_wind_cost:lcoe:us, lbnl_wind_cost:turbine_price:lbnl, lbnl_wind_cost:turbine_price:nordex, lbnl_wind_cost:turbine_price:sgre, lbnl_wind_cost:turbine_price:vestas (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1983-01-01T00:00:00Z, latest 2025-06-30T00:00:00Z; 52 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 39.83157083728906, highest 5618.100071623097; 119 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MWh, USD/kW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US; empty on the makers' global average turbine prices (40 rows). Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not a pricing node: the sheet's block heading for turbine prices (as 'Vestas global average', 'Average Turbine Price'), else 'projects of COD <year>'. Type: text. for example Average Turbine Price, Nordex global average, SGRE global average; 35 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:wind_costs (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:30:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The data file's time, UTC. Type: utc time. values: 2026-08-31T00:14:36Z (read 2026-11-20). |
| `x_sample` | The number of projects in the year's sample | count | Unit: count. Type: integer. lowest 4, highest 131; 31 distinct values (read 2026-11-20). An empty cell: Empty on turbine price rows. |
| `x_sample_mw` | The capacity of the LCOE sample's projects | MW | Unit: MW. Type: number. lowest 46.67, highest 17184.1; 28 distinct values (read 2026-11-20). An empty cell: Empty on turbine price and capex rows (LCOE only). |
| `x_dollar_year` | The year of the real dollars the values are in | none | Type: integer. values: 2025 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capex` | The capacity-weighted installed project cost of the commercial operation year's projects, real 2025 USD per kW | USD/kW | 31 |
| `lcoe` | The generation-weighted levelized cost of energy of the commercial operation year's projects, real 2025 USD per MWh | USD/MWh | 28 |
| `turbine_price` | The wind turbine price in real 2025 USD per kW: a maker's global average (Vestas, SGRE, Nordex) at LBNL's mid-year dates, or LBNL's US average a year | USD/kW | 60 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_wind_costs.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
