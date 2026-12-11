# `czso_cz_regional_electricity_annual`

One Czech region's (or Czechia's) installed capacity or gross production by type of plant, or net consumption by activity, in 2024, from the Czech Statistical Office's Comparison of Regions.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the year's 1 January at 00:00:00Z; freq P1Y; capacity at 31 December. |
| Span | 2024-01-01T00:00:00Z to 2024-01-01T00:00:00Z (P1Y) |
| Rows | 360 in the staged file; 360 in coverage.csv; 360 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-26T05:01:44Z to 2026-10-26T05:01:44Z (each row's retrieved_at); header: Retrieved: 20261026T050613Z (UTC) by warehouse/connectors/czso_regional_electricity.py; the zip retrieved 2026-10-26T05:01:44Z (last modified Thu, 12 Feb 2026 12:46:51 GMT) |
| Revisions | Merged by (entity, variable, ts_utc): each run's rows replace the same keys and older ones are kept; vintage is the zip's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh |
| Publishers | Czech Statistical Office (CZSO) |
| Source | Czech Statistical Office (CZSO), Comparison of Regions in the Czech Republic 2025, 14. Energy (tables 14.101 and 14.103), https://csu.gov.cz/produkty/comparison-of-regions-in-the-czech-republic-2025 |
| License | CC BY 4.0, the CZSO's conditions for use (https://csu.gov.cz/conditions_for_use_and_further_dissemination). Reshaped by the ERW (GWh written as MWh); not unaltered official statistics of the CZSO. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/czso_cz_regional_electricity_annual.md |

## Cite

Czech Statistical Office (CZSO). Comparison of Regions in the Czech Republic 2025, 14. Energy (tables 14.101 and 14.103). Via the Energy Research Warehouse (ERW), table `czso_cz_regional_electricity_annual`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: czso_regions:<ISO 3166-2 region code, or CZ>:<item>. Type: text. for example czso_regions:CZ-10:agriculture_forestry, czso_regions:CZ-10:combined_cycle, czso_regions:CZ-10:construction; 225 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2024-01-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 73881775.218; 312 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CZ on every row, whatever the region (the region is in entity and x_region). Type: text. values: CZ (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: CZSO <area code>, <the table's English label>, in ASCII, not a pricing node. Type: text. for example CZSO CZ, Agriculture and forestry, CZSO CZ, Combined power plants, CZSO CZ, Construction; 255 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: czso:comparison_of_regions_14_energy (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://csu.gov.cz/docs/107508/4491dd21-67d2-55cf-a3e6-926ec9c4b345/33020525.zip?version=1.1 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-26T05:01:44Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The zip's Last-Modified (UTC). Type: utc time. values: 2026-02-12T12:46:51Z (read 2026-11-20). |
| `x_region` | The region's name in Czech, as the tables give it | none | Type: text. values: Hl. m. Praha, Jihomoravský, Jihočeský, Karlovarský, Královéhradecký, Liberecký, Moravskoslezský, Olomoucký, Pardubický, Plzeňský, Středočeský, Vysočina, Zlínský, Ústecký, Česko Czechia (read 2026-11-20). An empty cell: never empty. |
| `x_table` | The CZSO table the row is read from: 14.101 (capacity and gross production by type of plant) or 14.103 (net consumption by activity) | none | Type: number. values: 14.101, 14.103 (read 2026-11-20). An empty cell: never empty. |
| `x_label` | The table's own label of the row, in Czech (the type of plant, the activity or the total) | none | Type: text. values: Instalovaný výkon elektráren-ských soustrojí k 31. 12. (MW), Spotřeba elektřiny netto (GWh), Výroba elektřiny brutto (GWh), domácnosti, doprava, energetika, fotovoltaické elektrárny, jaderné elektrárny, obchod, služby, školství a zdravotnictví, parní elektrárny, paroplynové elektrárny, plynové a spalovací elektrárny, průmysl, stavebnictví, vodní elektrárny včetně přečerpávacích, větrné elektrárny, zemědělství a lesnictví (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gross_production` | Gross electricity production of the type of plant in the region in the year | MWh | 120 |
| `installed_capacity` | Installed capacity of the type of plant in the region at 31 December | MW | 120 |
| `net_consumption` | Net electricity consumption of the activity in the region in the year | MWh | 120 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/czso_cz_regional_electricity_annual.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
