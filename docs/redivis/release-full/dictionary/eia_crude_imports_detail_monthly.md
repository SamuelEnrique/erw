# `eia_crude_imports_detail_monthly`

One month's crude oil imports from one country of origin to one destination (refinery, state, PADD or the U.S.) of one grade, from EIA's company level imports (Form EIA-814).

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2009-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 183,393 in the staged file; 183,393 in coverage.csv; 183,393 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T06:54:47Z to 2026-10-22T06:54:47Z (each row's retrieved_at); header: Retrieved: 20261022T065447Z (UTC) by warehouse/connectors/eia_crude_imports_detail.py; 0 requests of 19 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | kbbl |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Company Level Imports, crude oil imports by country to destination (API v2, Form EIA-814), https://www.eia.gov/petroleum/imports/companylevel/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Company Level Imports"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_crude_imports_detail_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Company Level Imports, crude oil imports by country to destination (API v2, Form EIA-814). Via the Energy Research Warehouse (ERW), table `eia_crude_imports_detail_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_crude_imports:<originId>:<destinationId>:<gradeId>; destinations nest, so a sum takes one destination type. Type: text. for example eia_crude_imports:CTY_AE:PP_3:HSO, eia_crude_imports:CTY_AE:PP_3:LSO, eia_crude_imports:CTY_AE:PP_3:MED; more than 5000 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2009-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 211 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1.0, highest 101161.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The origin, destination (with its type) and grade in EIA's names. Type: text. for example Albania to CPI OPERATIONS LLC / PAULSBORO / NJ (Refinery), Heavy Sour, Albania to New Jersey (Port State), Heavy Sour, Albania to New Jersey (Refinery State), Heavy Sour; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:crude-oil-imports (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/crude-oil-imports/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=quantity&facets%5BoriginType%5D%5B%5D=CTY&start=2009-01&end=2010-12, https://api.eia.gov/v2/crude-oil-imports/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=quantity&facets%5BoriginType%5D%5B%5D=CTY&start=2011-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-22T06:54:47Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `imports` | Crude oil imported in the month along the origin, destination and grade, thousand barrels | kbbl | 183,393 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_crude_imports_detail_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
