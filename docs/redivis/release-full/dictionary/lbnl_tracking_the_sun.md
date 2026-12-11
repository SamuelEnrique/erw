# `lbnl_tracking_the_sun`

One state's customer segment's installed distributed solar systems in one year of installation, one measure, summarised from Berkeley Lab's Tracking the Sun 2024 public data file (one record a system).

| | |
|---|---|
| Shape | series (lbnl family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 1 January of the year of installation (a year, not an instant); freq P1Y. The edition holds systems installed to 2023; 2024 is a partial year. |
| Span | 1983-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 8,762 in the staged file; 8,762 in coverage.csv; 8,762 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T18:22:00Z to 2026-10-23T18:50:50Z (each row's retrieved_at); header: Retrieved: 20261023T185321Z (UTC) by warehouse/connectors/lbnl_tracking_the_sun.py; the latest file retrieved 2026-10-23T18:50:50Z |
| Revisions | Rewritten whole by each run; vintage is the Last-Modified time of the state's file in the data lake (28 February 2025). |
| Staged from | this machine's warehouse/output |
| Units | MW; USD/kW; count |
| Publishers | Berkeley Lab, Tracking the Sun on OEDI |
| Source | Lawrence Berkeley National Laboratory (Berkeley Lab), Tracking the Sun: installed distributed solar systems, public data file, https://data.openei.org/submissions/3 |
| License | CC BY 4.0, as the OEDI submission states; cite Berkeley Lab, Tracking the Sun. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/lbnl_tracking_the_sun.md |

## Cite

Lawrence Berkeley National Laboratory (Berkeley Lab). Tracking the Sun: installed distributed solar systems, public data file. Via the Energy Research Warehouse (ERW), table `lbnl_tracking_the_sun`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: tts:<state>_<segment>, lowercase. Type: text. for example tts:ar_com, tts:ar_gov, tts:ar_non_profit; 135 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1983-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 41 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 280412.0; 3811 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, USD/kW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>. Type: text. for example US-AR, US-AZ, US-CA; 27 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The customer segment as the file writes it (RES, COM, NON-RES, GOV, NON-PROFIT, SCHOOL, or unknown for the file's -1), not a pricing node. Type: text. values: COM, GOV, NON-PROFIT, NON-RES, RES, SCHOOL, unknown (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: lbnl:tracking_the_sun (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oedi-data-lake.s3.amazonaws.com/tracking-the-sun/2024/state=AR/part-00006-975d0624-ef42-4442-a6b6-46e6cbd8f20b.c000.snappy.parquet, https://oedi-data-lake.s3.amazonaws.com/tracking-the-sun/2024/state=AZ/part-00000-975d0624-ef42-4442-a6b6-46e6cbd8f20b.c000.snappy.parquet, https://oedi-data-lake.s3.amazonaws.com/tracking-the-sun/2024/state=CA/part-00002-975d0624-ef42-4442-a6b6-46e6cbd8f20b.c000.snappy.parquet; 27 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-23T18:22:00Z, latest 2026-10-23T18:50:50Z; 27 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The state's file's Last-Modified time, UTC. Type: utc time. values: 2025-02-28T17:44:25Z, 2025-02-28T17:44:26Z, 2025-02-28T17:44:29Z, 2025-02-28T17:44:30Z, 2025-02-28T17:44:32Z, 2025-02-28T17:44:33Z, 2025-02-28T17:44:34Z, 2025-02-28T17:44:36Z, 2025-02-28T17:44:38Z, 2025-02-28T17:44:41Z (read 2026-11-20). |
| `x_segment` | The customer segment as the file writes it: RES residential, COM commercial, NON-RES non-residential, GOV government, NON-PROFIT, SCHOOL, or unknown for the file's -1 | none | Type: text. values: COM, GOV, NON-PROFIT, NON-RES, RES, SCHOOL, unknown (read 2026-11-20). An empty cell: never empty. The source's name: customer_segment. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity_dc` | The sum of the systems' DC size, in MW DC (the file's kW over 1,000) | MW | 1,872 |
| `price_median` | The median of total installed price over DC size, priced systems only, unscreened, USD per kW (not Berkeley Lab's reported figure) | USD/kW | 1,217 |
| `systems` | The number of systems installed in the year (systems with an installation year) | count | 1,891 |
| `systems_battery` | The systems with a battery (battery_rated_capacity_kwh above zero) | count | 1,891 |
| `systems_priced` | The systems whose installed price and DC size are both above zero | count | 1,891 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/lbnl_tracking_the_sun.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
