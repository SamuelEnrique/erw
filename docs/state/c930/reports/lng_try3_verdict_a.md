# Verdict A: US LNG export terminals, try 3 (run c930-lng-try3, built 2026-12-15T12:29:04Z)

NOT YET. Score 6 of 10 for "I would forward this to a partner".

How this was checked: web search was refused (this session's search budget was already spent when the first query ran), so I could not search. Instead I read the report's own cited primary pages directly, about 30 of them: SEC filings (S14, S29, S102, S104, S107 and its filing index, S108, S113), DOE orders (S4, S6, S7, S15, S25), EIA pages and the EIA workbook (S12, S13, S23, S31, S106), company releases (S16, S18, S19, S21, S28), JPT (S101), Oilprice via Yahoo (S2) and Delfin's DOE report (S24). These pages refused me: S1 (S&P, 403), S9 (FERC, 403), S20 (Business Wire, 403), Energy Transfer's newsroom and Delfin's own site. Anything below marked "from memory" is my own knowledge and was not verified.

## The bar

| # | Bar line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | pass, with a flaw | The definition, scope, sub-segments and terms are clear. But the list of projects under construction leaves out Port Arthur LNG, Corpus Christi Midscale Trains 8 and 9, and Golden Pass Trains 2 and 3. |
| 2 | Real number, real series, source for each trend | pass, weakly | Every figure I recomputed matches the listed values (18%, 39%, 10%, 51%). All three are real EIA series and none is a projection. But the three trends (national exports, one terminal's exports, one terminal's FOB price) miss the niche's economics: capacity coming online, use of capacity, and the Henry Hub spread to TTF and JKM. Trend 1's title also misleads. |
| 3 | Companies and rounds right | pass, with faults | All 17 company rows have the right status, and no listed company is given a venture round. Nine of 11 capital rows check out against filings or releases as written. Two rows put a project cost in the Amount column beside named investors. Delfin's investor list comes only from Oilprice, and Delfin's own DOE filing lists Vitol as a buyer. The report leaves out Energy Transfer, Glenfarne and Port Arthur. |
| 4 | Last twelve months | pass | There are 12 events. Every one I could open is real and correctly dated. Missing, from memory: the EU's phase-out of Russian LNG and the status of Lake Charles LNG. |
| 5 | Open questions | pass | Four questions that belong to this market: when Qatari supply returns, how much 2026 FID capacity is contracted, the Henry Hub spread to TTF and JKM, and on-time starts. Each is tied to a figure or a page. |
| 6 | Neutral | pass | It states and compares. It never picks a winner and never recommends. |
| 7 | None of the forbidden items | fail, narrowly | No projection drawn as data, no market-report mill, no pitchbook, no battery or storage trend, no figure for a held grid. One filler sentence: the Companies lead (fault 10). |

## Faults, most serious first

1. **The build-out list is incomplete.**
   - Report: "Terminals and trains under construction or past a final investment decision: SPL Expansion Phase 1, CP2, Commonwealth LNG, Louisiana LNG and Rio Grande LNG".
   - Wrong: four projects are missing.
     - Port Arthur LNG Phase 1 (13.5 mtpa) is not on the list. S106, the EIA workbook the tool cites, lists it as "Under construction" with a 2027 start.
     - Corpus Christi Midscale Trains 8 and 9 are not on the list. DOE Order 5527, the report's own S15, says "the Trains 8 & 9 Project is currently under construction", and its footnote 10 puts them at more than 55% complete in August 2026.
     - Golden Pass Trains 2 and 3 are listed only as part of an operating terminal. S12 says they were still to start, in the second half of 2026 and the first half of 2027.
     - Port Arthur Phase 2, which took its FID in 2025 (from memory, not verified), is also absent.
   - At fault: search (it read S106 and S15 but did not build the list from them) and checks (nothing tests that every under-construction project in a cited EIA list appears in scope).
   - Seriousness: blocks showing. The build-out is the story of this niche, and a principal who knows Port Arthur will stop trusting the list.

2. **The Capital table mixes project cost with money raised and gives one project four figures.**
   - Report: "| 2026-05-15 | Caturus LLC (Commonwealth LNG, Cameron Parish, Louisiana) | final investment decision (project cost) | USD 13 billion | Kimmeridge, Mubadala Energy and CPP Investments provide new financing |"
   - Report: "| 2026-06-03 | Delfin Midstream (first floating LNG vessel, off Louisiana) | final investment decision (project cost) | USD 5 billion | the project's joint-venture equity framework: ..."
   - Report, in the prose: "Caturus's USD 9.75 billion project financing for Commonwealth LNG in May 2026, within total commitments of USD 21.25 billion".
   - Wrong: a project cost is not a round. Placed under "Investors", it reads as money those investors put in.
   - Commonwealth appears as USD 13 billion, USD 9.75 billion, USD 1.2 billion and USD 21.25 billion, and nothing reconciles them.
   - What is true: S18 (15 May 2026) says the deal "drew total commitments of $21.25 billion" but does not say what that covers. "Within" therefore states a relation the source does not give. It is probably the debt and equity offered set against the financing closed.
   - At fault: writer (row types) and checks (a "project cost" row should not enter the Capital table, or should sit apart from it).
   - Seriousness: blocks showing. The Capital table is what venture readers read most closely.

3. **Delfin's facts come from a secondary article that conflicts with the primary filing the tool read.**
   - Report: "Delfin's will be the first offshore LNG export project, with first exports targeted between 2029 and 2030".
   - Report, as investors: "Global Infrastructure Partners (GIP) (a division of BlackRock), Mitsui O.S.K. Lines (MOL) and Vitol".
   - Report, in Companies: GIP is "leader of the investor group at Delfin's investment decision".
   - Source of those claims: S2, an Oilprice.com article by Alex Kimani republished on Yahoo Finance on 11 June 2026.
   - What is true: Delfin's own semi-annual report to DOE (S24, 1 April 2026), which the report cites for the pipeline rupture, says Delfin "expects to start commercial operations of its first FLNGV in the first half of 2031".
   - The same filing lists Vitol Inc. as a buyer (0.5 MTPA for 15 years) among five SPAs totalling 3.3 mtpa, not as an equity investor.
   - S2 says GIP gives "major backing", not that it leads.
   - Not verified: I could not read S1 or Delfin's own FID release, so whether Vitol also took equity is unknown.
   - At fault: search (a USD 5 billion FID needs the company's own release) and checks (two cited sources give different dates for one milestone).
   - Seriousness: should be mended.

4. **The trends miss the niche's economics, and trend 3 is the weakest.**
   - Report: "Sabine Pass LNG export price rose over the year, far under its peak".
   - Wrong: EIA's export price at Sabine Pass is an FOB price linked to Henry Hub. A 10% move on the year, and a comparison with September 2022, tell a principal little.
   - The economics are the spread between US gas and what buyers pay abroad. The report gives that only in open question 3, from a single April week (TTF USD 14.80, JKM USD 16.02, S31).
   - The series shows something the Fact never says. The Sabine Pass price fell from USD 11.52 in February 2026 to USD 6.88 in March, while TTF rose 35% and JKM 51% after the closure (S31). So the margin widened outside the US.
   - The February spike is left unexplained and sits beside the Hormuz date, which invites a wrong reading: February's cargoes mostly predate the 28 February closure.
   - Also missing: a trend on capacity coming online by start year, or on exports against nameplate capacity.
   - The chart has 92 values over 128 months (2016-02 to 2026-09), and the gaps are not explained.
   - At fault: search (choose series that measure the niche's money; if the warehouse holds no TTF or JKM, say so) and writer (say what the comparison means).
   - Seriousness: should be mended.

5. **The "31-day month" device is stilted, and the Hormuz date is repeated.**
   - Report, trend 1: "the largest total of any 31-day month was 573,089 MMcf in March 2026. Exports had already reached 569,267 MMcf in December 2025, a month of the same length, before the Strait of Hormuz closed on 28 February 2026".
   - Report, trend 2: "The largest total of any 31-day month, 118,514 MMcf in March 2026, was close to the 115,867 MMcf of January 2026, a month of the same length, before the Strait of Hormuz closed on 28 February 2026."
   - Wrong: the phrasing reads as machine-made. The point is implied but never said: US terminals were already near full before the closure, so the shock raised prices abroad, not US volumes. In Bcf/d it is plain: about 18.4 in December 2025 against 18.5 in March 2026.
   - The 28 February date appears five times (both trends, Risks, open questions, timeline).
   - "the highest for any September since ... 1997" in Timing is a record a partner discounts.
   - At fault: writer.
   - Seriousness: should be mended.

6. **Trend 1's title misleads.**
   - Report: "US LNG exports grew from a year earlier across all terminals".
   - Wrong: this reads as "every terminal grew", but the series is the national total.
   - At fault: writer.
   - Seriousness: should be mended (small).

7. **An old source is labelled as read today.**
   - Report: "S106 (web, read 15 December 2026): U.S. Liquefaction Capacity".
   - What is true: the workbook says "Release Date: 2025-06-30" and "Next Release Date: 3Q2025". It still names Golden Pass's operator as "Qatar Petroleum, ExxonMobil".
   - Rows built on it say "The company EIA lists for ..." and carry "As of 2025-06-30".
   - Freeport's ownership rests on DOE Order 4961 of March 2023 (S114).
   - At fault: search (record the publisher's release date and prefer fresher pages) and checks (flag any source older than twelve months used for a status).
   - Seriousness: should be mended.

8. **The Investors cells are padded with whole bank syndicates and legal boilerplate.**
   - Report: "the lenders party thereto from time to time, not named; Sumitomo Mitsui Banking Corporation, as administrative agent; ...". This is 8-K language.
   - The report also lists 19 banks for Commonwealth and 26 for CP2.
   - Wrong: a partner wants the lead arrangers, not the full syndicate.
   - At fault: writer.
   - Seriousness: should be mended.

9. **The Policy section pads more than it helps.**
   - The lead sentence restates section 3(c) of the Natural Gas Act, which is textbook.
   - Of the five items, two are FERC scoping notices and two are applications. The Argent item lists only the March application.
   - The report leaves out DOE orders it read and cites elsewhere:
     - Order 5447, Argent's FTA authorization of 23 July 2026 (S7).
     - Order 5418, Plaquemines Expansion's FTA authorization of 6 May 2026 (S6, which appears only in the timeline).
     - Order 5404, Southern LNG's non-FTA authorization of 2 April 2026 (S4).
     - Order 3846-C, Cameron's partial vacatur of 30 April 2026 (S25).
   - FERC's proposed LNG blanket authorization program sits in the timeline, not here.
   - Also missing is the demand-side policy a principal expects: the EU's phase-out of Russian LNG and its methane rules for imports, and China's tariff on US LNG (from memory, not verified).
   - At fault: search and writer.
   - Seriousness: should be mended.

10. **The Companies lead is a filler sentence.**
    - Report: "The companies are six listed owners and developers of terminals, four jointly owned terminals and partnerships, Kinder Morgan's Elba Island subsidiary, the company behind the Freeport terminal, three private developers of new onshore and floating terminals, and two investors owned by larger groups."
    - Wrong: it only counts the table's rows.
    - At fault: writer and checks.
    - Seriousness: minor, but it is what fails bar line 7.

11. **The Southern LNG row is incomplete.**
    - Report: "Owns the Elba Island export terminal in Georgia; a wholly owned indirect subsidiary of Kinder Morgan, Inc."
    - What is true: SLNG is a wholly owned indirect subsidiary of Kinder Morgan (S4). The same order also records Public Citizen's point that Elba Liquefaction Company, L.L.C. "owns the liquification facility and then delivers the LNG to Southern LNG Company".
    - The row does not give that company's owners. From memory, not verified: Kinder Morgan 51% and EIG 49% since 2016.
    - At fault: writer.
    - Seriousness: minor.

12. **One citation is wrong.**
    - Report, timeline: "2026-11-30: Cheniere Energy announced a positive final investment decision on the first phase of the SPL Expansion Project ... [S15, S16]".
    - Wrong: S15 is DOE Order 5527 for Corpus Christi and says nothing about the Sabine Pass FID.
    - At fault: checks.
    - Seriousness: minor.

13. **There are two figures for one thing.**
    - Timing gives "17.77 Bcf/d" for September 2026 (S23). Trend 1's 532,547 MMcf over 30 days is 17.75 Bcf/d.
    - The likely cause is a data revision. The report should say which figure it uses.
    - At fault: checks.
    - Seriousness: minor.

14. **No unit bridge.**
    - The Terms define Bcf/d and mtpa but give no conversion between them.
    - Projects are stated in mtpa and trends in MMcf and Bcf/d, and the report never links them.
    - At fault: writer.
    - Seriousness: minor.

Checked and found right, so not faults:
- The "US-Israel war against Iran" wording is supported by S101: "As the US-Israel war against Iran stretched into its 20th day" (19 March 2026).
- EIA (S31) confirms the 28 February closure, the 4 March force majeure, "over 10 Bcf/d", and no laden carrier crossing between 1 March and 24 April.

## Company rows

1. Cheniere Energy, Inc. (LNG, Public): right. The SPL Expansion Phase 1 FID was announced 30 November 2026 (S16), and Corpus Christi Stage 3 was completed 28 August 2026 (S13).
2. Cheniere Energy Partners, L.P. (CQP, Public): right. SPL is its wholly owned subsidiary, and the term loan closed 24 November 2026 (S113).
3. Venture Global, Inc. (VG, Public): right. CP2's "peak production capacity of 29 MTPA" is confirmed (S107). The "as of" date of 2026-03-13 is stale given the October 2026 Galp award and the ConocoPhillips SPA.
4. NextDecade Corp (NEXT, Public, Nasdaq): right (S108).
5. Woodside Energy Group Ltd (ASX and NYSE: WDS): right. The 90%, 60% and 20% interests, 32% complete at 30 September 2026, first LNG in 2029 and steel supply all match S104.
6. Sempra (SRE, Public): right. It kept 25% and uses the equity method from 12 November 2026 (S102).
7. Sempra Infrastructure Partners, LP (Private): right. Ownership is 65% KKR Partners, 25% Sempra and 10% ADIA (S102).
8. Golden Pass LNG (Private joint venture, QatarEnergy 70%, ExxonMobil 30%): right (S12).
9. Cameron LNG (Private joint venture): right as stated. The partners match what I know, but I did not reopen S103.
10. Cove Point LNG: right that BHE GT&S holds 75%. The other 25% holder is not named (from memory: Brookfield). The "as of 2025" date is vague.
11. Freeport LNG Development, L.P. (Private): right as of the March 2023 DOE order. I could not verify its owners today.
12. Southern LNG Company, L.L.C. (Subsidiary): partly right. See fault 11.
13. Delfin Midstream (Private): right on status. The FID of 3 June 2026 is confirmed only by S2 (Oilprice). I could not read the primary release.
14. Caturus LLC (Private): right. The 9.5 Mtpa, the Mubadala 24.1% and the CPP 31% all match S18.
15. Argent LNG, LLC (Private): right. DOE Order 5447 says Argent Holdings holds control, Jonathan Bass is its sole member, and Baker Hughes holds 5% of HoldCo.
16. XRG (Subsidiary of ADNOC): right (S28).
17. Global Infrastructure Partners (Subsidiary of BlackRock): right on status. "Leader of the investor group" at Delfin is not supported; S2 says "major backing".

## Capital rows

1. 2026-11-24, SPL Senior Secured Term Loan, USD 3.25 billion: right. The 8-K (S113) shows a delayed-draw facility, closing on 24 November 2026, with SMBC as agent, Société Générale as trustee, MUFG as coordinating lead arranger, and MUFG with Société Générale as bookrunners.
2. 2026-11-12, Sempra Infrastructure Partners 45% sale: right. S102 gives USD 4.56 billion cash, USD 4.14 billion under equity-commitment instruments at 7.5% to 31 December 2027, and USD 1.20 billion in notes at 8.5%. The buyers are KKR affiliates and CPP Investments.
3. 2026-07-02, Rio Grande LNG senior secured notes, USD 3.5 billion: right (S108). The tranches are USD 1.0 billion at 5.25% due 2031, USD 0.5 billion at 5.50% due 2034, USD 1.25 billion at 5.75% due 2036 and USD 0.75 billion at 6.15% due 2041, sold under Rule 144A and Regulation S.
4. 2026-06, CQP 5.350% notes due 2036, USD 1.0 billion: right (S14).
5. 2026-06, CQP 6.050% notes due 2056, USD 750 million: right (S14). With the 2036 notes, the proceeds redeemed USD 1.5 billion of SPL's 2027 notes.
6. 2026-06-03, Delfin FID, USD 5 billion: the amount and date are right per S2, a secondary source. I could not verify the investor list, and Vitol is a buyer in Delfin's DOE filing. A project cost is not a round.
7. 2026-05-15, Caturus FID, USD 13 billion: the number is right (S18 calls it a "$13 billion project"). It is wrong as a capital row, because it is a project cost, not money raised.
8. 2026-05-15, Commonwealth LNG project financing, USD 9.75 billion: right (S18). I did not reopen S17's bank list.
9. 2026-05-15, Caturus financing from CPP Investments, USD 1.2 billion, raising its stake to 31%: right (S18).
10. 2026-03-13, CP2 Phase 2 project financing, USD 8.6 billion: right. The filing index is dated 2026-03-13 and the main document is vg-20260313.htm. BBVA and MUFG were lead arrangers, and total CP2 financing is USD 20.7 billion (S107).
11. 2026-01-27, XRG buys a further 7.6% of Rio Grande Trains 4 and 5 from GIP, price undisclosed: right (S28).

Timeline events:
- Checked and right:
  - 30 November (SPL FID)
  - 12 November (Sempra)
  - 28 August (Corpus Christi Stage 3)
  - 3 June (Delfin, secondary source)
  - 15 May (Commonwealth)
  - 6 May (Order 5418, 1,624.25 Bcf a year)
  - 22 April (Golden Pass first cargo)
  - 13 March (CP2 Phase 2)
  - 4 March (QatarEnergy force majeure)
  - 27 February (Hanwha Aerospace, 1.5 mtpa for 20 years from 2030; Business Wire's header says 26 February)
- Could not verify:
  - October 2026, FERC blanket authorization proposal (ferc.gov returned 403).
  - October 2026, ConocoPhillips SPA (Business Wire returned 403). The URL carries the date 1 October 2026.
- Expected but missing (from memory, not verified):
  - Energy Transfer's Lake Charles LNG. It is on the EIA approved list the tool read, and I recall development was suspended in December 2025. Energy Transfer appears nowhere in the report.
  - The EU's adopted phase-out of Russian LNG, which drives European demand for US cargoes from 2026 to 2027.
  - The Ras Laffan strikes of 19 March 2026 and the Petrobras SPA of 29 September 2026 (S21) appear only in Risks and Terms. The strikes matter more to the timeline than the Hanwha SPA.

## What a principal would still want

- One number for the build-out: US nameplate capacity today, capacity under construction by expected start year, and the share already sold under long-term contracts.
- The spread as a chart over the year: Henry Hub against TTF and JKM. Every terminal's margin and two of the open questions turn on it.
- Where risk capital fits. The report lists only project finance and listed owners. For a venture committee it should say which parts of the chain have venture-backed companies (floating or modular liquefaction, methane measurement for the EU import rules), or that none were found.

## What is strong (keep it through the mend)

- Accuracy. Every figure I checked against its primary source matched: SEC 8-Ks, DOE orders, EIA articles and company releases, about 30 checks. The arithmetic in all three trends is right.
- The year's real events are present and correctly dated: the Hormuz closure and the Ras Laffan damage; four FIDs (CP2 Phase 2, Commonwealth, Delfin, SPL Expansion Phase 1); Golden Pass's first cargo; Corpus Christi Stage 3; and the Sempra and KKR closing.
- The Risks table is specific and sourced: the Galp award with its USD 170 million cap and a damages hearing expected in 2027 or 2028, the Delfin rupture with its PHMSA docket, Woodside's steel, and Cameron's partial vacatur. The open questions belong to this market. The search for primary sources (SEC, DOE, EIA) that produced these should be kept.
