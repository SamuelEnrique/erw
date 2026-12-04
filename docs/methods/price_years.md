# The price years: what each economics page's figure is under every window of years held

Tables: `price_years_by_window`

One derived table, `price_years_by_window`, built by `warehouse/derived/price_years.py` (session 357, the chain of
20 October 2026). No request is made. It answers the first weakness each economics pack ranks (section 6, item 1,
"the years ahead"): every page prices its project on the last twelve months, and a reader could not see what the same
project would have earned, or the same load paid, under any other year held, or an average of years, without the page
computing it.

**Its name.** The chain's prompt calls it `price_years`; the validator's rule for a series table needs three parts in
the name (`docs/datastandard.md`, "File naming"), so the table is `price_years_by_window`. Everything else in this
note calls it the price years.

**What this note describes (session 12213, 4 December 2026).** The datacenter's rows: What a datacenter pays,
`/cost-of-power`. The table also holds the rows of two other tools whose pages are in review; under the owner's
ruling of 4 December 2026 this note does not name them, and their configurations, figures and reads are described in
a note kept with those pages. The table itself is unchanged.

## The table's shape (written before the table, for the code machine)

Shape: `series` (`docs/datastandard.md` v0). One row per tool, grid, price point, configuration and window. Partition
column `market` (the grid id). Key `(entity, variable, ts_utc)`.

| Column | What it holds |
|---|---|
| `entity` | the price point the page reads, `<grid>:<hub or region>` as the page's own table names it: for the datacenter every region the page offers (`ercot:LZ_NORTH`, `ercot:HB_WEST`, `caiso:TH_NP15_GEN-APND`, ...) |
| `variable` | `<tool>_<configuration>_<window>`, the three parts below joined by `_` |
| `ts_utc` | the window's first month, the first day of the grid's local month at `00:00:00Z` (the tools' monthly tables' convention, Decision 11) |
| `value` | the figure, in `unit` (below). Never empty: a window the page cannot price has no row |
| `unit` | `USD/MWh` for the datacenter (what the load paid per MWh it consumed); `USD/kW-year` for the two other tools' rows |
| `freq` | `P<n>M`: the calendar months from the window's first month to its last, both included |
| `geo`, `market`, `node` | the grid's state code(s), the grid id (`ercot`, `caiso`, `spp`), the hub or region name as the page writes it |
| `source`, `source_url`, `retrieved_at`, `vintage` | `erw:price_years`, this note's address, when the table was built; `vintage` empty |
| `x_tool` | `datacenter` (What a datacenter pays, `/cost-of-power`), or the id of one of the two other tools, pages in review |
| `x_grid` | the grid id, as `market` |
| `x_config` | the configuration (below) |
| `x_window` | the window id (below) |
| `x_window_kind` | `year`, `last_12`, `avg_3y`, `avg_7y`, `all`, `all_less` |
| `x_left_out` | the stress events taken out, their ids joined by `+`, or `none` |
| `x_from`, `x_to` | the window's first and last month, `YYYY-MM` |
| `x_months` | the months counted: the months the page's own rule holds inside the window (a datacenter month complete from 95 percent of its hours; the other tools' rules are in their note) |
| `x_complete` | `true` when the window is whole by the page's rule (a calendar year with all twelve months counted; every other window is written only when whole, so `true`); `false` for a calendar year held in part (the year the data begin, and the running year) |

### The datacenter's configurations

| Tool | Grids | Configurations (`x_config`) | The page's figure |
|---|---|---|---|
| `datacenter` | ERCOT (fourteen regions: eight load zones, six hubs), CAISO (three), SPP (two) | `<run>_<market>`: `flat_rt`, `hours_rt`, `share_rt`, `shift_rt`, `flat_da`, `hours_da`, `share_da`, `shift_da` at the page's defaults (off in 100 hours a year; off in 5 percent of hours; 20 percent of each day's energy shifted) | what the load paid per MWh it consumed; a flexible load under the page's rule, decided from day-ahead prices (`lib/datacenter.ts`, `monthsRuled(..., "forecast")`), which is the page's own figure |

NYISO, ISO-NE and MISO are not in the table: from 21 October 2026 their rows read "license needed"
(`warehouse/metadata/license_status.csv`), and MISO's pulls are paused. PJM's prices are licensed and are never here.
A grid joins the table when its license allows it.

### The windows

| `x_window` | `x_window_kind` | What it is |
|---|---|---|
| `year_<YYYY>` | `year` | one calendar year, every year with a month counted; `x_complete` says whether all twelve are |
| `last_12` | `last_12` | the page's own last twelve months (each page's `lastTwelve`): the page's default and the figure its headline shows today |
| `avg_3y` | `avg_3y` | the last three full calendar years held, averaged a year (written only when all three are full) |
| `avg_7y` | `avg_7y` | the last seven full calendar years held, averaged a year (written only when all seven are full: on 20 October 2026, ERCOT for every tool, and the datacenter's day-ahead load at SPP's South hub, held from 2019) |
| `all` | `all` | the whole span held, by the page's own rule: for the datacenter, every complete month |
| `all_less_<event>` | `all_less` | `all` with one stress event's days taken out of the months they fall in (`x_left_out` names it) |
| `all_less_events` | `all_less` | `all` with every stress event of the grid taken out |

The stress events are read from the stress days table of a page in review: ERCOT `uri_2021`, `elliott_2022`,
`ercot_heat_2023`; CAISO's events made by rule from its own system-wide notices (`caiso_notices_<YYYYMMDD>`). SPP has
none. A variable then reads, for example, `datacenter_flat_rt_last_12`, `datacenter_flat_rt_all_less_uri_2021`.

How a page reads it: the row whose `entity`, `x_tool`, `x_config` and `x_window` match; the figure is `value`, the
months counted `x_months`, the span `x_from` to `x_to`. A window without a row is not held for that configuration: the
page says so and shows no number.

## How it is computed (session 357)

`warehouse/derived/price_years.py` reads the rows each page reads (for the datacenter, the committed year files
below) and hands them to `site/scripts/price-years.mjs`, which imports the pages' own modules and runs them. For the
datacenter:

- **datacenter**: `monthsRuled(files, region, buy, x, "forecast")`, `years`, `lastTwelve`, `span`
  (`lib/datacenter.ts`) over `site/data/datacenter/<grid>_<year>.json`, the page's own figure for a flexible load (the
  rule decided from day-ahead prices) and the flat load's. A left-out event takes the event days' hours out of the
  complete months' sums: each hour's price times the load's weight in it, and the weight, as the page's own run set
  them (`Ruled.prices`, `Ruled.weights`); the run is not redone without the days, so a flexible load's yearly budget of
  hours off is as the page spent it. The event days are those of the stress days table named above, by the grid's
  local date; the datacenter counts hours in standard time.

The page's last twelve months is the default window, and the run fails unless every one of them equals the page's
own figure to half a cent: the datacenter's (the main region, flat, real time) against `span(lastTwelve())`; the other
tools' proofs are in their note. The proofs are written into the table's header.

## The first build (20 October 2026)

2,754 rows: datacenter 2,412, the two other tools 342. 45 proofs, all equal. Figures the packs quote, read from the
table: the datacenter's flat load at `LZ_NORTH` 33.73 over the last twelve months, from 21.68 (2016) to 150.61
(2021), 43.00 over every complete month held and 33.16 without Uri's days.

    python warehouse/lock.py run --task price-years -- <python> warehouse/derived/price_years.py --live
