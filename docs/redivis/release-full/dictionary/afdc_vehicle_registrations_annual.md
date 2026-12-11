# `afdc_vehicle_registrations_annual`

One state's (or the United States') count of light-duty vehicles registered of one fuel type in one year, 2016 to 2025, from AFDC's Vehicle Registration Counts by State.

| | |
|---|---|
| Shape | series (afdc family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; the count is the vehicles registered through the year's end; freq P1Y. |
| Span | 2016-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 6,240 in the staged file; 6,240 in coverage.csv; 6,240 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T19:49:21Z to 2026-10-23T19:49:33Z (each row's retrieved_at); header: Retrieved: 20261023T195027Z (UTC) by warehouse/connectors/afdc_registrations.py |
| Revisions | Rewritten whole by each run (a snapshot); vintage is not filled (the pages send no Last-Modified). |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | U.S. Department of Energy (DOE) |
| Source | U.S. Department of Energy (DOE), Alternative Fuels Data Center (AFDC): Vehicle Registration Counts by State, https://afdc.energy.gov/vehicle-registration |
| License | public (DOE; cite "U.S. Department of Energy, Alternative Fuels Data Center, with data from Experian Information Solutions"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/afdc_vehicle_registrations_annual.md |

## Cite

U.S. Department of Energy (DOE). Alternative Fuels Data Center (AFDC): Vehicle Registration Counts by State. Via the Energy Research Warehouse (ERW), table `afdc_vehicle_registrations_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: afdc_reg:<state code>, or afdc_reg:US for the page's own United States row. Type: text. for example afdc_reg:AK, afdc_reg:AL, afdc_reg:AR; 52 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: integer. lowest 0, highest 243320500; 2266 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The page's column name (Electric (EV)), not a pricing node. Type: text. values: Biodiesel, Compressed Natural Gas (CNG), Diesel, Electric (EV), Ethanol/Flex (E85), Gasoline, Hybrid Electric (HEV), Hydrogen, Methanol, Plug-In Hybrid Electric (PHEV), Propane, Unknown Fuel (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: doe:afdc_vehicle_registrations (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://afdc.energy.gov/vehicle-registration?year=2016, https://afdc.energy.gov/vehicle-registration?year=2017, https://afdc.energy.gov/vehicle-registration?year=2018, https://afdc.energy.gov/vehicle-registration?year=2019, https://afdc.energy.gov/vehicle-registration?year=2020, https://afdc.energy.gov/vehicle-registration?year=2021, https://afdc.energy.gov/vehicle-registration?year=2022, https://afdc.energy.gov/vehicle-registration?year=2023, https://afdc.energy.gov/vehicle-registration?year=2024, https://afdc.energy.gov/vehicle-registration?year=2025 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T19:49:21Z, 2026-10-23T19:49:23Z, 2026-10-23T19:49:24Z, 2026-10-23T19:49:25Z, 2026-10-23T19:49:27Z, 2026-10-23T19:49:28Z, 2026-10-23T19:49:29Z, 2026-10-23T19:49:30Z, 2026-10-23T19:49:32Z, 2026-10-23T19:49:33Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: the pages send no Last-Modified. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `registrations_biodiesel` | Biodiesel vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_cng` | Compressed natural gas (CNG) vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_diesel` | Diesel vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_e85` | Ethanol flex-fuel (E85) vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_ev` | Battery electric (EV) light-duty vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_gasoline` | Gasoline vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_hev` | Hybrid electric (HEV) vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_hydrogen` | Hydrogen vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_methanol` | Methanol vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_phev` | Plug-in hybrid electric (PHEV) vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_propane` | Propane vehicles registered, count (rounded to the closest 100) | count | 520 |
| `registrations_unknown_fuel` | Vehicles of unknown fuel registered, count (rounded to the closest 100) | count | 520 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/afdc_vehicle_registrations_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
