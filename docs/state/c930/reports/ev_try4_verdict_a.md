# Verdict A: Public EV fast charging in the US (run c930-ev-try4)

NOT YET. Score 5 of 10 for "I would forward this to a partner".

Method note: the shared web search budget ran out after one search. The rest of the checking was done by reading the pages directly: the report's own SEC filings, AFDC pages, govinfo statute text, the court judgment, the CRS report, the NY Green Bank profile, Utility Dive, SC Commerce, and the company sites of IONNA, Electric Era, BTC Power, alpitronic, Revel and Voltera. Rows I could not check that way are marked "could not verify".

## The seven bar lines

| # | Bar line | Verdict | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | Pass | DC fast public ports, with the networks, the charger makers and the federal money. In and out of scope are clear. Two Terms are circular (NACS, NEVI). |
| 2 | Each trend has a real number, a real series and its source | Pass, weak | Both Facts match their values and AFDC's pages (82,021 and 5,689,100 checked). But there are only two trends, both from AFDC. Trend 2 counts vehicles, which its own Fact concedes ("a count of vehicles and not of charging"). Nothing covers use, price, power level or network share. |
| 3 | Companies right, true status, latest round | Fail | Revel is no longer an independent private company: it combined with Voltera in 2026 (EQT majority owner). Alpitronic Americas and BTC Power are left "Not stated". Walmart, ChargePoint, Mercedes-Benz, bp pulse and Rivian are absent. Tesla, the largest network, has no size figure. |
| 4 | Last twelve months stated, real, dated, the ones that matter | Fail (narrow) | All seven listed events are real and correctly dated. Missing: the Revel and Voltera combination (agreed 26 May 2026, done by 30 June 2026), Walmart's 100th fast charging site (August 2026), and the FY2027 budget request to cancel USD 4.2 billion of unobligated NEVI and CFI money. That last one is in S106, which the tool read. |
| 5 | Open questions named, real not generic | Pass, weak | Q1 (the pace after 30C ended) and Q3 (demand shifting as connectors converge on NACS) are real. Q2 is a data gap the report could half answer from its own two series. The sharpest real question, utilization and per-stall economics, is absent. |
| 6 | Neutral | Pass | It states and attributes throughout and picks no winner. |
| 7 | None of the forbidden items | Fail (minor, filler only) | There is no projection, market-report mill, pitchbook, battery title or held-grid figure. There are filler and restating sentences, quoted under fault 8. |

## Faults, most serious first

1. **Revel's row is out of date, and the combination is missing from the twelve months.**
   - Report: "Revel (Revel Transit, Inc.) | | Private | Charging network operator | The largest provider of public fast charging in New York City ... | not disclosed | 2025-02 | S118, S119".
   - What is true: Voltera and Revel announced "a definitive agreement to combine their businesses" on 26 May 2026. EQT becomes majority owner and Global Infrastructure Partners (part of BlackRock), Revel's existing lead sponsor, keeps a minority stake. The combined company operates as Voltera under Revel's CEO Frank Reig and focuses on fleet and autonomous vehicle charging.
   - Evidence: Voltera's post (volterapower.com/post/voltera-and-revel-announce-combination-to-create-scaled-ev-infrastructure-platform-for-fleet-and-autonomous-mobility). Revel's home page (gorevel.com) now reads "June 30th, 2026 Revel is now part of Voltera" and shows 100 live stalls and 260+ coming.
   - Further problems: the row's "As of" is February 2025, and it cites a 2019 Form D (S119). The Timing evidence leans on the same stale December 2024 facility.
   - At fault: search (it never read the company's own site or looked for 2026 news on a named company) and checks (no row with an "As of" more than twelve months old should pass without a fresh look).
   - Seriousness: blocks showing. A venture reviewer may know the deal, and it changes Revel's status and role in the niche.

2. **The headline trend hides the report's own sign of a slowdown.**
   - Report: "US public DC fast ports rose every year, most in the latest", and the Fact gives 82,021 ports on 15 December 2026.
   - What is true: 82,021 minus 68,599 is 13,422 ports added in 2026 up to 15 December. That is below 2025's 17,206 and about the same as 2024's 13,473. The late-December count may add a little, but the report holds both numbers and never says that 2026 looks unlikely to set a new record. Open question 1 asks about the second half of 2026 without saying so either.
   - At fault: writer.
   - Seriousness: should be mended. It is the one number a principal would want from this trend.

3. **The trends are thin for an investor.**
   - The issue: two trends, both from one publisher, a port count and a vehicle count. Nothing covers utilization, price per kWh, power level, network share (Tesla's share of US DC fast ports), or EV sales after the 30D credit ended.
   - Unused comparison: the two series are never compared. From the report's own values, battery EVs per public DC fast port were about 94 in 2023, 88 in 2024 and 83 in 2025 (58 in 2020). Ports are now outpacing the fleet, a real finding that the report leaves unsaid and turns into an open question instead.
   - At fault: search (for series beyond AFDC) and writer (the comparison).
   - Seriousness: should be mended. Together with fault 1, this is why the score is under 7.

4. **Sources in hand, their sharpest facts unused.**
   - From S106 (CRS R48996, read by the tool): the FY2027 budget request proposes cancelling USD 4.2 billion of unobligated NEVI and CFI funds. USD 1.4 billion of NEVI was obligated as of 31 December 2025, and an OMB directive reportedly withheld or cancelled USD 135 million of CFI grants to four states. None appears in Policy or Risks.
   - From S110 (EVgo's Q3 2026 release): stalls up 20% year on year but throughput up only 8%, revenue down 1%, and 2026 adjusted EBITDA guidance of USD -30 million to -15 million. The report gives the stalls and the GWh but not the comparison, which is the utilization signal an investor reads first.
   - From S115 (Utility Dive, 8 December 2026): Walmart "opened its 100th EV fast-charging site in August", and IONNA "is now the largest 400-kW charging operator in the U.S."
   - At fault: writer.
   - Seriousness: should be mended.

5. **Missing obvious companies.** Walmart (its own fast charging network, 100 sites by August 2026 per S115), ChargePoint (NYSE: CHPT), Mercedes-Benz High-Power Charging, bp pulse, Rivian Adventure Network, Voltera (now Revel's owner), and the larger charger makers (ABB E-mobility and others).
   - Tesla's row gives no size, so the reader cannot see that one network dominates the niche.
   - At fault: search.
   - Seriousness: should be mended. It is a weakness rather than a failure, since the niche can be understood without them, but a VC reader will notice.

6. **Two statuses left "Not stated".**
   - Report: "Alpitronic Americas, Inc. | | Not stated". The tool's own source S126 says Alpitronic's global headquarters are in Bolzano, Italy. It is the North American arm of alpitronic, a company founded in Bolzano in 2009 whose founders lead its board (alpitronic.it/en/about-us). The row should read "Subsidiary of alpitronic (Italy, not listed)".
   - Report: "BTC Power | | Not stated ... says it has the support of one of the world's largest utilities, which it does not name". BTC Power's own about page and its 2025 blog post (S125) name no owner. I could not verify the owner.
   - Quoting an unnamed backer from a self-promotional post ("A Financially Secure And Industry-Leading American EV Charger Manufacturer") is weak sourcing.
   - At fault: writer for Alpitronic, search for BTC Power.
   - Seriousness: should be mended.

7. **The Capital section has no venture money from the last twelve months.**
   - The only 2026 row is a take-private proposal placed in a "Round" column ("unsolicited, non-binding proposal ... 2.00 USD per share"), with no implied equity value. The rest are debt and a 2022 equity deal.
   - The Voltera and Revel combination is the obvious missing capital event (no amount disclosed). I could not run searches for 2026 equity rounds in DC fast charging, so I cannot name others.
   - At fault: search.
   - Seriousness: should be mended. For the VC customers this is the section they read first.

8. **Repetition, filler and machine-made phrasing.**
   - The Policy section's three bullets (30C, Consolidated Appropriations Act, court judgment) are repeated, longer, in "The last twelve months".
   - The Capital paragraph restates its table.
   - The Companies paragraph restates its table: "The companies are charging network operators (Tesla, EVgo, Electrify America, IONNA and Revel), makers of DC fast chargers (...) and EVgo's majority holder, LS Power."
   - Filler or stilted:
     - "a count of vehicles and not of charging"
     - "a count taken before the late-December count for 2026"
     - "NACS: the North American Charging Standard, a charging connector standard"
     - "NEVI Formula Program: a formula program to deploy publicly accessible EV charging infrastructure"
     - "debt and options to acquire securities, Form D exempt offering of USD 15,000,000 (date of first sale)"
     - "Electric Era's sale of USD 8,879,990 of debt and options"
   - The 30C bullet in the twelve months bolts EVgo's credit sale of 9 November onto the 30 June expiry.
   - Three units appear without being reconciled: AFDC ports, EVgo stalls and Electrify America "chargers".
   - At fault: writer.
   - Seriousness: should be mended (a partner would wince at the doubled policy list).

9. **Stale risk.**
   - Report: "Federal CFI grants are paused | ... as of 16 June 2026 | Whether FHWA has issued a notice of funding opportunity for that USD 700 million since 16 June 2026".
   - A risk six months old, whose "Not known" column is a search the tool did not make.
   - The Electrify America risk row also leaves out the article's own answer: the network plans to keep adding about 700 chargers and 140 stations a year in 2027 (S115), so the row reads more ominous than its source.
   - At fault: search (CFI), writer (Electrify America).
   - Seriousness: should be mended.

10. **Chart period labels.**
    - The values are dated 2014-01-01 to 2025-01-01, while the Fact says each is counted "near the end of December". A reader of the chart could take 2025-01-01 as January 2025.
    - At fault: checks.
    - Seriousness: minor.

11. **Kempower's row.**
    - Its "As of 2023-09-20" is three years old. Nothing since the Durham opening shows the maker is still active in the US.
    - At fault: checks (freshness).
    - Seriousness: minor.

## Company and capital rows

Companies:
- Tesla, Inc. (TSLA, Public): right (Nasdaq, well known; the 10-K was not re-read).
- EVgo Inc. (EVGO, Public): right. LS Power holds about 178 million Class A and B shares, about 56% of the voting securities, and the proposal was still pending (8-K exhibit and Q3 release of 9 November 2026).
- Electrify America LLC (Subsidiary): right. A privately held subsidiary of Volkswagen Group of America, with a Siemens board seat since 2022 (Utility Dive, 8 December 2026).
- IONNA (Private joint venture): right. It passed 180 sites and topped JD Power's 2026 EVX DC fast ranking (ionna.com, 30 September 2026).
- Revel (Private): wrong. Part of Voltera since 30 June 2026 (agreed 26 May 2026), with EQT as majority owner and GIP minority (volterapower.com; gorevel.com).
- Electric Era Technologies, Inc. (Private): right (Form D read; its press page shows no later round).
- Kempower (Nasdaq Helsinki: KEMPOWR, Public): right as far as I know (page not re-read); the "As of" date is stale.
- BTC Power (Not stated): could not verify the owner. Its own pages name none.
- Alpitronic Americas, Inc. (Not stated): incomplete. It is the North American arm of alpitronic of Bolzano, Italy (S126; alpitronic.it); the parent's ownership is not stated on its site.
- LS Power (Private): right (about 178 million shares, about 56%, per the proposal letter).

Capital:
- 2026-11-02, LS Power proposal at USD 2.00 a share: right (8-K, letter and press release read).
- 2025-08-08, Electric Era Form D, USD 8,879,990 sold of USD 15,000,000, 15 investors: right (Form D read).
- 2025-07-23, EVgo Voyager term loan, USD 225 million, SMBC administrative agent: right. The Q3 2026 10-Q shows a closing of 23 July 2025, plus a USD 75 million uncommitted incremental facility the row omits.
- 2024-12-27, Revel and NY Green Bank, up to USD 60 million, BlackRock Climate Infrastructure Fund as investor: right (NYGB transaction profile read).
- 2024-12-12, EVgo DOE loan guarantee, up to USD 1.248 billion: right. The guarantee agreement is dated 12 December 2024 per the 10-Q, and the amount is consistent with DOE's announced USD 1.25 billion.
- 2022-06-28, Electrify America, USD 450 million from VW and Siemens: right (well known; the Siemens release was not re-read).
- Missing row: Voltera and Revel combination, May 2026, EQT majority, no amount disclosed.

## What a principal would still want

- Economics: utilization per port or stall, price per kWh and margin. EVgo's own release shows throughput growing at less than half its stall growth.
- Shares and pace: Tesla's and the other networks' share of US DC fast ports, and whether 2026 additions fall below 2025's (the report's own numbers suggest so).
- The investable map: which private companies raised or were bought in 2026, from whom (the Voltera and Revel combination under EQT, Walmart's own build), and what happens to the remaining NEVI and CFI money under the FY2027 cancellation proposal.

## What is strong

- Every figure I checked matches its source exactly. That covers AFDC's 82,021 ports (updated 15 December 2026) and 5,689,100 battery EVs, and EVgo's Q3 (5,530 stalls, 160 added, 103 GWh, the USD 7.7 million credit sale). It also covers the LS Power letter, the Electric Era Form D, the Voyager loan, the NYGB profile, Alpitronic's USD 33.94 million plant, the 23 January 2026 judgment (20 states and DC) and P.L. 119-75's USD 503,756,000, USD 300 million and USD 75 million.
- Sourcing is primary (SEC filings, statute text, the court record, CRS, company and state releases), with no market-report mills, and the tone stays neutral throughout.
- The policy thread and the LS Power take-private are timely, precise and dated. A mend should keep them and change only their repetition.
