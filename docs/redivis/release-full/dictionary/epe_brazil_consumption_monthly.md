# `epe_brazil_consumption_monthly`

One Brazilian state's electricity consumption or consumers in one market class (captive or free) and sector in one month, from EPE's Statistical Yearbook raw data.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; 2011-01 to 2025-12. |
| Span | 2011-01-01T00:00:00Z to 2025-12-01T00:00:00Z (P1M) |
| Rows | 105,032 in the staged file; 105,032 in coverage.csv; 105,032 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:53:13Z to 2026-10-24T11:53:13Z (each row's retrieved_at); header: Retrieved: 20261024T115620Z (UTC) by warehouse/connectors/epe_brazil_electricity.py; the workbook retrieved 2026-10-24T11:53:13Z; last modified 2026-06-03T16:54:55Z |
| Revisions | Rewritten whole as one snapshot by each run from EPE's workbook; vintage is the workbook's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | Empresa de Pesquisa Energetica (EPE) |
| Source | Empresa de Pesquisa Energetica (EPE), Statistical Yearbook of Electricity, raw data (Dados Brutos), https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-anuario-estatistico-de-energia-eletrica |
| License | CC BY 4.0 (the site's footer: all its content under Creative Commons Atribuicao 4.0 Internacional); attribution: Empresa de Pesquisa Energetica (EPE). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/epe_brazil_consumption_monthly.md |

## Cite

Empresa de Pesquisa Energetica (EPE). Statistical Yearbook of Electricity, raw data (Dados Brutos). Via the Energy Research Warehouse (ERW), table `epe_brazil_consumption_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: epe:br:<state>:<captive or free>:<sector>. Type: text. for example epe:br:ac:captive:comercial, epe:br:ac:captive:consumo_proprio, epe:br:ac:captive:iluminacao_publica; 354 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2011-01-01T00:00:00Z, latest 2025-12-01T00:00:00Z; 180 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -4093.602, highest 19782929.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: BR-<state>. Type: text. for example BR-AC, BR-AL, BR-AM; 27 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The state, class and sector as EPE names them in Portuguese, not a pricing node. Type: text. for example AC: Cativo: Comercial, AC: Cativo: Consumo Próprio, AC: Cativo: Iluminação Pública; 354 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: epe:anuario_dados_brutos (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.epe.gov.br/sites-pt/publicacoes-dados-abertos/dados-abertos/Documents/Dados%20brutos.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:53:13Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's Last-Modified (UTC). Type: utc time. values: 2026-06-03T16:54:55Z (read 2026-11-20). |
| `x_rows` | The number of EPE's rows summed into the value (over system, the sector's lower levels, voltage and band) | count | Unit: count. Type: integer. lowest 1, highest 57; 56 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumers` | Consumers in the month | count | 52,537 |
| `consumption` | Electricity consumption in the month | MWh | 52,495 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/epe_brazil_consumption_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
