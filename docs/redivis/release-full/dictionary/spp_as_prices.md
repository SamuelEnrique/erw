# `spp_as_prices`

The day-ahead market clearing price of one operating reserve product, for one of SPP's two named reserve regions, for one hour.

| | |
|---|---|
| Shape | series (spp family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the start of the hour in UTC (SPP's GMTIntervalEnd less one hour); operating days are Central (America/Chicago) days. |
| Span | 2024-09-01T05:00:00Z to 2026-10-04T04:00:00Z (PT1H) |
| Rows | 159,432 in the staged file; 159,432 in coverage.csv; 159,432 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-04T03:33:35Z to 2026-10-04T03:56:53Z (each row's retrieved_at); header: Retrieved: 20261004T040948Z (UTC) by warehouse/connectors/spp_as_prices.py |
| Revisions | Merged by (entity, variable, ts_utc), a day already in the raw files is not asked again; one run (4 October 2026) wrote every row and none has refreshed it since. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD/MW-hour |
| Publishers | SPP |
| Source | Southwest Power Pool (SPP), Day-Ahead Market Clearing Prices (MCP) for operating reserve, https://portal.spp.org/pages/da-mcp |
| License | public, with citation. SPP's terms (https://www.spp.org/terms-conditions/): "Permission is implicitly granted to copy and distribute (via computer network or printed form) in whole or in part (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication". A commercial use needs SPP's written authorization. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/spp_as_prices.md |

## Cite

Southwest Power Pool (SPP). Day-Ahead Market Clearing Prices (MCP) for operating reserve. Via the Energy Research Warehouse (ERW), table `spp_as_prices`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: spp:SPP (every file) or spp:SWPW (files from 2026-04-01), the reserve region the file names; SPP's file does not spell out SWPW, which EIA's 930 reference tables name the Southwest Power Pool West Balancing Authority Area, active from 1 April 2026 (EIA930_Reference_Tables.xlsx sheet BAs, saved under warehouse/raw/eia930_reference, read 2026-11-20). Type: text. values: spp:SPP, spp:SWPW (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-09-01T05:00:00Z, latest 2026-10-04T04:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 447.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD/MW-hour (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: The same list of fourteen states in every row (SPP's footprint), whatever the region. Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: spp_dam in every row: SPP's day-ahead market. Type: text. values: spp_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The reserve region as SPP's file names it, SPP or SWPW; SPP's numbered reserve zones are not held. Type: text. values: SPP, SWPW (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: spp:DA-MCP (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://portal.spp.org/file-browser-api/download/da-mcp?path=/2024/2024.zip, https://portal.spp.org/file-browser-api/download/da-mcp?path=/2025/01/DA-MCP-202501010100.csv, https://portal.spp.org/file-browser-api/download/da-mcp?path=/2025/01/DA-MCP-202501020100.csv; 642 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-04T03:33:35Z, latest 2026-10-04T03:56:53Z; 642 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `as_price_dam_rampdn` | Day-ahead clearing price of ramp capability down (SPP's RampDN), USD per MW held for one hour; 0.0 in every hour held | USD/MW-hour | 22,776 |
| `as_price_dam_rampup` | Day-ahead clearing price of ramp capability up (SPP's RampUP), USD per MW held for one hour | USD/MW-hour | 22,776 |
| `as_price_dam_regdn` | Day-ahead clearing price of regulation down (SPP's RegDN), USD per MW held for one hour | USD/MW-hour | 22,776 |
| `as_price_dam_regup` | Day-ahead clearing price of regulation up (SPP's RegUP), USD per MW held for one hour | USD/MW-hour | 22,776 |
| `as_price_dam_spin` | Day-ahead clearing price of spinning reserve (SPP's Spin), USD per MW held for one hour | USD/MW-hour | 22,776 |
| `as_price_dam_supp` | Day-ahead clearing price of supplemental reserve (SPP's Supp), USD per MW held for one hour | USD/MW-hour | 22,776 |
| `as_price_dam_uncup` | Day-ahead clearing price of uncertainty reserve up (SPP's UncUP), USD per MW held for one hour | USD/MW-hour | 22,776 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/spp_as_prices.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
