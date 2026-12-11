# `eurostat_ev_recharging_power_annual`

One European country's recharging points for electric vehicles in one power category in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 2019-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 1,171 in the staged file; 1,171 in coverage.csv; 1,171 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T05:21:38Z to 2026-10-26T05:21:38Z (each row's retrieved_at); header: Retrieved: 20261026T052353Z (UTC) by warehouse/connectors/eurostat_ev_recharging_power.py; the file retrieved 2026-10-26T05:21:38Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | count |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Recharging points for electric vehicles by power category (road_if_rchevpow), https://ec.europa.eu/eurostat/databrowser/view/road_if_rchevpow/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, road_if_rchevpow. Eurostat bears no responsibility for this reshaping. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_ev_recharging_power_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Recharging points for electric vehicles by power category (road_if_rchevpow). Via the Energy Research Warehouse (ERW), table `eurostat_ev_recharging_power_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_ev_power:<geo>:<POWER code>. Type: text. for example eurostat_ev_power:AT:AC, eurostat_ev_power:AT:AC_KW_GT22, eurostat_ev_power:AT:AC_KW_LE7P4-LE22; 277 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2019-01-01T00:00:00Z, 2020-01-01T00:00:00Z, 2021-01-01T00:00:00Z, 2022-01-01T00:00:00Z, 2023-01-01T00:00:00Z, 2024-01-01T00:00:00Z, 2025-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 209513.0; 851 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2. Type: text. for example AT, BE, BG; 33 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> recharging points, <the power category>, not a pricing node. Type: text. for example AT recharging points, AC 7.4 to 22 kW (medium-speed, three-phase), AT recharging points, AC above 22 kW (fast, three-phase), AT recharging points, AC below 7.4 kW (slow, single-phase); 277 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:road_if_rchevpow (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/road_if_rchevpow?format=SDMX-CSV&compressed=false (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T05:21:38Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country | none | Type: text. for example AT, BE, BG; 33 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_power` | Eurostat's POWER code of the category: TOTAL, AC, DC, AC_KW_LT7P4 below 7.4 kW, AC_KW_LE7P4-LE22 7.4 to 22 kW, AC_KW_GT22 above 22 kW, DC_KW_LT50 below 50 kW, DC_KW_LE50-LT150 50 to 150 kW, DC_KW_LE150-LT350 150 to 350 kW, DC_KW_GE350 350 kW an [...] | none | Type: text. values: AC, AC_KW_GT22, AC_KW_LE7P4-LE22, AC_KW_LT7P4, DC, DC_KW_GE350, DC_KW_LE150-LT350, DC_KW_LE50-LT150, DC_KW_LT50, TOTAL (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: b break in time series; i value imputed by Eurostat or other receiving agencies | none | Type: text. values: b, i (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `recharging_points` | Recharging points for electric vehicles in the power category | count | 1,171 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_ev_recharging_power_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
