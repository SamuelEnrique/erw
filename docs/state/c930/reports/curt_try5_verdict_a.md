# Verdict A: curtailment try 5 (run c930-curt-try5, built 2026-12-15)

NOT YET. Score 4 of 10 for "I would forward this to a partner".

Web search and fetch worked. About 30 searches and page reads, spent mostly on bar lines 3 and 4. I also extracted the text of CAISO's Q3 2026 benefits report (S101) and checked Table 5, the EDAM transfer table and the participant count against the report.

## The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass, narrowly | The definition, the in-scope and out-of-scope lists and the terms are precise. But the niche is a grid phenomenon with three sinks, not a market where a company earns money, and nothing in the report says who earns from the surplus. |
| 2. Every trend: real number, real series, source | Pass | Every figure in both Facts equals the listed values (sums, ratios and percentage points recomputed). The series measure what the titles say and they are not projections. Weaknesses: both trends come from one table on one subject, and the "where the surplus goes" half of the title has no chart at all. |
| 3. Companies right, status and latest round | Fail | All four capital rows are right. The Avantus row's "Latest round: not disclosed" is wrong: Avantus closed a USD 1.05 billion corporate credit facility on 3 August 2026, plus over USD 525 million of construction debt and USD 300 million of tax equity for Aratina 2 in July and August 2026. The Capital claim that no venture or growth round was found for a California surplus-absorbing company is untrue (Antora Energy's USD 550 million Series C, July 2026). |
| 4. Last twelve months stated, real, dated, the ones that matter | Pass, narrowly | Every listed event I checked is real and correctly dated. Missing: BPA's 16 March 2026 proposed decision to join Markets+ (go-live 1 October 2028), the record May 2026 curtailment month, PGE's 1 October EDAM entry (it appears only in Timing), the Avantus financings and the Antora round. Two of the listed items are procedural (a report's publication, a loan-guarantee request). |
| 5. Open questions real | Pass | Q1 (how much surplus EDAM expansion takes) and Q3 (what the CPUC 6,000 MW will be) are real questions for this market. Q2 rests on a false premise (no funded companies), and its window (since December 2024) differs from the Capital section's (December 2025 or later). |
| 6. Neutral | Pass | It never recommends or picks a winner. One risk row implies that a named company's contracts lose the federal credits without showing it (fault 5). |
| 7. None of the forbidden items | Pass, narrowly | No projection, no market-report mill, no pitchbook, no held-grid figure (SPP is named only as the operator of Markets+; no SPP figure appears). No trend or title is about storage, but the whole Capital section is standalone-battery project finance (see fault 14). Borderline filler is quoted in fault 11. |

## Faults, most serious first

1. **The Capital section and open question Q2 say venture rounds are absent, and they are not.** The report says: "No venture or growth round of December 2025 or later was found for a California company that takes up surplus solar through flexible load, charging software, hydrogen or heat, and the newsrooms of Rondo Energy and WeaveGrid announce none." Q2 adds that no other company "was found with one".
   - What is true: Antora Energy, a thermal-battery maker that turns electricity into industrial heat and builds in San Jose, California, closed a USD 550 million Series C on 30 July 2026, co-led by G2 Venture Partners and Eclipse (https://pv-magazine-usa.com/2026/08/03/antora-raises-550-million-for-u-s-made-thermal-battery-storage/ ; https://www.energy-storage.news/antora-energy-closes-us550-million-series-c-to-scale-us-thermal-battery-deployment/).
   - Antora's showcase deployment is in South Dakota, so whether it takes up California's surplus can be argued. But it sits in exactly the "heat" frame the report chose when it checked Rondo, a heat-battery maker.
   - Emerald AI (flexible data-center load, USD 150 million Series A, 25 August 2026) is Washington-based, so it is not a counter-example. The checks found no California hydrogen or flexible-load round either way.
   - The search behind this claim was two newsrooms. A claim that something is absent needs a wider search than that.
   - Part at fault: search (company and round search), and checks (a claim of absence should need a recorded wide search).
   - Seriousness: blocks showing. It is the one sentence a venture reader reads first, and it is wrong.

2. **The Avantus row's latest round is wrong, and the Capital section misses Avantus's 2026 financings.** The row reads "not disclosed", and the Capital lead says "The largest financings found are Arevon Energy's USD 920 million ... and USD 566 million".
   - Avantus closed a USD 1.05 billion upsized corporate credit facility on 3 August 2026 (https://pv-magazine-usa.com/2026/08/03/avantus-closes-1-05-billion-upsized-corporate-credit-facility/).
   - For Aratina 2 (150 MW of solar and 452 MWh of storage in Kern County, under a 15-year PPA with SCE), it also closed over USD 525 million of construction financing from BBVA, CIBC and Santander in July 2026, and a USD 300 million tax equity commitment from Truist in August 2026 (https://avantus.com/news/Avantus-Secures-Over-525-Million-to-Advance-Aratina2-Solar-and-Storage-Project-in-Southern-California ; https://pv-magazine-usa.com/2026/08/24/avantus-closes-300-million-tax-equity-commitment-for-aratina-2-solar-and-storage-facility/).
   - All three are inside the report's own scope line, "the contracts and financings that build them or pair them with new solar".
   - The row's "backed by strategic investment from KKR and EIG" also understates the ownership: KKR has held a majority stake since July 2024, with EIG as the other equity investor (https://www.businesswire.com/news/home/20240730341830/en/Avantus-Announces-Completion-of-Acquisition-by-KKR-and-Closing-of-522-Million-Development-Facility).
   - Part at fault: search. Seriousness: blocks showing (a company row is wrong).

3. **Half the niche has no trend.** The title is "Curtailed wind and solar power and where the surplus goes", but both trends are curtailment from one ERW table (iso_curtailment_monthly). Trend 2 largely restates Trend 1 as a share.
   - There is no chart of where the surplus goes: CAISO's monthly real-time and day-ahead transfers out, or exports at midday. There is also no CAISO price series, such as negative-price hours or the solar capture price, and CAISO prices may be shown.
   - A principal reads two charts that both say "curtailment rose".
   - Part at fault: search (series selection) and writer. Seriousness: should be mended. Together with faults 1 and 2, it is why the report gives a venture reader little.

4. **A "Not known" cell is answerable from a public decision the report missed.** Risk 1 says: "When the Bonneville Power Administration would begin trading in Markets+: SPP's page of 27 February 2026 gives its policy decision of May 2025 to pursue participation and no start date".
   - BPA's letter of 16 March 2026 proposes to join Markets+ "with a target market go-live date of October 1, 2028" (https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf).
   - Powerex filed comments on 2 April 2026 urging BPA to finalize the decision. A Ninth Circuit challenge to BPA's 2025 policy (NW Energy Coalition v. BPA) has a memorandum dated 21 October 2026. I could not read that memorandum's outcome.
   - This is also the most important missing event of the twelve months for this report's own risk.
   - Part at fault: search (it stopped at SPP's page and did not read BPA's own). Seriousness: should be mended.

5. **Risk 2 treats the physical construction start as the tax "beginning of construction".** The report says: "Avantus expects to start building Buttonbush 1A and 1B ... in 2027 and to run them from 2029, after both dates of Public Law 119-21 that end the clean electricity credits for wind and solar facilities".
   - A project can begin construction for tax purposes before 4 July 2026 through physical work of a significant nature, even when the main build starts in 2027. The press release's "construction expected to start in 2027" does not show that the credits are lost.
   - The row implies that a named company's two contracts lose the credits, with no source saying so.
   - The "Not known" column names CPUC approval, but the real unknown is whether the projects are safe-harboured.
   - Part at fault: writer (it inferred a tax outcome from a press-release date), and checks (a risk naming a company should rest on a source stating the risk). Seriousness: should be mended.

6. **Trend 1 picks odd comparison years.** The Fact says: "192,592 MWh in November 2026, 35.5% more than the 142,083 MWh of November 2024 and 352.2% more than the 42,590 MWh of November 2021; November 2025, at 22,747 MWh, was the lowest November since 2017".
   - All the numbers are right, but the year-earlier comparison (about +747%) is skipped in favour of 2024 and 2021. A reader suspects cherry-picking or a machine rule.
   - The story a principal would expect is missing: spring 2026 was a record. CAISO's own key statistics give wind and solar curtailment of 1,460,005 MWh in April and a record 1,448,995 MWh in May, up 221% on May 2025 (https://www.caiso.com/documents/key-statistics-may-2026.pdf, as reported in search results).
   - Part at fault: writer. Seriousness: should be mended.

7. **Two different windows for the same claim.** Capital says "December 2025 or later". Q2 says "Neither Rondo Energy nor WeaveGrid announces a funding round since December 2024".
   - WeaveGrid's last announced round, USD 28 million led by Woven Capital, is dated 13 December 2024 by Mercom, so "since December 2024" is right only on a strict reading of "since".
   - For Rondo, aggregators list a 2025 round that I could not confirm from Rondo itself.
   - Part at fault: writer and checks (one claim, one window). Seriousness: should be mended.

8. **The battery figure includes capacity outside California.** The report says: "batteries in California reached 21,112 MW in August 2026".
   - The CEC's release of 7 August 2026 counts about 2,000 MW of utility-scale batteries in Nevada and Arizona, plus small residential and commercial systems, within the 21,112 MW. In-state utility-scale storage is near 16,000 MW (https://www.energy.ca.gov/news/2026-08/california-surpasses-21000-megawatts-battery-resources-supporting-states).
   - The wording should be "battery resources serving California". Part at fault: writer. Seriousness: minor.

9. **The twelve-month list is padded with procedure and misses events that matter.**
   - "2026-10-29: CAISO published its Western Energy Markets Quarterly Benefits Report" is a publication, not an event. Its numbers belong in Evidence.
   - "2026-04-22: CAISO management asked its Board of Governors to authorize a guarantee ..." reports a request, not its outcome. A FERC order of 10 August 2026 in ER26-2789 accepted CAISO's tariff revisions for the Regional Organization for Western Energy, effective 1 January 2028 (https://www.caiso.com/documents/aug-10-2026-order-accepting-tariff-revisions-regional-organization-for-western-energy-er26-2789.pdf; title read, order not read).
   - Missing from the list: BPA's 16 March proposed decision (fault 4); PGE's EDAM entry on 1 October 2026 (in Timing only); the WEIM entry of Black Hills and BHE Montana on 6 May 2026 (in Evidence only); the record curtailment of April and May 2026; Avantus's August financings; Antora's Series C; and the CEC's statement that Californians used more solar than natural gas in the first half of 2026 (same CEC release).
   - Part at fault: writer (event selection) and search. Seriousness: should be mended.

10. **The companies table is thin and partly off-niche.**
    - Bright Horizon Energy is one of four companies because its South Dakota, Wyoming and Montana utilities joined the WEIM. They are not adjacent to CAISO, and nothing shows they take California's surplus.
    - Missing are PacifiCorp (Berkshire Hathaway Energy) and Portland General Electric (NYSE: POR), the only two day-ahead counterparties the report itself names.
    - Also missing are the California buyers and owners that appear in the report's own sources: PG&E (NYSE: PCG, the Buttonbush and Nighthawk offtaker), MCE (Cormorant), Clean Power Alliance (Rexford 2), Sonoma Clean Power (Pome) and Arevon (both capital rows, no company row).
    - Not one company is venture-backable.
    - Part at fault: search and writer. Seriousness: should be mended.

11. **Stilted, repeated and machine-made text.**
    - The sentence on the change of source is repeated in both Facts with full URLs: "The 2025 months come from CAISO's production and curtailment files (https://...) and the 2026 months from CAISO's Daily Renewable Report (https://...), both CAISO's own counts, so these comparisons cross that change of source."
    - The dates in Public Law 119-21 are stated three times (Policy, Risk 2, twelve months). The EDAM launch appears five times. The 6,000 MW appears three times. The four Policy items repeat four twelve-month items almost word for word.
    - The H.R. 2347 entry is a single sentence of over 100 words.
    - "(formerly Black Hills Corporation; EDGAR CIK 1130464)" sits in a company name cell.
    - "whose PowerWatch balancing authority is run from Great Falls, Montana" is trivia.
    - The Companies lead, "The companies are the nonprofit operator of California's grid and of the two Western markets, a listed utility group ..., and two privately held developers and owners of solar and storage in California.", restates the table.
    - Part at fault: writer. Seriousness: minor, but a partner would wince.

12. **The references look scraped.**
    - S1 is titled "FINANCE/FPP/A. Gordon Page 1 of 4 Memorandum To: ISO Board of Governors", and S7 is titled "601777006 - 1 - ALJ/JF2/nd3 Date of Issuance 3/5/2026".
    - S18 cites the Avantus release through finance.yahoo.com rather than Avantus's newsroom.
    - E1 and E2 are the same table listed twice.
    - No source is untrustworthy; all are primary documents or trade press.
    - Part at fault: writer and checks. Seriousness: minor.

13. **The H.R. 2347 Policy line is narrow and leaves out the provision that bears on loads.** The line says "Lets wind and solar permit applicants sue over patterned denials".
    - Section 1402 covers many kinds of energy project, not only wind and solar (the IFP analysis counts 46: https://ifp.org/wp-content/uploads/Project-Certainty-under-the-Bipartisan-American-Affordability-and-Jobs-Act.pdf).
    - The White House fact sheet says the law will "require data center developers to pay for the electricity generation and transmission needed to power their facilities" (https://whitehouse.gov/briefings-statements/2026/12/fact-sheet-president-trump-signs-bipartisan-american-affordability-and-jobs-act-into-law). That bears on the "loads that move into the hours of surplus" sub-segment.
    - The law, its date (3 December 2026) and its number are right.
    - Part at fault: writer. Seriousness: minor.

14. **Every financing in the Capital section is for a standalone battery** (Nighthawk and Cormorant), and the Timing stage rests partly on battery megawatts. No trend or title is about storage, so this does not fail line 7 as written. But if the rule's purpose is to keep the report off storage, this one leans on storage wherever money appears. This is for Samuel's ruling. Part at fault: search (capital search). Seriousness: minor, pending a ruling.

15. **The court ruling is stated a little broadly.** The report says "must end a set of policies limiting solar and wind permitting on federal land while the litigation continues".
    - Chief Judge Denise Casper's preliminary injunction of 21 April 2026 (Renew Northeast v. DOI) blocks five actions and applies to members of the plaintiff groups (https://www.wbur.org/news/2026/04/21/boston-federal-judge-strikes-down-some-trump-administration-actions-that-have-slowed-clean-energy-projects).
    - I could not verify Burgum's 13 May appeal statement (S12). The press I found quoted Interior as declining to comment.
    - Part at fault: writer. Seriousness: minor.

## Company and capital rows

- CAISO, nonprofit, grid and market operator: right. It runs the WEIM, which has 24 participants by S101 page 7, and the EDAM, which started on 1 May 2026 by S101 page 2.
- Bright Horizon Energy Corporation, NYSE: HZN, public: right. The 8-K Item 2.01 gives the merger as effective 13 November 2026, with trading as HZN from 16 November 2026 (https://www.sec.gov/Archives/edgar/data/1130464/000110465926127601/tm2629827d1_8k.htm). Its utilities joined the WEIM on 6 May 2026. The row is right, but its relevance to the niche is thin.
- Avantus, private: wrong in part. Private is right. The latest round should be the USD 1.05 billion corporate credit facility of 3 August 2026 (plus the Aratina 2 financings), not "not disclosed". KKR is the majority owner, not a "strategic investor". Buttonbush 1A and 1B (800 MW, 3,200 MWh, PG&E, subject to CPUC approval, operation 2029) is right (https://www.pv-tech.org/avantus-800mw-3-2gwh-offtake-agreement-california/).
- MN8 Energy, private: right in substance. The Greenbacker acquisition closed on 1 December 2026 for USD 350 million base plus up to USD 25 million contingent. The Pome battery (100 MW, 400 MWh, Poway, tolled to Sonoma Clean Power) was announced in commercial operation on 19 and 20 May 2026. MN8 Energy Holdings LLC files with the SEC (S-4, 8-K) while its units are unlisted, so the status should read "SEC-reporting, unlisted" rather than plain "Private".
- Capital, Arevon Cormorant, USD 566 million, 2026-12-15: right. The release is dated 15 December 2026. The components are a USD 202.5 million construction-to-term loan, a 149.4 million tax equity bridge, a 174.8 million tax credit bridge and a 39.5 million letter of credit. CIBC is lead, with Credit Agricole CIB, Intesa Sanpaolo and National Bank of Canada. The project is 250 MW / 1,000 MWh in Daly City, with MCE as offtaker.
- Capital, Arevon Nighthawk debt, USD 482 million, 2026-03-11: right.
- Capital, Arevon Nighthawk preferred equity, USD 169 million, Goldman Sachs Alternatives: right.
- Capital, Arevon Nighthawk tax credit transfer, USD 268 million, purchaser unnamed: right. The three Nighthawk components sum to 919, against the headline 920 (https://arevonenergy.com/news/releases/arevon-closes-920-million-in-financing-for-its-1200-megawatt-hour-nighthawk-energy-storage-project-in-california/).

## What a principal would still want

- The price signal: how often CAISO's midday prices go negative, or what solar captures, month by month. This is what tells a reader who can earn from the surplus. CAISO prices may be shown.
- A chart of where the surplus goes: CAISO's monthly exports through the WEIM and EDAM, set against monthly curtailment. Without it the title promises half a report.
- The investable layer: who is paid to take the surplus (thermal storage, flexible and data-center load, managed charging, co-located compute such as Rune's USD 40 million Series A of September 2026, whose location I did not check), with each company's latest round.

## What is strong (keep it through the mend)

- The numbers. Every figure in the trends, the risks and the Evidence lines that I recomputed matches its source. That includes Table 5 of S101: 197,404 MWh in Q2 2026, 55,204 MWh in Q3 2026 against 33,227 MWh a year earlier, and 3,028,837 MWh in total. The change of source between the 2025 and 2026 data is disclosed rather than hidden.
- The original analysis. Risk 1 measures the share of CAISO's real-time exports that go to areas leaving for Markets+ (53.7% in Q2 and 47.5% in Q3). The EDAM evidence shows the direction of flow turning from net export in May and June to net import from July to September. A principal would not find either elsewhere.
- The sourcing and tone. The sources are primary (CAISO, SEC, govinfo, CPUC, SPP, CEC and company newsrooms), there is no mill and no pitchbook, and the text stays neutral throughout.
