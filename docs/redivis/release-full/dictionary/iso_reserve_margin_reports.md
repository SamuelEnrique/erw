# `iso_reserve_margin_reports`

One reserve margin figure printed in a grid operator's own resource adequacy assessment for a season or a year.

| | |
|---|---|
| Shape | series (iso family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the period the assessment covers, at 00:00:00Z; freq is empty. |
| Span | 2026-06-01T00:00:00Z to 2026-06-01T00:00:00Z (n/a) |
| Rows | 5 in the staged file; 5 in coverage.csv; 5 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-11-12T16:51:54Z to 2026-11-12T16:51:54Z (each row's retrieved_at); header: Retrieved: 20261112T165529Z (UTC) by warehouse/connectors/reserve_margin_reports.py; each row's retrieved_at is when its document was read |
| Revisions | Rewritten from the registry files under warehouse/sources/reserve_margins/ by each run; no request is made. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; pct |
| Publishers | CAISO |
| Source | CAISO, CAISO, 2026 Summer Loads and Resources Assessment, May 2026, https://www.caiso.com/documents/2026-summer-loads-and-resources-assessment.pdf |
| License | public, row by row: a document is written here only where its publisher's terms allow it (warehouse/metadata/license_verdicts.csv). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/reserve_margin_reports.md |

## Cite

CAISO. CAISO, 2026 Summer Loads and Resources Assessment, May 2026. Via the Energy Research Warehouse (ERW), table `iso_reserve_margin_reports`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: reserve_report:<grid>:<document slug>. Type: text. values: reserve_report:caiso:caiso_2026_summer_loads_and_resources_assessment_may_2026 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-06-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. values: 17.5, 25.0, 2547.0, 30.8, 46844.0 (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: Not filled: the period is named in x_period. Type: empty. no cell holds a value (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US in every row. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The document's title, not a price node. Type: text. values: CAISO, 2026 Summer Loads and Resources Assessment, May 2026 (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:summer_loads_and_resources_assessment (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.caiso.com/documents/2026-summer-loads-and-resources-assessment.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-11-12T16:51:54Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_grid` | The grid the assessment covers | none | Type: text. values: CAISO (read 2026-11-20). An empty cell: never empty. |
| `x_body` | The body that wrote the assessment | none | Type: text. values: California Independent System Operator (CAISO) (read 2026-11-20). An empty cell: never empty. |
| `x_document` | The assessment's title and date | none | Type: text. values: CAISO, 2026 Summer Loads and Resources Assessment, May 2026 (read 2026-11-20). An empty cell: never empty. |
| `x_period` | The period the figure is for, in words (summer 2026) | none | Type: text. values: summer 2026 (read 2026-11-20). An empty cell: never empty. |
| `x_page` | The page of the document the figure is printed on | none | Type: integer. values: 15, 3 (read 2026-11-20). An empty cell: never empty. |
| `x_printed` | The words the document prints the figure in | none | Type: text. values: The 17.5 percent is the load-weighted average PRM across all LSE's., The CAISO's probabilistic assessment of "All Resource Adequacy (RA) eligible" resources shows a surplus of 2,547 MW for meeting a generally accepted "one day every 10 years loss-of-load expectation" ("1-in-10 or 0.1 LOLE") planning target., The California Energy Commission's 1-in-2 forecasted peak load for 2026 is 46,844 MW in September, hour ending 18., The model subsequently recalculates the PRM, resulting in a requirement of 25 percent to meet the reliability target., This results in an "achieved PRM" of 30.8 percent in the tightest hour based on the current portfolio. (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_surplus_mw` | The capacity above that reliability target, MW | MW | 1 |
| `peak_forecast_mw` | The peak demand the assessment plans for, MW | MW | 1 |
| `prm_achieved_pct` | The planning reserve margin the assessment's model achieves in its tightest hour, percent | pct | 1 |
| `prm_required_pct` | The reserve margin the assessment finds is needed to meet its reliability target, percent | pct | 1 |
| `ra_prm_load_weighted_pct` | The reserve margin the load-serving entities must carry for resource adequacy, load-weighted, percent | pct | 1 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/iso_reserve_margin_reports.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
