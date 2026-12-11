# `abs_suriname_electricity_annual`

One year's value of one Suriname electricity measure (EBS's demand by category, net generation, net consumption or capacity, or a Staatsolie plant's generation), from the statistics office's Environment Statistics Publication.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y. |
| Span | 2019-01-01T00:00:00Z to 2023-01-01T00:00:00Z (P1Y) |
| Rows | 56 in the staged file; 56 in coverage.csv; 56 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T00:27:21Z to 2026-10-25T00:27:21Z (each row's retrieved_at); header: Retrieved: 20261025T003517Z (UTC) by warehouse/connectors/abs_suriname_electricity.py; the publication retrieved 2026-10-25T00:27:21Z; last modified 2024-12-31T08:40:24Z |
| Revisions | Rewritten whole as one snapshot by each run from the saved publication; vintage is the publication's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | Algemeen Bureau voor de Statistiek in Suriname (ABS) |
| Source | Algemeen Bureau voor de Statistiek in Suriname (ABS), Milieustatistieken Publicatie / Environment Statistics Publication, December 2024, tables 7.1, 7.4, 7.8 and 7.9, https://statistics-suriname.org/wp-content/uploads/2024/12/Elfde-Milieustatistieken-pub-dec-2024.pdf |
| License | public. ABS licenses its site's content under Creative Commons Attribution 4.0 International except where otherwise noted; the publication notes no other license. Cite: Algemeen Bureau voor de Statistiek in Suriname (ABS), Milieustatistieken Publicatie / Environment Statistics Publication, December 2024, tables 7.1, 7.4, 7.8 and 7.9 (sources: N.V. EnergieBedrijven Suriname; Staatsolie). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/abs_suriname_electricity_annual.md |

## Cite

Algemeen Bureau voor de Statistiek in Suriname (ABS). Milieustatistieken Publicatie / Environment Statistics Publication, December 2024, tables 7.1, 7.4, 7.8 and 7.9. Via the Energy Research Warehouse (ERW), table `abs_suriname_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: abs_sr:ebs, abs_sr:ebs:<demand category> or abs_sr:staatsolie:<plant>. Type: text. values: abs_sr:ebs, abs_sr:ebs:commercial, abs_sr:ebs:industrial, abs_sr:ebs:other, abs_sr:ebs:residential, abs_sr:ebs:total, abs_sr:staatsolie:afobaka_hydro, abs_sr:staatsolie:saramacca_backup, abs_sr:staatsolie:tout_lui_faut_thermal (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 167.7, highest 1470000.0; 53 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: SR on every row. Type: text. values: SR (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ABS's label of the row (English part), not a pricing node. Type: text. values: Afobaka Hydro Operations for the purpose of EPAR (EBS), Available Capacity, Commercial, Energy production (back-up production in Saramacca), Industrial, Installed Capacity, Net Consumption, Other, Residential, Total, Total Electricity Net Generation, Tout Lui Faut Thermal Power Plant for the purpose of EBS (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: abs_sr:milieustatistieken_2024_tables_7_1_7_4_7_8_7_9 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://statistics-suriname.org/wp-content/uploads/2024/12/Elfde-Milieustatistieken-pub-dec-2024.pdf (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T00:27:21Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The publication's last-modified time (UTC). Type: utc time. values: 2024-12-31T08:40:24Z (read 2026-11-20). |
| `x_table` | The publication's table the row is read from (7.1 capacity, 7.4 demand, 7.8 net generation and consumption, 7.9 Staatsolie's generation) | none | Type: number. values: 7.1, 7.4, 7.8, 7.9 (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `available_capacity` | EBS's available capacity, table 7.1 | MW | 3 |
| `demand` | EBS's electricity demand in the year by customer category (residential, commercial, industrial, other, total), table 7.4 | MWh | 25 |
| `generation` | A Staatsolie plant's electricity generation in the year, table 7.9 | MWh | 15 |
| `installed_capacity` | EBS's installed capacity, table 7.1 | MW | 3 |
| `net_consumption` | EBS's net consumption in the year, table 7.8 | MWh | 5 |
| `net_generation` | EBS's total electricity net generation in the year, table 7.8 | MWh | 5 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/abs_suriname_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
