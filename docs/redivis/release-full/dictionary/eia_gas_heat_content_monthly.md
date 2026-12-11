# `eia_gas_heat_content_monthly`

One month's average heat content of natural gas delivered to consumers in one state, DC or the U.S.

| | |
|---|---|
| Shape | series (eia family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the month at 00:00:00Z (freq P1M). |
| Span | 2013-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 8,476 in the staged file; 8,476 in coverage.csv; 8,476 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T03:44:48Z to 2026-10-24T03:44:52Z (each row's retrieved_at); header: Retrieved: 20261024T041031Z (UTC) by warehouse/connectors/eia_gas_heat_content.py; 0 requests of 10 |
| Revisions | Rewritten whole by each run (write_snapshot). vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | Btu/ft3 |
| Publishers | EIA |
| Source | U.S. Energy Information Administration (EIA), Natural Gas Monthly, heat content of natural gas delivered to consumers (API v2), https://api.eia.gov/v2/natural-gas/cons/heat/ |
| License | public (a work of the U.S. government; cite "U.S. Energy Information Administration, Natural Gas Monthly"). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/eia_gas_heat_content_monthly.md |

## Cite

U.S. Energy Information Administration (EIA). Natural Gas Monthly, heat content of natural gas delivered to consumers (API v2). Via the Energy Research Warehouse (ERW), table `eia_gas_heat_content_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: eia_gas_heat_content:<EIA series id>. Type: text. for example eia_gas_heat_content:NGA_EPG0_VGTH_NUS_BTUCF, eia_gas_heat_content:NGA_EPG0_VGTH_SAK_BTUCF, eia_gas_heat_content:NGA_EPG0_VGTH_SAL_BTUCF; 52 distinct values (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2013-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 163 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 901.0, highest 1140.0; 186 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: Btu/ft3 (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: US-<state>, or US for the nation. Type: text. for example US, US-AK, US-AL; 52 distinct values (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: EIA's series description (the area). Type: text. for example Alabama Heat Content of Natural Gas Deliveries to Consumers (BTU per Cubic Foot), Alaska Heat Content of Natural Gas Deliveries to Consumers (BTU per Cubic Foot), Arizona Heat Content of Natural Gas Deliveries to Consumers (BTU per Cubic Foot); 52 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: eia:natural-gas/cons/heat (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://api.eia.gov/v2/natural-gas/cons/heat/data/?api_key=REDACTED&frequency=monthly&data%5B%5D=value&facets%5Bprocess%5D%5B%5D=VGTH&start=2012-01 (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T03:44:48Z, 2026-10-24T03:44:52Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `heat_content` | Average heat content of the gas delivered to consumers, Btu per cubic foot; never summed across states | Btu/ft3 | 8,476 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/eia_gas_heat_content_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
