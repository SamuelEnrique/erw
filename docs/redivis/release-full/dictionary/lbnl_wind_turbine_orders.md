# `lbnl_wind_turbine_orders`

One reported US wind turbine order and its price, from the 'Wind Turbine Prices' sheet of Berkeley Lab's Land-Based Wind Energy Technology Data Update, 2026 Edition; LBNL names no buyer, maker or size.

| | |
|---|---|
| Shape | events (lbnl family; tier source) |
| Keys | event_id |
| Time | No time column; event_date is the order date. |
| Span | 1997-02-01T00:00:00Z to 2016-07-01T00:00:00Z (event) |
| Rows | 122 in the staged file; 122 in coverage.csv; 122 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T08:30:19Z to 2026-10-23T08:30:19Z (each row's retrieved_at); header: Retrieved: 20261023T122312Z (UTC) by warehouse/connectors/lbnl_wind_costs.py; the data file retrieved 2026-10-23T08:30:19Z |
| Revisions | Rewritten whole by each run from the data file lbnl_ppa_prices.py saves; one edition, no vintage column. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | Berkeley Lab |
| Source | Lawrence Berkeley National Laboratory (Berkeley Lab), Land-Based Wind Energy Technology Data Update (turbine prices, CapEx, LCOE), https://eta-publications.lbl.gov/publications/land-based-wind-energy-technology-0 |
| License | CC BY 4.0, as the data file's copyright notice states; cite Berkeley Lab and the report. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/lbnl_projects.md |

## Cite

Lawrence Berkeley National Laboratory (Berkeley Lab). Land-Based Wind Energy Technology Data Update (turbine prices, CapEx, LCOE). Via the Energy Research Warehouse (ERW), table `lbnl_wind_turbine_orders`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Here: lbnl_turbine_order:<12 hex of the date and price>. Type: text. for example lbnl_turbine_order:0121b0cee60b, lbnl_turbine_order:062d49ea1b06, lbnl_turbine_order:070a511dac68; 122 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 1997-02-01, latest 2016-07-01; 93 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Here: Always turbine_order. Type: text. values: turbine_order (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: empty. no cell holds a value (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Here: USD per kW (real 2025 dollars), not per MWh. Unit: the row's currency per MWh, unless the table's file says otherwise. Type: number. lowest 843.3067, highest 2947.8718; 121 distinct values (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: text. values: USD (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:wind_costs (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://eta-publications.lbl.gov/sites/default/files/2026-08/data_file_land-based_wind_energy_technology_update_2026_edition_public_0.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T08:30:19Z (read 2026-11-20). |
| `x_price_unit` | The price's unit in words: USD/kW, real 2025 dollars | none | Type: text. values: USD/kW, real 2025 dollars (read 2026-11-20). An empty cell: never empty. |
| `x_dollar_year` | The year of the real dollars the price is in | none | Type: integer. values: 2025 (read 2026-11-20). An empty cell: never empty. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_wind_turbine_orders.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
