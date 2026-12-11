# `attention_index_weekly`

One sector and place's value of one Attention Index measure in one week, or one of the week's denominators (entity attention:corpus:all).

| | |
|---|---|
| Shape | series (erw_derived family; tier model_extracted) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Monday 00:00Z of the week; weeks run Monday to Sunday, UTC; freq P1W. |
| Span | 2024-12-30T00:00:00Z to 2026-11-30T00:00:00Z (P1W) |
| Rows | 1,785 in the staged file; 1,783 in coverage.csv; 1,785 in the Redivis draft |
| Checked | draft = file; file 1,785 rows against coverage 1,783 (coverage's run 2026-11-30T05:54:27Z, to 2026-11-23T00:00:00Z; the file's run 2026-11-06T20:52:23Z, to 2026-11-30T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-06T20:52:23Z to 2026-11-06T20:52:23Z (each row's retrieved_at); header: Retrieved: 20261106T205223Z (UTC) by warehouse/derived/attention_index.py |
| Revisions | Rewritten whole as one snapshot by each run of the index builder (a week only partly classified is a lower bound until its stories are classified). |
| Staged from | this machine's warehouse/output |
| Units | count; pct; ratio |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse (ERW), The Attention and Friction indices: coverage and opposition by week, sector and place, from the classified news stories (the ERW's own derivation), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md |
| License | public. Only links, metadata and the model's own fields; no outlet text. The internal table news_stories holds titles and summaries. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md |

## Cite

Energy Research Warehouse (ERW). The Attention and Friction indices: coverage and opposition by week, sector and place, from the classified news stories (the ERW's own derivation). Via the Energy Research Warehouse (ERW), table `attention_index_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: attention:<sector>:<geo>: sector one of datacenters, transmission, gas, nuclear, solar_wind, storage, oil_lng or energy (any energy sector); geo all, US or a state code; attention:corpus:all holds the week's denominators. Type: text. for example attention:corpus:all, attention:datacenters:US, attention:datacenters:US-AL; 185 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2024-12-30T00:00:00Z, latest 2026-11-09T00:00:00Z; 98 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1.0, highest 3146.0; 384 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, pct, ratio (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US or US-<state> for those places; empty for the place all and the corpus entity. Type: text. for example US, US-AK, US-AL; 47 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:attention (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-06T20:14:48Z, 2026-11-06T20:34:52Z, 2026-11-16T09:23:15Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `attention_index` | The cell's classified stories as a percent of the week's judged stories | pct | 463 |
| `stories` | The cell's classified stories | count | 463 |
| `stories_classified` | The week's stories classified by the model (corpus entity) | count | 99 |
| `stories_judged` | The week's judged stories: those classified plus those the news scorer gave significance 0, which count as not about energy (corpus entity) | count | 99 |
| `stories_unsent_zero` | The week's stories the news scorer gave significance 0, not sent to the classifier (corpus entity) | count | 99 |
| `stories_week` | Every story the news corpus holds in the week (corpus entity) | count | 99 |
| `tone_mean` | Mean tone of the cell's stories, from -1 (negative) to 1 (positive) | ratio | 463 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/attention_index_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
