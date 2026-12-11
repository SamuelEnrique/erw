# `ercot_storage_dam_offers_monthly`

What ERCOT's Energy Storage Resources offered in the day-ahead market, and how much of it was awarded, summed over one local month for the whole fleet.

| | |
|---|---|
| Shape | series (ercot family; tier derived; derived by the ERW) |
| Keys | entity, variable, ts_utc |
| Time | ts_utc is the first day of the local (Central) month at 00:00:00Z. A MWh here is a MW for an hour, of limit, offered or awarded capacity, or energy. |
| Span | 2025-12-01T00:00:00Z to 2026-09-01T00:00:00Z (P1M) |
| Rows | 910 in the staged file; 819 in coverage.csv; 910 in the Redivis draft |
| Checked | draft = file; file 910 rows against coverage 819 (coverage's run 2026-11-16T20:49:20Z, to 2026-08-01T00:00:00Z; the file's run 2026-12-11T17:57:14Z, to 2026-09-01T00:00:00Z): the file is from a later run on this machine, not yet recorded in coverage on main |
| Read from the source | 2026-10-05T04:24:13Z to 2026-11-21T17:29:22Z (each row's retrieved_at); header: Retrieved: 20261211T175714Z (UTC) by warehouse/derived/ercot_storage_dam_offers.py, from 21138 rows of ercot_storage_dam_offers_daily |
| Revisions | Rewritten whole by each run of the builder from ercot_storage_dam_offers_daily and ercot_storage_dam_awards_monthly; vintage is not filled. |
| Staged from | this machine's warehouse/output |
| Units | MW; MWh; USD; USD/MW; count |
| Publishers | ERCOT |
| Source | Energy Research Warehouse (ERW), derived, ERCOT storage resources' day-ahead offers by day and by month (docs/methods/ercot_storage_dam_offers.md), https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_dam_offers.md |
| License | public. A derived table inherits the most restrictive license of its inputs (Decision 23); its inputs are public (ERCOT's terms allow raw data to be "used, reproduced, and redistributed in compilations, charts, and analyses", https://www.ercot.com/help/terms). ERW verdict: **public** (may be public; [docs/licenses.md](https://github.com/SamuelEnrique/erw/blob/main/docs/licenses.md)) |
| Method | https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_dam_offers.md |

## Cite

Energy Research Warehouse (ERW), derived. ERCOT storage resources' day-ahead offers by day and by month (docs/methods/ercot_storage_dam_offers.md). Via the Energy Research Warehouse (ERW), table `ercot_storage_dam_offers_monthly`, Redivis dataset `datapages.erw`, v1.1 (released <date of the click>), https://doi.org/10.57761/4f55-6d55.

## Columns

| Column | Label | Unit | Description |
|---|---|---|---|
| `entity` | The thing observed (a price node, a balancing authority, a plant, a country, a station) | none | Here: ercot:esr_fleet in every row: every storage resource. Type: text. values: ercot:esr_fleet (read 2026-11-20). |
| `variable` | What was measured (a price, a load, a count), in snake_case | none | Type: text. values: see the table's variables (read 2026-11-20). |
| `ts_utc` | The time of the observation, in UTC | none | Type: utc time. values: 2025-12-01T00:00:00Z, 2026-01-01T00:00:00Z, 2026-02-01T00:00:00Z, 2026-03-01T00:00:00Z, 2026-04-01T00:00:00Z, 2026-05-01T00:00:00Z, 2026-06-01T00:00:00Z, 2026-07-01T00:00:00Z, 2026-08-01T00:00:00Z (read 2026-11-20). |
| `value` | The number observed, in the row's unit | the row's unit column | Unit: the row's unit column. Type: number. lowest 0.0, highest 28508190.28; 797 distinct values (read 2026-11-20). |
| `unit` | The unit of the row's value | none | Type: text. values: MW, MWh, USD, USD/MW, count (read 2026-11-20). |
| `freq` | How long the interval of the row is | none | Type: text. values: P1M (read 2026-11-20). |
| `geo` | Where the thing is, as an ISO 3166-2 code (US-TX) | none | Type: text. values: US-TX (read 2026-11-20). |
| `market` | The market the value belongs to, lowercase (ercot_dam, ercot_rtm) | none | Here: ercot_dam in every row: ERCOT's day-ahead market. Type: text. values: ercot_dam (read 2026-11-20). |
| `node` | The pricing node, hub or zone, written exactly as the publisher writes it (HB_NORTH) | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |
| `source` | The publisher and its report or product, as organization:report_id (ercot:NP4-190-CD) | none | Type: text. values: erw:ercot_storage_dam_offers (read 2026-11-20). |
| `source_url` | The address of the exact document the row was read from | none | Type: text. values: https://github.com/SamuelEnrique/erw/blob/main/docs/methods/ercot_storage_dam_offers.md (read 2026-11-20). |
| `retrieved_at` | When the ERW fetched the document, in UTC | none | Type: utc time. values: 2026-10-05T04:24:13Z, 2026-10-19T21:05:17Z, 2026-11-15T17:37:50Z (read 2026-11-20). |
| `vintage` | When the publisher published the document the value came from, in UTC | none | Here: Not filled: no cell holds a value. Type: empty. no cell holds a value (read 2026-11-20). |

## Variables (values of `variable`)

| Variable | Label | Unit | Rows |
|---|---|---|---|
| `as_award_mwh` | The five ancillary services' awards together, MWh | MWh | 10 |
| `as_offer_mwh` | Every ancillary service offer block counted once, MWh | MWh | 10 |
| `as_offer_mwh_unlisted` | Ancillary service offer blocks of resources with no row in the ESR data file that hour, in no other sum, MWh | MWh | 10 |
| `days_held` | Operating days of the month held | count | 10 |
| `days_in_month` | The days of the month | count | 10 |
| `days_missing` | Operating days of the month missing | count | 10 |
| `ecrs_award_mwh` | ECRS: the awards, MWh | MWh | 10 |
| `ecrs_award_usd` | ECRS: the awards at the clearing price, USD | USD | 10 |
| `ecrs_award_usd_per_mw` | ECRS: ecrs_award_usd over the month's mw, USD/MW | USD/MW | 10 |
| `ecrs_offer_mwh` | ERCOT Contingency Reserve Service (online and offline together): the offer blocks priced for the service, added up, MWh | MWh | 10 |
| `ecrs_offer_mwh_le_1` | ECRS: blocks priced at 1 USD per MW or less, MWh | MWh | 10 |
| `ecrs_offer_mwh_le_100` | ECRS: blocks priced at 100 USD per MW or less, MWh | MWh | 10 |
| `ecrs_offer_mwh_le_1000` | ECRS: blocks priced at 1,000 USD per MW or less, MWh | MWh | 10 |
| `ecrs_offer_mwh_le_20` | ECRS: blocks priced at 20 USD per MW or less, MWh | MWh | 10 |
| `ecrs_offer_mwh_le_5` | ECRS: blocks priced at 5 USD per MW or less, MWh | MWh | 10 |
| `ecrs_offer_mwh_le_mcpc` | ECRS: of those, blocks priced at or below the hour's clearing price, MWh | MWh | 10 |
| `ecrs_unawarded_usd` | ECRS: offered less awarded, each resource and hour, at the hour's clearing price, USD | USD | 10 |
| `ecrs_unawarded_usd_per_mw` | ECRS: ecrs_unawarded_usd over the month's mw, USD/MW | USD/MW | 10 |
| `energy_bid_mwh` | The most energy the curves bid to buy (charging), MWh | MWh | 10 |
| `energy_bid_mwh_at_clearing` | Energy bid to buy at the hour's own day-ahead price, MWh | MWh | 10 |
| `energy_bought_mwh` | Energy awarded to buy, as in ercot_storage_dam_awards_monthly, MWh | MWh | 10 |
| `energy_offer_mwh` | Energy the curves offer to sell at any price (each curve's highest MW when above zero), MWh | MWh | 10 |
| `energy_offer_mwh_at_clearing` | Energy offered to sell at the hour's own day-ahead price, MWh | MWh | 10 |
| `energy_offer_mwh_le_0` | Energy offered to sell at a price of 0 USD/MWh or less, MWh | MWh | 10 |
| `energy_offer_mwh_le_100` | Energy offered to sell at 100 USD/MWh or less, MWh | MWh | 10 |
| `energy_offer_mwh_le_1000` | Energy offered to sell at 1,000 USD/MWh or less, MWh | MWh | 10 |
| `energy_offer_mwh_le_25` | Energy offered to sell at 25 USD/MWh or less, MWh | MWh | 10 |
| `energy_offer_mwh_le_250` | Energy offered to sell at 250 USD/MWh or less, MWh | MWh | 10 |
| `energy_offer_mwh_le_50` | Energy offered to sell at 50 USD/MWh or less, MWh | MWh | 10 |
| `energy_sold_mwh` | Energy awarded to sell, as in ercot_storage_dam_awards_monthly, MWh | MWh | 10 |
| `limit_mwh` | The sum of the High Sustained Limit (HSL), hour by hour (a negative HSL counts as zero), MWh | MWh | 10 |
| `limit_mwh_as_offer` | Of limit_mwh, the rows with an ancillary service offer, MWh | MWh | 10 |
| `limit_mwh_award` | Of limit_mwh, the rows with any day-ahead award, MWh | MWh | 10 |
| `limit_mwh_energy_offer` | Of limit_mwh, the rows whose curve offers to sell, MWh | MWh | 10 |
| `limit_mwh_no_offer` | Of limit_mwh, the rows with no energy curve and no ancillary service offer, MWh | MWh | 10 |
| `limit_mwh_no_offer_out` | Of those, the rows with status OUT, MWh | MWh | 10 |
| `limit_mwh_out` | Of limit_mwh, the rows with status OUT, MWh | MWh | 10 |
| `mw` | The month's fleet, from ercot_storage_dam_awards_monthly, MW | MW | 10 |
| `nspin_award_mwh` | Non-Spin: the awards, MWh | MWh | 10 |
| `nspin_award_usd` | Non-Spin: the awards at the clearing price, USD | USD | 10 |
| `nspin_award_usd_per_mw` | Non-Spin: nspin_award_usd over the month's mw, USD/MW | USD/MW | 10 |
| `nspin_offer_mwh` | Non-Spin (online and offline together): the offer blocks priced for the service, added up, MWh | MWh | 10 |
| `nspin_offer_mwh_le_1` | Non-Spin: blocks priced at 1 USD per MW or less, MWh | MWh | 10 |
| `nspin_offer_mwh_le_100` | Non-Spin: blocks priced at 100 USD per MW or less, MWh | MWh | 10 |
| `nspin_offer_mwh_le_1000` | Non-Spin: blocks priced at 1,000 USD per MW or less, MWh | MWh | 10 |
| `nspin_offer_mwh_le_20` | Non-Spin: blocks priced at 20 USD per MW or less, MWh | MWh | 10 |
| `nspin_offer_mwh_le_5` | Non-Spin: blocks priced at 5 USD per MW or less, MWh | MWh | 10 |
| `nspin_offer_mwh_le_mcpc` | Non-Spin: of those, blocks priced at or below the hour's clearing price, MWh | MWh | 10 |
| `nspin_unawarded_usd` | Non-Spin: offered less awarded, each resource and hour, at the hour's clearing price, USD | USD | 10 |
| `nspin_unawarded_usd_per_mw` | Non-Spin: nspin_unawarded_usd over the month's mw, USD/MW | USD/MW | 10 |
| `regdn_award_mwh` | Regulation Down: the awards, MWh | MWh | 10 |
| `regdn_award_usd` | Regulation Down: the awards at the clearing price, USD | USD | 10 |
| `regdn_award_usd_per_mw` | Regulation Down: regdn_award_usd over the month's mw, USD/MW | USD/MW | 10 |
| `regdn_offer_mwh` | Regulation Down: the offer blocks priced for the service, added up, MWh | MWh | 10 |
| `regdn_offer_mwh_le_1` | Regulation Down: blocks priced at 1 USD per MW or less, MWh | MWh | 10 |
| `regdn_offer_mwh_le_100` | Regulation Down: blocks priced at 100 USD per MW or less, MWh | MWh | 10 |
| `regdn_offer_mwh_le_1000` | Regulation Down: blocks priced at 1,000 USD per MW or less, MWh | MWh | 10 |
| `regdn_offer_mwh_le_20` | Regulation Down: blocks priced at 20 USD per MW or less, MWh | MWh | 10 |
| `regdn_offer_mwh_le_5` | Regulation Down: blocks priced at 5 USD per MW or less, MWh | MWh | 10 |
| `regdn_offer_mwh_le_mcpc` | Regulation Down: of those, blocks priced at or below the hour's clearing price, MWh | MWh | 10 |
| `regdn_unawarded_usd` | Regulation Down: offered less awarded, each resource and hour, at the hour's clearing price, USD | USD | 10 |
| `regdn_unawarded_usd_per_mw` | Regulation Down: regdn_unawarded_usd over the month's mw, USD/MW | USD/MW | 10 |
| `regup_award_mwh` | Regulation Up: the awards, MWh | MWh | 10 |
| `regup_award_usd` | Regulation Up: the awards at the clearing price, USD | USD | 10 |
| `regup_award_usd_per_mw` | Regulation Up: regup_award_usd over the month's mw, USD/MW | USD/MW | 10 |
| `regup_offer_mwh` | Regulation Up: the offer blocks priced for the service, added up, MWh | MWh | 10 |
| `regup_offer_mwh_le_1` | Regulation Up: blocks priced at 1 USD per MW or less, MWh | MWh | 10 |
| `regup_offer_mwh_le_100` | Regulation Up: blocks priced at 100 USD per MW or less, MWh | MWh | 10 |
| `regup_offer_mwh_le_1000` | Regulation Up: blocks priced at 1,000 USD per MW or less, MWh | MWh | 10 |
| `regup_offer_mwh_le_20` | Regulation Up: blocks priced at 20 USD per MW or less, MWh | MWh | 10 |
| `regup_offer_mwh_le_5` | Regulation Up: blocks priced at 5 USD per MW or less, MWh | MWh | 10 |
| `regup_offer_mwh_le_mcpc` | Regulation Up: of those, blocks priced at or below the hour's clearing price, MWh | MWh | 10 |
| `regup_unawarded_usd` | Regulation Up: offered less awarded, each resource and hour, at the hour's clearing price, USD | USD | 10 |
| `regup_unawarded_usd_per_mw` | Regulation Up: regup_unawarded_usd over the month's mw, USD/MW | USD/MW | 10 |
| `resource_hours` | Resource-hours (rows) of the month | count | 10 |
| `resource_hours_as_offer` | Resource-hours with an ancillary service offer | count | 10 |
| `resource_hours_energy_offer` | Resource-hours with an energy offer curve | count | 10 |
| `resource_hours_no_offer` | Resource-hours with neither an energy curve nor an ancillary service offer | count | 10 |
| `resource_hours_out` | Resource-hours with status OUT | count | 10 |
| `rrs_award_mwh` | Responsive Reserve: the awards, MWh | MWh | 10 |
| `rrs_award_usd` | Responsive Reserve: the awards at the clearing price, USD | USD | 10 |
| `rrs_award_usd_per_mw` | Responsive Reserve: rrs_award_usd over the month's mw, USD/MW | USD/MW | 10 |
| `rrs_offer_mwh` | Responsive Reserve (any of its three kinds): the offer blocks priced for the service, added up, MWh | MWh | 10 |
| `rrs_offer_mwh_le_1` | Responsive Reserve: blocks priced at 1 USD per MW or less, MWh | MWh | 10 |
| `rrs_offer_mwh_le_100` | Responsive Reserve: blocks priced at 100 USD per MW or less, MWh | MWh | 10 |
| `rrs_offer_mwh_le_1000` | Responsive Reserve: blocks priced at 1,000 USD per MW or less, MWh | MWh | 10 |
| `rrs_offer_mwh_le_20` | Responsive Reserve: blocks priced at 20 USD per MW or less, MWh | MWh | 10 |
| `rrs_offer_mwh_le_5` | Responsive Reserve: blocks priced at 5 USD per MW or less, MWh | MWh | 10 |
| `rrs_offer_mwh_le_mcpc` | Responsive Reserve: of those, blocks priced at or below the hour's clearing price, MWh | MWh | 10 |
| `rrs_unawarded_usd` | Responsive Reserve: offered less awarded, each resource and hour, at the hour's clearing price, USD | USD | 10 |
| `rrs_unawarded_usd_per_mw` | Responsive Reserve: rrs_unawarded_usd over the month's mw, USD/MW | USD/MW | 10 |

Drawn by `warehouse/redivis/release_full.py` from `warehouse/metadata/variables/ercot_storage_dam_offers_monthly.yaml`, the codebook (`docs/redivis/codebook/`) and one read of the staged file. Nothing in it is typed by hand.
