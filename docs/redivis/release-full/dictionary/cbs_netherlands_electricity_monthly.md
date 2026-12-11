# `cbs_netherlands_electricity_monthly`

One month's value of one measure of the Netherlands' electricity balance (production by source, own use, imports and exports by country, losses, net consumption), from Statistics Netherlands table 84575NED.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 1976-01. |
| Span | 1976-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 8,880 in the staged file; 8,880 in coverage.csv; 8,880 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T02:51:52Z to 2026-10-24T02:51:52Z (each row's retrieved_at); header: Retrieved: 20261024T025350Z (UTC) by warehouse/connectors/cbs_electricity.py; the zip retrieved 2026-10-24T02:51:52Z |
| Revisions | Rewritten whole as one snapshot by each run from CBS's table; vintage is the file's Last-Modified; x_status gives the period's status. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Netherlands (CBS) |
| Source | Statistics Netherlands (CBS), Table 84575NED: Elektriciteitsbalans; aanbod en verbruik, https://dataportal.cbs.nl/detail/CBS/84575NED |
| License | public (CC BY 4.0, the table's own License property: https://creativecommons.org/licenses/by/4.0/). Source: CBS. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cbs_netherlands_electricity_monthly.md |

## Cite

Statistics Netherlands (CBS). Table 84575NED: Elektriciteitsbalans; aanbod en verbruik. Via the Energy Research Warehouse (ERW), table `cbs_netherlands_electricity_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cbs:nl on every row. Type: text. values: cbs:nl (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1976-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 607 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 14256000.0; 3579 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: NL on every row. Type: text. values: NL (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: CBS's Dutch title of the measure, not a pricing node. Type: text. values: Aardgas, België, Biomassa, Brandstoffen, totaal, Bruto productie, Denemarken, Distributieverliezen, Duitsland, Eigen verbruik bij elektr.productie, Invoer, totaal, Kernenergie, Kolen, Netto productie, totaal, Netto verbruik (berekend), Noorwegen, Olieproducten, Overige brandstoffen (niet-hernieuwbaar), Overige bronnen, Uitvoer, totaal, Verenigd Koninkrijk, Waterkracht, Windenergie op land, Windenergie op zee, Windenergie, totaal, Zonnestroom (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cbs:84575NED (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://datasets.cbs.nl/csv/CBS/nl/84575NED (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T02:51:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-09-29T18:03:10Z (read 2026-11-20). |
| `x_measure` | CBS's code of the measure | none | Type: text. for example D004599, E006479, E006560; 30 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: Measure. |
| `x_status` | The period's status in CBS's period codes: Definitief (final), NaderVoorlopig (revised provisional), Voorlopig (provisional) | none | Type: text. values: Definitief, NaderVoorlopig, Voorlopig (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `distribution_losses` | Distribution losses | MWh | 607 |
| `export` | Exports, total | MWh | 607 |
| `export_belgium` | Exports to Belgium | MWh | 376 |
| `export_denmark` | Exports to Denmark | MWh | 91 |
| `export_germany` | Exports to Germany | MWh | 376 |
| `export_norway` | Exports to Norway | MWh | 219 |
| `export_united_kingdom` | Exports to the United Kingdom | MWh | 183 |
| `gross_production` | Gross electricity production | MWh | 607 |
| `import` | Imports, total | MWh | 607 |
| `import_belgium` | Imports from Belgium | MWh | 340 |
| `import_denmark` | Imports from Denmark | MWh | 91 |
| `import_germany` | Imports from Germany | MWh | 340 |
| `import_norway` | Imports from Norway | MWh | 219 |
| `import_united_kingdom` | Imports from the United Kingdom | MWh | 183 |
| `net_biomass` | Net production from biomass | MWh | 139 |
| `net_coal` | Net production from coal | MWh | 139 |
| `net_consumption` | Net electricity consumption | MWh | 607 |
| `net_fuels` | Net production from fuels, total | MWh | 139 |
| `net_hydro` | Net production from hydro power | MWh | 139 |
| `net_natural_gas` | Net production from natural gas | MWh | 139 |
| `net_nuclear` | Net production from nuclear energy | MWh | 134 |
| `net_oil_products` | Net production from oil products | MWh | 139 |
| `net_other_fuels` | Net production from other fuels | MWh | 139 |
| `net_other_sources` | Net production from other sources | MWh | 139 |
| `net_production` | Net electricity production, total | MWh | 607 |
| `net_solar` | Net production from solar | MWh | 139 |
| `net_wind` | Net production from wind, total | MWh | 295 |
| `net_wind_offshore` | Net production from offshore wind | MWh | 238 |
| `net_wind_onshore` | Net production from onshore wind | MWh | 295 |
| `own_use` | Own use at electricity production | MWh | 607 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cbs_netherlands_electricity_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
