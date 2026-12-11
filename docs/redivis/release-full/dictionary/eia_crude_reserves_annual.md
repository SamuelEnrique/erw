# `eia_crude_reserves_annual`

One state's, area's or the nation's crude oil proved reserves at a year's end, or one of the changes that take one year's reserves to the next.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y); reserves are as of the year's end. |
| Span | 1977-01-01T00:00:00Z to 2021-01-01T00:00:00Z (P1Y) |
| Rows | 13,931 in the staged file; 13,931 in coverage.csv; 13,931 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-21T22:16:51Z to 2026-10-21T22:16:51Z (each row's retrieved_at); header: Retrieved: 20261021T221651Z (UTC) by warehouse/connectors/eia_crude_reserves.py; 0 requests of 9 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), U.S. Crude Oil and Natural Gas Proved Reserves, crude oil (API v2), https://www.eia.gov/naturalgas/crudeoilreserves/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, U.S. Crude Oil and Natural Gas Proved Reserves"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_crude_reserves_annual.md |

## Cite

U.S. Energy Information Administration (EIA). U.S. Crude Oil and Natural Gas Proved Reserves, crude oil (API v2). Via the Energy Research Warehouse (ERW), table `eia_crude_reserves_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_crude_reserves:<process>:<area>; parts of states and the Lower 48 repeat states and the U.S.. Type: text. for example eia_crude_reserves:R01:NUS, eia_crude_reserves:R01:R1901F, eia_crude_reserves:R01:R44F; 416 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1977-01-01T00:00:00Z, latest 2021-01-01T00:00:00Z; 45 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1073000.0, highest 44191000.0; 1719 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state> for a state, US otherwise. Type: text. values: US, US-AK, US-AL, US-AR, US-CA, US-CO, US-FL, US-IL, US-IN, US-KS, US-KY, US-LA, US-MI, US-MS, US-MT, US-ND, US-NE, US-NM, US-OH, US-OK, US-PA, US-TX, US-UT, US-WV, US-WY (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series name. Type: text. for example Alabama Crude Oil Estimated Production from Reserves (Million Barrels), Alabama Crude Oil Proved Reserves (Million Barrels), Alabama Crude Oil Reserves Acquisitions (Million Barrels); 416 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:petroleum/crd/pres (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/petroleum/crd/pres/data/?api_key=REDACTED&frequency=annual&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=R01&facets%5Bprocess%5D%5B%5D=R02&facets%5Bprocess%5D%5B%5D=R03&facets%5Bprocess%5D%5B%5D=R04&facets%5Bprocess%5D%5B%5D=R05&facets%5Bprocess%5D%5B%5D=R06&facets%5Bprocess%5D%5B%5D=R07A&facets%5Bprocess%5D%5B%5D=R10&start=1977 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-21T22:16:51Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `acquisitions` | Proved reserves acquired (R06), thousand barrels | kbbl | 1,131 |
| `adjustments` | Adjustments to proved reserves (R02), thousand barrels | kbbl | 2,274 |
| `extensions_and_discoveries` | Extensions and discoveries of proved reserves (R07A), thousand barrels | kbbl | 299 |
| `production` | Estimated production from reserves in the year (R10), thousand barrels | kbbl | 2,274 |
| `proved_reserves` | Crude oil proved reserves at the year's end (R01), thousand barrels (EIA's million barrels times 1,000) | kbbl | 2,274 |
| `revision_decreases` | Revision decreases of proved reserves (R04), thousand barrels | kbbl | 2,274 |
| `revision_increases` | Revision increases of proved reserves (R03), thousand barrels | kbbl | 2,274 |
| `sales` | Proved reserves sold (R05), thousand barrels | kbbl | 1,131 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_crude_reserves_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
