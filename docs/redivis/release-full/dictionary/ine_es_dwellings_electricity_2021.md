# `ine_es_dwellings_electricity_2021`

One Spanish area's (nation, autonomous community, province or municipality) count of dwellings in one electricity use band, or its median annual consumption, from INE's 2021 census.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is 2021-01-01T00:00:00Z, the 2021 census; freq P1Y. |
| Span | 2021-01-01T00:00:00Z to 2021-01-01T00:00:00Z (P1Y) |
| Rows | 58,626 in the staged file; 58,626 in coverage.csv; 58,626 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-25T23:46:30Z to 2026-10-25T23:46:30Z (each row's retrieved_at); header: Retrieved: 20261025T235036Z (UTC) by warehouse/connectors/ine_es_dwellings_electricity.py; the file retrieved 2026-10-25T23:46:30Z; last modified 2026-03-02T13:17:24Z; INE: data updated 22 November 2024 |
| Revisions | Rewritten whole as one snapshot by each run from INE's CSV; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh; count |
| Publishers | Instituto Nacional de Estadistica (INE), Spain |
| Source | Instituto Nacional de Estadistica (INE), Spain, Censo de Poblacion y Viviendas 2021: Viviendas segun su intensidad de uso, https://www.ine.es/jaxi/Tabla.htm?tpx=59531 |
| License | CC BY 4.0 (INE's legal notice). Credit: Elaboracion propia con datos extraidos del sitio web del INE: www.ine.es (data updated 22 November 2024). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ine_es_dwellings_electricity_2021.md |

## Cite

Instituto Nacional de Estadistica (INE), Spain. Censo de Poblacion y Viviendas 2021: Viviendas segun su intensidad de uso. Via the Energy Research Warehouse (ERW), table `ine_es_dwellings_electricity_2021`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ine_viv:es, ine_viv:ccaa_<code>, ine_viv:prov_<code> or ine_viv:mun_<code>, INE's codes. Type: text. for example ine_viv:ccaa_01, ine_viv:ccaa_02, ine_viv:ccaa_03; 3257 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2021-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 26623708.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: ES on every row, whatever the area. Type: text. values: ES (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: INE's area code and name with the measure in Spanish, not a pricing node. Type: text. for example 01 Andalucía: Mediana consumo anual, 01 Andalucía: Viviendas con bajo consumo, 01 Andalucía: Viviendas con consumo entre 1.001 y 2.000 kwh; more than 5000 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ine_es:jaxi_tpx_59531 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.ine.es/jaxi/files/tpx/es/csv_bdsc/59531.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-25T23:46:30Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The CSV's Last-Modified (UTC). Type: utc time. values: 2026-03-02T13:17:24Z (read 2026-11-20). |
| `x_level` | The area's level: nation, ccaa (autonomous community or city), province or municipality | none | Type: text. values: ccaa, municipality, nation, province (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `dwellings_1001_2000_kwh` | Dwellings consuming 1,001 to 2,000 kWh a year | count | 3,257 |
| `dwellings_2001_3000_kwh` | Dwellings consuming 2,001 to 3,000 kWh a year | count | 3,257 |
| `dwellings_3001_4000_kwh` | Dwellings consuming 3,001 to 4,000 kWh a year | count | 3,257 |
| `dwellings_4001_5000_kwh` | Dwellings consuming 4,001 to 5,000 kWh a year | count | 3,257 |
| `dwellings_5001_6000_kwh` | Dwellings consuming 5,001 to 6,000 kWh a year | count | 3,257 |
| `dwellings_6001_7000_kwh` | Dwellings consuming 6,001 to 7,000 kWh a year | count | 3,257 |
| `dwellings_7001_8000_kwh` | Dwellings consuming 7,001 to 8,000 kWh a year | count | 3,257 |
| `dwellings_751_1000_kwh` | Dwellings consuming 751 to 1,000 kWh a year | count | 3,257 |
| `dwellings_8001_9000_kwh` | Dwellings consuming 8,001 to 9,000 kWh a year | count | 3,257 |
| `dwellings_9001_10000_kwh` | Dwellings consuming 9,001 to 10,000 kWh a year | count | 3,257 |
| `dwellings_empty` | Dwellings classed empty by their electricity consumption | count | 3,257 |
| `dwellings_low_consumption` | Dwellings of low electricity consumption | count | 3,257 |
| `dwellings_occasional_251_500_kwh` | Dwellings of occasional use, 251 to 500 kWh a year | count | 3,257 |
| `dwellings_occasional_501_750_kwh` | Dwellings of occasional use, 501 to 750 kWh a year | count | 3,257 |
| `dwellings_occasional_use` | Dwellings of occasional use, both bands | count | 3,257 |
| `dwellings_over_10000_kwh` | Dwellings consuming over 10,000 kWh a year | count | 3,257 |
| `dwellings_total` | Dwellings, total | count | 3,257 |
| `median_annual_consumption` | Median annual electricity consumption per dwelling (INE's kWh / 1,000) | MWh | 3,257 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ine_es_dwellings_electricity_2021.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
