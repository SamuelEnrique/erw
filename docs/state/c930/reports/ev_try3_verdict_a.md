# Verdict A: Public EV fast charging in the US (run c930-ev-try3)

NOT YET. Score 5 of 10 for "I would forward this to a partner".

Reader: a skeptical principal at a climate venture fund. Read on 15 December 2026.

How this was checked: the session's web search budget was already used up when this reading began, so no web search was run. Instead I read 17 of the report's cited primary pages directly (SEC exhibits and EVgo's EDGAR filing list, AFDC, WSDOT, NCDOT, IONNA, Cox Automotive, Transport Topics, Electrify America, the CRS report). The Federal Register page answered with a bot block and the court order PDF could not be read as text. So two kinds of claim rest on what I knew before June 2026 and are marked that way: missing events, and rounds the report does not name.

## The seven bar lines

| Line | Pass or fail | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | It is defined as public DC fast ports in the US, with clear in and out of scope and its terms. One slip: Voltera's robotaxi and ride-hail fleet sites sit close to the "one fleet depot" the report rules out |
| 2. Trends: real number, real series, source | Pass, narrowly | Every Fact figure equals the listed values, and both series are real AFDC series. But there are only two trends, the second is the neighbouring EV-adoption series, and Trend 1's chart cannot show its own title's claim about 2026 |
| 3. Companies right, true status, latest round | Fail | Two of eight status cells say "Not stated" (Electrify America, LS Power). Electrify America's latest round is given as "not disclosed", though Siemens' USD 450 million minority investment is public. No venture or growth round appears anywhere |
| 4. Last twelve months | Fail, narrowly | Every listed event is real and correctly dated. Missing is the end of the federal charger tax credit (IRC 30C) on 30 June 2026, and the federal programme status is six months old |
| 5. Open questions | Pass | All three are specific to this market: use per port while EV sales fall, what NEVI money still builds, and EVgo's DOE-loan build under a take-private |
| 6. Neutral | Pass | It compares and reports. It never picks a winner |
| 7. None of the forbidden items | Pass | No projection, mill, pitchbook, storage or held-grid figure appears. A few sentences read as machine-made (see fault 13), but none is pure filler |

## Faults, most serious first

1. **The Capital section has no venture money in it.**
   - Words: "The largest public money in the rows is the USD 1.25 billion loan facility ... in January 2026 the Washington State Department of Transportation proposed federal NEVI awards to Tesla of USD 648,750 and USD 627,161 for two sites. The private money in the rows is ..."
   - What is wrong: the six rows are a take-private proposal, an undisclosed merger, two state grants of under USD 1 million each to a listed megacap, a bank facility and a DOE loan guarantee. For a venture reader, the first question is who is raising, how much, and from whom. The section does not answer it. The two Tesla grant rows take a third of the table and tell an investor nothing.
   - What is true: I could not search for 2025 to 2026 rounds at private operators (IONNA, Electric Era, Revel before the merger) or at DC hardware makers. The tool should have.
   - Tool at fault: search (it never looked for equity rounds at the private companies it names) and writer (it promotes small grants to capital rows).
   - How serious: blocks showing.

2. **Status "Not stated" for two companies, and a wrong "not disclosed" round.**
   - Words: "Electrify America | | Not stated | ... | not disclosed"; "LS Power Equity Advisors, LLC | | Not stated".
   - What is true (from knowledge, not re-read today):
     - Electrify America is a subsidiary of Volkswagen Group of America. Siemens is a minority shareholder after a USD 450 million investment announced in June 2022, and that is its latest round.
     - LS Power is a privately held developer and investor.
   - Note: the one Electrify America source read (S121, its About page) names no owner. I confirmed that by reading it.
   - Tool at fault: search (it read no ownership source) and checks (a "Not stated" status for a well-known company should not pass the gate).
   - How serious: blocks showing (bar line 3).

3. **The end of the 30C charger tax credit is missing.**
   - What is wrong: nothing in Policy, Risks or the twelve months mentions IRC 30C, the Alternative Fuel Vehicle Refueling Property Credit. Under the One Big Beautiful Bill Act (Public Law 119-21, 4 July 2025) it does not apply to property placed in service after 30 June 2026.
   - Why it matters: that is the single federal change in the window that most directly moves the economics of a new fast charger.
   - A second gap of the same kind: the report says NEVI funds are "distributed each fiscal year through FY 2026". The IIJA authorization behind NEVI ran out on 30 September 2026, and the report never asks what follows.
   - Tool at fault: search (policy search).
   - How serious: should be mended, close to blocking.

4. **The federal status is six months old in a December report.**
   - Words: "CFI program funding remained paused as of 16 June 2026"; "no known EV charging equipment met it as of 16 June 2026"; "An estimated 183 NEVI-funded charging stations had opened across 20 states, the Congressional Research Service reported on 16 June 2026".
   - What is wrong: every federal-programme fact comes from one CRS report (R48996, 16 June 2026). I read it and the figures match. But a reader on 15 December wants the December status:
     - Was the 100% Buy America notice finalized?
     - Has CFI resumed?
     - How many NEVI stations are open now?
     - Did the FY2027 appropriations cancel the USD 4.2 billion?
   - The Risks' "Not known" column asks questions that may since have answers.
   - Tool at fault: search.
   - How serious: should be mended.

5. **The trends are thin, and the second is about a neighbouring subject.**
   - Words: "### 2. Registered light-duty EVs rose each year, with 2025 adding the most".
   - What is wrong: one of only two trends measures vehicles, not charging. Its Fact then moves to a measure that is not charted (Kelley Blue Book quarterly sales).
   - What is missing: no trend on charging itself. That means share of US DC fast ports by network (Tesla's weight against everyone else), power level, utilisation, price per kWh or uptime.
   - Tool at fault: search, for ERW series such as AFDC counts by network; writer, for choosing the demand series.
   - How serious: should be mended.

6. **Trend 1's chart cannot show its own title, and its period stamps mislead.**
   - Words: "DC fast port additions rose yearly from 2022; 2026 has added fewer" with "12 values, 2014-01-01 to 2025-01-01" and "2025-01-01: 68599".
   - What is wrong, three ways:
     - The 2026 count (82,021, which I confirmed on the AFDC page dated 15 December 2026) is a live read and not on the chart, so the chart shows only a rising line.
     - The value for the end of December 2025 is stamped 2025-01-01, so an axis would label it January 2025.
     - A mid-December live count that AFDC later back-fills is compared with a closed year. "Fewer" is true today (13,422 against 17,206) but should be hedged.
   - Tool at fault: writer (chart labels) and checks (a title claim the chart cannot show).
   - How serious: should be mended.

7. **IONNA has two figures, and its description misstates them.**
   - Words, Companies: "builds and runs fast-charging sites it calls Rechargeries, over 220 locations in November 2026".
   - Words, Timing: "passing 180 live charging sites by 30 September 2026".
   - What is true: S115 (read) says "over 220 locations" and separately "16 full Rechargeries open or under construction". So most of the 220 are not Rechargeries, and the report never says whether the 220 are live.
   - Tool at fault: writer, and checks (two figures for one thing).
   - How serious: should be mended.

8. **Fast-charging hardware is represented by a Level 2 company.**
   - Words: "a maker of charging hardware and software (ChargePoint)".
   - What is wrong: the niche excludes Level 2, yet the only equipment maker named is ChargePoint, whose business is mostly Level 2.
   - Missing: the DC fast hardware makers a principal would expect: ABB E-mobility, Alpitronic, BTC Power, Kempower, SK Signet, and Tritium (owned by Exicom since 2024).
   - Missing operators: Walmart, bp pulse, Mercedes-Benz HPC, Rivian Adventure Network, Pilot and Flying J with GM, and Blink Charging (Nasdaq: BLNK). Electric Era is also missing, even though the report names it as a WSDOT awardee.
   - No one of these is needed to understand the niche, but together they leave the company list looking accidental.
   - Tool at fault: search.
   - How serious: should be mended.

9. **Two different "USD 4.2 billion" figures.**
   - Words, Risks: "proposed cancelling USD 4.2 billion in unobligated NEVI and CFI program funds".
   - Words, Open questions: "USD 1.4 billion of the USD 4.2 billion in NEVI formula funds made available".
   - Both are true to CRS (read), but a reader takes them for one figure and the arithmetic then fails.
   - Tool at fault: writer, and checks (one number for two things).
   - How serious: should be mended.

10. **A world figure in a US report.**
    - Words: "Tesla's Supercharger connectors worldwide numbered 84,465 at the end of September 2026, against 73,817 a year earlier."
    - It is true to S117 (read, operational summary). But it says nothing about the US, and AFDC's by-network counts would.
    - Tool at fault: search and writer.
    - How serious: minor.

11. **Voltera sits against the report's own scope.**
    - Words: "Out of scope: ... Depot charging used by one fleet only" against "Voltera | ... | Charging developer for ride-hail and autonomous vehicles".
    - S112 (read) describes Voltera as "Building Infrastructure for Autonomous and Ride-Hail Vehicles", which means fleet sites.
    - The report also does not say whether the Voltera and Revel merger has closed, which I could not verify.
    - Tool at fault: writer.
    - How serious: minor.

12. **The WSDOT awards are called "proposed".**
    - Words: "NEVI round 1 award, proposed and proceeding to construction"; "the Washington State Department of Transportation proposed USD 12.16 million in federal NEVI awards".
    - What is true: WSDOT's release of 29 January 2026 (read) says WSDOT "has awarded five companies a total of $12.16 million".
    - The per-site Tesla amounts (USD 648,750 and USD 627,161) are right per the WSDOT NEVI grant page (read).
    - Tool at fault: writer.
    - How serious: minor.

13. **Machine-made phrasing, repetition and one missing context.**
    - Phrases: "The largest public money in the rows ...", "The private money in the rows ...".
    - The Companies lead sentence lists kinds that the table already shows.
    - The NEVI rules (80%, non-proprietary, open-access payment, Alternative Fuel Corridors) appear in Terms twice and again in Policy.
    - "Plug-in hybrid vehicles: the registration count used here is of battery electric vehicles only" sets the scope by the data at hand. The market reason is that few plug-in hybrids can take DC fast charge.
    - "is investing USD 2 billion in US infrastructure" omits that this is Electrify America's 2017 to 2027 commitment under the Volkswagen diesel settlement.
    - Tool at fault: writer.
    - How serious: minor.

14. **Two smaller figure issues.**
    - Trend 2 pairs 262,649 with 438,487, which implies a 40.1% fall. Cox's own Q3 2026 piece (read) says "down 39.5% from a year ago", which implies a revised base near 434,000. That is two figures for one thing across two sources.
    - The Policy line gives only USD 503,756,000 moved out of NEVI. CRS (read) also records USD 300 million moved from the 10% set-aside and USD 75 million designated for the Joint Office.
    - Tool at fault: writer.
    - How serious: minor.

15. **The court order comes from a secondary host.**
    - S125 is the Western District of Washington order as posted by the Wisconsin Department of Justice. That is acceptable, but a docket copy would be stronger.
    - I could not read the PDF's text, so the date and holding are not re-checked. They agree with what I knew of the case before June 2026.
    - The EPA rescission (Federal Register 2026-03157) could not be opened (bot block). Its February 2026 date agrees with what I knew.
    - How serious: minor.

## Company rows

- **EVgo Inc. (Nasdaq: EVGO, Public): right.** S106 and S108 read. EDGAR shows no merger agreement filed through the 17 November 2026 filings.
- **Tesla, Inc. (Nasdaq: TSLA, Public): right.**
- **Electrify America (Not stated, not disclosed): wrong.** It is a Volkswagen Group of America subsidiary with Siemens as minority shareholder; its latest round is Siemens' USD 450 million (June 2022). This is from knowledge; the About page names no owner.
- **IONNA (Private, eight automakers, Toyota July 2024): right as far as S116 goes.** I could not verify whether a later round exists. Its figures conflict (fault 7).
- **Voltera (Private): right.** It is EQT-backed and agreed the Revel combination on 26 May 2026 (S112 read). I could not verify the closing.
- **Revel (Private, Global Infrastructure Partners primary investor): right** (S112 read).
- **ChargePoint Holdings, Inc. (NYSE: CHPT, Public): right.** The cover page of the July 2026 8-K and the release of 3 December 2026 were read.
- **LS Power Equity Advisors, LLC (Not stated): wrong in status.** It is privately held. The 56% voting power is right per S106 (read).

## Capital rows

- **2026-11-02, EVgo, LS Power proposal at USD 2.00 per share for the Class A shares it does not own: right** (S106 read).
- **2026-05-26, Voltera and Revel merger, value not disclosed, EQT majority, GIP keeps a stake: right** (S112 read).
- **2026-01-29, Tesla Veradale, USD 648,750: right in amount** (WSDOT NEVI page read). WSDOT calls it an award, not a proposal.
- **2026-01-29, Tesla Moses Lake, USD 627,161: right in amount**, with the same wording point.
- **2025-07-28, EVgo, USD 225 million commercial bank facility: right.** The USD 75 million incremental, senior secured non-recourse terms, and the banks and their roles all match S109 (read).
- **2024-12-12, EVgo, USD 1.25 billion DOE-guaranteed loan facility: right.** S110 was read, including the 7,500 stalls over a 5-year deployment from 2025. The Federal Financing Bank as lender was not re-read.

## What a principal would still want

1. Who is raising, at what size and from whom: the equity rounds at private networks and DC hardware makers over the last 24 months, and LS Power's USD 2.00 measured against EVgo's market price.
2. Market structure: share of US DC fast ports by network (Tesla against the rest), how access through the NACS (J3400) connector is moving it, and use and price per kWh across networks.
3. Federal money from July 2026 on: the end of 30C, NEVI after the IIJA authorization, and the December status of CFI and Buy America.

## What is strong (keep it through a mend)

1. Every figure I could check matches its source exactly. That covers:
   - AFDC's 82,021 DC fast ports (page dated 15 December 2026) and all the series arithmetic.
   - EVgo's 5,530 stalls, 160 added and 103 GWh up 8%.
   - LS Power's USD 2.00 and 56%, and Tesla's 84,465 against 73,817.
   - Kelley Blue Book's 262,649 and 6.4%, and 438,487 and 10.5%.
   - The WSDOT, NCDOT and CRS figures.
2. The sources are primary and trustworthy: SEC exhibits, state transportation departments, CRS and DOE. There is no market-report mill.
3. The open questions and the EVgo thread are what a principal would ask. The take-private bid, the DOE-loan stall build and the network throughput together make a real, specific story.
