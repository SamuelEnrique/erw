# `frb_utility_output_monthly`

One month's seasonally adjusted industrial production index or capacity utilization of one G.17 series (electric and gas utilities and their parts, with total industry and energy for comparison), from the Federal Reserve's G.17 release.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. |
| Span | 1919-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 15,365 in the staged file; 15,365 in coverage.csv; 15,365 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T05:15:17Z to 2026-10-23T05:15:17Z (each row's retrieved_at); header: Retrieved: 20261023T053453Z (UTC) by warehouse/connectors/frb_utility_output.py |
| Revisions | Rewritten whole as one snapshot by each run: each release revises earlier months, and the table is the release read; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | index; pct |
| Publishers | FRB |
| Source | Board of Governors of the Federal Reserve System, G.17 Industrial Production and Capacity Utilization, https://www.federalreserve.gov/releases/g17/ |
| License | public (the Board: "Unless otherwise indicated, information on Board's website is in the public domain and may be copied and distributed without permission. Please cite to the Board as the source of the information."). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/frb_utility_output_monthly.md |

## Cite

Board of Governors of the Federal Reserve System. G.17 Industrial Production and Capacity Utilization. Via the Energy Research Warehouse (ERW), table `frb_utility_output_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: frb_g17:<G.17 series code>. Type: text. values: frb_g17:B50001, frb_g17:B50089, frb_g17:G2211, frb_g17:G22111, frb_g17:G221111A4T8, frb_g17:G22112, frb_g17:G2211A2, frb_g17:G2212, frb_g17:N221111, frb_g17:N221112, frb_g17:N221113, frb_g17:N221114T8, frb_g17:N22112C, frb_g17:N22112M, frb_g17:N22112R, frb_g17:N2212C, frb_g17:N2212M, frb_g17:N2212R, frb_g17:N2212T (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1919-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 1293 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 3.3284, highest 271.2812; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: index, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US on every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The series' title with its NAICS code, not a pricing node. Type: text. values: Commercial and other electricity sales NAICS=22112pt., Commercial and other gas sales NAICS=2212pt., Electric and gas utilities NAICS=2211,2, Electric power generation NAICS=22111, Electric power generation, transmission, and distribution NAICS=2211, Electric power transmission, control, and distribution NAICS=22112, Energy, total, Fossil Fuel electric power generation NAICS=221112, Gas transmission NAICS=2212pt., Hydroelectric power generation NAICS=221111, Hydroelectric, renewables, and other NAICS=221111,4-8, Industrial electricity sales NAICS=22112pt., Industrial gas sales NAICS=2212pt., Natural gas distribution NAICS=2212, Nuclear electric power generation NAICS=221113, Renewables and other electric power generation NAICS=221114-8, Residential electricity sales NAICS=22112pt., Residential gas sales NAICS=2212pt., Total index (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: frb:g17 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.federalreserve.gov/releases/g17/ipdisk/ip_sa.txt, https://www.federalreserve.gov/releases/g17/ipdisk/utl_sa.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T05:15:17Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `production` | Industrial production index, seasonally adjusted, 2017 = 100 (never summed) | index | 12,497 |
| `utilization` | Capacity utilization, seasonally adjusted, percent of capacity | pct | 2,868 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/frb_utility_output_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
