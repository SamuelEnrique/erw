# `destatis_de_electricity_monthly`

One month's electricity or heat generation of Germany's general supply plants from one energy source (or in total), from Destatis' monthly report.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; provisional figures. |
| Span | 2026-07-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 123 in the staged file; 123 in coverage.csv; 123 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T04:45:04Z to 2026-10-26T04:45:04Z (each row's retrieved_at); header: Retrieved: 20261026T044655Z (UTC) by warehouse/connectors/destatis_electricity_monthly.py; the page retrieved 2026-10-26T04:45:04Z |
| Revisions | Merged by (entity, variable, ts_utc): each run's month replaces the same keys and older months are kept; vintage is the page's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistisches Bundesamt (Destatis) |
| Source | Statistisches Bundesamt (Destatis), Elektrizitaets- und Waermeerzeugung nach Energietraegern (Monatsbericht), https://www.destatis.de/DE/Themen/Branchen-Unternehmen/Energie/Erzeugung/Tabellen/elekrizitaet-waermeerzeugung-energietraeger-monatsbericht.html |
| License | Destatis's imprint: reproduction and distribution, in part too, permitted with the source cited. Source: Statistisches Bundesamt (Destatis), 2026; reshaped by the ERW. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/destatis_de_electricity_monthly.md |

## Cite

Statistisches Bundesamt (Destatis). Elektrizitaets- und Waermeerzeugung nach Energietraegern (Monatsbericht). Via the Energy Research Warehouse (ERW), table `destatis_de_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: destatis:de (Insgesamt, the total) or destatis:de:<energy source slug>. Type: text. for example destatis:de, destatis:de:abfall_hausmuell_siedlungsabfaelle, destatis:de:andere_mineraloelprodukte; 27 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2026-07-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 11973315.0; 62 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: DE on every row. Type: text. values: DE (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Destatis general supply, <label>, <measure>, not a pricing node. Type: text. for example Destatis general supply, Abfall (Hausmüll, Siedlungsabfälle), gross electricity generation, Destatis general supply, Abfall (Hausmüll, Siedlungsabfälle), net electricity generation, Destatis general supply, Abfall (Hausmüll, Siedlungsabfälle), net electricity generation in CHP; 123 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: destatis:monatsbericht_elektrizitaet_waerme (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.destatis.de/DE/Themen/Branchen-Unternehmen/Energie/Erzeugung/Tabellen/elekrizitaet-waermeerzeugung-energietraeger-monatsbericht.html (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T04:45:04Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The page's Last-Modified (UTC). Type: utc time. values: 2026-10-26T04:45:04Z (read 2026-11-20). |
| `x_label` | The page's label of the energy source, in German, as printed | none | Type: text. for example Abfall (Hausmüll, Siedlungsabfälle), Andere Mineralölprodukte, Biogas; 27 distinct values (read 2026-11-20). An empty cell: never empty. |
| `x_cell` | The page's cell as printed ('-' is zero) | none | Type: text. for example -, - -, 1 029 403; 63 distinct values (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gross_generation` | Gross electricity generation of general supply plants in the month | MWh | 24 |
| `net_generation` | Net electricity generation of general supply plants in the month | MWh | 24 |
| `net_generation_chp` | Net electricity generation in combined heat and power in the month | MWh | 24 |
| `net_heat_generation` | Net heat generation in the month | MWh | 26 |
| `net_heat_generation_chp` | Net heat generation in combined heat and power in the month | MWh | 25 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/destatis_de_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
