# ERCOT wind and solar dispatched below their limit, by zone and hour

Chain 820, session 15004 (part C). Table `ercot_sced_curtailment_hourly` (series, internal: written under `warehouse/output/analysis_internal/`, not in coverage, the archive, Redivis or Supabase). Page file `site/data/curtailment/ercot_zones.json`, drawn on `/curtailment` (Texas) in the internal view only. Code: `warehouse/derived/ercot_sced_curtailment.py`.

## What it measures

ERCOT publishes no curtailment figure. Its market monitor does once a year: 4.7 percent of wind and about 6 percent of solar in 2025. Those two figures are the monitor's own, for the whole system and the whole year, with no zone and no month ([Potomac Economics, *2025 State of the Market Report for the ERCOT Electricity Markets*, June 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), pages 13, 17 and 18: "Roughly 4.7% of wind generation was curtailed in 2025", "Roughly 6% of solar generation was curtailed in 2025"; read on 29 December 2026, chain 1010, item PRI-16). ERCOT's 60-Day SCED Disclosure (report type 13052, NP3-965-ER, one zip a day for the operating day 60 days before) holds, in `60d_SCED_Gen_Resource_Data`, a row for every generation resource at every SCED run (about every five minutes). Each row has:

- the resource's High Sustained Limit (HSL): the output it reports it can sustain;
- its Base Point: the output SCED dispatched it to;
- its Telemetered Net Output;
- its status.

For each wind resource (type WIND) and solar resource (type PVGR), at each run:

- **dispatched below the limit** = max(0, HSL less Base Point). This is the measure of the table: SCED told the resource to produce less than it said it could, the usual reading of economic and congestion curtailment in ERCOT.
- **output below the limit** = max(0, HSL less Telemetered Net Output), kept beside it. It is the measure of the system-wide estimate already on the page, but resource by resource.

A run counts when the resource's status is neither OFF nor OUT and its HSL is above zero. An hour's MWh is the mean MW over the runs in the hour; the runs are about five minutes apart, and their exact spacing is not weighted.

The figure is still the ERW's estimate, not ERCOT's. A resource sets its own HSL from its own forecast, so a limit set high counts as dispatch below it.

## Where

A resource is placed in a zone of ERCOT's Capacity, Demand and Reserves report (`ercot_cdr_units`: COASTAL, HOUSTON, NORTH, PANHANDLE, SOUTH, WEST):

1. by its unit code;
2. failing that, by its station (the code before the first `_`), when every unit of the station carries one zone;
3. failing both, it is counted as "not placed". A zone is never guessed.

These zones are the CDR's planning zones. They are not ERCOT's load zones or weather zones.

## When

ERCOT stamps a run in Central prevailing time. The stamps are read to UTC. A day with a repeated hour (the autumn change) is left out with its reason. The page's hour of the day is the Central clock hour.

A zip's file names carry the day it was posted, 60 days after the operating day. The operating day is read from the first run's stamp, not from a name.

## The days held

The zips are those `warehouse/connectors/ercot_sced_esr.py` saved under `warehouse/raw/ercot_60d_sced/zips/` (an approved pull of session 120). The reduction makes no request. They cover operating days 1 February to 27 August 2026.

The chain asked for calendar 2025 and 2026. ERCOT's public list no longer holds 2025, and September 2026 onward would need a new pull. Both are written under "For Samuel's ruling" in the chain's note.

## The published figure

No published figure covering February to August 2026 was found. The published figures found are full years:

- 2025: 9.8 TWh of wind and solar curtailment, S&P Global Market Intelligence, "Renewable energy curtailment offers a surplus opportunity for Texas data centers", 5 May 2026 (https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/05/renewable-energy-curtailment-offers-a-surplus-opportunity-for-texas-data-centers). The page refused the ERW's reader, so the figures are as a search engine quoted them (read again 10 December 2026).

A comparison of different months would not test the method, so under the chain's rule the table stays internal. The result is set out in "Results" below.

## Results

208 operating days, 1 February to 27 August 2026, none left out. 696 resources: 625 placed by unit code, 24 by station, 47 not placed.

| | Limit (HSL) | Dispatched below it | Percent | Output below it |
|---|---|---|---|---|
| Wind | 77.857 TWh | 3.767 TWh | 4.8 | 4.293 TWh |
| Solar | 55.714 TWh | 3.408 TWh | 6.1 | 3.569 TWh |

- By zone: the largest shares are solar in the West (13.6 percent, 2.096 TWh) and wind in the Panhandle (10.7 percent, 1.037 TWh). West wind is the largest quantity of wind (1.619 TWh, 3.7 percent).
- By month (wind and solar together): March 2,205 GWh is the most; July 242 and August 208 the least.
- Against the published figures: the totals cannot be compared, since the months differ. The shares can be set beside S&P's, as quoted: in 2020 to 2025, solar curtailment ran at 5.4 to 8.0 percent of estimated uncurtailed output and wind at 4.0 to 4.9 percent. This table has solar at 6.1 percent and wind at 4.8 percent of the limit, inside both ranges. The two measures differ: a share of the HSL is not a share of uncurtailed output.
- Reading the full year: 7.2 TWh in seven months, heavy in spring and light in late summer, beside 9.8 TWh for the whole of 2025. Nothing here extends the months to a year.

Check it: `python warehouse/derived/ercot_sced_curtailment.py --reduce --only 2026-08-27 --again` rebuilds one day from its zip. That day's sums are wind 1,946.4 MWh dispatched below a limit of 185,411.7 MWh, and solar 2,508.5 MWh below 295,813.6 MWh.

## Limits

- An estimate: an HSL is set by the resource's own forecast. Dispatch below it includes curtailment for congestion and for price, and also any limit set too high.
- The hour's mean over runs does not weight each run by its length.
- The zones are the CDR's. 47 resources are not placed (their unit and station carry no CDR row, or carry two zones).
- Seven months of 2026, no 2025.
