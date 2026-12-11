# `caiso_tie_flows_5min`

The net Western Energy Imbalance Market transfer between one pair of balancing areas in one five-minute interval of CAISO's real-time dispatch.

| | |
|---|---|
| Shape | series ( family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the five minutes' start in UTC. |
| Span | 2026-11-05T08:00:00Z to 2026-12-10T07:55:00Z (PT5M) |
| Rows | 568,800 in the staged file; 569,532 in coverage.csv; 568,800 in the Redivis draft |
| Checked | draft = file; file 568,800 rows against coverage 569,532 (coverage's run 2026-11-30T01:05:19Z, to 2026-11-29T07:55:00Z; the file's run 2026-12-11T04:00:51Z, to 2026-12-10T07:55:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-20T11:15:23Z to 2026-12-11T04:01:16Z (each row's retrieved_at); header: Retrieved: 20261211T040051Z (UTC) by warehouse/connectors/caiso_tie_flows.py |
| Revisions | A rolling 35 days; days already held are not asked again, and days older than the window are dropped at each run. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | CAISO |
| Source | California Independent System Operator (CAISO), OASIS EIM Transfer by Tie, real-time dispatch (RTD), five minutes, https://oasis.caiso.com/mrioasis/logon.do |
| License | public, with credit. CAISO: "freely available for public use consistent with the general policies of the Public Records Act" (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/caiso_tie_flows.md |

## Cite

CAISO. Via the Energy Research Warehouse (ERW), table `caiso_tie_flows_5min`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. for example caiso:AVA-AVRN, caiso:AVA-BPAT, caiso:AVA-IPCO; 68 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2026-10-16T07:00:00Z, latest 2026-11-19T07:55:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -2001.95, highest 1795.51; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT5M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-CA,US-NV,US-AZ,US-OR,US-WA,US-ID,US-UT,US-WY,US-MT,US-NM (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: text. values: caiso_rtd (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:ENE_EIM_TRANSFER_TIE (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=ENE_EIM_TRANSFER_TIE&version=4&baa_grp_id=ALL&market_run_id=RTD&startdatetime=20261016T07:00-0000&enddatetime=20261017T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=ENE_EIM_TRANSFER_TIE&version=4&baa_grp_id=ALL&market_run_id=RTD&startdatetime=20261017T07:00-0000&enddatetime=20261018T07:00-0000, https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=ENE_EIM_TRANSFER_TIE&version=4&baa_grp_id=ALL&market_run_id=RTD&startdatetime=20261019T07:00-0000&enddatetime=20261020T07:00-0000; 32 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-11-20T11:15:10Z, latest 2026-11-20T11:22:41Z; 32 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `transfer_mw_net` | The pair's tie transfers from the first area to the second less those back, MW (positive, the first sends to the second); scheduled transfers, not metered flows | MW | 568,800 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/caiso_tie_flows_5min.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
