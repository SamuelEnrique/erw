# Verdict B: "Projects that leave the interconnection queue" (run c930-queue-try3)

NOT YET. Score 5 of 10 for "I would forward this to a partner".

How this was checked, read first: the web search tool stopped after three searches (the session's shared search budget was used up). I therefore checked the report mainly by opening its own cited pages directly: the APPA article, the Berkeley Lab publication page, the DC Circuit opinion, both FERC orders, the CAISO Cluster 16 notice and Cluster 15 summary, the DOE award list, the FERC State of the Markets report, the Tapestry page, the CMU page on Pearl Street, Nira's release, and IT Brief and Pulse 2 on Piq. I could not open the Berkeley Lab slide deck (it is over 10 MB and sits behind a Cloudflare check). Siemens, GE Vernova and PowerWorld are judged from what I already know and are marked that way. Any company I name as missing is unverified.

## The seven bar lines

| # | Bar line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass, narrowly | The definition, scope lines and terms are exact. But the niche is a phenomenon (withdrawals), while the companies and capital belong to a market the definition does not name: study software. |
| 2 | Every trend has a real number, chart and source | Fail | Trend 1 charts 429 GW withdrawn in 2025 and then says that Berkeley Lab's own count is more than 750 GW. Trend 3 charts the size of a sample, not completions. |
| 3 | Companies right, true status, latest round | Fail, narrowly | Every status and round the report gives is right. Two rows, GridUnity and PowerWorld, say "Not stated" for companies that are privately held. No listed company is given a venture round. |
| 4 | What changed in the last twelve months | Pass | All six events are real and correctly dated. The PJM line reports a procedural detail rather than what happened. Some expected events are missing. |
| 5 | Open questions named | Pass | All four belong to this market, notably who pays for upgrades built for a project that never runs, and whether requests filed under cluster rules finish more often. |
| 6 | Neutral | Pass | No winner is picked. The vendor's speed claim is attributed to the vendor and set against Berkeley Lab's caveat. |
| 7 | None of the banned items | Pass | No projection drawn as data, no market-report mill, no pitchbook, no storage trend, and no figure from a held grid. The one near-filler line ("Stage: deploying at scale.") is listed below. |

## Faults, most serious first

1. **The lead trend gives two figures for one thing, and the chart shows the smaller one.**
   - Exact words: "came to 429,419 MW in 2025 ... Berkeley Lab's own count for 2025, as the American Public Power Association reported it on 1 July 2026, is more than 750 GW of requests withdrawn, larger than this dated sum".
   - What is wrong: the chart for the quantity the niche is named after leaves out more than 320 GW, over 40% of the publisher's own count for 2025, because withdrawn requests with no withdrawal date are dropped.
   - The report's own figures do not add up with the chart's number. 550 GW entered in 2025 (trend 2), yet the active queue fell 10% to 2,061 GW. That fall needs withdrawals near the publisher's 750 GW, not 429 GW.
   - A partner reads the first chart and then learns that the ERW's number is far below the publisher's. That costs trust in every later chart. The "27% more than 2024" rise may also be an artefact of which records carry dates.
   - What is true: APPA, 1 July 2026: "These reforms, alongside market conditions, may have played a role in the >750 GW of requests withdrawn in 2025, LBNL said" (https://www.publicpower.org/node/30574).
   - Part at fault: checks. A series whose latest value is more than 40% below the publisher's own figure should be refused, or the trend recast as a share or a dated subset with the gap shown. Search or data: the table drops undated withdrawals.
   - Severity: blocks showing.

2. **A risk figure does not match the source it cites.**
   - Exact words: "Berkeley Lab counts 549 GW with a draft or executed interconnection agreement that had not reached commercial operation at the end of 2025".
   - What is true: S102 says "More than a quarter (536 GW) of the active capacity in U.S. interconnection queues already has a draft or executed IA".
   - I could not open the S101 slide deck to see whether 549 GW appears there. As written, the row cites two sources and one of them gives a different number.
   - Part at fault: checks (match each figure to the text of every source it cites).
   - Severity: should be mended.

3. **Trend 3 measures the size of a sample, not completions.**
   - Exact words: "Berkeley Lab's sample counts 294 projects (power plants, not loads) that began operating in 2025, 41 fewer than the 335 of 2024, its highest year".
   - What is wrong: the series is the count of projects in Berkeley Lab's duration sample, which covers "regions with data". A fall from 335 to 294 may only reflect which regions report. The title has to hedge with "in Berkeley Lab's sample", which leaves an investor nothing to use.
   - The completions half of the niche needs capacity reaching operation from the queue file, or the completion rate by cohort.
   - Part at fault: search (choice of series) and writer.
   - Severity: should be mended.

4. **The stage label is unsupported.**
   - Exact words: "Stage: deploying at scale." Its evidence includes "ERCOT may cancel a transmission-connected project that has been Inactive for five years."
   - What is wrong: a withdrawal phenomenon has no deployment stage. If the label means study software, one vendor's 300 GW is thin support. The ERCOT cancellation rule is not evidence of any stage. This is the nearest thing to a filler line in the report.
   - Part at fault: writer.
   - Severity: should be mended.

5. **The PJM line in "The last twelve months" reports the wrong thing.**
   - Exact words: "PJM Interconnection sent withdrawal notices on the same day to every developer whose application it removed from Cycle 01".
   - What is true: the order does record this (FERC, Oklo v. PJM, EL26-101, para. 35: PJM "issued withdrawal notices for all project developers at the same time on August 3, 2026"). But the substance is elsewhere.
   - The substance: PJM's first cycle under the reformed rules removed applications at intake. Among them was the project of Oklo (a listed company), and FERC upheld PJM on 24 September 2026. That is the most vivid withdrawal of the year, and it appears only as a Policy line. The timeline gives a mailing detail instead.
   - Part at fault: writer.
   - Severity: should be mended.

6. **Ownership left blank where it can be found.**
   - Exact words: "or of unstated ownership (GridUnity, PowerWorld)" and Status "Not stated" in both rows.
   - What is true: I found no exchange listing and no parent company for either. The only capital any source records for GridUnity is the DOE award. PowerWorld is, to my knowledge, a privately held Illinois company. I could not confirm either with a page in this session.
   - "Unstated ownership" in a partner memo reads as homework not done.
   - Part at fault: search (look for an "about" or company-registry page stating private ownership), then the writer.
   - Severity: should be mended.

7. **The capital section is thin, and a grant fills the GridUnity "Latest round" cell.**
   - Exact words: "The largest private round is Piq Energy's USD 5 million seed round of July 2026".
   - What is wrong: the twelve months show one venture round, a USD 5 million seed. A principal will ask whether that is the whole year in interconnection software or all the search found. I could not test this, having no searches left.
   - Exact words: "Federal award, USD 49.5 million, October 2024" in the GridUnity row's "Latest round" column. A 2024 grant in that column reads as equity at a glance.
   - Part at fault: search (more round queries), writer (label grants apart from rounds).
   - Severity: should be mended.

8. **The company table is padded, and its roles miss the point.**
   - The CAISO and ERCOT rows are grid operators, not investable companies, both with "not applicable".
   - The incumbents' roles are told through file formats in ERCOT's Planning Guide. Exact words: "ERCOT's Planning Guide sets PSS/E format for transmission project study data and base case change files" and "ERCOT's Planning Guide accepts PowerWorld-format change files from transmission owners".
   - What is wrong: the point a partner needs is unsaid. PSS/E and PSLF are the incumbent study engines, and Piq says its product sits "on top of existing engineering software".
   - PowerGEM (TARA), a study tool common in the eastern markets, is absent. Unverified this session.
   - Part at fault: writer (role lines), search (incumbent coverage).
   - Severity: minor.

9. **Trend 2 holds an old CAISO fact and seems to clash with the timeline.**
   - Exact words: "Of the 541 requests for 347 GW first made in the 2023 window of CAISO's Cluster 15, 145 requests for 68 GW proceeded to studies".
   - The figures are right (CAISO summary, 12 June 2025). But it is an 18-month-old fact from one operator inside a US trend about new entries.
   - The timeline quotes Berkeley Lab's "relatively fewer new requests", while trend 2 says entries "edged up" 2%. A reader sees a contradiction the report never resolves.
   - Part at fault: writer.
   - Severity: minor.

10. **Stilted, machine-made wording.**
    - "a withdrawn request with no withdrawal date is counted in no year" appears in both the Fact and the Source line.
    - Nira is described as "a Y Combinator Winter 2022 company, active, not acquired or public". Its role is taken from the 2022 YC page ("Map software that shows renewable energy developers the available capacity"). Nira's own May 2025 release, which the report cites, describes transmission automation software used by more than 100 solar, storage and data center developers.
    - "Wind and solar requests whose construction began after 4 July 2026": a request does not begin construction.
    - Part at fault: writer.
    - Severity: minor.

11. **Missing events a principal would expect.**
    - FERC's action on large-load interconnection, following DOE's October 2025 directive. Loads are out of scope here, but they now compete for the same study capacity, so one line is expected. I could not check what FERC decided in 2026.
    - DOE's rebranding of GRIP as SPARK and its reopening for another round. The report's own source S110 says this, and it bears directly on GridUnity's funding source.
    - Part at fault: search and writer.
    - Severity: minor.

12. **Second-hand sources where first-hand ones exist.**
    - Piq's round is sourced to IT Brief (23 July 2026), which rewrites the company's release. The release itself is dated 8 July 2026 by other outlets.
    - The Enverus acquisition is sourced to a CMU department news page, not to Enverus or Pearl Street.
    - Neither is wrong, but a careful investor prefers the issuer.
    - Part at fault: search.
    - Severity: minor.

## Company and capital rows

**Company rows**

| Row | Verdict | What I checked |
|---|---|---|
| Nira Energy, Private | Right | Release of 29 May 2025: strategic partnership with Energize Capital, terms not disclosed. Energize partners Tyler Lancaster and Mark Tomasovic joined the board. The role line is stale (see fault 10). |
| Piq Energy, Private | Right | IT Brief (23 July 2026) and Pulse 2 (12 July 2026): San Francisco; USD 5 million oversubscribed seed led by Active Impact Investments; the eight investors listed match. |
| GridUnity, "Not stated" | Status incomplete; could not verify by a page; no listing found; should read Private | The DOE award line is right. |
| Tapestry, Subsidiary of X / Google | Right | x.company page: a current X project, with PJM and AES as US partners. "Subsidiary" is loose, since it is a project inside X, not a company. |
| Pearl Street Technologies, Subsidiary of Enverus | Right | CMU page (14 March 2025): price not disclosed. S119 calls Enverus "a Blackstone company". |
| Siemens AG, Frankfurt: SIE, Public | Right | From knowledge; not searched. PSS/E is a Siemens product. |
| GE Vernova, NYSE: GEV, Public | Right | From knowledge; not searched. PSLF is offered by GE Vernova. |
| PowerWorld Corporation, "Not stated" | Status could not be verified by a page | Privately held to my knowledge. |
| CAISO, Nonprofit | Right | Nonprofit public benefit corporation. |
| ERCOT, Nonprofit | Right | 501(c)(4) membership nonprofit overseen by the PUCT. |

**Capital rows**

| Row | Verdict | What I checked |
|---|---|---|
| 2026-07, Piq Energy, seed USD 5 million | Right | Lead and investors as stated. |
| 2025-05-29, Nira Energy, Energize Capital | Right | Amount not disclosed. Its adviser FMI calls it a "strategic growth investment". |
| 2025-03-14, Pearl Street, acquired by Enverus | Right | The date is the CMU story's; Enverus's own release date not checked. |
| 2024-10-18, GridUnity, DOE GRIP award USD 49.5 million | Right | Equal cost share. It is on the April 2026 RETAIN/MODIFY list: I found "Gridunity (Digital Integration for Grid Interconnection Tools, ... (DIGITAL))" in PRP_Status_Final.pdf. |

**Other figures and events checked and found right**

- 13% / 75% / 10% outcome shares (Berkeley Lab page).
- Gas +86% to 253 GW, solar -19% to 773 GW, wind -19% to 220 GW (Berkeley Lab page and APPA).
- Withdrawal rates above 40% after an agreement is signed (APPA).
- 69 compliance orders, with final orders for 35 transmission providers (FERC 2025 State of the Markets, p. 22).
- Late fees of USD 1,000 to 2,500 per business day (DC Circuit opinion).
- DC Circuit decided 31 July 2026: "the petitions for review are denied".
- CAISO order ER26-2747 of 4 August 2026: viability criteria extended to energy-only projects past seven years; removal of the reimbursement articles rejected without prejudice.
- Cluster 16 window opened 1 October 2026 (CAISO notice of 4 September 2026).
- DOE list sent 15 April 2026 (Latitude Media).
- SUGAR: 300 GW processed and "up to 200 times" faster (CMU page).

## What a principal would still want

- **The rate, not only the level.** Withdrawal share by request cohort, region and stage over time. That is the niche's core metric, and the report charts only totals.
- **Money at stake.** The deposits and withdrawal-penalty dollars a typical project forfeits, and who buys study software (which operators use GridUnity, Pearl Street, Tapestry), so that the software market can be sized without a market-report mill.
- **A full competitive map.** The incumbents (PSS/E, PSLF, PowerWorld, TARA) set against the new entrants, and a complete list of 2025 to 2026 rounds in interconnection software.

## What is strong (keep it through the mend)

- **The legal and regulatory lines are exact and verifiable.** The DC Circuit decision, both FERC orders, the CAISO Cluster 15 and 16 facts and the FERC compliance count were each checked against the document and found right.
- **The scope section is a model.** It gives explicit exclusions with reasons (loads, distribution, transmission lines) and defined terms (COD, cluster study, intake scoring, Inactive).
- **The open questions and risks are specific to this market.** They cover upgrade reimbursement for failed projects, the July 2026 start-of-construction deadline and the rising withdrawal fines. Every Fact's arithmetic equals its listed values.
