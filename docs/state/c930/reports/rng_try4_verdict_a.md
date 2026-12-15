# Verdict A: Renewable natural gas for transport (D3 RINs), run c930-rng-try4

NOT YET. Score 6 of 10 for "I would forward this to a partner".

How this was checked: I read the whole file, then ran five web searches before the session's shared search budget ran out. I did the rest by reading primary pages directly: SEC EDGAR filings and the submissions records for OPAL Fuels and Clean Energy, EPA's rule and waiver credit pages, the text of CARB's November 2026 PDF, IRS Notice 2026-53, DOE's 2026 change log, and the bp, UGI, Ameresco, CDFA, Waste Dive and American Biogas Council pages. The cited QCI article is paywalled, so I could read only its teaser. Points I could not check without search are marked "could not verify".

## The seven bar lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | It follows EPA's D3 pathway row exactly, and it states the D5 (food waste) and eRIN exclusions with their reasons. |
| 2. Trends: real number, real series, source | pass | Both Facts equal the values listed: the August 2026 rise is +16,101,806, or 13%, and the January to August sum of 992,713,577 is exact. CARB's PDF confirms USD 88 for November 2026 and USD 60 for 2025. Both series bear on the niche. Weakness: there are only two trends, and neither charts the D3 RIN price. |
| 3. Companies right, status and latest round | fail | BerQ RNG is shown as "Not stated", but the source the tool read names its owner. For BerQ and Novilla the "Latest round" column says "not disclosed" while the Capital table lists their rounds. The TotalEnergies row is five years stale. OPAL's USD 180 million preferred facility is missing. |
| 4. Last twelve months | pass, with gaps | All nine events I checked are real and correctly dated. Missing: OPAL's preferred facility (March 2026), Clean Energy's CEO change (April 2026) and TotalEnergies' share-sale plan (February 2026). |
| 5. Open questions | pass, weakly | The Archaea buyer and California-share questions are real. Question 1 is answered by the report's own figures. Missing questions: truck demand for the fuel, and the D3 surplus and price. |
| 6. Neutral | pass | It names no winner and makes no recommendation. Claims are attributed ("as bp describes it"). |
| 7. None of the forbidden items | pass | No projection, market-report mill, pitchbook, storage or held-grid figure. There is one borderline filler sentence, quoted under fault 13. |

## Faults, most serious first

1. **The Capital section and the timeline miss the largest equity-type raise in the niche.**
   - Report: the only OPAL capital row is "sale of tax credits (transfer of investment tax credits ...) USD 9,381 thousand". The summary says: "The largest sum found in the last twelve months is Montauk Renewables' five-year senior credit facility".
   - What is true: on 9 March 2026 OPAL Fuels closed a USD 180 million preferred stock facility led by an affiliate of its majority shareholder Fortistar. USD 120 million was issued at closing and USD 60 million remains for later draws. About USD 100 million fully redeemed the Series A preferred units held by NextEra's Mendocino Capital, redeemed on 6 March 2026.
   - Pages read:
     - OPAL 8-K, Exhibit 99.1: https://www.sec.gov/Archives/edgar/data/1842279/000162828026016131/a991closingof180millionpre.htm
     - NextEra's 13D/A of 10 March 2026: https://www.sec.gov/Archives/edgar/data/1842279/000112329226000357/xslSCHEDULE_13D_X01/primary_doc.xml
     - The tool's own S117 shows USD 150.958 million received from redeemable preferred and warrant issuance, and USD 100.0 million redeemed.
   - Part at fault: search (it read S117 and skipped the financing lines), and checks (nothing confirms that a public company's capital row is its largest financing in the window).
   - How serious: should be mended, close to blocking.

2. **The lead risk gives the wrong mechanism for Montauk's expected default.**
   - Report: "Montauk's facility puts it in default if, for any fiscal quarter, the average monthly D3 RIN price is below USD 1.00 per RIN and its consolidated average quarterly trailing EBITDA ... is below USD 10 million".
   - What is true: with the D3 index at about USD 2.47, the report's own figure, that trigger is nowhere near. The 10-Q note (S111) also lists three tests: a total leverage ratio of at most 4.00, a fixed charge coverage ratio of at least 1.20, and minimum liquidity of USD 10 million. Cash was USD 12.4 million at 30 September 2026 (S112). The release does not say which covenant it expects to breach.
   - The release also ties the lender amendment to about USD 15 million of fixes at its stalled North Carolina facility, to start "immediately upon execution of the amendment". A partner reading the report would see a covenant that cannot be the cause.
   - Part at fault: writer (it chose the one clause priced in RINs), and checks (no test that a stated cause fits the figures beside it: a trigger of USD 1.00 against a price of 2.47).
   - How serious: should be mended.

3. **Company statuses say "Not stated" when a source states them, and "Latest round" contradicts the Capital table.**
   - BerQ RNG, "Not stated" and "not disclosed": S133, which the tool read, calls BerQ "a portfolio company of Lotus Infrastructure Partners". So it is private and owned by Lotus. Its latest round is the USD 110 million in bonds of 27 January 2025, which the report's own Capital table lists.
   - Novilla RNG, "not disclosed": the Capital table gives USD 45 million on 29 June 2026.
   - CalBioGas Hilmar LLC, "Not stated": could not verify today. To my knowledge it is a project company of CalBioGas, the joint venture of Chevron and California Bioenergy. The row calls Chevron only "a strategic relationship".
   - Part at fault: writer (the status in the source was not taken up), and checks (no cross-check between the Companies table's latest round and the Capital rows).
   - How serious: should be mended. This is why bar line 3 fails.

4. **The TotalEnergies row is stale and misses a retreat signal inside the window.**
   - Report: "the largest shareholder of Clean Energy, with some 19% in November 2021", as of 2021-11-30.
   - What is true (TotalEnergies' Schedule 13D/A, Amendment 6, event 27 February 2026):
     - It holds 42,581,801 Clean Energy shares directly, about 19.4%, and reports 23.6% beneficial ownership counting voting-agreement shares.
     - From 27 February 2026 a Rule 10b5-1 plan with J.P. Morgan Securities may sell up to 6,164,720 of those shares.
     - Its two board designees resigned from Clean Energy's board on 17 November 2025 (13D/A of that date).
     - Its primary listing is Euronext Paris; NYSE is a second listing.
   - Pages read:
     - https://www.sec.gov/Archives/edgar/data/879764/000110465926020927/xslSCHEDULE_13D_X01/primary_doc.xml
     - https://www.sec.gov/Archives/edgar/data/879764/000110465925113309/xslSCHEDULE_13D_X01/primary_doc.xml
   - Part at fault: search (the tool had Clean Energy's EDGAR record, S121, which lists both filings), and checks (a role statement dated more than twelve months back should be refreshed or flagged).
   - How serious: should be mended.

5. **Events that matter are missing from "The last twelve months".**
   - On 23 April 2026 Clean Energy named Clay Corbus President and CEO, succeeding co-founder Andrew Littlefair after 30 years. On 6 October 2026 CFO Robert Vreeland retired and JJ Armstrong took his place. Clean Energy is the largest seller of the fuel. Pages read:
     - https://www.sec.gov/Archives/edgar/data/1368265/000110465926047340/tm2612417d1_ex99-1.htm
     - https://www.sec.gov/Archives/edgar/data/1368265/000110465926113910/tm2626770d1_ex99-1.htm
   - In October 2026 OPAL announced that co-CEO Jonathan Maurer will retire on 31 March 2027, leaving Adam Comora sole CEO: https://www.sec.gov/Archives/edgar/data/1842279/000162828026066561/opalco-ceopressrelease.htm
   - Also missing: the OPAL preferred facility (fault 1) and the TotalEnergies sale plan (fault 4).
   - Part at fault: search.
   - How serious: should be mended.

6. **The Republic Services rows hide the partner that ties them to the report's own open question.**
   - Report: "a joint venture with a landfill gas-to-energy developer, as its 10-K describes the partner".
   - The partner is widely reported to be Archaea Energy, through the Lightning Renewables joint venture. I could not re-check that today. If it holds, Republic's USD 314 million stake sits inside the Archaea sale that the report asks about.
   - Part at fault: search (one more source beyond the 10-K), and writer (the "as its 10-K describes" phrasing).
   - How serious: should be mended.

7. **There is no D3 RIN price series, and the report gives two opposite directions for the one price.**
   - Report, Risks: "WM received an average of USD 2.32 for Renewable Fuel Standard credits in the third quarter of 2026, against USD 2.56 a year earlier".
   - Report, Timing: "Montauk Renewables USD 2.58 per RIN, against USD 2.29 a year earlier".
   - The niche is named after D3 RINs, yet its price appears only as company-realized figures that disagree. OPAL's S117 also gives a quarter-end D3 price of USD 2.26, which the report leaves out. EPA publishes monthly RIN trade prices by D code.
   - Part at fault: search (and the warehouse, which needs a D3 price series), and checks (two figures for one quantity that point opposite ways).
   - How serious: should be mended.

8. **Open question 1 is answered by its own figures.**
   - Report: "Will D3 RIN generation in 2026 exceed EPA's 1.36 billion RIN requirement, and by how much? RINs generated from January to August 2026 sum to 992,713,577".
   - Even if September to December each matched the year's low of 108.6 million, 2026 would reach about 1.43 billion. At August's rate it reaches about 1.54 billion. So it will exceed the requirement, by roughly 0.07 to 0.18 billion.
   - The real open question is what that surplus does to D3 prices and how it compares with 2027's requirement of 1.43 billion. The report never gives that 2027 figure, though EPA's page states it.
   - Part at fault: writer.
   - How serious: should be mended.

9. **The Capital table is mostly tax-credit sales plus a grant from 2019.**
   - Report: "The one public grant in the rows is the California Department of Food and Agriculture's award in 2019 of more than USD 6.0 million".
   - Tax-credit transfers turn earned credits into cash; they are not financings. A grant from seven years ago is padding.
   - Part at fault: writer (row selection), and search (no private equity or project debt beyond Montauk, BerQ and Novilla).
   - How serious: should be mended.

10. **Novilla RNG's two rows rest on a paywalled teaser.**
    - Report: "funding (its kind not stated)", with status "Not stated" (S134, qcintel).
    - The tool could read only the teaser, which gives the amount, the date and "dairy RNG network", nothing more.
    - Part at fault: search (find the company's own announcement or drop the rows).
    - How serious: minor.

11. **The Terms omit why the cellulosic waiver credit matters.**
    - Report: "Cellulosic waiver credit: a credit whose price EPA sets each year by a formula specified in the Clean Air Act".
    - A reader needs the one fact that the waiver credit plus a D5 RIN sets a ceiling on the D3 RIN price. Without it, "USD 1.91 against USD 1.61" in the timeline means nothing.
    - Part at fault: writer.
    - How serious: minor.

12. **Stilted, machine-made wording.**
    - "USD 9,381 thousand"; "funding (its kind not stated)"; "as its 10-K describes the partner"; "The one public grant in the rows is".
    - "As of" 2026-12-15 on the Archaea, CE bp Renew and UGI rows: that is the day the tool read the pages, not the date of a fact.
    - "RIN: the credit in which EPA states each year's renewable fuel requirements".
    - Timing's "Evidence" lists prices, which say nothing about the stage of the market.
    - Part at fault: writer.
    - How serious: minor.

13. **One filler sentence.**
    - "The companies make RNG from landfill gas or farm manure, sell it as vehicle fuel, or hold stakes in plants that do." It restates the scope.
    - Part at fault: writer.
    - How serious: minor.

14. **Obvious companies are missing.** Not re-checked today, so this is a weakness, not a failure.
    - Chevron: dairy RNG through its CalBioGas joint venture and its Brightmark joint venture, and RNG truck stations through Beyond6. Here it appears only inside the Hilmar row.
    - Kinder Morgan: a landfill RNG producer.
    - Fueling networks: Love's Trillium and U.S. Gain.
    - Dairy developers: Brightmark and Vanguard Renewables.
    - Part at fault: search.
    - How serious: should be mended.

15. **The Policy section is thin.**
    - It has two items, both repeated in the timeline.
    - It leaves out the February 2026 proposed 45Z regulations and the June 2026 45ZCF-GREET release, though both are in the timeline. It also leaves out the Oregon and Washington clean fuel programs and CARB's treatment of avoided-methane credits for dairy RNG.
    - Its first sentence helps (EPA says biogas CNG and LNG make up most qualifying cellulosic fuel). The rest neither helps nor pads much.
    - Part at fault: search.
    - How serious: minor.

16. **A weak source for two figures.**
    - S114, a Webull news page carrying the earnings-call transcript, is the only source for Montauk's realized USD 2.58 and the index USD 2.47. Montauk's release gives neither.
    - Part at fault: search.
    - How serious: minor.

## Company rows

| Company | Verdict | Detail |
|---|---|---|
| Montauk Renewables | right | Nasdaq MNTK. 13 projects in seven states (S116). 1.5 million MMBtu in Q3 2026 (S112). |
| OPAL Fuels | right | Nasdaq OPAL. 21.8 million GGE (S117). Fortistar holds 83.4% (13D/A of 11 December 2026). The USD 180 million preferred facility of March 2026 is missing from Capital. |
| Clean Energy Fuels | right | Nasdaq CLNE. 66.8 million gallons, up 9.0%, and South Fork, per S120. The April 2026 CEO change is missing. |
| Archaea Energy | right | bp subsidiary. 19 Archaea Modular Design plants. 13.2 million MMBtu in 2025. bp started the sale process in August 2026, and I found no buyer named. |
| CE bp Renew Co, LLC | right on facts | Nearly USD 500 million invested, in Idaho, South Dakota, Minnesota and Iowa (bp page). It is better called a bp and Clean Energy joint venture than "Private". |
| WM | right | NYSE WM. New RNG plant in New York, its eighteenth since 2022. USD 2.32 against USD 2.56 (S123). |
| Republic Services | right on figures | NYSE RSG. USD 314 million carrying value and USD 61 million contributed in 2025 (S125). The partner is unnamed; I could not verify it is Archaea. |
| Ameresco | right | NYSE AMRC. Roxana went commercial in November 2024 with 1.4 million dekatherms a year (Ameresco page). Stale, as of 2024. |
| Aemetis | right | Nasdaq AMTX. 158,200 against 114,000 MMBtu. 14 digesters taking waste from 17 dairies by October 2026 (S127). |
| UGI Energy Services | right | Per UGI's own page (undated): Moody, Dell Rapids, 820,000 scf per day, and GHI. I could not verify whether UGI's current plans for RNG have changed. |
| TotalEnergies | wrong | Listing is right: Euronext Paris primary, NYSE second. The role is stale: 23.6% beneficial ownership, a sale plan from February 2026, and designees off the board in November 2025. |
| CalBioGas Hilmar LLC | wrong | Status "Not stated". To my knowledge, not re-checked: a project company of the Chevron and California Bioenergy joint venture. |
| Sagepoint Energy | right | Private, majority owned by Ares Management Infrastructure Opportunities funds (Waste Dive, April 2025). |
| BerQ RNG | wrong | It is private, a Lotus Infrastructure Partners portfolio company (S133). Its latest round is the USD 110 million in bonds of January 2025, not "not disclosed". |
| Novilla RNG | could not verify | Status and backers unknown. Its "not disclosed" latest round contradicts its own Capital row. |

## Capital rows

| Row | Verdict | Detail |
|---|---|---|
| Clean Energy, USD 30.7 million in tax credits | right | S120 |
| OPAL, USD 9.381 million in investment tax credits transferred | right | The figure matches S117. It is not a financing, and the USD 180 million preferred facility of 9 March 2026 is missing. |
| Aemetis, USD 22.4 million in 45Z credits, September 2026 | right | S127 |
| Novilla, USD 45 million, 29 June 2026 | right on amount and date | Kind and investors could not be verified (paywalled). |
| Montauk, up to USD 200 million, 9 March 2026 | right | 10.25%, five years, CCH1 MEH Lender LLC, USD 155 million outstanding (S111). Who stands behind CCH1 MEH Lender LLC could not be verified. |
| Republic, USD 61 million in 2025 | right | S125 |
| BerQ RNG, USD 110 million in bonds, 27 January 2025 | right | Michigan Strategic Fund, Barclays (S133). |
| CalBioGas Hilmar, CDFA grant of more than USD 6.0 million, 2019 | right | S131. Seven years old. |

The nine timeline events are right as dated. That includes EPA's rule of 27 March 2026 (S101), the cellulosic waiver credit of USD 1.91 against 1.61, the proposed 45Z regulations of 4 February 2026 and Notice 2026-53's rule for new farms after 8 September 2026 (both read in the notice's text), and bp's sale process of August 2026. For DOE's 45ZCF-GREET I could confirm June 2026 as the revision, but not the day of 12 June.

## What a principal would still want

- A D3 RIN price series, and the 2026 D3 supply set against the requirement: a surplus of about 0.07 to 0.18 billion, compared with 2027's 1.43 billion, and the ceiling set by the waiver credit.
- The demand side: how much natural gas the truck fleet burns and how fast the new engines are being adopted. That is the ceiling on how much RNG can count as transport fuel.
- Who funds the private developers (Fortistar, Ares, Lotus, the lender behind CCH1), and whether Republic's joint venture partner is the Archaea that bp is selling.

## What is strong (keep it through the mend)

- The scope is taken from EPA's pathway table, with the D5 and renewable-electricity exclusions stated and explained.
- Every figure I checked against primary documents (SEC, EPA, CARB, IRS, DOE) was right. The trend Facts equal their listed values to the unit.
- The 45Z rule for new farms (manure from farms that begin operations after 8 September 2026), bp's exit from Archaea and Montauk's lender trouble are the live issues of this market, and they are dated right.
