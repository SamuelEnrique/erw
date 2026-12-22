# Verdict: US wood pellet production for export (pellets_t6b.md), reader A

**NOT YET. 6 out of 10.** The core story (the UK support cliff of April 2027) is right, well sourced and useful. The central open question rests on a misused number, three of the fifteen company rows are contract lists from before Enviva's bankruptcy, and the Capital section says something its own source contradicts.

How it was read: web search was refused (the session's allowance was spent), so nothing here comes from a search. I opened several dozen pages directly with read_page.py: the report's own sources, SEC filings, Drax's announcements, Biomass Magazine's pellet news list for December 2025 to December 2026, and others. A deal that no page I opened mentions could still exist. News on Enviva after December 2024 is the weakest point: its newsroom stops there.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Clear product, sellers, buyers and exclusions. |
| 2. Trends have real numbers, series, sources | Pass | I recomputed the sums, shares and changes that the listed values allow (9,160,447; 76%; 7,072,343; USD 224.29) and they hold. Year-before months are elided, so some year-on-year figures could not be recomputed; the trade press gives the same 6% for October. All four trends are on the niche. None shows the cliff that the report is about. |
| 3. Companies and rounds right | Fail | No listed company is given a venture round and the listing statuses I checked hold. But the Sumitomo row leaves out that Enviva had a Sumitomo contract rejected in court, the Orsted and Mitsubishi rows describe 2018, and Enviva's round gives one holder's cheque as the amount. |
| 4. Last twelve months stated | Pass, weakly | The events checked are real and dated right. Missing: the change of owner at Lynemouth (April 2026) as an event, Drax's fall in pellet output and job cuts, Highland's power plant application. |
| 5. Open questions named | Pass, with one serious flaw | They are the real questions of this market. The first one is built on the wrong number (fault 1). |
| 6. Neutral | Pass | No winner, no advice. |
| 7. None of the banned things | Pass | No projection drawn as data, no report mill, no pitchbook.com, no battery trend, no held grid figure. No pure filler; some padding (fault 10). |

## 2. Faults, most serious first

**1. The headline open question uses the exposed volume as the lost volume.**
- Words: "Who will buy the US pellets that UK power stations stop taking in April 2027? Forisk Consulting put 9.0 million tonnes a year of US export capacity as potentially affected ... no buyer of that size has been named."
- Wrong: Forisk's 9.0 million is roughly the UK's 67 percent share applied to 14 million tonnes of capacity. It is everything sold to the UK, not what the UK stops buying. The report's own figures disprove the reading: the UK took 7.23 million tonnes from the US in all of 2025, Drax's need falls by "more than four and a half million tonnes" from all origins, and Tees keeps its contract to 2038. A partner would repeat "9 million tonnes need a new home", and it is wrong by a wide margin.
- Page read: https://forisk.com/u-k-wood-pellet-demand-post-2027/ ("This implies that 9.0 million metric tons is potentially impacted").
- Part at fault: writer; checks (a volume lost cannot exceed the volume sold, and both are on the page).
- Blocks showing.

**2. The Sumitomo row is misleading.**
- Words: "Was one of the six customers from which Enviva expected substantially all its revenue in 2023", as of 2023-03-01.
- What is true: in Enviva's Chapter 11 the court authorised it to "Reject the Sumitomo (Kaita) Contract" (Docket No. 472), and more contracts were rejected in two further orders. This is in the disclosure statement that the report itself cites as S93. The row does not say it. Whether any other Sumitomo contract survived I could not establish.
- Page read: https://www.sec.gov/Archives/edgar/data/0001592057/000110465924106183/tm2424871d1_ex99-2.htm (section on rejection of contracts, note 63).
- Part at fault: search (never looked for what became of the contract) and checks (an "as of" of 2023 on a buyer whose supplier then went bankrupt).
- Blocks showing.

**3. The Orsted and Mitsubishi rows are 2018 contracts shown as today's roles, and the contracts that matter from the same table are left out.**
- Words: "on the terms that Enviva reported for the end of 2018" (both rows, as of 2019-03-04), and the risk "Older supply contracts end while demand in Europe narrows", which names only Orsted's 420,000 tonnes.
- What is true: the same table in the same filing lists Drax at 650,000 tonnes a year for 2022 to 2026 and Lynemouth at 800,000 a year for 2023 to 2027. Those two are the US producer's direct exposure to the UK cliff, and both are larger than Orsted's. The report never mentions them. All of these terms predate the renegotiation and rejections of 2023 and 2024, which the report does not say on any of the three trading-house and utility rows.
- Page read: https://www.sec.gov/Archives/edgar/data/1592057/000159205719000003/eva-20181231x10k.htm (off-take table).
- Part at fault: search and writer.
- Blocks showing as part of bar line 3.

**4. The Capital section's opening is contradicted by its own sources, and incomplete.**
- Words: "No new money of the twelve months was found: the deals below are changes of owner."
- What is true: (a) S11, one of the most used sources in this report, announces on 23 November 2026 "EUR 1bn 5.5-year bond issued" by Drax, the largest company in the table. The money refinanced a solar purchase, so the honest line is that no new money went into US pellet mills. (b) Lynemouth's owner changed on 29 April 2026, when TTEP, half TotalEnergies and half EPH, took over EPH's plants for about 95.4 million TotalEnergies shares. The report cites that very release (S40) for the TTEP row and does not list it as a deal or an event. (c) USTC became sole owner of Northflare; its September 2026 release speaks of "consolidated ownership" after a majority stake from 2021. The date of the buyout is not given there. (d) "The deals below" is one row.
- Pages read: https://www.drax.com/financial-news/trading-update-and-cmd-with-earnings-upgrades/ , https://www.epuki.co.uk/press-release/ , https://ustc.dk/news/cm-biomass-becomes-northflare-energy/
- Part at fault: writer and checks (the capital table is not compared with the ownership facts in the company table).
- Should be mended before showing.

**5. The one number an investor needs is never stated.**
- The report has all the parts: Drax burned about 5.65 million tonnes of US wood in 2025, its own US mills made 2.3 million, and from April 2027 it needs about 1 million from all outside producers of any origin. So outside US mills supplied something over 3 million tonnes and will compete for at most 1 million, before merchant output. The report stops at "independent US mills compete for what is left".
- Part at fault: writer.
- Should be mended.

**6. The Highland Pellets row misses its exposure and its plan.**
- Words: "Runs a pellet mill at Pine Bluff, Arkansas ...".
- What is true: the OIC page the report cites (S61) says Highland supplies "a major power producer in the UK under a long-term contract". That is the most important fact about the company in this report and it is absent. On 23 March 2026 the Army Corps announced Highland's application for a biomass power plant with carbon capture next to the mill, a possible home outlet for pellets or fibre; also absent. The second "mill at Pine Bluff" in Timing is Highland FR, LLC (formerly Fiber Resources, limit raised from 150,000 to 180,000 tonnes); the report neither names it nor ties it to Highland.
- Pages read: https://oic.com/investments/highland-pellets , https://biomassmagazine.com/articles/highland-pellets-seeks-permit-for-biomass-power-ccs-project (its summary), https://adeq.state.ar.us/downloads/WebDatabases/PermitsOnline/AirDrafts/0684-AOP-R1-SOB.pdf
- Part at fault: search and writer.
- Should be mended.

**7. Ten mills have closed and not one is named.**
- Words: "counted ten US export pellet mills that have ceased operations".
- What is true: Enviva closed Amory, Mississippi (115,000 tonnes) in February 2025, and the Forisk post itself says two of the ten are Drax's small satellite mills in Arkansas, closed for operating trouble. The report keeps the averages and drops the names, the owners and the dates. It also lists the count as an event of 15 December 2026, when that is only the date of the post.
- Pages read: https://forisk.com/closed-export-pellet-mill-competitiveness/ , https://biomassmagazine.com/tag/pellets/10
- Part at fault: search and writer.
- Should be mended.

**8. Enviva's round gives part of a raise as if it were the raise.**
- Words: "Lightship Capital III LP bought 13,070,810 at USD 7.06 a share, USD 92.3 million in all for its part".
- What is true: each figure is right. But 35,834,243 shares at USD 7.06 is about USD 253 million, and the plan also carried a USD 1 billion first lien exit loan. The reader sees USD 92.3 million and no debt. Nothing is said of Enviva's finances since December 2024 beyond one "Not known" cell, for the largest US producer.
- Pages read: the Schedule 13D (S58) and the disclosure statement (S93). I did not see the closing size of the exit loan.
- Part at fault: writer.
- Should be mended.

**9. Events a principal would expect are missing.**
- Drax's pellet output fell to 1.9 million tonnes in the first half of 2026 from 2.1 million, partly from closing Williams Lake in Canada and partly timing. The report cites this page (S22) for the closed FCA case only.
- On 3 February 2026 Drax opened a consultation on more than 350 job cuts in the UK and the US.
- The data centre plan is told only from Drax's side. Dogwood Alliance, an opponent of Drax, wrote in October 2026, citing The Times, that an earlier version failed to win government funding and lost the North Yorkshire Council's support. An advocacy source, so it needs a second one, but the report should have looked.
- Pages read: Drax half year results, https://biomassmagazine.com/articles/drax-announces-restructuring-plan , https://dogwoodalliance.org/2026/10/uk-rejects-drax-plan-to-power-ai-data-center-by-burning-trees/
- Part at fault: search.
- Should be mended.

**10. Repetition and padding.**
- The Archer purchase is told five times (Capital twice, two company rows, the twelve months). Crossville's dryers take a risk row and a long entry for a USD 40,000 penalty. Seven of the sixteen entries of the last twelve months are Drax's own statements. "The United States is in the low risk category on the Commission's list" appears twice in a row, and the deforestation rule takes three policy entries.
- "UK customs counted 7.23 million tonnes ... in 2025" is a statistic, not an event.
- Data centres are out of scope, then get the longest entry in the report.
- Part at fault: writer and checks. Minor to moderate.

**11. Small wordings that trip a reader.**
- Trend 2: "The UK subsidy behind Drax Power Station ... ends in March 2027" with no word there that a new contract starts the next day. Read alone it says support stops.
- "about 30 percent of baseload output" (Policy, from Drax in December 2025) against 27 percent for the same contract in Drax's November 2026 slides (S12).
- "future demand from Drax Power Station is covered by its US Pellet Production business" (26 February) against "about 1 million from other producers" (23 November). Both are Drax's words; the report sets them down without noting that they differ.
- "Private (no US listing)" reads like a tool's label. Absence from an SEC ticker file is thin evidence that a company is privately held.
- The Japan rule rests on one sentence in an academic paper; a careful reader would want the ministry.
- Part at fault: writer and checks. Minor.

## 3. Company and capital rows

| Row | Verdict |
|---|---|
| Capital: Archer, 80 percent to Albioma, 2 July 2026, price not disclosed | Right (Albioma's release). The table is incomplete, see fault 4. |
| Drax Group plc | Role right (November 2026 slides); LSE listing consistent with its regulatory news. |
| Enviva, LLC | Right on mills, 5.5 million tonnes, six ports, 43.0 percent; the round is incomplete and misleading (fault 8). |
| Woodville Pellets LLC | Right (its own page). |
| Northflare Energy | Right (its owner's release of 29 September 2026); the move to sole ownership is omitted. |
| Archer Forest Products | Right. |
| Fram Renewable Fuels | Right as operator of five mills (audit of September 2026), but the row does not say that Fram now holds only 20 percent of Archer. Private ownership and "no round": could not verify beyond its own pages. |
| Highland Pellets | Right as far as it goes; leaves out the UK contract, the second mill and the power plant (fault 6). The USD 135 million is on OIC's page. |
| TTEP Lynemouth Power Ltd | Right. |
| TTEP | Right (50/50, effective 29 April 2026). |
| MGT Teesside Ltd | Right: 50/50 Macquarie and PKA; up to GBP 85 million, after GBP 80 million (Linklaters). |
| RWE AG | Role right (its Amer page). Listing not separately opened. |
| Sumitomo Corporation | Listing right; role misleading: Enviva had a Sumitomo contract rejected in 2024 (fault 2). |
| Orsted | Figures right for 2018; whether it still buys: could not verify. Listing not separately opened. |
| Mitsubishi Corporation | Figures right for 2018; whether the contracts survived Chapter 11: could not verify. Listing not separately opened. |
| Albioma | Right: KKR 94.5 percent, Bpifrance 4.4 percent. |

Missing: no company without which the niche cannot be understood. Graanul Invest is only named inside Woodville's row. Engie and Marubeni were in the same Enviva contract table as Orsted and Mitsubishi, and the choice of two among them is not explained.

## 4. What a principal would still want

1. The tonnes that independent US mills lose from April 2027, worked out, by producer, with each producer's contract end date.
2. The delivered cost of a tonne (fibre, freight, conversion) against the USD 203 export price: who makes money today.
3. The closed and at-risk mills by name, owner and capacity.

## 5. What is strong, and must survive a mend

1. The UK evidence: 5,812,544 tonnes from Drax's accounts, 3 million needed after 2027, the 2 and 1 split, and the Lynemouth terms, all from primary sources and correct.
2. The four trends: real, current to September and October 2026, on the niche, arithmetic sound.
3. The "Not known" column and most of the open questions: honest, specific, and neutral.
