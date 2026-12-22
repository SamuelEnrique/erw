# Verdict on geo_t4b.md, "Geothermal power in the US" (reader a, 22 December 2026)

**NOT YET. Score 6.5 out of 10 for "I would forward this to a partner".**

The numbers are sound and mostly come from primary filings. It falls short because the company section, the part a venture
investor reads first, is wrong or silent on four things a geothermal investor already knows: Sage's plant is running, who led
TerraWave's round (and that Ormat is in it), Invenergy's USD 765 million settlement, and Google's 3 GW framework with Fervo.
Web search worked. Pages were also opened with read_page.py. No other repository file was read.

## The seven lines

| Line | Pass or fail | Reason |
|---|---|---|
| 1. Niche sharp | Pass | Clear definition, in and out of scope, five sub-segments. Heat pumps, brine lithium and paired batteries are excluded with reasons. |
| 2. Trends | Pass, with a mend | Every Fact's figure agrees with its listed values (recomputed). All four series measure US geothermal. Trend 2 mixes two measures and hides its own headline. None of the four is about enhanced geothermal, cost or price. |
| 3. Companies and rounds | **Fail** | No listed company is given a venture round and every status checked is right. But Sage's row is wrong on the facts, TerraWave's round lacks its lead and its strategic investor, the Coso price includes batteries without saying so, and Invenergy's and Eavor's rows are misleading by omission. |
| 4. Last twelve months | **Fail** | Those checked are real and dated right. Missing: the Sage pilot on the grid (April, reported 19 August 2026), the Invenergy settlement (17 June 2026), the Google and Fervo 3 GW framework (March 2026), Ormat and Switch (12 January 2026). |
| 5. Open questions | Pass | Real ones: cost, thermal decline, price, delivery, lenders. Water loss is absent. Four of the five are mainly about Fervo. |
| 6. Neutral | Pass | No recommendation and no winner. The short seller's claims are attributed and set against Fervo's. |
| 7. Forbidden items | Pass | No projection drawn as data, no market-report seller, no pitchbook.com, no held grid's figure, no battery trend. One near-filler sentence, quoted in fault 9. |

## Faults, most serious first

1. **Sage Geosystems' operating plant is missing, and the row says the opposite.**
   - Words: "Its first power plant, with Ormat in Nevada, is due to be completed in 2027".
   - True: Sage's 3 MW pilot at Christine, Texas has been connected to the grid since April 2026 and intermittently sells power. It is "just the third of its kind to come online in the U.S." (Canary Media, 19 August 2026, https://www.canarymedia.com/articles/geothermal/sage-geosystems-next-gen-geothermal-online). Fortune says the same on 5 December 2026 (https://fortune.com/2026/12/05/viability-next-gen-geothermal-unclear-tipping-point-2027/).
   - In fairness: Sage's own projects page (S83) lists Christine as energy storage and Nevada as the "first commercial power generation facility". The writer dropped "commercial" and nobody looked past the company page.
   - The Stage paragraph and the twelve months are silent on it too. The row also leaves out that the 150 MW project is for Meta.
   - Part at fault: search (no news search per company), then writer (dropped a qualifier). **Blocks showing.**

2. **TerraWave's round has no lead, and the one backer named is not the lead.**
   - Words: capital row, "not named on the page cited"; company row, "Backed by UP.Partners."
   - True: Square One Labs led. Trust Ventures and Ormat New Ventures took part (ThinkGeoEnergy, 7 December 2026, https://www.thinkgeoenergy.com/terrawave-raises-22m-to-fund-laser-drilling-technology-for-geothermal/, which read_page.py opens). UP.Partners is a participant according to other coverage. Ormat's chief executive is quoted as an investor.
   - Ormat is the report's second company, so this is a link a partner would want. The newsroom page the report cites (S11) lists that very article.
   - "not named on the page cited" also reads as the tool talking about itself.
   - Part at fault: search (stopped at the index page), checks (a round of the last month without a lead should trigger one more search). **Blocks showing.**

3. **Invenergy's USD 765 million settlement is missing.**
   - Words: the row gives only "about USD 1 billion, June 2023".
   - True: on 17 June 2026 Invenergy agreed with the Interior Department to give up four offshore wind leases and redirect about USD 765 million to gas plants and geothermal projects in the West (https://www.thinkgeoenergy.com/invenergy-accepts-settlement-agreement-to-pivot-capital-from-wind-to-geothermal/; https://www.canarymedia.com/articles/offshore-wind/invenergy-offshore-wind-payout-geothermal). The split between gas and geothermal is not given in what I read.
   - Invenergy also says it "secured over a gigawatt of interconnection queue positions" this year, on the page the report cites as S87. That bears directly on trend 1.
   - Part at fault: search. **Should be mended before showing.**

4. **The Google and Fervo 3 GW framework is missing.**
   - True: signed in March 2026, non-binding, up to 3 GW through 2033. Google's option on about 600 MW would be the first project under it. It is in S22 and S21, both cited by the report many times, and the 10-Q says it does not oblige Google to buy.
   - The report gives the 600 MW option without the frame around it. An investor weighing Fervo's pipeline needs both the frame and the word "non-binding".
   - Part at fault: writer (left it out of pages it had read). **Should be mended.**

5. **The Coso price is put on the geothermal complex alone.**
   - Words: "Coso geothermal complex ... aggregate base purchase price | 340 million USD".
   - True: USD 290 million is for the geothermal complex and USD 50 million for two battery projects and geothermal leases (424B5, the row's own source S13). The Timing section does mention the batteries, but no line gives the split. Anyone dividing 340 by 105 MW gets the wrong price per megawatt.
   - Coso's 2025 EBITDA of USD 14 million on revenue of USD 60.7 million, in S12, is also left out.
   - Part at fault: writer, checks (one price for two assets). **Should be mended.**

6. **Trend 2 mixes two measures and buries its best fact.**
   - Words: "reported USD 42.4 million in geothermal lease sales for 2026 up to 8 October 2026 ... The highest yearly sum of bonus bids from 2003 to 2025 was USD 27.99 million, in 2008."
   - The chart is bonus bids and the 2026 figures are total receipts. The Fact half says so. A reader then meets a "highest" of 27.99 after a 42.4 and has to work out that 2026 is above any charted year on the wider measure. The four 2026 figures are never added (about USD 58.9 million) or said to be not addable. The title and the chart stop at 2025.
   - Part at fault: writer. **Should be mended.**

7. **Eavor's and Critical Energy's backers are thin or in the wrong order.**
   - "Backed by the Canada Growth Fund" leaves out OMV (led the C$182 million Series B), bp Ventures, Chevron's venture arm, Temasek and Microsoft's Climate Innovation Fund (The Logic, 16 June 2023, https://thelogic.co/briefing/canadian-geothermal-startup-eavor-closes-series-b-round/, for all but Microsoft; the round's total and Microsoft from a Venture Capital Journal search result). It is the corporate names a partner wants.
   - Critical Energy's list opens with MaC Venture Capital because the source is MaC's own partner's Substack. Susa Ventures and Upfront Ventures led, and the debt is venture debt from Silicon Valley Bank (https://www.thinkgeoenergy.com/critical-energy-raises-22m-seed-funding-for-modular-geothermal-power-plants/). TechCrunch gives USD 19 million seed and USD 3 million debt (search result only, the page refuses the reader).
   - Part at fault: search (one interested source taken as enough), checks (a round with no lead). **Should be mended.**

8. **The same few Fervo facts come back again and again.**
   - The 300 MW against 396 MW is in trend 1, a risk and an open question. The USD 4.8 billion conditional commitment is in the capital lead, the capital table, a risk, an open question and Timing. USD 7,000 and 5,500 per kilowatt appear three times. The 24°F a year appears three times.
   - It reads as a Fervo memo with a market around it, and as machine-made.
   - Part at fault: writer, checks (no limit on repeating one fact). **Should be mended.**

9. **Smaller points.**
   - "an officer sold some at USD 12.90 on 15 December 2026" is used as a price mark but sounds like insiders leaving. The Form 4 shows an option exercise and sale of 27,767 shares under a Rule 10b5-1 plan adopted on 3 September 2026. Give a closing price, or say it was a planned sale. Writer. Minor to moderate.
   - Controlled Thermal Resources: "Latest round ... 2023, from Stellantis", while the report itself describes about USD 245 million of convertible notes held by strategic investors (S20). The company row should mention them. Writer.
   - "the bank loan signed so far, about USD 421.4 million": the 10-Q says aggregate commitments, letters of credit and a tax credit bridge included. Writer. Minor.
   - Southern California Edison's row cites power "planned for 2028" from a February 2026 page, while the report says elsewhere that Fervo is renegotiating some Phase II deliveries into the early 2030s. The row does not warn that these may be the same contracts. Checks. Minor.
   - Trend 1: "the highest of any year from 2013 to 2025", when the series starts in 2001 and 2025 is the highest of all 25 years. An odd, weaker claim. Writer. Minor.
   - Trend 4: "Long-running fields carry much of the work" is near filler. Writer. Minor.
   - XGS Energy's USD 3 million ARPA-E award is one of eight awards of USD 2.6 million to 6.3 million and sits beside billion-dollar rows. The CTR row puts a USD 4.7 billion enterprise value in the Amount column beside cash raised. Writer. Minor.
   - Enel Green Power North America (sold out in January 2024) is padding in a list of 37 companies. Search or writer. Minor.
   - The lawsuit rests on two plaintiffs' law firms' pages (S14, S15). The docket or the complaint would be better. The rest of the reference list is one I would trust. Search. Minor.

Policy section: it helps. The December 2026 permitting act, the lease sales and the foreign-entity rule are all things a partner would use.

## Company rows

Right means the status and round agree with a page I read or with established coverage found today. "Not checked further" means nothing contradicted the row, but I did not open a page for it.

| Company | Mark |
|---|---|
| Fervo Energy | Right (public, FRVO); framework missing |
| Ormat Technologies | Right (public, ORA) |
| Calpine | Right (Constellation closed on 7 January 2026) |
| Constellation Energy | Right |
| BHE Renewables | Right (10 plants, 345 MW net, on its own page) |
| Berkshire Hathaway Energy | Could not verify, not checked further |
| Atlantica | Right as seller of Coso; ownership not checked further |
| Cyrq Energy | Right (Macquarie since 2021, Blue Mountain sold in 2025; no 2026 sale found) |
| Zanskar | Right (Series C and its undisclosed extension by Just Climate) |
| Quaise Energy | Right |
| Mazama Energy | Right |
| Sage Geosystems | **Wrong on its role**: plant at Christine, Texas on the grid since April 2026. Round right |
| XGS Energy | Right (March 2025; no later round found) |
| Rodatherm Energy | Right |
| Eavor | Status and latest round right; **backers misleading by omission** |
| Power Planet | Right |
| AlterG Resources | Could not verify (nothing found on ownership) |
| Controlled Thermal Resources | Status right; latest round leaves out about USD 245 million of convertible notes |
| Oriah Geothermal | Right (Wilks, Leon Power) |
| Invenergy | Status right; **leaves out the USD 765 million of June 2026**. Ownership agrees with 2022 and 2023 releases |
| University of Utah | Right |
| TerraWave Energy | Amount and month right; **backers wrong by omission: Square One Labs led, Ormat New Ventures is in** |
| Hephae Energy Technology | Right |
| Critical Energy | Amount and month right; **leads (Susa, Upfront) not named as such** |
| Nabors Industries | Right (USD 35 million; about 14% in one press source) |
| SLB | Could not verify, not checked further |
| Baker Hughes | Could not verify, not checked further |
| Turboden | Right (Mitsubishi Heavy Industries group) |
| NV Energy | Right on contracts and prices; ownership not checked further |
| Southern California Edison | Right on 320 MW (EIA); date may be stale |
| Google | Right |
| Amazon | Could not verify, not checked further |
| Meta Platforms | Right |
| Enel Green Power North America | Could not verify; padding |
| Open Mountain Energy | Partner at Star Peak right; Kaishan ownership not checked further |
| GreenFire Energy | Right (Series A, March 2022, Baker Hughes led; no later equity round found) |
| 400C Energy | Could not verify |

## Capital rows

| Row | Mark |
|---|---|
| Fervo, conditional commitment, up to USD 4.8 billion | Right |
| Ormat, offering, about USD 592.9 million net | Right (8-K) |
| TerraWave, USD 22 million | Amount right, **investors missing** |
| Coso, USD 340 million | **Misleading**: USD 290 million geothermal, USD 50 million batteries and leases |
| CTR, about USD 420 million debt being arranged | Right |
| XGS, ARPA-E, USD 3 million | Right |
| Quaise, DOE, up to USD 25 million | Right |
| University of Utah, up to about USD 35 million | Right |
| Mazama, USD 135 million | Right. The Series B alone is not stated by the company; one data site says USD 87.4 million under a headline of 140 million, so silence was correct |
| Quaise, Series B, USD 180 million | Right |
| Power Planet, not disclosed | Right |
| Hephae, Series A, USD 17.8 million | Right |
| Critical Energy, USD 22 million | Amount right, **leads not named** |
| Fervo, initial public offering, about USD 2.2 billion | Right |
| Zanskar, facility, USD 40 million | Right; leaves out Tierra Adentro Growth Capital, and that it can grow to USD 100 million |
| Ormat, convertible notes, USD 1 billion | Right (8-K) |
| CTR and Plum, about USD 4.7 billion enterprise value | Merger right (agreement of 8 March, announced 9 March); value not checked |
| Fervo, about USD 421.4 million | Right as commitments |
| Zanskar, Series C, USD 115 million | Right |
| Sage, Series B, over USD 97 million | Right |

## What a principal would still want

1. One table comparing the next-generation developers: megawatts running, being built and contracted, first power date, money raised, buyer.
2. Water loss as a risk and an open question: the short report the tool cites says about 30%, then 35% in June 2026, at Fervo's pilot, and Sage claims low loss.
3. What a dollar buys: price per kilowatt for Coso and Blue Mountain beside new-build cost.

## What is strong, and must survive a mend

1. Primary sourcing (SEC filings, BLM, NV Energy's plan, SCPPA) and careful status words: "not closed", "selected", "subject to negotiation".
2. The price evidence: USD 105 and 107 per MWh asked in Nevada, 60.56 to 90.16 paid in Southern California, about 90 implied for Google with its method stated.
3. The even treatment of Fervo against Morpheus Research, and the "Not known" column of the risks.

## What would take it to 8

Mend faults 1 to 5 (a dated news search for each private company, a required lead for every round of the last twelve months, the Coso split, the framework), add up trend 2's 2026 figures or separate them, and cut the repeated Fervo facts to one place each.
