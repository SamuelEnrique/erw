# `emi_nz_generation_demand_monthly`

New Zealand's, the North Island's or the South Island's grid generation or demand in one month, from the Electricity Authority's EMI reports.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 2015-01. |
| Span | 2015-01-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 846 in the staged file; 846 in coverage.csv; 846 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:54:31Z to 2026-10-24T03:55:42Z (each row's retrieved_at); header: Retrieved: 20261024T035846Z (UTC) by warehouse/connectors/emi_nz.py; the four files retrieved from 2026-10-24T03:54:31Z to 2026-10-24T03:55:42Z |
| Revisions | Rewritten whole as one snapshot by each run from EMI's two reports; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Electricity Authority (New Zealand) |
| Source | Electricity Authority (New Zealand), EMI reports: Generation trends (W_GG_C) and Demand trends (W_GD_C), monthly, https://www.emi.ea.govt.nz/Wholesale/Reports |
| License | public (CC BY 4.0, the Authority's copyright statement; see license_verdicts.csv). Source: Electricity Authority, EMI. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/emi_nz_generation_demand_monthly.md |

## Cite

Electricity Authority (New Zealand). EMI reports: Generation trends (W_GG_C) and Demand trends (W_GD_C), monthly. Via the Energy Research Warehouse (ERW), table `emi_nz_generation_demand_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: emi:nz (New Zealand), emi:ni (North Island) or emi:si (South Island). Type: text. values: emi:ni, emi:nz, emi:si (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2015-01-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 141 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 1087959.0, highest 4136646.0; 846 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: NZ on every row, island rows included. Type: text. values: NZ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EMI's region name, not a pricing node. Type: text. values: New Zealand, North Island, South Island (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: emi:generation_demand_trends (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.emi.ea.govt.nz/Wholesale/Download/DataReport/CSV/W_GD_C?DateFrom=20150101&DateTo=20260930&RegionType=ISLAND&TimeScale=MONTH&_si=v/3, https://www.emi.ea.govt.nz/Wholesale/Download/DataReport/CSV/W_GD_C?DateFrom=20150101&DateTo=20260930&RegionType=NZ&TimeScale=MONTH&_si=v/3, https://www.emi.ea.govt.nz/Wholesale/Download/DataReport/CSV/W_GG_C?DateFrom=20150101&DateTo=20260930&RegionType=ISLAND&TimeScale=MONTH&Show=Gwh&_si=v/3, https://www.emi.ea.govt.nz/Wholesale/Download/DataReport/CSV/W_GG_C?DateFrom=20150101&DateTo=20260930&RegionType=NZ&TimeScale=MONTH&Show=Gwh&_si=v/3 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:54:31Z, 2026-10-24T03:55:34Z, 2026-10-24T03:55:38Z, 2026-10-24T03:55:42Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `x_region_id` | EMI's region id: NZ, NI or SI | none | Type: text. values: NI, NZ, SI (read 2026-11-20). An empty cell: never empty. |
| `x_report` | EMI's report code: W_GG_C generation trends, W_GD_C demand trends | none | Type: text. values: W_GD_C, W_GG_C (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `demand` | Grid demand in the month (report W_GD_C; EMI's GWh times 1,000) | MWh | 423 |
| `generation` | Grid generation in the month (report W_GG_C; EMI's GWh times 1,000) | MWh | 423 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/emi_nz_generation_demand_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
