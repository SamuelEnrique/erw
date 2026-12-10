# Window 1 (chain 820): carbon on the battery decision, Decisions, and Texas by place and hour

Desktop window 1, sessions 15000 on, 10 December 2026. Everything here is in the internal view only. Open it first at `/internal/open`; no reviewer path reaches any of it.

## Where to click

1. **CO2 on the battery decision.** `/cost-of-power/battery` (internal view): "Is it worth building?". The scenarios table has a row "CO2 avoided, last twelve months", for A, B and B less A. The hover on "CO2 method" says the rate is the grid's average, not its marginal. Change scenario B's round trip or cycles and B's tons move.
2. **Record this comparison.** On the same tab, under the table. It keeps A and B, as set, in this browser only. Then follow "Decisions".
3. **Decisions.** `/internal/decisions`, also listed on `/internal/pages`, the new internal index. It shows the worked records (four once part C lands), then any you made in this browser, and a count of MW and of tons by record (never added across records). "Copy the citation line" copies a record in one line.
4. **Texas by zone and hour.** `/curtailment` with Texas chosen (internal view): the section "Texas by zone and hour (internal view)". Three tables: by zone, by month for all of ERCOT, by hour of the day and zone.
5. **CO2 on the generator tab.** `/cost-of-power/seller` with solar or wind (internal view): "Is it worth building?" has a row "CO2 of its output, last twelve months". It is the same for A and B, which differ in money, not output.
6. **The after-tax panel beside the headline** (after part C lands). `/cost-of-power/battery`, internal view, under the scenarios: "After tax, to an operator's depth". Type a year, a price and a state rate; under the results a line gives scenario A's NPV and IRR by the page's conventions and the settings that join the two. Type 1.5 as the price or 150 as the state rate: the field says what was taken.
7. **Why ERCOT's months stop at October** (after part C lands). Same tab, ERCOT chosen: one line above the scenarios says the months wait on ERCOT's ancillary prices, held since 30 October.

## The worked records (built from real rows, nothing typed)

Built 10 December 2026 by `warehouse/derived/decision_records.py` into `site/data/decisions/worked.json`. Figures for your read: modeled, not savings, and no record says which option is better.

1. **A 100 MW, 2-hour battery at two Texas places, after tax** (November 2025 to October 2026, foresight dispatch, 30 percent credit, 12 percent hurdle):
   - A, HB_WEST: NPV after tax USD -2,675,429; revenue USD 6,450,584 in the year; IRR 9.63 percent; 2,473.31 t CO2 avoided.
   - B, HB_HOUSTON: NPV USD -7,196,025; revenue USD 5,560,661; IRR 5.10 percent; 791.00 t.
   - B less A: USD -4,520,597 and -1,682.31 t. Both tons over the 359 days held at both hubs (5 left out), with the charge still stored at a day's end left out of that day. Until part C lands the live page shows the earlier tons (637.23 and 500.89 t), which counted that charge.
2. **A 300 MW flat load in Texas against California** (November 2025 to October 2026, the hub's real-time price, the grid's average rate):
   - A, ERCOT LZ_NORTH: USD 89,539,548 (USD 34.07 per MWh); 759,364 t. Wait: not measured here; the measured figures held are stated beside it.
   - B, CAISO SP15: USD 78,066,879 (USD 29.71 per MWh); 344,358 t. Wait: not held.
   - Both tons over the 8,352 hours of 8,760 held at both grids (after part C lands; the live page shows 790,891 and 350,865 t, each over its own hours).
3. **A 50 MW flexible load in California in the curtailment hours against the same energy flat** (January to November 2026):
   - A, in the 3,078 hours used of 3,180 with at least 50 MWh curtailed: 153,900 MWh, USD 2,070,725 (USD 13.46 per MWh), 11,731.6 t (76.2 kg per MWh).
   - B, the same energy flat at 19.1991 MW: USD 4,461,256 (USD 28.99 per MWh), 19,789.6 t (128.6 kg per MWh).
4. **The same 300 MW load in Texas, on the grid or on a simple-cycle gas turbine on site** (November 2025 to October 2026; on the branch, lands with part C; mended for the laptop's row FW23):
   - A, ERCOT LZ_NORTH: USD 89,539,548 for the year's energy; 790,891 t over the 8,664 hours ERCO's intensity is held (304.3 kg per MWh). Record 2 counts the same load over the 8,352 hours California also holds (759,364 t); a row says so.
   - B, an aeroderivative gas turbine on site (EIA, AEO2026, Table 3: 9,447 Btu per kWh, USD 5.97 per MWh variable and USD 9.99 per kW a year fixed O&M, 2025 dollars), gas at Henry Hub by month (mean USD 3.58 per MMBtu): USD 107,588,113; 1,299,186 t over the same hours. B less A: +USD 18,048,565 and +508,296 t.
   - The combined cycle beside it, worked the same way (627 MW a unit, 6,226 Btu per kWh): USD 72,631,126 and 856,222 t; against A, -USD 16,908,422 and +65,332 t. The sign of the dollars turns on which plant; the record names the turbine in its question and gives both.
   - Not in B's dollars: its capital, USD 617.4 million overnight for 300 MW at Texas's figure (Table 4, TRE, USD 2,058 per kW; nationally USD 2,275), shown in a row and not annualized. Not in A's: delivery and demand charges. No spare unit or outage is counted for B.
   - The page's count now counts the shared load once: 4 records, 450 MW.

## Screenshots at 1280 px (internal view, 10 December 2026: the battery tab from a local build of the part C branch at 11:19 UTC; the four worked records at 14:07 UTC from a local build of `wip/c820g-d2` at `d8b127623`, the code that landed at 16:45 UTC)

- [Worked record 1](shots/c820-decisions-record1-1280.png): one screen, with the row giving the tons if the charge left at a day's end were counted (680 t and 501 t).
- [Worked record 2](shots/c820-decisions-record2-1280.png): Texas or California for a flat load, the wholesale cost of energy, the wait where it is held with each figure's docket and page, and the CO2 (942 px).
- [Worked record 3](shots/c820-decisions-record3-1280.png): the flexible load in CAISO's curtailment hours, with the hours each option counts and what its dollars leave out.
- [Worked record 4](shots/c820-decisions-record4-1280.png): the grid against an on-site gas plant, every input and its table (899 px).
- [The battery tab, ERCOT](shots/c820-battery-ercot-wait-1280.png): the line on why the months stop at October, above the scenarios.
- [The IRR row at the defaults](shots/c820-battery-irr-row-1280.png): "none", as production shows it, with the two rates that set NPV to zero in the note (row FW22).

## The hand checks

- A lender's read of the after-tax model, one project and one year by hand: equal to the cent ([aftertax_read.md](aftertax_read.md)).
- One day of battery CO2 by hand (20 August 2026): 48.318 kg per MW, as the builder has it (`docs/methods/battery_carbon.md`).
- The replication: Python gives 47.2056 t per MW for the default case on the branch (45.0214 before the day-end rule, which is what the live page shows until part C lands). The Stata do-file is written and was not run (no Stata on this machine).
- Record 1 at the hub average equals the tab's own carbon file to the fourth decimal (21.5344 t per MW over 360 days); the builder now refuses to write if they differ.
- Record 4 by hand: 2,628,000 MWh x 9.447 MMBtu per MWh x USD 3.58 = USD 88.9 million of fuel; 300 MW x 8,664 hours x 9.447 x 52.91 / 1,000 = 1,299,186 t.
- Why the energy left at midnight (row FW21): every solved day read again from the model. At the hub average and at Houston all of it backs the upward reserves of the day's last hour; at West 68 percent does and 27 percent is charge bought at negative prices beyond one cycle. Record 1 now gives its tons both ways: with the day-end rule (West 2,473 t, Houston 791 t) and with that charge counted (680 t and 501 t).
- Against a published study: WattTime, November 2025 (BESS 3, Victorville). Its figure has the same sign as the ERW's at the marginal rate and the opposite sign at the average rate. The two reasons are written in the method note.

- The generator tab's tons: the builder refuses unless each month's output per MW equals the page's own snapshot; the output-weighted rate times the energy gives the tons (ERCOT solar 246.1118 kg per MWh times 2,521.6303 MWh is 620.60 t per MW). Each fleet's rate lies below its grid's plain mean over the same months (ERCOT 304.3, CAISO 138.4 kg per MWh).
- Texas curtailment, one day again from its zip (27 August 2026): wind 1,946.4 MWh dispatched below a limit of 185,411.7 MWh, solar 2,508.5 MWh below 295,813.6 MWh, equal to the stored day file; a test repeats it on this machine. All 208 day files hold only their own operating day.
- Texas curtailment against a published figure: none covers February to August 2026, so the 10 percent check cannot be run and the table stays internal. Its shares (wind 4.8, solar 6.1 percent of the limit) fall inside S&P Global's 2020 to 2025 ranges, as quoted (wind 4.0 to 4.9, solar 5.4 to 8.0 percent of uncurtailed output), a different measure.

## What did not get done

- Parts A and B landed at 11:41 UTC and part C at 13:05 UTC, with the laptop's Friday walk rows FW1 to FW23 and worked record 4; snapshots of the 29 live pages before and after each: 0 differences.
- The laptop's rows FW24 to FW30 (record 3's hours and what its dollars leave out, record 2 as wholesale energy, the store guard, the citation line, the carbon note's reasons against the study, the spans' layout, and the wait row's own table and documents) were mended and gated together with window 2's research page (its row 61) on `wip/c820g-d2r61` (every check passed at 14:52 UTC) and landed at 16:45 UTC (`1f6c4a862`); the 29 live pages: 0 differences.
- California curtailment by place: CAISO's reports carry the ISO's totals only, with no place.
- Texas curtailment for 2025 and from September 2026: not on this machine (question 1).
- The Stata replication was not run (no Stata on this machine).
- A worked record for each further public grid with price, wait and carbon held: none qualifies beyond ERCOT. CAISO and SPP hold no measured wait; NYISO's prices and queue need written permission. Record 2 already gives ERCOT's three.

## Questions (yes or no; each has a default that holds after 24 hours)

1. Pull ERCOT's 60-day SCED disclosure from September 2026 onward (new requests, about 1.6 GB a month)? Default: no.
2. Make the Texas zones table public, though no published figure covers its months? Default: no, it stays internal.
3. Give the battery and generator tabs' CO2 rows one verb and one caveat ("at the grid's average rate, not marginal" on both)? Default: no, the words stay as they are until you choose.
4. Put a date where the battery page's "Decisions on this page" shows a session number, and one rule for decimals? Default: no, unchanged until after Friday.
5. At the battery tab's defaults, print -10.3 percent as the IRR (the greatest rate that sets NPV to zero, above which NPV stays negative), with the second rate (-54.5 percent, from the last year's outflow of USD 1.10 per kW) in the note? Default: no; the value stays "none", as production shows it, and the note gives both rates.
