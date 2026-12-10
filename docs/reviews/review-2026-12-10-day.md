# For Samuel's review tonight: chain 840 (desktop window 1), 10 December 2026

Short bullets, kept current. Internal view only; nothing here opens a page. Detail: `docs/reviews/accelerator-2026-12-10/window1.md` (the section "Carbon at the marginal rate") and `docs/methods/research_typed_questions.md` (the section "The general path").

## Carbon at the marginal rate (part A)

- **Where:** `https://erw-flame.vercel.app/cost-of-power/battery` (signed in to the internal view), at its defaults. Under "Is it worth building?": the row "CO2 avoided, last twelve months" (average, as before) and under it "CO2 avoided at the marginal rate, last twelve months". Hover "Marginal CO2 method" under the table. Then `/cost-of-power/seller`, choose solar or wind: "CO2 its output displaces at the marginal rate". Then `/internal/decisions`: each option shows a second ton figure "at the marginal rate", and B less A has one too.
- **What you should see** (until it lands: on the branch `wip/c840-A`):
  - Battery default, 100 MW: **4,721 t avoided** at the average rate; **-9,942 t** (added) at the marginal rate. **The sign turns.**
  - Generator, ERCOT solar, 100 MW: 62,060 t at the average rate; 143,071 t displaced at the marginal rate.
  - Records: 1 turns at both hubs; 2 keeps its sign (B less A -415,005 t, then -324,124 t); 3 keeps its sign but shrinks 98 percent (+8,058 t, then +126 t); 4 turns (gas adds 508,296 t, then emits 149,524 t less).
- **The rate:** EPA AVERT v4.3, public; the 2023 fleet; Texas and California; replicates EPA's published rate to within 0.2 percent. Fossil units only, so curtailment hours get a gas rate.

## Research answering any question (part B)

- **Where:** `https://erw-flame.vercel.app/internal/research` (internal view). Type a question in the box and press Ask; the data machine's worker answers within about a minute (the page looks every 15 seconds). Scroll to the end for "Sixty test questions for the general path" and open "The sixty, one line each".
- **What you should see:** a question none of the ten written answers takes is planned by the site's Ask; the card shows the sentence, "The number: ..." as the Python file printed it again, one chart, the rows with table, publisher, license, read day and the newest row used, the three files, and "Planned by the site's Ask (...): USD ..., ... s". A question it cannot answer is refused by name; a held grid's figures are never shown.
- **The sixty** (written and committed before any was asked): 57 asked, 3 not asked (the cap). **Unanswerable: 10 of 10 refused, none answered. Answerable: 30 answered, 17 refused; no answered number wrong** (each checked by hand by another route). 3 of the 30 were written cards for a neighbouring question (a battery's earnings per MW got the "hours that earn half" card; a single day's nuclear outage got the year's average; the November 2025 auction got November 2026's price first): mended, such questions now go to the planner; not asked again (the cap).
- **Why most answerable questions were refused:** the planner reads the live set, and seven tables the questions needed are on Redivis only (crude imports by country, LNG exports, retail fuel prices, weekly petroleum stocks, retail electricity prices, EIA-860M generators, hub prices before November 2026). The weakest subjects: oil (2 of 5 answered) and power (6 of 11).
- **Cost and time of one question: over USD 0.05.** USD 0.104 on average (median 0.093, dearest 0.265) for the 44 that reached the planner; 32 of 44 over USD 0.05. Time: median 13.9 s, longest 36.6 s, none over 60 s.

## Part D (on `wip/c840-D` and `wip/c840-D1`, not landed)

- **The marginal row on the large-load page (D1):** built and kept on its own branch, `wip/c840-D1`; nothing of it lands before 21 December (the freeze covers new files in that folder too). A flat load over the months the average row holds: ERCOT 302.6 kg/MWh average, **562.1 marginal**; CAISO 128.3 average, **433.5 marginal**.
- **Twenty more questions, oil and power (D2), with no model call:** **18 answered**, each reproduced by its Python file and checked by hand against the table; **2 meant to be refused, refused** (a 2027 forecast, a company's net income); none left for the planner. Nine new written answers: weekly crude stocks, pump prices, crude imports by country (the country named, else Canada), generation by fuel (a state or the US, a year or the latest month), retail electricity (price, sales, customers), spot prices, LNG exports, a grid's peak hourly demand in a whole year, battery MW operating by state. Found on the way: EIA-930's and CAISO's own hourly load disagree by about an hour around CAISO's 2025 peak (not settled; the peak card names the day only). On `/internal/research`: "Twenty more: oil and power", under the sixty. Examples: US 2025 generation 4,425.0 TWh, natural gas 40.9%; crude stocks 422.2 million barrels on 27 November, 1.5% below the five-year average.
- **Eight of the first sixty that had been refused or not asked are now answered** by five more written answers, each checked by hand: ERCOT's wind in March 2026 (17,948 MW on average), ERCOT's exchange with its neighbours in 2025 (821 GWh sent, 1,119 received), a named month (LNG in September 2026; regular gasoline in November 2026, USD 3.820, the mean of five weekly prices), MW operating by technology (Texas solar 35,079 MW; US nuclear 103,698 MW), and a CAISO hub's day-ahead year (SP15 2025: 976 of 8,760 hours below zero, highest USD 112.59), which reads only CAISO's rows of a table that also holds licensed grids.
- **Later the same evening: 29 of the sixty are now taken by a written answer, with no model.** 13 had been refused or not asked (d01, d03, d07, d08, d11, i03, i07, i12, c08, c11, s07, s10, s14), 16 had been answered by the planner at a model cost. The new answers, each checked by hand by another route: crude imports in a year (Canada 2025, 3,910 of 6,168 thousand barrels a day), the months from interconnection request to operation (CAISO 2021 to 2025, a median 95.1 months, Berkeley Lab's own figure), ERCOT's batteries in a month (July 2026, 11,360 MW at most), spot prices over a day, month or year (Henry Hub 2025, USD 3.52), ERCOT's planning reserve margin from its latest report held (summer 2026, 18.3 percent), batteries added in a year (California 2025, 3,406 MW still operating), wind's share of ERCOT's generation (2025, 23.6 percent), ERCOT and SPP hub prices (West, October 2026, real-time USD 38.04; SPP South 2025, USD 29.34), the queues (ERCOT's active batteries, 152.4 GW), curtailment over a year (CAISO 2025, 3.77 million MWh), a named month of retail sales and a named auction. Still refused with no written answer: c05, d10, s08, s12, and the planner's i01, i02, i08, i10, c03, c10, c13, i14. These are on `wip/c840-D` after the head gate D tested and need a gate of their own.
- **Curtailed energy in California at the marginal rate (D3):** record 3 at AVERT's rate gives A and B nearly the same tons (65,865 and 65,991 t; at the average rate 11,732 and 19,790 t). AVERT gives a gas rate even when the energy would otherwise be spilled; the record now says so. No figure for that hour's own rate: none is held.

## Dollars spent against the cap

- **USD 4.57 of USD 5.00** (`docs/state/spend_c840.csv`; each call also in the site's ledger under `site_ask_eval`). 90 percent reached at 20:08 UTC: no model call since, and none in part D.

## What did not get done, and why

- The two AVERT tables are not yet in `warehouse/output`: the data machine's daily run, stopped at 18:53 UTC and restarted at 19:12 UTC, holds the data lock. The site files are built from a trial copy of the same connector run.
- Three of the sixty (s11, s12, s14): not asked, the spending cap. Part D's twenty were run with no model; none needed the planner in the end.

## Questions (yes or no; each has a default that holds after 24 hours)

1. Lead with the marginal row and keep the average row under it, on the battery tab, the generator tab and Decisions? Default: no, the average row stays first, as now.
2. Load the seven Redivis-only tables named above into the live set, so Research (and Ask) can answer oil, gas and retail price questions? Default: no, nothing is loaded.
3. Keep the general path on for typed questions on `/internal/research`, at up to USD 1.00 a day of model calls (about ten questions)? Default: yes.
4. Answer EIA's public state figures (generation, retail prices) for Iowa, Michigan, Minnesota, Wisconsin, New York and the New England states, which Research now refuses as a held grid's places? Default: no, they stay refused.
5. Move EIA-930's CAISO hours before 3 December 2025 one hour earlier? Through 2 December 2025 they run an hour behind CAISO's own load and its published peak time (6:07 p.m. on 21 August 2025, which EIA puts in the hour to 8 p.m.). No: the table stays as EIA publishes it and the shift is said where hours are compared. Default no.
