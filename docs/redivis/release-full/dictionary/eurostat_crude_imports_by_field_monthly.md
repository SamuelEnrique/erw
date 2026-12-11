# `eurostat_crude_imports_by_field_monthly`

The EU's crude oil imports of one stream (field of production), or of all streams together, in one month, one measure (volume, value, price, API gravity or sulphur).

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (freq P1M). |
| Span | 2016-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 51,718 in the staged file; 51,718 in coverage.csv; 51,718 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T11:31:26Z to 2026-10-24T11:31:26Z (each row's retrieved_at); header: Retrieved: 20261024T115307Z (UTC) by warehouse/connectors/eurostat_crude_by_field.py; the answer retrieved 2026-10-24T11:31:26Z; Eurostat's update 2026-10-23T23:00:00+0200 |
| Revisions | Merged by key (entity, variable, ts_utc): a revised month replaces the old figure on a later run, no earlier version is kept; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | USD; USD/bbl; degAPI; kbbl; pct |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Crude oil imports by field of production - monthly data (nrg_ti_coifpm), the EU, https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_coifpm/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_ti_coifpm. Eurostat bears no responsibility for this reshaping (the rows filtered to the EU and renamed, the zero prices and grades left out, the values unchanged but for the thousand USD written as USD). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_crude_imports_by_field_monthly.md |

## Cite

Eurostat (Statistical Office of the European Union). Crude oil imports by field of production - monthly data (nrg_ti_coifpm), the EU. Via the Energy Research Warehouse (ERW), table `eurostat_crude_imports_by_field_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_crude_field:EU:<Eurostat crude oil code>; TOTAL is every stream together. Type: text. for example eurostat_crude_field:EU:AE_RAK_CNDS, eurostat_crude_field:EU:AE_RKT_MSC, eurostat_crude_field:EU:AFR_OTH; 819 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 124 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 38679118314.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: USD, USD/bbl, degAPI, kbbl, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Empty on every row: the EU (Eurostat's EU_V, the member states of the month). Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The stream's name as Eurostat gives it, not a pricing node. Type: text. for example Abu Dhabi - Abu Al Bu Khoosh, Abu Dhabi - Al Bunduq, Abu Dhabi - Arzanah; 819 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_ti_coifpm_eu (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_coifpm?format=JSON&lang=EN&geo=EU_V&sinceTimePeriod=2016-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T11:31:26Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_crudeoil` | Eurostat's code of the crude oil stream (TOTAL every stream) | none | Type: text. for example AE_RAK_CNDS, AE_RKT_MSC, AFR_OTH; 819 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_indic_nrg` | Eurostat's indicator code of the measure: VOL_THS_BBL volume, VAL_THS_USD value, AVGPRC_USD_BBL price, API_DEG API gravity, SULPH_PC sulphur | none | Type: text. values: API_DEG, AVGPRC_USD_BBL, SULPH_PC, VAL_THS_USD, VOL_THS_BBL (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's status of the observation: b break in series | none | Type: text. values: b (read 2026-11-20). An empty cell: No flag on the observation. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `api_gravity` | API gravity of the stream, degrees API (kept as published, some above any crude oil's) | degAPI | 7,991 |
| `price` | Average price, USD a barrel (a price of 0 is not taken) | USD/bbl | 2,660 |
| `sulphur` | Sulphur content, percent by weight | pct | 8,013 |
| `value` | Value of the imports, USD (Eurostat's thousand USD times 1,000) | USD | 2,660 |
| `volume` | Volume imported, thousand barrels | kbbl | 30,394 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_crude_imports_by_field_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
