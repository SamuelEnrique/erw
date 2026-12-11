# `usbr_hydropower_monthly`

One Reclamation hydropower plant's installed capacity, gross generation, plant auxiliary use or net generation in one month, from Reclamation's Monthly and Annual Performance Data workbook.

| | |
|---|---|
| Shape | series (usbr family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. Reclamation calls the facility data provisional. |
| Span | 2013-10-01T00:00:00Z to 2025-10-01T00:00:00Z (P1M) |
| Rows | 31,702 in the staged file; 31,702 in coverage.csv; 31,702 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T15:16:02Z to 2026-10-23T15:16:02Z (each row's retrieved_at); header: Retrieved: 20261023T162801Z (UTC) by warehouse/connectors/usbr_power.py; the workbook retrieved 2026-10-23T15:16:02Z, last modified 2025-11-12T17:25:40Z |
| Revisions | A snapshot of the workbook; each run writes the table again. vintage is the workbook's time (one value). |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | U.S. Bureau of Reclamation (USBR) |
| Source | U.S. Bureau of Reclamation (USBR), Active USBR Facilities, Operated and Maintained by Reclamation, Monthly and Annual Performance Data, https://www.usbr.gov/power/data/data.html |
| License | public (a work of the U.S. government; cite "U.S. Bureau of Reclamation, Power Resources Office"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/usbr_hydropower_monthly.md |

## Cite

U.S. Bureau of Reclamation (USBR). Active USBR Facilities, Operated and Maintained by Reclamation, Monthly and Annual Performance Data. Via the Energy Research Warehouse (ERW), table `usbr_hydropower_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: usbr_plant:<facility, snake case>. Type: text. for example usbr_plant:alcova, usbr_plant:anderson_ranch, usbr_plant:big_thompson; 55 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2013-10-01T00:00:00Z, latest 2025-10-01T00:00:00Z; 145 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -1141.0, highest 2812813.375; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: the workbook gives no state. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The facility as Reclamation names it, not a pricing node. Type: text. for example Alcova, Anderson Ranch, Big Thompson; 55 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: usbr:power_plant_data (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.usbr.gov/power/data/Plant_Data_11_2025.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T15:16:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: One value, the workbook's time. Type: utc time. values: 2025-11-12T17:25:40Z (read 2026-11-20). |
| `x_region` | Reclamation's region of the facility, as the workbook's annual sheet codes it, in Reclamation's own region key: MB Missouri Basin, CGB California-Great Basin, CPN Columbia-Pacific Northwest, LCB Lower Colorado Basin, UCB Upper Colorado Basin | none | Type: text. values: CGB, CPN, LCB, MB, UCB (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `auxiliary_use` | The electricity the plant used itself in the month (plant auxiliary use), MWh | MWh | 7,918 |
| `gross_generation` | The electricity the plant generated in the month, before its own use, MWh (Reclamation's kWh over 1,000) | MWh | 7,933 |
| `installed_capacity` | The plant's installed capacity in the month, MW (Reclamation's kW over 1,000) | MW | 7,933 |
| `net_generation` | Gross generation less auxiliary use in the month, MWh; below zero when the plant used more than it made | MWh | 7,918 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/usbr_hydropower_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
