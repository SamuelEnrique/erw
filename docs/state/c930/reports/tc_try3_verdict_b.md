# Verdict B: Time to connect new power plants to the grid, try 3 (run c930-tc-try3)

NOT YET. Score 5 of 10 for "I would forward this to a partner".

Note on verification: the session's web search budget ran out after two searches. Everything below that says "checked" was checked by fetching the cited page or the company's own page directly (about 20 pages: Latitude Media, VentureBeat, x.company, GridUnity, Enverus's release on PR Newswire, Nira, Electric Power Engineers, Utility Dive twice, SPP, Berkeley Lab, ERCOT's three PDFs, FERC's show-cause presentation, PJM's 2025 financial report, Ashurst Perkins Coie). Some FERC and trade-press pages refused the fetch (403); those items are marked "could not verify".

## The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Request-to-operation time, with clear in and out of scope; but the body drifts into large loads' own connection, which the scope excludes |
| 2. Trends: real number, real series, source | Pass | All three Facts equal the listed values and the series measure what the titles say; trend 2 counts storage in a "power plants" niche and its title hides the 2023 peak |
| 3. Companies right, true status, latest round | Fail | No stated status is wrong and both capital rows are right, but 4 of 12 rows give status "Not stated" and "not disclosed"; Electric Power Engineers' January 2025 private-equity investment is missed |
| 4. Last twelve months | Pass | Eleven dated events, every one I could check is right; weighted toward large-load rules, and CAISO's own process is absent |
| 5. Open questions | Pass | Four specific questions, each tied to what the data cannot yet show |
| 6. Neutral | Pass | States and compares; one promotional adjective ("groundbreaking") enters through a quoted headline |
| 7. None of the forbidden items | Fail (narrow) | Two PJM figures in reference titles; filler ("Stage: not clear from the sources."); no projection, no mill, no pitchbook, no storage trend |

## Faults, most serious first

1. Company table leaves a third of the rows without status or round.
   - Words: "GridUnity | | Not stated | ... | not disclosed"; "Enverus | | Not stated | Energy software company | ... | not disclosed"; "Nira Energy | | Not stated | ... | not disclosed | 2026"; "Electric Power Engineers | | Not stated | Engineering firm | ... | not disclosed".
   - What is wrong: the bar asks for each company's true status. None of these four is listed on any exchange; "Private" was knowable for all four. "not disclosed" asserts that no round was announced, when the tool simply did not find one. Electric Power Engineers, LLC announced a "strategic growth investment from Berkshire Partners", a Boston private-equity firm, on 7 January 2025 (amount not disclosed): https://epeconsulting.com/epe-intelligence/news/electric-power-engineers-receives-strategic-growth-investment-from-berkshire-partners . Enverus is privately held and private-equity owned (its 2025 release on PR Newswire names no owner; the current owner could not be confirmed here).
   - Part at fault: search (no ownership or funding lookup per company), checks (let "Not stated" pass in a status column), writer ("not disclosed" where it means "not found").
   - Seriousness: blocks showing. For a venture reader the company and capital rows are the core; a third of them blank reads as unfinished.

2. Figures of a held grid in the reference list.
   - Words: S107 "Over 800 New Generation Projects Seek To Connect Under PJM's Reformed Process"; S108 "Over 700 New Generation Projects Accepted Into First Cycle of Reformed Interconnection Process".
   - What is wrong: PJM's project counts are shown, in titles. The body is careful to give none of PJM's figures (it calls the expedited track "a separate, time-limited process for certain resources" and omits PJM's numbers), so the reference titles undo that care.
   - Part at fault: checks (the held-grid scan does not read reference titles); writer (cite such pages under a neutral title).
   - Seriousness: blocks showing under the hard rule; trivial to mend.

3. Capital section is one venture round and one 2025 acquisition.
   - Words: "ThinkLabs AI, a maker of grid study software, raised a USD 28 million Series A led by Energy Impact Partners in March 2026. Enverus bought Pearl Street Technologies ... in March 2025".
   - What is wrong: both rows are right (checked), but a niche whose investable part is study software gets one round inside the twelve months. Pearl Street's own pre-acquisition backers (VoLo Earth, Pear VC, Powerhouse Ventures, Incite, named in the PR Newswire release the tool read) and EPE's Berkshire Partners investment were on pages within reach.
   - Part at fault: search.
   - Seriousness: should be mended.

4. Scope drift into large loads, which the scope excludes.
   - Words: Out of scope: "Large loads' own connection (datacenters' requests): a neighbouring queue". Then Timing: "The reformed processes are each at their first round: PJM's first reformed Cycle, SPP's first Consolidated Planning Process window and ERCOT's Batch Zero, the first batch study of large loads by a US grid operator". Also "2026-05: ERCOT reported tracking ... 438 GW of large load interconnection requests", the Abbott audit and the energization pause.
   - What is wrong: Batch Zero is a study of large loads (ERCOT's own definition, quoted in the report's Terms), not a process that connects plants; listing it as one of three "reformed processes" for plants contradicts the scope. About half of the twelve-month items are large-load rules. The generation link (WLPUN, plants serving a co-located load) is real but thin, and a reader asking "how long does a plant wait" gets a large-load briefing.
   - Part at fault: writer (Timing and twelve-month selection), checks (no test of items against the out-of-scope list).
   - Seriousness: should be mended.

5. The exclusion of grid-enhancing technologies rests on a false premise, and the national baseline rule is missing.
   - Words: "Makers of grid-enhancing technologies such as dynamic line ratings: ... no page read ties them to connecting new plants." And Terms: "First-ready, first-served: PJM Interconnection's rule".
   - What is wrong: FERC Order No. 2023 (July 2023) made first-ready, first-served cluster studies the national rule, set study deadlines with penalties on transmission providers, and requires providers to evaluate alternative transmission technologies in generator interconnection studies. So grid-enhancing technologies are tied to connecting plants by rule, and first-ready, first-served is not PJM's alone. Order No. 2023 appears nowhere in the report, though it is the baseline every operator's process answers to (from my knowledge; not re-fetched, search budget spent).
   - Part at fault: search (no Order 2023 source), writer (scope reasoning from "no page read").
   - Seriousness: should be mended.

6. Machine-made phrasing a partner would wince at.
   - Words: "no page read measures their effect on a plant's wait"; "no page read ties them"; "no page measures either"; "no page read gives the time such a plant takes"; "no page read gives a plant's wait"; "Stage: not clear from the sources."; "Power plants (generation projects, not loads)" and "generation projects (power plants, not loads)"; "the law of 3 December 2026" used in place of its name; out-of-scope examples that list the search's discards ("SunZia, Empire Wind, Revolution Wind", "Wyoming Intertie, AEP Texas").
   - What is wrong: the tool's internals show through; "Stage: not clear from the sources." is filler (it tells the reader nothing and the section then gives the evidence anyway); the Companies lead paragraph restates the table.
   - Part at fault: writer.
   - Seriousness: should be mended.

7. The Policy section pads and mislabels.
   - Words: "2026-03-13 FERC: FERC approves SPP's groundbreaking transmission planning proposal | ... | https://www.spp.org/..."; "2026-01-14 FERC: Southwest Power Pool, Inc., 194 FERC ¶ 61,031 (SPP HILL Order) | ... | https://www.ferc.gov/news-events/news/ferc-act-large-load-interconnection-docket-june-2026"; "2026-06-18 Public Utility Commission of Texas: PUCT Approves New ERCOT Process ... | https://www.ercot.com/...Trending-Topic...".
   - What is wrong: all five Policy items repeat items of "The last twelve months"; only the one-line "why" glosses are new. SPP's own headline, with its adjective "groundbreaking", is presented under FERC's name. The HILL order line links to a FERC news item about the timing of the large-load docket, not to the order. The PUCT line carries a PUCT-style headline but links to ERCOT's Trending Topic, whose title differs.
   - Part at fault: writer (Policy built as a copy of the timeline), checks (title and link not matched).
   - Seriousness: should be mended.

8. Trend 2: framing and scope of the series.
   - Words: "Capacity entering interconnection queues edged up, above five years earlier"; "Berkeley Lab counts requests by generation and storage projects".
   - What is wrong: the figures are right (549,988 less 536,732 is 13,256 MW, 2.5%; against 2020, 169,978 MW, 44.7%), but the series' own values show 861,011 MW in 2023, so 2025 is about 36% below the peak; "edged up" alone misleads on direction. The series counts storage in a niche defined as power plants. Berkeley Lab's own line, quoted later in the report, says "relatively fewer new requests" in 2025, which sits beside "edged up" as an apparent contradiction.
   - Part at fault: writer (title and Fact should name the 2023 peak), search (a generation-only series if the warehouse holds one).
   - Seriousness: should be mended.

9. Two "549" figures for different things.
   - Words: Trend 2 "Requests for 549,988 MW entered US interconnection queues in 2025"; Timing "549 GW of capacity held a draft or executed interconnection agreement without yet operating".
   - What is wrong: both are right (Berkeley Lab's 2026 edition gives 549 GW with agreements, checked), but a partner will suspect a copy error. One sentence saying they are different measures would settle it.
   - Part at fault: writer, checks (near-equal figures for different variables).
   - Seriousness: minor.

10. Trend 3 repeats trend 1.
    - Words: "The US median, which Berkeley Lab takes from every region with data rather than from ERCOT's plants alone, was 60.8 months for plants that began operating in 2025 and 46.1 months in 2020".
    - What is wrong: the arithmetic is right (48.05 less 43.46 is 4.6 months, 10.6%; against 37.78, 27.2%), but the US figures are restated from trend 1 in a stilted sentence. A CAISO duration series (CAISO may be shown) would have given a real comparison instead.
    - Part at fault: writer, search.
    - Seriousness: minor.

11. Status label for PJM.
    - Words: "PJM Interconnection, L.L.C. | | Private | Grid operator".
    - What is wrong: PJM's 2025 financial report (checked) calls it "a limited liability, nonstock company" whose costs are recovered through a FERC formula rate. "Private" beside "Nonprofit" for the other four operators suggests an investable private company.
    - Part at fault: writer.
    - Seriousness: minor.

12. References a careful investor would not trust, and garbled titles.
    - Words: S111 "https://en.wikipedia.org/wiki/Midcontinent_Independent_System_Operator"; S12 "~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-07-20 11:38:56 AM"; S10 "PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice"; S1, S9, S13 titled "UNITED STATES OF AMERICA".
    - What is wrong: Wikipedia as the source of MISO's status (MISO's own site is paused, but FERC filings or the press give the same fact); extraction debris as titles looks machine-made.
    - Part at fault: search (Wikipedia), writer and checks (title cleanup).
    - Seriousness: minor.

13. Stale or mis-attributed small claims.
    - Words: "SPP planned to publish its first Generalized Rate for Interconnection Development-Contribution ... in the fall of 2026" (a March plan stated in December without saying whether it happened); "PJM expects its AI review tool HyperQ" (HyperQ is Tapestry's tool); Risks "ERCOT's Batch Zero study has no completion date since the pause" with no word on what the 10 December audit found (ERCOT's report, checked: 344 large loads, 180,072 MW, qualified; 18, 11,237 MW, disqualified; the Commission takes it up on 17 December 2026).
    - Part at fault: writer, search.
    - Seriousness: minor.

## Company and capital rows

| Row | Mark | Note |
|---|---|---|
| PJM Interconnection, L.L.C., Private | Right, label misleading | Nonstock LLC, cost-recovered (PJM 2025 Financial Report) |
| MISO, Nonprofit | Right | Member-based nonprofit; sourced only to Wikipedia |
| SPP, Nonprofit | Right | spp.org; board approval August 2025, FERC approval 13 March 2026, effective 1 March 2026 (SPP release of 16 March 2026, checked) |
| ERCOT, Nonprofit | Right | 501(c)(4) membership corporation |
| CAISO, Nonprofit | Right | Nonprofit public benefit corporation |
| Tapestry, Subsidiary | Right | x.company: "Tapestry is X's moonshot for the electric grid"; footer "X, a division of Google LLC"; no spin-out or outside round found |
| GridUnity, Not stated, not disclosed | Incomplete | Not listed (privately held); its own pages name no round; latest round could not verify. Customers named on its site: ISO New England (11 Dec 2025), SPP (Feb 2024), Xcel (Jul 2025), Southern Company (Mar 2025) |
| Pearl Street Technologies, Subsidiary | Right | Enverus acquisition announced 13 March 2025, no price (PR Newswire, checked) |
| Enverus, Not stated, not disclosed | Incomplete | Privately held, private-equity owned; current owner could not verify (its site refused the fetch) |
| ThinkLabs AI, Private, Series A USD 28 million, March 2026, EIP lead | Right | VentureBeat, 31 March 2026: EIP lead; NVentures, Edison International, GE Vernova, Powerhouse Ventures, Active Impact Investments, Blackhorn Ventures, Amplify Capital, an unnamed utility |
| Nira Energy, Not stated, not disclosed | Could not verify | Its pages name no investor or round; not listed |
| Electric Power Engineers, Not stated, not disclosed | Wrong (incomplete) | Strategic growth investment from Berkshire Partners, 7 January 2025, amount not disclosed (EPE's own announcement) |
| Capital: ThinkLabs AI Series A, 2026-03-31 | Right | As above |
| Capital: Pearl Street acquisition by Enverus, 2025-03-13 | Right | As above; outside the twelve months, which the row does not claim |

Twelve-month items checked and right: BAAJA signed 3 December 2026 (Latitude Media, 3 December; Ashurst Perkins Coie, 8 December, which also confirms sections 2106 18 months, 2109, 2110, 2111 and the mid-November filings); MISO legacy queue plan approved 20 November 2026, effective 19 October 2026, single restudy (Utility Dive); PJM expedited track approved 9 June 2026 (Utility Dive); SPP Consolidated Planning Process approved 13 March 2026; six show-cause orders, E-7 to E-12, after the Secretary's October 2025 ANOPR, with five reform categories including plants serving proximate or co-located large loads (FERC presentation); PUCT approval of PGRR 145 on 18 June 2026, Governor's letter of 3 August 2026, the pause of 75 MW or greater data center energization, the 9 April 2027 study date and the "TBD" impact (ERCOT PDFs); Berkeley Lab's 13% reached operation and 75% withdrew for 2000 to 2020 requests, about 8,200 active projects, 10% fall in active volume. Could not verify (fetch refused or not tried): the SPP HILL order of 14 January 2026, FERC's 22 January 2026 ERAS rehearing, the PJM co-location orders of 18 December 2025 and 16 April 2026, Tapestry's 11 November 2026 deployment.

Events a principal would expect and does not find: anything on CAISO's own interconnection process in the year (CAISO is a showable grid and its figures could stand beside ERCOT's); the January 2026 statement of principles by the White House and the PJM-region governors pressing PJM to bring new generation on faster (from my knowledge, not re-fetched; PJM's figures could not be shown, but the event could); the findings of ERCOT's 10 December audit if Batch Zero stays in the report.

## What a principal would still want

- A map of the software segment: who buys study automation (operators, utilities, developers), which operator or utility uses which tool, and each maker's owner and funding; today the table cannot answer "who is backed by whom".
- The study-phase time itself (request to interconnection agreement), which is what the reforms and the software target, beside the request-to-operation median; and a second showable region (CAISO) against ERCOT.
- Where FERC Order No. 2023 left study times, so that the 2026 reforms and the law are read against a baseline.

## What is strong (keep it through the mend)

- The trends: Berkeley Lab's request-to-operation median is the right core metric, every Fact's arithmetic matches its values, the series are what the titles say, and the held grids are kept out of the body.
- The twelve-month record and the Risks are dated, specific and sourced to primary documents (FERC, ERCOT, SPP, PJM, Berkeley Lab); every item I could check was right, including the very recent law of 3 December 2026.
- The open questions are the real ones (does faster study mean faster operation; do plants serving a large load connect faster and who pays; how much of the queue reaches operation under readiness rules; does consolidated planning shorten the wait) and the voice stays neutral, attributing vendor claims ("ThinkLabs AI says").
