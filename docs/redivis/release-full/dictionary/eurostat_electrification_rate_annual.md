# `eurostat_electrification_rate_annual`

One European country's (or the EU's) rate of electrification of one end-use item (final consumption, a sector or branch, or the energy sector's own use) in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 38,269 in the staged file; 38,269 in coverage.csv; 38,269 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T04:34:41Z to 2026-10-26T04:34:41Z (each row's retrieved_at); header: Retrieved: 20261026T043745Z (UTC) by warehouse/connectors/eurostat_electrification.py; the file retrieved 2026-10-26T04:34:41Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Rate of electrification by end-user (nrg_ind_re), https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_re/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ind_re. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_electrification_rate_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Rate of electrification by end-user (nrg_ind_re). Via the Energy Research Warehouse (ERW), table `eurostat_electrification_rate_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_electrification:<geo>:<NRG_BAL code>. Type: text. for example eurostat_electrification:AL:FC_E, eurostat_electrification:AL:FC_IND_CON_E, eurostat_electrification:AL:FC_IND_CPC_E; 1319 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2023-01-01T00:00:00Z; 34 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 100.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 38 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> electrification rate, <the item's name>, not a pricing node. Type: text. for example AL electrification rate, Energy sector - coke ovens - energy use, AL electrification rate, Energy sector - electricity and heat generation - energy use, AL electrification rate, Energy sector - energy use; 1319 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ind_re (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_re?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T04:34:41Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the end-use item (FC_E final consumption, FC_IND_E industry, NRG_E the energy sector and their parts) | none | Type: text. for example FC_E, FC_IND_CON_E, FC_IND_CPC_E; 43 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electrification_rate` | Electricity's share of the item's energy use, percent, as Eurostat gives it | pct | 38,269 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_electrification_rate_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
