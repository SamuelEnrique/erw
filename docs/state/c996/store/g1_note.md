# g1 note, chain 996, 24 December 2026: geothermal developers with new well designs

Nine leads, nine filled, none dropped, none added. 59 profile cells and 28 rounds; `cells_check.py check` says clean (87 cells).

| host | robots | terms of use | result |
|---|---|---|---|
| sec.gov | ok; `cgi-bin/browse-edgar` disallowed | .gov | Fervo prospectus, 10-Q, Forms D; Nabors exhibit on Quaise |
| energy.gov, arpa-e.energy.gov, governor.state.nm.us | ok | government | project lists, the XGS and Meta agreement |
| sagegeosystems.com | ok | read: no word on automated readers | home, company, technology, projects, contact |
| eavor.com | ok | none linked (privacy policy only) | six releases and one post |
| rodatherm.com | ok | none linked | about, media, contact, two releases |
| techenergyventures.com | ok | read: no word on automated readers | Quaise and Rodatherm releases (both undated in text) |
| nabors.com | ok | read: forward-looking statements only | Sage 2021 financing; Quaise release (undated) |
| investor.ormat.com, via.ritzau.dk, khoslaventures.com, standardindustries.com, jera.co.jp, justclimate.com, usv.com, obvious.com, lowercarbon.com, munichre.com, clear-sky.com, alignedclimatecapital.com, voloearth.com, dcvc.com, b.capital, bakerhughes.com, vallourec.com, aboutamazon.com, about.fb.com | ok | one page each, not needed | read |
| quaise.com, mazamaenergy.com | ok | bar "any robot, spider or other automatic device" | PERMISSION; stopped; nothing used |
| fervoenergy.com, zanskar.com | shut claudebot out by name | not read | PERMISSION |
| xgsenergy.com, greenfireenergy.com, anzupartners.com, globenewswire.com, afmc.af.mil | robots file HTTP 403 | not read | PERMISSION |
| businesswire.com (timeout), safar.partners (HTTP 202) | robots file unreadable | not read | PERMISSION |
| prnewswire.com, substack.com | refused by the reader: terms need permission | not read | PERMISSION |

Not found (each named in the fill's `not_found` with where it was looked for):
- founded: XGS, Mazama, Rodatherm ("in stealth since 2022" only). founders: Sage, XGS, GreenFire; Mazama names only its incubator, Khosla Ventures.
- people: all but Fervo (199). raised_total: all but Fervo and Quaise (over USD 95 million, stated March 2024).
- place: Mazama left empty, the pages disagree (Department of Energy: Seattle; its release is datelined Dallas). XGS: Palo Alto on two pages, Houston on an ARPA-E list of November 2026. GreenFire: San Francisco in 2022, Oklahoma City on the Department of Energy's list of 2026.
- rounds on refused hosts only: Fervo's Series A and the names and leads of its rounds B to E; Sage's Series A (2024) and the Series B's other investors; XGS's releases of 2023 to 2025 and its Series B sum; Quaise's Series A (2022) and Series B totals; Zanskar's Series C lead; every earlier Mazama round; GreenFire's sums.
- rounds read but kept out by the checker's year rule (the page's text has no year), quoted in `not_found.rounds`: Rodatherm's Series A lead and investors (Evok Innovations and eight others; the round itself stands on the dated media page with no investors); Quaise's Series A expansion from USD 40 million to USD 52 million; Quaise's USD 12 million from Nabors and USD 6 million seed; XGS's ARPA-E award of USD 3,000,000.
- Zanskar's round of 2022: date and investors from Union Square Ventures' post; the sum (USD 12 million) and the name Series A stand only as a title in Munich Re Ventures' news list, quoted in the round's `kind`, not in `amount`.
- Fervo: the investors listed for Series D and E are only the related persons its prospectus names. DCVC says it led a Series C in 2022; the Form D of 2022 names no series, so no lead is entered.

Things a reader should know:
- Before the orchestrator's caution about crawl delay, some commands put two pages of one host together (sagegeosystems.com, eavor.com, rodatherm.com, sec.gov, quaise.com, mazamaenergy.com). After it: one page of a host per command, at least 10 seconds apart.
- quaise.com's company page and mazamaenergy.com's home page were read in the same command as their terms, before the bar was seen. Nothing from either host is in the fill.
- ormat.com's terms page returned no text; only the one release on investor.ormat.com was read.
- The Department of Energy's list says it "is supporting 21 projects": the fill says supported, not awarded, and gives no sum.
- Eavor's USD 182 million (2023) and Rodatherm's USD 8 million from Emissions Reduction Alberta are written "$" on the page, with no currency named.

Searches used: 22 of about 30. Five for Forms D on sec.gov (Sage, Quaise, XGS, Zanskar, Mazama or GreenFire): nothing. Seventeen for round releases and founders on company and investor hosts (Fervo 2, Sage 2, XGS 3, Mazama 1, Quaise 4, Zanskar 4, Eavor 1).
Scratch: `runs/c996/g1/` (g1_grep.py, g1_rp.sh, g1_g.sh, g1_check.out, small page extracts). No commit, no push.
