# `eia_international_electricity_annual`

One year's electricity figure (generation by product, consumption, trade, losses or capacity) for the U.S., Canada or Mexico, from EIA's International Energy Statistics.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1980-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 4,131 in the staged file; 4,131 in coverage.csv; 4,131 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T04:55:57Z to 2026-10-23T04:55:57Z (each row's retrieved_at); header: Retrieved: 20261023T045557Z (UTC) by warehouse/connectors/eia_international_electricity.py; 0 requests of 20 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), International Energy Statistics (API v2), https://www.eia.gov/international/data/world |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, International Energy Statistics"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_international_electricity_annual.md |

## Cite

U.S. Energy Information Administration (EIA). International Energy Statistics (API v2). Via the Energy Research Warehouse (ERW), table `eia_international_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_intl:<EIA country code CAN, MEX, USA>:<EIA product id>. Type: text. for example eia_intl:CAN:116, eia_intl:CAN:117, eia_intl:CAN:2; 51 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1980-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 45 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -63800200.0, highest 4392552346.23; 3273 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The country's two-letter ISO code (CA, MX, US). Type: text. values: CA, MX, US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <country>, <product> in EIA's names. Type: text. for example Canada, Biomass and waste, Canada, Coal, Canada, Electricity; 51 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:international (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/international/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&start=1980&facets%5BcountryRegionId%5D%5B%5D=CAN&facets%5BcountryRegionId%5D%5B%5D=MEX&facets%5BcountryRegionId%5D%5B%5D=USA&facets%5BactivityId%5D%5B%5D=12&facets%5BactivityId%5D%5B%5D=7&facets%5BactivityId%5D%5B%5D=2&facets%5BactivityId%5D%5B%5D=3&facets%5BactivityId%5D%5B%5D=4&facets%5BactivityId%5D%5B%5D=23&facets%5BactivityId%5D%5B%5D=9&facets%5Bunit%5D%5B%5D=BKWH&facets%5Bunit%5D%5B%5D=MK (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T04:55:57Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_data_flag` | EIA's flag on the value where it gives one (for example a value that rounds to zero) | none | Type: text. values: A value exists, but rounds to zero; non-rounded values appear when downloaded, Values derived using SMR estimation methodology. Appears as a superscript., Values flagged perliminary by source. Appears as a superscript. (read 2026-11-20). An empty cell: EIA gives no flag. The source's name: dataFlagDescription. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Generating capacity, MW (EIA's million kW times 1,000) | MW | 1,355 |
| `consumption` | Electricity consumption, MWh | MWh | 135 |
| `distribution_losses` | Electricity transmission and distribution losses, MWh | MWh | 135 |
| `exports` | Electricity exports, MWh | MWh | 135 |
| `generation` | Net electricity generation from the product, MWh (EIA's billion kWh times 1,000,000) | MWh | 2,101 |
| `imports` | Electricity imports, MWh | MWh | 135 |
| `net_imports` | Electricity net imports, MWh | MWh | 135 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_international_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
