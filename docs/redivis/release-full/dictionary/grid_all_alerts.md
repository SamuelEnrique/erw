# `grid_all_alerts`

One grid alert, watch, emergency or disturbance report, from CAISO's emergencies, ERCOT's notices or DOE's OE-417 reports; derived.

| | |
|---|---|
| Shape | events ( family; tier source) |
| Keys | event_id |
| Time | event_date is the date the source gives the event; x_start and x_end are the source's own start and end where printed. |
| Span | 1998-05-30T00:00:00Z to 2026-10-15T00:00:00Z (event) |
| Rows | 5,397 in the staged file; 5,397 in coverage.csv; 5,397 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | n/a to n/a (each row's retrieved_at); header: Retrieved: 20261211T040144Z (UTC) by warehouse/derived/grid_alerts.py |
| Revisions | Rebuilt whole from its three input tables at each run; an event's row follows its input table's row. |
| Staged from | this machine's warehouse/output |
| Units | MW; the row's currency per MWh, unless the table's file says otherwise |
| Publishers | CAISO; ERCOT; U.S. Department of Energy (DOE) |
| Source | Energy Research Warehouse (ERW), derived, Grid alerts, watches and emergency notices in one table, from CAISO's emergencies history, ERCOT's notices and the federal OE-417 reports, https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_alerts.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23): CAISO (credit the California ISO), ERCOT (unmodified, notices kept), DOE OE-417 (public domain). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_alerts.md |

## Cite

CAISO; ERCOT; U.S. Department of Energy (DOE). Via the Energy Research Warehouse (ERW), table `grid_all_alerts`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `event_id` | The identifier of the event, as namespace:native_id or a stable hash the connector documents | none | Type: text. for example caiso_awe:1998-05-30:alert:c7046d023c, caiso_awe:1998-07-26:alert:efb4878194, caiso_awe:1998-07-27:alert:4c4cdaae48; more than 5000 distinct values (read 2026-11-20). |
| `event_date` | The date the event happened or was announced (each table's file says which) | none | Type: date. earliest 1998-05-30, latest 2026-10-15; 2541 distinct values (read 2026-11-20). |
| `event_type` | What kind of event the row is (ppa, interconnection_request, filing, announcement, acquisition, financing and others) | none | Type: text. for example actual_physical_attack, actual_physical_attack_vandalism, actual_physical_event; 88 distinct values (read 2026-11-20). |
| `parties` | The parties to the event, as the publisher names them, separated by semicolons | none | Type: text. values: California ISO, ERCOT (read 2026-11-20). |
| `entity_ids` | The entity_id values of the things involved, separated by semicolons | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `mw` | The capacity involved, in megawatts | MW | Unit: MW. Type: number. lowest 0.0, highest 160000.0; 357 distinct values (read 2026-11-20). |
| `price` | The price, in the row's currency per MWh unless the table's file says otherwise | the row's currency per MWh, unless the table's file says otherwise | Unit: the row's currency per MWh, unless the table's file says otherwise. Type: empty. no cell holds a value (read 2026-11-20). |
| `currency` | The currency of the price, as an ISO 4217 code (USD) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `status` | The thing's state in the ERW's own words (operating, planned, under_construction, retired, withdrawn, active, completed, suspended) | none | Type: text. values: active, cancelled, declared, ended, issued, restored (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:grid_emergencies_history, doe:oe417, ercot:news_releases, ercot:operations_messages (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://doe417.pnnl.gov/summaries/2016_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2017_Annual_Summary.xls, https://doe417.pnnl.gov/summaries/2018_Annual_Summary.xls; 116 distinct values (read 2026-11-20). |
| `x_input_table` | The ERW table the row comes from (caiso_grid_emergencies, ercot_grid_notices, doe_oe417_events) | none | Type: text. values: caiso_grid_emergencies, doe_oe417_events, ercot_grid_notices (read 2026-11-20). |
| `x_grid` | The grid (caiso, ercot) or, for an OE-417 report, the NERC region as the report prints it | none | Type: text. for example FRCC, MPCC, MRO; 34 distinct values (read 2026-11-20). |
| `x_kind` | The kind of alert in the source's own words (CAISO's label, ERCOT's headline label, OE-417's event type as published) | none | Type: text. for example - Cyber event (information technology), - Failure at high voltage substation or switchyard, - Failure at high voltage substation or switchyard - Other; 313 distinct values (read 2026-11-20). |
| `x_start` | The event's start as the source prints it | none | Type: text. for example 2011-02-02, 2011-02-03, 2011-02-03 1201; 3532 distinct values (read 2026-11-20). An empty cell: the source prints no start. |
| `x_end` | The event's end as the source prints it | none | Type: text. for example - Unknown - Unknown, 2011-02-03 1200, 2011-02-04 1200; 2777 distinct values (read 2026-11-20). An empty cell: the source prints no end (ERCOT's notices print none). |
| `x_area` | The area the source names (CAISO's and ERCOT's region, OE-417's area affected) | none | Type: text. for example Ada County, Idaho, AitkinCounty, Minnesota, Alabama; 1375 distinct values (read 2026-11-20). An empty cell: the source names no area. |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/grid_all_alerts.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
