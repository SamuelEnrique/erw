# Verdict: rng_t4b, reader A (21 December 2026)

**1. NOT YET. Score 6 of 10.** The company and deal rows are the best part and almost all hold. The analysis around them has errors an RNG investor would catch: a national count that includes imports, a cost claim that runs the wrong way, and the central question left open although the report's own numbers largely answer it.

How I checked: all 108 cited web pages opened with `read_page.py`, and the rows and main figures searched for in them. Beyond the citations: SEC filing lists for Montauk, OPAL, Aemetis, Clean Energy and HASI, EPA's monthly RIN file, the Federal Register, trade and company newsrooms. Web search answered two queries, then its shared allowance was spent, so "missing" below means missing from pages I could open.

## 2. The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche | pass | Sharp scope, sensible exclusions, plain terms. |
| 2. Trends | fail | Three real series, all relevant. But Trend 2's Fact says "The United States generated" for a count that includes imports, and Trend 1's direction depends on the week it ends on. |
| 3. Companies | pass, with a gap | No status found wrong. Sagepoint Energy's USD 85 million financing of February 2026 is missing from its row and from Capital. |
| 4. Last twelve months | pass, weak | Events are real and dated right. The Sagepoint and BerQ/Sevana deals and OPAL's covenant cure are absent, while a USD 19,564 share purchase has its own entry. |
| 5. Open questions | pass, with a fault | Specific to this market. The second one is posed without the arithmetic the report already holds. |
| 6. Neutral | pass | No pick, no recommendation. |
| 7. Banned items | pass | No mill, no pitchbook, no battery trend, no held grid, no projection drawn as data. I found no pure filler sentence. |

## 3. Faults, most serious first

**F1. The D3 balance is left open when the report's own figures nearly settle it.** Blocks showing.
- Words: "Will the D3 RINs of 2026 that can be used cover the year's requirement, and what happens to their price if they do not?"
- Problem: Trend 2 gives 1,268,669,745 RINs for January to October, 93% of the 1.36 billion requirement, at about 137 million a month. Two more such months give about 1.54 billion (my arithmetic, not a published figure). Taking off the 69.5 million already retired for other uses, and more to come, still leaves a total above 1.36 billion. The report never sets these numbers side by side, and frames only the shortage case. The surplus case is the one that bears on price.
- At fault: writer (no supply against requirement comparison); checks (an open question should be tested against the report's own figures).

**F2. OPAL's cost claim misleads.** Blocks showing.
- Words: "OPAL Fuels names the credit as the main reason its cost of making RNG fell in 2026"
- True: OPAL changed its accounting in the third quarter so that 45Z credits are booked as a reduction of cost of sales. Over nine months cost of sales fell USD 13.7 million with USD 18 million of 45Z in it; in the quarter it fell USD 4.3 million with USD 7.9 million of 45Z in it. Before the credit, cost rose. The filing names higher maintenance and O&M.
- Page: OPAL 10-Q, 30 September 2026 (S24).
- At fault: writer; checks (a cost change caused by an accounting change).

**F3. "The United States generated" is wrong, and the report contradicts itself.** Blocks showing (a one-line mend).
- Words: "The United States generated 136,750,637 cellulosic (D3) RINs in October 2026 ... and 1,268,669,745 from January to October 2026"; later "1,244,390,333 from fuel made in the United States and 46,387,054 from imports".
- True: the monthly series is the total under the program, imports included. US-made fuel for the whole file to November is 1,244 million, less than the ten-month figure credited to the United States. EPA's monthly file sums to exactly the 1,290,777,387 total.
- Pages: S12; https://www.epa.gov/system/files/other-files/2026-12/rindata-nov2026.csv
- At fault: writer and the series label (the chart title says "United States" too); checks (two totals for one thing).

**F4. A partial November is not disclosed.** Should be mended.
- Words: "EPA counted 1,290,777,387 cellulosic (D3) RINs generated in 2026, in its file of November 2026"
- True: that total holds only 22,107,642 RINs for November, against about 137 million in October. A reader who subtracts Trend 2 from it sees a collapse. Page: rindata-nov2026.csv, as above.
- At fault: writer; checks.

**F5. Trend 1 is an endpoint, not a trend, and other passages point the other way.** Should be mended.
- Words: "The D3 credit's price is below its level of a year before" (2.28 against 2.39, down 5%).
- Problem: Timing says the index averaged USD 2.47 in the third quarter against USD 2.19, up 13%. The listed values were 2.42 to 2.44 in September. WM's realised price fell (2.32 against 2.56) while Montauk's rose (2.58 against 2.29) in the same quarter. None of this is reconciled. The real shape is a rise into the third quarter and a fall after it.
- At fault: writer (single-week comparison); checks (title against the report's other price statements).

**F6. Sagepoint Energy's USD 85 million senior secured financing is missing.** Should be mended.
- Words: the Sagepoint row says "no round applies (owned by funds)".
- True: Power Sustainable Infrastructure Credit announced it on 24 February 2026, for the landfill RNG platform. The report carries the same lender's two other RNG loans, and gives Novilla's as a "latest round", so the rule is also applied unevenly.
- Page: https://powersustainable.com/en/news/power-sustainable-infrastructure-credit-closes-senior-secured-financing-for-sagepoint-energy-landfill-rng-platform/
- At fault: search (the lender's newsroom was cited but not swept); checks (owned-by-funds companies skip the financing field).

**F7. Listed-company distress is understated.** Should be mended.
- Words: "Two listed producers have reported strain on their debt"
- True: OPAL Fuels put about USD 8.0 million into its borrower on 30 May 2026 to keep it within covenants (S24; it was in compliance at 30 September). The report shows OPAL trading at USD 0.60 to 0.85 on 14 December and draws nothing from it. Montauk's chief financial officer gave notice on 15 November, the day before the late 10-Q, and was replaced on 9 December (8-Ks of 16 November and 3 December); this is absent.
- At fault: search and writer.

**F8. California's 2040 limit is understated.** Should be mended.
- Words: "a project that breaks ground after 31 December 2029 earns them only until 31 December 2040", of avoided-methane credits, and "Dairy and swine RNG loses its extra California income".
- True: section (g) of the cited text also makes such projects' bio-CNG and bio-LNG used in CNG vehicles ineligible for any LCFS credit after that date. It is not limited to manure, so landfill RNG is caught.
- Page: S130, subsection (g), beginning "For projects that break ground after December 31, 2029".
- At fault: writer (read one clause, missed the other).

**F9. The 2025 non-transport figure is out of date against the report's own source.** Should be mended.
- Words: "rose from 0.4 million in 2024 to 74.5 million in 2025" (in Policy and in Risks, where S14 is cited).
- True: 74.5 million is the rule's figure (S69). EPA's November 2026 file (S14) now shows 80,767,594 for 2025. In Policy, S18 is cited too, and I did not find the figure there.
- At fault: checks (figure against every source cited for it).

**F10. The binding constraint has no number.** Should be mended.
- The report says vehicle demand is the limit, then offers only "four trucks". The cited EPA analysis (S86, Table 2.1.2.1-1) has California at 370.6 of 374.4 million gallons renewable in 2024, 99%. That is the most useful fact available and it is not used.
- At fault: search and writer.

**F11. BerQ's purchase is in its company row but not in Capital or the last twelve months.** Minor.
- On 6 October 2026 it bought a portfolio from Sevana Bioenergy: Rialto (up to 1 million MMBtu a year) and development projects in Idaho, California and Kansas. Its 19 November joint venture with PSI Fuels to fund CNG stations is also absent, though the cited page (S16) carries that headline. At fault: writer.

**F12. Smaller points.** Minor.
- "DTE expects the sale to close in the first half of 2027": the press release (S29) says so; the 8-K (S28) says "mid-2027". Both are cited, only one reported.
- "2,970,672,573 USD" in a table where every other amount is in millions reads as machine-made.
- "The largest deal below" leads Capital with a business that is only partly RNG.
- "Fortistar ... bought 28,281 of OPAL's Class A shares" is a USD 19,564 trade placed second in the year's events.
- Viridi's tax credit sale of 14 January 2026 is missing though other companies' tax credit sales are listed.
- The House vote is cited to a rolling news page (S2), which will soon stop showing it.

## 4. Rows

Capital:
- Laurel Ridge, Peaks Renewables: right (S8).
- DTE Vantage: right (S28); not only RNG, as it says.
- Gevo, USD 70 million: right (S37); contracted sales of 2026 credits, from ethanol as well as RNG, which the row does not say.
- Clean Energy, USD 30.7 million: right (S39).
- Generate Upcycle to Vanguard: right (S41, S42).
- Sagepoint Logistics: right (S48).
- Novilla, USD 45 million: right (S52).
- Pine Creek and Constellation: right (S58).
- Neogenyx, USD 400.0 million for 30%: right (S60).
- Air Liquide biogas to Mobius: right (S62).
- Divert Series C, April 2026: right (S66).
- OPAL, USD 100 million master agreement: right (S46).
- Viridi Marathon, HASI: right (S73).
- Montauk, up to USD 200.0 million: right (S74).
- OPAL, USD 180 million preferred: right (S75); USD 120 million was issued at closing, not stated.
- Divert, January 2026: right (S84).
- Missing: Sagepoint Energy, USD 85 million, February 2026; BerQ and Sevana, October 2026.

Companies, right on the pages cited (status, owner, and round where given):
- OPAL Fuels, Clean Energy Fuels, Montauk, Aemetis, WM, Archaea Energy: right.
- Ameresco, Kinder Morgan, Republic Services, Chevron, TotalEnergies, Shell, Cummins, GFL, HASI, Constellation, Gevo: right.
- MBL Bioenergy, CE bp Renew, UGI Energy Services, CalBioGas Hilmar, Neogenyx, Aurum Renewables: right.
- BerQ RNG, Novilla, Vanguard, Mobius, Viridi, Terreva, U.S. Energy, Pine Creek, Divert, DTE Vantage, Peaks: right.
- Waga Energy: right (listed in Paris, EQT 85.88%).
- Amp Americas: right (USD 400 million, 2023).
- Vision RNG: right (backed by Vision Ridge Partners).
- Maas Energy Works: right (family-owned, by its press kit, S123).
- Anew Climate: right by its home page; its About page names the owner TPG Rise Climate, not "TPG Rise Fund".
- CalBio: right. Owners as of July 2024 (S89); a 10% interest for USD 150 million, closed 21 December 2022, with an option on more (S90).
- Sagepoint Energy: status and owners right; latest financing wrong by omission (F6).

Could not verify: the year-before and low figures in Trends 1 and 3 (USD 2.39, 3.30, 58.02, 46.54), because the file elides those weeks. The latest LCFS value, USD 90.93, is right (S6).

## 5. What a principal would still want

1. D3 supply against requirement for 2026 and 2027 in one table, with what the 2025 waiver credit price of USD 1.91 implies for the credit's ceiling.
2. Revenue per MMBtu by feedstock (gas, D3, LCFS, 45Z) for landfill, dairy and food waste.
3. Anything venture-stage. Forty-one rows are developers, majors and funds. The trade press alone gives Emvolon (USD 22 million Series A, 27 October 2026, methane-rich waste gas to liquid fuels) and LoCI Controls (landfill gas optimisation).

## 6. What is strong (do not break it)

1. Company and deal rows: primary sources, correct status, joint ventures and owners separated properly.
2. Policy is dated, sourced and specific to D3, 45Z and LCFS. The Federal Register shows no final 45Z rule since 1 September 2026, as the report says.
3. Risks each carry a figure and a named unknown, and the tone stays neutral.
