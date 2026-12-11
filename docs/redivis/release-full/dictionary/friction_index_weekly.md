# `friction_index_weekly`

One sector and place's value of one Friction Index measure (opposition in the news) in one week.

| | |
|---|---|
| Shape | series (erw_derived family; tier model_extracted) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Monday 00:00Z of the week; weeks run Monday to Sunday, UTC; freq P1W. |
| Span | 2026-10-05T00:00:00Z to 2026-11-02T00:00:00Z (P1W) |
| Rows | 4,610 in the staged file; 4,610 in coverage.csv; 4,610 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-30T05:54:28Z to 2026-11-30T05:54:28Z (each row's retrieved_at); header: Retrieved: 20261130T055427Z (UTC) by warehouse/derived/attention_index.py |
| Revisions | Rewritten whole as one snapshot by each run of the index builder. |
| Staged from | this machine's warehouse/output |
| Units | count; pct |
| Publishers | the ERW's own work |
| Source | Energy Research Warehouse (ERW), The Attention and Friction indices: coverage and opposition by week, sector and place, from the classified news stories (the ERW's own derivation), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md |
| License | public. Only links, metadata and the model's own fields; no outlet text. The internal table news_stories holds titles and summaries. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md |

## Cite

Energy Research Warehouse (ERW). The Attention and Friction indices: coverage and opposition by week, sector and place, from the classified news stories (the ERW's own derivation). Via the Energy Research Warehouse (ERW), table `friction_index_weekly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: attention:<sector>:<geo>, the entities of attention_index_weekly. Type: text. for example attention:datacenters:US, attention:datacenters:US-AL, attention:datacenters:US-AR; 184 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-10-05T00:00:00Z, 2026-10-12T00:00:00Z, 2026-10-19T00:00:00Z, 2026-10-26T00:00:00Z, 2026-11-02T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 100.0; 108 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1W (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US or US-<state> for those places; empty for the place all. Type: text. for example US, US-AK, US-AL; 47 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:attention (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/attention.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-16T09:24:19Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `friction_index` | The cell's stories that report opposition, as a percent of the cell's stories | pct | 461 |
| `kind_lawsuit` | The cell's stories whose main kind of opposition is a lawsuit or court challenge | count | 461 |
| `kind_moratorium` | The cell's stories whose main kind of opposition is a moratorium or ban | count | 461 |
| `kind_other_opposition` | The cell's stories whose main kind of opposition is another kind | count | 461 |
| `kind_permit_denied` | The cell's stories whose main kind of opposition is a permit denied | count | 461 |
| `kind_political_opposition` | The cell's stories whose main kind of opposition is political opposition | count | 461 |
| `kind_protest` | The cell's stories whose main kind of opposition is a protest | count | 461 |
| `kind_rate_case` | The cell's stories whose main kind of opposition is a rate-case fight | count | 461 |
| `opposition_events` | Distinct news events behind the cell's opposition stories (a news cluster of the scorer counted once; a story clustered with none counts as its own) | count | 461 |
| `opposition_stories` | The cell's stories that report opposition (a moratorium or ban, a lawsuit, a protest, a permit denied, a rate-case fight, political or other opposition) | count | 461 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/friction_index_weekly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
