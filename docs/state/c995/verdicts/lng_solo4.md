# Verdict: US LNG export terminals (lng_m), read alone, reader solo 4

Read 22 December 2026. Web: 16 searches were performed, then the shared allowance ran out (4 further searches refused). After that I read pages directly: 34 distinct pages (company newsrooms, SEC filings, EIA, DOE, the European Commission, trade press), 9 of them with `read_page.py`; 5 more refused or were missing (xrg.com, gasworld.com, whitecase.com, ferc.gov with 403; one FactSet address with 404). Where a row below says "known", it rests on what I knew before today and was not read again.

## 1. The line

**SHOW, 7 out of 10.** I would forward it to a partner. It is not an 8: three things in it would be caught by a paying investor who follows this market (an agreements list that misses agreements its own sources hold, a statement about loan margins that its own cited filing contradicts, and a cost per tonne that counts a transfer between two phases as building cost).

## 2. The seven bar lines

| Bar line | Pass or fail | Reason |
|---|---|---|
| 1. Niche defined sharply | Pass | Steps table, terms, units with both conversions, and a clear out of scope list (ships, Canada, Mexico, small scale). |
| 2. Every trend has a real number, a real series and its source | Pass | Three tables of historic values from EIA and IMF with retrieval times; every prose figure I recomputed equals the table (17.34, 15.09, 84%, 7.23, 10.78, 6.08, 41.2%, 29.1%, 70.3%, 99.3%). The series measure what the words say, and the report says what each does not show. |
| 3. Companies right, with status and latest round | Pass | 49 rows: none found wrong on status; no listed company given a venture round. Weak points: TotalEnergies shown as New York only; Commonwealth's private financiers not named; several ownership splits could not be verified. |
| 4. The last twelve months | Pass, with gaps | Every event I checked is real and dated right. Missing: JERA ending its Commonwealth contract (3 March 2026), the pipeline explosion that delayed Delfin, the cause of January's price, and at least four agreements with a published volume. |
| 5. Open questions | Pass | Specific and sourced (BP's claim and its May 2027 hearing, Qatar's return, the 2027 starts, which projects go ahead, gas supply). The question a fund would add, what happens to fees when the US build and Qatar's return meet around 2031, is stated as a fact in section 5 and not asked. |
| 6. Neutral | Pass | States and compares; no winner, no recommendation. |
| 7. None of the forbidden things | Pass | No projection drawn as data (the capacity due by year is labelled as due, from EIA's file), no report mill, no pitchbook, no battery trend, no held grid figure. Thin press sources and a verbal tic are noted under faults. |

## 3. Faults, most serious first

No fault blocks showing. The first five should be mended.

1. **The agreements list misses agreements, one of them on a page the report cites.**
   Words: "Eleven agreements with a published volume, none with a published fee", "They come to 16.6 Mt/y at most (arithmetic)", and in the summary "7 of the 16.6 Mt/y in the eleven agreements with a published volume".
   What is true: within the twelve months there are at least four more with a published volume. Caturus and Aramco Trading, 13 February 2026, 1 Mt/y, 20 years (caturus.com release, read; it is the report's own S140, used only for Technip). EQT added 1 Mt/y at Commonwealth on 3 March 2026 and Glencore up to 1 Mt/y on 26 March 2026, 20 years (search summaries of gasprocessingnews.com and lngprime.com on Commonwealth's DOE filing of 1 April 2026; pages not opened). Delfin and Gunvor, binding, 6 May 2026, 0.04 Bcf/d, about 0.3 Mt/y (FactSet's May 2026 round-up, read). That makes at least fifteen agreements and about 19.9 Mt/y; QatarEnergy's 7 is still the largest (a gasworld headline of October says the same), so the claim stands and its share falls from 42% to about 35%. Venture Global also sold five-year volumes, Vitol raised from 1.5 to 1.7 Mt/y and TotalEnergies about 0.85 Mt/y from 2026 (Enerdata, 18 May 2026, read); the table's rule "each runs 20 years unless noted" does not say that shorter agreements are left out, and they are how the "99% of its 2026 cargoes" was reached.
   Part at fault: search (not gathered) and checks (a cited page held one). Should be mended.

2. **A buyer left a US project in the month the Strait closed, and the report does not say so.**
   Words: section 9 has no such line; section 5 says "Commonwealth names EQT, Glencore, Mercuria, PETRONAS and Aramco Trading".
   What is true: Commonwealth told DOE that JERA's 20-year, 1 Mt/y contract was terminated as of 3 March 2026; EQT's and Glencore's added volumes replaced it (search summaries of Bloomberg, 3 April 2026, lngprime.com and the DOE filing; pages not opened).
   Part at fault: search. Should be mended.

3. **The statement about loan margins is contradicted by the report's own source.**
   Words: "The pages read give bank margins for Cheniere's loans alone" and, under what has no price, "The margin on the other bank loans".
   What is true: Venture Global's report for the third quarter (the report's S20, cited for these loans) gives "an applicable margin of 3.250% and 2.250%" over the SOFR based rate or base rate on the USD 1.75 billion Calcasieu Funding term loan, and 2.500% with a commitment fee of 0.350% on the USD 3.0 billion revolver (read with `read_page.py`); the fetch summary of the same filing also gave SOFR plus 2.000% on the ship loan. The narrower claim in the summary (one of the four decision loans has a published margin) I could not fault.
   Part at fault: writer, and checks. Should be mended: loan pricing is what this reader came for.

4. **Port Arthur's cost per tonne counts a payment between the two phases as cost.**
   Words: the row "Port Arthur Phase 2, about 14, about 13, 1,077" and "Six new projects with a published whole cost run from USD 1,000 to USD 1,368 per tonne".
   What is true: Sempra's report (S18, read) says the approximately USD 14 billion includes "a $1.9 billion true-up payment to the PA LNG Phase 1 project to acquire a 50% interest in the shared common facilities". Phase 2 builds for about USD 12.1 billion, about USD 930 a tonne, and Phase 1's USD 13 billion is before that receipt: the two rows together count half the common facilities twice. The same page says Bechtel's price rose from USD 9.2 billion to about 10 billion by a change order in October 2026, which the report gives only as "about USD 10 billion".
   Part at fault: writer (the page was read). Should be mended.

5. **Commonwealth's private money is left unnamed.**
   Words: "Owners put in USD 1.2 billion from CPP Investments for 22.8% of Caturus" and, under what has no price, "The sums Kimmeridge and Mubadala Energy put into Caturus".
   What is true: the release on the decision (the report's S69; read as carried by lngindustry.com, 15 May 2026) also names EOC Partners, funds and accounts managed by BlackRock, and an Ares Infrastructure Opportunities fund as financial partners, and gives total commitments of USD 21.25 billion of equity and debt. For a private equity reader these names are the news.
   Part at fault: writer. Should be mended.

6. **A verbal tic and three machine-made sentences.**
   Words: "(arithmetic)" some 45 times, with "These sums are arithmetic." and "All columns are arithmetic."; "Samsung Heavy Industries, Delfin FLNG 1's builder, has no row: a listed company, 15.2% held by Samsung Electronics"; in what is left out, "The cause of January's Henry Hub price; TotalEnergies' listings other than New York; methane readings."
   What is wrong: a partner winces at the first; the second explains an absence with facts that argue for a row; the third declines to name a cause any reader knows was a cold spell (EIA's daily series, read: 25.01 on 26 January, 17.19 on 27 January, back to 7.18 by 30 January).
   Part at fault: writer. Minor, but the tic is on every page.

7. **Three sizes for one train.**
   Words: "Sabine Pass Train 7, 6.5 to 7.0 Mt/y" (sections 1, 3 and 5) against "Trains 7, 8 and 9 at Sabine Pass, about 6 Mt/y each" (section 8).
   What is true: Cheniere's presentation (S13, read) gives "5.0 - 5.2 MTPA from additional large-scale liquefaction train (Train 7)"; 6.5 to 7.0 is the whole first phase with boil-off gas re-liquefaction and debottlenecking. The cost per tonne is right for the phase.
   Part at fault: writer. Minor.

8. **TotalEnergies' status.** Words: "Public (NYSE: TTE)". Its main listing is Euronext Paris; the report knows and lists it as left out. Part: search. Minor.

9. **Why Delfin was late.** Not in the report. FactSet's round-up (read): the decision, guided for the first quarter, slipped after the offshore pipeline system it ties into exploded in early February 2026. Part: search. Minor.

10. **Press sources under a headline figure.** "By December Qatar loaded at some 66% of its pre-war rate [S155]" rests on Oilprice.com, which rewrites Bloomberg (citing Kpler) and Reuters; S33 is a Business Wire release carried by uniindia.com. The facts check out (Oilprice page and MidOcean coverage read), but a careful investor wants the first publisher. Part: search. Minor.

11. **One buyer under two names.** "Centalion" (Texas LNG) and "Gunvor" (Delfin) appear with nothing to say that Centalion is the former Gunvor Group (OGJ, search summary). Part: writer. Minor.

12. **Small slips.** The income table's lines come to USD 3,045 million before depreciation against the stated 3,038: other operating costs of USD 7 million are not shown (the partnership's report, read; 3,038 is right). NextDecade's Train 5 notes, 6.56% due 2050, USD 350 million drawn in April, July and October 2026, are not in section 7 (its report, read). The Plaquemines sentence "sold outside its long-term contracts until 31 October 2026" holds for Phase 1 only (company release, read). Part: writer. Minor.

13. **The summary's fourth ratio is a made thing.** "That is 12% of what the Strait took at its largest and the 2.02 Bcf/d of Russian LNG ... taken together". It sets one year's rise in US exports against a sum whose Russian part is barred from the EU, not lost to the world. The arithmetic is right (1.5 over 12.02; 21% and 28% also right) and section 5 says the sum is one-sided. Part: writer. Minor.

## 4. Company and capital rows

Company rows (49):

1. Cheniere Energy, Inc.: right (NYSE: LNG, known; contracted share and Train 7 from its presentation, read). Capacity totals not checked.
2. Cheniere Energy Partners: right (48.6%, 41.5%, 7.9% in its report, read).
3. Venture Global: right (NYSE: VG; "approximately 77%", 31.0 and 11.7 Mt/y in its report, read).
4. Cameron LNG: right on owners (known); 13.9 Mt/y could not verify.
5. Freeport LNG Development: right (63.5%, about 21.9%, 10.8%, about 3.8%, about 17 Mt/y on JERA's page, read).
6. Cove Point LNG: right (known), not read today.
7. Southern LNG Company: right (Kinder Morgan's page, read).
8. Elba Liquefaction Company: right (49%, 25.5%, 25.5%, 10 units, about 2.5 Mt/y, Kinder Morgan's page, read).
9. Golden Pass LNG: right (70% and 30%, first cargo 22 April 2026, EIA, read).
10. NextDecade: right (NASDAQ: NEXT; trains and plans in its report, read).
11. Caturus: right where checked (private; Mubadala Energy 24.1%, CPP Investments' USD 1.2 billion, 31% in all, press read); 52.6% and 22.8% could not verify.
12. Louisiana LNG Infrastructure LLC: right (60% Woodside in its quarterly report, read).
13. Woodside Energy Group: right (ASX and NYSE: WDS; 90% of Louisiana LNG LLC, read).
14. Port Arthur LNG, LLC: right (known; Phase 1 figures in Sempra's report, read).
15. Port Arthur LNG Phase II, LLC: right on 50.1% and Blackstone's 49.9% (Sempra's report, read); the split into 40.0% and 9.9% could not verify.
16. Delfin FLNG 1 JVCO LLC: right where checked (Global Infrastructure Partners led, Mitsui O.S.K. Lines and Vitol in, about USD 1.4 billion of equity, press via search); the percentages could not verify.
17. Texas LNG Brownsville LLC: right (its news page, read: every date and sum). The decision moved twice, early 2026 to the second quarter to the first quarter of 2027; the report gives one move.
18. Glenfarne: right on status and the 75% (known); 34 Mt/y could not verify.
19. Glenfarne Alaska LNG, LLC: right (known), not read today.
20. Argent LNG, LLC: right (about 25 Mt/y, Jonathan Bass, Baker Hughes Energy Services 5%, DOE's order, read).
21. Plaquemines Expansion, LLC: right as a Venture Global company with a 31.0 Mt/y application pending (its report, read); "no long-term contract by 1 October 2026" could not verify.
22. Energy Transfer LP: right (NYSE: ET; suspension of December 2025, known).
23. Global Infrastructure Partners: right on status (known); the percentages could not verify.
24. XRG: right on status and the 11.7% (known); the 7.6% could not verify (its page refused).
25. TotalEnergies SE: right but incomplete (Euronext Paris is the main listing); about USD 121 million and about 22.8% right (search); 16.7% could not verify.
26. Sempra Infrastructure Partners: right (65%, 25%, 10% after the closing, press via search).
27. Sempra: right (NYSE: SRE).
28. KKR & Co.: right (NYSE: KKR; closing 12 November 2026, search).
29. Blackstone: right (NYSE: BX; named in the partnership's report, read).
30. Brookfield Asset Management: right (NYSE: BAM, also Toronto; named in the partnership's report, read).
31. Stonepeak: right (private; 40% and USD 5.7 billion, known).
32. The Williams Companies: right (NYSE: WMB; 10% and the pipeline, known; Woodside's report shows its own 20% of the pipeline, read).
33. ConocoPhillips: right (NYSE: COP; 30%, known).
34. QatarEnergy: right (state-owned; 70%, EIA, read).
35. ExxonMobil Holdings Corporation: right (the listed parent under XOM since the move to Texas on 1 July 2026, search).
36. Kinder Morgan: right (NYSE: KMI; its page, read).
37. BHE GT&S: right (known), not read today.
38. Kimmeridge: right on status (known); 52.6% could not verify.
39. Mubadala Energy: right (24.1%, press read).
40. CPP Investments: right on status and on 31% by the release (press read); 22.8% and 33.1% could not verify.
41. Alaska Gasline Development Corporation: right (known).
42. MidOcean Energy: right (formed and managed by EIG; more than USD 4 billion, closed and pending, 1 October 2026, search); the option on Delfin's second vessel could not verify.
43. Bechtel Energy Inc.: right on the Rio Grande contracts (known); the parent's name could not verify. Thin: section 3 itself shows it also builds Port Arthur and Sabine Pass Train 7.
44. Technip Energies: right (Euronext Paris: TE, known; contractor for Commonwealth, Caturus release, read).
45. Kiewit: right (private, employee owned, known; go-ahead of 2 July 2026, Texas LNG page, read).
46. Baker Hughes: right (NASDAQ: BKR; Chart bought in July 2026 after the Commission's conditional approval, press via search); the day, 16 July, could not verify.
47. Bridger Photonics: could not verify that the USD 55 million of 2022 is its latest round (search refused).
48. GHGSat: right (convertible notes of October 2026, amount not said; investors Mitsubishi Electric's fund, MUFG Bank and Climate Investment, its page, read; the report does not name them).
49. Spark Commodities: right (ICE a shareholder since November 2021, its page, read).

Capital rows (23):

1. CP2 Phase 2, USD 8.6 billion, 13 March 2026: right (search; Venture Global's report, read).
2. Commonwealth, USD 9.75 billion, 15 May 2026: right (press read). The USD 21.25 billion of total commitments is not in the report.
3. Delfin FLNG 1 debt, about USD 3.55 billion: could not verify directly; fits USD 5 billion less about 1.4 billion of equity (press via search).
4. Sabine Pass Train 7 term loan, USD 3.25 billion, 24 November 2026: right (search).
5. Texas LNG senior facility, USD 5.7 billion, 4 February 2026: right (its page, read).
6. Port Arthur LNG I notes, USD 2.0 billion, 6.43%, due 2048, April 2026: right (Sempra's report, read).
7. Calcasieu term loan USD 1.75 billion due 2033 and notes USD 750 million at 6.000% due 2036, April 2026: right (Venture Global's report, read).
8. Cheniere Energy Partners notes, USD 1.75 billion, June 2026: could not verify.
9. Venture Global LNG notes, USD 2.25 billion, 6.375% and 6.625%, June 2026: right (its report, read).
10. Rio Grande holding company term loan, USD 1.0 billion, 7.05%, June 2026: right (NextDecade's report, read).
11. Rio Grande LNG notes, USD 3.5 billion at 5.25% to 6.15% and USD 575 million at 6.72%: right (NextDecade's report, read).
12. Cheniere Energy notes, USD 1.2 billion, 5.800%, due 2037: could not verify.
13. Venture Global ship loan, USD 1.5 billion, due 2032, June 2026: right (its report, read).
14. Venture Global LNG revolver, USD 3 billion, 364 days, September 2026: right (its report, read).
15. Cheniere Energy Partners revolver, USD 1.25 billion: could not verify.
16. Sabine Pass Liquefaction revolver, USD 750 million: could not verify.
17. Caturus from CPP Investments, USD 1.2 billion, May 2026: right (press read).
18. Delfin FLNG 1 equity commitments, about USD 1.41 billion: right to the rounding the press gives (about 1.4 billion, search).
19. Texas LNG, USD 500 million led by HPS managed funds, 13 July 2026: right (its page, read). HPS is part of BlackRock, which the report does not say.
20. NextDecade shares to TotalEnergies, about USD 121 million at USD 5.70, 17 December 2026: right (search; the price from one press source and the cited filing).
21. Sempra's sale of 45%: closing on 12 November 2026 right (search); the three payments could not verify.
22. MidOcean Energy, more than USD 4 billion, 1 October 2026: right (search).
23. Baker Hughes and Chart at USD 210 a share: right (known); USD 14.8 billion and 14.2 billion could not verify (the press gives 13.6 billion, the value at announcement).

The sums of section 7 (25.15, 14.775, 5.0, 2.61 and 9.90 billion) are right from the rows.

## 5. What a principal would still want

- A return: what was put into one plant against what it keeps, and whether the fees signed after February 2026 are higher than those before (the report says it has neither).
- What a cargo nets abroad: shipping and regasification, and where each terminal's cargoes went.
- The other side of section 5: the 17.65 Bcf/d being built, Qatar's repaired trains and its North Field expansion all arrive by about 2031; what that does to the fee on unsold capacity.

## 6. What is strong

- Accuracy: every figure I traced to its first publisher matched, among them the partnership's income lines, Venture Global's 99% and USD 6.46, BP's USD 3.7 to 6.0 billion and May 2027, NextDecade's USD 3.0 billion on 23.75 Mt/y, EIA's 94%, 19.2 and 2.91, and the new name ExxonMobil Holdings Corporation.
- Section 3 (the dock price, the fee per tonne, one owner's kept margin, cost per tonne, fee against cost) and the three series with their stated limits: this is the part a partner reads twice.
- The ownership tables built from DOE and SEC filings, the neutral voice, and sections 10 and 11, which say plainly what is not known and what was left out.
