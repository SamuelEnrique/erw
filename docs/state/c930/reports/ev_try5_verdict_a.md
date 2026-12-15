# Verdict A: Public EV fast charging in the US (run c930-ev-try5)

**NOT YET. Score 5 of 10** for "I would forward this to a partner".

How this was checked: the session's shared web search budget ran out after six searches. After that, the work went on by opening the primary pages directly: EVgo, ChargePoint and Tesla exhibits on SEC EDGAR, Voltera, Revel, IONNA, Walmart, Electrify America (through Utility Dive), BTC Power, Alpitronic, bp, the IRS, the AFDC and CRS report R48996. Anything that needed a search I could not run is marked "could not verify".

## The seven bar lines

| # | Bar line | Verdict | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | A clear definition, scope in and out (fleet depots excluded), sub-segments and terms. One flaw: the definition says "above 50 kilowatts", but the AFDC count it charts includes every public DC port, and the BTC Power row offers 25 kW and 50 kW units as "DC fast chargers". |
| 2 | Every trend has a real number, chart, source | Pass | Both Facts equal the listed values (I checked every subtraction and both ratios). Both series are historical AFDC counts, and the live count of 82,021 matches the AFDC page as updated 12/15/2026. It is thin, though: two count series, and nothing on use, price, power level or Tesla's share. |
| 3 | Companies right, with status and latest round | Fail, narrowly | Every status given is right and both capital rows are right. But BTC Power's status reads "Not stated". IONNA's "latest round" is not a round. The Alpitronic row is legal-notice text. Tesla, the largest US network, has no US figure. Blink is missing. |
| 4 | Last twelve months stated | Pass, narrowly | All seven events are real and correctly dated as far as I checked. But the EVgo item gives only the falling half of the release (fault 1), and several expected events are missing (fault 6). |
| 5 | Open questions named | Pass, narrowly | Use per stall and the price at which networks change hands are real investor questions. The second question is a data gap, not a market question. The third rests on a selective reading of EVgo's release. |
| 6 | Neutral | Pass | It recommends nothing and picks no winner. The one lean is the EVgo item, which reports only the figures that fell. |
| 7 | No projection as data, mill, pitchbook, storage, held-grid figure, filler | Pass, narrowly | No projection drawn as data, no market-report mill, no pitchbook, no battery or storage trend, no PJM, MISO, NYISO, ISO-NE or SPP figure. Two company rows are close to filler, and several lines talk about the tool's own reading (fault 8). |

## Faults, most serious first

**1. EVgo's quarter is reported by its falling figures only, and an open question is built on that.**
- Report: "while average daily throughput per stall on its public network fell to 283 kWh from 295 kWh a year earlier and revenue was USD 91.4 million against USD 92.3 million". Open question 3 then says: "The one network whose release gives use per stall reported a fall in the third quarter of 2026 as its stall count rose".
- What is true: the same release (S103, EVgo Q3 2026, SEC exhibit 99.1) says "Charging network revenue totaled $72 million in the third quarter, an increase of 29% year-over-year" and "Excluding OEM charging programs, throughput increased 7% year-over-year". Total revenue fell 1% because of non-charging lines. Press coverage of the release said the 2026 revenue range of USD 375 to 400 million was a cut. The release itself does not show the earlier range, so I could not confirm the cut.
- Why it matters: this is the only figure in the report on unit economics, and it reads the wrong way for a principal.
- Part at fault: the writer (it took the figures and left out the release's own qualifier). The checks should also have caught it: a claim that a figure "fell" should carry the qualifier the source puts beside it.
- How serious: blocks showing.

**2. Tesla, the largest US fast-charging network, appears only with worldwide figures.**
- Report: "8,904 Supercharger stations worldwide on 30 September 2026; no source gives a US count". In Timing, as evidence of the stage: "Tesla's Supercharger connectors worldwide rose from 73,817 at the end of September 2025 to 84,465 at the end of September 2026".
- What is true: the figures match Tesla's Q3 2026 update (S110: 7,753 and 73,817 in Q3 2025, 8,904 and 84,465 in Q3 2026). But the AFDC, the report's own S101 publisher, counts public ports by network, so a US Tesla count and share can be found. The same Tesla update also says "Our Supercharger for Business program also grew to over 600 stalls": Tesla now sells Superchargers to other site hosts. The report misses that change in the market's structure.
- Part at fault: the search (it never asked the AFDC for counts by network) and the writer (it used a worldwide figure as stage evidence in a US niche).
- How serious: should be mended. A principal cannot read this market without Tesla's US share.

**3. Weak company rows.**
- **BTC Power.** Status reads "Not stated", and the role reads "among them 25 kW and 50 kW dual-protocol DC fast chargers".
  - BTC Power's own page (S124) says the company was founded in 1999 and turned to EV chargers in 2005. The 25 kW and 50 kW unit dates from late 2013. Its current DC line runs "from 25 kW-500 Volt systems to 350 kW-1000 Volt systems".
  - The row picks the oldest product, which sits at or below the report's own threshold of "above 50 kilowatts".
  - Ownership: could not verify (no search left).
  - Part at fault: search (status), writer (product choice), checks (a "Not stated" status, or a kW figure below the definition's threshold, should not pass).
- **Alpitronic.** The row reads: "Alpitronic Americas Inc of Charlotte, North Carolina, named on Alpitronic's US legal notice; Alpitronic's own page calls Charlotte its North American headquarters, a branch opened in 2024; Alpitronic Srl of Bolzano, the company on its global legal notice, is under the control and direction of Alpitronic Holding Srl and makes DC chargers".
  - This is company-registry text. A partner would wince at it.
  - What a reader needs, from Alpitronic's own page (S123): founded in 2009 in Bolzano by four engineers who still sit on its board, a Hypercharger line "from 50 to 400 kW", and a North American headquarters in Charlotte.
  - The parent's ownership is not on its pages: could not verify.
  - Part at fault: writer.
- **IONNA.** "Latest round: Investment by Toyota, July 2024".
  - Toyota becoming the eighth owner of a joint venture is not a financing round, and it is 17 months old.
  - IONNA's news page lists no funding item from December 2025 to December 2026.
  - Part at fault: writer and checks (a round column should hold a round or "not applicable").
- **bp pulse.** "bp's own US fast-charging network, as bp's US site presents it, with chargers of up to 400 kW", dated only "2026".
  - bp's page gives no count and no date. The row tells a reader nothing they can use.
  - Part at fault: search (no AFDC count by network, no bp annual report).
- How serious, for the four rows together: should be mended. Together they make the table look unfinished.

**4. Capital: nothing falls in the window, and the "none found" claim rests partly on a stale page.**
- Report: "No equity or venture round of a company whose business is public fast charging was found for 15 December 2025 to 15 December 2026 on the companies' own news pages (IONNA, Voltera, Electric Era, Francis Energy)".
- What is true:
  - Francis Energy's news page (S133) has no item after 5 September 2024 (a USD 30 million construction financing). A page silent for two years cannot show that nothing happened this year.
  - Electric Era's and Voltera's pages show no financing in the window, which agrees with the report.
  - Both table rows (December 2024 and July 2025) predate the window, though both are correct.
  - EVgo's long-term debt rose from USD 204.3 million to USD 312.3 million during 2026 (S103). That may be DOE facility draws, which is the question a principal would ask about a federal loan under this Administration, but the release does not say.
- Part at fault: the search (four news pages; no 8-Ks or 10-Qs of the listed names for financings; no trade press) and the checks (a "none found" claim should require a page updated within the window).
- How serious: should be mended.

**5. The CFI risk row merges two lawsuits and rests on a June report.**
- Report: "four states (California, Colorado, Illinois and Minnesota) challenged in March 2026 a reported Office of Management and Budget directive to withhold or cancel USD 135 million of CFI grants". Its "Not known" column reads: "The court's ruling in State of California et al. v. U.S. Department of Transportation (Western District of Washington, No. 2:25-cv-02574), filed on 16 December 2025 over the CFI pause".
- What is true, from CRS R48996:
  - The March 2026 challenge amended a different case, State of Illinois et al. v. Russell Vought et al. (N.D. Ill., No. 1:26-cv-01566).
  - The Washington case is the December 2025 challenge to the pause, "ongoing" as of 16 June 2026.
  - A reader will take the two as one case.
- Also unclear: "fiscal year 2022 funds left unobligated at the end of fiscal year 2025 would have lapsed on 30 September 2025" does not say whether they lapsed.
- Every "not known" item rests on the 16 June CRS report. The report does not say whether a ruling, an FHWA decision on Buy America or an enacted FY2027 THUD bill has come since. Could not verify (no search left).
- Part at fault: writer (the merge) and search (no check after June 2026).
- How serious: should be mended.

**6. Events a principal would expect in the last twelve months are missing.**
- From pages the report itself cites:
  - ChargePoint's first positive quarterly adjusted EBITDA, USD 1.3 million in the quarter to 31 October 2026 (S111). The report gives only its revenue.
  - Tesla's Supercharger for Business passing 600 stalls (S110).
  - Electrify America converting CCS connectors to NACS from summer 2026, and its plan for 800 kW hardware in 2027 (S115).
  - IONNA passing 100 live sites in March 2026, and its top ranking among DC fast chargers in J.D. Power's 2026 EVX public charging study (IONNA news, S119).
  - Circle K's plan for some 350 sites with IONNA (a Utility Dive headline, not opened).
  - EVgo's share price of about USD 1.26 before LS Power's USD 2.00 proposal (press), which is the price signal behind open question 4.
- From general knowledge, not checked here: EV demand after the federal new-EV credit (30D) ended on 30 September 2025.
- Part at fault: search and writer.
- How serious: should be mended.

**7. Smaller faults of the writer.** All should be mended or are minor.
- **One figure, two meanings.** "of the USD 4.2 billion made available under NEVI, USD 1.4 billion was obligated" sits beside "proposed cancelling USD 4.2 billion in unobligated NEVI and CFI funds". Both are as CRS states them, but side by side a reader assumes an error. The obligation figure is also a year old ("as of 31 December 2025").
- **Section 30C.** Scope lists 30C among the programs "that pay for publicly accessible chargers", in the present tense. The IRS page gives the credit's window as 1 January 2023 to 30 June 2026, so the credit is over. The report never says that the 2025 budget law (Public Law 119-21, from general knowledge) cut it short.
- **Definition and data.** The definition says "above 50 kilowatts", while the charted AFDC count includes slower DC ports.
- **Trend 2 skips a year.** It compares 82.9 vehicles per port in 2025 with "93.8 in 2023" and skips 2024 (87.6 by the listed values), which reads as a choice.
- **Open question 1 answers itself in part.** The report's own figure of 183 NEVI-funded stations bounds the NEVI share of 13,422 new ports as small. The real gap is state, utility and CFI money.

**8. Lines about the tool's own reading, and stilted lines that a partner would wince at.**
- Quotes: "no source gives a US count"; "as bp's US site presents it"; "named on Alpitronic's US legal notice"; "on the companies' own news pages"; "no source splits the year's additions between federally funded and privately funded ports"; "The registration count runs by year only through 2025, while the port count runs to 15 December 2026"; "The part paid for by the federal NEVI program stands at its first stations"; "Stage: deploying at scale."
- The CRS report of 16 June 2026 is named by its date four times.
- Part at fault: writer. The checks share the blame: item C56 (no_search_talk) lets "no source gives", "legal notice" and "news pages" through.
- How serious: minor.

## Company and capital rows

| Row | Verdict |
|---|---|
| Tesla, NASDAQ: TSLA, public | Right. Station and connector figures match Tesla's Q3 2026 update. |
| EVgo, NASDAQ: EVGO, public | Right. 5,530 stalls (up 20%) and LS Power's 56% of the vote match S103 and S104. |
| ChargePoint, NYSE: CHPT, public | Right. USD 120.7 million against 105.7 million and "approximately 1.5 million public and private charging ports worldwide" match S111. |
| Rivian, NASDAQ: RIVN, public | Status right. The "over 95%" figure is from the 10-Q, which I did not open: could not verify. |
| Walmart, NASDAQ: WMT, public | Right. The move from NYSE to Nasdaq in December 2025 is from general knowledge and not re-checked. 100 stores, 20 states, 8 to 16 stalls and 400 kW match the 21 August 2026 release. |
| Electrify America, subsidiary | Right. A privately held subsidiary of Volkswagen Group of America, with a Siemens investment in 2022, and 6,200 chargers at 1,200+ stations (Utility Dive, 8 December 2026). |
| IONNA, private JV | Right on status and on "over 220 locations" (IONNA, 18 November 2026). The "latest round" is mislabelled (fault 3). |
| Voltera, private | Right. EQT majority, GIP (BlackRock) minority, 26 sites and 822 stalls (Voltera, 26 May and 10 December 2026). |
| Revel, part of Voltera | Right. Revel's own page says "Revel is now part of Voltera", dated 30 June 2026. "Up to 320 kW": could not verify. |
| bp pulse, subsidiary of bp | Right per bp's US page. Whether bp changed its US charging business in 2026: could not verify. |
| Alpitronic Americas, subsidiary | Right as far as it goes. The parent's ownership: could not verify. |
| BTC Power, "Not stated" | Could not verify the status. The row is incomplete (fault 3). |
| Capital: 2025-07-28 EVgo USD 225 million bank facility | Right. Date, amount, USD 75 million incremental, and every lender and role match S130. |
| Capital: 2024-12-12 EVgo USD 1.25 billion DOE LPO facility | Right. Date, Title 17 program and 7,500 stalls match S129. |

## What a principal would still want

1. Tesla's US share of public DC fast ports, and the share of ports at 150 kW and above.
2. Unit economics:
   - use, price per kWh, and EBITDA of the listed names (EVgo guides a 2026 adjusted EBITDA loss of USD 15 to 30 million; ChargePoint has its first positive quarter)
   - the value implied by LS Power's USD 2.00 offer
3. Private capital in the window beyond four news pages: rounds of operators and hardware makers, project debt, and draws on EVgo's DOE facility.

## What is strong (keep it through the mend)

1. Every figure I could open traces to its cited page and is right: AFDC 82,021, EVgo, ChargePoint, Tesla, Walmart, Electrify America, IONNA, Voltera, IRS and CRS.
2. The federal money story is precise, dated and sourced to CRS and primary law: NEVI obligations, the USD 503,756,000 transfer, the FY2027 proposals, the CFI pause and Buy America. The Risks table with its "Not known" column is the most useful part of the report.
3. The consolidation story is right and matters to investors: Voltera with Revel, and LS Power's USD 2.00 proposal from the holder of 56% of the vote. The scope's exclusion of fleet depots is sharp.
