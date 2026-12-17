# Verdict A: Time to connect new power plants to the grid, try 3 (run c930-tc-try3)

NOT YET. Score 5 of 10 for "I would forward this to a partner".

Read on 15 December 2026. A note on method: the session's web search budget ran out after four searches. I checked everything after that by reading the publishers' own pages directly: the SPP news items, PJM's release of 29 April 2026, ERCOT's audit report of 10 December 2026, ERCOT's board update for June 2026, Berkeley Lab's Queued Up 2026 page, Utility Dive, VentureBeat, GridUnity, Nira, Electric Power Engineers, the X Tapestry page and the Ashurst Perkins Coie summary of the act. Some pages refused the read (HTTP 403): ferc.gov, congress.gov, datacenterdynamics.com, energy-storage.news and blackstone.com. Where a check depended on one of those, the row says "could not verify".

## The seven bar lines

| # | Bar line | Pass or fail | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | pass | The definition (request to commercial operation, plus the rules and tools that set it), the in and out lists and the terms are precise. The report then breaks its own scope on large loads (fault 4). |
| 2 | Every trend has a real number, a real series and its source | pass, with a mend | All three Facts equal the listed values; each series is Berkeley Lab's history, not a projection. Trend 2's framing hides the 2023 peak and clashes with an open question, and it counts storage (fault 3). |
| 3 | Companies right, true status, latest round | fail | No wrong round, and no listed company is given a venture round. But four of twelve rows give the status as "Not stated" where it is plainly private, Enverus's private equity owner is missing, the capital table has two rows, and the incumbents are missing (faults 1, 2, 12). |
| 4 | What changed in the last twelve months | pass | Every event I could check is real and dated right. The list leans toward large-load rules. It leaves out the Queued Up 2026 release (May 2026) and SPP's first planning window, and it gives the SPP rate (GRID-C) as a plan when the date has passed (fault 9). |
| 5 | Open questions named | pass | Four specific, real questions. Each names the measure that no source yet gives: study time against time to operation, the wait for plants serving a nearby load, completion under the readiness rules, and consolidated planning. |
| 6 | Neutral | pass | Nothing picks a winner. ThinkLabs' speed claim is attributed to the company. One press-release adjective ("groundbreaking") survives in a policy line (fault 8). |
| 7 | None of the forbidden items | fail | Two reference titles carry PJM figures ("Over 800", "Over 700"); there are filler sentences ("Stage: not clear from the sources."); Wikipedia is cited for MISO. No projection, no report mill, no pitchbook, no storage trend. |

## Faults, most serious first

### 1. Four companies with "Not stated" as their status
- Report: "| GridUnity | | Not stated | Interconnection software |", "| Enverus | | Not stated | Energy software company |", "| Nira Energy | | Not stated | Interconnection data software |", "| Electric Power Engineers | | Not stated | Engineering firm |".
- What is wrong: bar line 3 asks for each company's true status, and here a third of the table has none. A partner reads "Not stated" four times as unfinished work.
- What is true:
  - GridUnity is a privately held software company. No listing exists, and its own resources page (gridunity.com/resources) lists no private round, only a USD 49.5 million federal award for its DIGITAL project (18 October 2024).
  - Enverus is owned by private equity: a Hellman & Friedman majority since 2021, with Genstar. Blackstone signed a definitive agreement to buy it in August 2025, reported at about USD 6.5 billion (Blackstone's press release "Blackstone Announces Agreement to Acquire Enverus"; World Oil, 6 August 2025). I could not confirm the close.
  - Electric Power Engineers is "Electric Power Engineers, LLC", privately held, according to its own site footer (epeconsulting.com/about). Its site names no investor.
  - Nira Energy is a private startup. No listing exists, and its site names no investor or round (niraenergy.com).
- Part at fault: search, which stopped at the company's first page, and checks, which should refuse a company row whose status is "Not stated".
- Seriousness: blocks showing, together with fault 2.

### 2. The capital section is thin and partly stale
- Report: two rows, "2026-03-31 | ThinkLabs AI | Series A | 28 million USD" and "2025-03-13 | Pearl Street Technologies | Acquisition by Enverus | not disclosed", plus "| Enverus | ... | not disclosed |" as the latest round.
- What is wrong:
  - The only capital event in the last twelve months is one Series A, so a VC reader learns almost nothing about money in the investable sub-segment.
  - "Latest round: not disclosed" for Enverus is the wrong frame. It has no venture rounds; its latest capital event is the announced Blackstone buyout.
  - GridUnity's USD 49.5 million federal award is the largest sum in the sub-segment the report names, and it is missing.
- What is true: see fault 1. Both ThinkLabs and Pearl Street rows are right.
- Part at fault: search.
- Seriousness: blocks showing, together with fault 1.

### 3. Trend 2: "edged up" against "fewer new requests", storage counted, and a twin figure
- Report, trend 2 title: "Capacity entering interconnection queues edged up, above five years earlier". Fact: "549,988 MW entered US interconnection queues in 2025, 13,256 MW (2.5%) more than in 2024 and 169,978 MW (44.7%) more than in 2020."
- Report, open question 3: "High withdrawals and relatively fewer new requests cut the active queue's volume by 10% in 2025".
- Report, Timing: "549 GW of capacity held a draft or executed interconnection agreement without yet operating."
- What is wrong:
  - The arithmetic is right. The framing is not: the listed values run from 861,011 MW in 2023 to 549,988 MW in 2025, 36% below the peak, and the Fact chooses comparators that never mention it.
  - Within one page, the same year has requests that "edged up" and "relatively fewer new requests".
  - The Fact says the count includes storage, while trends 1 and 3 insist on "power plants, not loads". Berkeley Lab's own page gives the end-2025 active queue as 1,312 GW of generation and about 749 GW of storage.
  - "549,988 MW entered" and "549 GW ... held a draft or executed interconnection agreement" are two near-identical figures for different things. A partner will suspect a mix-up.
- What I could check: the 549 GW agreement figure is on Berkeley Lab's Queued Up 2026 page (eta-publications.lbl.gov). I could not check the 549,988 MW entry figure against the publisher's data file.
- Part at fault: the writer, which should name the peak and give the generation-only figure, and checks, which should flag a trend that an open question contradicts.
- Seriousness: should be mended.

### 4. The report breaks its own scope on large loads
- Report, out of scope: "Large loads' own connection (datacenters' requests): a neighbouring queue, named here only where a rule also studies or connects generation."
- Yet Batch Zero gets a term, a risk row ("ERCOT's Batch Zero study has no completion date since the pause") and a timeline entry about Governor Abbott's letter and "approvals to energize datacenters and virtual currency mining facilities". It is also the Timing section's example of a first round: "ERCOT's Batch Zero, the first batch study of large loads by a US grid operator".
- What is true: the facts are right. ERCOT's audit report of 10 December 2026 confirms:
  - the Governor's letter of 3 August 2026;
  - Market Notice M-A080326-01 the same day, pausing Batch Zero;
  - the Commission's approval of PGRR 145 on 18 June 2026;
  - the original study report date of 9 April 2027.
- But Batch Zero is "a one-time, transitional study of the reliability impacts of Large Loads (projects of 75 megawatts (MW) or more)" (same report, page 1). The generation link, the WLPUN path, is a side path. A report on a plant's wait gives its only "first round" example and one of four risks to a load queue.
- Part at fault: the writer (scope check) and checks (scope rule).
- Seriousness: should be mended.

### 5. Figures of a held grid in the references
- Report: "S107 ... Over 800 New Generation Projects Seek To Connect Under PJM's Reformed Process" and "S108 ... Over 700 New Generation Projects Accepted Into First Cycle of Reformed Interconnection Process".
- What is wrong: these are PJM's project counts, shown in the report. The body avoids every PJM figure, but the reference titles carry them.
- What is true: PJM's release of 29 April 2026 gives 811 projects and 220 GW, both held-grid figures the ERW may not show.
- Part at fault: checks. The held-grid scan must cover reference titles; cite such a source as "PJM news release, 29 April 2026".
- Seriousness: blocks showing under the letter of the rule. The mend is trivial.

### 6. Machine-made phrasing a partner would wince at
- The tool speaks about itself five times: "no page read measures their effect on a plant's wait", "no page read ties them to connecting new plants", "no page read gives the time such a plant takes to connect", "no page read gives a plant's wait under SPP's process", "no page measures either against the time to operation".
- "whose 62.7 months is the highest value held" uses warehouse jargon. The reader does not know what "held" means.
- "Power plants (generation projects, not loads)" and the chart label "generation projects (power plants, not loads)" are repeated across trends 1 and 3.
- Trend 3 repeats trend 1's US figures and leaves the reader to do the sum: "The US median, which Berkeley Lab takes from every region with data rather than from ERCOT's plants alone, was 60.8 months ... against ERCOT's 48.1 and 37.8." The point, that ERCOT's plants connect about a year faster than the US median, is never said.
- "a North American investor-owned utility the article does not name".
- Reference titles carry raw extraction text:
  - S12: "~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-07-20 11:38:56 AM"
  - S10: "PUBLIC Item 8: Interconnection and Grid Analysis Update Jeff Billo Vice"
  - S1, S9 and S13: "... UNITED STATES OF AMERICA"
- E1 and E3 are the same reference, listed twice.
- Part at fault: the writer, and the reference titler.
- Seriousness: should be mended.

### 7. Filler sentences
- "Stage: not clear from the sources." This tells the reader nothing, and the evidence lines that follow it do give a stage.
- The Companies lead sentence ("The companies are the grid operators ... and the makers of software ...") restates the table below it. The Capital lead restates its two rows.
- In scope: "The law of 3 December 2026 where it directs interconnection rules." The law is not named.
- Part at fault: the writer.
- Seriousness: should be mended.

### 8. The Policy section pads, and one line is mislinked
- All five Policy items repeat entries in "The last twelve months".
- Its lead rests on "a law firm's summary of the act states". The CRS summary of the act (S21) is cited elsewhere and is the better source for what a statute says.
- "2026-01-14 FERC: Southwest Power Pool, Inc., 194 FERC ¶ 61,031 (SPP HILL Order) | ... | https://www.ferc.gov/news-events/news/ferc-act-large-load-interconnection-docket-june-2026": the line is titled as the order but links FERC's news item "FERC to Act on Large Load Interconnection Docket by June 2026". The event itself is right: Utility Dive of 23 January 2026 says FERC approved SPP's HILL and HILLGA on 14 January.
- "2026-03-13 FERC: FERC approves SPP's groundbreaking transmission planning proposal": the line names FERC as the actor, links SPP's own page, and keeps its press adjective.
- Part at fault: the writer, which should drop Policy items that repeat the timeline or keep only the rule each sets, and checks, which should match a link to its title.
- Seriousness: minor.

### 9. A plan reported after its date has passed, and an outcome not reported
- Report: "SPP planned to publish its first Generalized Rate for Interconnection Development-Contribution ... in the fall of 2026." This was written on 15 December 2026 from a page of 16 March 2026, and it does not say whether the rate was published.
- The same SPP page says "SPP will open its first CPP window in April". The report mentions "SPP's first Consolidated Planning Process window" with no date or outcome.
- Part at fault: search, which needs a follow-up read when a source states a plan whose date has passed.
- Seriousness: minor.

### 10. A weak source for a company's status
- Report: "S111 (web ...): Midcontinent Independent System Operator https://en.wikipedia.org/wiki/Midcontinent_Independent_System_Operator".
- A careful investor does not accept Wikipedia for status. MISO's own site is off-limits to the ERW, but a FERC filing or its federal tax record would serve.
- Part at fault: search.
- Seriousness: minor.

### 11. First-ready, first-served credited to PJM alone
- Report: "First-ready, first-served: PJM Interconnection's rule that studies projects by readiness ...".
- What is true: since FERC Order No. 2023 (July 2023), first-ready cluster studies are required of every FERC-jurisdictional transmission provider. The order is the baseline reform for this whole niche and is never named. This comes from my own knowledge; I did not re-read it today.
- Part at fault: the writer.
- Seriousness: minor.

### 12. The companies table is mostly not investable, and obvious companies are missing
- Five of twelve rows are nonprofit or nonstock grid operators. The sub-segment "Paths for generation serving large loads" has no company at all.
- The incumbent study engines that the startups automate or replace are absent: Siemens (PSS/E), PowerGEM (TARA), GE Vernova (PSLF) and PowerWorld.
- So are Nira's site-screening rivals, Paces and Interconnection.fyi.
- So are the non-RTO utilities that run queues across the Southeast and the West, whose plants are inside Berkeley Lab's national median.
- These names come from my own knowledge. I did not verify them today, because the search budget had run out.
- This is a weakness, not a failure: the niche can be understood without them, but a VC cannot size the software sub-segment without the incumbents.
- Part at fault: search.
- Seriousness: should be mended.

### 13. Trend 3 reads a noisy series from one year's change
- Report, title: "ERCOT plants' median wait to operation lengthened in the latest year". The listed values swing from 52.41 (2018) to 37.76 (2019), and no count of plants is given behind any median.
- Part at fault: the writer. It should give the number of plants behind each median, or compare multi-year averages.
- Seriousness: minor.

## Company and capital rows

| Row | Verdict | Note |
|---|---|---|
| PJM Interconnection, L.L.C., "Private", grid operator | right | It is a nonstock LLC, not listed and not venture-backed. "Private" beside four "Nonprofit" rows will puzzle a reader: label it as a member-run nonstock company. Its Cycle 1 dates (window closed 27 April 2026; HyperQ in use) match PJM's release of 29 April 2026. |
| MISO, "Nonprofit" | right | Status right, but sourced to Wikipedia (fault 10). The ERAS line is right: Utility Dive, 23 January 2026. |
| Southwest Power Pool, "Nonprofit" | right | SPP's page confirms the board's approval of the CPP in August 2025, FERC's approval on 13 March 2026 and the effective date of 1 March 2026. |
| ERCOT, "Nonprofit", 501(c)(4) | right | The 452 GW of generation and 438 GW of large-load requests are confirmed in ERCOT's board update for 1 to 2 June 2026. |
| CAISO, "Nonprofit" public benefit corporation | right | Status right. I could not re-read the GridUnity case study it cites. |
| Tapestry, "Subsidiary" | right | X's own page calls Tapestry "X's moonshot for the electric grid" and X "a division of Google LLC". PJM's release confirms that HyperQ is in use for Cycle 1. I could not verify the 11 November 2026 completion date (the DCD page refused the read). |
| GridUnity, "Not stated" | wrong | It is a private company. The ISO New England selection (11 December 2025) and the SPP selection (26 February 2024) are right (gridunity.com/resources). Its USD 49.5 million federal award for DIGITAL (18 October 2024) is omitted. |
| Pearl Street Technologies, "Subsidiary" of Enverus | right | Acquired in March 2025: the PR Newswire release, and Carnegie Mellon's news of 14 March 2025. No price was disclosed. |
| Enverus, "Not stated", latest round "not disclosed" | wrong | It is owned by private equity (Hellman & Friedman majority since 2021, with Genstar). Blackstone agreed to buy it in August 2025 (Blackstone press release; World Oil, 6 August 2025). I could not confirm the close. |
| ThinkLabs AI, "Private", Series A USD 28 million, March 2026, lead EIP | right | GlobeNewswire, 31 March 2026, and VentureBeat. The investor list matches. It is a GE Vernova spinout (April 2024, USD 5 million seed), which the report does not say. |
| Nira Energy, "Not stated" | wrong | It is a private company. Its site names no investor; I could not verify any round. |
| Electric Power Engineers, "Not stated" | wrong | "Electric Power Engineers, LLC", privately held. The FAST release with SPP on 21 October 2026 is confirmed on SPP's page. I could not verify any investor. |
| Capital: ThinkLabs AI, 2026-03-31, Series A, USD 28 million, EIP lead | right | GlobeNewswire and VentureBeat, 31 March 2026. |
| Capital: Pearl Street Technologies, 2025-03-13, acquisition by Enverus, not disclosed | right | PR Newswire; Carnegie Mellon news. |

Timeline events checked:
- Right:
  - the act enacted 3 December 2026 (Ashurst Perkins Coie, 8 December 2026, which also confirms the 18-month rule and sections 2106, 2107, 2109, 2110 and 2111 as described);
  - MISO's legacy queue plan approved 20 November 2026, effective 19 October (Utility Dive);
  - the show-cause orders of 18 June 2026, with answers in mid-November (Ashurst);
  - PUCT approval of PGRR 145 on 18 June 2026, and the letter, pause and report of 3 August and 10 December 2026 (ERCOT);
  - PJM's expedited track approved 9 June 2026 (Utility Dive, 10 June 2026);
  - SPP's CPP approved 13 March 2026 (SPP);
  - ERAS upheld 22 January 2026 and HILL approved 14 January 2026 (Utility Dive);
  - FERC's PJM co-location order of 18 December 2025, from my own knowledge.
- Could not verify: the PJM compliance order of 16 April 2026, and Tapestry's completion on 11 November 2026.

## What a principal would still want

1. Where the 60 months go. The study takes one part; the time after the agreement takes the rest (permits, equipment, turbine slots). 549 GW holds an agreement without operating, so without that split no one can judge whether study software shortens the wait.
2. The investable map. Who buys interconnection software (grid operators, utilities, developers) and at what contract size, who the incumbents are, and what capital entered the sub-segment over two years.
3. The wait by technology, and for ERCOT and CAISO, with the number of plants behind each median.

## What is strong, so a mend does not break it

1. The data spine. Three Berkeley Lab series whose Facts equal their listed values exactly, in honest units, with a plain statement of what the counts include and leave out.
2. The twelve-month record is accurate and well dated against primary documents (FERC, ERCOT, PJM and SPP). Every date I could check held.
3. The open questions are specific and honest about what no source measures. The company's speed claim is attributed, not adopted.
