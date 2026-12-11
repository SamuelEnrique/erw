# `cer_electricity_trade`

Canada's electricity exports to or imports from the United States in one month, or one province's exports to one U.S. state in one year, from the Canada Energy Regulator's Electricity Trade Summary.

| | |
|---|---|
| Shape | series (cer family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's or the year's first day at 00:00:00Z (freq P1M for Canada's rows, P1Y for a province's rows). |
| Span | 2010-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M;P1Y) |
| Rows | 1,136 in the staged file; 1,136 in coverage.csv; 1,136 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T05:02:35Z to 2026-10-23T05:02:35Z (each row's retrieved_at); header: Retrieved: 20261023T050405Z (UTC) by warehouse/connectors/cer_electricity_trade.py (the workbook retrieved 2026-10-23T05:02:35Z) |
| Revisions | A snapshot; each run replaces the table whole. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Canada Energy Regulator (CER) |
| Source | Canada Energy Regulator (CER), Electricity Trade Summary, https://www.cer-rec.gc.ca/en/data-analysis/energy-commodities/electricity/statistics/electricity-trade-summary/ |
| License | the CER's terms allow non-commercial reproduction with the title and author, stating that it is a copy not produced in affiliation with or with the endorsement of the CER; commercial redistribution needs the CER's written permission. This table is a copy of the version available at the CER website and has not been produced in affiliation with, or with the endorsement of, the CER. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cer_electricity_trade.md |

## Cite

Canada Energy Regulator (CER). Electricity Trade Summary. Via the Energy Research Warehouse (ERW), table `cer_electricity_trade`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cer_trade:CA (Canada with the U.S., monthly) or cer_trade:<province>:<U.S. state> (yearly). Type: text. for example cer_trade:AB:AR, cer_trade:AB:AZ, cer_trade:AB:CA; 93 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2010-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 199 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 12643262.0; 1086 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1M on Canada's rows, P1Y on a province's rows. Type: text. values: P1M, P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA on Canada's rows, CA-<province> on a province's rows. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NU, CA-ON, CA-QC, CA-SK (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The flow in words (Alberta to Arizona), not a pricing node. Type: text. for example Alberta to Arizona, Alberta to Arkansas, Alberta to California; 94 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cer:electricity_trade_summary (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.cer-rec.gc.ca/en/data-analysis/energy-commodities/electricity/statistics/electricity-trade-summary/electricity-trades-summary-resume-echanges-commerciaux-electricite.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T05:02:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Electricity exported from Canada (or the province) to the United States (or the state) in the period, MWh | MWh | 937 |
| `imports` | Electricity imported into Canada from the United States in the month, MWh (Canada's rows only) | MWh | 199 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cer_electricity_trade.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
