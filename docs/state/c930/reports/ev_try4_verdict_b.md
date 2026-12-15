# Verdict B: Public EV fast charging in the US (run c930-ev-try4)

Read 15 December 2026 by the second reader. Web search stopped after two queries: the session's shared search budget was spent. Everything after that was checked by opening primary pages directly: SEC EDGAR, the court's judgment PDF, the CRS report, govinfo, AFDC, IONNA, SC Commerce, Utility Dive, Revel, Alpitronic, BTC Power, Electric Era and Kempower. Rows I could not open a page for are marked as such.

**NOT YET. Score 5 of 10** for "I would forward this to a partner".

Every figure I checked matches its source, and the policy timeline is good. The report still fails as an investor document. It gets two company statuses wrong or leaves them blank. It misses the one consolidation deal of the year inside its own company list (Revel's merger with EQT-backed Voltera). It reports EVgo's growth numbers but leaves out the drop in throughput per stall that explains LS Power's bid. And its headline trend sits beside a December 2026 count that implies 2026 added fewer ports than 2025, without saying so.

## 1. The bar

| # | Line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | Public DC fast ports in the US, the networks that run them and the makers of their chargers; in and out of scope are clear. |
| 2 | Every trend: real number, real series, source | Pass (weak) | The Facts equal the listed values and the series measure what the titles say. But there are only two trends, both stock counts. One is about vehicles, not charging (its Fact says so itself). Trend 1's "most in the latest" stands beside the report's own 2026 count, which implies a slower 2026. |
| 3 | Companies right, true status, latest round | Fail | Alpitronic Americas and BTC Power have the status "Not stated". Revel's latest round is given as "not disclosed", and its May 2026 merger with Voltera is absent. A take-private proposal is filed as a "Round". ChargePoint is missing, and so are the Mercedes-Benz and Rivian networks, which rank second and third in the study the report cites. |
| 4 | Last twelve months stated | Fail | The seven events are real and mostly dated right. Missing: the Revel and Voltera merger (26 May 2026), EVgo's falling throughput per stall and its 2026 outlook (9 November 2026), and the states' December 2025 suit over the CFI pause. IONNA's ranking is dated to its press release, not to the study. |
| 5 | Open questions named | Pass (weak) | NACS and the network split, and the post-30C pace of new ports, are real questions. The registration question is about data lag. Missing: utilisation and unit economics, consolidation, and whether NEVI money is obligated after the judgment and the transfer. |
| 6 | Neutral | Pass | No winner is picked and nothing is recommended. Selection in the EVgo entry tilts it positive, but it does not advocate. |
| 7 | None of the forbidden items | Fail (minor) | No projection, mill, pitchbook, storage trend or held-grid figure. Filler sentences are present (quoted in fault 10). |

## 2. Faults, most serious first

**1. Revel: the year's consolidation deal is missing, and the row is stale and wrong on its round.**
- **The report says:** "Revel (Revel Transit, Inc.) | | Private | ... | not disclosed | 2025-02 | S118, S119", sourced to a 2019 Form D and a February 2025 loan profile.
- **What is true:** Revel's own press page (https://gorevel.com/press) lists Bloomberg, 26 May 2026: "Revel to Merge With EQT-Backed Voltera, Uniting EV Charging Networks". Bloomberg refused the article, so I could not verify the terms or the closing. Its status may have changed and must be checked.
- **The round:** Revel's last disclosed equity round is a Series B of February 2022 led by BlackRock. The NY Green Bank profile the report cites (S118) names "BlackRock Climate Infrastructure Fund" as investor. The figure in press coverage is USD 126 million. I saw that amount only on the Crunchbase news page linked from Revel's press page, which the brief excludes, so confirm it from Revel or BlackRock before it is used.
- **Why it matters:** the merger is inside the window and inside the niche, and the report already has Revel as a company.
- **Tool at fault:** search (no 2026 news query per company); checks (accepted an "As of" date of 2025-02 and a 2019 Form D as the status source).
- **Severity:** blocks showing.

**2. Two companies have no status.**
- **The report says:** "Alpitronic Americas, Inc. | | Not stated" and "BTC Power | | Not stated".
- **Alpitronic:** the parent's legal notice (https://www.alpitronic.it/en/legal-notice/) says Alpitronic Srl of Bolzano is a single-member Srl controlled and directed by Alpitronic Holding Srl. Its about page (https://www.alpitronic.it/en/about-us/) names four founders and the Charlotte office as North American headquarters. The row should read: subsidiary of Alpitronic Srl (Bolzano, Italy), privately held. The report's own row already names the Bolzano global headquarters, so the tool had the clue.
- **BTC Power:** neither its about page nor the cited blog names an owner. Could not verify. The row repeats the blog's "the support of one of the world's largest utilities, which it does not name". That is marketing copy, not a status.
- **Tool at fault:** search (did not read the parent's legal notice or filings); checks (a "Not stated" status should block the row).
- **Severity:** blocks showing (bar line 3).

**3. EVgo's Q3 entry gives the growth numbers and leaves out the decline.**
- **The report says:** "EVgo reported 5,530 stalls in operation ... after adding 160 new DC fast charging stalls in the quarter, and network throughput of 103 GWh in the quarter."
- **What is true:** these figures are right (https://www.sec.gov/Archives/edgar/data/1821159/000182115926000032/exhibit991evgoearningsrele.htm). The same release also gives these, which the report does not:
  - average daily throughput per stall fell from 295 kWh (Q3 2025) to 283 kWh (Q3 2026);
  - 2026 total revenue guidance of USD 375 to 400 million, which press summaries describe as a cut;
  - 1,075 to 1,275 new stalls expected in 2026.
- **Why it matters:** this is the utilisation signal of the market. It is also the context a partner needs for LS Power's USD 2.00 bid at a 62% premium.
- **Tool at fault:** writer (selection).
- **Severity:** should be mended. It borders on non-neutral.

**4. Trend 1's headline is undercut by the report's own 2026 count, and the report does not say so.**
- **The report says:** "rose every year, most in the latest", then in the Fact "... give 82,021 DC fast ports, a count taken before the late-December count for 2026."
- **What is true:** 82,021 matches AFDC (https://afdc.energy.gov/stations/states, updated 12/15/2026). 82,021 minus 68,599 is 13,422 ports added in 2026 to 15 December, against 17,206 in 2025. Unless the two counts are not comparable, 2026 added fewer ports than 2025, two weeks before year end. A partner does that subtraction at once.
- **The mismatch:** the report then asks in Open questions whether the pace changed in the second half of 2026. It should first state what its own numbers show for the whole year. If the two AFDC counts are not comparable, the Fact should not set them side by side.
- **Tool at fault:** writer; checks (no check that a trend title still holds against the newest figure in the same Fact).
- **Severity:** should be mended.

**5. The trends are too thin for a market report.**
- **What is there:** two series, ports and registered BEVs, both stock counts. Trend 2's Fact concedes "a count of vehicles and not of charging".
- **A ratio left uncomputed:** the two series together give BEVs per public DC fast port: about 58 in 2020, 87.6 in 2024 and 82.9 in 2025. The report does not compute it, and then asks for it in an open question.
- **What is missing:** nothing on utilisation, price per kWh, reliability, or the share of ports by network (Tesla's share is the structural fact of this market).
- **Tool at fault:** search (for series in the warehouse and for a per-network split from AFDC); writer.
- **Severity:** should be mended.

**6. The Capital section confuses kinds of capital and has no equity in the window.**
- **The report says:** "2026-11-02 | EVgo Inc. | unsolicited, non-binding proposal to take private ... | 2.00 USD per share". A non-binding take-private offer is not a round, and a per-share price is not an amount raised.
- **The window:** the only row inside the last twelve months is that proposal. The narrative ranks loans from 2024 and 2025 ("The largest public money found is ...", "Private money found is ..."). If no equity round was found in the niche in twelve months, that is itself a finding and should be stated plainly. The Revel and Voltera merger belongs here.
- **Machine-made wording:**
  - "EVgo (Voyager Borrower)" and "EVgo (Swift Borrower)": SPV names from the filings, meaningless to a reader;
  - "debt and options to acquire securities, Form D exempt offering of USD 15,000,000 (date of first sale)": garbled.
- **Tool at fault:** writer; checks (the Round column should refuse a proposal).
- **Severity:** should be mended.

**7. Obvious companies are missing.**
- **Not named:**
  - ChargePoint (NYSE: CHPT), the largest US network by ports and a maker of DC fast chargers;
  - Mercedes-Benz Charging Network and Rivian Adventure Network, second and third in the J.D. Power 2026 study the report cites for IONNA (Tesla dropped to fourth, also unsaid);
  - bp pulse;
  - Voltera.
- **Tool at fault:** search.
- **Severity:** should be mended. Not blocking alone: the niche is understandable without them.

**8. IONNA's ranking is misdated.**
- **The report says:** "2026-09-30: IONNA surpassed 180 live charging sites nationwide and took the top ranking ... in the JD Power 2026 ... Study."
- **What is true:** IONNA's release (https://www.ionna.com/news/ionna-ranked-1-in-jd-power-study-as-network-more-than-doubles-size-during-2026/) is dated 30 September 2026, and the 180 sites are right. The study itself was published in August 2026: Electrek's report is dated 13 August 2026, and J.D. Power's own page refused the request. Two events are fused under one date.
- **Tool at fault:** writer; checks.
- **Severity:** minor.

**9. Repetition, and the Policy section pads.**
- **30C's end** appears four times: Terms, Policy, the last twelve months, Open questions.
- **The NEVI transfer and the 23 January judgment** each appear in Policy and again in the last twelve months, nearly word for word.
- **The EVgo DOE loan** appears in the Capital narrative, the Capital table and Timing.
- **Policy section:** its lead sentence is useful: USD 5 billion for NEVI, and 183 NEVI-funded stations in 20 states as of the CRS count of 16 June 2026, now six months old. Its three bullets duplicate the timeline.
- **Tool at fault:** writer.
- **Severity:** should be mended.

**10. Filler sentences (bar line 7).**
- "NACS: the North American Charging Standard, a charging connector standard"
- "NEVI Formula Program: a formula program to deploy publicly accessible EV charging infrastructure"
- "Rechargery: IONNA's name for its charging stations"
- "Hydrogen, propane and other alternative fuel stations: other fuels, counted in the same station tables."
- "a count of vehicles and not of charging"
- The Timing "Evidence" line, "Revel's NY Green Bank facility covers four active sites and the construction of nine new sites in New York City.", offered as evidence for "deploying at scale".
- **Tool at fault:** writer; checks.
- **Severity:** minor.

**11. Stale figures where newer ones were at hand.**
- **The DOE loan balance:** "USD 140.6 million was outstanding under it on 31 December 2025" comes from the 10-K, while the report cites the Q3 2026 10-Q for another row.
- **Kempower:** its row is "As of 2023-09-20".
- **BTC Power:** its row is "As of 2025-04-23".
- **Tool at fault:** writer; search.
- **Severity:** minor.

**12. The Electrify America risk row reads one-sidedly against its own source.**
- **The report says:** "Volkswagen's ten-year funding commitment to Electrify America has run its term".
- **What the source says:** the cited Utility Dive piece of 8 December 2026 (https://www.utilitydive.com/news/electrify-america-confirms-life-beyond-vws-10-year-funding-commitment/876707/) is headlined as a confirmation of life beyond the commitment. It says the network adds about 700 chargers and 140 stations a year, expects a similar pace in 2027, and plans 800 kW hardware in 2027. The commitment assured funding "through 2026", so "has run its term" is also a few days early.
- **Tool at fault:** writer.
- **Severity:** minor.

**13. Chart period labels.**
- **The report says:** "2025-01-01: 68599", for a count the title says was taken "near the end of December". A reader of the chart may read it as January 2025.
- **Tool at fault:** writer (chart labels).
- **Severity:** minor.

## 3. Company and capital rows

**Companies**
- Tesla, Inc. (TSLA, public): right. Listed on Nasdaq; the 10-K for FY2025 page was not re-read.
- EVgo Inc. (EVGO, public): right. Nasdaq; LS Power holds about 56% of voting power per the 8-K of 2 November 2026.
- Electrify America LLC (subsidiary): right. Privately held subsidiary of Volkswagen Group of America, Siemens minority since 2022; no ownership change as of Utility Dive, 8 December 2026.
- IONNA (private JV): right on status and partners. Latest round: could not verify. The founding capital commitment of the automakers is not given.
- Revel (private): wrong or stale.
  - Latest equity round: Series B, February 2022, led by BlackRock (amount to be confirmed, see fault 1).
  - Merger with EQT-backed Voltera announced 26 May 2026 (headline on gorevel.com/press; terms not verified).
- Electric Era Technologies (private): right. The Form D of 19 August 2025 is its latest on EDGAR (EDGAR company listing, CIK 1823119).
- Kempower (Nasdaq Helsinki: KEMPOWR, public): right (https://investors.kempower.com/share/). Role source dated 2023.
- BTC Power ("Not stated"): could not verify the owner. The status as given fails the bar.
- Alpitronic Americas ("Not stated"): wrong. Part of Alpitronic Srl, Bolzano, controlled by Alpitronic Holding Srl, privately held (alpitronic.it legal notice).
- LS Power (private): right. Family and employee owned; majority holder of EVgo.

**Capital**
- 2026-11-02, EVgo, LS Power USD 2.00 per share: right as a fact. Confirmed by EVgo's 8-K and press release: 62% premium to the 30-day VWAP, special committee formed. Wrong as a "round".
- 2025-08-08, Electric Era Form D: right. Debt and option to acquire; USD 15,000,000 offered, USD 8,879,990 sold, first sale 8 August 2025, 15 investors (https://www.sec.gov/Archives/edgar/data/1823119/000182311925000002/primary_doc.xml).
- 2025-07-23, EVgo USD 225 million term loan: right. 8-K filed 28 July 2025 (https://www.sec.gov/Archives/edgar/data/1821159/000110465925070992/tm2521611d1_ex99-1.htm). The release names SMBC as structuring agent and coordinating lead arranger, with BMO, RBC and ING as joint lead arrangers. It also gives an extra USD 75 million of incremental availability (up to USD 300 million) and a 5-year tenor, both omitted.
- 2024-12-27, Revel and NY Green Bank, up to USD 60 million: right. Closed 27 December 2024; BlackRock Climate Infrastructure Fund named as investor (the profile PDF, read in full).
- 2024-12-12, EVgo DOE loan guarantee, up to USD 1.248 billion: right as to the December 2024 DOE guarantee of about USD 1.25 billion. The DOE page was not re-read (the URL tried returned 404).
- 2022-06-28, Electrify America USD 450 million from VW and Siemens: right (known announcement of June 2022; Siemens PDF not re-read).

## 4. What a principal would still want

- Unit economics: kWh per stall per day, price per kWh and uptime, by network, and their direction in 2026. EVgo's own figure fell from 295 to 283 kWh per stall per day.
- Market structure: share of public DC fast ports by network (Tesla against the rest) and how it moved in 2026; consolidation and the prices paid (EVgo take-private, Revel and Voltera).
- Where the money is now: equity raised in the niche in 2026, or a plain statement that none was found; NEVI money obligated against money transferred away; a current NEVI-funded station count.

## 5. What is strong (keep it through the mend)

- Sourcing is primary and clean: SEC filings, IRS, govinfo, the court's own judgment, CRS, AFDC. There is no mill and no pitchbook, and every figure I checked matched:
  - EVgo Q3, the LS Power terms, the PL 119-75 amounts (USD 503,756,000, USD 300 million, USD 75 million);
  - the judgment's terms (20 states and DC, the 6 February 2025 suspension vacated);
  - the NY Green Bank loan, the Electric Era Form D;
  - AFDC's 82,021 ports and 5,689,100 BEVs;
  - the Alpitronic plant (USD 33.94 million, 70 jobs, February 2027).
- The federal policy timeline for the window is accurate and specific. A partner would not find it elsewhere in one place.
- The Risks table's "Not known" column is honest about what the sources cannot say, and the tone stays neutral throughout.
