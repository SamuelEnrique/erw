# Verdict, reader A: Uranium and enrichment for US reactors (uranium_t2b.md)

**NOT YET. Score 6 out of 10.** It is dense, neutral and almost entirely from primary sources. It is held back by a price story that misleads on enrichment, an IPO in the niche that closed four days before the report was built and is missing from Capital and the year list, and several omissions that a principal who knows uranium would catch at once.

How this was checked: web search was refused (the session's shared allowance was spent), so I read the pages directly with read_page.py and the page fetcher: company newsrooms, SEC filings, EIA, NRC, DOE and Cameco. No search engine was used, so "could not verify" below means that no page I could open settled it.

## 1. The bar

| Line | Verdict | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Mine to enriched material, with clear exclusions and six sub-segments. Three grade definitions are weak (fault 7). |
| 2. Trends: number, real series, source | pass, with two mends | I recomputed every percentage from the listed values and all are right. No projection is drawn. But trend 3's title claims a share that its Fact never gives, and trend 4 is true and misleading (faults 1 and 5). |
| 3. Companies and capital | **fail** | Statuses are right. LIS Technologies' IPO and two 2026 placements are missing from Capital though the report cites the closing release; General Matter's round is "not disclosed" when about USD 50 million was reported; Quantum Leap's row is stale and wrongly says no round applies. |
| 4. Last twelve months | pass, weak | The events I opened are real and dated right. Missing: the LIS IPO, the fall in US uranium output in the third quarter, the Graham Act on Russia, the EXIM letters for General Matter. |
| 5. Open questions | pass | Specific to this market, each with figures. The best section of the report. |
| 6. Neutral | pass | No winner picked and nothing recommended. Company claims are attributed ("which it calls"). |
| 7. Forbidden things | **fail, narrowly, on filler only** | No mill, no pitchbook.com, no held-grid figure, no battery trend, no projection drawn as data. Filler is quoted in faults 7 and 8. |

## 2. Faults, most serious first

**1. The enrichment price trend misleads an investor.**
- Words: "The price paid for enrichment rose from its lowest year"; "USD 108.70 per SWU for the enrichment services they bought in 2025, up 11% from 2024 and down 21% from 2015."
- Wrong: this is what old contracts delivered, not the market. Nowhere does the report give a current SWU price or say that the average lags. A partner would conclude that enrichment is cheap and barely recovering, the opposite of why the capital is arriving.
- True: World Nuclear Association's enrichment page gives an average of USD 200 per SWU at the end of June 2026. Centrus's 10-Q for September 2026 (the report's own S13) says SWU prices have been driven "sharply higher" and that the average price billed "typically lags published price indicators by several years". The report explains this same lag for uranium in an open question, but not for SWU.
- Part at fault: search (no market SWU price sought); writer (no lag stated in the Fact); checks (a contract average should not stand alone as the price trend).
- Seriousness: blocks showing.

**2. The niche's IPO of last week is missing.**
- Words: LIS Technologies, "Public", "not applicable"; the Capital table has no LIS row, and neither does the year list.
- True: LIS sold 3,100,000 shares at USD 6.00 for USD 18.6 million gross. It began trading on Nasdaq on 16 December 2026 and closed on 17 December (closing release, the report's own S70). Its prospectus (S69) also gives private placements of about USD 17 million at USD 3.50 a share in January 2026 and about USD 7 million at USD 4.00 in March 2026.
- Part at fault: writer (it had both pages and used them only for the role text); checks (a company that became public inside the window should force a Capital row and a dated event).
- Seriousness: blocks showing. It is a venture-backed enrichment start-up going public, the one exit in the niche.

**3. US mining is described as growing while national output has just collapsed.**
- Words: "Mining is in production and growing from a small base: ... one conventional mill is processing ore in Utah."
- True: EIA's quarterly production report gives 243,673 pounds for the third quarter of 2026, down 78% from 1,087,504 in the second. It attributes the fall mainly to the White Mesa mill, which said it would stop processing in June to rebuild its ore inventory. (EIA also notes that it is reviewing this report's data.) The mill restarted in December 2026, so the sentence is true today, but the stop is never mentioned.
- Also: no trend measures US production at all, though mining is the first item in scope. All four trends come from one EIA purchases table.
- Part at fault: search (EIA's production series not used); writer.
- Seriousness: should be mended before showing.

**4. The Russian ban is never properly named, and this year's sanctions law is missing.**
- Words: "Low-enriched uranium from Russia enters the United States under waivers from the US Department of Energy".
- Wrong: the Policy section does not say what is being waived. The year list mentions "the ban on Russian enriched uranium" without its name or date.
- True (S13): the Prohibiting Russian Uranium Imports Act was enacted in May 2024 and took effect on 11 August 2024. Russia's own export decree now runs through 31 December 2027. The Lindsey O. Graham Sanctioning Russia and Iran Act was enacted on 18 September 2026 and mostly waived by executive order on 16 October 2026; it excludes uranium from duties of up to 500% but not the goods shipped with it.
- The slot went instead to Bears Ears, which appears in both Policy and Risks and matters far less.
- Part at fault: writer (all of it is in a source it cites); checks (the main law of the niche should be named).
- Seriousness: should be mended.

**5. Trend 3's title is not supported by its Fact.**
- Words: "Foreign-origin enrichment bought fell faster than all purchases, lowering its share". The Fact gives only the foreign figure: no total, no share.
- True: EIA's page (S31) gives 13 million SWU bought in 2025, 77% of it foreign, with Russia at 26%. The Russian share is the figure this niche turns on, and it is absent from the report.
- Titles 1 and 3 also read as near copies of each other.
- Part at fault: writer; checks (every claim in a title must have its number in the Fact).
- Seriousness: should be mended.

**6. Company rows stale or incomplete.**
- General Matter: "not disclosed". A Series A of about USD 50 million led by Founders Fund was reported in April 2025 (Wikipedia, citing Bloomberg; I could not open Bloomberg itself). Anti Fund's page, the report's own S52, lists its investment as "Invested 2026, Growth", which points to a later round. Also missing: the Hanford lease (4 February 2026) and the EXIM letters of interest for up to USD 4.2 billion of financing to supply Japan and South Korea (17 March 2026), both on General Matter's news page. The EXIM post is the report's own S42.
- Quantum Leap Energy: the row rests on a February 2026 release about a memorandum with Fermi America. The parent's September 2026 10-Q (S77) does not contain the word Fermi and says the company is pursuing uranium-235 enrichment in South Africa; in October 2026 it signed a binding agreement with Necsa for a HALEU venture there. "No round applies (a subsidiary)" is wrong: it issued USD 72.2 million of its own convertible notes in November 2025, and the parent still plans a separate listing.
- Part at fault: search (latest news per company); checks (a rule that a subsidiary has no round).
- Seriousness: should be mended.

**7. Grade definitions that define nothing.**
- "LEU+: Low-enriched uranium plus, a grade that Urenco USA first produced by the cylinder in 2026."
- "HALEU: High-assay low-enriched uranium, the grade that developers of advanced reactors have contracted to buy."
- "LEU: Low-enriched uranium, the enriched product sold to electric utilities for their reactors."
- True: S14 gives the numbers in one paragraph: LEU 3 to 5% uranium-235, LEU+ 5 to 10%, HALEU 10 to 20%. A partner new to the niche needs exactly this.
- Part at fault: writer; checks (a graded term needs its range).
- Seriousness: should be mended.

**8. Filler and stale words in Policy.**
- "why: It is a proposed rule, with comments due by 13 October 2026." This repeats the line above it, and the date passed ten weeks ago. It does not say why the rule matters to a mine.
- Section 232: "an update due within 180 days". That fell in July 2026. The report does not say whether an update came or that none was found.
- Part at fault: writer; checks (a deadline in the past must be resolved).
- Seriousness: should be mended.

**9. Commitments shown as money raised.**
- Words, Capital: "The largest private round below is DISA Uranium's: private placement, more than USD 150 million in December 2026"; the table says the same.
- True: USD 105 million closed on 19 August 2026 and the other USD 45 million or more is commitments (S73). The company row and the year list say so; Capital does not.
- "in the last USD 45 million" is also awkward English.
- Part at fault: writer; checks (consistency between sections). Seriousness: should be mended.

**10. Minor.**
- Trend 1's chart runs "2003 to 2025" with 2019, 2020 and 2022 missing, and nothing says so. (checks)
- FluxPoint "due in 2031": its own November 2026 release (S67) says 2030 to 2031; its site says 2031. (writer)
- Global Laser Enrichment's award is USD 28 million (DOE) or USD 28.5 million (Silex); its USD 98.9 million Kentucky incentive package (S23) is missing from Capital. (search)
- X-energy and Antares are named as HALEU buyers in Risks and Open questions but have no company row, while Oklo has one. X-energy is reported to have gone public on Nasdaq in April 2026. (writer)
- Kazatomprom is shown as Public with no word that the Kazakh state is its majority owner (from my own knowledge, not checked tonight). (writer)
- Centrus's customer contracts and commitments of USD 5.4 billion (S11) are the best evidence of demand and are not used. (writer)
- References: many titles are only a company's name twice ("ConverDyn: ConverDyn", "Cameco: Cameco"), which looks machine-made. An investor's home page (Anti Fund) is thin support for General Matter. No source is untrustworthy. (writer)

## 3. Company and capital rows

Capital:
- DISA Uranium, more than USD 150 million: right on names and dates; misleading, as commitments are not marked.
- Centrus offering, USD 500 million, 9 September 2026: right (10-Q).
- Fluxnium seed, USD 7 million, September 2026, Congruent lead: right (its release of 21 September).
- Westerman, USD 116 million, 19 October 2026: right (Centrus release).
- Centrus, General Matter and Orano task orders, USD 900 million each, 5 January 2026: right (DOE).
- Global Laser Enrichment, USD 28 million: right (DOE).
- Missing: LIS Technologies IPO (USD 18.6 million) and its two 2026 placements.

Companies:
- Centrus Energy: right (NYSE: LEU).
- Urenco USA: right (4.3 million SWU, one third of demand).
- Urenco: could not verify the ownership split on a page tonight; it agrees with what I know.
- Orano: right on Project IKE and the 12%; state ownership not re-read, agrees with what I know.
- Global Laser Enrichment: right (Silex 51%, Cameco 49%). NRC says the plant would also enrich uranium for fuel, which the row leaves out.
- General Matter: private, right; round wrong (see fault 6).
- LIS Technologies: right on status (Nasdaq: LIS); its IPO is left out.
- Quantum Leap Energy: subsidiary, right; role stale and round cell wrong (see fault 6).
- TENEX: right in substance (S13).
- Westerman Holdings: right.
- Solstice Advanced Materials: right on the plant and the settlement; listing not re-read.
- ConverDyn: right (50/50, its own page).
- FluxPoint Energy: right (seed closed, 10 November 2026, no amount given).
- Nucleon Fuel: right (its release of 16 October 2026).
- Uranium Energy Corp: right (NYSE American: UEC).
- Energy Fuels: status not re-read; role right; the mill's stop from June is left out.
- enCore Energy: right (Nasdaq: EU; 70% of Alta Mesa).
- Boss Energy: right (ASX: BOE; 30%).
- Ur-Energy: right (NYSE American: URG).
- Peninsula Energy: right (ASX: PEN).
- Cameco: not re-read beyond its price page and the 49%; agrees with what I know.
- Kazatomprom: right on the 20%; listing not re-read.
- DISA Uranium: right, and commitments are marked here.
- Fluxnium: right.
- Constellation Energy: listing right (Nasdaq: CEG); fleet figures could not be verified tonight.
- Oklo: right (NYSE: OKLO; up to five Auroras, from 2029).

No listed company is given a venture round.

## 4. What a principal would still want

- The market SWU price beside the contract average, and Russia's share of enrichment by year.
- US uranium production by quarter, and a table of planned US SWU by company, year and licence status against demand of about 13 million SWU.
- Who has venture money in this niche, how much and at what stage: the start-ups are the thinnest part of a report meant for venture investors.

## 5. What is strong (do not break it)

- The open questions and risks: specific, with figures and dates, and an honest "not known" column.
- The year list separates what is done from what is planned ("It is a target", "The licence is not issued"), nearly all from primary sources.
- Arithmetic and attribution: every trend percentage is right, and ownership of joint ventures and subsidiaries is handled well.
