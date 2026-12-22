# Note: small modular reactors in the US (agent-gathered, chain 995)
1. Clock, all `date -u` on 22 December 2026: began 21:49:25 UTC; gathering ended 22:02:59; draft ended 22:11:31; finished 22:31:04 (the clock beside the last run of the check script; this line was corrected after it).
2. The three counts. Companies that file with a securities regulator: 7 listed reactor developers (NuScale, Oklo, X-energy, NANO Nuclear, Deep Fission, Terrestrial Energy, Terra Innovatum), plus Centrus for fuel and Holtec Nuclear Corporation with a registration left on file. Agency records that measure the niche: 4 (NRC application projects, NRC pre-application list, DOE Reactor Pilot Program releases, EIA Uranium Marketing Annual). ERW tables that bear on it: 10.
3. The report: 6,853 words before the references; 86 sources cited (76 pages, 10 ERW tables); 26 companies in five tables; 7 findings; 20 events; 53 marks of arithmetic, the figures behind them redone by `runs/c995/agent/smr_calc2.py` and tested by `runs/c995/agent/smr_check.py`, which ended with exit 0 and 208 checks ok (ids both ways, every series row against its ERW table, counts, words, dashes, forbidden words).
4. Searches: 60 asked and 60 answered, of about 80 allowed (29 while gathering, 31 in the second reading). Pages: about 100 read, after about 47 robots files; the counts before the draft are from my running tally, not a log.
5. ERW tables used: nrc_new_reactor_applications, nrc_advanced_reactor_preapplicants, eia_aeo_electricity, imf_commodity_prices, eia_uranium_marketing_annual, eia_uranium_supply_annual, equity_fundamentals_quarterly, equity_universe, eia_retail_electricity_prices, eia_capacity_factors_annual. All are `public` in the catalogue. No held grid's figure is in the report.
## What could not be found
6. A cost for Clinch River from TVA. A press figure from TVA planning documents exists, on aol.com (names ClaudeBot) and techspot.com (403); tva.com refuses the reader. The report says so and gives no number.
7. A power price for any unit; the cost of HALEU; the amount Meta, Amazon or Google pays; who replaces Bechtel at Kemmerer; money for Westinghouse's eVinci and General Atomics; a round for Aalo or Deployable Energy; Centrus's third-quarter figures (in a PDF not read).
8. Hosts closed and so not read: ans.org, techcrunch.com, aol.com, news.bgov.com (each names ClaudeBot); wnn.world-nuclear.org, tva.com, opg.com, businesswire.com, two investor sites (403). Events only they reported are missing.
## What I was unsure of
9. Kairos's USD 643 million rests on one Energy Central staff post that cites another trade site; Bloomberg's original is on a closed host and Kairos's own page has nothing. It is in the capital sum (USD 368 million) and marked "as reported".
10. Valar: USD 450 million was reported in March and a USD 1 billion Series B in August; no page says whether the first is inside the second. Only the Series B is in the sum.
11. The USD 4 billion for Kemmerer dates from 2021 and the Darlington figure is a Canadian plan converted by its reporter; both are set beside an EIA assumption on a different base. The table says so; the first-page finding leans on three unlike numbers.
12. The public-money sum mixes ceilings of unlike kinds (task orders, an Army programme, reimbursement grants, one reported DOE financing). It is called "ceilings", not spending.
13. The X-energy and Tract agreement is cited only from a title and date on X-energy's news list. The NRC's date for accepting the Illinois application was seen only in a search summary and is not written.
14. Last Energy's Series C was reported complete on 7 January 2026; its announcement may fall before the period, so it is listed and left out of the sum.
## What my own reading found (the draft as its next reader, from 22:11 UTC)
15. The draft's capital finding was wrong by omission: USD 2,437.9 million. NuScale's 10-Q (USD 1,000.0 million of share sales), Oklo's 10-Q (USD 2,288.6 million), Valar's Series B, Blue Energy, Kairos and Standard Nuclear take it to USD 7,164.5 million, and the finding now says the money came through public share sales.
16. A wrong denominator: the Army's USD 2.2 billion was divided by nine reactors; the programme covers more than 20. The division is gone.
17. A stale source: the EIA cost table was the 2023 edition; the April 2026 edition (USD 9,831 per kW) replaced it. A stale numerator: Kemmerer's USD 4 billion is now dated.
18. Three "not found" cells were found: NuScale's exchange, Oklo's cash, Last Energy's round. Radiant's round was dated to 17 December 2025, five days before the period.
19. Later news on first-page findings: Clinch River targets 2033 with no construction date; Kemmerer's contract is to be rebid; Oklo's first Aurora is now 2028 to 2029; Texas awarded up to USD 345 million on 9 December 2026.
## Added to the store
20. `runs/c995/store/smr_store.md` section 9: S65 to S83 (19 sources), the hosts met, the changes they make to the earlier sections, the ids held but not cited, and what was seen only in search summaries. `runs/c995/agent/smr_reader.md` holds the reading in six parts.
## Slips, for the record
21. I wrote a time span into the store twice before reading the clock; both were corrected to what `date -u` showed.
22. One patch to my own script was made with an inline here-document, not a script file. One directory listing of `runs/c995/agent/` showed other reports' scratch file names; none was opened.
