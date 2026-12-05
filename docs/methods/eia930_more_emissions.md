# EIA-930's hourly CO2 estimates for the larger authorities outside the seven markets and for EIA's 13 regions, UTC hours from 2 July 2018

Energy Research Warehouse (ERW), method note written in session 11808 (chain 790) for a table first written on 30 November 2026 (data request 111). EIA's method, the workbooks' layout, the completeness rule and the carbon intensity built on such rows are in `docs/methods/emissions.md`, which this note does not repeat; `docs/methods/eia930_all_emissions.md` is the note of the sister table, the seven markets' authorities and the Lower 48.

Tables: `eia930_more_emissions`

## Publisher and address

U.S. Energy Information Administration (EIA), Form EIA-930 (Hourly Electric Grid Monitor), `https://www.eia.gov/electricity/gridmonitor/about`. The per-area workbooks of the Grid Monitor, `https://www.eia.gov/electricity/gridmonitor/knownissues/xls/<BA>.xlsx` for AECI, AZPS, BPAT, CPLE, DUK, FPC, FPL, LDWP, LGEE, NEVP, PACE, PSCO, SC, SCEG, SOCO, SRP and TVA, and `.../Region_<region>.xlsx` for CAL, CAR, CENT, FLA, MIDA, MIDW, NE, NW, NY, SE, SW, TEN and TEX, sheet `Published Hourly Data`. Source id `eia:gridmonitor/knownissues/xls`.

Connector: `warehouse/connectors/eia930_emissions.py --more`. Entity `eia930:<respondent or region>`; partition column `ba`, the respondent in lower case, or `r_` and the region's code for a region, because three of EIA's regions (Florida, the Tennessee Valley, Texas) have the area of one authority.

Schedule: the data machine, Sundays, the last 14 complete UTC days merged by key. The daily run on GitHub does not pull, restore or archive this table. It is out of the live set (`catalogue_hold`) and not on Redivis.

## Shape and variables

`series`, hourly, tCO2 (metric tons, as EIA states them): `co2_emissions_generated` and `co2_emissions_consumed`. The six other columns of the workbooks (by fuel, imported, exported) are in the raw files and not in the table. `ts_utc` is the hour's start. A UTC day of a variable is written only when that variable has all 24 hours (each of the two judged on its own since session 12212; until then a day was written only when both had all 24 hours); each variable-day left out is a gap row in `warehouse/metadata/run_status.csv` (52 groups on 30 November 2026).

## What it was on 30 November 2026

4,401,840 rows, 30 places, 2 July 2018 to 27 November 2026, from the workbooks EIA modified on 28 and 29 November, read between 04:02 and 04:12 UTC.

## Reader

`warehouse/derived/siting_regions.py`: a place that `carbon_intensity_hourly` does not hold has its intensity as consumed CO2 over the place's demand, over the last 12 whole months when 80 percent of their hours are held, and by calendar year under the same floor. The table holds EIA's values as filed, some of them impossible (the Tennessee Valley, 12 September 2026, 01:00 UTC: 715,055 tCO2 against a median hour of 5,521 since 2021; the Central region, 4 October 2026, 12:00 UTC: 1,014,738). The reader leaves out an hour whose intensity is below 0 or above 2,000 kg per MWh (EIA's own factors are about 1,040 for coal and 1,120 for oil), and such an hour counts as not held.
