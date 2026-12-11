# `frb_treasury_yields`

One US Treasury maturity's market yield at constant maturity for one business day.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the business day at 00:00:00Z; freq P1D. |
| Span | 2019-01-02T00:00:00Z to 2026-12-09T00:00:00Z (P1D) |
| Rows | 5,955 in the staged file; 5,955 in coverage.csv; 5,955 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-13T00:31:25Z to 2026-12-11T15:24:01Z (each row's retrieved_at); header: Retrieved: 20261211T152401Z (UTC) by warehouse/connectors/frb_treasury.py |
| Revisions | Rewritten whole by each run (the whole history from 2019 is read each run, so revisions are picked up); vintage is not filled. |
| Staged from | a copy rebuilt from the ERW archive, as of run 20261211T161326Z-github (2026-12-11T16:13:26Z) |
| Units | pct |
| Publishers | FRB |
| Source | Board of Governors of the Federal Reserve System, H.15 Selected Interest Rates: market yield on U.S. Treasury securities at constant maturity, the Data Download Program's package Treasury Constant Maturities (daily), https://www.federalreserve.gov/releases/h15/ |
| License | public. A work of the Board of Governors of the Federal Reserve System, a U.S. government agency. Cite: Board of Governors of the Federal Reserve System (US), H.15 Selected Interest Rates. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/frb_treasury_yields.md |

## Cite

Board of Governors of the Federal Reserve System. H.15 Selected Interest Rates: market yield on U.S. Treasury securities at constant maturity, the Data Download Program's package Treasury Constant Maturities (daily). Via the Energy Research Warehouse (ERW), table `frb_treasury_yields`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: frb:tcm_<maturity>, 2, 10 or 30 years. Type: text. values: frb:tcm_10y, frb:tcm_2y, frb:tcm_30y (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2019-01-02T00:00:00Z, latest 2026-11-12T00:00:00Z; 1967 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.09, highest 5.67; 535 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The Federal Reserve Board's series identifier (H15/H15/RIFLGFCY<years>_N.B), not a pricing node. Type: text. values: H15/H15/RIFLGFCY02_N.B, H15/H15/RIFLGFCY10_N.B, H15/H15/RIFLGFCY30_N.B (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: frb:h15_treasury_yields (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.federalreserve.gov/datadownload/Output.aspx?rel=H15&series=bf17364827e38702b42a58cf8eaa3f78&lastobs=&from=01/01/2019&to=12/31/2099&filetype=csv&label=include&layout=seriescolumn (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-13T00:31:25Z, 2026-10-14T15:40:16Z, 2026-10-15T15:51:26Z, 2026-10-19T16:31:24Z, 2026-10-19T20:56:30Z, 2026-10-21T15:17:42Z, 2026-10-22T15:09:12Z, 2026-10-23T15:06:55Z, 2026-10-24T15:14:30Z, 2026-10-27T15:00:44Z, 2026-10-28T15:08:28Z, 2026-10-29T14:56:24Z, 2026-10-30T15:07:43Z, 2026-11-05T23:51:25Z, 2026-11-12T22:16:42Z, 2026-11-15T15:33:48Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `yield` | Market yield on US Treasury securities at constant maturity, quoted on an investment basis, percent a year | pct | 5,955 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/frb_treasury_yields.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
