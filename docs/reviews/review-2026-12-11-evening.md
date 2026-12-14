# For Samuel, 11 December 2026 evening (chain 870, desktop window 1): what changed on Friday's path

**Friday's path: record 4 changed, as you asked; nothing else.** Record 4 now opens at EIA's tested fleet heat rate (10,975 Btu per kWh): B less A +USD 32,427,965 and +718,431 t, and at the marginal rate "B emits 60,612 t CO2 more", so the sign no longer turns. One press on "EIA AEO2026 new unit" gives Friday's figures again (+USD 18,048,565, +508,295 t, "B emits 149,524 t CO2 less"). `/internal/ask`'s Today line now shows the public figure that decides. Landed 00:29 UTC 12 December (main `7312a5e99`, after 16:00 PST as you said), behind two full gates; read on production at 00:33: the 29 live pages 0 differences, the path's other 49 figures the same, record 4 at both rates as above.

## A. Curtailment below the system (/curtailment)

- **Neither CAISO nor SPP publishes curtailment by zone, node or county.** Searched both operators' public reports, their market monitors' and their file portals.
- **CAISO, by reason:** local (congestion on part of the grid) against system (oversupply of the whole), by month and by hour of the day, December 2025 to November 2026. Local was 82.1 percent.
- **CAISO checked, to the MWh:** 1 January to 1 May 2025, the table gives local 1,797,704 and system 500,658 MWh; CAISO's report of 1 May 2025 gives the same. The page prints the check, and drops "they agree" if a rebuild ever breaks it.
- **SPP, by balancing authority (SPP, SWPW) and hour:** new internal table, 1 January 2025 to 10 December 2026, from SPP's 5-minute files.
- **SPP not yet matched, so internal view only:** 2025 averages 1,324.6 MW against the market monitor's 1,382 (4.2 percent low). Solar agrees (10.6 against 10 MW); the gap is wind.
- SPP revised 1 to 4 November 2026 after our daily table read it; every other day agrees to the MWh.

## B. Texas large-load waits (third beside New York and Bonneville)

- **ERCOT publishes no request by name, number or size.** Its Protocol 3.2.7 monthly report (NPRR1267) has no effective date and is not posted. So no Texas wait is measured request by request; the method note says so plainly.
- **What ERCOT states in dated documents, read by code with slide or page:**
  - 17 loads finished every ERCOT step but approval to energize, held by the pause of 3 August 2026: at least 23 days each by the 26 August deck (a lower bound, no median).
  - QSA cohorts, ERCOT's projection, marked expected: 6 loads from the 1 August 2026 QSA to Q1 2027 (5.0 to 8.0 months); 17 from the 1 November QSA to Q2 2027 (5.0 to 7.9).
  - Batch Zero: 344 loads qualified (10 December 2026 audit report); study report due 9 April 2027; no energization date stated.
  - Approved to energize: 9,456 MW in both the July and October 2026 overviews.
- Internal table, as before. No page shows it yet.

## C. /internal/ask's Today line

- Today and this month now count only the public steps, as `site_ask_admit` does. The evaluation's spend is on its own line, "Evaluation today (not public)".
- On the gate's build (11 December): Today USD 0.0000 of 3.00 "under", with the evaluation's USD 3.6337 shown separately; before this, the same day read "reached" while Ask answered.
- On production at 00:33 UTC 12 December: Today USD 0.0000 of 3.00, the month USD 0.7827 of 30.00, both "under".

## D. Record 4's heat rate (Decisions)

- A chooser on record 4: **EIA's tested fleet rate, 10,975 Btu per kWh** (default; Electric Power Annual Table 8.2, gas turbines, natural gas, 2025, full load, capacity-weighted) or **EIA AEO2026 new unit, 9,447**. Both name their source on the page.
- Fleet: turbine USD 121,967,513 and 1,509,322 t a year (580.7 kg per MWh), above Texas's marginal 557.
- Only the heat rate moves: the turbine's fuel and CO2. Capital, O&M and the grid's figures stay.

## Also

- **Rows CA2, C895-1 and C895-2 mended and landed.** CA2: the battery carbon method note now quotes Hittinger and Azevedo's own abstract, 104 to 407 kg CO2 per MWh delivered (read on Europe PMC); our 76.0 kg sits below that range. C895: the positioning check names the fourth file that imports Grid Status's library and allows the one data file that cites Electricity Maps; it now gives 0 failures.
- **C875-3, my decision:** `nrc_license_actions` keeps the NRC's 172 rows as they are, with no total row. The page prints 24,089 MWt where its rows sum to 24,146; that is the page's own arithmetic. The thesis line already says its chart is the rows summed.
- **C875-2 left for the next chain:** reading ERCOT's monthly overviews into `ercot_large_load_status` changes a table that Ask's first example on Friday's path reads.
- CA1 is in a frozen file: after 20 December.

- Row BW74 (window 2): Research's battery answer now refuses "not", "outside", "excluding" and "West Texas" by name, instead of answering for Texas.
- Gate C/D was stopped by Claude Code's memory guard after its suite passed; one gate then carried A to D.

## For your ruling

- SPP's 2025 wind gap (4.2 percent): leave internal, or show with the gap stated?
- Texas waits: show on a page, or keep in the warehouse only?

## Built after the landing, not landed: row C875-2 (branch `wip/c870-E`, `ee603b685`)

- ERCOT stopped giving its large-load status update after 19 June 2026. The same sentences now appear in its Monthly Operational Overview to the Board.
- The connector now also reads those overviews, but only for dates after the newest status update. That keeps one row a month: 19 June keeps 8,927 MW.
- The trial run used saved files, with three new requests to ercot.com (robots allow /files/docs/), 5 s apart. It gave 48 rows: the 38 held are unchanged and 10 are new, July to November 2026. Approved to energize went from 8,926 to 9,456 MW; the non-simultaneous peak was 5,115 MW in October. Validator 0; tests 151 passed.
- Not written to the warehouse and not landed. Ask's first example on Friday's path names the June report, so it should still say 8,927. But `/cost-of-power`'s ERCOT answer (`site/lib/datacenter/answers.ts`) reads the latest row, so it would move to 9,456. Research's fourth card needs a simultaneous peak, which the overviews do not give, so it stays at 8,927.
- To land it: update `docs/methods/ercot_large_load_status.md`, check each reader with rows that have no simultaneous peak, then run the gate and walk Friday's path.
