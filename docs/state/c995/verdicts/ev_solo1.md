# Verdict: Public EV fast charging in the US (ev_x), read alone, 22 December 2026

How this was checked: 13 web searches, then the shared search allowance was spent and four further searches were refused. After that I read pages directly (SEC filings, the Department of Energy's station pages, company newsrooms, Cox Automotive, the White House, the Federal Register, the IRS), about 35 pages in all. Every sum in the report that can be redone from its own figures was redone by hand. Rows I could not reach are marked "could not verify"; nothing below is taken from the repository.

## 1. The line

**SHOW, 7 out of 10.** A venture investor gains from it and could forward it with one caution attached (the EVgo debt and cash, fault 1). It is not an 8: the one valuation sum leaves out part of the debt, half the market (Tesla in the US) is called undescribed when the trade's standard quarterly count describes it, and three statements about what "the pages read" hold are contradicted by pages the report itself cites.

## 2. The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Five-step chain, terms, a stated scope and what is out of it; port, stall and connector kept apart. |
| 2. Every trend a real number, a real series, its source | Pass, with one weak series | All four series are real, sourced and reproduce: every growth rate, ratio and prose figure I recomputed equals the tables. Series 4.4 (gasoline) is a neighbouring subject that the section itself says cannot be turned into cost per mile. The 6.8 charges a port a day rests on a port count the report never prints (fault 3). |
| 3. Companies right, status and latest round | Pass | No row found wrong among 28 companies and 12 capital rows; no listed company given a venture round; GM and Walmart on Nasdaq and Blink's new name are all current. Several rows could not be verified (section 4). |
| 4. The last twelve months | Pass, with a gap | Every event I could check is real and dated right. Missing: Tesla's share of US fast ports falling below half and its 15% price rise (Paren, 13 October 2026), and national utilization. |
| 5. Open questions | Pass | Specific and dated (the committee's decision, 19 March 2027, 25 January 2027, the Buy America rule). One of them is answered in the filing the report cites (fault 5). |
| 6. Neutral | Pass | States and compares; no winner, no advice. Two framings lean one way (faults 6 and 10). |
| 7. Forbidden things | Pass | No projection drawn as data (run-rates and outlooks are labelled), no report mill, no pitchbook, no storage trend, no held-grid figure, no filler sentence worth quoting. |

## 3. Faults, most serious first

No fault is marked as blocking. Fault 1 is the nearest to it.

**1. The value of an EVgo stall leaves out part of the debt and counts restricted cash as cash.** Should be mended; the most serious.
- The words: "about USD 167,000 with the federal loan outstanding added and cash taken off" and "EVgo held USD 167.5 million of cash at 30 September 2026 against USD 210.7 million at the end of 2025".
- What is wrong: USD 167.5 million is cash, cash equivalents and restricted cash together. And the federal loan is not EVgo's only debt.
- What is true (EVgo 10-Q for 30 September 2026, the report's own S18, and the earnings release S19): cash and cash equivalents USD 98.7 million (USD 151.0 million at the end of 2025); restricted cash USD 53.3 million current and USD 15.5 million noncurrent; total long-term debt USD 316.6 million (USD 206.5 million at the end of 2025), with USD 103.6 million of new borrowing in the nine months. The filing also describes a USD 225 million committed bank term loan (the Voyager Credit Agreement, closed 23 July 2025, SMBC as agent), which the report never mentions. I could not read the debt note by instrument, so the split between the federal loan and the bank loan is not confirmed; the balance sheet total is.
- What it changes: with all long-term debt added the figure is about USD 188,000 a stall, and about USD 205,000 if only unrestricted cash is taken off (my arithmetic). The report sets its USD 167,000 "beside the laboratory's USD 180,100 to USD 285,300": the corrected figure is inside that range, not below it. The liquidity reading changes too: USD 98.7 million of free cash against USD 57.1 million used by operations in nine months.
- Part at fault: writer (it joined one loan and a cash total into a sum that reads as enterprise value), and checks (a "cash" figure that equals the cash flow statement's total with restricted cash should be stopped).

**2. Tesla in the US is called undescribed; the standard public count describes it.** Should be mended.
- The words: "Tesla is the largest network by far and the least described. Its 44,604 ports equal 54.1% of the national count of 82,392 (arithmetic); the true US share is lower, since its figure includes Canada." And in section 11: "Tesla's charging business in the US: its US port count alone, its prices ... The pages read give only world totals and a list that joins the US and Canada."
- What is true: Paren's third-quarter report, published 13 October 2026 and carried the same day by Electrek, InsideEVs and EV Infrastructure News, gives Tesla 49.3% of US fast charging ports, down from 54.3% a year earlier; Tesla's non-member price USD 0.569 a kWh, up 15% over the year, and its member price USD 0.396, up 9%; non-Tesla networks near USD 0.533 for a fifth quarter; national utilization 15.9% against 15.8% the quarter before (21.1% in the top 30 markets, 11.0% outside them, 31.8% in Los Angeles); 80,964 ports at 14,614 stations; Tesla 1,287 of the 4,106 ports added, IONNA second with 378, Walmart third with 344. (Read at electrek.co/2026/10/13/tesla-still-leads-us-supercharger-growth-but-its-raised-prices/ and evinfrastructurenews.com.)
- What it changes: the report's headline on price ("up 2.8%") misses that the rise is Tesla's and that the rest of the market has not moved; its headline on use has no utilization figure; its share for Tesla is a bound five points above the published one.
- Part at fault: search (the quarterly count the trade reads was never gathered; the report took a retelling of a different publisher's summary, S13, in its place).

**3. The charges-per-port figure rests on a port count the report does not show, and that count disagrees with the one it does show.** Should be mended.
- The words: "about 6.8 charges a port a day (arithmetic)" and "about 208 charges a port a month (arithmetic from [S13])".
- What is true: S13 (the Transportation Energy Institute's summary on convenience.org) gives 80,547 ports at 14,565 stations. 50.3 million over 92 days and 80,547 ports is 6.8. The report prints only the Department of Energy's 77,269 for 30 September 2026; with that count a reader gets 7.1. Two counts of the same thing 3,278 apart, one of them hidden.
- Part at fault: writer (an arithmetic figure without its denominator) and checks.

**4. A reliability figure sits on a cited page and the report says none was read.** Should be mended.
- The words: "Reliability: the only measure read is IONNA's first place among fast chargers in the J.D. Power 2026 study [S29]."
- What is true: S13 itself gives a national first-attempt success rate of 94.4% in the quarter, against 94.5% the quarter before. The same page gives 36% of newly deployed chargers rated 400 kW or more (27.5% the quarter before) and 6.2 ports for each new station (5.3 a year earlier), both of which bear on the report's cost of a 350 kW port and neither of which is used.
- Part at fault: writer.

**5. An open question is answered in the filing the report cites.** Should be mended.
- The words: "the pages read do not say how many credits remain."
- What is true: note 3 of EVgo's 10-Q (S18) says USD 14.8 million of consideration had been received for charging credits whose revenue timing is uncertain, expected to be recognized over the next 2.3 years; contract liabilities fell from USD 102.8 million to USD 74.1 million in nine months; deferred revenue of USD 53.0 million is scheduled as USD 7.2 million in the rest of 2026, USD 23.6 million in 2027, USD 16.6 million in 2028 and USD 5.6 million in 2029. That is the runway of the breakage line the report makes its fourth finding.
- Part at fault: search (the note was not gathered) or writer; either way a check on "the pages read do not say" would have caught it.

**6. The lead finding compares against a record quarter without saying so.** Should be mended.
- The words: "New electric vehicle sales in the third quarter of 2026 were 262,649, 39.5% below the same quarter of 2025 [S26]." And in section 10: "Whether new sales recover from 6.4% of the market".
- What is true: the same Cox page says the third quarter of 2025 was the best quarter ever, inflated by buyers rushing before the federal credit expired; that the third quarter of 2026 was up 6.1% on the second; that share rose to 6.4% from 5.8%; and it ties the rise to gasoline "well above $4 a gallon". The source's own title is "EV Sales in the U.S. Continue to Rise". The report's figure is right; the reader is not told the base was a one-off, although section 8 records the credit's end on 30 September 2025.
- Part at fault: writer.

**7. "Priced private money" is not what a venture reader means by priced.** Should be mended.
- The words: "Priced private money came to USD 40.0 million (10 + 27 + 3.0, arithmetic)" and "USD 40.0 million of priced private money in the twelve months, in three raises".
- What is wrong: none of the three has a disclosed valuation (the report says so itself: "any private round's valuation"), and Mitra EV's USD 27 million is equity led by Ultra Capital plus a credit facility from S2G Investments, not split. The sum is "private raises with a disclosed amount, part of it debt". Equity is at most USD 13.0 million plus an unknown share of USD 27 million.
- Part at fault: writer.

**8. "The next five networks on the list" is not the list cited.** Minor.
- The words: "The next five networks on the list, Electrify America, EVgo, IONNA, Walmart and Rivian, have 16,471 ports of all speeds between them".
- What is true: on S3 (read 22 December 2026) ChargePoint has 94,316 ports of all speeds, Blink 22,338, Red E Charge 5,151 and EV Connect 4,437, all above some of the five named. The five are the next in the report's own table of owners. The sum and the 20.0% are right.
- Part at fault: writer.

**9. Series 4.4, gasoline, bears on a neighbouring subject.** Minor.
- The words: "The series does not show cost for each mile: that needs each vehicle's consumption, which the pages read do not give."
- The series is real and its figures agree with the prose, but the one use made of it ("The price of one gallon bought 6.2 kWh") tells an investor in charging little. The fact that would tie it to the niche, that the source on sales credits gasoline above USD 4 for the 2026 recovery, is not drawn.
- Part at fault: writer.

**10. "The gain in margin is the gain in breakage" says more than the filing.** Minor.
- The words: "Had network fees stayed at their level of a year earlier, the margin would have been USD 19.4 million (arithmetic): the gain in margin is the gain in breakage."
- The arithmetic holds (28.0 less 8.6), but the report's own account is that fees rose "mainly" from unused credits, and regulatory credits rose USD 3.9 million as well. Depreciation of USD 18.7 million in the quarter, on the same page of the filing, would have shown what the margin is before it meets the cost of the stall.
- Part at fault: writer.

**11. EVgo's reported energy was not used.** Minor.
- The report works out kWh from 4,020 stalls, 283 kWh and 92 days (about 104.7 GWh, my arithmetic) and warns the result is "somewhat understated". The release it cites (S19) reports network throughput of 103 GWh. The per-kWh figures move by under 2%.
- Part at fault: search.

**12. Machine-made phrasing a partner would notice.** Minor.
- "the pages read" or "the passages read" about fifteen times; "The national laboratory now called the National Laboratory of the Rockies"; "Charging given free by carmakers to their buyers". None is wrong. The section title "The sum that decides the market" is the one phrase that leans toward a judgement.
- Part at fault: writer.

**13. Sources a careful investor would weigh.** Minor.
- WattUp USA stands among ten networks on its own press page, with a facility "arranged by Founders First Advisory" and no lender; the report flags this three times, which is right, but its place in the table of networks beside Tesla is generous. S72 is a repost site (vcaonline.com) for a Business Wire release. S13 is a trade association's retelling of an institute's summary. No report mill, no pitchbook.
- Part at fault: search.

Not a fault: the Revel and Voltera date. The deal was announced on 26 May 2026 (Voltera's own post); Revel's site says "Revel is now part of Voltera" with the date 30 June 2026. The report's date is the completion.

## 4. Company and capital rows

Companies:

- Tesla, public (Nasdaq): right. 84,465 connectors and 8,904 stations, and 73,817 a year earlier, confirmed in the Q3 2026 update; "over 600 stalls" confirmed.
- EVgo, public (Nasdaq): right. 5,530 stalls, 4,020 public, 120 for autonomous fleets, 1,390 eXtend confirmed; LS Power's votes 56.81% in the 13D, "approximately 56%" in the release.
- Electrify America, subsidiary of Volkswagen with Siemens: right. "more than 6,200 chargers at over 1,200 stations", 700 chargers and 140 stations a year, confirmed in the release of 30 November 2026. The 2022 round as I know it; not re-read.
- IONNA, private joint venture of eight carmakers: right. 180 sites and over 40 Circle K sites confirmed in its release of 30 September 2026.
- Mercedes-Benz High-Power Charging, private joint venture with MN8 Energy: right by what I know; page not re-read.
- bp pulse, subsidiary of bp: right. Still operating in the US in October 2026; no sale found. 902 ports on the list on 22 December against the report's 892 a day earlier.
- Rivian, public (Nasdaq): right. The 95% figure could not be verified.
- Francis Energy, private: right for 200 stations, 12 states, 1,200 sites in development and the USD 30 million of September 2024 (its page calls it construction financing). Alliance's 15.2%: could not verify.
- WattUp USA, private: right as the company states it; the claim itself cannot be verified by anyone.
- Revel, subsidiary of Voltera: right. 100 live stalls and 260 coming confirmed on its page.
- Walmart, public (Nasdaq): right. Moved from the NYSE in December 2025; 100 stores in 20 states confirmed.
- Pilot, subsidiary of Berkshire Hathaway: right. 332 locations, 1,430 stalls, 20 and 100 added, three Megacharger sites confirmed.
- Costco, public (Nasdaq): right.
- General Motors, public (Nasdaq): right. The move from the NYSE was set for 17 November 2026; I read the announcement, not a confirmation after the date.
- ChargePoint, public (NYSE): right. First positive adjusted EBITDA of USD 1.3 million on revenue of USD 120.7 million, up 14%, confirmed. The two workforce cuts: could not verify.
- Kempower, public (Nasdaq Helsinki): right on status. Its figures: could not verify (the interim report was too large to read).
- BTC Power, subsidiary of E.ON: right by what I know; not re-read.
- Alpitronic Americas, subsidiary: right. USD 33.94 million, Fort Mill, February 2027 confirmed.
- Electric Era Technologies, private: right on status; no later round in its releases to October 2026. The Form D figures: could not verify.
- EcoG, private: right. EUR 16 million Series B, 26 November 2025, led by GET Fund with Extantia and Bayern Kapital.
- EnviroSpark, private: right. Form D confirmed: USD 3,013,128 sold of USD 11,500,000, equity, first sale 26 March 2026, two investors.
- Blink Energy, public (Nasdaq): right. Name changed 9 December 2026; 1 for 30 on 11 December 2026; Nasdaq's date 25 January 2027.
- Voltera, private, EQT majority and Global Infrastructure Partners minority: right.
- L-Charge, private: right. USD 10 million of equity, 19 January 2026, Ultra Capital with the founder.
- SparkCharge, private: right. USD 15.5 million Series A-1 led by Monte's Fam and a USD 15 million loan (from Horizon Technology Finance), 21 May 2025.
- EV Realty, private: right. NGP's USD 75 million of September 2025 and Outpost's investment of November 2025 on its own news list; no 2026 raise there.
- Mitra EV, private: right. USD 27 million on 3 February 2026: equity led by Ultra Capital, a credit facility from S2G Investments.
- LS Power, private: right.
- Terawatt Infrastructure, Gravity, Red E Charge (the three without a full record): could not verify today; nothing I know contradicts them.

Capital rows:

- LS Power's offer, USD 2.00 a share, 2 November 2026, non-binding: right. 59% above the close of 30 October (USD 1.26) confirmed; USD 271.7 million follows from 141,715,720 Class A shares less the 5,882,352 LS Power holds.
- Revel into Voltera, 30 June 2026, amount not disclosed: right (announced 26 May 2026).
- Federal loan guarantee amended, 29 April 2026: the amendment and its date are right (the First Omnibus Amendment Agreement). The new and old ceilings, the USD 229.4 million and the USD 409.0 million: could not verify. At 31 March 2026 the filing showed USD 142.6 million outstanding and USD 919.3 million open to borrow.
- Terawatt, up to USD 300 million, USD 150 million committed, 24 June 2026, RBC, SMBC and UBS: right.
- WattUp USA, at least USD 130 million, 12 March 2026, no lender named: right as announced.
- Mitra EV, USD 27 million, 3 February 2026: right.
- L-Charge, USD 10 million, 19 January 2026: right.
- EnviroSpark, USD 3,013,128 of USD 11,500,000, from 26 March 2026: right.
- Francis Energy and GoodFinch, 14 January 2026: could not verify.
- Alpitronic Americas, USD 33.94 million, 18 November 2026: right.
- EVgo's sale of its 2025 section 30C credits, USD 7.7 million: could not verify.
- Alliance's holding in Francis Energy carried at zero: could not verify.
- Missing row: EVgo's own borrowing in the period (USD 103.6 million of proceeds from long-term debt in nine months, and the bank term loan of July 2025 it draws on).

Policy and counts checked in passing: H.R. 1520 signed 12 December 2026 and running to 19 March 2027, right; the Buy America notice of 12 February 2026, 55% to up to 100%, comments to 16 March 2026, right; the Western District of Washington ruling and California's USD 379 million, 23 January 2026, right; section 30C ending after 30 June 2026 and the vehicle credit after 30 September 2025, right; 82,429 DC fast ports on the Department of Energy's page on 22 December 2026, in line with 82,392 a day earlier; the five states named are the five largest. Public Law 119-75's three amounts, the budget's two, H.R. 8870, H.R. 9170, the Senate text, the vehicle rules and the laboratory's cost ranges: could not verify.

## 5. What a principal would still want

- Tesla in the US from the public quarterly count: share of ports (49.3%), its price against the rest of the market, and national utilization by market, since the report's whole argument is ports against cars.
- EVgo's full balance sheet in the stall sum (all debt, free cash, depreciation of USD 18.7 million a quarter) and the runway of the carmaker credits (USD 14.8 million, 2.3 years).
- One operator besides EVgo with a number for use or price (IONNA's and Walmart's 400 kW builds, 36% of new chargers), so the unit sum is not one listed company's alone.

## 6. What is strong, and must survive a mend

- The arithmetic is honest and exact: every figure I redid (some sixty) matches, each is marked as arithmetic, and every run-rate, bound and outlook is labelled as such.
- The split of EVgo's network revenue into energy sold and fees and credits (77.8% of the rise), set against running cost, is the finding a partner would repeat; it comes straight from the filing and reproduces.
- The capital and policy tables are primary-sourced, current to the week (GM's and Blink's changes of November and December 2026, the stopgap of 12 December) and candid about what has no price; sections 10 and 11 name real, dated unknowns in place of generic ones.
