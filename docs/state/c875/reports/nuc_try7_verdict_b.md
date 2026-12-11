# Verdict on nuc_try7 (nuclear restarts and uprates, run 76823f), second reader B, 11 December 2026

NOT YET, 5/10

Web search was available and used (about 30 searches and fetches). The trend values were checked against the publishers' own data: EIA Monthly Energy Review Table 8.1 (CSV from eia.gov/totalenergy/data/browser/csv.php?tbl=T08.01) and the NRC's approved power uprates list.

## The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | It names the NRC's three uprate classes with their percentages and the three restarts, and its exclusions are clear. One sub-segment line wrongly says Palisades returned to service in 2025. |
| 2. Every trend: real number, real series, source | fail | Every figure equals the publisher's value. But trend 4 (fleet capacity factor) is about a neighbouring subject, trend 3 says only that a count did not change, no trend measures uprate or restart MW, and trend 2 is missing from the numbering. |
| 3. Companies and capital right | pass | All 6 company rows and all 4 capital rows are right. It is weak on what is missing: the USD 1 billion Crane loan, the vendor layer, Georgia Power and PSEG. |
| 4. Last twelve months | fail | One event is false (Comanche Peak "uprate"). The year's largest uprate deal is missing (Google and Constellation, 890 MW, 6 October 2026), even though the article on it is the report's own S39. One line is misdated and merges two events. |
| 5. Open questions | pass | The questions are real and specific, but narrow. All three are about the schedules of two restarts and Holtec's financing. None asks about the NRC's throughput for some 30 uprate applications, or who pays. |
| 6. Neutral | pass | It states and compares. It picks no winner and recommends nothing. |
| 7. None of the forbidden items | fail | No projection, report mill, pitchbook, storage trend or held-grid figure. Filler sentences are present (quoted in faults 9 and 11). |

## Faults, most serious first

1. "2026-08-11: The NRC authorized Vistra Operations Company to operate Comanche Peak at reactor core power levels up to 3,458 megawatts thermal through Cycle 13 and 3,612 megawatts thermal starting with Cycle 14. [S28]"
   - What is wrong: This event is false. S28 (ML26181A038, dated 11 August 2026) issues Amendment No. 197 to adopt TSTF-547, "Clarification of Rod Position Requirements". The power sentence is the license's standing "Maximum Power Level" paragraph, reprinted in every amendment. It comes from the 4.5 percent stretch uprate the NRC approved on 27 June 2008.
   - What is true: I read the letter's text at nrc.gov/docs/ML2618/ML26181A038.pdf. The NRC's approved-applications page (nrc.gov, power-uprates/status-power-apps/approved-applications, updated 15 September 2026) lists Comanche Peak's uprate as 06/27/08, and lists no approval after Millstone 3 on 11/09/21 (9 November 2021). The report contradicts itself here: its own trend 1 is flat at 172 approvals, and its Timing says no uprate application was under review on 15 September 2026.
   - A partner reading this line would believe an uprate was approved in August 2026.
   - Tool at fault: checks (an uprate approval in the events list is never tested against the NRC approved list or the report's own trend) and writer (it reads a standing license condition as a new authorization). Search also took an unrelated amendment letter because it matched "megawatts thermal".
   - How serious: blocks showing.

2. The Google and Constellation uprate agreement is missing.
   - What is wrong: On 6 October 2026 Constellation announced a 20-year PPA with Google. It backs 890 MW of uprates at 11 units at six sites in Illinois, Pennsylvania and New Jersey, with USD 4.3 billion of Constellation investment and a further 15-year, 2,700 MW supply deal. This is the largest uprate commitment of the year. The report cites its article (S39, "google deal backs 890 mw of constellation nuclear uprates at 11 pjm reactors") only for the Vistra and Amazon lines, and never states the deal. The Constellation company row also leaves it out.
   - What is true: ans.org/news/2026-10-06/article-8467; powermag.com/google-deal-backs-890-mw-of-constellation-nuclear-uprates-at-11-pjm-reactors; utilitydive.com/news/constellation-google-deal-will-bring-890-mw-of-new-nuclear-to-pjm/832223.
   - Tool at fault: writer (event selection dropped it) and checks (a cited source whose headline event is not in the report should be flagged).
   - How serious: blocks showing.

3. Trends 3 and 4 do not measure the niche, and trend 2 is missing ("### 1.", "### 3.", "### 4.").
   - What is wrong: "US nuclear capacity factor rose in 2025, its second lowest value since 2015" charts fleet utilization. An uprate raises licensed MW, not capacity factor, so this is a neighbouring subject. "Reactors operating at the year's end did not change in 2025" bears on restarts only in that Palisades would one day add one; its Fact says nothing about restarts. Only trend 1 is squarely on the niche. The gap in the numbering shows a trend was dropped, and a reader sees it.
   - What is true: The values themselves are exact. EIA MER Table 8.1 gives capacity factor 92.3, 92.3, 92.3, 92.5, 93.4, 92.4, 92.8, 92.7, 93, 90.8 and 91.1 for 2015 to 2025, and operable units 104 to 94 as listed. The NRC list gives 168 approvals at the end of 2020 and 172 from November 2021. A niche series was available from the same NRC table: approved MWt per year, 24,089 MWt and 8,030 MWe in total.
   - Tool at fault: search (series selection) and checks (series relevance, and trend numbering after one is dropped).
   - How serious: should be mended.

4. "Stage: still in pilots."
   - What is wrong: That is true of restarts, which are first of a kind. It is false for uprates, which the NRC has approved 172 times since 1977, as the report's own trend 1 says. The stage line treats two sub-segments at very different maturity as one.
   - Tool at fault: writer.
   - How serious: should be mended.

5. "Restarts: Return a reactor that has ceased operating to service, which Palisades did in 2025 by moving from decommissioning to operating status"
   - What is wrong: Palisades regained operating license status in 2025, but it has not returned to service. As of 11 December 2026 it is in Mode 5, with no criticality or grid date (holtecinternational.com/hh-41-26; world-nuclear-news.org "Palisades enters cold shutdown on road to restart"). The line contradicts the report's own Timing and Risks.
   - Tool at fault: writer, and checks (a contradiction within the report).
   - How serious: should be mended.

6. The Capital section has no row for the Crane restart loan.
   - What is wrong: DOE closed a loan of up to USD 1 billion to Constellation for Crane on 18 November 2025 (energy.gov "Energy Department Closes Loan to Restart Nuclear Power Plant in Pennsylvania"; ans.org/news/2025-11-20/article-7570). DOE itself counts Crane, Palisades and Duane Arnold as the three restarts it has financed. The Capital section lists only one of the three restart loans. Palisades' USD 1.52 billion loan (2024) is also absent; that may be acceptable as older, but one line naming it would help.
   - Tool at fault: search (the capital search missed or windowed out the restart loans).
   - How serious: should be mended.

7. "2026-08: A Nuclear Regulatory Commission inspection report revealed two low-level violations at Palisades between December 2025 and March 2026; a fuel-loading incident involving a partially used fuel assembly delayed the restart indefinitely. [S26]"
   - What is wrong: Two events are merged into one line. The second repeats the 2026-09-28 line, under a month (August) before the delay it reports. That gives two dates for one event.
   - Tool at fault: writer (merge) and checks (duplicate events and date consistency).
   - How serious: should be mended.

8. The Policy section pads more than it helps.
   - What is wrong: "2026-03 Department of Energy: The Nation's Nuclear Reactor Fleet Is on the Rise" is an article headline with no content, and it repeats the UPRISE paragraph above it. The Duane Arnold draft EA is one plant's licensing step and is listed twice, once as 2026-07-30 and once as 2026-08-03. The contested-adjudications rule is given with no word on why it bears on uprates or restarts.
   - What is missing: FERC's June 2026 waiver moving Eddystone's capacity interconnection rights to Crane (ans.org/news/2026-06-05/article-8097). Georgia Power's 21 September 2026 filing for an NU-1 tariff, under which Google pays for the Hatch and Vogtle uprates; it awaits Georgia PSC approval (ans.org/news/2026-09-23/article-8424). That is the "who pays" policy question of this market. The report's Georgia line also omits that PSC approval is pending.
   - Tool at fault: writer (it keeps headline and single-plant lines), and search (it misses FERC and state commission actions).
   - How serious: should be mended.

9. "The highest value was 104 in 2007, ... The series begins in 2007."
   - What is wrong: The peak is an artifact of the window. EIA's own series in Table 8.1 peaks at 112 operable units in 1990 and stood at 104 from 1998. "The series begins in 2007" is a machine caveat a partner would wince at, and it is untrue of the publisher's series.
   - Tool at fault: writer.
   - How serious: minor.

10. "US nuclear capacity factor rose in 2025, its second lowest value since 2015"
    - What is wrong: The title is accurate but reads as a contradiction.
    - Tool at fault: writer.
    - How serious: minor.

11. The report repeats itself and has machine-made lines.
    - Repetition: the three uprate classes appear twice (In scope and Sub-segments). Palisades' 30 November cold shutdown is stated four times. The Holtec IPO appears three times.
    - Filler: "Mode 5 (cold shutdown): The reactor state Palisades reached after fuel loading and reassembly of the reactor head." defines nothing. "Fusion developers such as Commonwealth Fusion Systems: Fusion is a different technology from raising output at fission reactors." excludes something no reader would include. The Companies paragraph restates the table.
    - Tool at fault: writer.
    - How serious: minor.

12. References and citations
    - What is wrong: S112 (tomshardware.com, "US restarts three shut-down nuclear reactors to feed AI data centers") is not a source a careful investor trusts on energy, and its headline is false: none has restarted. S239 (Duke's "About Us" page) cannot support uprate filing dates. S56 (the October 2025 NextEra and Google article on Duane Arnold) is cited for the 2026-10-27 Constellation loan event, which it cannot support.
    - Tool at fault: search (source vetting) and checks (citation fit).
    - How serious: minor.

13. Further events a principal would expect
    - Each is minor on its own; they are covered in part by faults 2 and 8.
    - PSEG's planned 200 MW Salem uprate (ans.org/news/2026-11-05/article-8561).
    - Constellation's Q3 guidance of about USD 1.3 billion of uprate spending in 2026 to 2027 and about USD 3 billion in 2028 to 2032 (ans.org article-8576, already the report's S98 but not used for this).
    - Holtec's recovery of the tilted fuel assembly.
    - DOE's statement that 95 percent of UPRISE's 5 GW goal is now identified (energy.gov Project Uprise fact sheet, October 2026).
    - Tool at fault: search and writer.
    - How serious: minor.

## Company and capital rows

| Row | Result | Detail |
|---|---|---|
| Constellation Energy | right | CEG, public (Nasdaq). Role correct, but it omits the Google deal for 11 units. |
| Vistra Corp. | right | VST, public (NYSE). Meta's agreements and the conditional DOE commitment are both correct. |
| NextEra Energy | right | NEE, public (NYSE). Duane Arnold restart, DOE loan closed 8 September 2026. |
| Holtec International | right | Private. The IPO of Holtec Nuclear Corporation (HNUC), the holding company formed to own Holtec International, was postponed on 17 September 2026 and its S-1 withdrawn by Form RW around 25 September (renaissancecapital.com IPO-Center news 121893; sec.gov Form RW). I found no private round, so "not disclosed" stands. |
| Alva Energy | right | Private. USD 33 million, 12 February 2026, led by Playground Global (Business Wire, 12 February 2026). Several outlets call it a Series A. |
| Duke Energy | right | DUK, public (NYSE). The NRC expects Brunswick MUR applications in Q1 2027, and Duke's plan lists McGuire and Catawba uprate submittals. The cited S239 is a weak source. |
| Capital: Constellation, 2026-10-27 | right | Up to USD 5 billion conditional commitment, Office of Energy Dominance Financing, eight plants, nearly 1.1 GW (energy.gov). |
| Capital: Vistra, 2026-10-05 | right | Up to USD 4.2 billion conditional commitment for Beaver Valley, Davis-Besse and Perry, 433 MW (Dow Jones via morningstar.com, 5 October 2026; ans.org article-8464). |
| Capital: NextEra, 2026-09-08 | right | Loan of up to USD 1.9 billion closed for Duane Arnold (energy.gov; utilitydive.com 829773). |
| Capital: Alva Energy, 2026-02-12 | right | USD 33 million, led by Playground Global. |

## What a principal would still want

- A chart of the niche itself: approved uprate MW per year, from the NRC table, against the roughly 30 expected applications by year, and the restart MW (Palisades about 800, Crane 835, Duane Arnold 615).
- The economics: cost per kW of an uprate, a restart and a new build, and who pays (hyperscaler PPAs, DOE loans covering up to 80 percent, state tariffs such as Georgia's NU-1).
- Where venture money can play: the vendor and engineering layer (Westinghouse, Framatome, GE Vernova, Sargent & Lundy, Curtiss-Wright) beside Alva, and whether NRC review capacity can absorb the coming applications.

## What is strong (keep it through any mend)

- The scope is sharp: the NRC's three uprate classes with their percentages, the three named restarts, and clear exclusions.
- Every company and capital row is right, with public and private status correct and conditional commitments kept distinct from closed loans. The Risks are specific, dated and sourced: the March 2027 PPA deadline, the chilled work environment, conditional loans, equipment lead times.
- It is current to the week: Palisades' Mode 5 on 30 November and the rule effective 3 December. Every trend figure equals the publisher's own value, checked against EIA MER Table 8.1 and the NRC list.
