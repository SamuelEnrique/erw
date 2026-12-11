# `eurostat_supply_diversity_annual`

One EU country's diversity index of energy supply in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 1992-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 891 in the staged file; 891 in coverage.csv; 891 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T07:04:02Z to 2026-10-26T07:04:02Z (each row's retrieved_at); header: Retrieved: 20261026T070515Z (UTC) by warehouse/connectors/eurostat_supply_diversity.py; the file retrieved 2026-10-26T07:04:02Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | index |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Diversity index of energy supply (nrg_ind_di), https://ec.europa.eu/eurostat/databrowser/view/nrg_ind_di/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ind_di. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_supply_diversity_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Diversity index of energy supply (nrg_ind_di). Via the Energy Research Warehouse (ERW), table `eurostat_supply_diversity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_supply_diversity:<geo>. Type: text. for example eurostat_supply_diversity:AT, eurostat_supply_diversity:BE, eurostat_supply_diversity:BG; 27 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1992-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 33 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.1166, highest 0.5504; 715 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: index (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2. Type: text. for example AT, BE, BG; 27 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> diversity index of energy supply, not a pricing node. Type: text. for example AT diversity index of energy supply, BE diversity index of energy supply, BG diversity index of energy supply; 27 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ind_di (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_ind_di?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T07:04:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country | none | Type: text. for example AT, BE, BG; 27 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `supply_diversity_index` | Eurostat's diversity index of energy supply (INX): built on the Herfindahl-Hirschman index principle from the energy balance's supply of every fuel (primary production, recovered and recycled products, imports, stock draw), rounded to 4 places; between 0 and 1, a lower value meaning a more varied fuel mix (Eurostat's metadata nrg_ind_di_esmsip2, ec.europa.eu/eurostat/cache/metadata/en/nrg_ind_di_esmsip2.htm, read 2026-11-26; the page's text refers to "the calculation above" but holds no formula, so none is copied here) | index | 891 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_supply_diversity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
