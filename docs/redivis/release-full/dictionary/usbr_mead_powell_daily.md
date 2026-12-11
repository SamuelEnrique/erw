# `usbr_mead_powell_daily`

One daily reading (pool elevation, storage, total release or inflow) of Lake Powell (Glen Canyon Dam) or Lake Mead (Hoover Dam), from Reclamation's Upper Colorado hydrodata.

| | |
|---|---|
| Shape | series (usbr family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day at 00:00:00Z; freq P1D. A day not yet ended when its file was fetched is left out. Reclamation calls all data provisional and subject to revision. |
| Span | 1934-04-01T00:00:00Z to 2026-10-22T00:00:00Z (P1D) |
| Rows | 192,508 in the staged file; 192,508 in coverage.csv; 192,508 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:35:11Z to 2026-10-24T01:35:12Z (each row's retrieved_at); header: Retrieved: 20261024T021814Z (UTC) by warehouse/connectors/usbr_colorado_reservoirs.py; the files retrieved 919/49 2026-10-24T01:35:11Z; 919/17 2026-10-24T01:35:11Z; 919/42 2026-10-24T01:35:12Z; 919/29 2026-10-24T01:35:12Z; 921/49 2026-10-24T01:35:12Z; 921/17 2026-10-24T01:35:12Z; 921/42 2026-10-24T01:35:12Z |
| Revisions | A later run merges by (entity, variable, ts_utc), a revised value replacing the old one; a day Reclamation later blanks writes no row, so the earlier value stays. vintage is each file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | acre-ft; ft; ft3/s |
| Publishers | U.S. Bureau of Reclamation (USBR) |
| Source | U.S. Bureau of Reclamation (USBR), Upper Colorado region's reservoir data (hydrodata): Lake Powell and Lake Mead, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/919/dashboard.html |
| License | public (U.S. Bureau of Reclamation, a work of the U.S. government; the Department of the Interior's notice). Cite: U.S. Bureau of Reclamation, reservoir data, provisional. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usbr_mead_powell_daily.md |

## Cite

U.S. Bureau of Reclamation (USBR). Upper Colorado region's reservoir data (hydrodata): Lake Powell and Lake Mead. Via the Energy Research Warehouse (ERW), table `usbr_mead_powell_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: usbr_hydrodata:<Reclamation's site number> (919 Lake Powell, 921 Lake Mead). Type: text. values: usbr_hydrodata:919, usbr_hydrodata:921 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1934-04-01T00:00:00Z, latest 2026-10-22T00:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 29904000.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: acre-ft, ft, ft3/s (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US-AZ. Type: text. values: US-AZ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The lake and its dam, not a pricing node. Type: text. values: Lake Mead (Hoover Dam), Lake Powell (Glen Canyon Dam) (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usbr:hydrodata_reservoirs (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.usbr.gov/uc/water/hydrodata/reservoir_data/919/csv/17.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/919/csv/29.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/919/csv/42.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/919/csv/49.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/921/csv/17.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/921/csv/42.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/921/csv/49.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:35:11Z, 2026-10-24T01:35:12Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Each data file's Last-Modified time. Type: utc time. values: 2026-10-23T22:06:34Z, 2026-10-23T22:08:17Z, 2026-10-23T22:10:06Z, 2026-10-23T22:11:30Z, 2026-10-23T22:37:52Z, 2026-10-23T22:37:54Z, 2026-10-23T22:37:57Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `inflow` | Water flowing into the lake, ft3/s (cubic feet per second; Lake Powell only) | ft3/s | 23,237 |
| `pool_elevation` | The lake's water surface elevation, ft (feet above mean sea level) | ft | 56,446 |
| `storage` | The water held in the lake, acre-ft | acre-ft | 55,783 |
| `total_release` | All water released from the dam, ft3/s (cubic feet per second) | ft3/s | 57,042 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usbr_mead_powell_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
