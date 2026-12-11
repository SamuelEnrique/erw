# `singstat_singapore_electricity`

Singapore's monthly electricity generation (table M890831), or one row of its annual generation and consumption by sector (table M890841), from SingStat's Table Builder.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's or the year's first day at 00:00:00Z; freq P1M (M890831) or P1Y (M890841). |
| Span | 1975-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M;P1Y) |
| Rows | 1,009 in the staged file; 1,009 in coverage.csv; 1,009 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T06:06:34Z to 2026-10-24T06:06:37Z (each row's retrieved_at); header: Retrieved: 20261024T212900Z (UTC) by warehouse/connectors/singstat_electricity.py; the requests retrieved M890831 2026-10-24T06:06:34Z; M890841 2026-10-24T06:06:37Z |
| Revisions | Rewritten whole as one snapshot by each run from SingStat's two tables; vintage is each table's dataLastUpdated. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Singapore Department of Statistics (SingStat) |
| Source | Singapore Department of Statistics (SingStat), Table Builder M890831 and M890841: electricity generation, monthly; generation and consumption, annual, https://tablebuilder.singstat.gov.sg/table/TS/M890831 |
| License | public (session 2537). SingStat's terms of use put its datasets under the Singapore Open Data Licence (https://data.gov.sg/open-data-licence) and grant a free, worldwide, revocable and non-exclusive right to copy and distribute the Contents and to derive products from them, for sale or otherwise, the source credited and no analysis presented as the Government's. Source: Singapore Department of Statistics (SingStat), SingStat Table Builder; the figures are SingStat's, scaled from GWh to MWh. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/singstat_singapore_electricity.md |

## Cite

Singapore Department of Statistics (SingStat). Table Builder M890831 and M890841: electricity generation, monthly; generation and consumption, annual. Via the Energy Research Warehouse (ERW), table `singstat_singapore_electricity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: singstat:sg on every row. Type: text. values: singstat:sg (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1975-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 618 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 25900.0, highest 60410400.0; 999 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1M for table M890831, P1Y for table M890841. Type: text. values: P1M, P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: SG on every row. Type: text. values: SG (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The row as SingStat writes it, not a pricing node. Type: text. values: Accommodation And Food Services, Commerce And Service-Related, Construction, Electricity Consumption, Electricity Generation, Financial And Insurance Activities, Households, Industrial-Related, Information And Communications, Manufacturing, Other Commerce And Service-Related, Other Industrial-Related, Others, Professional, Scientific & Technical, Administration & Support Activities, Real Estate Activities, Transport-Related, Utilities, Wholesale And Retail Trade (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: singstat:M890831_M890841 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://tablebuilder.singstat.gov.sg/api/table/tabledata/M890831, https://tablebuilder.singstat.gov.sg/api/table/tabledata/M890841 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T06:06:34Z, 2026-10-24T06:06:37Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The table's dataLastUpdated, as a date at 00:00Z. Type: utc time. values: 2026-06-23T00:00:00Z, 2026-10-14T00:00:00Z (read 2026-11-20). |
| `x_table` | SingStat's table: M890831 (generation, monthly) or M890841 (generation and consumption, annual) | none | Type: text. values: M890831, M890841 (read 2026-11-20). An empty cell: never empty. |
| `x_series` | SingStat's series number of the row (1, 2, 2.1, 2.1.1 and so on: its place in the table's hierarchy) | none | Type: text. values: 1, 2, 2.1, 2.1.1, 2.1.2, 2.1.3, 2.1.4, 2.2, 2.2.1, 2.2.2, 2.2.3, 2.2.4, 2.2.5, 2.2.6, 2.2.7, 2.3, 2.4, 2.5 (read 2026-11-20). An empty cell: never empty. The source's name: seriesNo. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `m890831_electricity_generation` | Electricity generation in the month (table M890831) | MWh | 618 |
| `m890841_accommodation_and_food_services` | Annual electricity consumption, accommodation and food services | MWh | 20 |
| `m890841_commerce_and_service_related` | Annual electricity consumption, commerce and service-related | MWh | 20 |
| `m890841_construction` | Annual electricity consumption, construction | MWh | 20 |
| `m890841_electricity_consumption` | Electricity consumption in the year, total (table M890841) | MWh | 20 |
| `m890841_electricity_generation` | Electricity generation in the year (table M890841) | MWh | 51 |
| `m890841_financial_and_insurance_activities` | Annual electricity consumption, financial and insurance activities | MWh | 20 |
| `m890841_households` | Annual electricity consumption, households | MWh | 20 |
| `m890841_industrial_related` | Annual electricity consumption, industrial-related | MWh | 20 |
| `m890841_information_and_communications` | Annual electricity consumption, information and communications | MWh | 20 |
| `m890841_manufacturing` | Annual electricity consumption, manufacturing | MWh | 20 |
| `m890841_other_commerce_and_service_related` | Annual electricity consumption, other commerce and service-related | MWh | 20 |
| `m890841_other_industrial_related` | Annual electricity consumption, other industrial-related | MWh | 20 |
| `m890841_others` | Annual electricity consumption, others | MWh | 20 |
| `m890841_professional_scientific_technical_administration_support_activities` | Annual electricity consumption, professional, scientific, technical, administration and support activities | MWh | 20 |
| `m890841_real_estate_activities` | Annual electricity consumption, real estate activities | MWh | 20 |
| `m890841_transport_related` | Annual electricity consumption, transport-related | MWh | 20 |
| `m890841_utilities` | Annual electricity consumption, utilities | MWh | 20 |
| `m890841_wholesale_and_retail_trade` | Annual electricity consumption, wholesale and retail trade | MWh | 20 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/singstat_singapore_electricity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
