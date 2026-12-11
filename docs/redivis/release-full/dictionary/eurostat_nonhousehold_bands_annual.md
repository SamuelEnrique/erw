# `eurostat_nonhousehold_bands_annual`

One European country's (or EU aggregate's) share of non-household electricity consumption in one annual consumption band in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2017-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 2,013 in the staged file; 2,013 in coverage.csv; 2,013 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T06:30:20Z to 2026-10-26T06:30:20Z (each row's retrieved_at); header: Retrieved: 20261026T063158Z (UTC) by warehouse/connectors/eurostat_nonhousehold_bands.py; the file retrieved 2026-10-26T06:30:20Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | pct |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Non-household consumption volumes of electricity by consumption bands (nrg_pc_205_v), https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205_v/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_pc_205_v. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_nonhousehold_bands_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Non-household consumption volumes of electricity by consumption bands (nrg_pc_205_v). Via the Energy Research Warehouse (ERW), table `eurostat_nonhousehold_bands_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_nonhh_bands:<geo>:<band>. Type: text. for example eurostat_nonhh_bands:AL:MWH20-499, eurostat_nonhh_bands:AL:MWH2000-19999, eurostat_nonhh_bands:AL:MWH20000-69999; 253 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2017-01-01T00:00:00Z, 2018-01-01T00:00:00Z, 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 84.1; 1658 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: pct (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2. Type: text. for example AL, AT, BA; 37 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> non-household electricity, <the band>, not a pricing node. Type: text. for example AL non-household electricity, band IA, less than 20 MWh a year, AL non-household electricity, band IB, 20 to 499 MWh, AL non-household electricity, band IC, 500 to 1,999 MWh; 253 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_pc_205_v (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_pc_205_v?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T06:30:20Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate (EU27_2020, EA) | none | Type: text. for example AL, AT, BA; 37 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_cons` | Eurostat's consumption band code: MWH_LT20 (IA, under 20 MWh a year), MWH20-499 (IB), MWH500-1999 (IC), MWH2000-19999 (ID), MWH20000-69999 (IE), MWH70000-149999 (IF), MWH_GE150000 (IG, 150,000 MWh and over) | none | Type: text. values: MWH20-499, MWH2000-19999, MWH20000-69999, MWH500-1999, MWH70000-149999, MWH_GE150000, MWH_LT20 (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated | none | Type: text. values: e (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `consumption_share` | The band's share of the country's non-household electricity consumption, percent | pct | 2,013 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_nonhousehold_bands_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
