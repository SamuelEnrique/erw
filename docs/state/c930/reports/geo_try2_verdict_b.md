# Verdict B: Geothermal power in the US (run c930-geo-try2)

NOT YET. Score 6 of 10 for "I would forward this to a partner".

How this was checked: the web search tool hit the session's search limit after one query, which confirmed the Fervo IPO pricing. Every other check was made by reading the pages directly: the report's cited pages (SEC filings, DOE, BLM, DOI, EIA, Canary Media, company releases) and the companies' own news pages (Fervo, Quaise, Atlantica, XGS, Rodatherm). Anything those pages did not settle is marked "could not verify". Facts taken from my own knowledge without a page are marked as such.

## The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Clear definition, four exclusions with reasons, five sub-segments; some "Terms" are defined only by one company's use of them |
| 2. Real number, real series, source | pass, weak | All three Facts match their values and the series are real EIA geothermal series for this niche. But all three describe the conventional fleet and say the same thing (flat), and none charts the next-generation activity the rest of the report is about |
| 3. Companies right, status, latest round | fail | Every round named is right and no listed company is given a venture round. But five rows give "Not stated" for a status that can be found (Atlantica, NV Energy, Invenergy, XGS, Rodatherm), a university is listed as a company, and Fervo's USD 462 million Series E of 10 December 2025 is missing |
| 4. Last twelve months | pass, with a gap | All ten events are real and correctly dated. Missing: Fervo's Series E (10 December 2025) |
| 5. Open questions | pass | Cost per kW, how much leased land proves usable, and superhot rock at scale are the real questions. The question about buyers rests on a premise the report itself contradicts |
| 6. Neutral | pass | States and compares; Fervo's "first" claim is credited to Fervo; no winner picked |
| 7. None of the forbidden items | fail, minor | No projection drawn as data, no market-report mill, no pitchbook, no storage trend or title, no figure from a held grid. One filler sentence: "Stage: not clear from the sources." |

## Faults, most serious first

1. **Fervo's last private round is missing.** The report says: "venture rounds went to Quaise Energy (USD 180 million, August 2026), Mazama Energy (USD 135 million, September 2026), Zanskar (USD 115 million, January 2026) and Sage Geosystems (over USD 97 million, January 2026)". The Capital table and "The last twelve months" also leave the round out.
   - What is true: Fervo announced an oversubscribed USD 462 million Series E, led by B Capital, on 10 December 2025 (fervoenergy.com/news). The 10-Q (S105) also mentions Series E-2 preferred shares. This was the largest private round in the niche in the window, and the last private price of the company that listed five months later. A venture investor would look for it first.
   - Part at fault: search (it did not reach the window's first weeks or the company's own news page). Checks should also ask: for a company that listed in the window, was its last private round looked for?
   - Severity: should be mended. Together with fault 2, it blocks showing.

2. **Five company rows say "Not stated" for a status that can be found.**
   - "Atlantica Sustainable Infrastructure | | Not stated": Energy Capital Partners and co-investors took it private in December 2024. Its own site (atlantica.com) speaks of its "private ownership" and shows the December 2024 court approval of the ECP acquisition. It was delisted from Nasdaq (AY).
   - "NV Energy | | Not stated": a subsidiary of Berkshire Hathaway Energy (my own knowledge, not looked up).
   - "Invenergy Geothermal Development | | Not stated": a unit of Invenergy, which is privately held. DOE lists it as Invenergy Geothermal Development LLC, Chicago (S119).
   - "XGS Energy | | Not stated" and "Rodatherm Energy | | Not stated": both are privately held, venture-backed developers as far as I know. I could not verify this or their latest rounds: the text of their sites showed neither.
   - Part at fault: search (the status lookup stops at the pages already cited). Checks should not let "Not stated" through for an entity that has a parent company or is plainly private.
   - Severity: should be mended. A partner would wince at "Not stated" beside NV Energy.

3. **A university is listed as a company.** The row reads "University of Utah | | Not stated | Research lead of field projects | ... | not disclosed".
   - What is wrong: a public university is not a company, and "Latest round: not disclosed" beside it is plainly machine-made. The row also misses the one fact that matters: the University runs Utah FORGE, DOE's field laboratory for enhanced geothermal (my own knowledge).
   - Part at fault: writer (its company classifier). Checks should refuse a row whose kind is a university or agency.
   - Severity: should be mended.

4. **The owners of the operating fleet are missing.** The Calpine row says only: "Constellation cites Calpine's natural gas and geothermal generation".
   - What is missing: the report never says that Calpine runs The Geysers, the largest geothermal complex in the US (my own knowledge, not checked here). Trend 1 gives California 68.6% of US geothermal generation, but the reader cannot connect that fleet to anyone who owns it.
   - Also missing: BHE Renewables (CalEnergy's Salton Sea plants), NV Energy's sister company. Its absence is a weakness, not a failure.
   - Part at fault: search and writer.
   - Severity: should be mended.

5. **The second open question contradicts the report.** It says: "the utility contracts on record are Southern California Edison's two with Fervo Energy, 320 MW in all, and NV Energy's with Ormat Technologies, which itself serves Google."
   - What the report itself says elsewhere: Coso's output is sold "to Silicon Valley Clean Energy, Central Coast Community Energy and the Southern California Public Power Authority under PPAs to 2036 and 2041", and the NV Energy row names "a 115 MW Fervo Energy PPA of June 2024".
   - The arithmetic also disagrees: Fervo's 1,054 MW of binding PPAs less Google's 396 MW leaves 658 MW contracted with buyers other than Google.
   - Part at fault: writer. Checks should compare sections for consistency.
   - Severity: should be mended.

6. **Three trends tell one story, and none is about what is moving.** The titles: "US geothermal generation rose slightly after falling from its peak", "US geothermal capacity in operation fell slightly after years of rises", "US geothermal capacity factor was flat on the year, below its peak".
   - Generation is capacity times capacity factor, so the three trends repeat each other: the conventional fleet is flat.
   - Trend 3 compares two single months ("68.7% in December 2025, against 68.8% in December 2024"), which is not a trend.
   - Trend 2's "fell slightly" rests on a change of 9.0 MW (0.3%), which is noise.
   - Everything a venture investor came for (contracts, leasing, capital, first commercial EGS) sits outside the Trends. The report's own sources hold chartable real figures: BLM lease receipts by sale (New Mexico USD 16.58 million in June, Utah USD 24.71 million in August, Nevada USD 4.83 million in October 2026), and Fervo's binding PPAs (658 MW at end of June, 1,054 MW at end of September).
   - Part at fault: writer (it chose the trends) and search (the ERW holds no series for the next-generation side).
   - Severity: should be mended.

7. **An unsupported superlative, and money credited to the wrong party.** The report says: "The largest public money of the year is two selections by the Department of Energy for award negotiations in September 2026: up to USD 35 million for Ormat Technologies with SLB and the University of Utah, and about USD 20.0 million for Fervo Energy."
   - Unsupported: DOE's release (S118) gives only the total, "up to $99 million for the first budget period", and its project page (S119) gives no amount for any project. The two figures come from Ormat's and Fervo's own releases, so "largest" cannot be known from these sources.
   - Credited to the wrong party: DOE names the University of Utah, not Ormat, as lead of both Dixie Valley West and Cove Fort (S119). Ormat's release (S106) says Ormat was selected "alongside SLB and the University of Utah".
   - Confusing wording: "public money" next to "public offering" invites a misreading.
   - Part at fault: writer. Checks should require a source for any superlative.
   - Severity: should be mended.

8. **A filler sentence that contradicts itself.** The Timing section opens: "Stage: not clear from the sources." The next sentences then state the stage of each segment (an established conventional fleet; enhanced geothermal at its first projects).
   - Part at fault: writer, and checks (this is a bar line 7 filler sentence).
   - Severity: minor, but it is on the forbidden list.

9. **One capital amount is given in shares, not dollars.** The row reads "Amount: 7,117,438 shares at USD 84.30 each". That is about USD 600.0 million (S109); every other row gives dollars.
   - Part at fault: writer. Severity: minor.

10. **The IPO underwriters are not named.** The row says "underwriters not named in the cited filing". That is true of the 8-K (S101), but the pricing release of 12 May 2026 on Fervo's news page and the prospectus do name them. The reader learns what the tool read, not the fact.
    - Part at fault: search. Severity: minor.

11. **Machine-made wording.**
    - General terms are defined by one company's use of them. "Clean Transition Tariff: NV Energy's tariff through which Ormat Technologies' portfolio power purchase agreement serving Google is enabled". "Section 6418 credit transfer: the route under which Fervo Energy has a binding agreement to transfer its projects' investment tax credits for cash proceeds".
    - A partner wants what these are. The Clean Transition Tariff lets a large customer pay, through its utility, for a specific clean resource; it was first used by Google with Fervo in 2024, which the report mentions elsewhere. Section 6418 lets a project owner sell its federal credits to an unrelated buyer.
    - Trend 2's "one plant's addition, not a national total" reads as a check's disclaimer written into the prose.
    - Part at fault: writer. Severity: minor.

12. **Ormat's convertible notes are shown as new money.** The table gives "about 853.6 million USD" as if all of it were new capital. The release (S110) says about USD 287.9 million of it goes to repurchase USD 285.9 million of Ormat's 2.50% notes due 2027, and USD 25 million to buy back stock.
    - Part at fault: writer. Severity: minor.

13. **The SLB row blurs two projects.** It reads: "Runs an EGS pilot with Ormat Technologies and partners in the Dixie Valley and Cove Fort selections". The Cove Fort selection is hydrothermal drilling of a thermal anomaly, not enhanced geothermal (S119; S106 says "hydrothermal development at Cove Fort").
    - Part at fault: writer. Severity: minor.

14. **The Policy section is accurate but thin.** The 45Y paragraph matches Public Law 119-21 as I know it, and it is the one policy fact a geothermal investor most needs: geothermal keeps the credit that wind and solar lose. But it does not say that the investment credit (48E), which Fervo is transferring according to the report's own Terms, follows the same schedule. It also does not say what any of this means for the niche.
    - I could not verify the Federal Register item (a categorical exclusion for geothermal exploration): the site redirected the request to an unblock page.
    - Part at fault: writer. Severity: minor. The section helps; it does not pad.

15. **Trend 3's cited values are hidden.** The file elides the values from 2023-07 to 2024-12 ("...: ..."). The Fact's figures for November 2023 (73.7%), July 2024 (60.4%) and December 2024 (68.8%) therefore cannot be checked against the values shown.
    - Part at fault: checks (the reader's file should show every value the Fact cites). Severity: minor.

16. **Ormat's row leaves out its own plants.** It gives "has engineered, made or installed about 3,600 MW of plants", which counts plants built for others. Ormat's own generating portfolio is 1,853 MW (S106), and that is the figure an investor wants.
    - Part at fault: writer. Severity: minor.

## Company rows

- Fervo Energy, Nasdaq: FRVO, Public: right. IPO completed 14 May 2026 (S101); Nasdaq debut 13 May 2026 (Axios, Renaissance Capital).
- Ormat Technologies, NYSE: ORA, Public: right (S109).
- Calpine, Subsidiary: right. Owned by Constellation since 7 January 2026, bought from Energy Capital Partners (Constellation release, S116). Its role leaves out The Geysers.
- Atlantica Sustainable Infrastructure, "Not stated": wrong. It has been privately held by Energy Capital Partners and co-investors since December 2024 (atlantica.com).
- Quaise Energy, Private, Series B USD 180 million, August 2026, Nabors USD 35 million: right (Quaise release S111; Nabors 8-K S112 of 27 August 2026). Could not verify who led the round.
- Mazama Energy, Private, Series B USD 135 million, September 2026, led by Centaurus Capital and Doerr Capital: right (Canary Media, S115).
- Sage Geosystems, Private, Series B over USD 97 million, January 2026, co-led by Ormat and Carbon Direct Capital: right (S113).
- Zanskar, Private, Series C USD 115 million, January 2026, led by Spring Lane Capital: right (S114).
- XGS Energy, "Not stated": could not verify. Privately held as far as I know; its latest round was not found.
- Rodatherm Energy, "Not stated": could not verify. Privately held as far as I know; its round was not found.
- Invenergy Geothermal Development, "Not stated": wrong. It is a unit of Invenergy, which is privately held.
- University of Utah, "Not stated": wrong kind. It is a public university, not a company.
- SLB, NYSE: SLB, Public: right. Its role blurs Cove Fort (hydrothermal) with the EGS pilots.
- Nabors Industries, NYSE: NBR, Public: right. It holds an exclusive drilling arrangement and its PACE-B rig is drilling at Project Obsidian (S112).
- Google, Subsidiary of Alphabet: right. It buys 396 MW from Fervo under a 15-year take-or-pay contract (S104) and 50 MW from Quaise (S111).
- Meta Platforms, Nasdaq: META, Public: right. Its 150 MW deal with Sage is confirmed by EIA (S124).
- NV Energy, "Not stated": wrong. It is a subsidiary of Berkshire Hathaway Energy.
- Southern California Edison, Subsidiary of Edison International: right. Its two PPAs with Fervo total 320 MW (S124).

## Capital rows

- 2026-12-08, Ormat public offering, 7,117,438 shares at USD 84.30: right (S109). That is about USD 600.0 million; J.P. Morgan and Citigroup were joint book-running managers.
- 2026-09-21, Fervo, two DOE selections, about USD 20.0 million: right (S104: "two potential awards ... totaling approximately $20.0 million"). DOE's page (S119) lists the Elmore County, Idaho field test and the Humboldt County, Nevada appraisal.
- 2026-09-21, Ormat with SLB and the University of Utah, up to USD 35 million: right as Ormat states it (S106). DOE names the University of Utah as lead.
- 2026-09-17, Mazama Series B, USD 135 million: right (S115).
- 2026-08, Quaise Series B, USD 180 million: right (S111, S112). Nabors invested on 27 August.
- 2026-05-14, Fervo IPO, about USD 2.174 billion: right (S101). That is 80,500,000 shares, including the underwriters' full option of 10,500,000, at USD 27.00. The IPO priced on 12 May at 70,000,000 shares, about USD 1.89 billion before the option.
- 2026-03-18, Ormat convertible notes, about USD 853.6 million net: right (S110). The refinancing share is not stated.
- 2026-03-06, Granite Credit Agreement, about USD 421.4 million: right (S105). Fervo announced it on 19 March 2026, naming Barclays, BBVA, HSBC, MUFG, RBC and Societe Generale as coordinating lead arrangers.
- 2026-01-23, Zanskar Series C, USD 115 million: right (S114).
- 2026-01-21, Sage Series B, over USD 97 million: right (S113).
- Missing row: 2025-12-10, Fervo Energy Series E, USD 462 million, led by B Capital (fervoenergy.com/news).

All ten events under "The last twelve months" match their sources and dates:
- Coso purchase, 30 November 2026, USD 340 million, 105 MW average net output
- Quaise and Google, 17 November 2026
- Cape Station commercial operation, 30 September 2026, after grid sync on 24 September
- Google 396 MW, 1 September 2026
- Utah lease sale, 19 August 2026, USD 24,706,280
- New Mexico lease sale, 16 June 2026, USD 16,581,926
- Fervo IPO, 14 May 2026
- Granite credit agreement, 6 March 2026
- Ormat and NV Energy, 17 February 2026
- Constellation and Calpine, 7 January 2026

## What a principal would still want

1. Who owns the operating US fleet (Calpine's Geysers, BHE's Salton Sea plants, Ormat's US plants) and who buys its output, so that the flat fleet numbers mean something.
2. The next-generation pipeline in one table: contracted MW, buyer, first power date and cost per kW. The figures are in the report's own sources: Fervo's 1,054 MW binding, and its "approximately $7,000 per kilowatt" for GeoBlocks 1 to 3 against its USD 5,500 target (S104); Google 396 MW, Quaise 50 MW, Sage 150 MW, XGS 150 MW, Ormat 150 MW.
3. Prices: the Series E price that Fervo's IPO followed, the IPO valuation, and PPA prices where they are disclosed.

## What is strong (keep it through the mend)

1. Accuracy and sourcing: every event and every capital row I checked matches its primary source. Nearly every reference is an SEC filing or a DOE, BLM, DOI or EIA page.
2. The Risks table is specific, and each row says what is not known: the Phase II delivery renegotiation, DOE selections still unfunded on 30 September, the Nevada commission's approval, the Puna hurricane outage (confirmed in S106), and the approvals Coso needs.
3. Open questions 1, 3 and 4 (cost per kW, how much leased land proves usable, superhot rock at scale) are the real questions of this market, and each is tied to a number.
