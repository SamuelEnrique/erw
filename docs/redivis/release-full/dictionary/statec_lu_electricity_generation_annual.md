# `statec_lu_electricity_generation_annual`

Luxembourg's gross or net electricity generation of one STATEC category (total, primary or secondary generation, or a plant type) in one year, 1928 to 2024, from LUSTAT table DF_A4203.

| | |
|---|---|
| Shape | series (statec family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 1928-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 942 in the staged file; 942 in coverage.csv; 942 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T00:09:49Z to 2026-10-26T00:09:49Z (each row's retrieved_at); header: Retrieved: 20261026T001326Z (UTC) by warehouse/connectors/statec_electricity_generation.py; the file retrieved 2026-10-26T00:09:49Z |
| Revisions | Rewritten whole by each run (a snapshot of STATEC's file); STATEC adds a year each year and may revise earlier ones. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | STATEC (Luxembourg) |
| Source | STATEC (Luxembourg), LUSTAT DF_A4203 Electricity generation, https://lustat.statec.lu/ |
| License | CC0 1.0 (STATEC's legal notice, https://statistiques.public.lu/en/support/notice.html). Credit, as STATEC's guidelines ask: STATEC, LUSTAT DF_A4203; GWh written as MWh by the ERW. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statec_lu_electricity_generation_annual.md |

## Cite

STATEC (Luxembourg). LUSTAT DF_A4203 Electricity generation. Via the Energy Research Warehouse (ERW), table `statec_lu_electricity_generation_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statec_elec:lu:<STATEC's category code, lower-cased> (l01 total gross, l02 net, sl.. and ssl.. its parts). Type: text. values: statec_elec:lu:l01, statec_elec:lu:l02, statec_elec:lu:sl01, statec_elec:lu:sl02, statec_elec:lu:sl03, statec_elec:lu:sl04, statec_elec:lu:sl05, statec_elec:lu:sl06, statec_elec:lu:sl07, statec_elec:lu:ssl01, statec_elec:lu:ssl02, statec_elec:lu:ssl03, statec_elec:lu:ssl04, statec_elec:lu:ssl05, statec_elec:lu:sssl01, statec_elec:lu:sssl02, statec_elec:lu:sssl03, statec_elec:lu:sssl04, statec_elec:lu:sssl05 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1928-01-01T00:00:00Z, latest 2024-01-01T00:00:00Z; 97 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 40.278, highest 4591514.722; 771 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always LU (Luxembourg). Type: text. values: LU (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: STATEC's category code and label (L02 Net generation), not a pricing node. Type: text. values: L01 Total gross generation, L02 Net generation, SL01 Gross primary generation, SL02 Gross secondary generation, SL03 Hydro, SL04 Wind, SL05 Solar, SL06 Thermal, SL07 Combined Heat and Power, SSL01 Hydro, SSL02 Wind, SSL03 Solar, SSL04 Thermal, SSL05 Combined Heat and Power, SSSL01 of which pumping, SSSL02 Siderurgy, SSSL03 Biogas, SSSL04 Wood wastes, SSSL05 Pellets (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statec:lustat_df_a4203 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://lustat.statec.lu/rest/data/LU1,DF_A4203,1.0/all?format=csvfilewithlabels (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T00:09:49Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `electricity_generation` | Electricity generated in the year by the row's category (gross or net, as the node says), MWh (STATEC's GWh times 1,000) | MWh | 942 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statec_lu_electricity_generation_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
