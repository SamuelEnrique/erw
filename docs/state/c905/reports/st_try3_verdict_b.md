# Verdict: st_try3 (Battery storage in ERCOT, run 20261214T115114Z-a5ea06), second reader B

NOT YET, 5 out of 10.

Read on 14 December 2026, so the last twelve months run from December 2025 to 14 December 2026. Web search was available and I used about 35 searches and two page reads. I read no other file of the repository.

A note on bar line 7 before the table. Read literally, "a trend or title about batteries or storage" fails every line of this report, starting with its title. That rule was written for a niche where storage was the neighbouring subject. Here storage is the niche itself, so I have not counted it as a fault. I raise it so that whoever owns the brief can decide.

## The seven bar lines

| # | Line | Result | Reason |
|---|---|---|---|
| 1 | Niche defined sharply | pass | The definition, the in and out lists and the sub-segments are clear and specific to ERCOT. It leaks only through rows off the niche (Lydian's Utah battery, esVolta's SPP and MISO facility). |
| 2 | Every trend has a real number, chart and source | fail | The figures match the values listed and the series are real ERCOT and EIA data. But trends 3 and 4 measure a fall from January 2026, the Winter Storm Fern month, to August, which was higher than every month from February to July. The two trends are also the same measure split in two, trend 2 is a move of USD 0.5 per MW-hour, and day-ahead awards are presented as "revenue". |
| 3 | Companies right, true status, latest round | fail | No listed company is given a venture round. But Goshe is called private although the report's own source says Energy Vault acquired it. Greenflash's round, given in the report's own source, is marked "not confirmed". The Jupiter USD 536 million facility is counted again inside the USD 1.4 billion. Three capital rows say "not disclosed" for lenders their sources name. The largest owners of the fleet are missing. |
| 4 | What changed in the last twelve months | pass (with gaps) | Every dated event I checked is real and dated right. Missing: ERCOT Board approval of storage participation in DRRS on 8 December 2026 (NPRR1340), the PUCT storage-contracts rule in force on 4 November 2026, and the PUCT's approval of DRRS on 9 July 2026. |
| 5 | Open questions named | pass (weak) | Both questions belong to this market, not generic ones. But they are narrow, both concern rules, and the DRRS question rests on a misstatement: storage participation was not decided in June. The question of where merchant revenue bottoms out, the one an investor cares about most, is not asked. |
| 6 | Neutral | pass | The report states and compares, and picks no winner. |
| 7 | None of the forbidden items | pass (with notes) | No projection, no market-report mill, no pitchbook, no figure of a held grid (the Michigan and MISO mentions carry no figures). Two filler sentences: "The rows hold no public money." and "Stage: deploying at scale." |

## Faults, most serious first

1. **Trends 3 and 4 are measured from a storm month, and the "fall" reverses inside the window.**
   - Words: "Day-ahead revenue per MW of ERCOT's battery fleet in the month fell from January 2026 to August 2026" and "Day-ahead ancillary service revenue per MW ... fell from January 2026 to August 2026".
   - What is wrong: January 2026 was Winter Storm Fern, which the report itself records in its timeline. Modo calls January the high point of 2026 ($3.94/kW-month, driven by Fern). The listed values show total revenue at 446 in February and 1,018 in August, and ancillary revenue at 161 in February and 222 in August: both rose after February. So the titles describe a storm spike set against a normal month, not a trend.
   - Further problems: trend 4 is part of trend 3 (same table, same months, same baseline), so half of the four trends tell one story twice. Day-ahead awards after RTC+B are financial positions rather than earned revenue, so calling them "revenue" overstates what the series measures.
   - True: modoenergy.com/research/en/ercot-march-2026-bess-benchmark-batteries-fern-revenues; modoenergy.com/research/ercot-bess-battery-revenues-november-2026-benchmark-texas-arbitrage (June a record low of $1.11/kW-month).
   - Part at fault: writer (choice of base period), checks (no test that the base month is an outlier, or that a "fell" title holds across the window).
   - Severity: blocks showing.

2. **The capital section double counts Jupiter Power and calls its total a September round.**
   - Words: "Among the private rounds found are project financing of USD 1.4 billion for ten battery projects in Texas and Michigan by Jupiter Power in September 2026, and a USD 536 million senior secured facility for three Texas projects by Jupiter Power in July 2026." There are two separate rows for these.
   - What is wrong: the USD 536 million facility (Tidwell Prairie II, Bee Branch, Barton Branch; HSBC and SMBC) is one of the four transactions that make up the USD 1.4 billion. The four closed from April to July and were announced on 16 September. The USD 1.4 billion row also gives investors as "not disclosed", although the lenders were named: HSBC, SMBC, ING Capital and Societe Generale among them.
   - True: energy-storage.news/jupiter-power-closes-us1-4-billion-financing-for-10-us-bess-projects-totalling-3-8gwh/; pv-magazine-usa.com/2026/09/16/jupiter-power-secures-1-4-billion-in-financing-for-1-5-gw-energy-storage-portfolio/ (the report's own S27).
   - Part at fault: checks (no test for a round contained in another from the same company), writer.
   - Severity: blocks showing.

3. **Goshe's status contradicts the report's own source.**
   - Words: "Goshe Energy Storage | | Private | ... HoldCo debt facility, up to USD 40 million, May 2026, from S2G Investments".
   - What is wrong: BizWest (the report's S152) says Goshe Energy Storage LLC "has been acquired" by Energy Vault Holdings. The deal covers its 15 projects of more than 2.3 GW, and the Goshe team joined Energy Vault. The S2G USD 40 million commitment now supports Energy Vault's portfolio. The row's own words ("Energy Vault acquired Development Vault, LLC from Goshe") leave a reader unsure what was bought.
   - True: bizwest.com/2026/09/22/publicly-traded-california-firm-absorbing-boulders-goshe-energy-storage/; power-technology.com/news/energy-vault-acquires-over-2-3gw-bess-us/.
   - Part at fault: writer (status taken before the acquisition), checks (status not tested against a later acquisition event in the same report).
   - Severity: should be mended.

4. **Storage participation in DRRS is stated as decided in June. It was not, and the decisive step is missing.**
   - Words: "On 2 June 2026 the ERCOT Board of Directors adopted NOGRR283 and NPRR1309, creating the Dispatchable Reliability Reserve Service, a standing reserve with a four-hour duration in which energy storage resources may participate." The same claim appears in Terms, the timeline, Risks and the first open question.
   - What is wrong: storage participation is a separate rule, NPRR1340 ("DRRS Ancillary Service with Energy Storage Resource Participation"). TAC recommended it on 18 November and the ERCOT Board on 8 December 2026, and it awaits the PUCT. NPRR1309 was approved by the PUCT on 9 July 2026, with implementation slated for 2028. Neither date is given.
   - Why it matters: whether, and how, a fleet that is about 90% under 2.5 hours can earn in a four-hour product is the real DRRS question for this niche.
   - True: ercot.com/mktrules/issues/NPRR1340; ercot.com/files/docs/2026/05/24/15.1.2.3-ERCOT-Comments-on-NPRR1309.pdf.
   - Part at fault: search (did not find NPRR1340), writer.
   - Severity: should be mended.

5. **Lenders called "not disclosed" that the cited sources name.**
   - Words: the Red Egret row has "approximately 450 million USD | not disclosed"; the Lydian capital row has "689 million USD | not disclosed".
   - What is wrong: the report contradicts itself. The timeline names First Citizens Bank and Investec as leads, with Nord/LB and East West Bank, on Red Egret; Nuveen EIC gave the preferred equity. The Lydian company row says "arranged by CIBC and MUFG".
   - True: businesswire.com/news/home/20260521541432 (S15); businesswire.com/news/home/20260217761870.
   - Part at fault: writer (investor field not filled from the source), checks (no comparison between the rows and the timeline).
   - Severity: should be mended.

6. **The Lydian USD 689 million row is off the niche.**
   - Words: "2026-02 | Lydian Energy | Financing | 689 million USD".
   - What is wrong: the financing covers AC Ranch 1 (solar, New Mexico), Yellow Viking (solar, Texas) and Faraday BESS (battery, Utah). It holds no ERCOT battery, so it inflates the capital picture of this niche.
   - True: energy-storage.news/lydian-energy-secures-us689-million-for-three-us-bess-and-solar-projects/.
   - Part at fault: checks (scope test on a capital row). The esVolta USD 450 million corporate facility is a milder case: its stated use is expansion into SPP and MISO.
   - Severity: should be mended.

7. **Greenflash's latest round is marked "not confirmed" while the report's own source gives it.**
   - Words: "Greenflash Infrastructure | ... | not confirmed | 2026-01".
   - What is wrong: S90 is the October 2025 release on Project Soho's financing. That deal had debt led by Deutsche Bank, preferred equity from Acadia Infrastructure Capital and Wafra, and a sale of tax credits.
   - True: energy-storage.news/greenflash-infrastructure-secures-financing-for-texass-largest-standalone-bess/.
   - Part at fault: writer.
   - Severity: minor.

8. **The obvious owners are missing.**
   - What is wrong: the company table holds mostly mid-size independents that issued press releases. NextEra, Engie (Broad Reach Power), Tesla, Plus Power, Key Capture Energy and Vistra own a large share of the fleet and have no rows. Engie, Ørsted and Fluence are named in prose with no row. A principal mapping this market would expect the largest owners and optimizers.
   - Part at fault: search.
   - Severity: should be mended (a weakness, not a failure).

9. **Trend 2 is a weak choice and its comparison carries no information.**
   - Words: "USD 1.1 per MW-hour in September 2026, 30% lower than the USD 1.6 per MW-hour in September 2025. It was less than 1% of the highest monthly value, USD 3,809 per MW-hour in February 2021."
   - What is wrong: a fall of USD 0.5 between two near-zero months, set against Winter Storm Uri, tells an investor nothing. The real story in the same series is the collapse of ancillary prices as the fleet saturated them. The Fact also cites S7, a Winter Storm Fern article that bears on neither September figure.
   - Part at fault: writer (trend selection), checks (citation relevance).
   - Severity: should be mended.

10. **Missing events of the last twelve months.**
    - PUCT 16 TAC §25.58, "Contracts for Electric Energy Storage", in force on 4 November 2026. It lets ERCOT wires utilities contract with storage, a new offtake route squarely in this niche (ERCOT notice M-A112026-01).
    - ERCOT Board approval of NPRR1340 on 8 December 2026.
    - PUCT approval of DRRS on 9 July 2026.
    - Modo's record quarter: 2.2 GW reached operation in Q3 2026, while new queue entries fell to their lowest since 2020.
    - GridStor's February 2026 purchase of the Gunnar project from Balanced Rock Power.
    - Part at fault: search.
    - Severity: should be mended.

11. **Repetition and machine-made wording.**
    - DRRS is described five times (Terms, Policy, Risks, Open questions, timeline).
    - Red Egret is two timeline lines: the USD 225 million is part of the USD 450 million.
    - The Policy section is one sentence that repeats the timeline, so it pads rather than helps. A partner would ask why the §25.58 rule, FEOC and the tariff are not there.
    - Wording: "EsVolta" (twice); "ASDCs need not remain derived from the AORDC" (acronyms never expanded); "prices topped over $100 per megawatt per hour"; "The rows hold no public money."; the Companies paragraph with 36 citations.
    - Part at fault: writer.
    - Severity: should be mended.

12. **Weak sources for definitions.**
    - S44 is a software vendor's marketing blog (codibly.com) and is used for the definition and the "six products". S45 is a 2019 article. S47 is a Substack. S170 and S208 are LinkedIn pages. Trend 1's EIA figures cite Modo (S52, S55), whose own count differs (18.7 GW at end of September).
    - Part at fault: search (source ranking), checks (a Fact's citations should support its figures).
    - Severity: minor.

13. **Could not verify the PUCT action of 20 August 2026.**
    - Words: "The Public Utility Commission of Texas determined at its Open Meeting that ASDCs need not remain derived from the AORDC."
    - The ERCOT presentation for that meeting lists other items. The claim may sit in the ERCOT biennial report (S32), which I did not open.
    - Severity: minor, unverified.

## Company and capital rows

Companies:
- Spearmint Energy: right. Private; latest announced round is the USD 325 million facility of 23 June 2026 with the four lenders named (businesswire 20260623731064).
- esVolta: right. Private, owned by Generate Capital since 2022, which the report does not say; MUFG USD 126.1 million on 17 November 2026.
- Jupiter Power: right on status (private, owned by BlackRock funds; the owner is not named in the row). The round is presented as a September closing; it closed April to July and was announced on 16 September.
- GridStor: right. Private (a Goldman Sachs Asset Management portfolio company, not named); USD 120 million on 9 March 2026.
- Linea Energy: right. Debt led by NORD/LB with Texas Capital, preferred equity from DESRI, 1 October 2026, amounts not disclosed.
- Goshe Energy Storage: wrong. Acquired by Energy Vault in September 2026 (BizWest S152); not an independent private company today.
- Greenflash Infrastructure: wrong on latest round. Project Soho debt, preferred equity and tax credit sale, October 2025 (energy-storage.news).
- Lydian Energy: right on status (private, wholly owned by Excelsior Energy Capital Fund II) and on the round. The round is off the niche (Utah battery, Texas solar).
- B2U Storage Solutions: right. Private; Bexar Martinez in commercial operation on 9 September 2026.
- Energy Vault Holdings: right. NRGV, listed on NYSE; McMurtre 175 MW bought from Belltown Power on 24 March 2026.
- East Point Energy: right. A wholly owned Equinor company; Citrus Flatts, 3 September 2026, merchant.
- Hunt Energy Network: right. Part of Hunt Consolidated; Fort Duncan closed 24 February 2026; about 420 MW.
- Peregrine Energy Solutions: right. Mallard, 250 MW / 500 MWh, tolled to an unnamed Fortune 500 company, December 2025.

Capital:
- esVolta USD 126.1 million, MUFG, November 2026: right.
- esVolta USD 55.1 million tax equity, East West Bank, November 2026: right.
- Linea Energy, Mesa View, October 2026: right.
- Jupiter Power USD 1.4 billion, 16 September 2026: wrong in part. It is an aggregate of four deals closed April to July that includes the USD 536 million row; the lenders were disclosed.
- Jupiter Power USD 536 million, July 2026, HSBC and SMBC: right, but counted twice.
- Spearmint USD 325 million, 23 June 2026: right.
- esVolta up to USD 450 million, Nomura, 3 June 2026: right. Copenhagen Infrastructure Partners is the largest lender; the stated use is SPP and MISO expansion.
- Spearmint Red Egret about USD 450 million, May 2026: wrong in part. Investors were disclosed (First Citizens, Investec, Nord/LB, East West Bank, Nuveen).
- Goshe up to USD 40 million, S2G, May 2026: right as an event.
- esVolta Boxcar USD 139.6 million, MUFG, March 2026: right.
- GridStor Gunnar USD 120 million, NORD/LB and Siemens Financial Services, March 2026: right.
- Lydian USD 689 million, February 2026: wrong in part. Lenders were disclosed (CIBC, MUFG), and the deal is outside ERCOT storage.

## What a principal would still want

- Where merchant revenue sits on a full-year basis (Modo puts 2026 at about USD 24/kW-year through mid-August, against USD 193 in 2023), and what a toll is worth against it.
- Who owns and who optimizes the fleet: the top owners by MW, and the tolling counterparties.
- The duration shift: whether 4-hour products (DRRS, NPRR1340) and the new §25.58 utility contracts change what gets built.

## What is strong (keep it)

- The scope section: a tight definition with explicit exclusions and useful terms (RTC+B, WSL, tolling).
- The deal log: nearly every dated event and amount is real, dated right and tied to a primary release.
- Trend 1: an EIA series that truly measures the niche, with figures that match the values.
