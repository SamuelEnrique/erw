# Verdict A: "Projects that leave the interconnection queue" (run c930-queue-try3)

**NOT YET. Score 5 of 10** for "I would forward this to a partner".

How this was checked: web search worked for only three queries. The session's shared search budget ran out, and later queries were refused. All other checks were made by reading the primary pages directly: the APPA article, the Berkeley Lab publication page, the Nira and GridUnity releases, the CMU page on Pearl Street, the GridUnity, Y Combinator, X (Tapestry) and PowerWorld pages, the CAISO Cluster 16 notice and Cluster 15 intake summary, both FERC orders the report cites (Oklo v. PJM and CAISO IPE 5), the DC Circuit opinion, FERC's 2025 State of the Markets, the Latitude Media article and the DOE award list it links. Some pages could not be read: DatacenterDynamics and BusinessWire returned 403, and ercot.com did not resolve. Anything I could not verify is marked as such.

## The seven bar lines

| # | Bar line | Pass / fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | The definition is precise and tied to Berkeley Lab's measure, and the in and out of scope lines give reasons. But the niche is a phenomenon, not a market, and the investable part (study software) gets no trend and no size. |
| 2 | Every trend: real number, real series, source | Fail | All Fact figures equal the listed values, and none is a projection. But Trend 1's series measures only withdrawals that carry a date. By the report's own text, Berkeley Lab counts more than 750 GW withdrawn in 2025, against the chart's 429 GW. |
| 3 | Companies right, true status, latest round | Fail (mendable) | No row is plainly false, and no listed company is given a venture round. But two of ten rows give the status as "Not stated", Nira's role line describes its 2022 product, GridUnity's "latest round" is a 2024 grant, and Tapestry is not a subsidiary but a project inside X. |
| 4 | Last twelve months stated | Pass, weakly | All six events are real and correctly dated. The PJM line, though, records a procedural detail instead of what happened, and FERC's 2026 approval of PJM's Expedited Interconnection Track is missing, even though the Oklo order the report cites mentions it. |
| 5 | Open questions named | Pass | The four questions are specific to this market: cluster-era completion rates, who pays for upgrades stranded by withdrawals, the shift in technology mix, and whether software shortens time to operation. |
| 6 | Neutral | Pass | It never recommends anything, and the vendors' claims are attributed (Pearl Street's "up to 200 times"). |
| 7 | None of the forbidden items | Fail (minor) | There is no projection drawn as data, no market-report mill, no pitchbook.com, no storage trend and no figure for a held grid. There is one filler line, "Stage: deploying at scale.", and one machine phrase. |

## Faults, most serious first

**1. Two figures for one quantity in the lead trend.**
- **Words:** "came to 429,419 MW in 2025 ... Berkeley Lab's own count for 2025, as the American Public Power Association reported it on 1 July 2026, is more than 750 GW of requests withdrawn, larger than this dated sum".
- **What is wrong:** The report's niche is withdrawals, and its first chart shows a series that its own Fact says captures less than 60% of the publisher's figure for the latest year. A partner will stop here and ask which number is real. The report's own source S109, FERC's 2025 State of the Markets, page 21, gives a third figure: "More than 160 GW of capacity withdrew from the interconnection queue in 2025". That one looks like the net fall in the active queue mislabelled as withdrawals. Three numbers for one thing, in a report about that thing.
- **What is true:** APPA, 1 July 2026 (publicpower.org/node/30574), quotes Berkeley Lab: ">750 GW of requests withdrawn in 2025". That figure fits the queue arithmetic: about 2,290 GW active at the end of 2024, plus about 550 GW entering, less 2,061 GW active at the end of 2025, leaves roughly 780 GW that left the active queue. So the ERW table's dated sum is the figure in error, because undated withdrawals are dropped.
- **Part at fault:** Checks, which should refuse a trend whose Fact cites the publisher's figure for the same quantity in the same year when it differs by more than a set margin. Also the data and writer: draw Berkeley Lab's own withdrawal count, or present this series as a different measure.
- **Seriousness:** Blocks showing.

**2. A figure that does not match its cited source.**
- **Words:** "Berkeley Lab counts 549 GW with a draft or executed interconnection agreement" (Risks, cited to S101 and S102).
- **What is true:** S102 (APPA) says "More than a quarter (536 GW) of the active capacity ... already has a draft of executed IA". S101's landing page gives no such figure. I could not open the full report, so 549 GW may exist there, but it matches neither cited text I could read.
- **Part at fault:** Checks, since each figure should be found in the source it cites.
- **Seriousness:** Should be mended. Under the ERW's own rule that every number traces to its source, this may block.

**3. Nira's role line describes its 2022 product.**
- **Words:** "Map software that shows renewable energy developers the available capacity at each grid interconnection point; a Y Combinator Winter 2022 company, active, not acquired or public".
- **What is wrong:** This is the Y Combinator blurb (ycombinator.com/companies/nira-energy). The report's own S114, Nira's release of 29 May 2025, describes Nira as transmission automation software for ISOs, utilities and developers. It says Nira is building tools for interconnection analysis, long-range reliability studies and scenario modeling, has been profitable since its founding in 2021, and is used by more than 100 developers. "active, not acquired or public" is machine-made filler.
- **Part at fault:** Writer, for preferring the older page over the company's own newer release. Search, for taking the YC page as the role source.
- **Seriousness:** Should be mended.

**4. Two companies with no status, and a grant in the "Latest round" column.**
- **Words:** GridUnity "Not stated" with "Latest round: Federal award, USD 49.5 million, October 2024"; PowerWorld "Not stated".
- **What is true:** Neither company's own page names an owner (gridunity.com, its about page, and powerworld.com). PowerWorld names Mark Laufenberg as President and Co-Founder. The DOE list places GridUnity's DIGITAL award in Massachusetts, and GridUnity's release carries a Boston dateline. I found no listing for either, so both are very likely privately held, but I could not verify their owners or backers. A principal would want GridUnity's venture history. GridUnity is the best-known vendor in this niche and its customer logos include SPP, MISO, PG&E, Southern Company and Xcel, yet the report treats it as a grant recipient of unknown ownership.
- **Part at fault:** Search, which did not look for ownership or funding pages. Writer, for putting a grant in a round column.
- **Seriousness:** Should be mended.

**5. The capital section is thin, and one row undersells its deal.**
- **Words:** "Strategic partnership with an investment firm; two Energize Capital partners joined Nira's board".
- **What is wrong:** Only one of the four rows falls in the last twelve months (Piq's USD 5 million seed). The Nira row reads as a commercial tie-up. Search results show it was an equity growth investment: FMI's page is headed "FMI advises Nira Energy in strategic growth investment from Energize Capital", and Energize's June 2025 release, as summarised in the results, says it deployed Ventures III capital into Nira. The capital lead sentence, "The largest public money is ...", is stilted and says little.
- **Part at fault:** Search, for the investor's side of the Nira deal and other 2026 rounds. Writer, for the row label.
- **Seriousness:** Should be mended.

**6. The PJM event is told by its procedure, not its substance, and a 2026 event is missing.**
- **Words:** "2026-08-03: PJM Interconnection sent withdrawal notices on the same day to every developer whose application it removed from Cycle 01".
- **What is wrong:** The line is accurate. The Oklo order (196 FERC 61,231, paragraph 35) records PJM saying "it issued withdrawal notices for all project developers at the same time on August 3, 2026". But that the notices went out on one day is the least useful fact. What matters is that PJM's first reformed cycle removed applications that failed its data and model checks, and that FERC upheld the removal when Oklo challenged it. Oklo's project was 750 MW of nuclear, fuel cell and gas, cited in the Policy line. Also missing: FERC's 2026 approval of PJM's Expedited Interconnection Track (195 FERC 61,197 (2026), "open until December 31, 2027", Oklo order paragraph 47 and footnote 104). That is a new fast lane beside the cluster queue, which a principal would expect in a report about who stays in queues.
- **Part at fault:** Writer, for event selection and phrasing. Search, which read the order but did not take the EIT from it.
- **Seriousness:** Should be mended.

**7. A filler line.**
- **Words:** "Stage: deploying at scale."
- **What is wrong:** It does not say what is deploying. The niche as defined is a rate of withdrawal, which has no stage. If it means study software, nothing in the report shows that software is deployed at scale beyond Pearl Street's own "more than 300 GW" claim.
- **Part at fault:** Writer, since the template field is filled when it does not apply. Checks, which should refuse a stage line for a niche defined as a phenomenon.
- **Seriousness:** Minor.

**8. Inconsistent "As of" dates in the companies table.**
- **Words:** GridUnity's latest round is from October 2024 but its "As of" is "2026-12-15". Pearl Street's "As of" is "2026-03-04", the date of an unrelated Enverus purchase (S119).
- **What is wrong:** The column means different things in different rows.
- **Part at fault:** Writer.
- **Seriousness:** Minor.

**9. Tapestry's status.**
- **Words:** "Subsidiary".
- **What is true:** x.company/projects/tapestry lists Tapestry as a "Current Project" of X, "a division of Google LLC", with PJM Interconnection and AES among its US partners. It is a project, not a company, and its listed parent is Alphabet, which the report does not name.
- **Part at fault:** Writer.
- **Seriousness:** Minor.

**10. Trend 3 uses a weak measure.**
- **Words:** "Berkeley Lab's sample counts 294 projects ... 41 fewer than the 335 of 2024, its highest year".
- **What is wrong:** A count of projects in a durations sample can move with the sample's coverage, not with completions. The stronger measure is already in the report, under Timing: 13% of 2000 to 2020 capacity reached operation, 75% withdrew, 10% is still active. All three figures are confirmed on Berkeley Lab's page.
- **Part at fault:** Search, in choosing the series.
- **Seriousness:** Minor.

**11. Repetition.**
- **What is wrong:** The GridUnity award appears three times (Capital, Companies, Timing). SUGAR appears three times (Companies, Evidence, Open questions). Order 2023's mechanics appear three times (Terms, Policy, Risks).
- **Part at fault:** Writer.
- **Seriousness:** Minor.

**12. Second-hand sources where the primary one exists.**
- **Words:** S116, IT Brief, 23 July 2026.
- **What is wrong:** S116 is a syndicated reprint. Piq's own GlobeNewswire release is dated 8 July 2026; the month is still right. S123, a dividend release, is used only to show that GE Vernova is listed. Neither is untrustworthy, but a careful investor would rather see the company's release.
- **Part at fault:** Search.
- **Seriousness:** Minor.

**13. Possible missing companies (from my own knowledge; not verified today, search budget spent).**
- **What may be missing:** PowerGEM, whose TARA software is widely used for interconnection studies in the eastern RTOs, and Paces, venture-backed interconnection and siting software for developers.
- **Seriousness:** A weakness, not a failure: the niche can be understood without them.

## Company and capital rows

**Companies**
- Nira Energy, Private: right on status. The role line is wrong (out of date): S114 describes transmission automation software, not a developer map tool. The latest round (Energize Capital, 29 May 2025, undisclosed) is right.
- Piq Energy, Private, seed USD 5 million, July 2026, led by Active Impact Investments: right. The investor list matches Pulse 2 and IT Brief; the release is dated 8 July 2026.
- GridUnity, "Not stated": could not verify ownership. The DOE award (USD 49.5 million, 18 October 2024, GRIP round 2, equal cost share, USD 99 million total) is right, and the award is on the DOE RETAIN/MODIFY list (PRP_Status_Final.pdf, "Gridunity (Digital Integration for Grid Interconnection Tools, Analysis, and Logic (DIGITAL))").
- Tapestry, "Subsidiary" of X: right in substance, inexact in label. It is a current X project; PJM and AES are named US partners.
- Pearl Street Technologies, Enverus subsidiary since March 2025: right. CMU, 14 March 2025, terms undisclosed; Enverus is "a Blackstone Company" (S119).
- Siemens AG, Frankfurt: SIE, Public, PSS/E: right (known listing; PSS/E is Siemens' product).
- GE Vernova, NYSE: GEV, Public, PSLF: right.
- PowerWorld Corporation, "Not stated": could not verify ownership. Champaign, Illinois and the Simulator product are right; the co-founder, Mark Laufenberg, is President.
- CAISO, nonprofit public benefit corporation: right.
- ERCOT, membership-based 501(c)(4) nonprofit overseen by the PUCT: right (from knowledge; ercot.com could not be reached today).

**Capital**
- 2026-07, Piq Energy seed, USD 5 million, Active Impact lead: right.
- 2025-05-29, Nira Energy and Energize Capital, undisclosed: right on date and amount. The label understates the deal, which was a growth investment.
- 2025-03-14, Pearl Street acquired by Enverus, undisclosed: right.
- 2024-10-18, GridUnity DOE GRIP award, USD 49.5 million with equal cost share: right.

**Other figures and events checked**
- Right: CAISO Cluster 15 (541 requests for 347 GW in the 2023 window, then 145 requests for 68 GW proceeding to studies; CAISO summary of 12 June 2025).
- Right: the DC Circuit ruling (decided 31 July 2026, "the petitions for review are denied"; late fees of USD 1,000 to 2,500 per business day).
- Right: CAISO Cluster 16 window (notice of 4 September 2026: "the window opens on Oct. 1, 2026").
- Right: the IPE 5 order (4 August 2026, accepted in part; the removal of the reimbursement article was rejected without prejudice).
- Right: 69 compliance orders and 35 final orders in 2025 (FERC State of the Markets, page 22).
- Right: the Queued Up 2026 Edition figures, published 05/2026 (a 10% fall in the active queue; gas up 86% to 253 GW; solar down 19% to 773 GW; wind down 19% to 220 GW; median request to operation over 5 years; 13%, 75% and 10%).
- Right: the Latitude Media article on DOE's retained-award list (15 April 2026).
- Could not verify: the ERCOT Inactive and five-year cancellation rules.

## What a principal would still want (three lines)

- Size and shape of the interconnection-software market: who buys (ISOs, utilities, developers), at what contract size, and how many transmission providers now run automated studies. As written, the report measures the problem and never measures the market for its solutions.
- One line on large-load interconnection. It is scoped out with reason, but it is the 2026 story in queues, and two of the named vendors already sell into it: GridUnity's "GridInterConnect for Large Load" and Nira's data center developer customers.
- The expedited lanes beside the cluster queues (PJM's EIT, MISO's and SPP's 2025 expedited studies) and what they mean for which projects stay and which leave.

## What is strong (keep it through the mend)

- The legal and regulatory spine is accurate and current. I read every one of these: the DC Circuit ruling, the IPE 5 order with its rejected reimbursement deletion, the Oklo order, and the One Big Beautiful Bill Act's 4 July 2026 construction deadline as a withdrawal risk.
- The open questions are the real ones, specific and sourced, especially the stranded network-upgrade cost and whether cluster-era requests complete more often.
- Every figure in the three Facts equals its listed values; the percentages compute correctly (27%, 616%, 2%, 45%, 36% below, 41 fewer, 67 more). No projection, mill, storage trend or held-grid figure appears.
