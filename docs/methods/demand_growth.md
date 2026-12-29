# Demand growth since 2019

One derived table, `eia930_demand_growth`, behind the page `/demand` ("Demand growth", in review), built by
`warehouse/derived/demand_growth.py`. No request is made: the builder reads workbooks the warehouse already holds.

**Weather is not removed.** A year's demand is what was metered that year, hot summer and cold snap included. Growth
between two years is the difference of what was metered, not of what a normal year would have been. A single heat wave
can set a peak; a mild year shows less growth than customers added.

## Input

EIA Form EIA-930 (Hourly Electric Grid Monitor), hourly demand, from the per-area workbooks the emissions connector
saves (`warehouse/raw/eia930_emissions/<run>/*_<BA>.xlsx`, sheet "Published Hourly Data"): EIA's "Adjusted demand" for
a balancing authority, and "Demand" for the Lower 48 region, whose workbook has no adjusted column. An hour is dated
by its start. Public domain.

**Areas:** the seven grid operators' balancing authorities (ERCO, CISO, PJM, MISO, SWPP, NYIS, ISNE) and the Lower 48
(US48). The larger balancing authorities outside the seven (TVA, Southern, Bonneville, Duke, Florida Power and Light
and others) are not here: the warehouse does not hold their hourly demand since 2019. It is the same public record and
can be added by a pull.

**California's late hours.** EIA dates California's hours of November 2023 to 2 December 2025 one hour late; they are
set back (`caiso_join.true_hours`) before anything is computed.

## Which hours are used

An hour is used when its demand is held, above zero, and within 25 percent of the median of the four hours around it
(the two before and the two after that are held). An hour that is not used is used for nothing; nothing is filled.

The last test is there because EIA's file holds faulty hours and a faulty high hour would be a year's peak. As built:

| Area | Blank | At or below zero | Apart from their neighbours | Examples |
|---|---|---|---|---|
| PJM | 27 | 0 | 7 | 224,345 MW at 18:00 on 13 July 2020 between hours near 140,000; 155,276 MW on the afternoon of 12 December 2019, which would have been 2019's peak |
| CAISO | 48 | 0 | 38 | hours of 12,000 to 14,000 MW between hours of 23,000, February to May 2019; the good hours between two faulty ones are left out with them |
| NYISO | 24 | 12 | 0 | hours of zero |
| SPP | 24 | 0 | 2 | 1,505 MW at 04:00 on 21 June 2025 |
| Lower 48 | 24 | 0 | 1 | 525,129 MW at 23:00 on 9 April 2020 |
| ERCOT, MISO, ISO-NE | 48, 24, 24 | 0 | 0 | |

A real hour does not stand a quarter away from its neighbours: the steepest ramps of these grids move about a tenth
in an hour.

**The Lower 48 has no peak.** Its demand is EIA's sum over every balancing authority, faulty hours included: PJM's
224,345 MW is inside the Lower 48's 776,575 MW of the same hour, which stands only 12 percent above the hours around
it and passes the test. The average of 8,760 hours does not move for such an hour; the peak would be that hour. So the
table writes the Lower 48's averages and no peak.

## The rows

Entity `eia930:<BA>`; `freq P1Y`; `ts_utc` the first day of the local year. The column `x_at` holds, for a peak, the
hour of the peak (its start, UTC).

| Variable | Unit | Meaning |
|---|---|---|
| `avg_demand_mw`, `hours_used`, `hours_in_year` | MW, count | the mean of the used hours of a whole year; written when at least 95 percent of the year's hours are used |
| `peak_demand_mw` | MW | the highest used hour of the year (`x_at`: when) |
| `avg_demand_growth_since_2019_pct`, `peak_demand_growth_since_2019_pct` | percent | against 2019 |
| `avg_demand_growth_yoy_pct` | percent | against the year before |
| `ytd_avg_demand_mw`, `ytd_peak_demand_mw`, `ytd_hours_used`, `ytd_hours_in_window` | MW, count | the same over 1 January to the end of the newest year's last whole month, written for every year, so that the partial year is compared with the same months |
| `ytd_avg_demand_growth_since_2019_pct`, `ytd_peak_demand_growth_since_2019_pct` | percent | against those months of 2019 |
| `avg_demand_mw_mMM` | MW | the mean of a calendar month (at least 95 percent of its hours used) |
| `avg_demand_mw_hHH` | MW | the mean of a local hour of the day over the year |
| `avg_demand_mw_mMM_hHH` | MW | one local hour of the day in one month (at least 90 percent of its hours used) |
| `growth_mw_...`, `growth_pct_...` (`_mMM`, `_hHH`, `_mMM_hHH`) | MW, percent | on the row of the last whole year: the change from 2019 |

The newest year is partial: it has the year-to-date rows and its months, and no annual average or peak.

**An hour's demand is the average over the hour.** An operator's own record peak is measured over minutes and reads
a little higher: ERCOT's 2023 record is 85,508 MW; the hour here is 85,432.

**EIA's estimates inside Adjusted demand (session 10214).** "Nothing is filled" is the ERW's rule. EIA's Adjusted demand, which this table reads for a balancing authority, already holds EIA's own estimate for an hour the authority reported nothing for (EIA's "Demand" blank) or reported implausibly (another value), and the screen uses such an hour as a reported one. On the workbooks of 3 October 2026, local years 2019 to 2025: ERCOT 24 hours (all in 2025), CAISO 94, PJM 171 (7 of them replaced values, one of 2,147,409,866 MW), MISO 58, SPP 2, ISO-NE 2, NYISO none: 351 hours. One of the 105 peaks of the page's file is such an hour: MISO's highest hour of 2025, 120,343 MW at 15:00 Central on 24 July 2025, a day MISO reported nothing. MISO's own highest reported hour of 2025 is 118,106 MW on 29 July 2025 (+1.29 percent on 2019, against +3.21). Which to show is the owner's ruling (`wip/audit-demand-2`); until then the table is as EIA publishes it ([the audit](../reviews/demand-model-audit-2026-11-26.md), finding 1).

**Texas, December 2025.** EIA's file is blank for ERCOT for parts of 5 to 14 December 2025 (24 hours of the year are
not used). 2025 holds 8,736 of 8,760 hours and is written.

## California across the break of December 2025

EIA's generation series for California changed on 16 December 2025 ([`eia930_caiso_break.md`](eia930_caiso_break.md)).
This table uses demand, a different series, and session 73 found that demand did not step. The builder checks it again
each run: the mean demand of the 28 days before the date of the join and of the 28 days from it, in 2025 and on the
same dates of each earlier year, and the second over the first.

| Year | 28 days before, MW | 28 days from the date, MW | Ratio |
|---|---|---|---|
| 2025 | 24,766.8 | 24,196.6 | 0.9770 |
| 2024 | 24,628.5 | 23,887.1 | 0.9699 |
| 2023 | 23,793.4 | 23,850.4 | 1.0024 |
| 2022 | 23,937.7 | 24,129.2 | 1.0080 |
| 2021 | 23,724.0 | 24,309.0 | 1.0247 |
| 2020 | 23,317.8 | 23,067.3 | 0.9893 |
| 2019 | 23,737.2 | 23,528.7 | 0.9912 |

2025's ratio lies inside the range of the six earlier years (0.9699 to 1.0247). Month on the year before, California's
demand was 1.5 percent up in December 2025 and 2.2 percent up in January 2026: no step. The check's rows are in the
site's copy and on the page for California.

## What the table does not hold

A weather adjustment; the larger balancing authorities outside the seven; who is using the power; demand served behind
the meter (rooftop solar lowers the demand a grid sees at midday); a forecast.

**The cell that grew most (session 10214).** The summary names the month-and-hour cell with the largest change from
2019 to the last whole year: the largest of up to 288 cells, each one month of one year against the same month of
2019. It moves with the weather. For ERCOT the cell that grew most is July at 02:00 to 2023 (+26.95 percent), October
at 16:00 to 2024 (+35.13) and January at 02:00 to 2025 (+42.55); January 2025 was the coldest January held for ERCOT's
five cities (568 heating degree days, against 472 in January 2019). The sentence says so since session 10214; the
figure is unchanged.

## On the page

Since session 152 demand growth is one page at one address, `/demand`, in review, with views kept in the address (two then; since session 239 a third, consumption, what `/consumption` showed, read from `eia_retail_sales_monthly` and `eia_sector_energy_consumption_monthly`):

- **As metered** (`/demand`, with `?area=` and `?rank=`): this table. It is what `/demand` showed before, chart for
  chart and number for number.
- **With the weather taken out** (`/demand?view=weather`, with `?figure=` and `?year=`): the table
  `eia930_demand_weather`, whose method is [demand growth with the weather taken out](demand_weather.md). It was built
  as a page of its own at `/demand/weather`, which redirects to the view. Its growth is against the mean of 2019 to
  2021, a base that holds the lockdowns of 2020, not against 2019 alone, so the two views give two figures for one grid
  and year: 2025's average demand, MISO +2.20 percent here and +4.10 there, NYISO -2.73 and -0.48, PJM +5.37 and +7.16,
  CAISO +4.45 and +2.86 (session 10214; until then the first view called the second "the same growth").

No method or limitation is written out on the page face. What stood there in prose is now this note, and on the page
a few words that show the same sentence when the mouse rests on them:

| On the face before | Now |
|---|---|
| The boxed paragraph "Weather is not removed" | The words "Weather is not removed." with the paragraph as their hover, and a link to the second view |
| The fold "How it is computed" | "Which hours are used", under the chart of the years, with the rule as its hover; the rule in full is "Which hours are used" above. The counts of hours left out for the grid chosen (standing apart from their neighbours, at or below zero, blank) are shown beside it |
| The fold "What is not here" | "What the table does not hold" above, and the list below |
| The notes under the heat map, the ranking and California's check | "How to read the cells", "What is ranked" and "What this check is", each with the note as its hover |
| The reason the Lower 48 has no peak | "No peak is given for the Lower 48", with the reason as its hover |

What the page's fold "What is not here" listed, in full:

- A weather adjustment. Nothing is normalized to a typical year (the second view is that adjustment, with its own
  method and its own limits).
- The larger balancing authorities outside the seven grid operators (the Tennessee Valley Authority, Southern Company,
  Bonneville, Duke, Florida Power and Light and others): the warehouse does not hold their hourly demand since 2019.
  It is the same public EIA record and can be added by a pull.
- Who is using the power: data centers, industry, electrification and population are not told apart in a grid's demand.
- Demand served behind the meter. Rooftop solar lowers the demand a grid sees at midday, so a falling cell there can
  be more solar and not less use.
- The instant peak. An hour's figure is the average over the hour; an operator's own record peak is a few minutes and
  reads a little higher.
- A forecast.

Every chart answers the mouse: a bar, a cell or a mark shows its own figure with its unit beside the pointer.

## Rebuilding

```bash
python warehouse/lock.py run --task "demand growth" --minutes 15 -- <python> warehouse/derived/demand_growth.py --snapshot
python warehouse/derived/demand_growth.py --out-dir DIR      # a trial: nothing in warehouse/output
```

The table is rebuilt whole each run: the year-to-date window moves with the last whole month.

## Checks

`tests/test_session97.py`: the screen on hours made for the test (a spike, a zero, a real ramp kept); a year with too
few hours not written; the year to date over the same months; growth against 2019; the month-and-hour cells and their
change; the Lower 48 without a peak; the table as built against the workbook for one area, computed again by hand;
the site's copy equal to the table; the break check; and the page's choices and ranking, run in Node.
`site/scripts/check-demand.mjs`: every number the page shows, against the site's copy, on the built site.

## Session 331 (20 October 2026): downloads and the third view's note

Each view of `/demand` offers its tables under it, as the live set's CSV with a Python and a Stata reader of that CSV
(session 328's shared line): as metered, `eia930_demand_growth`; with the weather taken out, `eia930_demand_weather` and
the two NOAA tables; consumption, its two EIA tables. The consumption view has its own note now,
[consumption](consumption.md), linked from the view as the other two link theirs.

## The explorer (session 404, 21 October 2026)

A second page reads this table: `/explore/demand-growth`, in review and not in the menu, the second of the signature
explorers (platform tool 5, on the frame session 403 built for `/explore/ercot-peak-premium`). `/demand` stays as it
was. Where `/demand` reads the site's copy (`data/demand_growth.json`), the explorer reads the table's rows in the live
set, so every figure it shows is one row, with that row's check key (`series|eia930_demand_growth|<entity>|<variable>|<year>`),
and `scripts/check-values.mjs` reads it again on five views. It computes nothing, but for one section of the CAISO view
since chain 795 ("California: the batteries' charging inside EIA's demand", below).

Two filters, kept in the address:

| Filter | Values | Rows read |
|---|---|---|
| `grid` | `ercot`, `caiso`, `pjm`, `miso`, `spp`, `nyiso`, `isone`, `us48` (the slugs of `/demand`) | |
| `window` | `avg`, the whole year's average hour (the default) | `avg_demand_mw`, `avg_demand_growth_since_2019_pct`, `avg_demand_growth_yoy_pct`, `hours_used`, `hours_in_year` |
| | `peak`, the whole year's highest hour (none for the Lower 48) | `peak_demand_mw`, `peak_demand_growth_since_2019_pct` |
| | `ytd`, the year so far (the newest year against the same months of 2019) | `ytd_avg_demand_mw`, `ytd_avg_demand_growth_since_2019_pct`, `ytd_hours_used`, `ytd_hours_in_window` |
| | `m01` to `m12`, one calendar month | `avg_demand_mw_mMM` every year; `growth_pct_mMM`, `growth_mw_mMM` on the last whole year's row |
| | `h00` to `h23`, one local hour of the day over the year | `avg_demand_mw_hHH` every year; `growth_pct_hHH`, `growth_mw_hHH` on the last whole year's row |

A value the table does not hold falls back to the default (ERCOT, `avg`), with one line saying so.

**The headline chart.** No document of the ERW names a "thesis chart" for demand growth (the thesis charts named are the
ERCOT peak premium's). The explorer's first chart is this table's own headline figure: growth since 2019 for every grid,
in the window chosen, at the last whole year (the newest year for the year so far), largest first, drawn with the site's
bar chart (`components/tool/GroupedBars.tsx`). Under it: every grid's 2019 and latest demand and its growth (and, for a
month or an hour, the change in MW); the grid's growth by window along the years and its demand in the window by year
(`components/LineChart.tsx`); the grid's rows year by year.

**How old it is.** The table is held for review in the live set (`warehouse/supabase/live_set.yaml`, `review_hold`), so
the site's public catalogue does not list it; the explorer reads the catalogue's own row of the table
(`site/lib/explore/heldfresh.ts`) and states its last computation and the newest year it holds, and the end of the
year-to-date window from the table's header. No date is written by hand. For the same reason the downloads line says
the table is not in the site's live set and points to Redivis, as `/demand` does.

## The figures on the page and their keys

Each number `/explore/demand-growth` shows carries its key (`site/components/Num.tsx`), which `site/scripts/check-values.mjs`
checks against the live set and `site/scripts/check-methods.mjs` against this note (finished on the combined branch of
chain 015, 21 October 2026). The keys of a month's or an hour's window, which the table above writes as `mMM` and `hHH`:

- `eia930_demand_growth`, `avg_demand_mw_m<month>` and `avg_demand_mw_h<hour>`: the grid's average demand in the window,
  in MW: the headline "Average demand in ..." (its last whole year, with 2019 under it), the columns "2019, MW" and the
  last whole year's MW of the table "Every grid", and the MW column of the grid's table year by year
  (`site/lib/explore/demandgrowth.ts`, `WINDOWS`).
- `eia930_demand_growth`, `growth_pct_m<month>` and `growth_pct_h<hour>`: the growth since 2019 of the same window, in
  percent, on the last whole year's row only: the first headline and the column "Growth since 2019, percent" of the
  table "Every grid".
- `eia930_demand_growth`, `growth_mw_m<month>` and `growth_mw_h<hour>`: the change since 2019 of the same window, in MW,
  on the last whole year's row only: the column "Change, MW" of the table "Every grid".

## Decisions of the explorer (each dated, and reversible unless said)

The choices made on `/explore/demand-growth`, one line each with its session; session 404's are gathered here from "The explorer" above.

1. 2026-10-21, session 404: two filters in the address, `grid` and `window`; the default ERCOT and the whole year's average hour, the table's headline figure; a value the table does not hold falls back to the default and the page says so.
2. 2026-10-21, 404: no document names a thesis chart for demand growth, so the first chart is the table's own headline figure for every grid in the window chosen, each grid at its own latest year, largest first.
3. 2026-10-21, 404: the table is held for review in the live set, so the explorer reads the catalogue's own row of it for its age and says the table is not in the site's live set; weather is not removed, and the page says so.
4. 2026-10-21, 404: a growth is written with its sign outside the number; a MW figure whole.
5. 2026-10-23, session 2201: every figure carries its source in its hover (the table, the grid's name, the variable, the year, EIA-930 and this note), read from the figure's key by `site/lib/explore/source.ts`; the three headline numbers carry the same words in the brand's tip, the table figures the title alone.
6. 2026-10-23, 2201: the brand's bar chart (`site/components/tool/GroupedBars.tsx`, drawn on the server) is wrapped in `BarsHover.tsx`, a client component that draws the brand's hover card for the group under the pointer or the keyboard's arrows; the SVG, its `<title>` a group and every figure are as before, and the card's words are written on the server. The datacenter grids view, and a page in review, which draw the same chart, gain the card the same way.
7. 2026-10-23, session 2204: on reading, nothing of the page's type, color, tables or charts stood outside `docs/brand.md` (`site/app/tokens.css` carries the explorer's frame to the brand); no change.

## The replication (session 7014, chain 301)

`replication/demand/replicate.py` rebuilds every figure of `site/data/demand_growth.json` from EIA-930's nine workbooks by this note alone (the hour dated by its start, California's late hours set back, the screen, the 95 and 90 percent rules, the year to date, the change from 2019 on the last whole year's row) and the counts of hours left out. On the workbooks saved on 2 November 2026: 24,241 of 24,245 equal. The four others are the Lower 48's: one more hour apart from its neighbours (the workbook's last hour, 2026-11-02 04:00 UTC, partly summed on the day of the fetch) and the means of September and October 2026 and the year to date, which move with each day's workbook while EIA fills in the balancing authorities' late hours (October: 460,798.6 MW on 2 November, 460,894.6 in the page built from the fetch of 6 November, 461,062.9 on 9 November). Three rules the note leaves implicit and the replication found: an hour's four neighbours are the nearest hours held and above zero; the hours left out are counted from 2019 to the newest hour used (since session 11408, the demand audit's finding 5; before, to the workbook's last row, EIA's blank last day included, so every area counted 24 blank hours more than its record holds); California's emptied hour of 2 December 2025 has no row and is not counted. The change of a month, hour or cell from 2019 is the change of the two printed means (one decimal). `replicate.do` rebuilds five figures of ERCOT in Stata, its expected values at its top.

## The cross-checks (session 7018, chain 301)

Two operators' own load beside EIA-930's figures for their grids, on 16 November 2026.

**ERCOT** (ERCOT, Hourly Load Data Archives, native load, the system total in `ercot_zone_load_hourly`; Central years):

| Year | ERCOT's own mean, MW (hours) | EIA-930 mean, MW (hours used) | ERCOT's own peak hour, MW | EIA-930 peak hour, MW | Peak's hour (UTC) |
|---|---|---|---|---|---|
| 2019 | 43,817.9 (8,760) | 43,797.6 (8,760) | 74,665.6 | 74,533 | 2019-08-12 21:00, both |
| 2023 | 50,747.6 (8,760) | 51,007.2 (8,760) | 85,464.1 | 85,432 | 2023-08-10 22:00, both |
| 2024 | 52,537.8 (8,784) | 52,779.8 (8,784) | 85,198.9 | 85,544 | 2024-08-20 22:00, both |
| 2025 | 55,734.4 (8,760) | 55,717.2 (8,736) | 83,679.0 | 83,597 | 2025-08-18 22:00, both |

The two means agree within 0.5 percent each year, and every year's peak falls in the same hour in both. ERCOT's archive is native load and EIA-930's is the balancing authority's adjusted demand, so they need not be equal.

**CAISO** (its system load from OASIS, `caiso_area_load_hourly`, held from September 2021; Pacific time, January to October): EIA-930's figure was 99.50 to 99.61 percent of CAISO's on the same hours from 2021 to 2025, and 100.02 percent in 2026; January to October 2026 over 2025, CAISO's own load rose 5.57 percent and EIA's figure 6.03 (`docs/state/data_requests_done_line.md`, row 15).

The replication recomputes every figure of the page's file from EIA's workbooks (24,241 of 24,245; the four are the Lower 48's late hours).

## The decisions on the page (session 7018, chain 301)

The as-metered view draws these at its foot (`site/lib/decisions.ts`, `DEMAND_DECISIONS`), each choice's default and source on hover:

1. Weather is not removed: a year's demand is what was metered that year, heat waves and cold snaps included, so growth between two years is the difference of what was metered, not of a normal year. **Default:** As metered; the weather view removes it. **Source:** EIA Form EIA-930, hourly demand by balancing authority; docs/methods/demand_weather.md for the second view. (session 97)
2. An hour is used when its demand is held, above zero and within 25 percent of the median of the four hours around it, since EIA's file holds faulty hours and a faulty high hour would be a year's peak; nothing is filled. **Default:** Within 25 percent of the median of the four nearest held hours. **Source:** docs/methods/demand_growth.md, "Which hours are used": the steepest real ramps move about a tenth in an hour. (session 97)
3. A year's average and peak are written when at least 95 percent of its hours are used, a month when 95 percent of its hours are, and a month's hour of the day when 90 percent are. **Default:** 95 percent for a year or a month; 90 percent for a cell. **Source:** docs/methods/demand_growth.md, "The rows". (session 97)
4. Growth is measured against 2019, the last whole year before the pandemic in the file, and the newest partial year is set against the same months of every earlier year. **Default:** 2019 as the base; the year to date against the same months. **Source:** docs/methods/demand_growth.md, "The rows". (session 97)
5. An hour's demand is the average over the hour, so an operator's own record peak, measured over minutes, reads a little higher: ERCOT's 2023 record is 85,508 MW and the hour here 85,432. **Default:** Hourly averages, as EIA publishes them. **Source:** ERCOT's published 2023 peak; EIA-930's hourly demand. (session 97)
6. The Lower 48 has averages and no peak: its demand is EIA's sum over every balancing authority, faulty hours included, and such an hour passes the screen while it would set the peak. **Default:** No peak for the Lower 48. **Source:** docs/methods/demand_growth.md, "The Lower 48 has no peak". (session 97)
7. California's hours of November 2023 to 2 December 2025 are read one hour earlier, since EIA dated them one hour late; a row that would land on an hour already held is dropped and the emptied hour is not filled. **Default:** Set back one hour, 31 October 2023 23:00 to 2 December 2025 23:00 UTC. **Source:** docs/methods/eia930_caiso_break.md, "The late hours": against CAISO's own data and against the sun. (session 82)
8. A balancing authority's demand is EIA's Adjusted demand, and the Lower 48's is EIA's Demand, whose workbook has no adjusted column; each hour is dated by its start. Adjusted demand holds EIA's own estimate where an authority reported nothing or an implausible value, and the page uses such an hour as a reported one: 351 hours of the seven authorities from 2019 to 2025, MISO's highest hour of 2025 (24 July, a day MISO reported nothing) among them. **Default:** Adjusted demand for an authority; Demand for the Lower 48. **Source:** EIA-930's per-area workbooks, sheet "Published Hourly Data"; the count of EIA's estimates is session 10214's, on the workbooks of 3 October 2026 (docs/reviews/demand-model-audit-2026-11-26.md, finding 1). (session 97)
9. The areas are the seven grid operators' balancing authorities and the Lower 48; the larger authorities outside them (TVA, Southern, Bonneville and others) are not held since 2019 and are not shown. **Default:** Seven operators and the Lower 48. **Source:** docs/methods/demand_growth.md, "Input". (session 97)

## What waits for the owner (session 7018)

- The balancing authorities outside the seven operators (a pull of the same public EIA record).
- Whether EIA's California series, which moved about 0.45 points against CAISO's own load in 2026, should be read beside CAISO's for 2026's growth.

## Sign-off

- Signed off by:
- Date:
- Items of the section above ruled, and how:

## The tool as a reader meets it (session 7508, 16 November 2026: the done line)

This section is the explorer `/explore/demand-growth` as a reader meets it: every view, the row each figure is, how it is written, the rule the rows are built by in full, the replication, what published figures stand against it, and the choices on the page. It completes the sections above and replaces none of them. Where the list "Decisions of the explorer" above and this section differ, this section is the page as it stands on `wip/7508-demand-growth`.

### What the page reads

One table, `eia930_demand_growth`, as it stands in the live set (held for review there, license public), and its header lines, for the end of the year-to-date window. It does not read `site/data/demand_growth.json` (that is `/demand`'s copy), the subregion table (`subregion_demand_growth.md`), the FERC Form 714 forecast table (`ferc714_forecast_growth.md`) or the weather-adjusted table. It holds no forecast. It computes nothing: every figure is one row, drawn with that row's check key. Since chain 795 (29 November 2026) the CAISO view also reads `shoulder_hours_monthly` (`iso:caiso_own`, the batteries' average output by local hour) and draws one section computed from its rows and this table's months: growth with and without the batteries' charging.

### The views: 8 grids by 39 windows

Two choices in the address, `grid` and `window`; 312 views. With neither, ERCOT and `avg`. A value the table does not hold falls back to that default and one line says so.

Grids, in the page's order, with the table's entity: ERCOT `eia930:ERCO`, CAISO `eia930:CISO`, PJM `eia930:PJM`, MISO `eia930:MISO`, SPP `eia930:SWPP`, NYISO `eia930:NYIS`, ISO-NE `eia930:ISNE`, Lower 48 `eia930:US48`.

| Window | Words in a title | MW row | Growth row | Change row | Year read at |
|---|---|---|---|---|---|
| `avg` | average demand | `avg_demand_mw` | `avg_demand_growth_since_2019_pct` | none | the last whole year |
| `peak` | peak demand | `peak_demand_mw` | `peak_demand_growth_since_2019_pct` | none | the last whole year |
| `ytd` | average demand, the year so far | `ytd_avg_demand_mw` | `ytd_avg_demand_growth_since_2019_pct` | none | the newest year |
| `m01` to `m12` | average demand in January (to December) | `avg_demand_mw_mMM` | `growth_pct_mMM` | `growth_mw_mMM` | the last whole year |
| `h00` to `h23` | average demand at 00:00 local (to 23:00) | `avg_demand_mw_hHH` | `growth_pct_hHH` | `growth_mw_hHH` | the last whole year |

The last whole year of a grid is the newest year with an `avg_demand_mw` row (2025 today); its newest year is the newest with a `ytd_avg_demand_mw` row (2026). The year so far runs from 1 January to the end of the month the table's header names ("year to date: 1 January to the end of MM/YYYY"): October 2026 in the table of 6 November 2026. A year equal to the header's year is written "2026 so far (January to October)" in the year-so-far window.

Since session 7022 (chain 301, the data machine, done-line request 37) the table also writes the change row of the three whole-year windows: `avg_demand_growth_since_2019_mw` and `peak_demand_growth_since_2019_mw` on the last whole year's row, `ytd_avg_demand_growth_since_2019_mw` on the newest year's row, each the difference of the two means as the table rounds them, to one decimal (ERCOT 2025: 55,717.2 less 43,797.6, 11,919.6 MW, on EIA's workbook of 16 November 2026). The table above says "none" for them until the explorer reads them; the rows are there from the table's next build.

California's 2019, the base (session 7022, done-line request 38). EIA's California demand stands about 3,000 MW under CAISO's own load from 26 February to 31 March 2019: over those 34 days EIA's mean is 19,547.7 MW and CAISO's Historical EMS Hourly Load (CAISO Total) 22,438.6, where over the year's other 331 days EIA is 0.9865 of CAISO; by month EIA over CAISO is 0.9722 in January, 0.9348 in February, 0.8746 in March, 0.9655 in April, 0.9833 in May and 0.9928 to 1.0003 from June. The hours pass the screen (743 of March's 744 are used), so the table holds them as published, and the register of source faults names them (`eia930_ciso_demand_low_early_2019`). With those 34 days read from CAISO's own load times 0.9865, March 2019 would be 22,036.7 MW in place of 19,536.4, 2019's mean 24,717.6 in place of 24,475.8, and California's change to 2025 847.5 MW (3.43 percent) in place of 1,089.3 MW (4.45 percent). Whether to read it so is the owner's ruling; until then the table and its figures are as EIA publishes them.

### Every figure, in the page's order

For the grid G and the window W chosen, with L the year read at:

1. **First headline.** Growth since 2019: W's growth row of G at L, percent. Under it, W's MW row of G for 2019 and for L (in the year-so-far window the 2019 figure is that of the same months, and the line says "2019, January to October").
2. **Second headline.** W's MW row of G at L; under it, 2019's.
3. **Third headline.** For a month or an hour: W's change row at L, MW. In the year-so-far window: `avg_demand_growth_since_2019_pct` at the last whole year. Otherwise: `ytd_avg_demand_growth_since_2019_pct` at the newest year.
4. **The headline chart.** One bar a grid: W's growth row of each grid at that grid's own year read at; largest first, a grid with no row last and marked "not held"; the grid chosen is marked "shown below". A bar's hover: "ERCOT: +27.22 percent from 2019 to 2025".
5. **The table "Every grid".** One row a grid, in the page's order: W's MW row for 2019 and for the grid's year read at (the year is written beside the figure when it is not the chosen grid's), W's growth row, and for a month or an hour the change row.
6. **The second chart.** For G, one group a year, three bars: `avg_demand_growth_since_2019_pct`, `peak_demand_growth_since_2019_pct` and `ytd_avg_demand_growth_since_2019_pct` of that year; a year without a row has no bar. No figure is written on the bars: the three figures of a year are its hover ("ERCOT, 2025: average hour, whole year +27.22 percent; highest hour, whole year +12.16 percent; the year so far (January to October) +26.97 percent"). A series with no row for G (the peak, for the Lower 48) is not drawn.
7. **The third chart and the table year by year.** Every year G has W's MW row for: the MW; in `avg`, `peak` and `ytd` the growth row (2019 reads "base year"); in `avg` also `avg_demand_growth_yoy_pct`, `hours_used` and `hours_in_year`; in `ytd` also `ytd_hours_used` and `ytd_hours_in_window`. A month's table holds the newest year's month where the table has it (March 2026), with no growth: the table writes a month's growth on the last whole year's row only.

All three charts are the site's bar chart (`site/components/tool/GroupedBars.tsx`); the line of "The explorer" above that names `components/LineChart.tsx` for the third is out of date.

For the Lower 48 in the `peak` window the table holds no row: the three headline slots read "not held" (the third is the year so far), the third chart and the table year by year are not drawn, and a line says why.

### How a figure is written

MW and counts whole (half up), with separators. A percent to two decimals, always (session 7508: a whole percent was written "8" beside a bar's "8.00"). A growth, in percent or MW, with "+" before it when above zero. A figure the table does not hold reads "not held", with no unit beside it (session 7508). The page writes the table's own value; the replication recomputes each growth from the MW rows (rule 6 below) and finds the same value for all 770 growth figures the page can show.

### The rule in full

The sections "Input", "Which hours are used" and "The rows" above and `eia930_demand_growth.md` state the rule. Recomputing the table from EIA's workbooks from those words alone (session 7508, `replication/demand_growth/from_hourly.py`) needed four things they do not say; they are stated here.

1. An hour is dated by its start: EIA's "UTC time" is the hour's end, and one hour is taken off.
2. California: an hour whose start is from 2023-10-31T23:00Z to 2025-12-02T22:00Z is read one hour earlier. **Not said before:** the hour moved onto 2023-10-31T22:00Z meets the hour EIA wrote there; EIA's own hour stays and the moved one is dropped (found by trial: the other reading differs from the table on five rows of 2023). 2025-12-02T22:00Z is left empty.
3. An hour is used when it is held, above zero, within 25 percent of the median of those of the two hours before and the two hours after that are held and above zero (a neighbour that is blank or not above zero drops out and no further hour takes its place), and from a third of to three times the area's median hour. **Not said before:** "within 25 percent" is of the median (the hour less the median, over the median, at most 0.25 either way), and the test is run once on EIA's hours as written, not again on what is left.
4. Years, months and hours of the day are local clock time (Central for ERCO, MISO, SWPP; Pacific for CISO; Eastern for PJM, NYIS, ISNE, US48). A whole year is written at 95 percent of its hours used, a month at 95 percent, a month's hour of the day at 90 percent; an hour of the day over the year has no threshold of its own.
5. The year to date is 1 January to the end of the header's month, for every year, with the same 95 percent.
6. **Not said before:** a growth is computed from the means and peaks as the table writes them (MW to one decimal; a peak whole): percent to two decimals, a change in MW to one decimal. A peak's `x_at` is the first hour of the highest value.

### The replication

`replication/demand_growth/`, written from this note:

- `replicate.py`: every slot of text of every view, from the table alone (`table_rows.csv`: the 3,380 rows the page reads, as held on 16 November 2026), set beside the page drawn with the site's own code (`site/scripts/demand-growth-figures.mjs`). As run: "/explore/demand-growth: 35936 of 35936 slots of text on 315 views equal the replication's (3275 distinct checked figures; 770 of 770 growth figures recomputed from the MW rows)". Before the session's four fixes, 2,237 slots differed.
- `from_hourly.py` (with `extract_hours.py`): the table's rows from EIA's hourly demand, all eight areas, every year. As run on EIA's workbooks of 3 October 2026 (the newest on the code machine): "24060 of 24062 rows of 24116 equal the table's; 51 rows need hours after the workbooks' last (39 equal from EIA's hourly route); 3 not recomputed". The two that differ are the Lower 48's August and September 2026 (592,625.6 and 541,210.6 MW from the workbook of 3 October; 592,629.3 and 541,551.6 in the table, built from the workbook of 5 November): EIA revised its hours between the two. The 54 rows that need the hours of 4 to 31 October 2026 (each area's year so far of 2026 and its October) wait for the data machine, which holds the workbooks of 5 November (a data request row of session 7508). The hours left out since 2019 are those of the table "As built" above: 38 of CAISO, 7 of PJM, 2 of SPP, 1 of the Lower 48, 12 hours of zero of NYISO.
- `replicate.do`: the five headline figures in Stata, the expected values at its top.

### What published figures stand against (read 16 November 2026)

Each host's robots file and terms were read before its first request; none forbids the path asked. `ercot.com` was not asked (its robots file disallows the paths its documents are served from). The percents marked computed are session 7508's arithmetic on the publisher's cells. No figure of ours was adjusted.

| Ours | Published | Publisher, document, date | Difference, and why |
|---|---|---|---|
| Lower 48, average demand, 2019 to 2025: +7.03 percent | +7.05 percent (computed: 3,811,150 to 4,079,909 thousand MWh) | EIA, Electric Power Monthly, data for August 2026, table 5.1, sales to ultimate customers, all sectors | 0.02 points. Another measure (sales to customers in 50 states, not demand at the Lower 48's grid), from another EIA form (EIA-861M, not EIA-930) |
| Lower 48, 2024 to 2025: +2.73 percent | +2.63 percent sales (computed, the same table); generation +2.7 percent (computed: 4,309 to 4,425 billion kWh) | The same; EIA, Short-Term Energy Outlook, November 2026 (10 November 2026), table 7a | 0.10 and 0.0 points |
| Lower 48, January to August 2026 on the same months of 2025: +2.53 percent (computed from the monthly rows); the page's year so far, January to October, on 2019: +10.24 | Sales, January to August: +1.55 percent on 2025 (2,766,883 to 2,809,886), +9.46 on 2019 (computed) | EIA, Electric Power Monthly, table 5.1; by state, `eia_retail_sales_monthly` (EIA-861M) as held 5 November 2026 | Demand at the grid ran about 1 point ahead of sales in 2026. Not established why (sales are billed and reported later than the hours they cover; the page's window also runs two months further) |
| ERCOT, average demand, 2019 to 2025: +27.22 percent; 2024 to 2025: +5.57 | Texas retail sales: +24.20 percent; +5.51 (computed) | EIA, Form EIA-861M by state, `eia_retail_sales_monthly` | 3.0 points over six years, 0.06 on the year. ERCOT is not all of Texas, and sales leave out losses |
| NYISO: -2.73 percent; ISO-NE: -2.54; CAISO: +4.45 (2019 to 2025) | New York sales -1.26; New England +0.14; California -2.96 (computed) | The same | 1.5, 2.7 and 7.4 points. California's two figures have opposite signs: CAISO is not all of California, and no cause is established here (a row of the faults file) |
| Highest hour of each grid, 14 figures: the records before 2026 of ERCOT (85,544 MW, 20 August 2024), PJM (160,560, 23 June 2025), SPP (56,010, 21 August 2023), CAISO (51,104, 6 September 2022), ISO-NE (25,898), NYISO (31,857), and the seven highest hours of 2026 (ERCOT 91,075, 22 July; PJM 162,648, 2 July; SPP 57,964; CAISO 49,959; ISO-NE 25,289; NYISO 31,097; MISO 121,514) | 85.5, 160.6, 56.0, 51.1, 25.9, 31.9 GW; 91.1, 162.6, 58.0, 50.0, 25.3, 31.1, 121.5 GW, the same days | EIA, Today in Energy, "PJM, ERCOT, and SWPP all set peak load records this summer", 15 October 2026 | None at EIA's rounding, 14 of 14. EIA reads the same form; this checks the hours used and the screen, not the form (the 2026 peaks are `ytd_peak_demand_mw`, which the page does not draw) |
| PJM, highest hour: 152,315 MW (19 July 2019, the hour to 18:00) and 160,560 MW (23 June 2025, the hour to 18:00): +5.41 percent | Unrestricted peak 151,302 MW and 160,709 MW, the same days and hours: +6.22 percent (computed); metered 2025: 159,660 MW | PJM, 2026 PJM Load Forecast Report, 14 January 2026, tables F-1 and B-1 | +0.7 percent in 2019, -0.1 in 2025. EIA's balancing authority demand, not PJM's own unrestricted load (which adds back load it reduced) |
| PJM, average demand 2019 to 2024: +1.57 percent (800,260 to 815,087 GWh as mean MW times the year's hours) | Net energy 785,209 to 797,331 GWh: +1.54 percent (computed) | The same, table F-2 (its last year is 2024) | 0.03 points on the growth; our level is 1.9 to 2.2 percent above PJM's net energy |
| CAISO, highest hour: 43,849 MW (15 August 2019, from 17:00) and 43,860 MW (21 August 2025, from 18:00): +0.03 percent | 44,301 MW (15 August 2019, 17:50) and 44,506 MW (21 August 2025, 18:07): +0.46 percent (computed) | CAISO, California ISO Peak Load History, January 2026 | -1.0 and -1.5 percent: an hour's average against an instant, the same evenings |
| No forecast is held. For scale: the Lower 48 grew 1.14 percent a year from 2019 to 2025, ERCOT 4.09, PJM 0.88 (computed) | US sales +2.2 percent in 2026 and +1.5 in 2027 (computed from table 7b). PJM: summer peak +3.6 percent a year and net energy +5.3 percent a year over ten years. North America: summer peak "over 224 GW" higher in ten years. US: peak demand +166 GW in five years, "a 3.7% annual rate" | EIA, Short-Term Energy Outlook, November 2026. PJM, 2026 Load Forecast Report, page 6. NERC, 2025 Long-Term Reliability Assessment, January 2026, page 25. Grid Strategies, "Power Demand Forecasts Revised Up for Third Year Running, Led by Data Centers", November 2025, pages 3 and 22 | Nothing of ours stands against a forecast. The published forecasts are several times the growth metered since 2019 |

Nothing published stands against: a month's or an hour's growth by grid (the 36 windows `m01` to `h23`), the hours used, MISO's and SPP's average demand growth, and ERCOT's own count of its peak (its site was not asked; the figure "85,508 MW" in "The rows" above has no document named, and it is not on the page).

### What the tool does not hold

What "What the table does not hold" above lists, and: any forecast; the subregions and the planning areas (their own tables and notes); a second grid or a second window side by side on one view (the table "Every grid" is the comparison across grids; two windows are two addresses).

### The decisions on the page

`site/app/explore/demand-growth/Decisions.tsx`, drawn at the foot of every view: 16 choices, each with its default and its source on hover. The page computes nothing (but the CAISO view's section on the batteries' charging), so none is editable in place.

| Key | The choice | Default |
|---|---|---|
| `base-year` | growth is measured from 2019 | 2019 |
| `weather` | weather is not removed | as metered |
| `demand-series` | EIA's adjusted demand of the balancing authority; the Lower 48's demand | EIA-930 |
| `hours-used` | an hour is used when held, above zero, within 25 percent of its neighbours' median and inside the range | 25 percent |
| `whole-year` | a year and a month are written at 95 percent of their hours | 95 percent |
| `local-time` | the grid's own clock time | Central, Pacific, Eastern |
| `average-hour` | average demand is the mean of the hours used | the mean, MW |
| `peak-hour` | peak demand is the highest used hour, an hour's average | the hourly average |
| `lower-48-peak` | no peak for the Lower 48 | none |
| `year-so-far` | 1 January to the end of the last whole month, on the same months of 2019 | the header's month |
| `last-whole-year` | a month's or an hour's growth is read at the last whole year | the last whole year |
| `california-hours` | California's hours of November 2023 to 2 December 2025 are read one hour earlier | one hour |
| `areas` | eight areas; a balancing authority is not a state | the seven operators and the Lower 48 |
| `against-sales` | demand at the grid is not sales to customers | EIA's retail sales stated beside it |
| `opening` | the page opens on ERCOT and the whole year's average hour | ERCOT, `avg` |
| `as-written` | every figure is one row, MW whole, percent to two decimals, signed | no arithmetic |

### For the owner's ruling (each with the default taken)

1. A month the newest year already holds (March 2026) shows its MW and no growth, because the table writes a month's growth on the last whole year's row only. Default: left as it is, and said in the decisions.
2. California: CAISO's demand grew 4.45 percent from 2019 to 2025 while California's retail sales fell 2.96 percent. Default: both are stated in the decisions block; no figure changed; the data machine is asked to look at EIA's California demand series. Decided by chain 795 on 29 November 2026 (ranked entry 101): the CAISO view adds growth without the batteries' charging beside the table's, for the windows held; the headline does not move.
3. The grey lines under the charts, the sections and the headline numbers, and the freshness line's second sentence, are drawn grey by files every tool or every explorer shares. Default: not changed here.
4. The page compares grids in its table and chart; it has no second window beside the first. Default: not built.
5. PJM's Load Forecast Report is printed "For Public Use" on every page and linked from PJM's public page, while the file's own properties carry a label "Confidential - PJM Personnel Only". Default: its figures are cited.

## Read as its reader (session 7517, 16 November 2026)

Part B of chain 304 read the explorer as an AI lab's energy lead sizing a 300 MW site would (`docs/reviews/demand-growth-read-2026-11-16.md`, 12 rows). This section states what that read added to the page, by the same rules as the section above, which it completes and does not replace. The replication's lines above are as run by session 7508; the line as run after this session is at the end.

### Two figures added, one line changed

- **Figure 3a, the peak window only: the newest year's highest hour so far.** Under the three headlines, one line: `ytd_peak_demand_mw` of G at its newest year, in MW; `ytd_peak_demand_growth_since_2019_pct` of the same year, in percent; and `ytd_peak_demand_mw` of G for 2019, in MW. As drawn for PJM: "The highest hour of 2026 so far (January to October): 162,648 MW, +6.78 percent on the highest hour of the same months of 2019 (152,315 MW)." The line is not drawn where the table holds no such row (the Lower 48, which has no peak). The peak window reads these two variables beside its others; no other window does. The growth is computed from the two MW rows as rule 6 says (the replication recomputes it: 7 more growth figures, 777 in all). Before this, the record PJM set on 2 July 2026 and ERCOT's of 22 July 2026 were in the table and on `/demand`, and not on the explorer.
- **The second headline in the year-so-far window.** The line under it reads "2019, January to October: 91,744 MW", as the first headline's line does; it read "2019: 91,744 MW", which is not PJM's 2019 (91,354 MW over the whole year). The same column of the table "Every grid" is headed "2019, January to October, MW" in that window.
- **Where a forecast is held.** A line at the foot says the table holds no forecast and links the All grids tab of the datacenter cost page (`/cost-of-power?view=allgrids`), whose Headroom column draws ERCOT's firm peak for the coming summers (`ercot_cdr_reserve_margins`), CAISO's forecast peak (`iso_reserve_margin_reports`) and the revision of each operator's FERC Form 714 forecast (`ferc714_forecast_growth`). Its tip says how that tab's demand growth differs from this page's. No figure of those tables is drawn here.

### Three pages, one table

`/demand` reads `site/data/demand_growth.json`: all 24,116 values of that file equal the table's rows as held on 16 November 2026, so the two pages cannot differ on a figure both draw. The All grids tab reads the same file and computes one figure of its own from it: the mean demand of the last twelve months the file holds over the twelve before, each month weighted by its hours (`site/lib/siting.ts`, `demandGrowth`). That is a different period from this page's "on the year before" (`avg_demand_growth_yoy_pct`, one calendar year over the one before), and the two differ for the same grid:

| Grid | This page, 2025 on 2024, percent | All grids, November 2025 to October 2026 on the twelve months before, percent |
|---|---|---|
| ERCOT | +5.57 | +5.21 |
| PJM | +3.73 | +4.04 |
| CAISO | +0.24 | +5.18 |
| MISO | +2.96 | +2.76 |
| SPP | +3.55 | +5.01 |
| NYISO | +0.71 | +0.43 |
| ISO-NE | +1.02 | +2.78 |

The tab's peak of the last whole year (`grid_peak_vs_capacity`) is this table's `peak_demand_mw` of 2025 for all seven grids. `/datacenters` draws no figure of this table.

### California: the batteries' charging inside EIA's demand

Session 7508 found that CAISO's demand here grew 4.45 percent from 2019 to 2025 while California's retail sales fell 2.96 percent. Session 7512 found that EIA-930's demand for California counts the power the grid's batteries take to charge, and CAISO's own supply by fuel does not. This session put the two together, on the rows this machine holds (`replication/demand_growth/california_charging.py`, on `california_rows.csv` beside it):

1. A month's demand by EIA is this table's `avg_demand_mw_mMM` for `eia930:CISO`.
2. A month's charging is, on that month's average day by CAISO's own data (`shoulder_hours_monthly`, `iso:caiso_own`, `avg_battery_mw_hHH`), the sum over the hours whose figure is below zero, sign turned, divided by 24: MW on average. It is held from June 2025 (16 months, to September 2026).
3. A window of months is the mean of its months, each weighted by its days; growth is against the same months of 2019 by EIA; "less the charging" takes the charging off the newer year only. The charging of 2019 is not held: the fleet was 186 MW at the end of 2019 and 15,760 MW in December 2025 (`fleet_mw`).
4. Retail sales are the sum of the window's months (`eia_retail_sales_monthly`, `eia:retail_sales:CA:ALL`), against the same months of 2019.

| Window | Demand, on the same months of 2019 | The charging, MW | Demand less the charging | CAISO's own demand, on EIA's 2019 | Retail sales |
|---|---|---|---|---|---|
| June to December 2025 | +2.81 percent (26,383 to 27,124 MW) | 1,690 | -3.60 percent | -3.25 percent | -2.28 percent |
| January to August 2026 | +10.75 percent (24,282 to 26,893 MW) | 2,114 | +2.05 percent | +2.13 percent | -2.90 percent |

EIA's demand less CAISO's own is the charging to within 300 MW in 14 of the 16 months held. So: in the second half of 2025 the charging is more than all of the growth, and demand without it fell, as sales did, the two 1.3 points apart. In 2026 the charging is 81 percent of the growth and does not close the gap: 5 points are left. Two months carry most of what is left: March (EIA's March 2019 is 19,536 MW, under every later March the table holds by 9.6 percent or more and 11 percent under February and April of 2019, so March 2026 reads +26.56 percent, +15.55 without the charging; a data request of session 7517) and August 2026 (+12.63 percent, +5.10 without the charging). The whole year 2025 cannot be split this way: the charging of January to May 2025 is not held. The page's own hour windows show the same thing from the other side: from 2019 to 2025 CAISO's demand grew 11 to 14 percent at 08:00 to 11:00, when the fleet charges, and fell at 15:00 to 20:00.

The page's figure stays the table's (+4.45 percent): the decisions' line on sales states the charging beside it, with these figures, and the line on the demand series says that California's counts the charging.

**Both figures on the page (decided by chain 795 on 29 November 2026, ranked entry 101).** The CAISO view carries a section, "California: growth with and without the batteries' charging", drawn by `chargingWindows` in `site/lib/explore/demandgrowth.ts` by rules 1 to 3 above: for each of the two newest years, the first run of months that both this table and CAISO's own data hold, with 2019's demand, the year's, the charging, the growth and the growth less the charging. On the rows as held on 16 November 2026 the two windows are June to December 2025 (+2.81 percent, -3.60 without the charging) and January to September 2026 (+10.23, +1.69); the second gains a month as both tables do. No whole year was given without the charging until chain 1010 (29 December 2026, the next heading), and the page's headline stays +4.45 percent. Retail sales agree with the first window and not with the second: -2.28 percent beside -3.60, and for January to August 2026 (the months sales are held) -2.90 beside +2.05. So sales support the figure without the charging for 2025 and neither figure for 2026, and the section says so under its table. Which demand the headline should stand on stays the owner's.

### California: the whole years without the batteries' charging (chain 1010, 29 December 2026)

The section above said the whole year 2025 could not be split, because the months' table of CAISO's own data starts in June 2025. CAISO's hourly supply by fuel is held from June 2018 (`caiso_fuel_supply_history` to May 2025, `caiso_fuel_supply` from June 2025), so every whole year can be:

1. An hour's charging is the batteries' figure of that hour where it is below zero, sign turned, and zero in every other hour held (the column is positive when the batteries discharge).
2. A year's charging is the mean over the hours of the Pacific calendar year that the two tables hold. A day CAISO's file is short of is in neither table, so a year holds fewer than all its hours (8,712 of 8,760 in 2025, 8,520 of 8,760 in 2019); a year under 95 of 100 of its hours is not used, the rule this table has for a whole year. Nothing is filled.
3. Growth without the charging takes each year's charging off that year and 2019's off 2019: with D the year's `avg_demand_mw` and C its charging, 100 x ((D - C) of the year / (D - C) of 2019 - 1). (The windows of months above take it off the newer year only, since their source does not hold 2019.)

| Year | Demand, MW | The charging, MW | Growth since 2019 | Without the charging |
|---|---|---|---|---|
| 2019 | 24,475.8 | 8.6 | the base year | the base year |
| 2020 | 24,816.6 | 9.2 | +1.39 percent | +1.39 percent |
| 2021 | 25,021.2 | 103.5 | +2.23 | +1.84 |
| 2022 | 25,532.2 | 196.4 | +4.32 | +3.55 |
| 2023 | 24,905.8 | 507.8 | +1.76 | -0.28 |
| 2024 | 25,505.1 | 1,075.7 | +4.21 | -0.15 |
| 2025 | 25,565.1 | 1,621.3 | +4.45 | -2.14 |

The charging is counted by a small script that reads the two tables and writes the site's copy of the seven means; the pages work the last column out from that file and from this table's copy, so no figure is typed. `/demand` keeps +4.45 percent as California's headline and prints beside it, in the summary and in the ranking, "Without the power its batteries draw to charge: -2.14 percent."; the explorer's CAISO view draws the table above under its two windows of months. California's retail sales fell 2.96 percent over the same years (the section above). The table itself does not carry the figure yet: its builder is to (needs rebuild). Test: `tests/test_c1010_eco01.py`.

### The replication after this session

`replicate.py` writes the new line from this section's words and the second headline's line with its months. As run on 16 November 2026 on the page drawn with the site's own code: "/explore/demand-growth: 35943 of 35943 slots of text on 315 views equal the replication's (3296 distinct checked figures; 777 of 777 growth figures recomputed from the MW rows)". `california_charging.py` prints the two windows above; `tests/test_session7517_demand_growth_read.py` holds the decisions' words to it.

## The whole country (session 8420, 19 November 2026)

`/demand` has a fourth view, "The whole country" (`/demand?view=country`, with `?a=`, `?b=`, `?days=`, `?figure=` and `?year=`), in review like the rest of the page. The three views before it draw seven grids and the Lower 48; this one draws any of EIA's thirteen regions of the lower 48 (California, Carolinas, Central, Florida, Mid-Atlantic, Midwest, New England, Northwest, New York, Southeast, Southwest, Tennessee, Texas) and any balancing authority that files Form EIA-930, two places side by side. Six of the regions were on no page before: the Southeast, Florida, the Carolinas, Tennessee, the Northwest and the Southwest (none of the seven grids is in them). Nothing the other views draw changed: outside the new tab in the row of tabs, each of 50 addresses of the page is byte for byte what it was (`site/scripts/test-demand-pin.mjs`).

- **What it reads.** The data machine's page files under `site/data/regions/`, in the form of the contract [`docs/state/page_files_regions.md`](../state/page_files_regions.md) (its sections 2 and 3): `index.json` (the regions, the balancing authorities and which region each is in), `demand/<region>.json` and `demand/ba/<code>.json`. A place's file holds a daily series (the day's demand in MWh, its highest hour and when, the hours used), a `growth` object with the year rows of this note's table for that place (the same measures, the same names, the same screen of hours as "Which hours are used" above) and, for a region, a `weather` object in the form of one grid of [demand growth with the weather taken out](demand_weather.md). A region's hourly demand is the sum of its balancing authorities that file demand, written for an hour only when every one of them holds it; generation-only authorities file none.
- **Until a file is on the site** its place reads "not built yet" and draws no figure; without the index the two lists offer the thirteen regions, and a balancing authority can still be named in the address (`a=ba-tva`). A file that cannot be read as JSON is treated the same way. A generation-only authority reads "not held", with why. No value is filled, interpolated or scaled: a figure a file does not hold reads "not held" with why on hover.
- **What it draws**, each for place A and place B. *Demand by day*: the day's highest hour and its average, on the site's time chart (it answers the mouse and turns into a table); a table of the days drawn; the newest seven days. *Year by year*: the as-metered view's chart of the years and its table, one row a place and year. *Where the growth is*: the as-metered view's chart by month and hour, the largest and smallest cell, and the change by month and by hour. *With the weather taken out*: the weather view's chart and table for the regions chosen, with its check on years left out of the fit. The charts are the page's own (`site/components/demand/Growth.tsx`, moved out of the page file unchanged so both views draw them; `Weather.tsx`), and the figures are read with the page's own functions (`site/lib/demandgrowth.ts`, `site/lib/demandweather.ts`).
- **What it computes** (`site/lib/countrydemand.ts`): three things, each from a file's daily series. A day's average is its MWh over the hours used (23 or 25 when the clocks change), only where the file holds both. The days of most and of least demand are taken among the days drawn that hold a whole day's demand. The highest hour is the highest of the days' highest hours. Every other figure is the file's, as written.
- **A region beside its grid.** Where a region covers nearly the ground of one of the seven grids (Texas and ERCOT, New York and NYISO, New England and ISO-NE, the Mid-Atlantic and PJM) its file carries an `alike` object: both averages for each year, their difference, and one sentence on why they differ. The view shows the two figures side by side with that sentence, in the data machine's own words, as the hover of each difference (the file writes it as a clause; the view gives it a capital and a full stop and changes no word). The difference is the region's average less the grid's, as a percent of the grid's. Under the table the view says in how many of the years held the two differ, or that they are equal in each. Both figures stand; neither is corrected to the other. A link draws the region beside the grid as two places.
- **What it does not do.** No estimate of any kind: no share of a place's demand met by imports, no ledger of regions that gave and took, no ranking of places. No weather view for a single balancing authority (the files hold it for regions only). No held figure is drawn: a file whose license line is not `public`, or that names a table the status file gives as "license needed", is drawn with every cell blank and "license needed" on hover.
- **Defaults**, each said on hover on the page. The places drawn first are Tennessee and the Carolinas (this page's own choice, session 8420; no publisher's default stands behind it). The days drawn are every day held; a year can be chosen. The newest days listed are seven. The weather figure is the year's energy in the last whole year held, as the weather view of the seven grids opens. The fit's years are the file's `train` line where it gives one, else the years its `holdout` is keyed by.
- **Held by** `site/scripts/test-demand-regions.mjs` (the view drawn from a fixture in the contract's form, `site/scripts/regions-fixture-demand.mjs`, whose values are made by a rule and are not data; the site's reader refuses a fixture in the site's own folder), `site/scripts/test-demand-pin.mjs` and `tests/test_session8420_demand_regions.py`. Not seen in a browser by the session that built it.
- **Every figure, in the view's order (session 8450).** The lines above did not say enough to recompute each figure; these do (the replication is written from them). They hold for a place whose file is on the site and public; a held place has no figure. A figure is written as the as-metered view writes one ("How a figure is written" above): MW and counts whole, a percent to two decimals, a growth with "+" above zero. Here also: a day's demand in GWh (1,000 MWh) to one decimal, and a percent of the weather view to one decimal, as that view writes it.
  1. *The summary of a place.* A whole year is a year of `growth.years` that holds `avg_demand_mw`. The first and the last whole year held give the two averages and, where both hold `peak_demand_mw`, the two highest hours. The two growths (`avg_demand_growth_since_2019_pct` and `peak_demand_growth_since_2019_pct` of the last whole year) are written only when the first whole year is the base year (`growth.base`). The year so far is `ytd_avg_demand_growth_since_2019_pct` of the newest year of `growth.years`, read when that year is after `growth.last_year`, holds `ytd_avg_demand_mw`, and `growth.ytd_through` names a month. A file with no `base`, no `last_year` or no whole year has no figure in the summary, in "Year by year" or in "Where the growth is".
  2. *Demand by day.* The days drawn are every position of `daily.days`, or those of the year chosen. The table counts them, and those among them whose `demand_mwh` is held. Most and least in a day: the largest and the smallest held `demand_mwh` among them. Highest hour: the largest held `peak_mw` among them. The chart has two points a day: `peak_mw`, and `demand_mwh` over `hours` where both are held and `hours` is above zero; its card and its table write a value of 100 or more whole and a smaller one to at most two decimals. The newest days: of the days named by the last seven positions of each drawn place's `daily.days`, the seven newest; for each of them a place's `demand_mwh` and `peak_mw` where its file holds them. Since session 8480 a day's `demand_mwh` counts as held only when the day's `hours` equals the number of hours that local day has in the file's `tz` (24, or 23 and 25 when the clocks change), or where the file gives no `tz` or no `hours`: this holds for the count of days held, most and least in a day, the chart's average point and the newest days. The data machine's builder writes a day as whole when every hour the record holds of it is used, so a day where the record begins or ends inside the local day can carry a `demand_mwh` on fewer hours (data request 328; on the files of 19 November 2026, LGEE's 1 July 2018 and MISO's 16 November 2026, each on 23 of 24 hours). The day's highest hour is still drawn.
  3. *Year by year.* One row a whole year: `avg_demand_mw`, `avg_demand_growth_since_2019_pct`, `avg_demand_growth_yoy_pct`, `peak_demand_mw`, `peak_demand_growth_since_2019_pct`, `hours_used`. A last row for the year so far, under the condition of line 1: `ytd_avg_demand_mw`, `ytd_avg_demand_growth_since_2019_pct`, `ytd_peak_demand_mw`, `ytd_peak_demand_growth_since_2019_pct`, `ytd_hours_used`. The chart of the years carries each whole year's average and highest hour as its hover. The hours left out are `screened.jumps`, `screened.not_positive` and `screened.blank`, written when the file holds all three.
  4. *Where the growth is.* On the row of `growth.last_year`: a cell for each month and hour whose `growth_pct_mMM_hHH` and `growth_mw_mMM_hHH` are both held, the two as its hover; the largest and the smallest cell by percent (the first in the order of months then hours where two are equal), each with its MW; a bar for each `growth_pct_mMM` and each `growth_pct_hHH` held.
  5. *With the weather taken out.* Drawn for a region whose `weather` names its fit's years (the last line of "Defaults" above). The years listed are those of `weather.years` of the places drawn. For the figure chosen (`energy`, `summer_peak`, `winter_peak` or `overnight_min`) and each year that holds it: `actual` in MW, `growth_pct`, `weather_pct`, `unexplained_pct`, and `uncertainty_pct` where it is a number. The chart draws one year, with the same four percents as its hovers: the year chosen, else the last whole year, which is `weather.newest` when `weather.through` is `12-31` and the newest year before it otherwise (with two regions: the larger `newest`, taken as partial when a region at that year stops before `12-31`). The check lists, for each of the fit's years of the first region drawn, `holdout[year][figure].unexplained_pct` of each region, then `fit.oos_mape_pct` and `fit.oos_daily_mape_pct`. The data machine's builder writes one list of fit years for every region, so the first region's are every region's.
  6. *A region beside its grid.* For each year of `alike.years`: `region_avg_demand_mw`, `grid_avg_demand_mw` and `difference_pct`, each where held. Under the table, over the years that hold both averages: in how many the two differ (their whole MW differ, or `difference_pct` is held and is not zero); when in none, how many such years there are.
  7. *The tables at the foot.* For each region, how many codes `regions[].bas` of the index holds; in the fold's title, how many balancing authorities the index lists.
- **Five faults fixed by the reader's read (session 8450).** The two lists of places are held to the width of the form (EIA's longest names of balancing authorities are wider than a phone's window). Each head of the check on the fit's years, and "Give or take", says its unit on hover. A balancing authority that is one of the seven grids carries a link to that grid's own view and a hover naming the two files: the page's own file of the seven grids and the file written for every balancing authority are built apart, both figures stand, and neither is corrected to the other. A place whose first whole year is not the base year has no growth in its summary, and the words "no growth since 2019" after the sentence say why on hover. The hover of "Which hours are used" says since when the hours left out are counted: 1 January of the base year.
- **The replication (session 8450).** `replication/demand/replicate_regions.py`, written from this section and the contract alone, recomputes every figure the view prints from the page files and sets it beside the figure the site's own code draws (`site/scripts/demand-regions-figures.mjs` writes those: each place alone, each year of days, each figure and year of the weather view, the view as it opens and each region beside its grid as two places; a chart's hovers and the points of the chart of days are figures too). A figure passes within half the last digit shown; a figure the rule gives that the page does not show fails, and so does one the page shows that the rule does not give. Run from `site/`: `node --import ./scripts/battery-awards-page-register.mjs scripts/demand-regions-figures.mjs <figures.json>`, then `python replication/demand/replicate_regions.py --figures <figures.json>`. While no place's file is on the site it says so and compares nothing. On the test's fixture: 19,191 of 19,191 over 166 views of 20 places. After the count it reads each file against itself and the contract (a growth against the two averages it is formed from, a region's difference from its grid, the days in order, a whole day against the hours of its local day, a year's hours and highest hour against its days') and sets each of the seven grids drawn as a balancing authority beside the as-metered view's file; what does not agree is a note for the data machine, not a failure of the page. The count on the real files, the Stata do-file's five headline figures and the cross-check against published figures are written when the files land ([`docs/reviews/demand-regions-read-2026-11-19.md`](../reviews/demand-regions-read-2026-11-19.md) says what waits and names the reader's five cases).
- **On the real files (session 8480).** The data machine's files landed on main on 19 November 2026 (commit `af1962719`; 13 regions and 58 balancing authorities, built that day between 12:01 and 12:03 UTC). The replication on them: **449,440 of 449,440 figures over 783 views of 71 places** (the tables at the foot 14 of 14; each place alone 438,962 over 71 views; the years of days 3,011 over 604; the weather figures 316 over 39; the weather years 42 over 64; the four regions beside their grids as two places 7,095 over 5). The files read against themselves: 2,563 of 2,565 checks agree; the two others are the two days of data request 328 above (LGEE, MISO), which the page does not count as whole. The seven grids drawn as balancing authorities beside the as-metered view's own file: 47 of 49 year averages equal; CAISO's 2023 and 2025 differ by 0.1 MW and 0.4 MW (24,905.9 against 24,905.8; 25,564.7 against 25,565.1), the two files being built apart (EIA's six-month files here, the authority's own workbook there). Both stand.
- **Faults fixed by the read on the real files (session 8480)**, each held by `site/scripts/test-demand-regions.mjs`: the authorities across the border that the index names for the trade files (they file no Form EIA-930) leave the two lists and the table of the lower 48; the "no" under Finding where no year left out gives an uncertainty says why; a day on fewer hours than its local day is not counted as whole (above); a blank weather figure says the builder's rule (at least 95 percent of the hours, or days for the overnight minimum, hold both demand and weather), that `region_weather_hourly` holds 80 to 99 percent of each region's hours (`docs/methods/regions_pages.md`), and how many years of that figure the file holds; a region's hover names an authority of its sum that EIA gives as retired, with its date (the Southeast's AEC, 2021-09-01); the year so far is named by its year and months in a hover, never by the file's key; the head of the newest days says EIA revises its hourly values and the file holds them as of its build (`docs/methods/eia930_all_demand.md`); an authority's weather hover names the region whose file holds the view; a region with no whole base year says its hour rule and on how many days of that year the file holds a whole day's demand; the region's hour rule and the screen of hours say their default and whose rule each is.
- **What the real files leave blank (session 8480; not the page's to fill).** Of the 256 places for a figure in the thirteen regions' weather objects (four figures for each year each object lists, from 2022), 53 hold one: the Southeast holds none, Tennessee three, Texas one. Florida holds no whole 2019 (its hour needs all ten authorities, and Seminole Electric Cooperative's 2019 holds 1,835 used hours), so its growth since 2019 is not written. Both are data request rows of session 8480.
- **The Stata do-file (session 8480).** `replication/demand/replicate_regions.do` rebuilds five headline figures from `eia930_ba_demand_hourly` with the rules above (the sum of a region's active authorities, the screen, the local year): Tennessee's average of 2025, 19,490.4 MW (+7.15 percent on 2019's 18,189.5); Tennessee's highest hour of 2025, 35,086 MW (the hour from 13:00 UTC on 22 January 2025); the Carolinas' average of 2025, 26,272.4 MW; Texas's average of 2025, 55,717.2 MW, equal to ERCOT's as an authority; the Southeast's average of 2025, 27,554.2 MW (-0.76 percent on 2019's 27,763.9). The Southeast's summer peak of 2025 with the weather taken out, named first, is not held in the file and is not in the do-file. Stata is not installed on the machine that wrote it; it has not been run.
- **Against published figures (session 8480).** ERCOT's own records ("ERCOT Yearly Peak Demand Records", www.ercot.com) stand 0.09 to 0.39 percent above the page's highest hours of 2019, 2023 and 2026 (ERCOT's settled load for the full hour against the demand the authority reports to EIA-930); EIA's Today in Energy (15 October and 3 August 2026) gives the same hours as the page to its rounding. The Salt River Project's own records stand 1.8 and 2.8 percent below the page's highest hours of 2024 and 2025 on the same days (its customers' load against the authority's area), and 12.07 percent below its 2023 figure, 9,283 MW at 14:00 on 22 July 2023, which looks like a faulty hour that passes the screen (a data request). The Tennessee Valley Authority's, Duke Energy's and Arizona Public Service's hosts refused the reader; no published figure was found for Tennessee, the Carolinas, the Southeast or Florida. No figure was adjusted. The hosts' robots and terms and the table are in [`docs/reviews/demand-regions-read-2026-11-19.md`](../reviews/demand-regions-read-2026-11-19.md).
