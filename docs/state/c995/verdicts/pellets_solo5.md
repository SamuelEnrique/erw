# Verdict: US wood pellet production for export (pellets_m2), read alone

Reader: solo 5. Read on 22 December 2026. The twelve months run from 22 December 2025 to 22 December 2026.

How I checked: web search worked throughout (24 searches). I read 20 pages directly (Drax's two trading updates, half year results, completion release, capital markets day deck and 2025 annual report; the UK government's Lynemouth summary; both Forisk posts; the 9fin article; the Argus issue of 1 July 2026; EIA's September 2026 page; the UK customs API; the SEC Schedule 13D; two Companies House pages; NRDC; Bioenergy Insight; Drax's Arkansas release). Four pages refused me (three with 403, one with a certificate error), and the page reader refused EIA's form instructions on its robots file; that refusal stands and I did not read it another way.

## 1. One line

SHOW. Score 7 out of 10.

Every figure I checked against its source was right, and I checked about forty. What keeps it from 8 is not a wrong fact: it is two of the seven headline findings (the price finding and the UK share finding) that say more than their series bear, and one event of the twelve months that is missing.

## 2. The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Section 2 fixes the product (utility grade, for power stations abroad), the chain in five steps, the terms and what is out of scope. |
| 2. Every trend has a real number, a real series and its source | pass, narrowly | Four real series (Census, EIA, DESNZ) with values and sources; prose figures equal the tables wherever I recomputed. But finding 5 sets a price of unstated basis against a fob netback, and finding 2 rests on a series that starts in a trough year (faults 1 and 2). |
| 3. Companies and capital right | pass | 16 company rows and 8 capital rows: none wrong. 19 right, 5 right in part or not verifiable to the end (section 4 below). No listed company is given a venture round. |
| 4. The last twelve months | pass | All 13 events I checked are real and dated right. One event a principal would expect is missing: Drax's statement of February 2026 that its station stops burning Canadian wood (fault 5). |
| 5. Open questions | pass | Section 10 is the best part: nine questions specific to this market (Drax's output above 6 TWh, who holds the 1 Mt, what follows March 2031, Enviva's silence, the customs and EIA gap). None is generic. |
| 6. Neutral | pass | States and compares. No winner picked, nothing recommended. |
| 7. Forbidden items | pass | No projection drawn as data (forward prices are labelled as forward assessments of a named date; Forisk's and Drax's figures are labelled as theirs). No report mill, no pitchbook, no battery or storage trend, no held grid figure. No filler sentence found. |

## 3. Faults, most serious first

**Fault 1. The contract average is set against the wrong spot measure. Should be mended.**
Words: "US manufacturers' export sales averaged USD 228.07^ in January to September 2026 [T2], 15%^ above the July netback, where the gap in January was 25%^." And in section 3: "running contracts paid more than a new cargo would fetch."
What is wrong: the report says itself that EIA's price is "on a basis of delivery its page does not state", then compares it with a netback at the US port as if it were a port price. Its own tables argue against that reading. Series 1 gives the customs value alongside ship at the US port as USD 191.05 a tonne for January to October 2026, which sits inside Argus's netback range of USD 182.75 to 199.00. The UK customs value of GBP 171.62 a tonne is USD 215 to 240 at any rate between 1.25 and 1.40 (I looked up no rate), which brackets both EIA's USD 228.07 and Argus's delivered spot of USD 230.72. So EIA's figure looks like a delivered price. Set against delivered spot, the contract average was 11% above spot in January (228.35 against 205.43) and 1% below it in July (228.07 against 230.72): by July a new cargo fetched about what running contracts paid, the opposite of the sentence quoted. The USD 37 a tonne gap between EIA's price and the customs value is nowhere discussed, though section 10 discusses the tonnage gap between the same two sources. The customs value is also absent from the price table of section 3.
What is true: the figures are each right (I read the Argus issue: spot 230.72, netback 197.00 to 201.00, forward first quarter 230.00 to 236.00, second 215.75 to 221.75; EIA's page confirms September 2026). The comparison is not like for like. I could not establish EIA's basis.
Part at fault: writer (it joined two measures it had just called different), and checks (no check that two prices compared share a delivery basis).

**Fault 2. The UK share trend starts in a trough year. Should be mended.**
Words: "US exports leaned further on the United Kingdom as that date came closer. The United Kingdom took 55.2% of US pellet exports in 2023, 72.7% in 2025 and 74.6% in January to October 2026".
What is wrong: the series has three full years and begins in 2023, the year the report's own series 4 shows UK plant biomass generation at 20.64 TWh, its lowest since 2017. The Forisk post the report cites as S28 says the UK bought "an average of 67% of U.S. pellet exports" between 2020 and 2025 (I read it). With 55.2%, 70.3% and 72.7% for 2023 to 2025, the mean of 2020 to 2022 must have been about 68%. The share fell in 2023 and came back; it is a few points above where it stood, not a climb of twenty points toward the cliff. The report says "it starts only in 2023" under the table but not in the finding.
What is true: the fall in tonnage to other countries (4,285 to 2,770 thousand t, the Netherlands from 1,458 to 462) is real and is the sounder half of the finding.
Part at fault: search (the customs record was gathered from 2023 only; it goes back much further), and writer (the 67% was on a page it cited).

**Fault 3. The forward step is stated in the present tense from one issue of 1 July 2026, and its cause is the writer's. Should be mended.**
Words: "the forward market prices a step down of about USD 14 a tonne at April 2027" and "The forward prices carry the change in the UK contracts."
What is wrong: the only forward curve is from a free sample issue nearly six months old. The body says so ("No later issue is open"); the bold headline does not. The issue I read does not say the step between the first and second quarter of 2027 is the UK contracts. The step is real and larger than season alone (the third to the fourth quarter of 2026 moves USD 2.25), so the inference is fair, but it is an inference.
Part at fault: writer.

**Fault 4. "Debt was priced twice" when one bond was priced and one was not. Should be mended.**
Words: "Debt was priced twice in the twelve months, at 5.875% for the integrated buyer and in "the 9s area" for an independent producer" and "Two prices were set."
What is wrong: 9fin (29 July 2026, read) says the Graanul bond "would have come in the 9s area" and was shelved. That is price talk on a deal not done. And neither is debt for US pellet capacity: Drax's bond repaid a bridge for a solar and wind purchase, and Graanul is an Estonian group with one US mill. The body says all of this; the headline and "Two prices were set" overstate it. "At least 3.1 percentage points more" compares a price with a price talk across two credits of very different rating, and the report could not give Drax's rating.
Part at fault: writer.

**Fault 5. A missing event: Drax's station stops burning Canadian wood. Should be mended.**
Words: "about 1 Mt of undisclosed origin" and "of an origin Drax does not give".
What is true: NRDC's page of 16 March 2026 (read) reports, linking a Guardian article of 26 February 2026 headed "Drax power plant to stop burning controversial Canadian wood within next year", that the station "will no longer source any wood from Canada". Search results from several outlets say the same and add US-only supply from 2027; I could not open the Guardian page itself, so the wording of Drax's statement is unverified. Drax's 2025 annual report (read) shows 899,351 t of Canadian material burned at the station in 2025, on the same table the report took its US figure from. This narrows the origin of the outside 1 Mt and belongs in section 9 and in question 2 of section 10. It does not break the report's floor of 2.35 Mt.
Part at fault: search.

**Fault 6. Enviva after December 2024 is a blank, filled with a list from 2018. Should be mended.**
Words: "Enviva's list of contracts for the end of 2018 is the latest found."
What is wrong: the largest independent producer's exposure to April 2027 (1.87 Mt a year, 34% of capacity) rests on a list eight years old that predates a bankruptcy in which contracts were reopened. The report says so plainly, and my own two searches found nothing later than a shipping contract with Norden of November 2025. But the report's central question is what happens to producers other than Drax, and for the largest of them it has no present fact.
Part at fault: search.

**Fault 7. No exchange rate anywhere. Minor.**
Words: "The pages and tables read hold no exchange rate, so GBP and USD values are not set against each other."
What is wrong: this is honest, but it leaves the reader unable to set the UK customs value beside any US price, or Drax's GBP 34 a tonne beside a USD price, and it is what lets fault 1 stand.
Part at fault: search.

**Fault 8. A cost of USD 175 a tonne from a rounded percentage. Minor.**
Words: "a cost near USD 175^ a tonne (7 over 0.04; USD 156 to 200 if the 4% is a rounding of 3.5% to 4.5%)".
What is true: the annual report (read) says "based on $7 per tonne cost increase, equivalent to 4%" in a line about pellet sales margin a tonne. It does not say 4% of what. The report hedges, but the number is weaker than its place in the cost list suggests.
Part at fault: writer.

**Fault 9. Lynemouth's profit share is given in part. Minor.**
Words: "30% of profit above GBP 18 million a year returned".
What is true: the government summary (read) gives an excess returns mechanism with a lower and an upper rate of 30% and 60%. The upper rate is missing. I could not verify the GBP 18 million. The strike (GBP 154 in 2024 prices, GBP 110.46 in 2012 prices), the 27% cap and the sourcing terms are right.
Part at fault: writer.

**Fault 10. Reading 1 of section 5 is hard to follow and says "allowed to burn". Minor.**
Words: "the three UK stations are contracted or allowed to burn about 4.5 Mt a year from all origins".
What is wrong: no contract caps the burn; they cap the output that is paid. The report says so two sentences later. The third part of the sum compares a 2025 residual of US pellets (1.58 Mt) with a level from all origins (1.5 Mt); it holds as a floor but a partner will read it twice.
Part at fault: writer.

**Fault 11. The deal value of the TTEP combination was public. Minor.**
Words: "the completion release gives no sum of money".
What is true: S&P Global's headline of 17 November 2025 puts the deal at USD 5.9 billion. The report points to that announcement and did not read it.
Part at fault: search.

**Fault 12. Texture and sources. Minor.**
Tonne-exact figures in prose ("5,650,982 t^", "993,384 MWh^") read as machine-made; "Who is where" and "Latest money" are odd headings; the table of buyers from Enviva's 2018 and 2023 filings is old. A copy of Drax's bond notice on pdf.dfcfw.com stands where the exchange's own notice exists (the content is right); Mitsubishi's listing is sourced to an index page. The Bluefield price of GBP 561 million includes a dividend; Drax's own headline says GBP 548 million. SELC is an advocacy group and the report says so.
Part at fault: writer, search.

No fault blocks showing.

## 4. Company and capital rows

Company rows:

- Drax Group plc, public, LSE: DRX: right. 2.3 Mt US and 1.8 Mt Canada output of 2025, Canadian review ongoing: right (deck and trading update read).
- Enviva, LLC, private, AIP fund at 43.0%, rights offering of December 2024, 13,070,810 shares at USD 7.06, 35,834,243 new shares, 74,982,242 outstanding: right (Schedule 13D read).
- Woodville Pellets LLC, subsidiary of Graanul Invest, Apollo funds behind it: right (9fin, Paul Weiss in search).
- Northflare Energy, subsidiary of USTC, formerly CM Biomass: right (trade press in search; USTC sole owner since October 2025).
- Archer Forest Products, 80% Albioma since July 2026, Fram keeps 20%, about 180,000 t: right (Albioma release in search).
- Fram Renewable Fuels, LLC, private, owners not named: right as to status; no round found by me either. Press results tie it to Beasley Forest Products as a related company, which the report does not say; could not verify.
- Highland Pellets, LLC, private, OIC (formerly Orion) USD 135 million capital partnership: right (search); the year 2020 could not be verified.
- Highland FR, LLC, private: could not verify.
- TTEP Lynemouth Power Ltd, subsidiary, renamed from EP Lynemouth Power Limited on 22 June 2026: right (Companies House read).
- TTEP, joint venture of EPH and TotalEnergies at 50% each, completed 29 April 2026: right (search).
- MGT Teesside Ltd, subsidiary; up to GBP 85 million super senior funding in December 2024 after GBP 80 million in 2023: right (Linklaters in search). "Macquarie and PKA groups, half each": could not verify today; Companies House (read) shows one holder, Chaptre Holdings Limited, with 75% or more.
- RWE AG, public, Xetra; Amer on biomass since the start of 2025 and for TenneT alone from 1 May 2027 to 31 December 2028: right (RWE page in search).
- Albioma, private, owned by KKR: right as to owner; the 94.5% and 4.4% could not be verified.
- Sumitomo Corporation, public, TSE 8053: right.
- Orsted, public, Nasdaq Copenhagen: right.
- Mitsubishi Corporation, public, TSE 8058: right.

Capital rows:

- Drax term loan, GBP 0.3 billion, five years, October 2026: right (trading update read).
- Drax Finco bond, EUR 1 billion, 5.5 years, 5.875%, at 100%, priced 12 November 2026: right (search; proceeds repay the bridge of 1 June 2026).
- Drax purchase of Bluefield Solar Income Fund, GBP 561 million, enterprise value GBP 1,082 million, GBP 0.8 billion bridge, 31 July 2026: right (Drax's update of 17 September read; agreed 1 June, completed 31 July; GBP 548 million before the dividend).
- Graanul refinancing shelved, three-year bond "in the 9s area", EUR 229.7 million floating and EUR 347.6 million at 8.5%, both 2029, B3/B-/B-, reported 29 July 2026: right (9fin read). Not a price set (fault 4).
- Albioma, 80% of Archer, 2 July 2026, price not disclosed: right.
- Lynemouth contract, signed 8 July 2026, about GBP 260 million in 2024 prices: right (government pages; published 9 July).
- Drax supply contracts, 17 September 2026, no supplier named: right (release read: "has now substantively contracted all external volumes required for Drax Power Station").
- EPH and TotalEnergies, about 95.4 million shares, about 4.2% of capital, 29 April 2026: right; the value was public (fault 11).

Other figures checked and right: Drax station 2025, 5,812,544 t from the US of which 161,562 t non-wood (annual report); pellet EBITDA GBP 129 million and 143 million, GBP 64 million on 1.9 Mt in the first half of 2026; strike about GBP 147 and 163; 2 TWh for summer 2027; 11.4 TWh at GBP 90.8; about 3 Mt, 2 Mt own, 1 Mt third party (deck); UK customs 6,822,398 t and GBP 1,170.86 million for January to October 2026 (API, GBP 171.62 a tonne); EIA September 2026, 74 makers, 13.2 million tons, 0.94 and 0.97 million tons; Forisk's 14 Mt, 9.0 Mt, 62%, 73%, September 2038, ten mills, 118 against 433, 225 against 146 miles, 13 against 8.5 years; UK use 9.95 Mt in 2025; Argus spot, netback, forwards, freight, Gdansk cargo, Enea tender, Lynemouth unit 1; Drax's Arkansas mills idled from 1 November 2025; FCA closure 18 June 2026; Ofgem 9 December 2026; data centres 3 November 2026; USDA 17 December 2026. My searches found no US export mill closure dated in 2026, as the report says.

## 5. What a principal would still want

- Enviva today: its contract book past April 2027, output and debt. Without it the report sizes the cut and cannot say on whom it falls.
- Prices on one basis (delivered, or at the US port) and one currency, with a pellet price later than 1 July 2026.
- The mills by name with capacity, distance to port and buyer, so that the "9.0 Mt potentially affected" becomes a list of who is at risk.

## 6. What is strong

- Section 5: the need by station against the supply by owner, every step of the sum shown and each figure traceable. It is the report's argument and it holds.
- Finding 4 and series 3 and 4: the cut is announced and is not yet in exports, output or generation. A reader gains that and would not find it in the trade press.
- Section 10 and the plain marking of what was "not found": the report does not pretend to know Enviva's book, the 1 Mt supplier, or why customs and EIA differ.
