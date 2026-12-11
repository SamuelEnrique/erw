# `eurostat_electricity_consumption_annual`

One European country's (or the EU's) electricity for one balance item (available for final consumption, final consumption, a sector's use, losses, statistical differences) in one year.

| | |
|---|---|
| Shape | series (eurostat family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z, a label for the calendar year (freq P1Y). |
| Span | 1990-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 15,667 in the staged file; 15,667 in coverage.csv; 15,667 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T22:25:36Z to 2026-10-25T22:25:36Z (each row's retrieved_at); header: Retrieved: 20261025T222857Z (UTC) by warehouse/connectors/eurostat_electricity_consumption.py; the file retrieved 2026-10-25T22:25:36Z |
| Revisions | Merged by key (entity, variable, ts_utc): a revised figure replaces the old; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Eurostat (Statistical Office of the European Union) |
| Source | Eurostat (Statistical Office of the European Union), Supply, transformation and consumption of electricity (nrg_cb_e), https://ec.europa.eu/eurostat/databrowser/view/nrg_cb_e/default/table |
| License | public with acknowledgement (Eurostat's copyright notice, https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Cite: Eurostat, nrg_cb_e. Eurostat bears no responsibility for this reshaping (GWh written as MWh). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eurostat_electricity_consumption_annual.md |

## Cite

Eurostat (Statistical Office of the European Union). Supply, transformation and consumption of electricity (nrg_cb_e). Via the Energy Research Warehouse (ERW), table `eurostat_electricity_consumption_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eurostat_electricity_consumption:<geo>. Type: text. for example eurostat_electricity_consumption:AL, eurostat_electricity_consumption:AT, eurostat_electricity_consumption:BA; 40 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1990-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 36 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -5082476.0, highest 2622873825.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ISO alpha-2 country code (Eurostat's EL written GR), not ISO 3166-2; empty for EU27_2020. Type: text. for example AL, AT, BA; 39 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <geo> electricity, <the balance item's name>, not a pricing node. Type: text. for example AL electricity, Available for final consumption, AL electricity, Energy sector - energy use, AL electricity, Final consumption; 479 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eurostat:nrg_cb_e (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nrg_cb_e/A..E7000.GWH.?format=SDMX-CSV&compressed=false&startPeriod=1990 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T22:25:36Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `x_geo_code` | Eurostat's geo code of the country or aggregate | none | Type: text. for example AL, AT, BA; 40 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_nrg_bal` | Eurostat's NRG_BAL code of the balance item | none | Type: text. values: AFC, FC, FC_IND_E, FC_OTH_AF_E, FC_OTH_CP_E, FC_OTH_FISH_E, FC_OTH_HH_E, FC_OTH_NSP_E, FC_TRA_E, LOSS, NRG_E, STATDIFF (read 2026-11-20). An empty cell: never empty. |
| `x_flag` | Eurostat's flag of the observation: e estimated, p provisional | none | Type: text. values: e, p (read 2026-11-20). An empty cell: No flag on the observation. |
| `x_conf_status` | Eurostat's confidentiality status of the observation | none | Type: empty. no cell holds a value (read 2026-11-20). An empty cell: Not filled: no cell holds a value. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `agriculture_forestry` | Final consumption by agriculture and forestry (FC_OTH_AF_E) | MWh | 1,290 |
| `available_for_final_consumption` | Electricity available for final consumption (AFC) | MWh | 1,328 |
| `commercial_public_services` | Final consumption by commercial and public services (FC_OTH_CP_E) | MWh | 1,290 |
| `energy_sector_use` | The energy sector's own use of electricity (NRG_E) | MWh | 1,326 |
| `final_consumption` | Final consumption of electricity (FC), here including the energy sector's own use | MWh | 1,326 |
| `fishing` | Final consumption by fishing (FC_OTH_FISH_E) | MWh | 1,290 |
| `households` | Final consumption by households (FC_OTH_HH_E) | MWh | 1,290 |
| `industry` | Final consumption by industry (FC_IND_E) | MWh | 1,326 |
| `losses` | Electricity losses (LOSS) | MWh | 1,259 |
| `other_not_specified` | Final consumption not elsewhere specified (FC_OTH_NSP_E) | MWh | 1,289 |
| `statistical_differences` | Statistical differences of the balance (STATDIFF) | MWh | 1,327 |
| `transport` | Final consumption by transport (FC_TRA_E) | MWh | 1,326 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eurostat_electricity_consumption_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
