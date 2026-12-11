# `scripps_co2_mlo_monthly`

Atmospheric CO2 at Mauna Loa Observatory in one month, from the Scripps CO2 Program's in situ record.

| | |
|---|---|
| Shape | series (other_sources family; tier source) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the month's first day at 00:00:00Z; freq P1M; from 1958-03. |
| Span | 1958-03-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 1,636 in the staged file; 1,636 in coverage.csv; 1,636 in the Redivis draft |
| Checked | draft = file; file = coverage |
| Read from the source | 2026-10-23T23:40:15Z to 2026-10-23T23:40:15Z (each row's retrieved_at); header: Retrieved: 20261023T234211Z (UTC) by warehouse/connectors/scripps_co2_mlo.py; the file retrieved 2026-10-23T23:40:15Z; the file says: baseline data through 20-Oct-2026 from archive dated 21-Oct-2026 14:16:02 |
| Revisions | Rewritten whole as one snapshot by each run from the Scripps file; vintage is the file's Last-Modified. |
| Staged from | this machine's warehouse/output |
| Units | ppm |
| Publishers | Scripps CO2 Program (Scripps Institution of Oceanography, UC San Diego) |
| Source | Scripps CO2 Program (Scripps Institution of Oceanography, UC San Diego), Primary Mauna Loa CO2 Record: monthly in situ CO2, https://scrippsco2.ucsd.edu/data/primary-mauna-loa-co2-record/ |
| License | public (CC BY 4.0, https://scrippsco2.ucsd.edu/usage-restrictions/; credit the Scripps Institution of Oceanography at UC San Diego, and cite as the file asks: C. D. Keeling et al., Exchanges of atmospheric CO2 and 13CO2 with the terrestrial biosphere and oceans from 1978 to 2000, SIO Reference Series No. 01-06, 2001). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/scripps_co2_mlo_monthly.md |

## Cite

Scripps CO2 Program (Scripps Institution of Oceanography, UC San Diego). Primary Mauna Loa CO2 Record: monthly in situ CO2. Via the Energy Research Warehouse (ERW), table `scripps_co2_mlo_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: scripps:mlo on every row. Type: text. values: scripps:mlo (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. earliest 1958-03-01T00:00:00Z, latest 2026-09-01T00:00:00Z; 818 distinct values (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 313.21, highest 432.0; 1516 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: ppm (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Mauna Loa Observatory on every row, not a pricing node. Type: text. values: Mauna Loa Observatory (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: scripps:co2_mlo_monthly (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://keelinglabsites.ucsd.edu/websitedataco2/monthly_in_situ_co2_mlo.csv (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-23T23:40:15Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: The file's Last-Modified (UTC). Type: utc time. values: 2026-10-21T21:16:30Z (read 2026-11-20). |
| `x_station` | The station measured: MLO (Mauna Loa), or MKO (Maunakea's summit) for the months after Mauna Loa's 2022 eruption | none | Type: text. values: MKO, MLO (read 2026-11-20). An empty cell: never empty. |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `co2` | Monthly mean CO2 concentration, adjusted to the 15th of the month, ppm of dry air | ppm | 818 |
| `co2_seasonally_adjusted` | Monthly mean CO2 concentration, seasonally adjusted, ppm of dry air | ppm | 818 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/scripps_co2_mlo_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
