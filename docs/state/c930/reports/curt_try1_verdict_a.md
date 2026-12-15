# Verdict A on curt_try1 (Curtailed wind and solar power and where the surplus goes), read 15 December 2026

NOT YET. Score 3 of 10 for "I would forward this to a partner".

How this was checked: the whole file was read first. Web search ran out after 7 searches (the session's shared search budget was spent), so the rest of the checking was done by reading pages directly: the report's own sources (S7 the CPUC decision PDF in full text, S8, S9 the letter PDF in full text, S10, S11, S12, S13, S15, S16, S17, S18, S19, S20, S2), Arevon's, Ormat's and MN8's releases, two pv-tech articles, the Cleary Gottlieb deal note, Clean Power Alliance's own page and the Western Energy Markets benefits page. Where a status rests on general knowledge and not on a page read today, the row says so.

## The bar, line by line

| Bar line | Pass or fail | Reason |
|---|---|---|
| 1. Niche defined sharply | Fail | The title and the curtailment half are sharp (CAISO, monthly MWh and share), but the in-scope list widens it to all California renewable supply, PPAs, federal permits, offshore leases and transmission, and the outlet half leaves out the Western Energy Imbalance Market, the export path in use since 2014 |
| 2. Every trend: real number, real series, source | Pass, weakly | Both charts are real CAISO series and the figures I could check equal the listed values (January to November 2026 sums to 5,137,255 MWh), but both trends come from one table, the second is the normal seasonal shape, and the "where the surplus goes" half has no number at all |
| 3. Companies right, status and latest round | Fail | 8 of 12 companies are "Not stated", including Google (Alphabet) and PG&E; Intersect is described with assets that were spun off to IPX Power; MN8's start date and capital are wrong; the Arevon capital row says "not disclosed" for lenders the release names |
| 4. Last twelve months | Fail | The events listed are real and mostly dated right, but one misstates its own source (Buttonbush "amounts not disclosed"), four are off the niche, and the ones that matter most for curtailment are missing (the July 2026 federal begin-construction deadline, EDAM's committed joiners and the Markets+ split, the IPX Power spin-out, WEIM) |
| 5. Open questions | Fail | Two of four rest on premises their own sources contradict (Intersect's California output, the transmission plan's drivers), and the Risks table's "Not known" on EDAM joiners is answered by S10 |
| 6. Neutral | Pass | No winner picked, nothing recommended |
| 7. None of the forbidden items | Fail | No projection, report mill, pitchbook or held-grid figure, and no trend or title about storage; but there are filler and circular sentences, quoted below |

## Faults, most serious first

1. Open question built on a false premise (Intersect).
   Words: "How much of Intersect Power's solar-plus-storage output in California goes to Google's datacenters rather than to other buyers? Google bought the developer as part of its plan to power its datacenter expansions in the US, and no split of the output is given [S6]". Also, in Capital: "Google completed its USD 4.75 billion acquisition of Intersect Power, a developer whose initial focus is solar-plus-storage in California and Texas", and in the Intersect row: "its initial focus is solar-plus-storage in California and Texas".
   What is wrong: Intersect's grid-tied solar and storage business, its operating assets in Texas and its operating and in-development assets in California, was not part of the acquisition. It was spun off into a new independent power producer, IPX Power, majority-owned by TPG Rise Climate, which "will focus on co-located solar and battery energy storage system (BESS) projects, primarily across Texas and California". Google bought the development team and the co-located data-centre-and-power pipeline (first site in Haskell County, Texas). The "California and Texas solar-plus-storage" focus belongs to IPX Power, not to Google's Intersect, so the question asks about output Google does not own. The deal closed about 10 March 2026, USD 4.75 billion in cash plus assumed debt.
   Pages: https://www.pv-tech.org/google-finalises-intersect-acquisition-to-bring-data-centre-power-in-house/ ; https://www.clearygottlieb.com/news-and-insights/news-listing/alphabet-completes-4-75-billion-acquisition-of-intersect-power
   Tool at fault: search (read only a headline, not the deal terms) and writer (attached a headline phrase to the wrong company). Blocks showing.

2. Open question and a risk answered by their own sources.
   Words: "More than half of its projects, and more than half of its estimated cost, are driven by forecasted load growth, and the approval release does not say what drives the rest [S13]".
   What is true: the same CAISO release says "Most of the remaining projects are needed to access resource development basins" identified by the CPUC, that is, to reach new renewable supply. The question's premise is false.
   Words: Risks table, "Not known": "Which further utilities have dates to join the market".
   What is true: S10, cited elsewhere in the report, lists them: Portland General Electric in October 2026; LADWP, the Balancing Authority of Northern California (with SMUD), Public Service Company of New Mexico and Turlock Irrigation District in 2027; Imperial Irrigation District in 2028; NV Energy and Idaho Power evaluating. S11 also names LADWP and Turlock for 2027.
   Pages: https://www.caiso.com/about/news/news-releases/iso-board-of-governors-approves-2025-2026-transmission-plan ; https://www.caiso.com/about/news/news-releases/edam-is-live-pacificorp-and-caiso-successfully-launch-new-market-may-1
   Tool at fault: checks (a "not given", "does not say" or "not known" claim must be tested against the full text of the sources the report already holds) and writer. Blocks showing.

3. Company status left blank for most rows.
   Words: "Not stated" in the Status column for CAISO, PacifiCorp, PG&E, Clean Power Alliance, Avantus, Arevon Energy, MN8 Energy and Google; Google's Ticker cell is empty.
   What is true: Google LLC is a subsidiary of Alphabet Inc. (Nasdaq: GOOGL, GOOG); the Cleary note is titled "Alphabet Completes $4.75 Billion Acquisition of Intersect Power". Pacific Gas and Electric Company is the utility subsidiary of PG&E Corporation (NYSE: PCG). PacifiCorp is a subsidiary of Berkshire Hathaway Energy. CAISO is a nonprofit public benefit corporation. Clean Power Alliance is "a California Joint Powers Authority and an administrator of a Community Choice Aggregation (CCA) program", not-for-profit (cleanpoweralliance.org/about-us). Avantus is private, "Backed by strategic investment from KKR and EIG", which its own release, S18, says. Arevon and MN8 are privately held. (PG&E, PacifiCorp and CAISO statuses are general knowledge; their own pages read today did not state them.)
   Tool at fault: search (no status lookup per company) and checks (a "Not stated" status should block, since the bar requires it). Blocks showing.

4. The second half of the niche has no number.
   Words: the title "where the surplus goes"; the definition "the outlets for the surplus covered here are exports to neighbouring states through the Extended Day-Ahead Market and battery storage in California".
   What is wrong: both trends are drawn from one table, iso_curtailment_monthly, and the second (share curtailed "peaked in April, then fell") is the seasonal shape every year shows, not a trend. Nothing measures exports, battery charging or the price signal of surplus. CAISO prices may be shown, and negative or zero midday prices are the plainest number for where a surplus goes; CAISO also publishes Western Energy Markets quarterly benefits reports (latest Q3 2026, posted 29 October 2026) and EDAM monthly performance reports, which the tool did not read. I could not confirm that these give EDAM transfers in MWh.
   Page: https://www.westernenergymarkets.com/pages/about/quarterlybenefits.aspx
   Tool at fault: search (one table drawn twice; no second series sought for the outlet half). Should be mended; for this title it comes close to blocking.

5. Trend 1 implies EDAM cut curtailment, and the data contradicts it.
   Words: "though September and October 2026, at 163,495 and 154,268 MWh, were below the 168,929 and 235,941 MWh of September and October 2025 [E1]. The Extended Day-Ahead Market opened on 1 May 2026 and lets excess renewable energy that might have been curtailed in California be scheduled for export to neighbouring states [S10, S11]." Trend 2 repeats the move: "CAISO's market performance report for April 2026, the month before the Extended Day-Ahead Market opened, ...".
   What is wrong: placing the EDAM opening right after the autumn dip invites a causal reading that nothing supports, and the same Fact gives November 2026 at 192,592 MWh against 22,747 MWh a year earlier, more than eight times as much, after EDAM opened. A partner would catch this at once.
   Tool at fault: writer (juxtaposition of a policy event with a data move) and checks (no test for implied causation). Should be mended.

6. A timeline event misstates its source.
   Words: "Avantus signed 20-year power purchase agreements with Pacific Gas and Electric Company (PG&E) for Buttonbush 1A and 1B, providing solar generation and battery storage in amounts not disclosed [S18]".
   What is true: the release gives 800 MW of solar and 3,200 MWh of battery storage, the initial phases of the Buttonbush Solar Center in western Kern County, subject to CPUC approval. It is the largest contract in the report and its size is the point.
   Page: https://finance.yahoo.com/energy/articles/avantus-deliver-reliable-affordable-clean-130300149.html (S18)
   Tool at fault: writer (did not carry the figures) and checks ("not disclosed" not tested against the source). Should be mended.

7. Capital row says "not disclosed" for named investors, and calls project finance a round.
   Words: "| 2026-03 | Arevon Energy | financing package | USD 920 million | not disclosed | S4 |"; Arevon's company row: "financing package, USD 920 million, March 2026" under "Latest round".
   What is true: Arevon's release of 11 March 2026 names a USD 482 million debt facility with CIBC as left lead arranger and ING Capital, NORD/LB, Santander and Zions; USD 169 million of preferred equity from Goldman Sachs Alternatives; and a USD 268 million tax credit transfer with an unnamed corporate buyer. It is non-recourse project finance for one 300 MW / 1,200 MWh battery, not a company round; a venture reader will misread it in a "Round" column.
   Page: https://arevonenergy.com/news/releases/arevon-closes-920-million-in-financing-for-its-1200-megawatt-hour-nighthawk-energy-storage-project-in-california/
   Tool at fault: search (stopped at a roundup, S4, instead of the company's release) and writer (labels). Should be mended.

8. MN8's date and capital are wrong.
   Words: "Runs the tolled standalone Pome battery in Poway, California, in commercial operation since May 2026" and Latest round "not disclosed"; in the open questions, "New batteries entered commercial operation in Poway and Visalia in 2026".
   What is true: MN8's own release of 19 May 2026 announces Pome's completion and commercial operation "in late 2025"; the May 2026 item is the announcement. Arevon's Nighthawk in Poway was still under construction at its March 2026 financing, "expected later this year", so Poway's 2026 entry is unsupported. MN8 raised USD 325 million of convertible preferred in 2024 (USD 200 million from Mercuria, USD 125 million from Ridgewood Infrastructure), and completed its acquisition of Greenbacker on or about 2 December 2026 (cash and equity, up to about USD 375 million; 6.2 GW combined).
   Pages: https://www.01net.it/mn8-energy-brings-100-mw-400-mwh-battery-storage-project-online-in-southern-california/ (copy of the Business Wire release); https://www.pv-tech.org/goldman-sachs-renewable-power-mn8-us325-million-private-placement ; https://www.pv-tech.org/mn8-expands-us-renewable-and-storage-portfolio-to-6-2gw-with-greenbacker-acquisition/
   Tool at fault: search (no company-level capital lookup) and writer (took the press date as the operating date). Should be mended.

9. The year's events that matter most are missing, and off-niche ones fill the list.
   Missing: the 4 July 2026 begin-construction deadline under the July 2025 federal budget law for wind and solar to keep the 45Y and 48E credits (otherwise in service by the end of 2027), which governs how much new solar CAISO will have to absorb from 2027 (general knowledge; not searched, the budget was spent); EDAM's committed joiners and dates (fault 2) and the rival Markets+ that several Western utilities chose, which bounds the export outlet; the IPX Power spin-out (fault 1); MN8's Greenbacker acquisition (fault 8); California's notice of intent to sue over the Golden State Wind lease, dated 23 June 2026, which is the very document cited as S9.
   Off-niche: "2026-04-27: The United States Department of Interior agreed with Golden State Wind to end its offshore lease..." (an undeveloped offshore lease produces no curtailed output); "2026-01-23: The U.S. Department of Energy announced it will restructure or eliminate USD 83.6 billion in loans..." (S2 names no California project; it also says the money goes toward gas, nuclear and coal, not "gas and nuclear" alone); the Vistra row, present only for a post-fire cleanup at Moss Landing (EPA, 8 September 2026).
   Tool at fault: search (relevance filter lets general California and federal renewables news in; no query for market-footprint and federal-credit events). Should be mended.

10. No venture-stage company anywhere.
   The 12 companies are a nonprofit grid operator, four utilities and buyers, five project owners and Google. The investors on the committee will find nothing investable: no company in flexible load, long-duration or thermal storage, hydrogen from surplus, or curtailment forecasting and trading software is named. A missing company is a weakness, not a failure, but for this audience it is the main reason they would not forward it.
   Tool at fault: search. Should be mended.

11. Filler and circular sentences (bar line 7).
   "Curtailed wind and solar power is the wind and solar output that the California Independent System Operator (CAISO) curtails on its grid" (defines curtailed by curtails).
   "Curtailment: the cutting back of renewable output; on CAISO's grid it is excess renewable energy that gets curtailed [S11]" (circular).
   "Stage: not clear from the sources." (says nothing).
   "Emissions rules for fossil fuel-fired power plants: they govern other fuels, not curtailment or where the surplus goes" (excludes what no reader would include).
   "The companies are California's grid and market operator; four utilities and power buyers that contract for solar and storage output or join its day-ahead market; six developers and owners of solar and battery projects in California; and Google, which bought one of those developers" (restates the table).
   "CAISO's market performance report for April 2026 ... states that curtailment of renewable energy rose from March and that most of it continued to be solar" (restates the chart; S19 gives no figure).
   Tool at fault: writer, and checks (a filler test). Should be mended.

12. Scope sprawl.
   Words: "Solar and wind supply for California's grid: its power purchase agreements, federal permits and leases, and federal finance" and "California's transmission planning and its rules for buying new resources".
   What is wrong: these turn a sharp niche into "California renewables", and they are what let faults 9's off-niche events in. Meanwhile the out-of-scope reason for nuclear, "firm output that is neither wind nor solar nor an outlet for their surplus", misses that inflexible must-run output is one of the causes of midday oversupply.
   Tool at fault: writer (scope built from whatever sources were found). Should be mended.

13. Policy section is accurate but thin.
   Words: "the California Public Utilities Commission set a requirement in place of a cap on storage: at least one-quarter of each load-serving entity's procurement under the decision must come from long-duration storage, clean firm resources or both [S7]".
   What is true: D.26-02-057, adopted 26 February 2026 and issued 5 March 2026, orders 6,000 MW of net qualifying capacity (2,000 MW each by 2030, 2031 and 2032); long-duration means at least eight hours of discharge, clean firm at least an 80 percent capacity factor. The report omits the size, leaves "in place of a cap on storage" unexplained (the proposed decision had a 50 percent storage cap, removed), and does not say why it bears on curtailment (eight-hour storage takes up more midday surplus). It helps a little; as written it reads as padding.
   Tool at fault: writer. Minor.

14. References and labels that look machine-made.
   S9 is titled "600 WEST BROADWAY, SUITE 1800 SAN DIEGO, CA 92101 Public: (619) 738-9000": it is the California Attorney General's letterhead; the document is California's notice of intent to sue under the Outer Continental Shelf Lands Act. S2 and S3 are the same pv magazine story in two editions; E1 and E2 are the same table listed twice; there is no S1; S18 is a press release read through Yahoo Finance rather than Avantus's own page. The Trend 1 chart ends November 2026 while the Trend 2 chart, from the same table and retrieval, ends October 2026, with no word on why. The PPA entry in Terms ("Avantus's agreements of 2026 run 20 years") puts a company fact into a definition.
   Tool at fault: checks (reference titles, duplicates) and writer. Minor.

15. Storage weight.
   No trend or title is about storage, so the bar is not broken, but 5 of the 12 companies (Arevon, MN8, Ormat, Vistra and, through its batteries, Avantus) and one of the two capital rows are there for a battery. A reviewer holding the no-storage rule may read it as a storage report under another title. Tool at fault: search. Minor.

## Company and capital rows

Companies
- CAISO: role right; status wrong ("Not stated"; it is a nonprofit public benefit corporation; general knowledge).
- PacifiCorp: role right (EDAM's first participant, about 12 GW per S11); status wrong ("Not stated"; subsidiary of Berkshire Hathaway Energy; general knowledge).
- Portland General Electric (POR, public): right; joining 1 October 2026 per CAISO's blog of 29 September 2026; actual go-live could not verify.
- Pacific Gas and Electric Company: role right; status wrong ("Not stated"; subsidiary of PG&E Corporation, NYSE: PCG; general knowledge).
- Clean Power Alliance: role right; status wrong ("Not stated"; a California joint powers authority running a CCA, not-for-profit, per its own page).
- Avantus: role right; status wrong ("Not stated"; private, backed by KKR and EIG per S18 itself); latest round could not verify.
- Arevon Energy: role right; status wrong ("Not stated"; privately held); "latest round" mislabelled, it is project finance for Nighthawk, amount and month right (11 March 2026).
- MN8 Energy: wrong (Pome in commercial operation since late 2025, not May 2026; status private; 2024 USD 325 million convertible preferred from Mercuria and Ridgewood; Greenbacker acquisition completed about 2 December 2026).
- Ormat Technologies (ORA, public): right (NYSE, also Tel Aviv); Shirk 80 MW / 320 MWh in Visalia announced in commercial operation 12 March 2026.
- Intersect Power: wrong (a Google subsidiary since about 10 March 2026 is right, but its California and Texas solar-plus-storage assets went to IPX Power, majority TPG Rise Climate).
- Google: wrong (status "Not stated", no ticker; subsidiary of Alphabet Inc., Nasdaq: GOOGL, GOOG).
- Vistra (VST, public): right on status and ownership of the Moss Landing battery site (EPA, 8 September 2026); its place in this niche is weak.

Capital
- 2026-03, Intersect Power, acquisition, USD 4.75 billion, Google: amount and month right (cash plus assumed debt); the description of what was bought is wrong (fault 1).
- 2026-03, Arevon Energy, financing package, USD 920 million, "not disclosed": amount and month right; investors wrong, the release names CIBC, ING, NORD/LB, Santander, Zions and Goldman Sachs Alternatives; not a round.

## What a principal would still want (three lines)

- A number for where the surplus goes: CAISO midday negative or zero price hours, EDAM and WEIM transfers, or battery charging during curtailment hours, beside the curtailment chart.
- The venture-stage companies that turn curtailed power into revenue (flexible loads, long-duration and thermal storage, surplus-to-hydrogen, forecasting and trading software), with their rounds.
- What sets the size of the surplus from 2027: the federal credit deadlines, the solar and storage build in CAISO's queue, and how far the EDAM footprint reaches against Markets+.

## What is strong (three lines)

- The curtailment series is real, long (June 2014 to November 2026), sourced and arithmetically right; the year-on-year comparison (January to November 2026 at 5,137,255 MWh, 49 percent above 2025) is the kind of number a partner can use.
- It is neutral throughout and keeps clear of held grids, report mills and projections.
- Most dates and figures that it does carry are right against their sources: EDAM's 1 May 2026 launch, the transmission plan's 38 projects and USD 6.7 billion, the CEC's 21,112 MW, Rexford 2's 200 MW and 200 MW / 800 MWh, the court ruling of April 2026 and the appeal of 13 May 2026, the CPUC decision issued 5 March 2026.
