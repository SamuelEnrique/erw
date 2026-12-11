# `boem_ogor_lease_production_monthly`

The oil or gas produced on one offshore lease (or unit agreement) in the Gulf of America in one month, summed over its completions, from BOEM's OGOR-A well production reports.

| | |
|---|---|
| Shape | series (boem family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M. |
| Span | 1996-01-01T00:00:00Z to 2026-06-01T00:00:00Z (P1M) |
| Rows | 1,131,562 in the staged file; 1,131,562 in coverage.csv; 1,131,562 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-22T01:37:52Z to 2026-10-22T02:48:37Z (each row's retrieved_at); header: Retrieved: 20261022T024935Z (UTC) by warehouse/connectors/boem_ogor.py; 0 requests of 21 |
| Revisions | Rewritten whole by each run (write_snapshot); a year's saved file is reused unless asked again, so BOEM's revision reaches the table only then. vintage is each year's file's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | MMcf; kbbl |
| Publishers | Bureau of Ocean Energy Management (BOEM) |
| Source | Bureau of Ocean Energy Management (BOEM), Oil and Gas Operations Reports Part A (OGOR-A), well production, by year, https://www.data.boem.gov/Main/OGOR-A.aspx |
| License | public (a work of the U.S. government; cite "Bureau of Ocean Energy Management, OGOR-A Well Production"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/boem_ogor_lease_production_monthly.md |

## Cite

Bureau of Ocean Energy Management (BOEM). Oil and Gas Operations Reports Part A (OGOR-A), well production, by year. Via the Energy Research Warehouse (ERW), table `boem_ogor_lease_production_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: boem_lease:<lease number>, or boem_unit:<unit agreement> where BOEM gives no lease. Type: text. for example boem_lease:00016, boem_lease:00018, boem_lease:00019; 4654 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1996-01-01T00:00:00Z, latest 2026-06-01T00:00:00Z; 366 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 10806.988; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MMcf, kbbl (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Always US. Type: text. values: US (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: The lease's operators that month, not a pricing node. Type: text. for example AEDC USA INC, ALLIED NATURAL GAS CORPORATION, AMCO ENERGY INC; 1378 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: boem:ogor_a (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. for example https://www.data.boem.gov/Production/Files/ogora1996delimit.zip, https://www.data.boem.gov/Production/Files/ogora1997delimit.zip, https://www.data.boem.gov/Production/Files/ogora1998delimit.zip; 31 distinct values (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. earliest 2026-10-22T01:37:52Z, latest 2026-10-22T02:48:37Z; 31 distinct values (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The year's file's Last-Modified time. Type: utc time. earliest 2026-10-01T11:32:32Z, latest 2026-10-15T17:57:37Z; 31 distinct values (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `gas_production` | Gas produced on the lease in the month, MMcf (BOEM's thousand cubic feet over 1,000) | MMcf | 565,781 |
| `oil_production` | Oil produced on the lease in the month, kbbl (BOEM's barrels over 1,000) | kbbl | 565,781 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/boem_ogor_lease_production_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
