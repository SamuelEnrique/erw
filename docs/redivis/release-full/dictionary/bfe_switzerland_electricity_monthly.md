# `bfe_switzerland_electricity_monthly`

One month's value of one item of Switzerland's electricity balance, from the Swiss Federal Office of Energy's monthly values.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2000-01. |
| Span | 2000-01-01T00:00:00Z to 2026-08-01T00:00:00Z (P1M) |
| Rows | 4,000 in the staged file; 4,000 in coverage.csv; 4,000 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:53:13Z to 2026-10-24T07:53:13Z (each row's retrieved_at); header: Retrieved: 20261024T075439Z (UTC) by warehouse/connectors/bfe_switzerland_electricity.py; the file retrieved 2026-10-24T07:53:13Z; last modified 2026-10-07T07:18:58Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved file; vintage is the file's Last-Modified; provisional months carry x_final 0. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Swiss Federal Office of Energy (SFOE) |
| Source | Swiss Federal Office of Energy (SFOE), ENSTAT: Electricity balance of Switzerland, monthly values (CSV), https://opendata.swiss/en/dataset/enstat-elektrizitatsbilanz-der-schweiz-monatswerte-csv |
| License | public (opendata.swiss, Open use. Must provide the source, https://opendata.swiss/en/terms-of-use). Source: Swiss Federal Office of Energy. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/bfe_switzerland_electricity_monthly.md |

## Cite

Swiss Federal Office of Energy (SFOE). ENSTAT: Electricity balance of Switzerland, monthly values (CSV). Via the Energy Research Warehouse (ERW), table `bfe_switzerland_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: bfe:ch on every row. Type: text. values: bfe:ch (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2000-01-01T00:00:00Z, latest 2026-08-01T00:00:00Z; 320 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 7000.0, highest 9323000.0; 2619 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CH on every row. Type: text. values: CH (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SFOE's column name in German, not a pricing node. Type: text. values: Ausfuhr_GWh, Einfuhr_GWh, Endverbrauch_GWh, Erzeugung_Kernkraftwerk_GWh, Erzeugung_Laufwerk_GWh, Erzeugung_Photovoltaik_GWh, Erzeugung_Speicherwerk_GWh, Erzeugung_Thermische_GWh, Erzeugung_Windkraft_GWh, Erzeugung_andere_GWh, Erzeugung_netto_GWh, Landeserzeugung_GWh, Landesverbrauch_GWh, Verbrauch_Speicherpumpen_GWh, Verluste_GWh (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: bfe:ogd35 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.bfe-ogd.ch/ogd35/ogd35_schweizerische_elektrizitaetsbilanz_monatswerte.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:53:13Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-10-07T07:18:58Z (read 2026-11-20). |
| `x_final` | SFOE's Definitiv: 1 for a final month, 0 for a provisional one | none | Type: integer. values: 0, 1 (read 2026-11-20). An empty cell: never empty. The source's name: Definitiv. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Exports (Ausfuhr) | MWh | 320 |
| `final_consumption` | Final consumption (Endverbrauch) | MWh | 320 |
| `imports` | Imports (Einfuhr) | MWh | 320 |
| `losses` | Losses (Verluste) | MWh | 320 |
| `national_consumption` | National consumption (Landesverbrauch) | MWh | 320 |
| `national_generation` | National generation (Landeserzeugung) | MWh | 320 |
| `net_generation` | Net generation (Erzeugung_netto) | MWh | 320 |
| `nuclear_generation` | Nuclear generation (Erzeugung_Kernkraftwerk) | MWh | 320 |
| `other_generation` | Other generation (Erzeugung_andere) | MWh | 240 |
| `pumped_storage_consumption` | Electricity used by the storage pumps (Verbrauch_Speicherpumpen) | MWh | 320 |
| `run_of_river_generation` | Run-of-river hydro generation (Erzeugung_Laufwerk) | MWh | 320 |
| `solar_generation` | Photovoltaic generation (Erzeugung_Photovoltaik) | MWh | 80 |
| `storage_hydro_generation` | Storage hydro generation (Erzeugung_Speicherwerk) | MWh | 320 |
| `thermal_generation` | Thermal generation (Erzeugung_Thermische) | MWh | 80 |
| `wind_generation` | Wind generation (Erzeugung_Windkraft) | MWh | 80 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/bfe_switzerland_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
