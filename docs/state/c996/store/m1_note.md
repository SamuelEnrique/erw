# m1 note, chain 996, 24 December 2026: the refused and noted cells written again

`m1_fill.json`: 17 companies, 31 cells (15 marked wrong, 14 noted "stale:" or "note:", 2 rounds entered on two pages). `cells_check.py check` says clean. Amounts and years are the gatherers' own, but GA Drilling's year (2026 to 2025, the date was the fault).

Marked wrong, all 15 written again:
- Fervo Energy round1, round2: kind is now "Form D offering", no word of equity; dates of first sale and sums as they were.
- XGS Energy place: "Palo Alto, California" and no more. round1: "initial investment by Aligned Climate Capital", no kind of security.
- Quaise Energy problem: "the hottest" dropped (page on jera.co.jp, not a closed host).
- Eavor Technologies round3: Chubu out of the investors; the kind says it converted its debentures.
- Rodatherm Energy round2: "funding announced by Emissions Reduction Alberta", not a grant.
- GA Drilling round2: dated 2025, "investment round" of USD 24.7 million fresh money and USD 19.4 million SAFE conversion, no investor.
- Eden GeoPower status: the pilot part alone, dated October 2023 from the page's own heading; the last sentence dropped.
- Ozark Integrated Circuits us_work: selected to receive USD 1.1 million, not a commitment to fund, no place of work.
- Hephae Energy Technology problem: only the temperature limits of electronics and sensors.
- Bedrock Energy problem: the clause on large buildings dropped.
- Dandelion Energy round6: no filing date (SEC filing, not the closed site).
- Gradient Geothermal us_work: the Blackburn project alone, from the Department of Energy's page.
- Controlled Thermal Resources round2: the release of 9 March 2026 as it reads (SEC exhibit), nothing of a later date.

Noted cells written again (14): Fervo raised_total (adds the USD 421.4 million facility of 6 March 2026, same prospectus); Quaise raised_total (a total of the release's day, 03.12.24 as the page prints it); Eavor founders (the same page links the post "John Redfern to Step Down as CEO"); GA Drilling status (from its news of 11 November 2026); Eden raised_total (dated October 2023); Bedrock round5 ("financing", not equity); Dandelion place (the Form D signed 2022-11-17, not "latest"); Gradient founders ("initially created by parent company"); CTR round1 (no lead, "investment") and round3 ("expects" in the kind, amount string kept); CeraPhi problem; Geothermix and ICE us_work (selected, will do); ICE round3 (no lead).
Noted cells left as they were (4): GA Drilling founders (the note is about another page, the company's own page lists three); Bedrock round3 and Darcy round1 (the notes agree with the wording); Bedrock round2, see below.

For the orchestrator: g3's Bedrock round2 and Bedrock us_work both rest on elementalimpact.com, which `hosts_closed.md` lists as closed by its terms. I wrote neither again; they should not be kept.

Rounds on two pages:
- Entered: Rodatherm Series A (dated media page, lead and eight investors from the release in `more`, both rodatherm.com). Darcy Solutions Series B (g3's unentered round): the release in `url`, and in `more` Aligned Climate Capital's page, "Initial Investment: August 2026". The date is the co-lead's month for its first investment, and the kind says so: a second reader should weigh that join.
- Left out: Quaise's Series A expansion (no year in the text of the TechEnergy page; its news index lists nothing before December 2023). Quaise's USD 12 million from Nabors and USD 6 million seed (no date in the release's text, none on the first page of Nabors' transition news, and no page dates the seed). XGS's ARPA-E award (no year in the list's text; ARPA-E's SUPERHOT program page gave only the program's description).

Hosts asked (one page a command, none closed): techenergyventures.com 1 (news index), nabors.com 1 (transition news list), arpa-e.energy.gov 1 (program page), alignedclimatecapital.com 2 (its "Disclaimers & Privacy" page first: no word on automated readers, robots or scraping; then the Darcy page). Every other page came from the kept copies.
Scratch: `runs/c996/m1/` (m1_build.py builds the fill from the gatherers' fills). No commit, no push.
