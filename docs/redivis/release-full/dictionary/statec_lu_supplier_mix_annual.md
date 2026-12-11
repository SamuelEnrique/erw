# `statec_lu_supplier_mix_annual`

The share of one energy source (or group of sources) in the national mix of electricity supplied to Luxembourg's end users in one year, 2009 to 2024, from LUSTAT table DF_A4209; the suppliers' disclosed mix, not generation in Luxembourg.

| | |
|---|---|
| Shape | series (statec family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z (a year, not an instant); freq P1Y. |
| Span | 2009-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 196 in the staged file; 196 in coverage.csv; 196 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T01:59:35Z to 2026-10-26T01:59:35Z (each row's retrieved_at); header: Retrieved: 20261026T020104Z (UTC) by warehouse/connectors/statec_supplier_mix.py; the file retrieved 2026-10-26T01:59:35Z |
| Revisions | Rewritten whole by each run (a snapshot of STATEC's file); STATEC adds a year each year and may revise earlier ones. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | STATEC (Luxembourg) |
| Source | STATEC (Luxembourg), LUSTAT DF_A4209 National mix of electricity provided to the end-users (in %), https://lustat.statec.lu/ |
| License | CC0 1.0 (STATEC's legal notice, https://statistiques.public.lu/en/support/notice.html). Credit, as STATEC's guidelines ask: STATEC, LUSTAT DF_A4209. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statec_lu_power_capacity_annual.md |

## Cite

STATEC (Luxembourg). LUSTAT DF_A4209 National mix of electricity provided to the end-users (in %). Via the Energy Research Warehouse (ERW), table `statec_lu_supplier_mix_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statec_mix:lu:<STATEC's code, lower-cased>: l01 fossil, l02 nuclear, l03 renewable, l04 other and unidentified, sl.. their parts. Type: text. values: statec_mix:lu:l01, statec_mix:lu:l02, statec_mix:lu:l03, statec_mix:lu:l04, statec_mix:lu:sl01, statec_mix:lu:sl02, statec_mix:lu:sl03, statec_mix:lu:sl04, statec_mix:lu:sl05, statec_mix:lu:sl06, statec_mix:lu:sl07, statec_mix:lu:sl08, statec_mix:lu:sl09 (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2009-01-01T00:00:00Z, 2010-01-01T00:00:00Z, 2011-01-01T00:00:00Z, 2012-01-01T00:00:00Z, 2013-01-01T00:00:00Z, 2014-01-01T00:00:00Z, 2015-01-01T00:00:00Z, 2016-01-01T00:00:00Z, 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.1, highest 68.1; 131 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always LU (Luxembourg). Type: text. values: LU (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: STATEC's code and label (L03 Renewable energy), not a pricing node. Type: text. values: L01 Fossil energy, L02 Nuclear energy, L03 Renewable energy, L04 Other sources and unidentified sources, SL01 Hard coal, SL02 Brown coal, SL03 Naturel gas, SL04 Other fossil energies (oil, others), SL05 Biomass and biogas, SL06 Wind energy, SL07 Hydroelectricity, SL08 Solar energy, SL09 Other sources of renewable energy (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statec:lustat_df_a4209 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://lustat.statec.lu/rest/data/LU1,DF_A4209,1.0/all?format=csvfilewithlabels (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T01:59:35Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `supply_mix_share` | The source's share of the electricity supplied to end users in the year, percent (l01 to l04 make 100) | pct | 196 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statec_lu_supplier_mix_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
