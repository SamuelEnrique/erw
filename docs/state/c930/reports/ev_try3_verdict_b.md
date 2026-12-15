# Verdict B: Public EV fast charging in the US, try 3 (run c930-ev-try3)

Reader: second agent, skeptical fund principal. Read 15 December 2026.

How I checked: one web search ran before this session's search budget ran out; every other check was a direct read of the report's own sources and of primary pages (SEC EDGAR, AFDC, CRS, the court order PDF, WSDOT, NCDOT, Cox Automotive, IONNA, IRS, LS Power, the Federal Register API). Electrify America's ownership was read on Wikipedia, which cites The Wall Street Journal (27 June 2022) and a Volkswagen Group release (28 June 2022). Where a fact needed a search I could not run, the row says "could not verify".

**NOT YET. Score 5 of 10.** Every figure I checked is right and the sources are primary, but two company rows give no true status, the capital table holds no venture or growth round, the hardware layer and several obvious operators are missing, and two dated federal changes that bear directly on charger economics are not in it.

## The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche sharply defined | Pass | Public DC fast ports in the US, with Level 1 and 2, home, depot, PHEVs and hydrogen ruled out; light-duty EV registrations are pulled into scope as "the vehicles the ports serve", which blurs it slightly |
| 2. Every trend: real number, real series, source | Pass, narrowly | Both Facts equal their listed values (17,206; 51,060; 13,422; 1,185,400; 4,670,200 all recompute), and AFDC's live page gives 82,021 DC fast ports, updated 12/15/2026; but trend 2 (the EV stock) is a neighbouring subject, and no trend covers use, price or who holds the ports |
| 3. Companies right, true status, latest round | Fail | Electrify America is "Not stated" (it is a Volkswagen Group of America subsidiary with an 18% Siemens stake bought for USD 450 million in June 2022); LS Power is "Not stated" (it is family and employee owned); no hardware maker but ChargePoint |
| 4. Last twelve months stated | Pass, with gaps | All eight dated events are real and dated right; missing: the end of the 30C charger tax credit on 30 June 2026 and the end of NEVI's IIJA authorization with FY 2026 |
| 5. Open questions named | Pass | Utilization while sales are down, how far formula money will reach, and EVgo's DOE-backed stalls under a take-private are real questions; reauthorization and Tesla's share of the market are not asked |
| 6. Neutral | Pass | No winner picked, no recommendation |
| 7. None of the forbidden items | Pass, narrowly | No projection drawn as data, no mill, no pitchbook, no storage, no held grid; two passages restate a table (quoted below) |

## Faults, most serious first

1. **Electrify America's status and round.** Words: "| Electrify America | | Not stated | ... | not disclosed | 2026-12-15 | S121 |". Wrong: it is a subsidiary of Volkswagen Group of America (about 82%), and Siemens became a minority holder (18%) in June 2022 with a USD 450 million investment that valued the company at USD 2.45 billion, its first outside investor (Wikipedia, Electrify America, citing The Wall Street Journal of 27 June 2022 and a Volkswagen Group release of 28 June 2022). Electrify America's own About page, the only source read, names no owner. Tool at fault: search (one company page read, no second source for ownership); checks (a "Not stated" status for a company with a known parent should send the search back, not pass). Blocks showing (together with fault 2).

2. **LS Power's status and its place in the table.** Words: "| LS Power Equity Advisors, LLC | | Not stated | Majority holder of voting power in a listed network operator | ... | not disclosed |". Wrong: LS Power describes itself as a "family and employee-owned development, investment, and operating company" (lspower.com/about-us), so it is private. It is also an investor, not a company of the niche; "Latest round: not disclosed" has no meaning for it. The 56% voting figure is right (LS Power proposal letter, SEC exhibit of 2 November 2026: about 178 million Class A and B shares, about 56%). Tool at fault: search and checks, as in fault 1; writer for listing an investor as a niche company. Blocks showing (with fault 1).

3. **A capital table with no venture or growth round.** Words: the six capital rows are a take-private proposal, a merger with no value, two Washington NEVI grants to Tesla of "648,750 USD" and "627,161 USD" with "Investors: Washington State Department of Transportation", and two EVgo debt facilities from 2024 and 2025. For a venture reader this table is nearly empty: the two grant rows put sub-million state grants to a listed company in a column headed "Investors", and nothing shows how the private operators (IONNA, Voltera, Revel, Electric Era) or hardware makers are financed. IONNA's newsroom shows no raise after Toyota joined in July 2024 (its November 2025 item is a planned USD 250 million California build, not a round), so that row is right; I could not search for 2026 private rounds in the niche, so I cannot say which are missing, only that none was looked for. Tool at fault: search (no query for private financing of operators and equipment makers); writer (grants presented as rounds and their grantor as an investor). Should be mended.

4. **Two federal changes missing from Policy and the twelve months.** (a) The Alternative Fuel Vehicle Refueling Property Credit (30C), up to 30% of charger cost, ran "from January 1, 2023, to June 30, 2026" (irs.gov, Alternative Fuel Vehicle Refueling Property Credit); its end inside the window changes the cost of every private fast-charging site and is not mentioned. (b) The Policy paragraph says NEVI funds are "distributed each fiscal year through FY 2026" and stops there; on 15 December 2026 FY 2026 is over, and what follows the IIJA authorization is the real question for every NEVI-dependent builder. Tool at fault: search (policy queries found court, rescission and Buy America items but not the tax credit or the authorization end); writer (states the end date without its consequence). Should be mended.

5. **Obvious companies missing.** The hardware sub-segment is in scope ("Makers of fast-charging hardware and software sold to these networks") but its only row is ChargePoint, whose business is mostly Level 2; no ABB E-mobility, Alpitronic, Kempower, BTC Power, or Tesla's Supercharger sales to third parties. Operators a principal would expect: bp pulse, Walmart's own network, Mercedes-Benz High-Power Charging, Rivian Adventure Network, Pilot and Flying J (with GM and EVgo), and Electric Era, which is named in the Washington awards but has no row. I could not verify each one's 2026 state (search budget). The niche can still be understood, so a weakness, not a failure. Tool at fault: search. Should be mended.

6. **No market structure.** Neither trend shows who holds the US DC fast ports (Tesla's share against everyone else), what a kWh costs, or how the NACS connector change moves drivers between networks. The one usage figure is a single network's ("EVgo's network throughput, 103 GWh in the third quarter of 2026, 8% more than a year earlier", right per EVgo's Q3 2026 release). Trend 2 is the EV stock, a demand series beside the niche. Tool at fault: search (series choice) and writer. Should be mended.

7. **Same figure for two things.** Open question 2: "USD 1.4 billion of the USD 4.2 billion in NEVI formula funds made available"; Risks: "proposed cancelling USD 4.2 billion in unobligated NEVI and CFI program funds". Both are right per CRS R48996 (read), but a reader takes them for one number. Tool at fault: checks (a repeated amount with different subjects) and writer. Minor.

8. **Two share bases in one sentence.** "approximately 6.4% of new-vehicle sales in the third quarter of 2026, against 10.5% of total vehicle sales in the third quarter of 2025". Both figures are right (Cox Q3 2026: "approximately 6.4% of all new-vehicle sales"; Cox Q3 2025: "10.5% of total vehicle sales"), but the wording makes them look unlike. Tool at fault: writer. Minor.

9. **The take-private without its context.** "LS Power's proposal of November 2026 of USD 2.00 per share". The letter gives a 62% premium to the 30-day VWAP and 59% to the close of 30 October 2026, when EVgo closed at USD 1.26 (Schedule 13D/A exhibit, SEC). That a listed network with a USD 1.25 billion DOE-guaranteed loan trades near a dollar is the point a partner would take away; the report leaves it out. Also, calling a non-binding proposal "the private money in the rows" overstates it. Tool at fault: writer. Should be mended.

10. **Trend 1's 2026 claim.** Title "2026 has added fewer"; the 13,422 added by 15 December is set against a full 2025, two weeks short, and the 2026 point is not on the chart. The figure itself is right (AFDC station counts, DC Fast ports 82,021, updated 12/15/2026); the page offers Public, Private and Total filters and the fetched text did not show which the total uses, so I could not confirm it is the public count. Tool at fault: writer (say "through 15 December"). Minor.

11. **Restating sentences.** "The companies are public fast-charging network operators (EVgo, Tesla, Electrify America, IONNA and Revel), a charging developer for ride-hail and autonomous vehicles (Voltera), a maker of charging hardware and software (ChargePoint) and the majority holder of voting power in a listed network operator (LS Power)." and the Capital paragraph, which retells the six rows beneath it. Tool at fault: writer. Minor.

12. **Stale present tense for Electrify America.** "is investing USD 2 billion in US infrastructure, access and education programs". This is the ten-year commitment of the 2016 Volkswagen consent decree, now near its end, presented as new money. Tool at fault: search (no date for the commitment) and writer. Minor.

13. **Worldwide figure as US evidence.** "Tesla's Supercharger connectors worldwide numbered 84,465 at the end of September 2026, against 73,817 a year earlier." Right per Tesla's Q3 2026 update (84,465 and 73,817; 8,904 stations), and honestly labelled worldwide, but it does not measure the US niche. Tool at fault: search. Minor.

14. **Revel's row after the merger.** "Runs fast-charging sites open to every EV owner ... As of 2026-05-26". The merger was agreed on 26 May 2026; the row does not say whether it has closed, and Revel's own page does not mention it. Could not verify the closing. Tool at fault: search. Minor.

15. **Copies as sources.** The CRS report is cited from EveryCRSReport and the court order from the Wisconsin Department of Justice's site. Both copies match (I read the order: Document 175, filed 01/23/26, judgment for 20 states and the District of Columbia), but congress.gov and the court docket are what a careful investor would expect to see. Tool at fault: search. Minor.

## Company rows

- EVgo Inc., Nasdaq: EVGO, Public: right (Q3 2026 release, SEC exhibit of 9 November 2026; no listing change stated; EVgo's investor page refused my read, so I could not confirm any December update on the proposal).
- Tesla, Inc., Nasdaq: TSLA, Public: right.
- Electrify America, "Not stated", round "not disclosed": wrong (Volkswagen Group of America subsidiary, Siemens 18% minority since June 2022, USD 450 million; see fault 1).
- IONNA, Private, eight automakers, latest Toyota July 2024: right (IONNA release of 10 July 2024; IONNA newsroom shows no later raise). "Over 220 locations" is IONNA's wording of 18 November 2026; the release does not say all are live, against "more than 180 live charging sites" on 30 September.
- Voltera, Private, EQT majority owner of the combined company: right (Transport Topics, 26 May 2026).
- Revel, Private, Global Infrastructure Partners as primary investor: status right (Global Infrastructure Partners is BlackRock's, per the same article); latest round "not disclosed": could not verify.
- ChargePoint Holdings, Inc., NYSE: CHPT, Public: right (Q3 FY2027 release of 3 December 2026 names NYSE: CHPT).
- LS Power Equity Advisors, LLC, "Not stated": wrong (private, family and employee owned; see fault 2).

## Capital rows

- 2026-11-02 EVgo, LS Power proposal, USD 2.00 per share: right (8-K exhibit 99.1 and proposal letter; about 56% of voting securities held).
- 2026-05-26 Voltera and Revel merger, value not disclosed, EQT majority, Global Infrastructure Partners keeps a stake: right.
- 2026-01-29 Tesla Veradale, USD 648,750: right (WSDOT NEVI grant page: proceeding to construction).
- 2026-01-29 Tesla Moses Lake, USD 627,161: right (same page; 12 of 14 sites withdrawn, USD 10,882,916 moved to round 2, round 2 up to USD 69 million, proposals through 20 October 2027, all as the report says).
- 2025-07-28 EVgo, USD 225 million commercial bank facility, USD 75 million incremental, SMBC, Bank of Montreal, Royal Bank of Canada, ING, Investec in the roles given: right.
- 2024-12-12 EVgo, USD 1.25 billion DOE-guaranteed facility, Title 17: right (USD 1.05 billion principal plus up to USD 193 million capitalized interest, about 7,500 stalls); the Federal Financing Bank as lender is not named in the release: could not verify (it may come from the 10-Q, S111).

## What a principal would still want

- Who holds the market: US DC fast ports by network, Tesla's share, and what the NACS change and opened Superchargers do to third-party networks.
- Unit economics and private money: utilization and price per kWh across networks, and how the private operators and the hardware makers have been financed.
- Federal money after 2026: what follows NEVI's authorization ending with FY 2026, and the effect of losing the 30C credit on sites placed in service after 30 June 2026.

## What is strong

- Every figure I checked matches its source: AFDC 82,021 DC fast ports and 5,689,100 registered EVs; Cox 262,649, 438,487, 234,000, 6.4% and 10.5%; CRS 4.2 billion, 1.4 billion, 183 stations in 20 states, 503,756,000 under P.L. 119-75, 147 CFI projects; Tesla 84,465 and 73,817; EVgo 5,530 stalls, 160 added, 103 GWh; the court order's date and its 20 states and the District of Columbia; the EPA rule published 18 February 2026.
- Sources are primary (SEC filings, the court order itself, CRS, state transportation departments, the Federal Register) and no market-report seller appears.
- The federal-money thread is specific and useful (the judgment, the rescission, the 100% Buy America proposal, the CFI hold, Washington's 12 withdrawn sites), and the open question tying EVgo's 7,500 DOE-backed stalls to a take-private is sharp.
