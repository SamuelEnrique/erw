# Verdict, reader b: Geothermal power in the US (geo_t2b.md)

**NOT YET. Score 5 out of 10.**

How it was checked: web search was refused (the session's allowance was spent), so every check below is a page read directly with `read_page.py` on 21 December 2026: SEC filings, company sites, BLM, DOI, EIA, and the trade press (ThinkGeoEnergy). Pages whose robots file shuts Claude out (fervoenergy.com, TechCrunch, congress.gov, the Nevada commission) were not read. Rows I did not open are marked as such.

## 1. The bar

| Line | Result | Reason |
|---|---|---|
| 1. Niche sharp | Pass | In scope, out of scope and five sub-segments are clean; heat, lithium, storage and waste heat are ruled out with reasons. |
| 2. Trends | Pass, weakly | All figures match the listed values and the series are real EIA ones on this niche. But two of the three titles say "little changed", and none shows what is moving this market (capital, contracts, wells, leases). |
| 3. Companies and rounds | **Fail** | Four of the private rounds are wrong or missing against public announcements: TerraWave (row says stage, investors not known), Critical Energy (no amount, a minor investor named), Hephae (Series A not named, no investor), XGS ("not disclosed" for a disclosed round). |
| 4. Last twelve months | **Fail** | The events listed are real and mostly dated right, but Amazon's place behind the Zanskar contract, Fervo's renegotiated delivery dates, the Ormat and Oriah agreement, the Ormat and Switch contract and two federal lease sales are absent. |
| 5. Open questions | Pass, weakly | They are this market's real questions. Two are answered or misframed by facts in the report's own sources (price; demand beyond Google). |
| 6. Neutral | Pass | No winner picked, no recommendation. The short seller's claims are labelled unproven. |
| 7. Forbidden items | **Fail, minor** | No projection drawn as data, no report mill, no pitchbook.com, no battery title, no held-grid figure. Filler and broken sentences do appear (faults 8 and 9). |

## 2. Faults, most serious first

**1. The capital table's TerraWave row is wrong, and the report's own source points to the answer. Blocks showing. Search and checks.**
- Report: "2026-12-06 | TerraWave Energy | raise | 22 million USD | not disclosed"; "raise, its stage not named (a headline listed in the company's own newsroom)"; "Backed by UP.Partners."
- True: an oversubscribed seed round led by Square One Labs, with Ormat New Ventures (the venture arm of Ormat), Doral Energy-Tech Ventures, Trust Ventures, UP Partners and others, announced 3 December 2026, not 6 December.
- Read: new-techeurope.com, 3 December 2026; thinkgeoenergy.com, 7 December; isra-tech.net, 6 December. All three are linked from the newsroom page the report cites (S86). The reader took the headline and its date and did not open the link.
- A partner would notice at once: Ormat, the sector's main strategic, is an investor and the report does not know it.

**2. Critical Energy's round has no amount and names the wrong investor. Blocks showing. Search and checks.**
- Report: "Investment, June 2026, from MaC Venture Capital". The round is also absent from the Capital table and from the year list.
- True: USD 22 million seed, June 2026, led by Susa Ventures and Upfront Ventures; MaC was a participant, with Susquehanna Sustainable Investments, Underground Ventures and others, and venture debt from Silicon Valley Bank (thinkgeoenergy.com, 18 June 2026).
- Critical's home page (S90, cited) lists the headline "SpaceX alum nabs $22M" directly above the MaC line that was used. TerraWave's round of the same size got a capital row on a headline alone; this one did not.

**3. Fervo's older contracts are slipping to the early 2030s and the report presents them as the next expansion. Blocks showing. Search and writer.**
- Report: Southern California Edison "signed two contracts with Fervo for 320 MW in total from the next expansion of Cape Station". It is then offered in the open questions as evidence of demand beyond Google.
- True, from Fervo's 10-Q for 30 September 2026 (S22, a source the report cites several times): "we are currently renegotiating the delivery timing under certain of our existing Cape Station Phase II PPAs, with delivery expected to occur in the early 2030s." The 10-Q does not name the buyer; the next blocks (4 to 11) now serve Google. The row rests on an older EIA article (S69).
- The same 10-Q says Fervo has approximately 300 MW of interconnection and transmission rights for its next project, "insufficient to support the 396 megawatts of capacity contracted under our Google PPA". The report's Risks table has no transmission risk at all, although the lawsuit it cites pleads the point (about 290 MW of rights on a route scheduled to retire before Phase II's planned 2028 start).
- These are the two most decision-relevant facts on the sector's leading company, and they are in the file's own sources.

**4. Amazon is missing, which breaks the "one buyer" argument. Blocks showing. Search.**
- Report: "Much of the new contracted demand leads back to one buyer, Google"; "How wide is demand for new geothermal power beyond Google?" It lists the other buyers as Southern California Edison, NV Energy and nine California aggregators.
- True: the 100 MW Zanskar contract with NV Energy is to supply Amazon's data centers near Reno, announced by Amazon in May 2026 (thinkgeoenergy.com, 12 May 2026). Ormat also signed Switch, a data center company, for about 13 MW over 20 years in January 2026 (Ormat 10-Q, S44, cited by the report).
- The report treats the Zanskar contract as plain utility demand. The word Amazon does not occur in the report.

**5. "No price per MWh" is left as a dead end while cost and contracted revenue sit in the cited source. Should be mended. Writer.**
- Report: "The year's announcements give the megawatts and the term of each contract, and no price per MWh."
- True as far as it goes, but Fervo's third-quarter release (S26, cited) gives contracted revenue of about USD 11.9 billion on 1,054 MW, up from USD 7.2 billion on 658 MW before the Google contract. That is about USD 4.7 billion for 396 MW over 15 years, or roughly USD 90 per MWh if it ran every hour (my arithmetic).
- The same release gives about USD 7,000 per kW for blocks 1 to 3, a target of USD 5,500 per kW for the Google blocks and USD 3,000 long term. The report contains no cost figure for any plant. For a venture reader this is the largest gap.

**6. Hephae's round is a Series A with named leads. Should be mended. Search and writer.**
- Report: "equity round, part of it from the conversion of SAFEs", with the Investors cell reading "the conversion of SAFEs, June 2026"; and "Backed by Elemental Impact."
- True: USD 17.8 million Series A, announced July 2026, co-led by Susquehanna Sustainable Investments and Underground Ventures, with Centaurus Capital, Nabors Industries (existing investor), Future Ventures, Grantham Foundation, Elemental Impact and others (thinkgeoenergy.com, 21 July 2026). The Form D figure (17,800,464) is right.
- An instrument is printed where investors belong. A check that the Investors cell holds a name would have caught it.

**7. XGS Energy's latest round is given as "not disclosed". Should be mended. Search.**
- True: USD 13 million closed in March 2025, with new investors Aligned Climate Capital, ClearSky, ClimateIC and WovenEarth Ventures (thinkgeoenergy.com, 27 March 2025), after a USD 20 million raise in 2024. "Not disclosed" states something false about the company; "not found" would have been honest.
- Its row stops at 11 April 2026. XGS began drilling its New Mexico well on or before 17 December 2026 and was selected for two DOE programs (its own site; thinkgeoenergy.com).

**8. The federal lease total misses two sales that the report itself cites. Should be mended. Writer and checks.**
- Report: "USD 42.4 million in geothermal lease sales so far in 2026 ... As of 17 November 2026, a further sale, in Idaho, took winning bids totaling USD 7,924,129."
- True: there were three further sales. Nevada, USD 4.83 million on 60 parcels (BLM, 20 October 2026, S17) and California, about USD 3.7 million on 16 parcels (BLM, 28 October 2026, S16). Both are pinned as citations to the Idaho line and never mentioned. The year is about USD 58.9 million, not about USD 50.3 million.

**9. Broken, stub and repeated sentences. Should be mended. Writer and checks.**
- "Owned by Blackstone (funds managed by Blackstone Infrastructure Partners), CDPQ and Invenergy management it in June 2023." Not a sentence.
- "TerraWave Energy: raise, USD 22 million." and "Hephae Energy Technology: equity round, part of it from the conversion of SAFEs, USD 17,800,464, from the conversion of SAFEs, June 2026." Database rows, the second saying the same thing twice.
- "Series B, within a larger raise of new capital, USD 135 million of new capital, the Series B included; the Series B alone is not stated".
- "Lease receipts show what bidders paid" says nothing.
- Timing: the Stage paragraph is repeated almost word for word by the four Evidence bullets under it. The year list then repeats most of the Capital table and four of the Policy items.

**10. The Ormat and Oriah agreement is not in the year list. Should be mended. Writer.**
- 7 December 2026: exclusive access to about 185,000 acres and up to 1 GW of enhanced geothermal (Ormat release, S83). It appears only inside a company row, while two stub financings two weeks old get lines.

**11. The trends are the wrong ones for a venture reader. Should be mended. Search (choice of series).**
- "US geothermal capacity in operation little changed", "US geothermal capacity factor little changed in December from a year before". True and dull. The capacity factor compares one December with another and draws no meaning from it.
- Trend 1's title says "still below its high", but the Fact never gives the high (16,367 thousand MWh in 2023) and compares with 2020 instead.
- Trend 2 cites S21, Fervo's release, for a fact about The Geysers.

**12. The capital paragraph omits the lead of the largest round. Minor. Writer.**
- "Quaise Energy's: Series B ... from Nabors Industries, Idemitsu, JERA." The company row correctly says Prelude Ventures led the first close. Two investor lists for one round.

**13. Policy: the core credit fact is missing. Minor. Writer.**
- It reports the foreign-entity rules for sections 45Y and 48E, but never says what credit a geothermal plant can still earn or until which construction year. The rest is mostly lease-sale receipts.

**14. Padding rows. Minor. Writer.**
- Enel Green Power North America (sold out in January 2024) is not in the market. Constellation and Berkshire Hathaway Energy repeat what the Calpine and BHE Renewables rows say.

**15. Sources. Minor. Search.**
- No report mill. Two plaintiffs' law firm pages (S14, S15) and a short seller (S20) are labelled for what they are. Cyrq's plant list leans on 2023 slides (S76), though its own site confirms the four plants today.

## 3. The rows

### Capital
| Row | Verdict |
|---|---|
| Fervo, conditional commitment, up to USD 4.8 billion | Right (8-K exhibit, 16 December 2026) |
| Ormat, share offering, USD 592.9 million net | Right (8-K). Gross is about USD 600 million |
| TerraWave, USD 22 million | **Wrong**: seed, led by Square One Labs, announced 3 December |
| Mazama, USD 135 million | Right (company release, 17 September 2026) |
| Quaise, Series B, USD 180 million | Right on amount and date; lead (Prelude Ventures, first close) left out |
| Hephae, USD 17,800,464 | Amount right; **wrong** by omission of Series A and its leads; the Investors cell holds no investor |
| Fervo, IPO, USD 2.2 billion gross | Right (10-Q: 80.5 million shares at USD 27) |
| Zanskar, USD 40 million facility | Right on amount and month (trade press, 17 April 2026); co-leads not opened |
| Ormat, USD 1 billion convertible notes | Could not fully verify; trade press gave USD 875 million on 18 March, which fits an upsized close |
| Fervo, USD 421.4 million credit agreement | Could not verify (not opened) |
| Zanskar, Series C, USD 115 million | Right (company release, 21 January 2026) |
| Sage, Series B, over USD 97 million | Right on amount and date (trade press); co-leads not opened |
| Missing | **Critical Energy, USD 22 million seed, June 2026** |

### Companies
| Company | Verdict |
|---|---|
| Fervo Energy | Status right (Nasdaq: FRVO); delivery slip and transmission shortfall missing |
| Ormat Technologies | Right (NYSE: ORA); Oriah agreement missing from its row |
| Calpine | Right (725 MW, 13 plants); owned by Constellation, consistent with trade press of 30 January 2026 |
| Atlantica | Right (vehicle controlled by Energy Capital Partners funds, 6-K) |
| Quaise Energy | Right |
| Mazama Energy | Right |
| Sage Geosystems | Right |
| Zanskar | Round right; Amazon behind its contract missing |
| XGS Energy | Status right; **round wrong** ("not disclosed"; USD 13 million, March 2025) |
| Rodatherm Energy | Right (Series A, USD 38 million, September 2025) |
| Invenergy | Right on facts (June 2023, about USD 1 billion); the ownership sentence is broken |
| University of Utah | Not opened beyond the Ormat release, which agrees on up to USD 35 million |
| SLB | Right on the two projects (Ormat release) |
| Nabors Industries | Right (NYSE: NBR; 14% fully diluted; USD 35 million) |
| Google | Right |
| Meta Platforms | Could not verify the link to the project today (not opened) |
| NV Energy | Right; Amazon missing |
| Southern California Edison | **Misleading**: 320 MW is right (EIA), "the next expansion" is not safe (fault 3) |
| BHE Renewables | Could not verify the 345 MW (not opened); ten plants agrees with another cited filing |
| Constellation Energy | Right |
| Berkshire Hathaway Energy | Not opened; duplicate row |
| Cyrq Energy | Plants and USD 88 million sale right; its owner is not given. A filing the report cites (S42) speaks of "CERC Macquarie" at the Salton Sea, which I read as Cyrq and Macquarie but could not confirm |
| Enel Green Power North America | Not opened; not a participant today |
| Controlled Thermal Resources | Right: merger still pending at late November; the company says it has raised over USD 285 million privately, which the "not disclosed" cell omits |
| Eavor | Not opened; the company's press page shows no later round |
| Oriah Geothermal | Right |
| TerraWave Energy | **Round wrong** (fault 1) |
| Hephae Energy Technology | **Round incomplete** (fault 6) |
| Critical Energy | **Round wrong** (fault 2) |

Missing companies a principal would name: Amazon as a buyer; Power Planet (enhanced geothermal in Nevada, backed by EIG in August 2026); Birch Geothermal; GreenFire Energy; Ignis H2 Energy; and the equipment suppliers Baker Hughes and Turboden (supply agreement with Fervo covering 1.7 GW, April 2026).

## 4. What a principal would still want
- Cost per kilowatt and an implied price for the leading developer, with drilling progress; the numbers are in the cited filings.
- One table of every signed contract: seller, true end buyer, megawatts, start year, and whether approved, renegotiated or conditional.
- What the credit is worth to a geothermal plant and until when, and Fervo's share price fall since its IPO as a fact of its own, not a clause in a lawsuit line.

## 5. What is strong, and should not be broken
- Status discipline: conditional loan, unclosed purchase, unapproved contracts, unproven claims are each said plainly.
- Primary sourcing: most lines rest on SEC filings, agencies or company releases, and the figures I opened match them.
- The scope and sub-segments, and a stage paragraph that separates hydrothermal, enhanced, superhot and closed-loop.
