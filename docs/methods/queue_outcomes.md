# What became of the requests in the interconnection queues

Table: `queue_outcomes_annual`. One row per grid, year and measure. Grids: the United States, ERCOT, CAISO, and the West and the Southeast outside the grid operators.

## Source

Lawrence Berkeley National Laboratory and GridTracker, *Queued Up: 2026 Edition*, the public data file with every request through the end of 2025, and the tables in the same workbook. License: CC BY 4.0, with credit to Lawrence Berkeley National Laboratory and GridTracker.

## Two different questions

**By the year a request entered** (`cohort_...`). Of the requests that joined a queue in a given year, how many, and how many megawatts, had been withdrawn, were operating, were still active or were suspended at the end of 2025. This is a count over the public file. Every request there has a status, so no withdrawal date is needed and none is missing. The four shares add to 100.

**By the year a request was withdrawn** (`withdrawn_dated_...`). Berkeley Lab's own yearly figures. Only 64 percent of withdrawn requests give a date, so each year is less than what was really withdrawn. In 2025 the dated requests are 429 GW, while Berkeley Lab puts the whole year at 756 GW (`withdrawn_implied_mw`, its "more than 750 GW"). That estimate is a balance: active and suspended at the end of 2024, plus the requests of 2025, less what was active, suspended or online at the end of 2025. Berkeley Lab gives it for 2025 only. Do not draw the dated series and the estimate as one line. The year-end figures and new requests in that balance include Berkeley Lab's estimates of missing storage capacity; the counts by entry year do not.

## Which requests are counted

We follow Berkeley Lab: the seven grid operators and the 33 balancing areas outside them that give full status information. Berkeley Lab does not name the areas it leaves out. Fifteen have to be left out to meet its figures, and with them out our counts equal its table of status by entry year for every year from 2000 to 2025, to the request and to a tenth of a megawatt. The largest left out is Public Service Company of Colorado, so the West here is not the whole West. For requests of 2000 to 2020 this gives 21,927 requests and 3,501 GW: 75 percent of the capacity withdrawn, 13 percent operating, 10 percent active, 1 percent suspended, as Berkeley Lab states.

Requests without an entry year (665) and a few with unknown status are in no row. A request counts as withdrawn if its latest status is withdrawn, whatever stage it had reached.

## Coverage, by grid and year

- **United States by entry year: from 2003.** Before that, CAISO and ERCOT hold eight requests a year or fewer. `cohort_regions_held` says how many of the nine regions hold at least ten requests: seven to nine in every year shown. CAISO has two requests in 2022 and none in 2024 or 2025, when it took no new ones; ISO New England has one in 2025.
- **One grid by entry year:** a year with fewer than 30 requests is left out. ERCOT and CAISO start in 2005; the Southeast has no row for several years before 2011.
- **United States by withdrawal date: from 2009,** the first year from which at least six of the nine regions always hold ten dated withdrawals. ERCOT gives dates from 2018, New York none for 2024 and 2025, and the West for only 12 percent of its withdrawn requests. Part of the rise over time is better reporting.
- PJM, MISO, New York, ISO New England and SPP are inside the national total and have no row of their own.

## How to read it

Recent years are not settled. A request takes years to be built or dropped, so the withdrawn share of 2021 and later will rise. Compare settled years, up to about 2018, with each other. CAISO's 2023 requests are a special case: those not sent in again in 2024, as its rules asked, count as withdrawn.
