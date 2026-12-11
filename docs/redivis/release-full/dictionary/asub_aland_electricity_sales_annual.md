# `asub_aland_electricity_sales_annual`

One year's electricity sales of one Aland distributor region to one sector (or its total), or Aland's exports, from ASUB's table MI010.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's first day at 00:00:00Z; freq P1Y; 1980, 1985, 1990 and each year from 1994. |
| Span | 1980-01-01T00:00:00Z to 2025-01-01T00:00:00Z (P1Y) |
| Rows | 603 in the staged file; 603 in coverage.csv; 603 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T10:46:02Z to 2026-10-25T10:46:02Z (each row's retrieved_at); header: Retrieved: 20261025T104743Z (UTC) by warehouse/connectors/asub_aland_sales.py; the answer retrieved 2026-10-25T10:46:02Z |
| Revisions | Rewritten whole as one snapshot by each run from one JSON-stat query; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics and Research Aland (ASUB) |
| Source | Statistics and Research Aland (ASUB), Table MI010: Elforsaljningen (electricity sales by year, region, sector), https://pxweb.asub.ax/PXWeb/api/v1/sv/Statistik/MI/MI010.px |
| License | CC BY 4.0 (ASUB's terms of use, https://www.asub.ax/sv/om-asub/om-asubax/anvandarvillkor); credit: Statistics and Research Aland (ASUB). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/asub_aland_electricity_sales_annual.md |

## Cite

Statistics and Research Aland (ASUB). Table MI010: Elforsaljningen (electricity sales by year, region, sector). Via the Energy Research Warehouse (ERW), table `asub_aland_electricity_sales_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: asub:ax:<region>:<sector>; sectors total, households, agriculture, industry, services, public_sector. Type: text. values: asub:ax:aland:agriculture, asub:ax:aland:households, asub:ax:aland:industry, asub:ax:aland:public_sector, asub:ax:aland:services, asub:ax:aland:total, asub:ax:alands_elandelslag:agriculture, asub:ax:alands_elandelslag:households, asub:ax:alands_elandelslag:industry, asub:ax:alands_elandelslag:public_sector, asub:ax:alands_elandelslag:services, asub:ax:alands_elandelslag:total, asub:ax:export:total, asub:ax:mariehamns_energi:households, asub:ax:mariehamns_energi:industry, asub:ax:mariehamns_energi:public_sector, asub:ax:mariehamns_energi:services, asub:ax:mariehamns_energi:total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1980-01-01T00:00:00Z, latest 2025-01-01T00:00:00Z; 35 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 297000.0; 159 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: AX on every row. Type: text. values: AX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The region and sector as ASUB names them in Swedish, not a pricing node. Type: text. values: Export: Totalt, Landskommunerna (Ålands elandelslag): Hushåll, Landskommunerna (Ålands elandelslag): Industri, Landskommunerna (Ålands elandelslag): Jordbruk, Landskommunerna (Ålands elandelslag): Offentlig sektor, Landskommunerna (Ålands elandelslag): Service, Landskommunerna (Ålands elandelslag): Totalt, Mariehamn (Mariehamns Energi Ab): Hushåll, Mariehamn (Mariehamns Energi Ab): Industri, Mariehamn (Mariehamns Energi Ab): Offentlig sektor, Mariehamn (Mariehamns Energi Ab): Service, Mariehamn (Mariehamns Energi Ab): Totalt, Åland, totalt: Hushåll, Åland, totalt: Industri, Åland, totalt: Jordbruk, Åland, totalt: Offentlig sektor, Åland, totalt: Service, Åland, totalt: Totalt (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: asub_ax:MI010 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://pxweb.asub.ax/PXWeb/api/v1/sv/Statistik/MI/MI010.px (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T10:46:02Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `exports` | Aland's electricity exports in the year (the region export) | MWh | 8 |
| `sales` | Electricity sold to the sector in the region in the year | MWh | 595 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/asub_aland_electricity_sales_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
