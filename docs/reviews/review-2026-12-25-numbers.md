# The numbers a visitor will read on 4 January

For Samuel. Chain 1003, from 25 December 2026. Internal. Nothing was landed; each mend is a row for window 1.


**So far: 3 read. Right: 0. Right with a named mend: 3. Do not open: 0.**

## One line a page

| Page | Verdict | Why |
|---|---|---|
| `/curtailment` | **Right with a named mend** | The California share is said to cover January to November and covers January to October (C1003-1); SPP's western area: a reason that is not true (C1003-2); Texas, "the last 88 days" are 88 of 97 (C1003-3) |
| `/storage` | **Right with a named mend** | The owners tab is two inventories old, under the words "Operating MW today" (C1003-7); Early batteries: energy called unreported that EIA reports (C1003-8); "The last 24 hours": California's line holds 8 of them (C1003-9) |
| `/board` | **Right with a named mend** | Texas power on the price board is a day behind, against the board's own week table (C1003-11); The data machine still holds the closed-day gas prices, and could bring them back (C1003-12); World Bank prices stop at September and are not marked old (C1003-13) |

## The faults, worst first

### A main figure or sentence is wrong (1)

**C1003-11. Texas power on the price board is a day behind, against the board's own week table** (`/board`)

- It says: ERCOT day-ahead 27.88, 24 December, day +13.36; spark spread 8.98
- Right: 9.37 for 25 December, day -18.51, spark spread -9.53; the tables held it an hour before the build and the page's own week table prints 9.37. 62 daily power rows are behind.
- Cause: `page_keep.py:84` keeps the old row whenever the runner's history is shorter, and `:138` then holds Henry Hub and every spark and heat row to it. ERCOT was behind in all seven builds checked since 18 December.
- Mend: Join the new days to the held series and work the row out again.

### A statement is untrue (8)

**C1003-12. The data machine still holds the closed-day gas prices, and could bring them back** (`/board`)

- It says: Henry Hub, 12-month mean 3.38
- Right: 3.39 on 249 trading days; the board's series holds 7 closed days, 3 July and 7 September 2026 among them. The live set is mended.
- Cause: `scripts/sync.py:159` calls the longer, unmended local `eia_fuel_spot_prices` "ahead" and never replaces it; its log advises uploading it, which would undo the mend. Inferred, not seen: after EIA's next release the table reads as "diverged" and Henry Hub and the spark rows could stand at 22 December across the opening.
- Mend: **Before the next nightly run: do not upload it; build `eia_fuel_spot_prices` from the archive on the data machine.** Then let the later retrieval win in `classify`.

**C1003-7. The owners tab is two inventories old, under the words "Operating MW today"** (`/storage`)

- It says: 56,121 MW, 662 companies, ten largest hold 18.1 percent; Florida Power & Light fifth with 1,014.5 MW
- Right: November's inventory, which the other two tabs show: 58,038 MW, 682 companies, ten largest 18.9 percent; Florida Power & Light second with 1,834.0 MW.
- Cause: The step runs monthly, before EIA's release (`run_data_machine_tables.sh:142`, `:175`). October's copy was left on the branch `wip/red-dm-2026-12-04`. Ask reads the live table, which stands at October.
- Mend: Run the step daily, build `site/data/storage_owners.json` again once, and drop "today" (`owners/view.tsx:131`).

**C1003-13. World Bank prices stop at September and are not marked old** (`/board`)

- It says: Brent 116.80; LNG Japan 14.25; Europe less US 22.47, Japan less US 11.30, Japan less Europe -11.17
- Right: November is published: Brent 95.3, LNG Japan 16.66 (September itself revised to 16.26), spreads 25.43, 13.72 and -11.71. 16 rows.
- Cause: No schedule runs `wb_pink_sheet.py`, and its line 126 would use October's saved workbook again. The 132-day limit marks the rows only from 12 January.
- Mend: Ask for the workbook afresh, on a schedule, with a limit of about 75 days.

**C1003-14. Off-peak moves compare a holiday's 24 hours with a night's 8** (`/board`)

- It says: SP15 off-peak: day -25.63, week -24.06; SPP North 7-day average 10.11
- Right: On the same 8 hours -9.18 and -7.62. SPP North's average by hours is 13.87, as the page's week table says.
- Cause: `board_page.py:185` gives a day of 24 off-peak hours the weight of a night of 8.
- Mend: Weigh the averages by hours. Whether to leave a move blank between a holiday and a weekday is Samuel's to say.

**C1003-15. "The week's highest real-time intervals" is ten from each grid** (`/board`)

- It says: The week's highest real-time intervals
- Right: 18 of its 30 are among the week's true top 30; 235 higher intervals are left out, the first NP15 on 23 December at 96.47.
- Cause: `trader_view.py:191`; the heading at `BoardView.tsx:393`; also `Workbench.tsx:327`.
- Mend: Say "the ten highest in each grid".

**C1003-1. The California share is said to cover January to November and covers January to October** (`/curtailment`)

- It says: In 2026, January to November ... 6.52 percent
- Right: The MWh cover eleven months, the share ten. With the 28 days of November held it is 6.44 percent.
- Cause: `site/app/curtailment/page.tsx:291` writes the months of the MWh beside a share with fewer. November will not fill by waiting: CAISO's Outlook lacks the clock-change day and 16 November.
- Mend: Name the share's own months in the sentence.

**C1003-2. SPP's western area: a reason that is not true** (`/curtailment`)

- It says: no hourly wind and solar output is held
- Right: It is held since 1 April 2026 (`eia930_ba_wind_solar_hourly`, `eia930:SWPW`). What falls short is SPP's own curtailment, with 24 days missing; only August passes the 95 percent rule, at 2.89 percent.
- Cause: A fixed sentence at `warehouse/derived/curtailment_shares.py:298`; it is also in `shares.json`, in Ask (`pagefiles.ts:395`) and in `docs/methods/curtailment.md:99`.
- Mend: Give the true reason, or compute the share for the months that pass.

**C1003-8. Early batteries: energy called unreported that EIA reports** (`/storage`)

- It says: that list has no energy column; energy not reported 113, 126, 114, 112, 111, 106, 97, 40 and 39 MW for 2015 to 2023
- Right: EIA's retired list has the column, filled for 46 of 50 batteries. Unreported: 0 MW to 2020, then 1, 1 and 6. Average hours in 2015 are 0.74, not 0.61; in 2021 2.63, not 2.66. No MW total moves, and nothing from 2024 on.
- Cause: `warehouse/connectors/eia860m_retired_all.py:73-86` drops the column; the words stand at `buildout/view.tsx:125`. Samuel's ruling of 29 November that these stay blank was given on the same wrong premise.
- Mend: Carry the column, build and load `storage_buildout_monthly` again, correct the words.

### A date, a label or a small sum is wrong (5)

**C1003-3. Texas, "the last 88 days" are 88 of 97** (`/curtailment`)

- It says: the last 88 days
- Right: 19 September to 24 December is 97 days; nine are missing (15, 30, 31 October; 1, 5, 6, 7, 8, 16 November) and the axis hides the gaps. The sums are right for the 88.
- Cause: `site/app/curtailment/page.tsx:98` and `:117`, on `ercot_wind_solar_hsl_daily`.
- Mend: Draw every calendar day and write "88 of 97 days" in the title.

**C1003-4. Texas, November 2026: one hour's wind limit is counted double** (`/curtailment`)

- It says: 7.53 percent
- Right: 7.49 percent; wind below its limit 642,712 MWh, not 649,105; 1 November alone 4.53 percent, not 5.84.
- Cause: ERCOT's limit for the second 01:00 hour of the clock change (11,385.93 MW) looks like both hours added. `build()` in `warehouse/derived/ercot_estimate_page.py` keeps it because it filters each fuel alone. `docs/reviews/curtailment-faults-2026-11-16.md` row 3 says the day "enters no month"; it does. Also `ercot_wind_solar_hsl_monthly` and Ask.
- Mend: Keep only hours that both fuels hold; correct the faults file; name the hour in the site's known faults.

**C1003-9. "The last 24 hours": California's line holds 8 of them** (`/storage`)

- It says: The last 24 hours, to 23:00 UTC
- Right: ERCOT, ISO-NE, MISO and SPP hold all 24 hours of 24 December; California ends at 07:00 UTC. The 30-day chart is short the same way (705 of 721 hours).
- Cause: CAISO's 24 December had 287 of 288 intervals, so the day was left out; `site/app/storage/page.tsx:335` never compares the two ends.
- Mend: When California ends earlier, both notes name its last hour.

**C1003-10. Nine shares of the largest owners are 0.1 too high** (`/storage`)

- It says: ten largest 18.1 percent; ERCOT's five largest 22.8
- Right: 18.0 (18.045) and 22.7 on the same inventory; seven others alike.
- Cause: Rounded twice: `storage_owners.py:70-74` keeps two decimals, `owners/view.tsx:90, 98, 99, 122` prints one.
- Mend: Keep four decimals in the table, or print two.

**C1003-16. Montana's gas price for power plants is stuck at July** (`/board`)

- It says: 2.40, July, stale
- Right: 2.21, October: held in the table, and EIA's newest.
- Cause: EIA withdrew seven months of 2025, so the series is shorter and `page_keep.py:84` keeps the old row for good.
- Mend: Apply the length rule to daily rows only.

### True, and unclear (4)

**C1003-5. Texas zones: day-ahead and real-time prices in one table, unmarked** (`/curtailment`)

- It says: Cheapest against dearest place ... LZ WEST 35.53
- Right: The card is right for real-time prices. The table shows LZ AEN at 38.63 and three more zones above it, which are day-ahead prices.
- Cause: The hub and zone table in `site/app/curtailment/Sections.tsx` has no column for the market.
- Mend: A Market column.

**C1003-6. California's share is ERW's own and the page does not say so** (`/curtailment`)

- It says: 15.81 percent for April 2026
- Right: Right by CAISO's metered output (15.89 in its monthly report). CAISO's daily report prints 18.44 for the same month, so a reader who looks it up finds another figure.
- Cause: The line for CAISO at `site/lib/freeenergy.ts:35`; the question still stands open in `docs/methods/curtailment.md`.
- Mend: One clause: ERW's share, over metered output; CAISO's daily report uses a smaller one.

**C1003-17. Heating oil, propane and citygate gas stopped in October** (`/board`)

- It says: Heating oil 6.190 (19 October), propane 2.689, citygate gas 5.43 (July), each marked stale
- Right: EIA has 4.756 and 2.818 for 21 December and 5.30 for September.
- Cause: No schedule reads either table. Refreshing them is question 1 of the 17 December rulings, with no answer found.
- Mend: A weekly step.

**C1003-18. "Highest in its year's range" names uranium, one of five that tie** (`/board`)

- It says: Highest in its year's range: Uranium
- Right: Zinc, a fuel credit and both California allowances are at their tops too, two of the five on old rows.
- Cause: The order of the file decides (`board.ts:584`).
- Mend: Leave out old rows and state the tie.
