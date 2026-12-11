# `asub_aland_electricity_annual`

One year's electricity supply to Aland from one origin (imports from Sweden or Finland; oil, wind, bioenergy or solar production), or the total, from ASUB's table MI009.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 1994 to 2025. |
| Span | 1994-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 190 in the staged file; 190 in coverage.csv; 190 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T08:54:42Z to 2026-10-25T08:54:42Z (each row's retrieved_at); header: Retrieved: 20261025T085607Z (UTC) by warehouse/connectors/asub_aland_electricity.py; the answer retrieved 2026-10-25T08:54:42Z |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics and Research Aland (ASUB) |
| Source | Statistics and Research Aland (ASUB), Table MI009: Anskaffning och produktion av el (electricity supply and production by origin), https://pxweb.asub.ax/PXWeb/api/v1/sv/Statistik/MI/MI009.px |
| License | CC BY 4.0 (ASUB's terms of use, https://www.asub.ax/sv/om-asub/om-asubax/anvandarvillkor); credit: Statistics and Research Aland (ASUB). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/asub_aland_electricity_annual.md |

## Cite

Statistics and Research Aland (ASUB). Table MI009: Anskaffning och produktion av el (electricity supply and production by origin). Via the Energy Research Warehouse (ERW), table `asub_aland_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: asub:ax:<origin>. Type: text. values: asub:ax:bioenergy, asub:ax:import_finland, asub:ax:import_sweden, asub:ax:oil, asub:ax:solar, asub:ax:total, asub:ax:wind (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1994-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 32 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 351500.0; 158 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: AX on every row. Type: text. values: AX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The origin as ASUB names it in Swedish, not a pricing node. Type: text. values: Bioenergi, Import Finland, Import Sverige, Olja, Solkraft, Totalt, Vindkraft (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: asub_ax:MI009 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://pxweb.asub.ax/PXWeb/api/v1/sv/Statistik/MI/MI009.px (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T08:54:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `generation` | Electricity produced on Aland from the origin in the year (physical production) | MWh | 94 |
| `imports` | Electricity imported from Sweden or Finland in the year | MWh | 64 |
| `supply` | Aland's total electricity supply in the year | MWh | 32 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/asub_aland_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
