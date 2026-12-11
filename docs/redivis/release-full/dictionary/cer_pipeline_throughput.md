# `cer_pipeline_throughput`

One measure (throughput, contracted volumes or capacity) at one key point of one of the nine Canadian pipelines that cross the U.S. border, for one oil month or one gas day, from the CER's Pipeline Throughput and Capacity Data.

| | |
|---|---|
| Shape | series (cer family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the CER's date at 00:00:00Z, an oil month's first day (P1M) or a gas day (P1D). |
| Span | 2006-01-01T00:00:00Z to 2026-06-30T00:00:00Z (P1D;P1M) |
| Rows | 408,073 in the staged file; 408,073 in coverage.csv; 408,073 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T00:41:07Z to 2026-10-24T00:46:14Z (each row's retrieved_at); header: Retrieved: 20261024T010105Z (UTC) by warehouse/connectors/cer_throughput.py; the files retrieved keystone 2026-10-24T00:41:07Z; enbridge-mainline 2026-10-24T00:42:39Z; southern-lights 2026-10-24T00:46:03Z; cochin 2026-10-24T00:46:04Z; foothills 2026-10-24T00:46:05Z; alliance 2026-10-24T00:41:08Z; westcoast 2026-10-24T00:46:07Z; tcpl-mainline 2026-10-24T00:46:10Z; mnp 2026-10-24T00:46:14Z |
| Revisions | A later run merges by (entity, variable, ts_utc), a revised value replacing the old one; vintage is each file's last-modified time. |
| Staged from | this machine's warehouse/output |
| Units | m3/d |
| Publishers | Canada Energy Regulator (CER), Open Government Licence - Canada |
| Source | Canada Energy Regulator (CER), Open Government Licence - Canada, Pipeline Throughput and Capacity Data (nine cross-border pipelines), https://open.canada.ca/data/en/dataset/dc343c43-a592-4a27-8ee7-c77df56afb34 |
| License | public. Contains information licensed under the Open Government Licence - Canada (https://open.canada.ca/en/open-government-licence-canada). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cer_pipeline_throughput.md |

## Cite

Canada Energy Regulator (CER), Open Government Licence - Canada. Pipeline Throughput and Capacity Data (nine cross-border pipelines). Via the Energy Research Warehouse (ERW), table `cer_pipeline_throughput`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: cer_pipe:<pipeline>:<key point>, with :<product>:<trade type> for an oil line's volumes and :<direction> for a gas line. Type: text. for example cer_pipe:alliance_pipeline:border:southeast, cer_pipe:alliance_pipeline:zone_2:southeast, cer_pipe:cochin_pipeline:ft_saskatchewan; 54 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2006-01-01T00:00:00Z, latest 2026-06-30T00:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -943910.533, highest 209646227.9; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: m3/d (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Here: P1M for an oil line, P1D for a gas line. Type: text. values: P1D, P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always CA. Type: text. values: CA (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The pipeline, key point (and product) in the CER's words, not a pricing node. Type: text. for example Alliance pipeline, Border, Alliance pipeline, Zone 2, Cochin pipeline, Ft. Saskatchewan; 44 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: cer:throughput_capacity (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www.cer-rec.gc.ca/open/energy/throughput-capacity/alliance-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/cochin-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/enbridge-mainline-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/foothills-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/keystone-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/mnp-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/southern-lights-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/tcpl-mainline-throughput-and-capacity.csv, https://www.cer-rec.gc.ca/open/energy/throughput-capacity/westcoast-throughput-and-capacity.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T00:41:07Z, 2026-10-24T00:41:08Z, 2026-10-24T00:42:39Z, 2026-10-24T00:46:03Z, 2026-10-24T00:46:04Z, 2026-10-24T00:46:05Z, 2026-10-24T00:46:07Z, 2026-10-24T00:46:10Z, 2026-10-24T00:46:14Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Each pipeline file's last-modified time. Type: utc time. values: 2026-08-27T21:29:23Z, 2026-08-27T21:29:24Z, 2026-08-27T21:29:25Z, 2026-08-27T21:29:45Z, 2026-08-27T21:29:56Z, 2026-08-27T21:30:11Z, 2026-08-27T21:32:40Z, 2026-08-27T21:33:30Z (read 2026-11-20). |
| `x_company` | The company that operates the pipeline, as the CER writes it | none | Type: text. values: Alliance Pipeline Ltd., Enbridge Pipelines Inc., Enbridge Southern Lights GP Inc. on behalf of Enbridge Southern Lights LP, Foothills Pipe Lines Ltd., Maritimes & Northeast Pipeline Management Ltd., PKM Cochin ULC, South Bow GP (Canada) Ltd., TransCanada PipeLines Limited (TCPL), Westcoast Energy Inc. (read 2026-11-20). An empty cell: never empty. The source's name: Company. |
| `x_direction` | The direction of flow at the key point (east, south, north and the others) | none | Type: text. values: east, north, north-west, south, southeast, west (read 2026-11-20). An empty cell: The CER's file gives none. The source's name: Direction Of Flow. |
| `x_trade_type` | The trade type of the flow: export, import, intracanada, or as the CER writes it intracanada / export; a capacity row carries the first product row's trade type that month | none | Type: text. values: export, import, intracanada, intracanada / export (read 2026-11-20). An empty cell: The CER's file gives none (Keystone, 414 rows). The source's name: Trade Type. |
| `x_latitude` | The key point's latitude, as the CER gives it | degree | Unit: degree. Type: number. lowest 42.28, highest 55.8643; 27 distinct values (read 2026-11-20). An empty cell: The CER's file gives none. The source's name: Latitude. |
| `x_longitude` | The key point's longitude, as the CER gives it (west negative) | degree | Unit: degree. Type: number. lowest -122.22, highest -67.4545; 27 distinct values (read 2026-11-20). An empty cell: The CER's file gives none. The source's name: Longitude. |
| `x_reason` | The CER's reason for variance, a note on an oil line's figures, as written | none | Type: text. values: A, As previously indicated, the Canadian portion of the Cochin pipeline has a higher nameplate capacity (110,000 bpd) as compared to the US portion of Cochin (95,000 bpd). Now that a new receipt point at Maxbass, ND has been placed into service, the Canadian Cochin capacity is 110,000 bpd and is no longer restricted by the US Cochin nameplate capacity of 95,000 barrels per day., Capacity may vary month to month based on CER Regulatory Directive, Downstream Restrictions, Curtailment/Interruptions, Force Majeure and System Operating Factor, Capacity may vary month to month based on NEB Regulatory Directive, Downstream Restrictions, Curtailment/Interruptions, Force Majeure and System Operating Factor, DOWNSTREAM RESTRICTIONS, DOWNSTREAM RESTRICTIONS , CURTAILMENT/INTERRUPTION, DOWNSTREAM RESTRICTIONS , FORCE MAJEURE, NEB/REGULATORY DIRECTIVE, The Canadian portion of the Cochin pipeline has a higher nameplate capacity as compared to the US portion of Cochin. Since Kankakee, IL, USA is currently the sole receipt point into Cochin, the Canadian Cochin capacity is restricted by the US Cochin nameplate capacity of 95,000 barrels per day, The Canadian portion of the Cochin pipeline has a nameplate capacity of 110,000 bpd (17.49 10^3 m/3) but is restricted by the US portion of Cochin, which currently has a capacity of 105,000 bpd (16.69 10^3 m/3)., The Canadian portion of the Cochin pipeline has a nameplate capacity of 110,000 bpd (17.49 10^3 m/3) but is restricted by the US portion of Cochin, which currently has a capacity of 95,000 bpd (15.10 10^3 m/3). (read 2026-11-20). An empty cell: The CER gives no reason (all gas rows and most oil rows). The source's name: Reason For Variance. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `available_capacity` | An oil key point's available capacity, one figure a month for all its products, m3/d | m3/d | 906 |
| `capacity` | A gas key point's capacity, m3/d (the CER's thousand cubic metres a day times 1,000) | m3/d | 201,956 |
| `committed_volume` | An oil line's committed (contracted) volumes, m3/d (Keystone only) | m3/d | 138 |
| `nameplate_capacity` | An oil key point's nameplate capacity, one figure a month for all its products, m3/d (Enbridge's Mainline only) | m3/d | 468 |
| `throughput` | The volume that flowed through the key point, m3/d (the CER's thousand cubic metres a day times 1,000; a rate, not a total) | m3/d | 204,467 |
| `uncommitted_volume` | An oil line's uncommitted volumes, m3/d (Keystone only) | m3/d | 138 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/cer_pipeline_throughput.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
