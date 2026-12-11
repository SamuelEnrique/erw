# `statcan_electricity_trade_monthly`

One area's (Canada, a province or a territory) value of one component of electricity supply and disposition (generation, receipts, deliveries, availability) in one month, from Statistics Canada table 25-10-0016-01.

| | |
|---|---|
| Shape | series (statcan family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z (a month, not an instant); freq P1M. |
| Span | 2008-01-01T00:00:00Z to 2026-07-01T00:00:00Z (P1M) |
| Rows | 25,215 in the staged file; 25,215 in coverage.csv; 25,215 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-24T07:22:19Z to 2026-10-24T07:22:19Z (each row's retrieved_at); header: Retrieved: 20261024T074632Z (UTC) by warehouse/connectors/statcan_electricity_trade.py; the file retrieved 2026-10-24T07:22:19Z |
| Revisions | A snapshot; each run replaces the whole file, so a revised month is revised at the next run; vintage is the zip's Last-Modified time. |
| Staged from | this machine's warehouse/output |
| Units | MWh |
| Publishers | Statistics Canada |
| Source | Statistics Canada, Table 25-10-0016-01, Electric power generation, monthly receipts, deliveries and availability, https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510001601 |
| License | public (the Statistics Canada Open Licence; see license_verdicts.csv). Source: Statistics Canada, Table 25-10-0016-01. This does not constitute an endorsement by Statistics Canada of this product. ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/statcan_electricity_trade_monthly.md |

## Cite

Statistics Canada. Table 25-10-0016-01, Electric power generation, monthly receipts, deliveries and availability. Via the Energy Research Warehouse (ERW), table `statcan_electricity_trade_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: statcan_trade:<area>, the area ca or the province's or territory's postal code in lower case. Type: text. values: statcan_trade:ab, statcan_trade:bc, statcan_trade:ca, statcan_trade:mb, statcan_trade:nb, statcan_trade:nl, statcan_trade:ns, statcan_trade:nt, statcan_trade:nu, statcan_trade:on, statcan_trade:pe, statcan_trade:qc, statcan_trade:sk, statcan_trade:yt (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 2008-01-01T00:00:00Z, latest 2026-07-01T00:00:00Z; 223 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest -11739.0, highest 66771096.0; more than 5000 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MWh (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: CA for Canada, CA-<province> for a province or territory. Type: text. values: CA, CA-AB, CA-BC, CA-MB, CA-NB, CA-NL, CA-NS, CA-NT, CA-NU, CA-ON, CA-PE, CA-QC, CA-SK, CA-YT (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: <area>: <component> as StatCan names them, not a pricing node. Type: text. for example Alberta: Deliveries to other provinces, Alberta: Deliveries to the United States, Alberta: Firm deliveries to other provinces; 170 distinct values (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: statcan:25-10-0016-01 (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://www150.statcan.gc.ca/n1/tbl/csv/25100016-eng.zip (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-24T07:22:19Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The Last-Modified time of StatCan's zip. Type: utc time. values: 2026-10-08T12:30:35Z (read 2026-11-20). |
| `x_total` | yes where the component is one of StatCan's totals (its name begins Total), never to be summed with its parts | none | Type: text. values: yes (read 2026-11-20). An empty cell: The component is not a total. |
| `x_vector` | StatCan's vector identifier of the series | none | Type: text. for example v1059484942, v1061444191, v44158996; 170 distinct values (read 2026-11-20). An empty cell: never empty. The source's name: VECTOR. |
| `x_revised` | r where StatCan marks the figure revised | none | Type: text. values: r (read 2026-11-20). An empty cell: StatCan gives no revision mark. The source's name: SYMBOL. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `available_for_use` | Total electricity available for use within the area's border, MWh | MWh | 3,122 |
| `deliveries_firm_other_provinces` | Firm deliveries to other provinces, MWh | MWh | 641 |
| `deliveries_firm_total` | Total firm deliveries, MWh | MWh | 936 |
| `deliveries_firm_us` | Firm deliveries to the United States, MWh | MWh | 728 |
| `deliveries_non_firm_other_provinces` | Non-firm deliveries to other provinces, MWh | MWh | 690 |
| `deliveries_non_firm_total` | Total non-firm deliveries, MWh | MWh | 875 |
| `deliveries_non_firm_us` | Non-firm deliveries to the United States, MWh | MWh | 786 |
| `deliveries_other_provinces` | Deliveries to other provinces, MWh | MWh | 2,159 |
| `deliveries_other_total` | Total other deliveries, MWh | MWh | 319 |
| `deliveries_other_us` | Other deliveries to the United States, MWh | MWh | 319 |
| `deliveries_total` | Total deliveries, MWh: for Canada its deliveries to the United States only, for a province also to other provinces | MWh | 2,390 |
| `deliveries_us` | Deliveries to the United States, MWh | MWh | 2,077 |
| `generation` | Total generation in the month, MWh (StatCan's Total generation) | MWh | 3,122 |
| `receipts_other_provinces` | Receipts from other provinces, MWh | MWh | 2,225 |
| `receipts_total` | Total receipts, MWh: for Canada its receipts from the United States only, for a province also from other provinces | MWh | 2,453 |
| `receipts_us_other` | Other receipts from the United States, MWh | MWh | 283 |
| `receipts_us_purchased` | Purchased receipts from the United States, MWh | MWh | 2,090 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/statcan_electricity_trade_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
