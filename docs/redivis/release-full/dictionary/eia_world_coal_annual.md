# `eia_world_coal_annual`

One country's or region's yearly coal figure (production, consumption, trade or reserves) for one coal product, from EIA's International Energy Statistics bulk file.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year at 00:00:00Z (freq P1Y). |
| Span | 1980-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 317,307 in the staged file; 317,307 in coverage.csv; 317,307 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T07:54:07Z to 2026-10-23T07:54:07Z (each row's retrieved_at); header: Retrieved: 20261023T110208Z (UTC) by warehouse/connectors/eia_intl_bulk.py; the file retrieved 2026-10-23T07:54:07Z, last modified 2026-10-19T19:55:35Z |
| Revisions | Rewritten whole by each run (write_snapshot); vintage is the bulk file's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | short_ton |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), International Energy Statistics (bulk download), https://www.eia.gov/international/data/world |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, International Energy Statistics"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_world_coal_energy.md |

## Cite

U.S. Energy Information Administration (EIA). International Energy Statistics (bulk download). Via the Energy Research Warehouse (ERW), table `eia_world_coal_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_intl:<EIA country or region code>:<EIA product id>; coal (7) holds its kinds. Type: text. for example eia_intl:ABW:11, eia_intl:ABW:119, eia_intl:ABW:12; 1854 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1980-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 45 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 1285176615140.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: short_ton (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no ISO code is guessed from EIA's area codes. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>, <product> in EIA's names. Type: text. for example Afghanistan, Anthracite, Afghanistan, Bituminous, Afghanistan, Coal; 1798 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:international_bulk (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.eia.gov/opendata/bulk/INTL.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T07:54:07Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The bulk file's last-modified time from EIA's server. Type: utc time. values: 2026-10-19T19:55:35Z (read 2026-11-20). |
| `x_area` | The kind of area: country, former (a country that no longer exists), part (EIA's offshore and trade-zone parts) or region (the world, continents, groups); a sum over countries takes country and former only | none | Type: text. values: country, former, part, region (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption` | Coal consumption, short tons | short_ton | 78,319 |
| `exports` | Coal exports, short tons | short_ton | 78,319 |
| `imports` | Coal imports, short tons | short_ton | 78,319 |
| `production` | Coal production, short tons (EIA's thousand short tons times 1,000) | short_ton | 78,319 |
| `reserves` | Coal reserves, short tons (EIA's million short tons times 1,000,000; product 7 only) | short_ton | 4,031 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_world_coal_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
