# Verdict A on tc_t2b.md: Time to connect new power plants to the grid

NOT YET. Score 5 out of 10 for "I would forward this to a partner".

How this was checked: web search was refused (the session's shared allowance was spent), so I read pages directly: company newsrooms, SEC filings, FERC, court, Texas commission and Energy Department documents, Berkeley Lab. Rows I could not settle that way are marked. No search means I could miss a newer round that a company does not post on its own page. The reference mismatch (fault 1) was found by a script that set every cited number beside the reference list of the same file. I judged the file, not the rendered page.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | The clock starts at the request and ends at commercial operation; scope in and out is clear. The body then drifts to large loads, transmission loans and offshore wind lawsuits. |
| 2. Trends: real number, real series, source | Fail | All arithmetic matches the listed values and the series fit the niche. But the source numbers in the Facts point to unrelated pages (fault 1), and the national title leans on a one-year dip that Berkeley Lab itself reads the other way (fault 4). |
| 3. Companies right, status and round | Fail | No wrong status or round found, and no listed company has a venture round. It fails because Critical Loop's role hides what it sells, GridUnity, the obvious missing name, is cited but never listed, and many rows cite other companies' pages. |
| 4. Last twelve months | Fail | The events checked are real and dated right. Two that matter most are missing: FERC's 18 June 2026 large load proceedings, and the new Act's section on generator interconnection queues. |
| 5. Open questions named | Pass, weak | They belong to this market. The first ignores the completion rate its own source gives; the second rests on a wrong comparison. |
| 6. Neutral | Pass | No winner, no recommendation. Vendor claims are mostly attributed. |
| 7. None of the banned things | Fail, narrowly | One filler sentence: "Stage: its parts stand at different stages." No projection drawn as data, no report mill, no pitchbook.com, no storage trend or title, no held grid's prices or market figures found. |

## 2. Faults, most serious first

1. **The citations point to the wrong sources across most of the report.** Blocks showing. Part at fault: checks (and the step that numbers and merges references).
   - Every number exists in the list, so a check for missing references passes, but the numbers were assigned from more than one list. Policy events and "The last twelve months" match. Scope, Trends, Risks, Open questions and the Stage evidence mostly do not. Capital and Companies rows often carry the right number plus one or more wrong ones.
   - Trend 1, "The median wait ... was 60.8 months ... [S31, E1]": S31 is RTO Insider on the SunZia wind project. Berkeley Lab is S34.
   - Trend 3, the ERCOT 1 MW rule "[S56, E3]": S56 is PJM's corporate disclosure statement. ERCOT is S60.
   - Policy lead, "The Southwest Power Pool's Consolidated Planning Process ... [S34]": S34 is Berkeley Lab. The Southwest Power Pool release is S37.
   - Capital, LineVision "S14, S17": S14 is Constellation's 10-Q. Emerald AI "S15, S18": S15 is an Energy Department grant release. AEP Texas "S22": a D.C. Circuit opinion. Piq Energy "S87, S88, S89": Smart Wires and TS Conductor.
   - Risks, PJM's interim plan "S10, S11": a Tapestry news story and a California ISO release.
   - Stage evidence, PJM's first cycle "[S53, S50]": S50 is a story on the Revolution Wind injunction.
   - A partner who clicks the first number in the first trend lands on a wind farm story. That ends trust in the document. If the rendered page renumbers correctly, this must be proved on the page itself before showing.

2. **The largest federal action of the year on connecting large loads is missing.** Should be mended (serious). Part: search, then writer.
   - On 18 June 2026 FERC opened Federal Power Act section 206 proceedings on large load and co-located load service in several grid operators' regions (EL26-67-000 for PJM, EL26-70-000 for MISO; Constellation's third-quarter 10-Q describes "a series of orders in the various RTOs"). The PJM order gives 60 days to show cause. The FERC chairman's concurrence calls it "historic action".
   - The report cites both orders (S35, S57) and the 10-Q (S14) but uses the orders only for a footnote and MISO's row. It states only "2026-04-16 FERC: FERC accepted in part PJM's filing".
   - Also absent, and in both 10-Qs it cites: PJM's one-time reliability backstop procurement, filed July 2026, accepted and suspended by FERC in September 2026.
   - PJM's first reformed cycle (3 August 2026) appears under Companies and Stage, not in the twelve-month list.

3. **The new Act's most relevant section is not mentioned.** Should be mended (serious). Part: writer.
   - The report gives only the consolidated planning rule: "the Act gives it 18 months from enactment to issue a rule".
   - Section 2110 of the enrolled bill, which the report cites as S6, is titled "Expediting generator interconnection queues". Within one year FERC must start a rulemaking to have transmission providers use computing technologies, "including artificial intelligence, machine learning, and automation", in processing interconnection requests. Section 2111 sets grid data duties for interconnection studies.
   - For an investor in study software, a third of this company table, that is the headline.

4. **"Median wait of new US power plants eased slightly from its high".** Should be mended. Part: writer and checks.
   - 60.82 against 62.71 is arithmetically right, but it is one year's 3 percent dip in a series that rose from 33.5 months in 2010. Berkeley Lab's own summary of the same data says "The time projects spend in queues before reaching COD is increasing."
   - Berkeley Lab limits the median to "the regions with available data". The Fact says "US generation projects" with no such limit.

5. **The question "How much of the capacity now waiting will be built?" is asked as if there were no evidence.** Should be mended. Part: writer.
   - The Berkeley Lab page the report cites answers with the base rate: 13 percent of capacity requested from 2000 to 2020 was operating by the end of 2025, 75 percent was withdrawn, 10 percent still active.
   - It also gives the year's real shift, left out here: active gas up 86 percent to 253 GW, solar down 19 percent, storage down 16 percent, wind down 19 percent, total queue down 10 percent, and 549 GW holding a draft or signed agreement but not operating. Trend 2 shows one all-technology total and hides this.

6. **Critical Loop: "Works to speed the connection of projects to the grid."** Should be mended. Part: writer and checks.
   - It says nothing usable and misleads. The company's release describes modular battery systems and software (its CLB-5100 is a 1 MW battery system) that supply industrial sites while they wait for utility upgrades. That is power for customers, not connection of new power plants.

7. **GridUnity is missing from Companies.** Should be mended. Part: search and checks.
   - Its software runs interconnection from application to commissioning. Its site names grid operators and utilities as users, and its press list includes a selection by ISO New England. The report cites a GridUnity page (S75) under study software and never names the firm.

8. **The tax credit comparison is wrong in kind.** Should be mended. Part: writer.
   - "A plant begun after 4 July 2026 must be in service by the end of 2027, a shorter time than the median wait from request to operation, so part of the queue may no longer pay."
   - The deadline runs from the start of construction; the median runs from the request. A plant that starts construction has usually finished most of that wait. Open question 2 repeats the slip.

9. **Capital does not agree with Companies.** Should be mended. Part: checks.
   - ThinkLabs AI's USD 28 million Series A is dated 2026 in Companies but absent from Capital, though larger than two rounds listed there. PowerGEM's May 2026 investment is also absent.
   - Piq Energy's investors are "not disclosed" in Capital and "Active Impact Investments, among others" in Companies.
   - The table mixes federal loans to transmission owners with venture rounds. By size it is a table about loans.

10. **Drift off the niche.** Should be mended. Part: search and writer.
    - Texas large loads take four of thirteen policy items, one risk, one open question and two of the twelve-month events. The scope says only the rules "beside new plants" are followed.
    - New England Clean Energy Connect, Revolution Wind and SunZia are project news. None says how long the project waited, which is the report's subject.

11. **Dangling superlatives.** Minor. Part: writer. "1.9 months shorter than in 2024, the highest of any year from 2004 to 2025" and "36.1% less than in 2023, the highest of any year" can be read as describing 2025.

12. **Stilted or thin wording.** Minor. Part: writer. "Stage: its parts stand at different stages."; "The largest private round below is Emerald AI's: Series A, USD 150 million ... among them." "The U.S. Department of Energy chose 31 projects": the release says it "announced its intention to help fund" them.

13. **References.** Minor. Part: checks. Titles such as "~* TEX>~ PUBL~ 4 Filing Receipt", "California ISO" and "U.S. Government Publishing Office" are scraped text, not titles. The sources themselves are ones a careful investor would trust. Numbers S28, S43, S48 and S52 are skipped.

Policy section: it helps. It is dated, linked and mostly primary. It would be better with fewer Texas load items and faults 2 and 3 mended.

## 3. Capital rows

| Row | Mark |
|---|---|
| Grid United, conditional commitment up to USD 2.8 billion, 17 November 2026 | Right (Energy Department release); wrong extra citation |
| LineVision, Series D, up to USD 37.5 million, 17 September 2026 | Right (company release says "up to"); wrong extra citation |
| Emerald AI, Series A, USD 150 million, 25 August 2026 | Round and valuation right (company site); the investor list I could not verify |
| AEP Texas, loan up to USD 3.26 billion, July 2026 | Right (Energy Department project page); wrong extra citation |
| Piq Energy, seed, USD 5 million, July 2026 | Right (company page, 8 July 2026); investors contradict the Companies row |
| Critical Loop, Series A, USD 26 million, 13 April 2026 | Right (company release) |

## 4. Company rows

| Row | Mark |
|---|---|
| PJM | Right on the August 2026 cycle (its release); ownership not checked |
| MISO | Status could not verify today; consistent with what I know |
| Southwest Power Pool | Status could not verify today; consistent with what I know |
| ERCOT | Status could not verify today; consistent with what I know |
| California ISO | Status could not verify today; consistent with what I know |
| AEP Texas | Right (Energy Department page; Latitude Media names American Electric Power as parent) |
| Pattern Energy | Could not verify today; consistent with what I know |
| Avangrid | Could not verify today (site did not answer); consistent with what I know |
| Pearl Street Technologies | Right ("a Part of Enverus"; 2000+ projects modeled) |
| Enverus | Blackstone ownership supported only by the title of the report's own S76; not opened |
| Tapestry | Google group confirmed on its site; the X label not checked |
| ThinkLabs AI | Right (USD 28 million Series A led by Energy Impact Partners); the lead and the month are not given |
| Piq Energy | Right; its news page also names CLAI Ventures as an investor |
| Nira Energy | Right (Energize Capital, 29 May 2025) |
| Paces | Right (24 July 2024 release; no later round on its news page) |
| Emerald AI | Round right; investor list could not verify |
| GridStrong | Right on the USD 10 million seed (17 September 2025, the latest on PR Newswire); investors not checked |
| Electric Power Engineers | Right (Berkshire Partners, 7 January 2025) |
| PowerGEM | Right (14 May 2026; TA Associates stays) |
| Siemens AG | Listing not checked today; consistent with what I know |
| GE Vernova | Listing not checked today; consistent with what I know. No exchange given, though Siemens has one |
| LineVision | Right |
| Heimdall Power | Right (July 2024; no later round on its news page) |
| Smart Wires | Round not opened; matches the title of the release cited |
| TS Conductor | Right (USD 60 million, 31 July 2024); no lead named |
| Splight | Right (USD 12.4 million, 26 August 2025, the latest on PR Newswire); investors not checked |
| Critical Loop | Round right; role uninformative and misleading (fault 6) |

## 5. What a principal would still want

- Where the months go: study, agreement, upgrades, construction. The report defines these stages and never times one of them.
- Completion and withdrawal rates, the mix by technology, and upgrade cost per kW.
- Who buys study software, at what price, and how the study vendors differ from each other.

## 6. What is strong

- The definition, scope and terms: clear, short and correct for the niche.
- Trend figures that match their series exactly, and three series that measure the subject.
- Primary, dated policy sources, and a company table with no wrong status or round found.
