# Verdict, reader A: US LNG export terminals (reports/lng_t3b.md)

**NOT YET. Score 6 of 10.** I would not forward it tonight. The record is unusually well sourced: almost every figure I opened stands on its page. But the opening sentence of Capital is false on the report's own table, the cost evidence leaves out the one fact that undoes it, the investor rows miss large holdings, and the one table a principal needs (capacity by terminal: running, being built, only permitted) is absent although the report's own sources lead to it.

How I read: the shared web search allowance was spent (three searches refused), so I opened the report's sources and a few further public pages directly with `read_page.py`. About 50 pages answered. Not opened: ferc.gov (HTTP 403), spglobal.com and Freeport LNG's newsroom (their robots files could not be read), so I could not look independently for a newer Freeport or FERC event. I opened no earlier verdict, report, note or store.

## What cost each point

| Lost | Why | Part at fault |
|---|---|---|
| 1.0 | No capacity picture: the report never says how much US capacity runs, is being built or is only permitted (20.71, 17.71 and 49.81 Bcf a day), nor lists the terminals with size, stage and start. Three trends only, all of them exports or price | series (and store) |
| 1.0 | The Capital lead names the wrong largest deal, and three investor cells do not name the investors of that money | assembly, store |
| 1.0 | Port Arthur Phase 2 is offered twice as evidence of rising cost, without the reason for the rise that its own source gives | writer |
| 0.6 | Investor rows leave out large holdings that the report's own sources state (Blackstone, Brookfield, GIP, KKR, TotalEnergies) | store, assembly |
| 0.4 | Material facts left out of risks it does name: BP's claim of USD 3.7 billion to more than 6.0 billion, and Sabine Pass Train 7 decided without its non-FTA export permit | writer |

## The seven lines

| Line | Result | Reason |
|---|---|---|
| 1. Niche defined sharply | pass | Clear in and out, useful sub-segments, terms a partner can use |
| 2. Trends with real number, real series, source | pass, thin | All three draw real EIA series on this niche and the figures recompute. None shows capacity, contracts, cost or decisions |
| 3. Companies and rounds | fail | No wrong listing and no listed company given a venture round. But the largest deal is misnamed, a debt row names equity holders as its investors, and five investor rows are materially incomplete |
| 4. Last twelve months | pass with gaps | Events are real and dated right. Missing: DOE Order 5527, the slip of Texas LNG's decision, and Venture Global's CP2 Expansion filing of May 2026 (11.7 million tonnes a year); PetroChina's contract is undated and outside the list |
| 5. Open questions | pass | Real questions of this market. The fifth rests on a misleading example |
| 6. Neutral | pass | No pick, no recommendation |
| 7. Nothing forbidden | pass | No mill, no projection drawn as data, no battery line, no held grid figure |

## Faults, most serious first

1. **"The largest other deal below with its amount stated is Commonwealth LNG (Caturus LLC)'s: project financing for construction, USD 9.75 billion in May 2026."**
   False on the table under it. The Sempra Infrastructure row gives 4.56 + 4.14 + 1.20 = USD 9.90 billion, which is larger. The table also carries "more than 50 billion USD" for Alaska LNG with no word on why it is passed over. The three Sempra amounts are confirmed at https://www.sec.gov/Archives/edgar/data/1032208/000103220826000057/sempra-20261112.htm. It is the first number a partner reads in that section.
   Part: **assembly** (the superlative reads one amount a cell and cannot add a cell of several). Blocks showing.

2. **"The builder's price for Port Arthur Phase 2 rose in October 2026"** (under the risk "Plants cost more or start more slowly than planned") and **"one builder's price for Port Arthur Phase 2 rose in October 2026 while the owner kept its estimate of the whole cost"** (under "Are US plants becoming dearer to build?").
   The source says the price went from USD 9.2 billion to about USD 10 billion by a change order "to include construction costs for a nitrogen rejection unit that was contemplated at FID", with total capital spending still at about USD 14 billion (https://www.sec.gov/Archives/edgar/data/86521/000103220826000054/sre-20260930.htm). That is scope planned at the decision and moved into the contract, not a plant costing more than planned. The report gives neither the size nor the reason, so the reader draws the wrong conclusion. It is also the only cost evidence offered.
   Part: **writer** (used the page's figure and dropped its cause); the check should ask for the amount and the reason when a "rose" stands as evidence. Blocks showing.

3. **No capacity table and no capacity trend.** The DOE's LNG Snapshot of 30 September 2026 gives it terminal by terminal: 20.71 Bcf a day operating, 17.71 under construction after a final investment decision, 49.81 authorized for the United States (https://www.energy.gov/sites/default/files/2026-09/LNG%20Snapshot%20September%2030%202026.pdf). DOE Order 5527, which the report cites as S6, points to that file in its footnote 250. Without it "will buyers take all the LNG that US plants add around 2030?" has no number for what is added.
   Part: **series** (nothing here but exports and price), **store** (the source was one footnote away). Blocks showing for this niche.

4. **Investor rows that understate who owns what.** An investor would use these rows as the map of the money.
   - Cheniere Energy Partners, Blackstone and Brookfield: Cheniere holds 48.6% of the units, and a vehicle owned half by a Blackstone affiliate and half by a Brookfield affiliate, with other affiliates of theirs, holds 41.5%. This is in the report's own S90 (https://www.sec.gov/Archives/edgar/data/1383650/000138365026000038/cqp-20260930.htm). None of the three rows says it. Brookfield's row gives only Cove Point, Blackstone's only Port Arthur Phase 2, though the Elba row lists Blackstone Credit at 49%.
   - Global Infrastructure Partners: the row gives only Delfin. The report's own Capital and twelve months lines have GIP selling 7.6% of Rio Grande Trains 4 and 5 to XRG, and XRG's page says its 11.7% of Phase 1 also came through GIP (https://xrg.com/en/news/XRG-to-Increase-Stake-in-Rio-Grande-LNG). A reader is never told GIP is an owner of Rio Grande.
   - KKR: the row omits the 42% of Port Arthur Phase 1 that the report's Port Arthur LNG, LLC row states.
   - TotalEnergies: the row omits its 16.6% of Cameron LNG (stated in the Cameron row) and its equity commitments to Rio Grande Phase 1 and Train 4 (https://www.sec.gov/Archives/edgar/data/1612720/000161272026000062/next-20260930.htm).
   Part: **store** (one stake a holder), **assembly** (no check that a holder named in one row appears in its own). Should be mended before showing.

5. **"Not known: What Venture Global will have to pay: a hearing on BP's claim is due in May 2027."**
   The same page says BP seeks USD 3.7 billion to potentially more than USD 6.0 billion, and that the company does not expect the contract's liability cap to apply (https://www.sec.gov/Archives/edgar/data/2007855/000200785526000088/vg-20260930.htm). The report gives the smaller claims (more than USD 2.0 billion, with a disputed cap of 255 million, and Galp's cap of 170 million) and leaves out the largest and the only one said to be uncapped. The reader is left thinking the exposure is mostly capped.
   Part: **writer**. Should be mended before showing.

6. **"Expansions wait for permits they do not yet have"** names Venture Global and NextDecade and omits the most important case. Cheniere took the final investment decision on Sabine Pass Train 7 on 30 November 2026, and on 1 December the DOE wrote that the non-FTA part of that project "remains pending" (Order 5527, footnote 250, https://www.energy.gov/sites/default/files/2026-12/ord5527.pdf, the report's S6). The report tells the decision three times and never says this.
   Part: **writer** (S6 is cited for the decision and its caveat was dropped). Should be mended before showing.

7. **Capital row "Delfin FLNG 1 JVCO LLC | project-financed debt | 3.55 billion USD | Global Infrastructure Partners and co-investors ..., Mitsui O.S.K. Lines, Vitol and Delfin Midstream".**
   Those are the equity holders. The filing cited gives the debt and names no lender (https://www.energy.gov/sites/default/files/2026-07/Delfin%20DOE%20filing%20re.%20FLNG%201%20JV%20ownership%20%28070126%20Final%29_Structure%20Chart.pdf). The cell should say "lenders, none named", as other rows do. In the same way the Texas LNG row of 4 February puts two financial advisers in the investors column; the source says lead arrangers underwrite USD 750 million each and names none.
   Part: **store** (the investors cell copied from the equity row), **assembly**. Should be mended.

8. **Texas LNG's slip is not told.** The report says the decision is expected in the first quarter of 2027. On 4 February 2026 the owner said it was "on schedule for an early 2026" decision (https://www.texaslng.com/companynews/news-and-announcements.html, the report's S2). A year's delay is the news.
   Part: **writer**. Should be mended.

9. **Cheniere's row is stale against the report's own event.** "About 5 under construction" is the figure of 30 September. On 30 November full notice to proceed was given for Train 7, 6.5 to 7.0 million tonnes more (https://lngir.cheniere.com/news-events/press-releases/detail/354/cheniere-announces-positive-final-investment-decision-on). The row does carry its date.
   Part: **assembly** (a row older than an event of the same company). Minor to should be mended.

10. **Louisiana LNG's ownership cannot be followed.** One row says Woodside 60% and Stonepeak 40%, another gives Woodside "a 90% interest", another says Williams "owns 10% of Louisiana LNG". Each is right for its own company: 60% and 40% are of the infrastructure company, 90% and 10% of the holding company above it (https://www.sec.gov/Archives/edgar/data/844551/000119312526427148/d166690dex991.htm). No line joins them, and a partner would call it a contradiction.
    Part: **assembly**. Should be mended.

11. **Trend 3, "Sabine Pass's LNG export price is higher than a year earlier".** The figures are right, but the finding is the other one: the price fell from USD 11.52 in February to 6.95 in September and has been between 6.24 and 7.05 since March while prices abroad went from about 11 to 28.5. That US contract prices follow Henry Hub and not the crisis is the point, and the Fact never says it; it only calls the foreign prices "a different measure".
    Part: **writer**. Should be mended.

12. **Trend 1's headline.** Up 17.9% on the year is right, but no month since March 2026 has passed March, and April to September ran between 503 and 538 billion cubic feet. The Fact names March as the peak and does not say the series has been level since. Also, July 2026 is 518,608 in the report and 518,777 on the EIA page it cites as S67 (https://www.eia.gov/dnav/ng/hist/n9133us2m.htm).
    Part: **writer**, **series** (a small revision not picked up). Minor.

13. **Policy pads and misses.** Three of its seven dated items are routine notices with "why" lines that restate the title: "Opens public comment on the environmental review of Longboard TerminalCo's planned LNG project", "ST LNG asks for long-term exports to countries that have no free trade agreement", "Starts the full environmental review of a sixth train at Rio Grande LNG". No size, no sponsor, no date by which anything is decided. Missing: DOE Order 5527 itself (1 December 2026, 0.69 Bcf a day for Corpus Christi, FTA and non-FTA), a new federal export grant on a page the report already cites; and the European Union's adopted phase-out of Russian gas by the end of 2027, which that same order discusses and which drives demand from the largest buyer of US LNG.
    Part: **store**, **writer**. Should be mended.

14. **Form.** The Capital table is not in date order: it runs December to January, then starts again in November, with no heading for the second run. One amount cell reads "4.56 billion in cash at closing, 4.14 billion and 1.20 billion in notes USD"; another gives four note series and no total (USD 3.5 billion). The same deals are told in up to four places (Capital, Companies, Timing, twelve months). The PetroChina contract (15 December 2026) stands undated under Evidence and is not in the twelve months.
    Part: **assembly**. Minor.

15. **"for general corporate purposes"** (Venture Global's USD 3 billion facility, twice). The release goes on: "including to fund certain project costs for the CP2 and Plaquemines bolt-on expansions prior to their respective FIDs" (https://ventureglobal.com/2026/09/03/venture-global-announces-closing-of-3000000000-364-day-senior-secured-revolving-credit-facility/). The informative half was dropped.
    Part: **writer**. Minor.

Near filler: "Loans and sales contracts are fixed around a budget and a start date."; "its parts stand at different stages". No sentence is wholly empty.

## Capital rows

| Row | Mark |
|---|---|
| 2026-12-17 NextDecade, 121 million | right |
| 2026-11-24 Sabine Pass Liquefaction, 3.25 billion | right |
| 2026-11-17 Cheniere, 1.2 billion | right |
| 2026-09-30 Alaska LNG, more than 50 billion | right as announced; it is not capital raised and sits oddly among closed deals |
| 2026-09-03 Venture Global LNG, 3 billion | right, purpose cut short (fault 15) |
| 2026-09 Rio Grande LNG, 575.0 million | right |
| 2026-07-13 Texas LNG, 500 million | right; the source adds "subject to usual and customary conditions" |
| 2026-06-03 Delfin FLNG 1, equity 1.41 billion | right |
| 2026-06-03 Delfin FLNG 1, debt 3.55 billion | amount right, **investors wrong** (fault 7) |
| 2026-05-15 Commonwealth LNG, 9.75 billion | right; eight of nineteen banks named |
| 2026-05 Caturus, 1.2 billion | right; the release calls it "financing" and also names EOC Partners, BlackRock funds and an Ares fund |
| 2026-03-13 CP2, 8.6 billion | right |
| 2026-02-04 Texas LNG, 5.7 billion | amount right, advisers shown as investors; includes a revolving facility |
| 2026-01-20 Glenfarne Alaska Partners, 50 million | right (amount, investor) |
| 2026-11-12 Sempra Infrastructure, 45% | right |
| 2026-07-02 Rio Grande LNG, four series | right, total not given |
| 2026-07-02 Rio Grande Trains 4 and 5, XRG 7.6% | right |
| 2026-06-17 Rio Grande holding company, 1.0 billion | right |
| 2026-06 Venture Global LNG notes, 2.25 billion | right |
| 2026-06 Venture Global shipping loan, 1.5 billion | amount right; the filing says it repaid the parent for tanker purchases, so "Refinancing" is loose |
| 2026-06 Cheniere Partners, 1.0 billion and 750 million | right |
| 2026-04 Calcasieu term loan, 1.75 billion | right |
| 2026-04 Calcasieu notes, 750 million | right |

"No venture or growth round of the twelve months was found": could not verify, search refused.

## Company rows

| Company | Mark |
|---|---|
| Cheniere Energy | right at 30 September, stale after Train 7 (fault 9) |
| Venture Global | right |
| Caturus | right, ownership exact |
| Golden Pass LNG | right; leaves out Train 2 (aimed at the second half of 2026) and Train 3 (first half of 2027), https://www.eia.gov/todayinenergy/detail.php?id=67564 |
| NextDecade | right |
| Southern LNG | right |
| Cameron LNG | right |
| Louisiana LNG Infrastructure | 60% and 40% right, confusing beside two other rows (fault 10) |
| Plaquemines Expansion | right; size (31 million tonnes a year) not given, and it has no long-term contracts yet |
| Argent LNG | right |
| Bechtel Energy | contracts right; the source names Bechtel Global Energy as its guarantor, ownership itself not confirmed |
| Global Infrastructure Partners | status right, role **incomplete** (fault 4) |
| XRG | right |
| Cheniere Energy Partners | status right, owners **missing** (fault 4) |
| Sempra Infrastructure Partners | right |
| Kinder Morgan | right |
| Woodside | right |
| Sempra | right |
| Cove Point LNG | right on DOE's order |
| Freeport LNG | right on JERA's page; no second source could be opened |
| BHE GT&S | right |
| Energy Transfer | right |
| Glenfarne | right |
| Elba Liquefaction | right on Kinder Morgan's page |
| QatarEnergy | right |
| ExxonMobil Holdings Corporation | right: that is the listed name in its third quarter release |
| Williams | right |
| ConocoPhillips | right |
| KKR | right but **incomplete** (fault 4) |
| Blackstone | right but **incomplete** (fault 4); the USD 3.4 billion paid and 3.6 billion committed are not given |
| Mubadala Energy | right |
| CPP Investments | right; "State-owned" jars for a pension manager at arm's length |
| Brookfield Asset Management | **incomplete** (fault 4). The DOE order names "Brookfield Asset Management Inc.", the name the parent, now Brookfield Corporation (BN), bore before the late 2022 split. Whether BAM is the right listed company: could not verify |
| Port Arthur LNG | right |
| Port Arthur LNG Phase II | right |
| Texas LNG | right, slip not told (fault 8) |
| Glenfarne Alaska LNG | right |
| Alaska Gasline Development Corporation | right |
| Delfin FLNG 1 JVCO | right |
| TotalEnergies | right but **incomplete** (fault 4) |
| Delfin Midstream | right |

Missing and noticeable: the equipment and building firms other than Bechtel (Baker Hughes, Honeywell, Technip Energies, Kiewit, Samsung Heavy, Siemens Energy), all named in pages the report cites. They are the nearest thing to a venture angle in this niche and the report offers none.

## Numbers a principal would miss, with the page that gives each

- US capacity at 30 September 2026: 20.71 Bcf a day operating, 17.71 under construction, 49.81 authorized, by terminal: https://www.energy.gov/sites/default/files/2026-09/LNG%20Snapshot%20September%2030%202026.pdf
- Non-FTA approvals of 53.90 Bcf a day across 45 orders for the lower 48 states, and 39.95 running or being built (this second figure includes Mexico): https://www.energy.gov/sites/default/files/2026-12/ord5527.pdf
- BP's claim, USD 3.7 billion to more than 6.0 billion, not expected to be capped; Venture Global's debt of USD 45.1 billion against 34.8 at the end of 2025; expansions of 31.0 and 11.7 million tonnes a year pending: https://www.sec.gov/Archives/edgar/data/2007855/000200785526000088/vg-20260930.htm
- Port Arthur cost: Phase 1 contract about 10.8 billion and total about 13 billion; Phase 2 contract 9.2 to about 10 billion and total about 14 billion: https://www.sec.gov/Archives/edgar/data/86521/000103220826000054/sre-20260930.htm
- Sabine Pass Train 7: the USD 3.25 billion loan pays about half, so the phase costs about USD 6.5 billion (my arithmetic): https://lngir.cheniere.com/news-events/press-releases/detail/354/cheniere-announces-positive-final-investment-decision-on
- Louisiana LNG: USD 17.5 billion for 16.5 million tonnes a year: https://www.sec.gov/Archives/edgar/data/844551/000162828026010858/exhibit152-2025annualrep.htm and https://www.sec.gov/Archives/edgar/data/844551/000119312526436871/d183023dex991.htm
- Rio Grande progress in September 2026: Trains 1 and 2 at 79.7%, Train 3 at 55.2%, Train 4 at 22.5%, Train 5 at 14.0%: https://www.sec.gov/Archives/edgar/data/1612720/000161272026000062/next-20260930.htm
- Commonwealth LNG: about 8.5 of 9.5 million tonnes a year sold under long contracts: https://caturus.com/caturus-to-nearly-double-planned-commonwealth-lng-capacity-to-17-25-mtpa-with-7-75-mtpa-expansion-project/

## What a principal would still want

1. One table: terminal, owner, size, stage, share contracted, first LNG, cost per tonne. The parts are in the cited pages.
2. Where new money can enter: builders, modular trains, power, emissions, and not only who owns the plants.
3. How much of the capacity due by 2030 is sold, and to whom.

## What is strong (do not break it)

1. Accuracy at the level of the single fact: every trend figure recomputes and nearly all deal terms match the filings.
2. Status care: decided and not decided, agreed and not closed, terms not settled are kept apart. The Alaska LNG lines are a model.
3. Definitions, the open questions, and the primary sources (SEC, DOE, EIA, company releases, no market-report seller).
