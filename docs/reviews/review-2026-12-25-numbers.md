# The numbers a visitor will read on 4 January

For Samuel. Chain 1003, from 25 December 2026. Internal. Nothing was landed; each mend is a row for window 1.


**So far: 1 read. Right: 0. Right with a named mend: 1. Do not open: 0.**

## One line a page

| Page | Verdict | Why |
|---|---|---|
| `/curtailment` | **Right with a named mend** | The California share is said to cover January to November and covers January to October (C1003-1); SPP's western area: a reason that is not true (C1003-2); Texas, "the last 88 days" are 88 of 97 (C1003-3) |

## The faults, worst first

### A statement is untrue (2)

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

### A date, a label or a small sum is wrong (2)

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

### True, and unclear (2)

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
