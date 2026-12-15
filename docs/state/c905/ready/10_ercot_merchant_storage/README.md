# Merchant battery storage in ERCOT

Its own question: How much battery storage operates in ERCOT, and what do ERCOT's markets pay it for energy and reserves?

Fit check of 2026-12-14: REFUSED (1 series a run can draw of 3 that fit).

The refusal a run prints, before any paid call:

> Thesis Builder does not write "Merchant battery storage in ERCOT": the warehouse holds 1 current series that measure its own question (How much battery storage operates in ERCOT, and what do ERCOT's markets pay it for energy and reserves?), and a report needs 2. Held nearest: battery storage operating at the month's end (power), total (2015-01-01 to 2026-10-01); battery storage operating at the month's end (power), caiso (2015-01-01 to 2026-10-01); MW of ERCOT's battery fleet in its day-ahead disclosures, the month's average (2026-01-01 to 2026-08-01).

## Chart 1: ERCOT's day-ahead price of Non-Spinning Reserve capacity, the month's hourly average

- What it measures: ERCOT's day-ahead prices of regulation and non-spinning reserve capacity, by month
- Series: `erw:ercot_as_prices_monthly|ercot:NSPIN|mcpc_dam_mean`, 105 values, 2018-01-01 to 2026-09-01; latest 5.205
- Source: ERW table ercot_as_prices_monthly, retrieved 2026-10-20; series erw:ercot_as_prices_monthly|ercot:NSPIN|mcpc_dam_mean
- Files: `chart_1.csv` (the values), `chart_1.svg` (the chart); `chart_1.py` and `chart_1.do` read the table `ercot_as_prices_monthly`; the Python file was run on 2026-12-14 and gives these values

- Does not fit: `erw:storage_buildout_monthly|iso:ercot|battery_operating_mw`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:storage_buildout_monthly|iso:ercot|battery_operating_mwh`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:storage_buildout_monthly|iso:ercot|battery_operating_mw_net_added_12m`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:ercot_as_prices_monthly|ercot:RRS|mcpc_dam_mean`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:ercot_as_prices_monthly|ercot:ECRS|mcpc_dam_mean`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_total_usd_per_mw`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_ancillary_usd_per_mw`: about batteries or storage: the readers' bar admits no trend about them
- Does not fit: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|revenue_energy_usd_per_mw`: about batteries or storage: the readers' bar admits no trend about them
- Held nearest: `erw:storage_buildout_monthly|us:total|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in the United States
- Held nearest: `erw:storage_buildout_monthly|iso:caiso|battery_operating_mw` (2015-01-01 to 2026-10-01): battery storage operating in CAISO
- Held nearest: `erw:ercot_storage_dam_awards_monthly|ercot:esr_fleet|mw` (2026-01-01 to 2026-08-01): shares the niche's words
