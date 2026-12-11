# `ilr_luxembourg_electricity`

One month's or year's value of one Luxembourg electricity measure (withdrawals by customer class, generation, capacity, injection, trade, customers, self-consumption), from the regulator ILR's statistics workbook.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's or the year's first day at 00:00:00Z (customers at 31 December of the year); freq P1M or P1Y. |
| Span | 2017-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M;P1Y) |
| Rows | 668 in the staged file; 668 in coverage.csv; 668 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T09:35:06Z to 2026-10-24T09:35:06Z (each row's retrieved_at); header: Retrieved: 20261024T095143Z (UTC) by warehouse/connectors/ilr_luxembourg_electricity.py; the workbook retrieved 2026-10-24T09:35:06Z; last modified 2026-09-01T13:53:32Z |
| Revisions | Rewritten whole as one snapshot by each run from ILR's workbook; vintage is the workbook's last-modified time; the current year's months carry x_status provisional. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; count |
| Publishers | Institut Luxembourgeois de Regulation (ILR) |
| Source | Institut Luxembourgeois de Regulation (ILR), Donnees statistiques du secteur d'electricite (data.public.lu), https://data.public.lu/fr/datasets/donnees-statistiques-du-secteur-delectricite-ilr/ |
| License | CC BY (the data set's licence on data.public.lu, cc-by); attribution: Institut Luxembourgeois de Regulation (ILR). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ilr_luxembourg_electricity.md |

## Cite

Institut Luxembourgeois de Regulation (ILR). Donnees statistiques du secteur d'electricite (data.public.lu). Via the Energy Research Warehouse (ERW), table `ilr_luxembourg_electricity`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ilr:lu:<customer class, energy source or neighbour country>. Type: text. values: ilr:lu:allemagne, ilr:lu:belgique, ilr:lu:biogaz, ilr:lu:biomasse, ilr:lu:clients_industriels_2gwh_an, ilr:lu:clients_professionnels_2gwh_an, ilr:lu:clients_residentiels, ilr:lu:cogeneration_a_gaz_naturel, ilr:lu:eolienne, ilr:lu:eolienne_nombre_de_pylones, ilr:lu:france, ilr:lu:hydroelectrique, ilr:lu:photovoltaique, ilr:lu:total, ilr:lu:usine_d_incineration (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2017-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 114 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 4302310.735; 615 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1M for monthly withdrawals, P1Y for the annual blocks. Type: text. values: P1M, P1Y (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: LU on every row. Type: text. values: LU (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: ILR's label of the class, source or neighbour, in French, not a pricing node. Type: text. values: Allemagne, Belgique, Biogaz, Biomasse, Clients industriels (>2GWh/an), Clients professionnels (≤2GWh/an), Clients résidentiels, Cogénération à gaz naturel, Eolienne, Eolienne (nombre de pylônes), France, Hydroélectrique, Photovoltaïque, Total, Usine d'incinération (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: ilr:donnees-statistiques-electricite (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://download.data.public.lu/resources/donnees-statistiques-du-secteur-delectricite-ilr/20260901-135330/donnees-statistiques-du-secteur-delectricite.xlsx (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T09:35:06Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The workbook's last-modified time (UTC). Type: utc time. values: 2026-09-01T13:53:32Z (read 2026-11-20). |
| `x_block` | The sheet's number and the block's title, in French | none | Type: text. values: 1. Electricité prélevée en kWh, 1. Nombre de clients au 31/12, 2. Nombre de raccordement d'installations de production par type, 2. Production nationale en kWh, 2. Puissance installée par source d'énergie en kW, 2. Volume injecté en kWh, 3. Nombre d'autoconsommateurs ou partageurs d'énergie, 3. Puissance installée des autoconsommateurs et groupes de partages en kW, 3. Volume autoconsommée ou partagé en KWh, 3. Volume injecté des autoconsommateurs et partageurs en KWh, 7. Données annuelles: Import - Export en kWh (read 2026-11-20). An empty cell: never empty. |
| `x_status` | provisional for the current year's months | none | Type: text. values: provisional (read 2026-11-20). An empty cell: Not provisional. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `capacity` | Installed capacity of the energy source (kW / 1,000) | MW | 32 |
| `connections` | Production installations connected, by type | count | 28 |
| `customers` | Customers of the class at 31 December | count | 36 |
| `export` | Electricity exported to the neighbour country in the year | MWh | 27 |
| `generation` | National production from the energy source | MWh | 32 |
| `import` | Electricity imported from the neighbour country in the year | MWh | 27 |
| `injection` | Volume injected into the grid from the energy source | MWh | 32 |
| `self_consumer_injection` | Electricity self-consumers injected into the grid | MWh | 26 |
| `self_consumers` | Self-consumers | count | 30 |
| `self_consumption` | Electricity self-consumed | MWh | 26 |
| `self_consumption_capacity` | Capacity of self-consumers' installations | MW | 30 |
| `withdrawal` | Electricity withdrawn from the grid by the customer class (kWh / 1,000) | MWh | 342 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ilr_luxembourg_electricity.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
