# `ntd_transit_energy_annual`

One transit agency's fuel or energy used by one mode and type of service in one report year, from the National Transit Database.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the report year's first day at 00:00:00Z; freq P1Y; 2022 to 2025. |
| Span | 2022-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 10,161 in the staged file; 10,161 in coverage.csv; 10,161 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T01:54:08Z to 2026-10-24T01:54:08Z (each row's retrieved_at); header: Retrieved: 20261024T023828Z (UTC) by warehouse/connectors/ntd_transit_energy.py; the file retrieved 2026-10-24T01:54:08Z |
| Revisions | Rewritten whole as one snapshot by each run from the FTA's CSV; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh; gal; t |
| Publishers | U.S. Department of Transportation, Federal Transit Administration (FTA) |
| Source | U.S. Department of Transportation, Federal Transit Administration (FTA), 2022 - 2025 NTD Annual Data - Fuel and Energy, https://data.transportation.gov/d/8ehq-7his |
| License | public (Public Domain U.S. Government, https://www.usa.gov/government-works; see license_verdicts.csv). Cite the Federal Transit Administration, National Transit Database. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ntd_transit_energy_annual.md |

## Cite

U.S. Department of Transportation, Federal Transit Administration (FTA). 2022 - 2025 NTD Annual Data - Fuel and Energy. Via the Energy Research Warehouse (ERW), table `ntd_transit_energy_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ntd_mode:<NTD ID>:<mode>:<type of service>. Type: text. for example ntd_mode:00001:DR:PT, ntd_mode:00001:DR:TX, ntd_mode:00001:FB:DO; 1425 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 28389998.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, gal, t (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state of the agency's headquarters>. Type: text. for example US-AK, US-AL, US-AR; 51 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The agency, mode and type of service as the FTA names them, not a pricing node. Type: text. for example Academy Lines, Inc., dba: Academy: Commuter Bus (DO), Academy Lines, Inc.: Commuter Bus (DO), Access Services: Demand Response (PT); 1751 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: fta:ntd_fuel_energy (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://data.transportation.gov/api/views/8ehq-7his/rows.csv?accessType=DOWNLOAD (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T01:54:08Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-10-14T15:08:39Z (read 2026-11-20). |
| `x_ntd_id` | The agency's NTD ID | none | Type: integer. lowest 1, highest 99425; 553 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: NTD ID. |
| `x_agency` | The agency's name in the report year (it can differ between years) | none | Type: text. for example Academy Lines, Inc., Academy Lines, Inc., dba: Academy, Access Services; 696 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Agency. |
| `x_city` | The agency's city | none | Type: text. for example Akron, Albany, Albuquerque; 425 distinct values (read 2026-11-20). An empty cell: The FTA gives no city (four agencies). The source's name: City. |
| `x_mode` | The FTA's mode code (MB, DR, CB, VP and others; the mode's name is in node) | none | Type: text. values: AR, CB, CC, CR, DR, FB, HR, IP, LR, MB, MG, PB, RB, SR, TB, TR, VP, YR (read 2026-11-20). An empty cell: never empty. The source's name: Mode. |
| `x_tos` | The type of service: DO directly operated, PT purchased transportation, TX taxi (the dataset's own description on data.transportation.gov names the Demand Response Taxi, DR/TX, mode and type of service combination), and TN, a code of the FTA's [...] | none | Type: text. values: DO, PT, TN, TX (read 2026-11-20). An empty cell: never empty. The source's name: TOS. |
| `x_uza` | The urbanized area | none | Type: text. for example Akron, OH, Albany, GA, Albany--Schenectady, NY; 302 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: UZA Name. |
| `x_mode_voms` | Vehicles operated in maximum service in the mode | count | Unit: count. Type: integer. lowest 0, highest 5489; 466 distinct values (read 2026-11-20). An empty cell: The FTA leaves it blank. The source's name: Mode VOMS. |
| `x_reporter_type` | The agency's reporter type: Full Reporter or Reduced Reporter | none | Type: text. values: Full Reporter, Reduced Reporter (read 2026-11-20). An empty cell: never empty. The source's name: Reporter Type. |
| `x_questionable` | yes where the FTA marks the figure Questionable | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not marked Questionable (no row is marked in this run). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `biodiesel` | Biodiesel used in the year | gal | 571 |
| `cng_gal_equivalent` | Compressed natural gas used, gallon equivalents as the FTA reports them | gal | 832 |
| `diesel` | Diesel used in the year | gal | 2,236 |
| `electric_battery` | Electric battery energy used (the FTA's kWh / 1,000) | MWh | 3,000 |
| `electric_propulsion` | Electric propulsion energy used (the FTA's kWh / 1,000) | MWh | 359 |
| `gasoline` | Gasoline used in the year | gal | 2,862 |
| `hydrogen` | Hydrogen used (the FTA's kg / 1,000) | t | 43 |
| `lpg_gal_equivalent` | Liquefied petroleum gas used, gallon equivalents as the FTA reports them | gal | 222 |
| `other_fuel` | Other fuel used in the year | gal | 36 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ntd_transit_energy_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
