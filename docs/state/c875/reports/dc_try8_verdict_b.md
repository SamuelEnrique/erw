NOT YET, 4 / 10

Second reader's verdict on docs/state/c875/reports/dc_try8.md (datacenter time to power, run 20261211T231018Z-7aed9e). Judged on 11 December 2026, so the last twelve months run from December 2025 to 11 December 2026. Web search was available. I ran about 35 searches and one page fetch, most of them on the company and capital rows and on the twelve-month events. I did not use pitchbook.com or crunchbase.com.

## 1. The seven bar lines

| # | Bar line | Pass or fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | The definition, the in and out of scope lists, the four sub-segments and the terms are clear and usable. Two flaws: the scope promises a Berkeley Lab comparison that is not in the report, and "18 to 24 months" is given with no source. |
| 2 | Every trend has a real number, a real chart and its source | Fail | The numbers match their values, but neither series measures time to power. Both measure how much power ERCOT's already-approved large loads draw, for every kind of large load (crypto mining included), and the report's own scope rules this out as demand. Trend 2 stops at June 2026, and its Fact cites two sources that do not hold ERCOT's numbers. |
| 3 | Companies right, with status and latest round | Fail (narrow) | All nine statuses are right, and no listed company is given a venture round. Two rows are wrong: Heron Power's leads are given as "not disclosed", though the report's own timeline names them, and VoltaGrid's round is the May announcement, not the larger close of 5 October 2026. Emerald AI is missing, though the report defines flexible load as a sub-segment. |
| 4 | What changed in the last twelve months | Pass (should be mended) | The events are real, current to 10 December 2026, and mostly the ones that matter. Several are dated by the article rather than by the event. The biggest Texas event of the year is missing from the list: Abbott's defeat on 3 November by Gina Hinojosa, who pledged to keep approvals paused. |
| 5 | Open questions named | Pass | The four questions are specific, dated and real for this market. Two of them repeat two Risk rows almost word for word, and none asks about the onsite path (turbine slots, fuel cell delivery). |
| 6 | Neutral | Pass | It never picks a winner and never recommends. |
| 7 | None of the forbidden items | Fail | There is no projection, no market-report mill, no pitchbook, no battery trend and no figure for a held grid. It fails on writing: a broken fragment opens the Companies section, "Stage: not clear from the sources." tells the reader nothing, and a scope line refers to a series that is not there. Low-trust aggregator sources are also cited (fault 13). |

## 2. Every fault, most serious first

1. **The trends do not measure time to power. Blocks showing.**
   - Report's words: "### 1. Approved large loads' summed individual peaks rose across ERCOT reports" and "### 2. ERCOT: approved large loads' combined highest hour rose, then eased from its peak".
   - What is wrong: both series measure how much power loads that ERCOT has already approved actually draw. That is consumption, across every type of large load ERCOT approves, crypto mining and industry included, not datacenters alone. Neither measures the time from request to energization. The report's own scope excludes this subject: "Datacenter demand and market-size forecasts: They describe how much load is coming, not how long it takes to energize."
   - The report on "time to power" never gives a time to power. There is no months-to-energize figure, no queue duration and no study timeline. The only durations are a transformer lead time and an unsourced construction range that the report itself puts out of scope.
   - What is true: ERCOT's own large-load updates carry dated approvals to energize. ERCOT's March 2026 TAC report gave 9,042 MW approved to energize (https://www.ercot.com/files/docs/2026/03/12/March-TAC-Report.pdf). That shows the material for a time or ramp measure exists.
   - Part at fault: search (no series that measures elapsed time was found or built), and checks (the relevance gate passed a load series for a niche about time, against the report's own out-of-scope line).

2. **Trend 2 is stale, and it is cited to sources that do not hold its numbers. Should be mended (part of fault 1).**
   - Report's words: "12 values, 2025-05-28 to 2026-06-19" and "[S164, S165, E2]".
   - What is wrong: trend 2 comes from the same ERCOT table as trend 1, but it stops in June 2026 while trend 1 runs to 17 November 2026. Its title, "eased from its peak", rests on a 4% move (3,846 to 3,675 MW). Meanwhile trend 1 shows a 24% jump in the latest report (4,132 to 5,115 MW), so a reader sees two signals pointing different ways.
   - S164 is a recruitment firm's blog (Spencer Ogden) and S165 is an RMI piece on generator queues. Neither carries ERCOT's figures. Trend 1's Fact rests on S220, a third-party site (aixenergy.io), rather than on ERCOT's own report.
   - Part at fault: checks (freshness, and whether each citation supports its sentence).

3. **A broken sentence opens the Companies section. Blocks showing, because it is visible at a glance.**
   - Report's words: ", a utility group (Southern Company), onsite and behind-the-meter power suppliers (Bloom Energy, VoltaGrid and TAR), datacenter developers (...) and grid and load software startups (...). [S105, ... 23 sources]".
   - What is wrong: the sentence begins with a comma, so its first clause is missing. It carries 23 citations, among them S202, a stock-picking article about Vistra, Constellation and Talen, and none of those three companies is in the table.
   - Part at fault: writer, and checks (a sentence that starts with punctuation should never pass).

4. **A scope line promises a series the report does not have. Should be mended.**
   - Report's words: "The Berkeley Lab series counts generation projects, a neighbouring subject; it is used here only as a comparison for how long connection takes."
   - What is wrong: no Berkeley Lab series appears anywhere in the report. The line is left over from a trend that was dropped at assembly. A partner reads a promise that is never kept.
   - Part at fault: writer and checks (the assembly drops a trend without dropping the scope line that refers to it).

5. **Heron Power's investors contradict the report's own timeline. Should be mended.**
   - Report's words: Capital row "| 2026-02-19 | Heron Power | Series B | 140 million USD | not disclosed | S21 |". The timeline says the round was "co-led by the American Dynamism Fund and Breakthrough Energy Ventures".
   - What is true: the round was co-led by Andreessen Horowitz's American Dynamism Fund and Breakthrough Energy Ventures, and announced on 18 February 2026 (https://techcrunch.com/2026/02/18/heron-power-raises-140m-to-ramp-production-of-grid-altering-tech/; GlobeNewswire, 18 February 2026).
   - Heron Power also has a Capital row but no row in the Companies table.
   - Part at fault: writer, and checks (consistency between sections).

6. **VoltaGrid's round is out of date. Should be mended.**
   - Report's words: "USD 1 billion, May 2026, from Blackstone Tactical Opportunities and Halliburton" and "comprising a USD 775 million primary raise and USD 225 million secondary purchase".
   - What is true: the round closed on 5 October 2026 at USD 1.575 billion. That is the USD 775 million primary from Blackstone Tactical Opportunities and Halliburton plus a secondary upsized to USD 800 million (https://pulse2.com/voltagrid-completes-775-million-primary-investment-and-800-million-secondary-investment/; citybiz). The announcement was on 11 May 2026 (Blackstone press release), not 12 May.
   - Part at fault: search (no follow-up for a deal's close).

7. **Events a principal would expect are missing. Should be mended.**
   - Report's words: Hinojosa appears only in an open question, "Governor-elect Gina Hinojosa called for a datacenter moratorium", and the timeline never says how she came to be governor-elect.
   - What is true:
     - On 3 November 2026 Hinojosa defeated Governor Abbott and pledged to keep datacenter approvals paused until the Legislature acts. She takes office on 19 January 2027 (https://www.ksat.com/news/texas/2026/11/04/gina-hinojosa-won-the-governors-race-what-happens-to-texas-data-centers-now/; https://www.datacenterdynamics.com/en/news/texas-governor-elect-gina-hinojosa-promises-continued-data-center-moratorium-further-legislation).
     - Crusoe raised a USD 3.9 billion Series F on 17 September 2026, co-led by Atreides, Mubadala Capital and Valor, on a power-first, modular model (https://techcrunch.com/2026/09/17/crusoe-raises-3-9b-to-build-massive-data-centers-and-small-modular-ai-factories/).
     - Emerald AI raised a USD 150 million Series A on 25 August 2026, co-led by Energize Capital and DCVC. The report cites S90 and S91 for this but never states it.
     - Applied Digital signed its 15-year power purchase agreement with Base Electron on 4 October 2026, and Base Electron filed confidentially for an IPO on 9 October 2026.
   - Part at fault: search for the election; writer for the rest, which were found but not stated.

8. **Obvious companies are missing. A weakness, not a failure.**
   - Emerald AI: flexible load is one of the report's four sub-segments, yet no company stands for it, though the tool found the round (S90, S91, S106, S107).
   - GE Vernova: the Timing section leans on its turbine backlog, but it has no row.
   - Crusoe: missing.
   - Prometheus Hyperscale takes a row though its only news is a cancelled project.
   - Part at fault: writer (which companies are selected).

9. **Citations are stuffed onto sentences they do not support. Should be mended.**
   - Report's words: "Among the public money found are the loan guarantees of USD 26.5 billion for Georgia Power and Alabama Power for generation and transmission, in February 2026. [S104, S105, S113, S114, S117, S137, S138, S21, S23, S24, S40, S47, S51, S53, S90, S91, S94]".
   - What is wrong: there are 17 citations for one sentence, and most are about other things: TAR, Giga, ThinkLabs, Emerald AI, Constellation's third quarter, the Duane Arnold loan and a rural utility loan. "Public money found" exposes the machine. S47's URL is cut short ("https://www.datacenterdynamics.com/en/news/or/").
   - The headline "92 sources cited" is inflated by such lists.
   - Part at fault: checks (each citation must support the sentence it is attached to).

10. **Events are dated by the article, not by the event. Minor each, should be mended as a class.**
    - Oregon "on 14 October 2026": the governor's letter is dated 9 October and was reported on 13 October (https://www.opb.org/article/2026/10/13/oregon-data-centers-technology-amazon-tina-kotek/; KPTV, 13 October 2026).
    - Brookfield and Bloom "2026-07": announced 30 June 2026 (Business Wire). It is also a financing framework, not an "investment".
    - Virginia SCC "2026-08": the final order is dated 31 July 2026 (Virginia Mercury, 5 August 2026).
    - PJM "2026-07-29 ... filed two plans": the filings were made on 31 July and 7 August (energy-storage.news; PJM docket ER26-3380).
    - TCEQ "2026-11-17": Abbott lifted the pause on 13 November, and the Texas Tribune reported it on 17 November.
    - Heron Power 19 February: actually 18 February. VoltaGrid 12 May: actually 11 May. Giga Energy 10 December: Bloomberg reported it on 9 December.
    - Part at fault: search and writer (the publication date of the source is taken as the event date).

11. **The Virginia order is overstated. Should be mended.**
    - Report's words: "the Virginia State Corporation Commission ordered Dominion Energy to assign transmission costs to datacenters".
    - What is true: the order makes a contribution in aid of construction mandatory for direct-connect facilities only, and it leaves higher-level transmission costs undecided. Microsoft appealed to the Virginia Supreme Court on 28 August 2026 (https://www.eenews.net/articles/virginia-to-offload-more-grid-costs-onto-data-centers/; https://utilitydive.com/news/microsoft-virginia-scc-data-center-transmission/830775).
    - Part at fault: writer.

12. **The Policy section pads rather than helps. Should be mended.**
    - What repeats: the lead line repeats the timeline's 18 June entry, and item 1 repeats the timeline's PUCT entry. Item 3 (the FERC cost transparency page) has no "why" line.
    - What is missing: the policy events that matter most, all of which sit elsewhere in the report:
      - the Bipartisan American Affordability and Jobs Act, signed 3 December 2026 (confirmed: White House fact sheet; Sidley)
      - the PUCT's adoption of 16 TAC 25.194 on 18 September 2026
      - Abbott's directive of 3 August
      - Oregon's permit pause
    - The DOE item is useful, but its "why" leaves out the substance: 31 reconductoring and advanced transmission projects with USD 1.9 billion of federal money.
    - Part at fault: writer.

13. **Some sources are ones a careful investor would not trust. Should be mended.**
    - S220 (aixenergy.io) is used for the trend Facts, for the 9,456 MW figure and for the term "Approval to Energize", where ERCOT's own report should be cited.
    - S292 (quantlogix.ai, "GridCARE Valuation 2026, $350M · Stock Status, Investors") and S188 (fundediq.co, "Applied Digital: Funding, Investors & Team") are private-company data aggregators of the crunchbase kind. S188 is used for a public company's power purchase agreement.
    - S43 is a Zacks "Bull of the Day" stock note. S202 is a "which stock is the better bet" piece.
    - S148, a Yahoo Finance video, is one of the sources for "the pause was still in force".
    - S7's title misspells Intersect as "Intersection". S153's title is garbled ("~* TEX>~ PUBL~ 4 Filing Receipt"). S152's title is only "© Aurora Energy Research Ltd.".
    - Part at fault: search (source filter) and checks.

14. **The Timing section says nothing new and repeats itself. Should be mended.**
    - Report's words: "Stage: not clear from the sources." The same two sentences (the 9,456 MW cleared and the GE Vernova backlog) then appear word for word in the stage paragraph and again in the Evidence bullets.
    - The 116 GW figure is described as a "gas turbine order backlog". It is backlog plus slot reservations, and it is the second-quarter figure. GE Vernova has since said it expects at least 125 GW by the end of 2026 (https://www.utilitydive.com/news/ge-vernova-gas-turbine-backlog-climbs-to-116-gw/826039/).
    - Part at fault: writer.

15. **A figure in the scope has no source. Minor.**
    - Report's words: "18 to 24 months from groundbreaking to a commissioned facility in most US markets".
    - Part at fault: checks.

16. **Six operators were ordered, but five are said to have filed. Minor.**
    - Report's words: "Five grid operators filed proposals on 13 and 16 November 2026", after show cause orders to six.
    - What is wrong: the sixth operator is never explained. Holland & Knight (24 November 2026) reports that all six RTOs and ISOs have answered (https://www.hklaw.com/en/insights/publications/2026/11/rtos-isos-answer-fercs-large-load-orders).
    - Part at fault: writer.

17. **Some figures are dated when newer ones exist. Minor.**
    - The opposition figure (75 projects, USD 130 billion, first quarter of 2026) has a second-quarter update: 45 more projects and about USD 68 billion (Gizmodo, citing Bloomberg).
    - The Hut 8 lease is a capacity lease, not a time-to-power event.
    - Part at fault: search.

## 3. Company and capital rows

Capital rows:
- **Giga Energy**, Series B, USD 465 million, CIV equity lead with Spark Capital: right.
  - USD 155 million equity led by CIV plus USD 310 million debt; Spark took part but did not lead (https://blockspace.media/insight/giga-energy-series-b-financing/; Bloomberg, 9 December 2026).
  - The date is one day late, and the USD 1.93 billion valuation is left out.
- **TAR**, Series A, USD 120 million, Spark Capital, 10 September 2026: right. The valuation was USD 1 billion (https://thenextweb.com/news/tar-120m-series-a-1bn-spark-capital-off-grid-ai-power).
- **GridCARE**, Series A, USD 64 million, Sutter Hill Ventures and John Doerr, 14 May 2026: right. The Business Wire release names both as leads.
- **VoltaGrid**, USD 1 billion, May 2026: wrong because it is out of date. The round closed on 5 October 2026 at USD 1.575 billion (USD 775 million primary plus USD 800 million secondary), and the announcement was on 11 May.
- **ThinkLabs AI**, Series A, USD 28 million, Energy Impact Partners with NVentures and Edison International, 31 March 2026: right (GlobeNewswire, 31 March 2026).
- **Heron Power**, Series B, USD 140 million, investors "not disclosed": wrong. The round was co-led by the a16z American Dynamism Fund and Breakthrough Energy Ventures, on 18 February 2026.
- **Georgia Power and Alabama Power**, USD 26.5 billion from DOE, February 2026: right. DOE closed it on 25 February 2026 (https://www.ajc.com/business/2026/02/georgia-power-gets-largest-federal-energy-loan-to-aid-data-center-expansion). The office is the Office of Energy Dominance Financing; the report leaves out "Financing".

Company rows:
- **Southern Company** (SO), public: right (NYSE).
- **Bloom Energy** (BE), public: right (NYSE). Oracle's commitment of up to 2.8 GW, with 1.2 GW contracted, is right (Bloomberg, 13 April 2026).
- **Applied Digital** (APLD), public: right (Nasdaq).
  - The power purchase agreement is right: a 15-year deal for a planned gas facility in Center, North Dakota, near Polaris Forge 3, signed 4 October 2026 according to the 10-Q.
  - The row leaves out that Base Electron shares Applied Digital's founder and chief executive (https://runtimewire.com/article/base-electron-confidential-ipo-filing-ai-power-plant).
- **Giga Energy**, private: right.
- **VoltaGrid**, private: the status is right and the round is out of date (see above). It weighed an IPO or a sale in February 2026, but I found no filing.
- **TAR**, private: right.
- **GridCARE**, private: right. I found no round after May 2026.
- **ThinkLabs AI**, private: right. Coverage calls it a GE Vernova spin-out.
- **Prometheus Hyperscale**, private:
  - Right: it withdrew from the Casper project on 28 October 2026 and continues in Uinta County (https://cowboystatedaily.com/2026/10/28/prometheus-abruptly-drops-natrona-data-center-project-eyes-new-wyoming-locations/).
  - The latest round, given as "not disclosed", I could not verify.

Other figures I could not verify:
- ERCOT's Batch Zero verification of 10 December 2026 (234 large loads qualified, 18 disqualified): the report was due on that date, but I found no copy that shows the counts.
- 9,456 MW cleared to energize: ERCOT reported 9,042 MW in March 2026, which is consistent.
- A 474 GW queue at the end of July 2026.

## 4. What a principal would still want

- A number for time to power itself: months from request to energization for each path (grid, behind the meter, co-located), in ERCOT and CAISO, and how that changed in the year.
- The onsite paths compared on speed and cost: turbine slot lead times, fuel cell delivery times, cost per kW, and who holds the scarce slots.
- What the gap between ERCOT's 9,456 MW cleared and 5,115 MW drawn says about the lag in ramping up, split by load type (datacenter or crypto).

## 5. What is strong (keep it through the mend)

- The twelve-month list is dense and current to 10 December 2026. It is mostly built on primary sources (FERC, ERCOT, PUCT filings, SEC) and catches the events that matter: the FERC orders, Batch Zero, Abbott's pause, BAAJA and Oregon.
- The scope, sub-segments and terms are clear and useful (Batch Zero, Approval to Energize, show cause order).
- Every company status is right, no listed company is given a venture round, and leads are named. The open questions are specific and dated, and the tone stays neutral throughout.
