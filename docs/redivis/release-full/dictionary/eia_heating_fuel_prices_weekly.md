# `eia_heating_fuel_prices_weekly`

One week's residential or wholesale price of heating oil or propane in one state, PADD or the nation, in the heating season.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is EIA's week date at 00:00:00Z (freq P1W); weeks outside the heating season have no rows. |
| Span | 2012-01-02T00:00:00Z to 2026-10-19T00:00:00Z (P1W) |
| Rows | 48,534 in the staged file; 48,534 in coverage.csv; 48,534 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T00:51:42Z to 2026-10-22T00:51:42Z (each row's retrieved_at); header: Retrieved: 20261022T005142Z (UTC) by warehouse/connectors/eia_heating_fuel_prices.py; 0 requests of 13 |
| Revisions | Rewritten whole by each run (write_snapshot); a saved page is reused unless asked fresh. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/gal |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Heating Oil and Propane Update, weekly prices (API v2), https://www.eia.gov/petroleum/heatingoilpropane/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Heating Oil and Propane Update"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_heating_fuel_prices_weekly.md |

## Cite

U.S. Energy Information Administration (EIA). Heating Oil and Propane Update, weekly prices (API v2). Via the Energy Research Warehouse (ERW), table `eia_heating_fuel_prices_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_heating_price:<EIA series id> (one product, process and area). Type: text. for example eia_heating_price:W_EPD2F_PRS_NUS_DPG, eia_heating_price:W_EPD2F_PRS_R10_DPG, eia_heating_price:W_EPD2F_PRS_R1X_DPG; 140 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2012-01-02T00:00:00Z, latest 2026-10-19T00:00:00Z; 383 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.256, highest 6.431; 4855 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state, US for the U.S. and for a PADD. Type: text. for example US, US-AL, US-AR; 40 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name (heating oil or propane). Type: text. for example Alabama Propane Residential Price (Dollars per Gallon), Alabama Propane Wholesale/Resale Price (Dollars per Gallon), Arkansas Propane Residential Price (Dollars per Gallon); 140 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/pri/wfr (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/pri/wfr/data/?api_key=REDACTED&frequency=weekly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=PRS&facets%5Bprocess%5D%5B%5D=PWR&start=2012-01-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T00:51:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `residential_price` | Residential price (EIA process PRS) of heating oil or propane, USD a gallon | USD/gal | 27,174 |
| `wholesale_price` | Wholesale price (EIA process PWR) of heating oil or propane, USD a gallon | USD/gal | 21,360 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_heating_fuel_prices_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
