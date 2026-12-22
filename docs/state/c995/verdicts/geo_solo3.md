# Verdict: Geothermal power in the US (geo_p1), read alone

Reader: solo 3, chain 995, 22 December 2026. Web search worked throughout: 30 searches answered, none refused. 4 pages read directly (Fervo's third-quarter release on sec.gov, Ormat's Coso release on sec.gov, the Plum and Controlled Thermal Resources release of 1 October 2026 on sec.gov, and the FRVO price history on stockanalysis.com). The arithmetic of every worked-out figure I could reach from the report's own numbers was redone by hand.

## 1. The line

**SHOW. Score 8 of 10.**

I would forward this to a partner as it stands. Every company status, round, event and price I checked against the outside world matched, and the report's own sums hold. What keeps it from a 9 is listed in part 3: two figures for one thing in the central table, two price floors whose assumptions are not stated, a federal report on this exact subject that the tool could not open, and a number of small wording and naming slips.

## 2. The seven bar lines

| # | Bar line | Result | Reason |
|---|---|---|---|
| 1 | The niche is defined sharply | Pass | Section 2 fixes it to US geothermal electricity, lays out the chain step by step with who does each, defines the terms, and names what is out (heat pumps, direct heat, lithium, non-US plants, batteries). |
| 2 | Every trend has a real number, a real series and its source | Pass | Five series (4.1 to 4.5), all from EIA or Berkeley Lab files with a source line. Every prose figure I recomputed equals the table values (sums of 1,453.2 MW and 106 units, 520.8 and 512.5 MW, 6.6% and 85.4%, 5.9%, 60.0%, 21 of 23 years, 106.9 MW). Each series measures what its words say and each says what it does not show. No projection is drawn as a series. |
| 3 | Companies right, true status, latest round | Pass | 27 company rows and 18 capital rows: none found wrong on status or on a round. No listed company is given a venture round. Small slips only: Turboden's parent named as "Mitsubishi", Baker Hughes with no exchange, Mazama's founding backer left out. |
| 4 | The last twelve months are stated | Pass | 15 dated entries; every one I searched is real and dated right or within a day. The ones that matter are there (IPO, Google contract, first block, short report, federal loan, Coso, permitting act). Missing: the CBO report of December 2026 (the report says it could not open it) and the conditions of the federal loan. |
| 5 | The open questions are named | Pass | Eleven questions, all specific to this market and dated where a date exists: loan closing, 300 MW of rights for 396 MW, which Phase II contracts slip, temperature and water at Cape Station, Nevada's commission, Coso closing, the Plum deadline, superhot flow tests, queue reality, the foreign-entity rules. None is generic. |
| 6 | Neutral | Pass | It states and compares. Allegations are reported as allegations with Fervo's answer beside them. No winner picked, nothing recommended. The section title "The sum that decides the market" is the only rhetorical touch. |
| 7 | None of the forbidden things | Pass | No report mill, no pitchbook, no held grid figure (prices are CAISO only), no trend or title on batteries or storage (batteries appear only as part of the Coso price), no filler sentence found. One borderline item, not a failure in my reading: NLR's modelled 2026 costs stand in tables beside reported figures without the word "modelled" (fault 7 below). |

## 3. Faults, most serious first

No fault blocks showing.

**1. Two figures for blocks 1 to 11 of Cape Station.** Should be mended. Tool part: checks (and writer).
- Words: "505 MW at the site against 495 MW† in blocks 1 to 11" (section 5 table) and "Blocks 1 to 11 of Cape Station, 499 MW†, equal 36.9%† of it" (section 5, reading 2). Finding 5 says "505 MW in all at Cape Station, against 495 MW† of contracted blocks".
- What is wrong: the same eleven blocks are 495 MW in the table and 499 MW four paragraphs later, in the section the report calls decisive.
- What is true: 99 + 400 = 499 MW of blocks; 99 + 396 = 495 MW is what is contracted from them. Finding 5 words it correctly ("contracted"); the table drops the word. A check for two values of one named thing should have stopped it.

**2. The two price floors rest on assumptions the prose does not state.** Should be mended. Tool part: writer.
- Words: "The USD 4.7 billion† added is at least USD 90.3† per MWh if all 396 MW run in every hour; the 658 MW sold before works out to at least USD 83.3† on the same basis." Table: "USD 7.2 billion over 658 MW x 8,760 hours x 15 years".
- What is wrong: "at least" is a claim of a bound. It holds for the Google contract only if the whole change in contracted revenue between the two quarter ends is the Google contract, in a quarter when Fervo was, by the report's own account, renegotiating Phase II deliveries. It holds for the earlier 658 MW only if every one of those contracts runs 15 years; the report cites a term for Shell's alone and says in section 11 that it does not know the capacity each earlier buyer holds. A longer term on any of them lowers the true floor.
- What is true: the inputs are right. Fervo's release reads "1,054 megawatts of capacity under binding power purchase agreements, representing approximately $11.9 billion in contracted revenue" against "658 megawatts and approximately $7.2 billion at the end of the second quarter of 2026", and calls the Google contract "15-year, grid-connected, take-or-pay" (sec.gov, exhibit 99.1 of 9 November 2026). The arithmetic is right (90.3, 83.3, 791 per kW a year, 11.3%, 14.4%). The mend is one sentence naming the two assumptions.

**3. A federal report on this exact subject, and the Nevada ruling, were not read.** Should be mended. Tool part: search.
- Words: "The Nevada commission's own records and a Congressional Budget Office report on geothermal power of December 2026: neither site could be opened. A reader may look at puc.nv.gov and cbo.gov."
- What is wrong: the report is honest about it, but 250 MW of the 1,354 MW in the first finding waits on that commission, and the CBO paper speaks directly to finding 3. Telling a paying reader to go and look is a line a partner would wince at.
- What is true: a search lists the paper at cbo.gov/system/files/2026-12/62616-geothermal.pdf; coverage of it says CBO calls enhanced geothermal systems generally considered prohibitively expensive. I did not open the PDF itself. My own search found no report of a December 2026 decision by Nevada's commission either, so the report's "no decision is reported" may simply be true today.

**4. The yardstick for the contract prices is a spot average at another state's hub.** Should be mended. Tool part: writer.
- Words: "The one new contract whose revenue is published works out to at least USD 90.3† per MWh; an old conventional field earns USD 66.0†; California's southern hub averaged USD 32.23." and "That floor is 2.8 times† the 2025 SP15 average".
- What is wrong: a 15-year firm take-or-pay price in Utah is set against the simple hourly average of a solar-depressed day-ahead hub, and the multiple (2.8 times) is then printed. The caveat is given twice ("the hub is a yardstick"), but the report never says why this hub. It has a reason at hand and does not use it: the earlier buyers it names (Southern California Edison, Clean Power Alliance, Desert Community Energy) are Southern California buyers, so SP15 does bear on the USD 83.3 row. The years are also "averaged by UTC year", which a partner will not expect.
- What is true: the SP15 figures are a permitted CAISO series and the report labels them. The fault is the weight the headline gives the comparison.

**5. The headline capital sum is gross.** Minor. Tool part: writer.
- Words: "About USD 4.9 billion† was raised or committed in the 12 months, more than half of it by Fervo and a third by Ormat".
- What is wrong: it counts Ormat's USD 1,000 million convertible in full although, as the table itself says, "part bought back convertible debt due 2027"; it counts Fervo's project loan at its commitment, which includes a letter of credit facility; and Ormat's money is corporate, not US geothermal alone.
- What is true: coverage of the closing says Ormat used the proceeds to repurchase about USD 285.9 million of its 2027 convertibles and about USD 25 million of shares. Fervo's USD 421 million was a USD 309 million construction-to-term loan, a USD 61 million tax credit bridge and a USD 51 million letter of credit facility (Business Wire, 19 March 2026). The sum 4,855.7 is arithmetically right and the report says the kinds differ.

**6. Two "unknowns" that are over-literal.** Minor. Tool part: writer.
- Words: "Whether Ormat's share sale closed" with "Ormat had filed no report of the closing by 22 December"; and "Whether blocks 2 and 3 reached commercial operation by 1 January 2027".
- What is wrong: an underwritten offering priced on 8 December for delivery on or about 10 December is not an open question of the same rank as a USD 4.8 billion loan, and companies rarely file a report of such a closing. The second is in the past tense about a date ten days ahead.
- What is true: the pricing (7,117,438 shares at USD 84.30, delivery on or about 10 December 2026) is confirmed by Ormat's 8-K exhibits. I found no closing notice either.

**7. NLR's modelled costs are not called modelled where they are shown.** Minor. Tool part: writer.
- Words: table title "What a MWh costs on NLR's baseline, 2026"; finding 3: "puts an enhanced geothermal binary plant in 2026 at USD 10,962 to USD 13,544 per kW".
- What is wrong: the 2025 baseline's values for 2026 are projections from a 2023 base year (the report's own reference T8 says "projected costs by technology, 2023 to 2060"). The tables give the case and the dollar year but never say the number is modelled, and they sit beside Fervo's reported USD 7,000.
- What is true: the text does say "it is a benchmark, not Fervo's cost" and the figures are not drawn as a series, so I do not count this against bar line 7.

**8. Turboden's parent.** Minor. Tool part: search.
- Words: "Subsidiary; wholly owned by Mitsubishi, in the words of Fervo's prospectus".
- What is true: Turboden's own release of 7 April 2026 calls Turboden S.p.A. "a Mitsubishi Heavy Industries Group company". "Mitsubishi" alone points at a different company.

**9. Baker Hughes has no exchange.** Minor. Tool part: search.
- Words: "Public (ticker BKR)". Every other listed company in the report carries its exchange. Baker Hughes is listed on Nasdaq.

**10. Mazama's founding backer is not named.** Minor. Tool part: search.
- Words: "Private; backed by Centaurus Capital, Doerr Capital, ConocoPhillips and Shell Ventures, among others".
- What is true: TechCrunch's headline of 17 September 2026 is "Khosla-backed Mazama Energy just raised $135M"; Khosla Ventures and Gates Frontier returned in the round. A venture reader will look for Khosla first.

**11. Invenergy's acres: two figures, not reconciled.** Minor. Tool part: writer.
- Words: "more than 151,000 acres by its own count" (section 6) and "then Invenergy (181,000)" for federal leases alone (section 8).
- What is wrong: the federal part is larger than the whole. The dates differ (September and December 2026) and Invenergy bid in the autumn sales, but the report does not say so. Canary Media in June gave 45 leases and 144,000 acres. Fervo's "about 670,000 acres" against "about 348,000" federal is explainable the same way and is also left unexplained.

**12. Dates compressed or second-hand.** Minor. Tool part: search.
- "12 May 2026: Fervo priced its initial public offering at USD 27.00 a share and listed on Nasdaq": priced on the evening of 12 May, began trading on 13 May (Bloomberg, TechCrunch).
- "Endurance Energy ... reported 15 June 2026": announced 11 June 2026 (TechCrunch, SiliconANGLE); 15 June is the trade publication's date. The report does say "reported".
- "Ormat signed on 25 November 2026 to buy Coso": Ormat's release is dated 30 November 2026 and gives no signing date. Could not verify 25 November; it may stand in the prospectus supplement (S8).
- The Hephae capital row names no lead; Axios (9 July 2026) gives Susquehanna Sustainable Investments and Underground Ventures as co-leads. The company row lists both as backers.

**13. "Binding" is generous for Zanskar's 100 MW.** Minor. Tool part: writer.
- Words: "Binding contracts between a named seller and a named buyer cover up to 1,354 MW†".
- What is true: Zanskar's own headline says it "inks" the agreement, but trade coverage describes it as subject to approval of NV Energy's 2026 resource plan, and Amazon's own page (as the report's buyer row has it) says it is "working with NV Energy to add" the 100 MW. The report does say "250 MW† waits for Nevada's regulator" in the same finding, so the reader is not misled, only the adjective is strong.

**14. Stilted or machine-made wording.** Minor. Tool part: writer.
- "Listing by merger" and "agreed to list by merger": the report never says SPAC or special purpose acquisition company, the term every investor uses for Plum.
- "3 measures of 1 plant", "The 2 set against each other", "1 of its 2 EGS pilots": single digits as numerals read as machine output.
- "nearly 71,411" acres: "nearly" before an exact figure.
- "the terms of Cape Station's preferred equity": mentioned once, in section 7, and never introduced.
- The dagger stands on several dozen figures; in finding 1 and section 5 it clutters the line.

**15. Sources a careful investor would weigh lightly.** Minor. Tool part: search.
- S105, "GCN, a news site", carries the 105 MW of added transmission, a number finding 5 and open question 2 turn on; Fervo's own announcement of 18 November 2026 should be the source. I did not verify this figure independently.
- S85, a 2023 presentation, for who owns Cyrq today; S70, a 2023 release, for who owns Invenergy today.
- S17 and S18, plaintiffs' law firms, for the complaint and the deadline (used only for those, and the deadline of 19 January 2027 is confirmed elsewhere).
- S98, an investor's own Substack, for Critical Energy (backed up by S133).
- No report mill, no pitchbook, no crunchbase.

## 4. Company and capital rows

Company rows:

- Calpine: right (Constellation, Nasdaq: CEG, closed 7 January 2026; known to me, not searched again).
- Ormat Technologies: right on status (NYSE: ORA). The 1,358 MW and 1,853 MW and the backlog: could not verify.
- BHE Renewables: right (Berkshire Hathaway Energy; known, not searched). The 86 MW contract: could not verify beyond the cited trade report.
- Atlantica: right (Energy Capital Partners since 12 December 2024; sale of Coso to Ormat confirmed, closing expected toward the end of the first quarter of 2027).
- Cyrq Energy: right as far as found (a Macquarie infrastructure fund bought it in 2021; Blue Mountain sold to Ormat for USD 88 million in 2025; no change of owner found in 2026).
- Fervo Energy: right (Nasdaq: FRVO; 36 MW operating, 466 MW under construction, 1,054 MW and about USD 11.9 billion, about 670,000 acres, cash USD 1.9 billion and debt USD 301.6 million, all read in its release).
- Quaise Energy: right (private; Series B USD 180 million at final close in August 2026, USD 134 million at first close in July, Prelude led, Nabors USD 35 million; 50 MW agreement with Google, 17 November 2026).
- Mazama Energy: right (private; USD 135 million, 17 September 2026, Series B led by Centaurus and Doerr); Khosla Ventures missing from the backers.
- Sage Geosystems: right (private; Series B over USD 97 million, January 2026, co-led by Ormat with USD 25 million and Carbon Direct Capital; Meta partnership of August 2024).
- Zanskar: right (private; Series C USD 115 million, January 2026; USD 40 million facility; 100 MW with NV Energy for Amazon, pending the commission). Just Climate as co-lead of the facility and the Elko County clearance: could not verify.
- XGS Energy: right (private; latest found is USD 13 million, March 2025; no later round found. Axios then reported a planned growth round of USD 60 million to USD 100 million; no close found).
- Rodatherm Energy: right (private; Series A USD 38 million, September 2025). The December 2026 loop start: could not verify.
- Controlled Thermal Resources: right (private; merger with Plum Acquisition Corp. IV announced 9 March 2026 at about USD 4.7 billion pro forma enterprise value, not closed; the about USD 245 million is existing convertible debt held by strategic investors, per the release of 1 October 2026, which expected a close in the fourth quarter of 2026).
- Invenergy: right (private; Interior agreement of 17 June 2026, USD 765 million, 4 offshore wind leases, no split given). Acres: see fault 11.
- Power Planet: right (private; EIG Geothermal Catalyst Partners' first investment, 20 August 2026, amount not given; Star Peak with Open Mountain Energy, a Kaishan subsidiary).
- Nabors Industries: right (NYSE: NBR; USD 35 million in Quaise confirmed). The 14% stake: could not verify.
- SLB: right (NYSE: SLB; known). The Desert Peak pilot: could not verify.
- Turboden: right on the agreements (first order, then a 3-year framework of 7 April 2026 for up to 35 blocks, 1,750 MW); parent should read Mitsubishi Heavy Industries.
- Baker Hughes: right (public; agreement with Mantle Reach Power, an EnCap Energy Transition portfolio company, 24 June 2026, up to 500 MW); exchange missing, it is Nasdaq.
- Hephae Energy Technology: right (private; Series A USD 17.8 million, 9 July 2026).
- TerraWave Energy: right (private; USD 22 million led by Square One Labs, December 2026; 1-meter bore in September 2026).
- Critical Energy: right (private; USD 19 million of seed money and USD 3 million of venture debt, USD 22 million in all, June 2026, led by Susa and Upfront).
- Google: right (Alphabet subsidiary; 396 MW, option of about 600 MW, 115 MW and up to 150 MW through NV Energy, 50 MW from Quaise).
- Amazon: right (Nasdaq: AMZN; 100 MW from Zanskar through NV Energy).
- Meta Platforms: right (Nasdaq: META; XGS 150 MW in New Mexico, Sage up to 150 MW).
- NV Energy: right (Berkshire Hathaway Energy subsidiary).
- Southern California Edison: right (Edison International subsidiary; 320 MW in 2 contracts with Fervo, known from the 2024 announcement).

Capital rows:

- Fervo initial public offering: right (USD 27.00, priced 12 May 2026, 70,000,000 shares and USD 1.89 billion before the underwriters' 10,500,000 extra shares; 80,500,000 x 27.00 = 2,173.5). Full exercise of the extra shares: could not verify beyond the cited filings.
- Ormat share sale: right (7,117,438 shares at USD 84.30, priced 8 December 2026, delivery on or about 10 December).
- Ormat convertible debt: right (USD 825 million at 1.50% and USD 175 million at 0.00%, due 2031, closed 20 March 2026).
- Fervo project loan: right (about USD 421 million, non-recourse, announced 19 March 2026; the report's 6 March is the agreement's date in the 10-Q, could not verify that day).
- Zanskar development facility: right on amount and structure; co-leads could not verify.
- Zanskar Series C: right.
- Sage Series B: right.
- Endurance Energy Series A: right (USD 54 million, Founders Fund led; announced 11 June 2026).
- Hephae Series A: right; no lead named in the row.
- Quaise Series B: right.
- Mazama: right.
- TerraWave: right.
- Critical Energy: right.
- Federal loan to Fervo: right (16 December 2026; up to USD 4.8 billion, USD 4.3 billion of it for project costs and up to USD 500 million of capitalized interest; conditional, not closed).
- Ormat buys Coso: right (USD 340 million base, USD 265 million at closing and 3 payments of USD 25 million, more if EGS is built by the end of 2035; revenue USD 60.7 million, EBITDA USD 14 million, 105 MW, battery EBITDA about USD 5.8 million, all read in the release). Signing on 25 November: could not verify.
- Constellation buys Calpine: right (known from the January 2025 announcement and the January 2026 closing; not searched again).
- Controlled Thermal Resources with Plum: right on the agreement and the value; the trust figures and the 16 January 2027 deadline: could not verify.
- Controlled Thermal Resources debt mandate (BBVA, about USD 420 million): could not verify; cited to the company's own release.

Also confirmed: the short report of 6 October 2026 by Morpheus Research and the class action with a lead-plaintiff deadline of 19 January 2027; FRVO closes of USD 7.79 on 5 November, USD 16.55 on 16 December (up 22.59% from USD 13.50) and USD 16.74 on 22 December 2026; the permitting act H.R. 2347 with yearly lease sales and replacement sales.

A company a principal might look for and not find: none whose absence stops the niche being understood. Eavor is named without a row, fairly. A search result headline shows a seed round of USD 10.8 million for Terraferno (well completions) that the report does not carry; I did not verify its date.

## 5. What a principal would still want

- Fervo's market value at the offering and today, and what each implies per contracted MW; the report gives share prices and no share count, and no private round's valuation (it says so).
- The CBO paper of December 2026, the Nevada commission's ruling, and the federal loan's conditions (coverage says the 600 MW expansion must be elected by 30 September 2027 with a power contract the department approves).
- The engineering behind USD 7,000 to USD 5,500 to USD 3,000 per kW: drilling days and cost per well, flow per well, temperature decline, and the value of the tax credit per MWh.

## 6. What is strong

- The unit economics worked from filings: the USD 90.3 floor, USD 791 per kW a year against USD 7,000 and USD 5,500, and NLR's baseline beside them. This is what gets forwarded.
- Section 5's table of what is promised by due date against what stands, with the 300 MW of rights for a 396 MW contract and the 6.6% of queue MW from 2001 to 2020 that operates.
- Status discipline: every "conditional", "not closed", "a target", "an option, not a contract" and "allegation" is where it belongs, and nothing I checked in 30 searches was wrong. Sections 10 and 11 say plainly what is not known and what was not read.
