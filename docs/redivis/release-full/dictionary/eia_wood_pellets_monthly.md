# `eia_wood_pellets_monthly`

One month's figure from EIA's Monthly Densified Biomass Fuel Report (wood pellets) for a region, the U.S. or a feedstock type (a price, a feedstock cost, facilities or employees).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2016-01-01T00:00:00Z to 2026-05-01T00:00:00Z (P1M) |
| Rows | 2,090 in the staged file; 2,090 in coverage.csv; 2,090 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T23:57:46Z to 2026-10-21T23:57:46Z (each row's retrieved_at); header: Retrieved: 20261021T235746Z (UTC) by warehouse/connectors/eia_wood_pellets.py; 0 requests of 13 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/short_ton; count |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Monthly Densified Biomass Fuel Report (API v2), https://www.eia.gov/biofuels/biomass/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Monthly Densified Biomass Fuel Report"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_wood_pellets_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Monthly Densified Biomass Fuel Report (API v2). Via the Energy Research Warehouse (ERW), table `eia_wood_pellets_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_wood_pellets:<sales/export/capacity/feedstocks>:<region or fuel type>. Type: text. values: eia_wood_pellets:capacity:EAST, eia_wood_pellets:capacity:SOUTH, eia_wood_pellets:capacity:US-TOTAL, eia_wood_pellets:capacity:WEST, eia_wood_pellets:export:US, eia_wood_pellets:feedstocks:OR, eia_wood_pellets:feedstocks:RP, eia_wood_pellets:feedstocks:SR, eia_wood_pellets:feedstocks:WPMR, eia_wood_pellets:sales:EAST, eia_wood_pellets:sales:SOUTH, eia_wood_pellets:sales:US-TOTAL, eia_wood_pellets:sales:WEST (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-05-01T00:00:00Z; 125 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 2610.0; 1370 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/short_ton, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row, the regions included. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's region or fuel type name. Type: text. values: EAST, Other Residuals, Roundwood/Pulpwood, SOUTH, Sawmill Residuals, US, US-TOTAL, WEST, Wood Product Manufacturing Residuals (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:densified-biomass (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/densified-biomass/capacity-by-region/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=number-of-facilities&data%5B%5D=number-of-fte-employees&start=2016-01, https://api.eia.gov/v2/densified-biomass/export-sales-and-price/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=average-price&start=2016-01, https://api.eia.gov/v2/densified-biomass/feedstocks-and-cost/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=cost&start=2016-01, https://api.eia.gov/v2/densified-biomass/sales-and-price-by-region/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=average-price&start=2016-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T23:57:46Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `domestic_price` | Average price of domestic sales of densified biomass in the region, USD per short ton | USD/short_ton | 500 |
| `export_price` | Average price of densified biomass exports, USD per short ton | USD/short_ton | 113 |
| `facilities` | Number of densified biomass facilities in the region | count | 500 |
| `feedstock_cost` | Cost of the feedstock type, USD per short ton | USD/short_ton | 477 |
| `fte_employees` | Full-time equivalent employees of the region's facilities | count | 500 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_wood_pellets_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
