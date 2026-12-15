# Verdict A on curt_try4 (Curtailed wind and solar power and where the surplus goes, California)

NOT YET. Score 5 out of 10 for "I would forward this to a partner".

How this was checked: the whole report was read first. The session's web search budget ran out after four searches, so the rest was checked by opening pages directly (about 35 fetches): SEC EDGAR filings, the companies' own releases, CAISO and SPP releases, the two Western Energy Markets quarterly benefits reports, the FERC order, the CPUC decision, CAISO's monthly curtailment chart file, the CEC release and the trade press the report cites. Rows I could not open a page for are marked "could not verify". No ERW file was read and the tool was not run.

## 1. The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass, narrowly | Curtailment and the share curtailed are defined exactly. But the scope covers five different areas (curtailment, Western market transfers, storage projects, flexible demand, market governance and transmission), so it describes a problem more than a market an investor can enter |
| 2. Trends: real number, real series, source | Pass on the letter, weak | Every figure equals the listed values, the series are CAISO's own counts and bear on the niche, and there is no projection. But there are only two trends, both from one table, and none covers the "where the surplus goes" half of the title. Trend 2's headline rests on one month and on a denominator that changed source in January 2026 |
| 3. Companies and rounds right | Fail | Black Hills Corp. (NYSE: BKH) no longer exists under that name: since 16 November 2026 it is Bright Horizon Energy Corp. The status of Arevon, MN8 Energy and BHE Montana is "Not stated", and MN8's acquisition of Greenbacker, closed 1 December 2026, is missing |
| 4. Last twelve months | Pass, with gaps | Every dated event I checked is real and dated right. Missing: the permitting and transmission law signed 3 December 2026 (in Policy only, and called a bill), the July 2026 construction deadline for wind and solar tax credits, the approval of CAISO's transmission plan, the 2026 Markets+ commitments and the SPP and CAISO seams report |
| 5. Open questions | Pass | All three are specific to this market and each names the missing number |
| 6. Neutral | Pass | It states and compares and never recommends. The Markets+ risk is conditional ("if they leave") |
| 7. None of the prohibited items | Fail, minor | No projection, market-report mill, pitchbook, storage title or held-grid figure. Filler is present: "Stage: not clear from the sources." and "Three acts bear on how California's surplus can leave the state: a state law on who governs the Western markets, a federal order that funds that governance, and a federal bill on permitting and planning interstate lines." |

## 2. Faults, most serious first

1. The Black Hills Corp. row is wrong today.
   - Report: "Black Hills Corp. \ NYSE: BKH \ Public \ Utility company ... As of 2026-05-06".
   - True: the all-stock merger with NorthWestern Energy closed on 16 November 2026. On EDGAR, CIK 1130464 is now "Bright Horizon Energy Corp", with the former name "Black Hills Corp /SD/" used for filings through 2026-11-16. Its 8-K of 16 November 2026 reports Items 2.01, 3.03 and 5.03. The completion announcement, as reported, gives NYSE: HZN. Pages: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001130464&type=8-K and https://www.wowt.com/2026/11/16/black-hills-northwestern-energy-complete-merger-bright-horizon-energy/.
   - The "As of" date shows the status was read from the May WEIM release and never checked again on the run date.
   - At fault: checks. The status and ticker of a public company should be read again on the run date. Search should also have found the merger.
   - Serious: blocks showing. A reviewer who looks up BKH finds no such listing.

2. The trends cover half the title, and they are the same series twice.
   - Trend 1 is the curtailed volume and trend 2 is the curtailed share, both from iso_curtailment_monthly. The report's own Timing section holds the material for a trend on where the surplus goes, and none was made: WEIM avoided curtailment by quarter (197,404 MWh in the second quarter of 2026 and 55,204 MWh in the third, both read and confirmed in the Western Energy Markets reports) and EDAM flows in and out.
   - A principal sees a chart of the problem and no chart of the outlets.
   - At fault: search and writer (which trends are chosen).
   - Serious: should be mended. With the fault above, it keeps the score below 7.

3. Trend 2's headline leans on one month and a source break.
   - Report: "CAISO's October curtailed share of wind and solar fell year on year".
   - It compares October 2026 (2.73 percent) with October 2025 (4.02 percent) after the highest spring on record (15.8 percent in April 2026). The Fact itself says that from January 2026 the denominator comes from a source that reads 11 to 20 percent higher for solar, which alone pushes the 2026 share down.
   - The direction is real: CAISO's own monthly chart file shows October wind and solar curtailment at 182,465 MWh in 2026 against 256,407 MWh in 2025 (https://www.caiso.com/content/charts/curtailments-monthly.csv). But January to October taken together shows the opposite headline.
   - At fault: writer (choosing the headline) and checks (a title that crosses a source break should say so, or use a series on one basis).
   - Serious: should be mended.

4. Trend 1's account of its own source may be wrong for June to December 2025, and a cleaner series exists.
   - Report: "the 2025 months come from CAISO's production and curtailment files".
   - CAISO's Managing Oversupply page says: "As of 6/1/2025 the ISO is no longer publishing the Production and curtailments data". So June to December 2025 cannot come from those files as stated.
   - The figures themselves hold. CAISO's monthly chart file gives 3,735,910 MWh of wind and solar curtailed from January to November 2025, consistent with the report's 3,458,398 MWh for solar alone. It gives April 2026 at 1,460,005 MWh against 738,184 MWh in April 2025, so the 2026 surge is real.
   - That chart file runs across both years from one CAISO series and would remove the caveat on mixed sources.
   - At fault: checks (the provenance sentence) and search (a better series was there).
   - Serious: should be mended.

5. Three company statuses are "Not stated", and MN8's year is missing.
   - MN8 Energy: on 1 December 2026, MN8 Energy Holdings LLC closed its acquisition of Greenbacker Renewable Energy Company, "valued at up to approximately $375 million", in cash and equity (8-K filed 2026-12-01, Exhibit 99.1: https://www.sec.gov/Archives/edgar/data/2136853/000213685326000005/exhibit991.htm). The 8-K lists no exchange-traded security. So the true status is privately held, not listed, and now filing reports with the SEC. MN8's earlier IPO filing (MN8 Energy, Inc., S-1 of 2022 to 2023) never completed.
   - Arevon Energy: no SEC registrant, no listing, and its own pages name no owner. Privately held as far as could be found; I could not verify the owner.
   - BHE Montana: not in BHE's 2025 Exhibit 21, which omits some subsidiaries. Its parent could not be verified, though the name points to Berkshire Hathaway Energy.
   - At fault: search (MN8's filings are on EDGAR) and checks ("Not stated" should not pass for a status).
   - Serious: should be mended.

6. The permitting law is called a bill and left out of the year.
   - Report (Policy): "2026-12-03 United States Congress: H.R. 2347, Bipartisan American Affordability and Jobs Act of 2026, enrolled bill".
   - True: the President signed it into law on Thursday 3 December 2026 (https://www.whitehouse.gov/briefings-statements/2026/12/congressional-bill-h-r-2347-signed-into-law/). It rewrites Federal Power Act section 216 so that FERC "shall" permit qualifying interstate lines once state-action triggers are met. It adds regional and interregional planning in a new section 225 and bars charging customers who receive no benefit (https://www.ashurstperkinscoie.com/en/insights/baaja-unlocks-ferc-certificate-authority-for-interstate-transmission/).
   - It is the year's largest federal change for lines that carry California's surplus out of the state, and it is absent from "The last twelve months". The "why" ("FERC may permit") also understates a mandatory duty.
   - At fault: writer. Search found the law, but its status and its place in the year were not carried through.
   - Serious: should be mended.

7. Events a principal would expect are missing from "The last twelve months".
   - 4 July 2026: the deadline under the July 2025 federal tax law for wind and solar projects to begin construction and keep the federal credits. This bears directly on how much new solar, and so how much future curtailment, California adds. This is from my own knowledge; the search budget did not allow a fresh source.
   - 19 May 2026: the CAISO Board approved the 2025-2026 transmission plan, 38 projects at an estimated USD 6.7 billion, more than half driven by forecast load growth (https://www.caiso.com/about/news/news-releases/iso-board-of-governors-approves-2025-2026-transmission-plan). The report uses this plan in an open question but never dates it.
   - 27 February 2026: Grant County PUD and Tacoma Power committed to Markets+ from 1 October 2028 (https://www.spp.org/news-list/more-pacific-northwest-entities-commit-to-join-marketsplus/).
   - 1 October 2026: SPP and CAISO filed a joint report to FERC on Western market seams (listed at https://www.spp.org/newsroom/press-releases/).
   - 16 November 2026: the Black Hills and NorthWestern merger (fault 1).
   - 1 December 2026: MN8 and Greenbacker (fault 5).
   - At fault: search.
   - Serious: should be mended.

8. The Markets+ risk says a known thing is unknown.
   - Report: "Not known: Which of these entities will leave the WEIM for Markets+, and from what date".
   - SPP's 27 February 2026 release refers to Arizona Public Service and others planning to launch Markets+ in October 2027. Bonneville Power Administration decided in 2025 to join Markets+ (my own knowledge; not reopened today). The unknown is narrower than stated, and the risk would be sharper with the known dates attached.
   - The figures in the row hold. The listed funders match SPP's Phase Two list (https://www.spp.org/marketsplus). Reading the third-quarter appendix with a second parser, Salt River Project sums to 312,016 MWh (86,543 + 52,780 + 172,693) and Tucson Electric Power to 17 MWh, as the report says.
   - At fault: search.
   - Serious: should be mended.

9. The Capital table mixes kinds of money.
   - Report: "Regional Organization for Western Energy \ Loan guarantee for start-up debt ... up to USD 8.5 million".
   - The facts are right. The FERC order of 10 August 2026 confirms the April 2026 Board authorization, the cap of USD 8.5 million, and about USD 1 million collected or pledged lasting "into the third quarter of 2026".
   - But a guarantee for a nonprofit governance body's start-up loan is not a capital round. It sits beside venture rounds and project finance. The table also has no venture round dated in the twelve months: WeaveGrid's newest is September 2025 and Leap's newest is a 2023 Form D. A principal reads that as "no venture money in this niche this year" without the report ever saying so.
   - At fault: writer (classification) and search (venture rounds).
   - Serious: should be mended.

10. The same facts are repeated.
    - The ROWE loan appears four times: Capital, Policy, Risks and the twelve months.
    - Nighthawk's financing appears in the Capital prose, three Capital rows, the Companies row and the twelve months.
    - The EDAM launch on 1 May appears in Terms, Companies, Timing and the twelve months.
    - A partner skims and finds a third of the text is echoes.
    - At fault: writer.
    - Serious: should be mended.

11. An overclaim in the Companies lead.
    - Report: "Two buyers, Pacific Gas and Electric Company and Clean Power Alliance, signed the year's long contracts for new solar paired with storage in California".
    - The sources show two contracts. They do not show that these were the year's only ones. Both contracts were confirmed: Rexford 2 on 14 July 2026, 200 MW solar and 200 MW / 800 MWh storage, 20 years; Buttonbush 1A and 1B on 17 November 2026, 800 MW solar and 3,200 MWh storage, 20 years, subject to CPUC approval, operating in 2029.
    - At fault: writer.
    - Serious: should be mended.

12. The Policy section pads.
    - Of three "acts", one is a FERC order that sets up repayment of a USD 8.5 million loan.
    - Meanwhile the CPUC's procurement order sits only in the timeline, without its size: Decision 26-02-057, adopted 26 February 2026 and issued 5 March. It requires 2,000 MW NQC by 2030, another 2,000 MW by 2031 and another 2,000 MW by 2032, at least one quarter from clean firm or long-duration storage (decision summary, read in the PDF). That order shapes what absorbs the surplus.
    - The report also dates the order by its issuance, not its adoption.
    - At fault: writer (choice of acts) and checks (the size of a cited order).
    - Serious: should be mended.

13. Machine phrasing a partner would wince at.
    - "Stage: not clear from the sources." is a non-answer, followed by a paragraph that does describe the stage.
    - "the highest month the values hold" appears twice.
    - Trend 1's Fact is a chain of nine figures in two sentences, with "the lowest November since 2017" hanging ambiguously after two Novembers.
    - The Policy lead restates the three rows beneath it.
    - At fault: writer.
    - Serious: minor.

14. Weak or self-referring sources.
    - S101 is the tool's own methods note on GitHub, cited for the definition and for two scope lines. It is not an independent source, and it shows an internal repository to the reader.
    - S122 ("Ormat Technologies Inc. - News & Events - Analyst Day") holds Analyst Day videos from 2017 to 2024. It does not support the Shirk battery date it is cited for.
    - S118 is WeaveGrid's home page, cited for an investment. WeaveGrid's 12 November 2026 release does confirm "Hyundai Motor Group's strategic investment in WeaveGrid in January 2025".
    - At fault: checks (a citation should support its line).
    - Serious: minor.

15. A ratio with two bases.
    - Report: "WEIM transfers avoided about 197,400 MWh of curtailment ... about 6 percent of the 3,273,541 MWh of solar output CAISO curtailed".
    - The numerator is avoided renewable curtailment of every kind, as the Western Energy Markets report defines it. The denominator is solar only.
    - At fault: checks.
    - Serious: minor.

16. Prices are ruled out of scope.
    - Report: "Wholesale price levels: a price is a separate measure from curtailed volumes".
    - CAISO prices may be shown. Negative and near-zero prices in curtailed hours are what flexible demand, exports and storage earn from, so leaving them out removes the part of the niche a venture investor can underwrite.
    - At fault: search (scoping).
    - Serious: should be mended.

17. The report tilts towards storage.
    - Four of thirteen company rows (Arevon, MN8, Ormat, Avantus) and the whole Capital lead are battery or solar-plus-storage projects, as is one twelve-month line (the CEC's 21,112 MW).
    - No title or trend breaks the storage rule, but a reader could take this for a battery report under a curtailment title.
    - At fault: search.
    - Serious: minor; watch it in the mend.

18. A minor dating lapse.
    - Report: "2026-04: A federal judge ruled ...".
    - The ruling was on 21 April 2026, by Judge Denise Casper in the District of Massachusetts (https://www.utilitydive.com/news/court-trump-wind-solar-permitting/818152/).
    - It also bears on federal-land permitting nationally rather than on where California's surplus goes.
    - At fault: writer.
    - Serious: minor.

## 3. Company and capital rows

Companies:
- Arevon Energy: role right. Nighthawk is 300 MW / 1,200 MWh in Poway, operational by 12 August 2026 under a long-term agreement with PG&E (Arevon release). Status "Not stated" is incomplete: privately held as far as could be found, owner could not be verified.
- Avantus: right. It is private, "Backed by strategic investment from KKR and EIG" (pv magazine 14 July 2026, Yahoo Finance repost of the 17 November 2026 release), and both PPAs are as stated.
- MN8 Energy: role right. Pome is 100 MW / 400 MWh in Poway, in commercial operation in May 2026 under a 10-year toll with Sonoma Clean Power (ess-news, 20 May 2026). Status wrong by omission: unlisted, SEC-reporting, and the Greenbacker acquisition closed on 1 December 2026.
- Ormat Technologies: status right (NYSE: ORA). The Shirk battery's date could not be verified: the energy-storage.news page refused the fetch and S122 does not carry it.
- Pacific Gas and Electric Company: right. It is a subsidiary of PG&E Corporation.
- Clean Power Alliance: right. It is a Joint Powers Authority, a public not-for-profit electricity provider.
- PacifiCorp: right. It is a BHE subsidiary (BHE Exhibit 21) and launched EDAM on 1 May 2026 (CAISO release).
- Portland General Electric: right. It is NYSE: POR, with no merger reported in its 2026 8-Ks, and in EDAM per CAISO's release of 1 October 2026.
- NV Energy: right. It is a BHE subsidiary and became the ninth provider to commit to EDAM, from 2028 (CAISO, 17 September 2026).
- BHE Montana: role right. It committed to EDAM for 2028 (CAISO, 10 August 2026). Status could not be verified.
- Black Hills Corp.: wrong. It has been Bright Horizon Energy Corp since 16 November 2026, after the NorthWestern merger. The WEIM entry of its two subsidiaries on 6 May 2026 is right (CAISO release).
- WeaveGrid: right. It is private, and its latest round, a strategic investment by LG Technology Ventures on 18 September 2025 with no amount given, is confirmed by WeaveGrid's release. No 2026 round is on its news page.
- Leap: right as far as the filing goes. Leapfrog Power, Inc. filed a Form D/A on 24 November 2023: first sale 28 June 2023, USD 16,312,814 sold, 11 investors. No later Form D and no funding item on its news page. The round's name and lead could not be verified.

Capital:
- ROWE loan guarantee, up to USD 8.5 million: facts right (FERC order of 10 August 2026 and the April 2026 Board decision), but it is not a capital round.
- Arevon Nighthawk debt, USD 482 million, CIBC as left lead arranger with ING Capital, NORD/LB, Santander and Zions: right (Arevon release of 11 March 2026 and coverage).
- Arevon Nighthawk preferred equity, USD 169 million, Goldman Sachs Alternatives: right.
- Arevon Nighthawk tax credit transfer, USD 268 million, undisclosed corporate buyer: right.
- WeaveGrid, 18 September 2025, LG Technology Ventures: right.
- WeaveGrid, 29 January 2025, Hyundai Motor and Kia: right (WeaveGrid's news list and its 12 November 2026 release).
- WeaveGrid, 10 December 2024, USD 28 million led by Woven Capital, with Activate, Collab Fund, Emerson Collective and Salesforce Ventures, debt from HSBC Innovation Banking: right.

## 4. What a principal would still want

- The money in the surplus: how many hours CAISO prices sat at or below zero in 2026 against 2025, and how deep. That is what flexible demand, exports and storage earn from, and CAISO figures may be shown.
- A split of where the surplus went, sink by sink, in 2026: curtailed, exported through the WEIM and EDAM, absorbed by battery charging (as a figure, not a storage trend) and shifted by flexible demand.
- The venture-stage companies building on the surplus (managed charging, virtual power plants, flexible industrial or data-centre load), with their 2026 rounds. Today only WeaveGrid and Leap appear, and neither has a round in the twelve months.

## 5. What is strong (keep it through the mend)

- Every figure traces and every sum checks. Examples: the January to November total of 5,137,255 MWh; the share changes; WEIM avoided curtailment of 197,404 and 55,204 MWh; EDAM benefits of USD 11.38 million and 21.40 million; and the net EDAM flows. The source break is disclosed in the Fact rather than hidden.
- The Markets+ export risk is original and quantified: 47.5 percent of CAISO's 15-minute WEIM exports in July to September 2026 and 53.7 percent in April to June went to Markets+ funders. This is the line a principal would forward.
- Non-obvious, sourced market facts, stated neutrally. One example: EDAM carried 210,369 MWh net out of CAISO in May and June but brought 263,113 MWh net in during July to September.
