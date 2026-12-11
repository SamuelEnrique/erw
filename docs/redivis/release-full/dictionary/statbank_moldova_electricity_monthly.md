# `statbank_moldova_electricity_monthly`

One month's value of one electricity indicator of Moldova's stocks, inputs and consumption, from the National Bureau of Statistics' StatBank table ENE010100.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2015-01. |
| Span | 2015-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 980 in the staged file; 980 in coverage.csv; 980 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T08:30:00Z to 2026-10-24T08:30:00Z (each row's retrieved_at); header: Retrieved: 20261024T092313Z (UTC) by warehouse/connectors/statbank_moldova.py; the query answered 2026-10-24T08:30:00Z (an offline run reads that saved answer) |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | National Bureau of Statistics of the Republic of Moldova (StatBank) |
| Source | National Bureau of Statistics of the Republic of Moldova (StatBank), StatBank table ENE010100: Stocks, inputs and electricity consumption, monthly, https://statbank.statistica.md/PxWeb/pxweb/en/40%20Statistica%20economica/40%20Statistica%20economica__15%20ENE__serii%20lunare/ENE010100.px/ |
| License | public, CC BY 4.0 (the bureau's terms of use of data, https://statistica.gov.md/en/terms-of-use-of-data-national-bureau-of-statistics-139_4417.html, session 2362). Source: National Bureau of Statistics of the Republic of Moldova, StatBank table ENE010100; reshaped by the ERW (renamed, the values unchanged). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statbank_moldova_electricity_monthly.md |

## Cite

National Bureau of Statistics of the Republic of Moldova (StatBank). StatBank table ENE010100: Stocks, inputs and electricity consumption, monthly. Via the Energy Research Warehouse (ERW), table `statbank_moldova_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statbank_md:md on every row. Type: text. values: statbank_md:md (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 140 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 583245.2; 743 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: MD on every row. Type: text. values: MD (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The indicator as StatBank writes it, not a pricing node. Type: text. values: Acquired from other sources, Export, Gross inland consumption, Import, Production, Stock change, of which: consumed in the residential sector (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statbank_md:ENE010100 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://statbank.statistica.md/PxWeb/api/v1/en/40%20Statistica%20economica/15%20ENE/serii%20lunare/ENE010100.px (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T08:30:00Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_code` | StatBank's code of the indicator (1 to 7) | none | Type: integer. values: 1, 2, 3, 4, 5, 6, 7 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `acquired_from_other_sources` | Acquired from other sources | MWh | 140 |
| `exports` | Exports | MWh | 140 |
| `gross_inland_consumption` | Gross inland consumption | MWh | 140 |
| `imports` | Imports | MWh | 140 |
| `production` | Production (not called gross or net by the bureau) | MWh | 140 |
| `residential_consumption` | Of which consumed in the residential sector | MWh | 140 |
| `stock_change` | Stock change | MWh | 140 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statbank_moldova_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
