# Verdict b: Geothermal power in the US, try 3 (run c930-geo-try3, built 2026-12-15T12:42:26Z)

NOT YET. Score 6 of 10 for "I would forward this to a partner".

Note on method: web search ran out after nine searches (the session's shared search budget). The rest of the checks were made by reading the report's own cited primary pages directly (SEC filings, DOE, ARPA-E, EIA Electric Power Monthly, Federal Register API, company sites). Anything marked "from knowledge" was not re-read today.

The report is close. Its company and capital rows are almost all right and sourced to primary documents, and its open questions are good. It is held back by one company with no status, a trend whose title its chart cannot show, a filler line where the stage should be, a mislabel in the Capital lead paragraph, and the year's biggest demand signal left out. Each is a small mend.

## The seven bar lines

| Bar line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Clear definition, in and out of scope, four sub-segments with sources. It is broad (a whole technology, incumbents and next generation together) but well bounded. |
| 2. Every trend: real number, real series, source | pass, narrowly | Every figure matches the listed values and EIA's Tables 1.1.A and 6.07.B (checked). But trend 3's title is about September 2026, which is not in its chart (that ends December 2025), and its Fact opens on a December comparison that fell. All three trends describe the old hydrothermal fleet only. |
| 3. Companies right, status, latest round | fail (one row) | Sage Geosystems has status "Not stated". Quaise's Series B has no lead named. Zanskar's "latest round" is a debt facility, not its Series C. Every other row checked is right. |
| 4. Last twelve months | pass | Ten events. All are real and correctly dated (eight checked against primary pages). Missing: the Fervo and Google Geothermal Framework Agreement of March 2026 (up to 3 GW through 2033), Sage's selection of Ormat's Blue Mountain (22 September 2026), and BLM lease sales. |
| 5. Open questions named | pass | Four real questions of this market, each with numbers: cost per kW, contracted against built, leased land against proven resource, and superhot feasibility. |
| 6. Neutral | pass | It states and compares. It picks no winner and recommends nothing. Fervo's "first" claim is attributed to Fervo. |
| 7. None of the forbidden items | fail (minor) | One filler sentence: "Stage: not clear from the sources." Found none of these: a market-report mill, pitchbook, a storage trend, a held-grid figure, a projection drawn as data. |

## Faults, most serious first

1. "Sage Geosystems | | Not stated | Enhanced geothermal developer | ... | not disclosed"
   - What is wrong: the bar requires each company's true status. Sage is a privately held Houston company (from knowledge; its homepage, S128, does not say so, and the tool read nothing else). "Not disclosed" for its round is doubtful: Sage announced a Series A in 2025 (from knowledge, about USD 17 million; not re-verified today). The row also omits Sage's best-known contract, its 2024 agreement with Meta for up to 150 MW (from knowledge).
   - Part of the tool at fault: search (it read only the homepage) and checks (a company row with no status should be refused, not printed).
   - Seriousness: blocks showing (it is the bar line 3 failure), though it is a small mend.

2. Trend 3: "Geothermal capacity factor rose in September 2026 against September 2025", with a Fact that opens "The capacity factor of US geothermal generators was 68.7% in December 2025, against 68.8% in December 2024".
   - What is wrong: the title is a single-month comparison, not a trend. The chart ends December 2025, so it cannot show the title. The Fact leads with a comparison that fell, so title and lead contradict each other on a first read.
   - What is true: EIA Table 6.07.B (release of 24 November 2026) shows the 2026 capacity factor above the same month of 2025 in eight of nine months, January to September. April is the exception (65.8% against 68.1%). September is 70.4% against 63.9%. The annual capacity factor fell from 76.0% in 2018 to 64.6% in 2024 and 65.9% in 2025. That ten-point decline since 2018 is the real trend in this series, and the report does not state it.
   - Part of the tool at fault: writer (title and lead order) and checks (a title must be a claim the chart's own values show).
   - Seriousness: should be mended (near blocking).

3. "Stage: not clear from the sources."
   - What is wrong: the line is filler. The next sentences give the stage plainly: hydrothermal is mature, EGS reached its first commercial operation on 30 September 2026, and superhot is at research selections.
   - Part of the tool at fault: writer.
   - Seriousness: should be mended (bar line 7).

4. "The largest financings from private investors are Fervo Energy's initial public offering of May 2026, approximately USD 2.174 billion gross, Ormat Technologies' share offering of December 2026 ..."
   - What is wrong: an IPO and a listed company's follow-on offering are public-market financings, not money from private investors. A partner reads this as a basic error.
   - Part of the tool at fault: writer.
   - Seriousness: should be mended.

5. Missing event: Fervo and Google's Geothermal Framework Agreement of March 2026, covering up to 3 GW through 2033.
   - What is true: Fervo's third-quarter release (S106, which the tool read) says the 600 MW expansion would be the first qualifying project under it.
   - Why it matters: the report gives only the 396 MW PPA and the 600 MW option. A principal would expect the framework among the year's events, because it is the largest demand signal in this niche.
   - Part of the tool at fault: writer (it had the source and left it out of "The last twelve months" and the Google row).
   - Seriousness: should be mended.

6. Quaise capital row: "Nabors Industries (USD 35 million of the round); other investors not named on the cited page".
   - What is wrong: the lead is missing.
   - What is true: Quaise's own release (17 November 2026) confirms USD 180 million closed in August 2026, including USD 35 million from Nabors. ThinkGeoEnergy (27 August 2026) confirms the final close. The first close of USD 134 million on 7 July 2026 was led by Prelude Ventures, with strategic investments from JERA and Idemitsu Kosan (this comes from the search summary of the 7 July 2026 coverage, Business Wire and Canary Media; I did not read those pages).
   - Part of the tool at fault: search (it stopped at one page).
   - Seriousness: should be mended.

7. Policy: "Sets 2026 inflation factor at 2.0570; section 45(b)(1) phaseout does not apply to geothermal electricity".
   - What is wrong: this is padding. The notice is real (Federal Register, 1 June 2026, IRS), but section 45 now matters only for plants begun before 2025. New geothermal plants claim 45Y or 48E, which the lead paragraph already covers. The BLM categorical exclusion (Federal Register, 28 April 2026) is real and useful.
   - Missing: BLM geothermal lease sales. Ormat's third-quarter release (S109) gives about 16,000 acres from Nevada's October 2026 sale and about 40,000 acres of BLM leases since January. Utah SB132 is named only inside a risk.
   - Part of the tool at fault: writer (selection) and search.
   - Seriousness: should be mended.

8. Zanskar company row: "Latest round: Development Capital Facility, USD 40 million, April 2026".
   - What is wrong: this is a revolving, non-recourse credit facility (S120). The latest equity round is the Series C of USD 115 million on 21 January 2026, led by Spring Lane Capital (S121; Axios and ThinkGeoEnergy agree). A reader scanning the column sees debt where equity is expected.
   - Part of the tool at fault: writer (pick the latest equity round for this column; debt goes to Capital).
   - Seriousness: should be mended.

9. Firm energy resource is defined as one that "typically has a capacity factor above 75%" [S101].
   - What is wrong: the report's own trend shows the US fleet at 63% to 70% monthly and 65.9% for 2025 (EIA). The tension is never addressed, and a partner will ask about it.
   - Part of the tool at fault: writer.
   - Seriousness: minor.

10. Calpine capital row: "50,000,000 newly issued Constellation Energy Corporation shares and USD 4.50 billion in cash minus Company Expenses".
    - What is wrong: the terms match the Constellation 8-K of 7 January 2026, but two things are missing. Calpine's debt stayed in place (the 8-K lists USD 5.05 billion of notes plus term loans). The acquisition was of a mostly gas-fired generator, of which The Geysers is a small part. Set among geothermal rounds, the row overstates geothermal money.
    - Part of the tool at fault: writer.
    - Seriousness: minor.

11. "Hydrothermal plants have run since 1982 at the CalEnergy plants in the Imperial Valley and since 1987 at Coso".
    - What is wrong: US geothermal power began at The Geysers in 1960 (from knowledge). Dating hydrothermal to 1982 understates its maturity, and the sentence leaves out the largest field, Calpine's 13 plants at The Geysers.
    - Part of the tool at fault: writer (it used only the dates its sources gave).
    - Seriousness: minor.

12. "ARPA-E selected eight SUPERHOT projects for up to a combined USD 30 million, and on 3 December 2026 Sage Geosystems announced its selection for an ARPA-E project".
    - What is wrong: ARPA-E's project descriptions (S126) name eight leads: Blade Energy Partners, Oak Ridge, USC, Oklahoma, Lawrence Livermore, XGS Energy, Pacific Northwest and Los Alamos. Together they total USD 30.0 million. Sage is not among them, so it is presumably a team member, and the sentence leaves its role unclear.
    - Part of the tool at fault: writer and checks.
    - Seriousness: minor.

13. Open question 2 counts "XGS Energy's 115 MW with California Community Power and 150 MW with Meta" among "contracts on record".
    - What is wrong: the CC Power deal is a GEODE development agreement (S129), not a PPA. The report should keep binding PPAs apart from development agreements.
    - Part of the tool at fault: writer.
    - Seriousness: minor.

14. Missing companies (weaknesses, not failures).
    - Meta: a buyer with two next-generation agreements (XGS, named in the report; Sage, from knowledge). It is absent from the buyers in the Companies intro and table, while Google and NV Energy are there.
    - Mazama Energy: a superhot EGS developer at Newberry, Oregon (from knowledge, not re-verified). It is the obvious second superhot name beside Quaise.
    - Part of the tool at fault: search.
    - Seriousness: minor.

15. Risk row 1, Not known: "Whether the Public Utilities Commission of Nevada has issued its order on the 2026 Joint Triennial Integrated Resource Plan".
    - What is wrong: by 15 December the PUCN docket should answer this. The tool did not look, and I could not check it either (search budget spent; the PUCN homepage shows nothing).
    - Part of the tool at fault: search.
    - Seriousness: minor.

16. Stilted or machine-made wording.
    - "the USD 514.3 million moved to plant" (accounting jargon).
    - "Status: Government" for a university.
    - "solid-state" is used for XGS but never defined among the sub-segments.
    - The Fervo IPO, Cape Station's commercial operation and Ormat's offering are each told three times (Capital paragraph, table, companies or timeline).
    - Trend 1 compares 2025 with 2015 without saying why that year.
    - Part of the tool at fault: writer.
    - Seriousness: minor.

## Company rows

- Ormat Technologies: right. NYSE: ORA, public. The offering of 8 December 2026 is confirmed by its 8-K and exhibit 99.2.
- Fervo Energy: right. Nasdaq: FRVO since May 2026. The IPO of 80,500,000 Class A shares at USD 27.00 included the full option (Baird deal card; Fervo's first-quarter release says gross USD 2.2 billion).
- Calpine: right. It has been a subsidiary since 7 January 2026 (Constellation 8-K), and it runs 13 plants at The Geysers (geysers.com).
- BHE Renewables: right. 10 plants in the Imperial Valley, 345 MW net, since 1982 (bherenewables.com).
- Atlantica Sustainable Infrastructure: right. Private, owned by ECP and co-investors since December 2024. Coso is 135 MW net, with offtakers "SCPPA & two CCAs" (atlantica.com).
- NV Energy: right. A Berkshire Hathaway Energy subsidiary, and the buyer under Zanskar's 100 MW PPA of 8 May 2026 (Zanskar's page).
- Google: right. A subsidiary of Alphabet. Fervo's 396 MW PPA of 1 September 2026, Quaise's 50 MW PPA of 17 November 2026, and its Series E investment are all confirmed. The row omits the March 2026 3 GW framework.
- Zanskar: right on status and on the facility. Its latest equity round is the Series C (see fault 8).
- XGS Energy: private, right. The ARPA-E USD 3,000,000 is right (S126). The round "not disclosed" could not be verified.
- Rodatherm: right. Series A of USD 38 million, led by Evok, announced 17 September 2025 (rodatherm.com/media).
- Quaise Energy: right on amount, month and Nabors. The lead is missing (see fault 6).
- Sage Geosystems: wrong (status "Not stated"; it is private). The Blue Mountain selection of 22 September 2026 and the ARPA-E announcement of 3 December 2026 match its homepage.
- Invenergy: right. Private, nearly 20 projects, more than 151,000 acres leased (Invenergy Q&A, 24 September 2026). The round could not be verified.
- University of Utah: right. Two DOE selections, up to USD 25 million and USD 9.7 million, with Ormat and SLB (@theU, 30 September 2026).

## Capital rows

- 2026-12-08 Ormat offering: right. 7,117,438 shares at USD 84.30, J.P. Morgan and Citigroup, closing on or about 10 December.
- 2026-11-12 XGS ARPA-E: right on amount and title. The date could not be verified (the ARPA-E news page body could not be read).
- 2026-09-21 University of Utah, Dixie Valley West: right.
- 2026-09-21 University of Utah, Cove Fort: right.
- 2026-08 Quaise Series B: right on amount, month and the Nabors USD 35 million. The lead is missing.
- 2026-05-14 Fervo IPO: right.
- 2026-04-16 Zanskar Development Capital Facility: right. USD 40 million, structured to USD 100 million, co-led by Just Climate and Spring Lane.
- 2026-03-18 Ormat convertible notes: right. USD 725 million plus USD 150 million, USD 853.6 million net, and USD 287.9 million to repurchase about USD 285.9 million of the 2027 notes.
- 2026-01-21 Zanskar Series C: right. USD 115 million, Spring Lane lead, with Obvious, Union Square and Lowercarbon. Munich Re Ventures is confirmed in the press.
- 2026-01-07 Calpine acquisition: right on terms. It omits the debt kept (see fault 10).
- 2025-12-10 Fervo Series E: right. USD 462 million, B Capital lead, and the named investors match Fervo's page.
- 2025-09-17 Rodatherm Series A: right.

## What a principal would still want

- Who owns the 2.7 GW in operation: capacity by owner (Calpine, Ormat, BHE, Coso and the rest). Today the report sizes the startups' contracts but not the incumbents' fleets.
- One series on the investable part of the market, for example next-generation MW under binding PPAs by year, BLM geothermal lease acreage and bids by sale, or days and cost per well.
- The capacity factor decline from 76.0% (2018) to 65.9% (2025) stated, with what EIA or the operators say about it.

## What is strong (keep it through the mend)

- The company and capital rows are nearly all right, dated, and sourced to SEC filings, DOE, ARPA-E and the companies' own releases. No listed company is given a venture round. No mill or pitchbook source appears.
- The open questions are the real ones, and each carries numbers: about USD 7,000 per kW at Cape Station (and the USD 514.3 million that is not its standalone cost), 1,054 MW under binding PPAs against 36 MW in operation, leases against proven resource, and superhot feasibility.
- The risks name concrete pending decisions with dates: the PUCN order, GeoBlocks 2 and 3 by 1 January 2027, selections that are not yet awards, the Dixie Valley PPA, and the SB132 approvals. The trend figures equal EIA's published values exactly.
