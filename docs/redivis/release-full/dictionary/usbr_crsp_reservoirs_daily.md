# `usbr_crsp_reservoirs_daily`

One daily reading (pool elevation, storage, power release or total release) of one of the Colorado River Storage Project's power reservoirs above Lake Powell (Flaming Gorge, Blue Mesa, Morrow Point, Crystal), from Reclamation's Upper Colorado hydrodata.

| | |
|---|---|
| Shape | series (usbr family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the day at 00:00:00Z; freq P1D. Reclamation calls all data provisional and subject to revision. |
| Span | 1962-11-01T00:00:00Z to 2026-10-22T00:00:00Z (P1D) |
| Rows | 330,293 in the staged file; 330,293 in coverage.csv; 330,293 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T02:09:29Z to 2026-10-24T02:09:30Z (each row's retrieved_at); header: Retrieved: 20261024T021907Z (UTC) by warehouse/connectors/usbr_crsp_reservoirs.py; the files retrieved 917/49 2026-10-24T02:09:29Z; 917/17 2026-10-24T02:09:29Z; 917/39 2026-10-24T02:09:29Z; 917/42 2026-10-24T02:09:29Z; 913/49 2026-10-24T02:09:29Z; 913/17 2026-10-24T02:09:29Z; 913/39 2026-10-24T02:09:30Z; 913/42 2026-10-24T02:09:30Z; 914/49 2026-10-24T02:09:30Z; 914/17 2026-10-24T02:09:30Z; 914/39 2026-10-24T02:09:30Z; 914/42 2026-10-24T02:09:30Z; 915/49 2026-10-24T02:09:30Z; 915/17 2026-10-24T02:09:30Z; 915/39 2026-10-24T02:09:30Z; 915/42 2026-10-24T02:09:30Z |
| Revisions | A later run merges by (entity, variable, ts_utc), a revised value replacing the old one; a day Reclamation later blanks writes no row, so the earlier value stays. vintage is each file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | acre-ft; ft; ft3/s |
| Publishers | U.S. Bureau of Reclamation (USBR) |
| Source | U.S. Bureau of Reclamation (USBR), Upper Colorado region's reservoir data (hydrodata): Flaming Gorge, Blue Mesa, Morrow Point and Crystal, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/site_map.html |
| License | public (U.S. Bureau of Reclamation, a work of the U.S. government; the Department of the Interior's notice). Cite: U.S. Bureau of Reclamation, reservoir data, provisional. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usbr_crsp_reservoirs_daily.md |

## Cite

U.S. Bureau of Reclamation (USBR). Upper Colorado region's reservoir data (hydrodata): Flaming Gorge, Blue Mesa, Morrow Point and Crystal. Via the Energy Research Warehouse (ERW), table `usbr_crsp_reservoirs_daily`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: usbr_hydrodata:<Reclamation's site number> (917 Flaming Gorge, 913 Blue Mesa, 914 Morrow Point, 915 Crystal). Type: text. values: usbr_hydrodata:913, usbr_hydrodata:914, usbr_hydrodata:915, usbr_hydrodata:917 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1962-11-01T00:00:00Z, latest 2026-10-22T00:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -119.60493, highest 3913631.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: acre-ft, ft, ft3/s (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-UT (Flaming Gorge) or US-CO. Type: text. values: US-CO, US-UT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The reservoir's name, not a pricing node. Type: text. values: Blue Mesa Reservoir, Crystal Reservoir, Flaming Gorge Reservoir, Morrow Point Reservoir (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usbr:hydrodata_crsp_reservoirs (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.usbr.gov/uc/water/hydrodata/reservoir_data/913/csv/17.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/913/csv/39.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/913/csv/42.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/913/csv/49.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/914/csv/17.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/914/csv/39.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/914/csv/42.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/914/csv/49.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/915/csv/17.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/915/csv/39.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/915/csv/42.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/915/csv/49.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/917/csv/17.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/917/csv/39.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/917/csv/42.csv, https://www.usbr.gov/uc/water/hydrodata/reservoir_data/917/csv/49.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T02:09:29Z, 2026-10-24T02:09:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Each data file's Last-Modified time. Type: utc time. values: 2026-10-23T22:06:25Z, 2026-10-23T22:06:27Z, 2026-10-23T22:06:29Z, 2026-10-23T22:06:32Z, 2026-10-23T22:09:44Z, 2026-10-23T22:09:45Z, 2026-10-23T22:09:48Z, 2026-10-23T22:09:51Z, 2026-10-23T22:09:58Z, 2026-10-23T22:10:00Z, 2026-10-23T22:10:01Z, 2026-10-23T22:10:04Z, 2026-10-23T22:11:23Z, 2026-10-23T22:11:24Z, 2026-10-23T22:11:26Z, 2026-10-23T22:11:29Z (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `pool_elevation` | The reservoir's water surface elevation, ft (feet above mean sea level) | ft | 81,571 |
| `power_release` | Water released through the power plant's turbines, ft3/s (cubic feet per second) | ft3/s | 82,624 |
| `storage` | The water held in the reservoir, acre-ft | acre-ft | 83,052 |
| `total_release` | All water released from the dam, ft3/s (cubic feet per second) | ft3/s | 83,046 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usbr_crsp_reservoirs_daily.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
