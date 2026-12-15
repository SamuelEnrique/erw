# Verdict A: Time to connect new power plants to the grid (run c930-tc-try4)

Read 15 December 2026 by a second agent acting as a skeptical fund principal. Web access was partial: after three searches the session's shared web search budget was spent, so the rest was checked by fetching the report's own sources and the companies' own pages directly. Several hosts refused the fetch (ferc.gov, congress.gov, crsreports.congress.gov, energy-storage.news, datacenterdynamics.com, emp.lbl.gov, enverus.com, blackstone.com; puc.texas.gov answered 402). Rows that rest only on those hosts are marked "could not verify".

**NOT YET. Score 6 of 10.**

The trend figures hold, the dated events I could check are right, and the software rows are mostly right. But two plainly private companies have status "Not stated". The largest capital row is a load-growth transmission loan that the report's own scope excludes. Grid United and the $2.8 billion appear four times, and the Policy list repeats the timeline. Trend 2 gives two near-identical figures, 549,988 MW and 549 GW, for different things. For a venture reader, the one real venture round in the report is ThinkLabs AI. It is close, but it is not one of three strong reports.

## The seven bar lines

| # | Bar line | Pass or fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass (weakened) | The definition and the sub-segments are sharp. The body drifts into large-load rules and transmission finance that the "Out of scope" lines half-exclude. |
| 2 | Each trend: real number, real series, source | Pass | All three Facts equal their listed values (checked to the rounding). The series are real Berkeley Lab and ERCOT data and are not projections. The ERCOT 452 GW figure is on ERCOT's own slide. One fault: the 549 GW sentence in Trend 2. |
| 3 | Companies right, true status, latest round | Fail | GridUnity and Grid United are given "Not stated" though both are private. Enverus's ownership stops at the August 2025 agreement. Pattern Energy's round says "not disclosed" where none applies. |
| 4 | Last twelve months stated | Pass | The ten events I could check are real and dated right. The law of 3 December, Tapestry's Cycle 1 deployment and the PUCT approval could not be fetched. Missing: ERCOT's stability-assessment bottleneck, from the report's own ERCOT source. |
| 5 | Open questions named | Pass (weakened) | Three of four are specific to this market. The venture question is not asked: will Sections 2110 and 2111 create mandated demand for study automation, and who will sell it? |
| 6 | Neutral | Pass | It states and compares. It never ranks or recommends. |
| 7 | None of the forbidden items | Pass (borderline) | No projection, no report mill, no pitchbook.com, no held-grid figure and no storage trend. One borderline filler sentence, quoted below. |

## Faults, most serious first

1. **Status "Not stated" for two private companies.**
   - The words: GridUnity, "| GridUnity |  | Not stated | ..."; Grid United, "| Grid United |  | Not stated | Independent transmission developer |".
   - What is wrong: neither is listed anywhere. Grid United's own home page calls it "an independent transmission company" (gridunited.com). GridUnity's about page names no parent, no listing and no investors (gridunity.com/about).
   - What is true: both are privately held. Their latest equity rounds could not be verified, because the search budget was spent.
   - A related fault: GridUnity's "Latest round: not disclosed, As of 2024-10-18" points at a federal grant, not a round. It suggests an undisclosed round that no source gives.
   - At fault: search, because the status lookup did not reach a page that says "private". Checks also share the fault, because "Not stated" should never pass for a company row.
   - Blocks showing.

2. **The largest capital row is off-niche.**
   - The words: "The largest public money found is a USD 3.26 billion loan the Department of Energy closed with AEP Texas in July 2026 for nearly 100 transmission projects".
   - What is wrong: Latitude Media, the cited S17, says the projects serve "potentially 41 gigawatts of new load through 2030, largely from data centers". Interconnection of new generation is not mentioned (latitudemedia.com/news/doe-3-26-billion-transmission-loan-aep-texas). The report's own scope puts "Connection of large loads such as datacenters by themselves" out of scope.
   - The Wyoming Intertie, $2.8 billion, is an interregional tie. POWER (S18) describes it as linking the Eastern and Western Interconnections, not as clearing generator queues.
   - So the Capital section leads with two transmission loans, while the only venture round in the niche (ThinkLabs AI) comes third.
   - At fault: search, which took the biggest DOE money rather than interconnection money, and writer, which ranked by size alone.
   - Should be mended (close to blocking for a venture audience).

3. **Two figures for two things that read as one.**
   - The words (Trend 2 Fact): "Requests entering US interconnection queues in 2025 came to 549,988 MW ... Berkeley Lab counts a different stock in its data through 2025, 549 GW of capacity that already held a draft or executed interconnection agreement".
   - What is wrong: a partner reads 549,988 MW and 549 GW as one number used twice. Either the writer confused the two, or the coincidence needs no place in a trend about inflow.
   - The 549 GW could not be verified, because emp.lbl.gov refused the fetch. The same stock comes back in Open question 1.
   - At fault: writer, which appended a second measure to a trend Fact. Checks also share the fault: a Fact holding two figures within 1% of each other for different measures should be flagged.
   - Should be mended.

4. **Repetition across sections.**
   - Six of the seven Policy lines reappear, nearly word for word, in "The last twelve months": the law, MISO's legacy queue, the show cause orders, PJM's expedited track, the MISO and SPP fast tracks, and PJM co-location.
   - Grid United's $2.8 billion appears four times: Capital paragraph, Capital table, Risks and Timing. AEP Texas's $3.26 billion appears three times.
   - The Capital paragraph restates the Capital table line by line.
   - At fault: writer.
   - Should be mended. The Policy section should keep the Order No. 2023 paragraph and drop the dated list, or the timeline should drop the policy items.

5. **Enverus's ownership is stale or ambiguous.**
   - The words: "Backed by funds affiliated with Blackstone (agreement of 6 August 2025), which agreed to acquire it from Hellman & Friedman and Genstar Capital".
   - What is true: the release (hf.com, S111) says "The transaction is expected to close by the end of the year" (2025) and "Terms of the transaction were not disclosed."
   - Sixteen months later the report still says only "agreed to acquire". Whether the deal closed could not be verified (enverus.com and blackstone.com refused).
   - "Latest round: not disclosed" calls a buyout a round.
   - At fault: search, which looked for no closing, and writer.
   - Should be mended.

6. **The CAISO filing is stretched to answer a generator question.**
   - The words (Open question 3): "FERC asked each of the six operators to set out a process to study generating facilities that serve co-located and nearby large loads, and CAISO filed its proposed tariff amendment in November 2026."
   - What is true: CAISO's 2026 Year in Review (S108) describes the November filing as covering "timely and efficient interconnection of large loads". It does not mention co-location or generator studies.
   - At fault: writer.
   - Should be mended. Say what the filing covers.

7. **Pattern Energy's round contradicts the report's own convention.**
   - The words: "| Pattern Energy | ... | Private | ... | not disclosed |".
   - What is true: it is wholly owned by CPP Investments since 16 March 2020, so no round applies. That is the treatment Tapestry and AEP Texas get ("not applicable (a subsidiary)").
   - Pattern's place in a "time to connect" report is thin. SunZia is a transmission-and-wind build whose delay was mainly permitting, which the scope excludes.
   - At fault: writer.
   - Minor.

8. **Machine-made wording a partner would wince at.**
   - "the highest year held" (internal ERW wording).
   - "Generation projects (power plants, not loads)", six times across the trends and chart lines.
   - "United States (month)" and "ERCOT (month)".
   - "beside a conditional commitment".
   - Risk 2, "The rule now applies per transmission organization rather than per planning region": "now" as against what? The reader is not told an earlier draft existed.
   - At fault: writer.
   - Should be mended.

9. **Reference titles are garbled or weak.**
   - Garbled: S12 "~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-07-20 11:38:56 AM"; S11 "revised-draft-2025-2026-transmission-plan-may- ..."; S10 "PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice"; S1 "193 FERC ¶ 61,217 UNITED STATES OF AMERICA".
   - S115 is page 2 of ThinkLabs' news listing (thinklabs.ai/news?58806ce6_page=2), a weak source for a round. The GlobeNewswire release of 31 March 2026, "ThinkLabs AI Closes $28 M Series A Led by Energy Impact Partners, Backed by NVentures and Edison International", is the primary source.
   - No source is untrustworthy.
   - At fault: writer, which should clean titles, and search, which should prefer the release.
   - Minor.

10. **A borderline filler sentence (bar line 7).**
    - The words: "The companies are software and engineering firms that run or speed interconnection studies (GridUnity, Nira Energy, Tapestry, ThinkLabs AI, Enverus and Electric Power Engineers), developers and owners of transmission (Grid United, AEP Texas) and the developer of a wind and transmission project that began delivering power in 2026 (Pattern Energy)."
    - What is wrong: it restates the table below it. It could instead say what a reader cannot see, for example that only one of the six software firms raised a priced venture round in the period.
    - At fault: writer.
    - Minor.

11. **A missed step in ERCOT, from the report's own source.**
    - ERCOT's board deck (S10, which the report cites for 452 GW) has a slide on the Quarterly Stability Assessment. It says "All new generators ... must be assessed in the QSA 5~8 months before Initial Synchronization", that the QSA workload "Has Doubled Since 2018", and that changes are proposed.
    - That is a time-to-connect step in the one shown grid, and the report leaves it out.
    - Also from S10: 171 GW (37.8%) of the 452 GW "generation" requests are batteries. That is not a storage trend, but a careful reader would want it said.
    - At fault: writer.
    - Should be mended.

12. **ThinkLabs' strategic investor is omitted.**
    - The investors line says "Nvidia among the investors". The release names NVentures (Nvidia's venture arm) and Edison International.
    - A utility investor is a signal a venture reader values.
    - At fault: writer.
    - Minor.

## Company rows

- GridUnity: **wrong**. The status is private, not "Not stated" (gridunity.com/about names no parent or listing). The latest equity round could not be verified, and the "not disclosed" round is a grant.
- Nira Energy: **right**. Private, founded 2021 (niraenergy.com/company). Energize Capital's growth investment of 29 May 2025, terms undisclosed (PR Newswire release; FMI Capital calls it a "strategic growth investment").
- Tapestry: **right**. A current project of X; X's own page says "X, a division of Google LLC" (x.company/projects/tapestry). The 11 November 2026 Cycle 1 deployment could not be verified (DCD refused).
- ThinkLabs AI: **right**. Series A, USD 28 million, 31 March 2026, led by Energy Impact Partners, with NVentures and Edison International (GlobeNewswire). A GE Vernova spin-off with an earlier USD 5 million seed.
- Enverus: **right on status (private), incomplete on ownership**. Agreement of 6 August 2025, expected to close by the end of 2025 (hf.com). The closing could not be verified.
- Electric Power Engineers: **right**. Berkshire Partners' strategic growth investment of 7 January 2025, amount undisclosed, founded 1968, management "significant investors"; Lime Rock New Energy fully exited (epeconsulting.com release).
- Grid United: **wrong**. The status is private (independent, Houston-based, per gridunited.com and POWER), not "Not stated". The latest equity round could not be verified.
- AEP Texas: **right**. A subsidiary of American Electric Power.
- Pattern Energy: **right on status** (owned by CPP Investments since 16 March 2020). "Not disclosed" should read "not applicable".

## Capital rows

- 2026-11-17 Grid United, up to USD 2.8 billion conditional commitment, Office of Energy Dominance Financing: **right** (POWER, 19 November 2026: 106 miles, up to 1,800 MW, 80% of construction costs). It is off the generator-connection niche.
- 2026-07-08 AEP Texas, USD 3.26 billion loan closed: **right** (Latitude Media, 8 July 2026). It is off-niche: it serves about 41 GW of new load, largely data centers.
- 2026-03-31 ThinkLabs AI, Series A, USD 28 million, Energy Impact Partners lead: **right** (GlobeNewswire).
- 2025-05-29 Nira Energy, growth investment led by Energize Capital, undisclosed: **right**.
- 2025-01-07 Electric Power Engineers, Berkshire Partners, undisclosed: **right**.
- 2024-10-18 GridUnity, USD 49.5 million GRIP federal funding for DIGITAL: **right** per GridUnity's release: equal cost share, USD 99 million in all. GridUnity's about page says "$45 million matching DOE funding", so the company's own pages disagree, and the report took the release.

## Events checked (bar line 4)

Right and dated right:
- MISO legacy queue order, 20 November 2026 (Utility Dive, 23 November).
- Grid United commitment, 17 November 2026.
- AEP Texas loan, 8 July 2026.
- FERC show cause orders to the six operators, 18 June 2026 (DOE release).
- PJM expedited interconnection track, 9 June 2026 (Utility Dive, 10 June).
- SunZia delivering power, 5 June 2026 (RTO Insider; CAISO: 550 miles, energized in June, up to 3,650 MW).
- CAISO 2025-2026 plan, 38 projects, approved in May. CAISO adds that more than half are driven by load growth; the report dates the draft, not the approval.
- MISO and SPP fast tracks upheld, 22 January 2026 (Utility Dive, 23 January).
- CAISO Cluster 15 figures: 255 resubmissions of 118 GW, 177 projects of 96 GW (CAISO summary of 12 June 2025).
- CAISO Cluster 16 window, 1 to 15 October 2026 (CAISO standards fair deck).
- ERCOT 452 GW and Pin Oak, 459 MW in Freestone County (ERCOT board deck, 1 and 2 June 2026). The deck names the owner as Calpine and Constellation.

Could not verify (host refused): the law signed 3 December 2026 and its Sections 2106, 2110 and 2111; the Tapestry deployment of 11 November 2026; the PUCT approval of PGRR 145 on 18 June 2026; SPP's HILL approval in January 2026; the PJM co-location order of 18 December 2025. That last one is consistent with what I know of FERC's December 2025 action.

## What a principal would still want (three lines)

- Who sells study automation, and to whom. Which operators have bought (PJM with Tapestry, others?). The incumbents the startups displace: Siemens PSS/E, which most transmission providers run studies on. And whether Section 2110's rulemaking creates mandated demand.
- A trend on the study stage itself, request to interconnection agreement, rather than only request to operation. In ERCOT, also the stability-assessment step.
- The equity history of GridUnity and Grid United, and whether Blackstone's purchase of Enverus closed (the price of the main incumbent in interconnection software).

## What is strong (keep it when mending)

- All three trend Facts reconcile to the listed values. Each is a real historical series with its source, and Berkeley Lab's own caveat on Order No. 2023 is quoted rather than overridden.
- The regulatory timeline is precise and correctly dated. The MISO, PJM, FERC and SunZia items each match their source. No held-grid figure slips in, though Utility Dive offered several, including MISO's 125 GW and the fast tracks' 51.6 GW.
- Risk 3 (Tapestry's figures cover intake only, not the engineering studies) and Open question 4 (faster studies against total time to operation) are the questions a careful investor would ask.
