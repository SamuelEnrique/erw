# `bfe_ch_electricity_wednesdays`

One Wednesday's value of one Swiss electricity balance item (generation by type, storage pumps, imports, exports, national consumption), from the Swiss Federal Office of Energy's weekly balance.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the Wednesday's date at 00:00:00Z, a Swiss local day as the file gives it; freq P1D; the energy of that one day. |
| Span | 2003-01-01T00:00:00Z to 2026-06-24T00:00:00Z (P1D) |
| Rows | 11,154 in the staged file; 11,154 in coverage.csv; 11,154 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T04:52:40Z to 2026-10-26T04:52:40Z (each row's retrieved_at); header: Retrieved: 20261026T045710Z (UTC) by warehouse/connectors/bfe_weekly_balance.py; the file retrieved 2026-10-26T04:52:40Z (last modified Fri, 18 Sep 2026 09:25:46 GMT) |
| Revisions | Merged by (entity, variable, ts_utc): each run's days replace the same days and older ones are kept; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Swiss Federal Office of Energy (SFOE) |
| Source | Swiss Federal Office of Energy (SFOE), ENSTAT: Wochenstatistik Elektrizitaetsbilanz (weekly electricity balance, Wednesdays), https://opendata.swiss/de/dataset/enstat-wochenstatistik-elektrizitatsbilanz-erzeugung-und-abgabe-elektrischer-energie-in-der-sch |
| License | opendata.swiss terms_by, "Open use. Must provide the source." Source: Swiss Federal Office of Energy (SFOE); reshaped by the ERW (GWh written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/bfe_ch_electricity_wednesdays.md |

## Cite

Swiss Federal Office of Energy (SFOE). ENSTAT: Wochenstatistik Elektrizitaetsbilanz (weekly electricity balance, Wednesdays). Via the Energy Research Warehouse (ERW), table `bfe_ch_electricity_wednesdays`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: bfe_weekly:ch on every row. Type: text. values: bfe_weekly:ch (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2003-01-01T00:00:00Z, latest 2026-06-24T00:00:00Z; 1222 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 5.0, highest 330746.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1D (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CH on every row. Type: text. values: CH (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: SFOE weekly balance (Wednesdays) and the file's column, not a pricing node. Type: text. values: SFOE weekly balance (Wednesdays), Ausfuhr_GWh, SFOE weekly balance (Wednesdays), Einfuhr_GWh, SFOE weekly balance (Wednesdays), Erzeugung_andere_GWh, SFOE weekly balance (Wednesdays), Erzeugung_kernkraftwerk_GWh, SFOE weekly balance (Wednesdays), Erzeugung_laufwerk_GWh, SFOE weekly balance (Wednesdays), Erzeugung_netto_GWh, SFOE weekly balance (Wednesdays), Erzeugung_photovoltaik_GWh, SFOE weekly balance (Wednesdays), Erzeugung_speicherwerk_GWh, SFOE weekly balance (Wednesdays), Erzeugung_thermisch_GWh, SFOE weekly balance (Wednesdays), Erzeugung_windkraftwerk_GWh, SFOE weekly balance (Wednesdays), Landesverbrauch_GWh, SFOE weekly balance (Wednesdays), Verbrauch_speicherpumpen_GWh (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: bfe:ogd51 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.bfe-ogd.ch/ogd51/ogd51_wochenstatistik_elektrizitaetsbilanz.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T04:52:40Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-09-18T09:25:46Z (read 2026-11-20). |
| `x_column` | The file's column the value is read from (German, in GWh) | none | Type: text. values: Ausfuhr_GWh, Einfuhr_GWh, Erzeugung_andere_GWh, Erzeugung_kernkraftwerk_GWh, Erzeugung_laufwerk_GWh, Erzeugung_netto_GWh, Erzeugung_photovoltaik_GWh, Erzeugung_speicherwerk_GWh, Erzeugung_thermisch_GWh, Erzeugung_windkraftwerk_GWh, Landesverbrauch_GWh, Verbrauch_speicherpumpen_GWh (read 2026-11-20). An empty cell: never empty. |
| `x_definition` | For the file's Erzeugung_netto only: less_pumps (generation less the storage pumps, through 2024) or before_pumps (generation before them, from 2025) | none | Type: text. values: before_pumps, less_pumps (read 2026-11-20). An empty cell: Empty on every column but Erzeugung_netto. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Exports on the day | MWh | 1,222 |
| `generation_less_storage_pumps` | Generation less the storage pumps on the day (the file's Erzeugung_netto through 2024) | MWh | 1,144 |
| `imports` | Imports on the day | MWh | 1,222 |
| `national_consumption` | National consumption on the day | MWh | 1,222 |
| `net_generation` | Generation before the storage pumps on the day (the file's Erzeugung_netto from 2025) | MWh | 78 |
| `nuclear` | Nuclear generation on the day | MWh | 1,222 |
| `other` | Other generation on the day (before 2025 it includes thermal, wind and solar) | MWh | 1,144 |
| `run_of_river` | Run-of-river hydro generation on the day | MWh | 1,222 |
| `solar` | Photovoltaic generation on the day (a column of its own from 2025) | MWh | 78 |
| `storage_hydro` | Storage hydro generation on the day | MWh | 1,222 |
| `storage_pumps` | Electricity used by the storage pumps on the day | MWh | 1,222 |
| `thermal` | Thermal generation on the day (a column of its own from 2025) | MWh | 78 |
| `wind` | Wind generation on the day (a column of its own from 2025) | MWh | 78 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/bfe_ch_electricity_wednesdays.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
