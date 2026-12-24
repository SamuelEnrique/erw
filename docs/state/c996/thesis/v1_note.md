# Note on geothermal_thesis_v1.md (chain 996, the writer, 24 December 2026)

**What it is.** 16 pages, 29 cards (14 core, 15 edge), 134 sources cited (129 pages, 5 ERW tables), 20 data files, an appendix of 25 sums. Words before the references: 10,703 counting every token with a letter or a digit; 11,701 if the bars of the tables are counted as words (a plain split). No card is over 140 by either count.

**What the records lacked.** A headcount for 26 of 29 companies, a total raised for 25, a founding year for 11, a founder for 10. Sums for 8 venture rounds (6 with none, 2 in pounds or euros). Investors for every Form D. Leads and investors of Fervo's Series A to E (its site is closed). Place and standing of Critical Energy and Hephae. GA Drilling's round of USD 44.1 million was refused for want of a date, so the card and the totals leave it out.
**What the market report lacked.** A source open to the reader for every fact it took from the closed trade publication, the newsletters and five company sites: none of those ids is cited (S9, S10, S12, S29, S31, S33, S39, S44 to S46, S49, S54, S65, S75, S88, S95, S98, S103, S111 to S135). Fervo's revenue outlook for 2027 as a figure. The Congressional Budget Office's paper. A decision of Nevada's commission.

**What I added** (no new id: each is a new passage of a page already numbered).
- S201, https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm: Note 9's table of preferred stock (shares, issue price, carrying value of each of eleven series; total 279,995 thousand shares, USD 1,022,942 thousand); "Stock Split means the 0.7194-for-1 reverse stock split"; the conversion "resulting in 201,428,559 additional shares of Class A"; depths and temperatures of Project Red and Cape Phase I; warrants held by Centaurus Capital LP. From these: page 6, the price of each round on the listed share's basis, which the report of 22 December did not have.
- S202, https://www.sec.gov/Archives/edgar/data/1853868/000162828026072482/frvo-20260930.htm: "As of November 5, 2026 ... 287,225,439 ... 7,795,412" shares.
- S14, https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm: "Expected total cost for GeoBlocks 1 through 3 remains approximately $7,000 per kilowatt"; 36 MW in operation, 466 MW under construction; "Revenue in 2027 remains unchanged from the Company's prior outlook".
- S38, https://www.sec.gov/Archives/edgar/data/1853868/000162828026055942/exhibit991earningsrelease8.htm: Sawtooth 7, "nearly 19,500 feet in a 460°F resource ... just 21 days".
- S106, https://stockanalysis.com/stocks/frvo/history/: close USD 17.64 on 23 December 2026, USD 7.79 on 5 November 2026.
- S237, https://ugv.co/portfolio: Hephae's tools above 210°C with a roadmap to 300°C; three of the 29 in one portfolio.
- From the ERW tables, recomputed: the fleet by state (T4), the queue by year of entry counting type geothermal alone (115 requests of 2001 to 2020, where the report of 22 December had 116 with hybrids), the November 2026 vintage of EIA-860M.

**Tables used.** T1 geothermal_additions_annual; T2 lbnl_interconnection_queue; T3 nlr_atb_electricity_costs; T4 eia860m_operating_generators; T5 eia860m_planned_generators (all at C:/Users/Shared/Documents/erw/warehouse/output/, read by `sums.py`).

**Hosts I opened** (only with `warehouse/thesis/read_page.py`, one page a command).

| Host | Robots | Terms | Pages |
|---|---|---|---|
| sec.gov (`/Archives/edgar/data/`) | allowed | not read again by me: the gatherers' notes hold them, and only the company look-up is closed | 4 filings (S201, S202, S14, S38), several finds each |
| stockanalysis.com | allowed | one page only, so not needed | 1 (S106) |
| ugv.co | allowed | one page only | 1 (S237) |
| cbo.gov | the robots file answers HTTP 403: refused, nothing read | | 0 |

**Searches.** 7 of about 25 (Fervo in December 2026; Nevada's commission; Mazama, Quaise, Sage and XGS in December 2026; four on missing round sums). They found nothing after 22 December that the report lacks, and no open primary page for the missing sums; no search summary is used as a source.

**Names joined** (one alias table, `ALIAS` in `sums.py`): Breakthrough Energy Ventures Select Fund I, L.P. to Breakthrough Energy Ventures; DCVC Climate Select L.P. (both spellings) to DCVC; Congruent Continuity Fund I, LP to Congruent Continuity Fund I; Technology Impact Growth Fund II, L.P. to Technology Impact Growth Fund II; Energy Climate Capital I, LLC to Energy Climate Capital I; Devon Technology Ventures Holdings, L.L.C. to Devon Technology Ventures; Centaurus to Centaurus Capital (the prospectus names Centaurus Capital LP); Nabors to Nabors Industries; both long forms of the Grantham Foundation to Grantham Foundation; ClearSky Fund IV to ClearSky; Obvious to Obvious Ventures; Ormat to Ormat Technologies; U.S. Department of Energy, Department of Energy and Geothermal Technologies Office to US Department of Energy; Chubu Electric Power Co., Inc. to Chubu Electric Power. Not joined: ARPA-E and its department; Temasek and Temasek Trust. Added by hand from pages (`EXTRA_LINKS`): Aligned Climate Capital for XGS and Darcy, Büetigen for Darcy.

**What I was unsure of, and decided.**
- Scope by a stated rule (page 2); Fervo is carded as the niche's one exit and largest company, with the rest.
- Mazama's USD 135 million is counted whole as a venture round though the page says it includes a Series B; Quaise's Series B is counted at Nabors's USD 35 million only; Sage's financing of 2021 and Bedrock's round of 2023 are classed venture equity; Aligned's "initial investment" in XGS is classed venture equity though the page names no security (page 8 says so).
- Fervo's Series E (December 2025, no day given) is kept outside the twelve months. Hephae's SAFEs are counted once. TLS's EUR 13.3 million and Eavor's "$182 million" (currency not stated) are in no total.
- The floor price of USD 90.3 per MWh rests on an "if" (all of the USD 4.7 billion added being the Google contract's); the page says so twice.
- Card taglines carry no id: each repeats the cited lines under it. Ids below S201 are cited as the report of 22 December read them; I read again only S14, S38 and S106.
- The data file of beliefs holds each belief and its settling fact; the evidence is in the page's table.

**With another hour.** Read each Department of Energy selection page again for dates; look for Sage's Series A and Zanskar's Series C lead on investors' own pages; add monthly output of Cape Station's first block if EIA-923 has it; draw the visuals as images from the data files; cut the tables until a plain split also counts under 11,000.
