# `epa_rfs_rins_monthly`

One D code's RINs generated or renewable fuel batch volume in one production month of EPA's Renewable Fuel Standard data, July 2010 to September 2026.

| | |
|---|---|
| Shape | series (epa family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day (UTC), from EPA's RIN_YEAR and Production Month; freq P1M. |
| Span | 2010-07-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,632 in the staged file; 1,632 in coverage.csv; 1,632 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:42:34Z to 2026-10-23T18:42:34Z (each row's retrieved_at); header: Retrieved: 20261023T184631Z (UTC) by warehouse/connectors/epa_rfs_rins.py |
| Revisions | Rewritten whole by each run from the newest monthly file, which carries the whole history; EPA's corrections replace earlier figures. vintage is the file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | count; gal |
| Publishers | EPA |
| Source | U.S. Environmental Protection Agency (EPA), Public Data for the Renewable Fuel Standard: RIN generation and renewable fuel volume production (EMTS), https://www.epa.gov/fuels-registration-reporting-and-compliance-help/public-data-renewable-fuel-standard |
| License | public (EPA: the agency's information is in the public domain unless noted; cite "U.S. EPA, Renewable Fuel Standard, EMTS data"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epa_rfs_rins.md |

## Cite

U.S. Environmental Protection Agency (EPA). Public Data for the Renewable Fuel Standard: RIN generation and renewable fuel volume production (EMTS). Via the Energy Research Warehouse (ERW), table `epa_rfs_rins_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: epa_rfs:d<code> (d3 to d7). Type: text. values: epa_rfs:d3, epa_rfs:d4, epa_rfs:d5, epa_rfs:d6, epa_rfs:d7 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-07-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 195 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 472, highest 1365563204; 1391 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, gal (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The D code's name as EPA's fuel type file gives it, not a pricing node. Type: text. values: Advanced Biofuel, Biomass-Based Diesel, Cellulosic Biofuel, Cellulosic Diesel, Renewable Fuel (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epa:rfs_emts (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epa.gov/system/files/other-files/2026-10/rindata_sep2026.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T18:42:34Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified time. Type: utc time. values: 2026-10-14T21:35:00Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `batch_volume` | The renewable fuel's volume produced in the month, in gallons (EPA's BATCH_VOLUME) | gal | 816 |
| `rins_generated` | RINs generated in the month, a count (EPA's RIN_QUANTITY) | count | 816 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epa_rfs_rins_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
