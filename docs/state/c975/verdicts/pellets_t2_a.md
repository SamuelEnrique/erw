# Verdict: US wood pellet production for export (pellets_t2b), reader A

**NOT YET. Score 5.5 of 10** for "I would forward this to a partner".

How it was checked: web search was refused (the shared allowance was spent), so I read pages directly on 21 December 2026, with `read_page.py`: EIA, SEC, Companies House, GOV.UK, the FCA, the European Commission, Drax, Enviva, Albioma, USTC, the Alabama and Arkansas regulators, and Biomass Magazine's headlines and summaries (its article bodies did not load). Graanul Invest, Orsted's own site and one trade site refused automated reading. What rests on knowledge and not on a page read today is marked so.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Mills, terminals, contracts, traders and foreign support rules are in; home heating pellets, biofuels and the stations' power sales are out, each with a reason. |
| 2. Every trend a real number, chart, source | **fail** | The figures match the listed values and the series are the right ones, but all three charts stop in May 2026 while EIA's report through September 2026 is cited in the same file. The newer month contradicts trend 3's title. All three come from one table; none shows who buys. |
| 3. Companies right, status, round | pass, with a serious gap | No row found wrong in status or ticker, no listed company given a round. Highland Pellets, about 702,200 tons a year and larger than Woodville, has no row though its sister mill is in the timeline. |
| 4. Last twelve months | pass, narrowly | The events I checked are real and dated defensibly. One (Crossville) leaves out that the mill passed its retest; Highland's power and carbon capture plan and Drax's 10% fall in pellet output are missing. |
| 5. Open questions | pass, narrowly | Three of five are the real ones (UK burn after April 2027, after March 2031, contract price against average price). The EU question ignores the US low-risk class; the Japan question does not point to trade data by country. |
| 6. Neutral | pass | No pick and no recommendation. |
| 7. Nothing forbidden | pass | No projection drawn as data, no market-report mill, no pitchbook.com, no storage trend, no held grid figure. Two near-filler sentences are quoted in fault 10. |

## 2. Faults, most serious first

**1. The trends are four months behind the publisher, and the newest month changes the story.** (blocks showing; search and checks)
- Words: "The price of US wood pellet exports holds near its level of a year earlier"; "exports in September 2026 were 0.86 million tons"; and, far below in Timing, "at an average of USD 203.47 per ton".
- Wrong: the charts and titles end in May 2026. September's volume is dropped into trend 1 with no comparison, and September's price is not in the price trend at all.
- True: EIA's page (eia.gov/biofuels/biomass, released 14 December 2026) gives September 2026 exports of 0.86 million tons at USD 203.47. The report's own series gives September 2025 as 762,453 tons at USD 212.82. So volume is up about 13% and price is **down about 4.4%**. The report held both halves and never joined them. A partner who opens the EIA page sees this in one minute.
- Tool: the table behind the series is stale (search, data refresh). A check should refuse a trend whose own cited source gives a later month than its chart, or make the writer compare it.

**2. Crossville Pellets: the passed retest is left out.** (blocks showing; writer and checks)
- Words: "Crossville Pellets in Alabama failed stack tests on 23 July 2025 and 2 December 2025 ... a mill that keeps failing faces repairs or lost running time." The timeline item repeats the two failures.
- True: the same cited order (ADEM, 07-26cmbiomass.pdf, paragraph 11) says a test on **17 December 2025** came in at 91.4% of the limit, a pass, six months before the order was proposed. The order also says the state deemed the 2 December test a failure because the facility stopped it.
- Why it matters: an adverse statement about a named company with the exculpating fact, in the same source, omitted. "Keeps failing" is not what the record shows.
- Tool: writer (selective reading); checks (a claim of failure should be read against the rest of its source).

**3. The largest buyer's contract is never described.** (blocks showing; search and writer)
- Words: "UK power stations may burn fewer pellets under their new support contracts", explained with Lynemouth only; "Drax plans some generation above its own contract's level".
- Wrong: Drax Power Station is about six times Lynemouth (2.6 GW against 420 MW). A reader learns Lynemouth's strike price, cap and sourcing rule in detail, and for Drax only the dates. The report never says that Drax's contract is signed, at what price, or with what limit on subsidised output.
- True: Drax's own page (drax.com/what-we-do/support-mechanism-for-dps) says the contract is signed, covers all four biomass units from April 2027 to March 2031 and requires all biomass to be sustainably sourced. The cited 23 November update gives the strike price, about GBP 163 per MWh for April 2027 to March 2028. From knowledge, not read today: it too has a limit near a 27% load factor, about 6 TWh a year.
- The Policy section names the 70% to 100% sourcing change as Lynemouth's alone, when Drax's contract also requires all biomass to be sustainably sourced.
- Tool: search (no query for the largest buyer's contract); writer.

**4. A top producer is missing from the companies.** (should be mended before showing; search and checks)
- True: Biomass Magazine's plant list has Highland Pellets, Pine Bluff, active at 702,200 tons a year, against 460,000 there for Woodville and about 180,000 tonnes for Archer, both of which have rows. The timeline names "Highland FR" without saying what it is or that a much larger Highland mill exists. Fram Renewable Fuels (Georgia, 500,000 on the same list) is also absent.
- Tool: search; and a check that any mill owner named in the timeline or risks has a company row or a line of explanation.

**5. The EU Deforestation risk omits the fact that decides its size.** (should be mended; search and writer)
- Words: "A seller that cannot supply the due diligence its buyer needs could lose that sale or bear the cost of tracing its wood."
- True: the Commission's country list puts the **United States in the low-risk category**, and operators buying only from low-risk countries may use simplified due diligence, with no full risk assessment. The report's own source S22 mentions that simplified route. Geolocation is still needed, so the risk is real but smaller than written.
- Tool: search and writer.

**6. No sizes for the two companies that matter most.** (should be mended; writer)
- Enviva and Drax have no capacity in their rows; Woodville, Archer and Northflare do. EIA's 13.2 million tons total is given but nobody's share of it. Biomass Magazine lists Enviva's ten active plants at about 7.15 million tons a year together, so one private company is roughly half of the national total. (The list is the trade press's and its unit may differ from EIA's.) That concentration is the structure of this market and the report never says it.

**7. No demand by country.** (should be mended; search)
- Words: "How much do buyers in Japan take from US mills each year? ... the volumes delivered are not disclosed."
- The contract volumes are private, but the USDA Foreign Agricultural Service publishes US pellet exports monthly, already through October 2026 (879,453 tonnes, up nearly 6% on a year earlier, per Biomass Magazine, 9 December). Its trade system breaks exports down by destination (from knowledge, not opened today). USDA's report also puts UK use at a record 10.35 million tonnes in 2026. A trend on where the pellets go would be worth more than two of the three shown.

**8. Events a principal would expect and does not find.** (should be mended; search)
- Highland Pellets applied to the Army Corps for a biomass power plant with carbon capture beside its mill (23 March 2026): the one new-build story in the niche.
- Drax's North American pellet output fell to 1.9 million tonnes in the first half of 2026 from 2.1 (30 July 2026).
- Drax announced a restructuring that could cut more than 350 jobs in the UK and US (3 February 2026).

**9. The Drax investigation is dated by the wrong event.** (minor; search)
- Words: "2026-07-30: Drax reported that the Financial Conduct Authority had closed its investigation". True as worded, but the FCA published the closure on **18 June 2026** on its own site. Cite the regulator and its date.

**10. Stilted, thin or repeated lines.** (minor; writer)
- "No new money of the twelve months was found: the sums below are changes of owner." There is one row and its amount is "not disclosed": there are no sums.
- "The market is in commercial operation: Enviva sells most of its pellets ..." says nothing new after the company row, and "Stage: deploying at scale" is the wrong label for a mature export trade 14% below its peak month.
- Drax's five mills "commissioned between 2015 and 2022" appears twice within four lines, and the mills are listed three times in the file.
- "USD 40,000.00" twice, with cents. "The rules had not begun to apply by 15 December 2026" is a roundabout way to say they start on 30 December.
- Policy: the Commission item's "why" is not a reason; it is another date.
- Trend 1's title says May "stood above a year earlier" while its own text says January to May was 0.3% lower.

**11. An undisclosed gap in the export series.** (minor; checks)
- January 2016 to May 2026 is 125 months. The production chart has 125 values, the two export charts 113. Twelve months are missing with no note, while the text claims "the highest month from January 2016 to May 2026".

**12. Links not drawn between rows.** (minor; writer)
- Northflare's row does not say it owns the Crossville mill, which is its only shown reason to be in a report on US mills. Archer's row says "set to feed Albioma's power plants" and leaves Albioma's 80% to the Capital table. Orsted and Sumitomo rest on filings of 2023 and 2018; the "as of" column says so honestly, but whether either still buys is not known.

## 3. Company and capital rows

| Row | Mark | Note |
|---|---|---|
| Drax Group plc | right | LSE: DRX (Drax's investor page). Five US mills and their years match its site. No capacity given. |
| Enviva, LLC | right, incomplete | Private; the 43.0% and the USD 92.3 million match the Schedule 13D. The round is of December 2024, but the row's only date is "2025-09", which reads as the round's. The whole offering was about USD 253 million (35.8 million shares at USD 7.06). |
| Woodville Pellets LLC | right | 496,000 short tons, Port Arthur terminal, Graanul Invest since June 2019 (its own site). Graanul's own owner is not named. |
| Northflare Energy | right | Renamed 29 September 2026; USTC is sole owner; more than 3.1 million tonnes traded. |
| Archer Forest Products | right | 80% Albioma, 180,000 tonnes (Albioma's page). |
| TTEP Lynemouth Power Ltd | right | Companies House and the station's page agree. |
| TTEP | right | 50/50 TotalEnergies and EPH, effective 29 April 2026. |
| MGT Teesside Ltd | right | Chaptre Holdings, 75% or more; Enviva named as supplier on its site. Who stands behind Chaptre is not said. |
| Sumitomo Corporation | right | Tokyo 8053; 250,000 tonnes a year for 15 years from 2021 matches the 2018 annual report. Current purchases: could not verify. |
| Orsted | right on status | Nasdaq Copenhagen; the 2023 customer list matches the filing. Still a buyer today: could not verify. |
| Capital: Albioma, Archer, 80%, 2 July 2026 | right | Date from Albioma's press page, the 80% from its site page. |

No other venture or growth round was found, but without web search that is weak evidence.

## 4. What a principal would still want

1. Who holds the capacity (Enviva, Drax, Highland, Graanul, Fram) as shares of the 13.2 million tons, and where the pellets go by country.
2. Drax's contract terms from April 2027 beside Lynemouth's, turned into the plain question of how much subsidised burn falls away.
3. Whether a mill makes money at about USD 203 a ton: fibre cost (EIA's same report has it) and what fixed-price contracts did to Enviva.

## 5. What is strong, and should survive a mend

1. The scope, and the terms list: collar, take-or-pay, short ton against tonne are explained cleanly.
2. Source quality: EIA, SEC, GOV.UK, Companies House, state permit files. No source a careful investor would distrust.
3. The Lynemouth and Drax contract dates, the 2031 cliff and the honest "not known" column are the real shape of the risk.
