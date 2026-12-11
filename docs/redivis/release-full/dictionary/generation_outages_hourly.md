# `generation_outages_hourly`

Megawatts of generation out of service in one hour, for one SPP area by fuel or for CAISO by planned and forced, as each operator publishes it.

| | |
|---|---|
| Shape | series ( family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the hour's start in UTC. |
| Span | 2016-10-07T05:00:00Z to 2026-12-11T05:00:00Z (PT1H) |
| Rows | 1,191,252 in the staged file; 1,181,748 in coverage.csv; 1,191,252 in the Redivis draft |
| Checked | draft = file; file 1,191,252 rows against coverage 1,181,748 (coverage's run 2026-11-30T01:04:24Z, to 2026-11-30T05:00:00Z; the file's run 2026-12-11T03:59:53Z, to 2026-12-11T05:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-11-20T10:55:02Z to 2026-12-11T04:00:12Z (each row's retrieved_at); header: Retrieved: 20261211T035953Z (UTC) by warehouse/connectors/grid_outages.py |
| Revisions | Merged by (entity, variable, ts_utc). SPP's hour is from the newest file of its operating day (or the day before for hours 0 to 2, Central); CAISO's from the prior trade date report. A day read again replaces the one held. vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW |
| Publishers | CAISO; SPP |
| Source | California Independent System Operator (CAISO), Curtailed and Non-Operational Generator Prior Trade Date Report, https://www.caiso.com/documents/curtailed-non-operational-generator-prior-trade-date-report-20261118.xlsx; Southwest Power Pool (SPP), Capacity of Generation on Outage, https://portal.spp.org/pages/capacity-of-generation-on-outage |
| License | public, with citation. SPP's terms (https://www.spp.org/terms-conditions/): "Permission is implicitly granted to copy and distribute (via computer network or printed form) in whole or in part (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication"; CAISO: "freely available for public use consistent with the general policies of the Public Records Act" (credit the California ISO). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/grid_outages.md |

## Cite

CAISO; SPP. Via the Energy Research Warehouse (ERW), table `generation_outages_hourly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Type: text. values: caiso:ISO, spp:SPP, spp:SWPW, spp:Total (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2016-10-07T05:00:00Z, latest 2026-11-21T05:00:00Z; more than 5000 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 47612.26; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: PT1H (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-AR,US-IA,US-KS,US-LA,US-MN,US-MO,US-MT,US-NE,US-NM,US-ND,US-OK,US-SD,US-TX,US-WY, US-CA,US-NV (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: caiso:CURTAILED-NONOP-GEN, spp:CAP-GEN-OUTAGE (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://portal.spp.org/file-browser-api/download/capacity-of-generation-on-outage?path=/2016/2016.zip, https://portal.spp.org/file-browser-api/download/capacity-of-generation-on-outage?path=/2017/2017.zip, https://portal.spp.org/file-browser-api/download/capacity-of-generation-on-outage?path=/2018/2018.zip; 2678 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-11-20T10:55:02Z, latest 2026-11-20T13:04:16Z; 2678 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `outage_mw_coal` | SPP, coal megawatts out of service, MW | MW | 94,563 |
| `outage_mw_forced` | CAISO, megawatts curtailed by forced outages, weighted by the part of the hour each covers, MW | MW | 48,049 |
| `outage_mw_gas` | SPP, natural gas megawatts out of service, MW | MW | 94,563 |
| `outage_mw_hydro` | SPP, hydro megawatts out of service, MW | MW | 94,563 |
| `outage_mw_nuclear` | SPP, nuclear megawatts out of service, MW | MW | 94,563 |
| `outage_mw_oil` | SPP, diesel fuel oil megawatts out of service, MW | MW | 94,563 |
| `outage_mw_other` | SPP, other fuels' megawatts out of service, MW | MW | 94,563 |
| `outage_mw_planned` | CAISO, megawatts curtailed by planned outages, weighted by the part of the hour each covers, MW | MW | 48,049 |
| `outage_mw_solar` | SPP, solar megawatts out of service, MW | MW | 94,563 |
| `outage_mw_total` | Megawatts out of service, all fuels (SPP Outaged MW; CAISO planned plus forced), MW | MW | 149,524 |
| `outage_mw_waste_disposal` | SPP, waste disposal megawatts out of service, MW | MW | 94,563 |
| `outage_mw_waste_heat` | SPP, waste heat megawatts out of service, MW | MW | 94,563 |
| `outage_mw_wind` | SPP, wind megawatts out of service, MW | MW | 94,563 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/generation_outages_hourly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
