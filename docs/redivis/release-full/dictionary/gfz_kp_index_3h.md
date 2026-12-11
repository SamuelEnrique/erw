# `gfz_kp_index_3h`

The planetary geomagnetic index Kp for one three-hour interval, from GFZ's file since 1932.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the three-hour interval's start (00, 03, ..., 21 UTC); freq PT3H. |
| Span | 1932-01-01T00:00:00Z to 2026-10-22T21:00:00Z (PT3H) |
| Rows | 277,032 in the staged file; 277,032 in coverage.csv; 277,032 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:17:02Z to 2026-10-23T23:17:02Z (each row's retrieved_at); header: Retrieved: 20261023T233741Z (UTC) by warehouse/connectors/gfz_kp_index.py; the file retrieved 2026-10-23T23:17:02Z |
| Revisions | Rewritten whole as one snapshot by each run from GFZ's file; vintage is the file's Last-Modified; x_status marks preliminary intervals. |
| Staged from | this machine's warehouse/output |
| Units | index |
| Publishers | GFZ Helmholtz Centre for Geosciences (Potsdam) |
| Source | GFZ Helmholtz Centre for Geosciences (Potsdam), Geomagnetic Kp index (Kp and ap since 1932), https://kp.gfz-potsdam.de/en/data |
| License | public (CC BY 4.0, as the file's header states it; cite Matzka, J., Stolle, C., Yamazaki, Y., Bronkalla, O. and Morschhauser, A., 2021, Space Weather, doi:10.1029/2020SW002641, and the data publication, GFZ Data Services, doi:10.5880/Kp.0001). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/gfz_kp_index_3h.md |

## Cite

GFZ Helmholtz Centre for Geosciences (Potsdam). Geomagnetic Kp index (Kp and ap since 1932). Via the Energy Research Warehouse (ERW), table `gfz_kp_index_3h`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: gfz:kp on every row. Type: text. values: gfz:kp (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1932-01-01T00:00:00Z, latest 2026-10-22T21:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 9.0; 28 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: index (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT3H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: a planetary index. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: planetary on every row, not a pricing node. Type: text. values: planetary (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: gfz:kp_ap_since_1932 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://kp.gfz-potsdam.de/fileadmin/files_for_gfz_cms/Kp_ap_since_1932.txt (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:17:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-10-22T23:52:43Z (read 2026-11-20). |
| `x_ap` | The interval's ap, GFZ's equivalent amplitude (unitless; times 2 nT, the disturbance at 50 degrees geomagnetic latitude) | index | Unit: index. Type: integer. lowest 0, highest 400; 28 distinct values (read 2026-11-20). An empty cell: never empty (an ap below 0 would be left empty). |
| `x_status` | definitive or preliminary, GFZ's status of the interval | none | Type: text. values: definitive, preliminary (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `kp` | The planetary geomagnetic index Kp in thirds (5- is 4.667, 5o 5.000, 5+ 5.333) | index | 277,032 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/gfz_kp_index_3h.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
