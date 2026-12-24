# g5 note: rounds and leads the readers found missing (chain 996, 24 December 2026)

Fill: `g5_fill.json`, `cells_check.py check` clean (6 companies, 7 rounds, no profile cell). 24 web searches used, none refused. Clock: 10:42 to 10:50 UTC by `date -u`. Every `said` was cut from the kept page by `runs/c996/g5/g5_build.py`, not typed.
For the merge: the Fervo Series E and the Zanskar Series C are the store's own rounds copied whole, with the lead and a second page (`more`) added: they replace the store's rows, they are not new rounds. The other five are new.

## The leads, one by one
1. Quidnet Energy: FOUND. Series B, USD 10 million, 23 June 2020, on its own release (quidnetenergy.com), with the four investors; the page names no lead. No Series A release is linked from its news page, and a search of its site, Evok's and Breakthrough Energy's gave none. A search summary says its company page states a total raised: not opened (the task was rounds only).
2. Eavor Technologies: FOUND. "$182 million in financing", an "equity round" led by OMV AG, 25 October 2023, on eavor.com, ten investors named. The page does not name the currency (the press says Canadian dollars) and names no series. No later round on its release list beyond what the store holds.
3. Fervo Energy, Series E lead: FOUND. B Capital's own paper says "our investment leading Fervo Energy's Series E round" (b.capital). Series A, B and C: NOT ENTERED. The prospectus gives them only in a table (Note 9: price per share and carrying value by series: Series A USD 11.25 million, A-1 USD 1.897 million, B USD 28.324 million, C-1 USD 110.1 million, C-2 USD 12.665 million, C-3 USD 18.021 million) with no date of sale and no purchaser. The store's Forms D of 2021 and 2022 are probably the B and the C, but no page says so.
4. Quaise Energy: PARTLY. Its Form D (filer 1813993, found by a search result and confirmed on data.sec.gov): first sale 30 June 2026, USD 133,791,666 sold by the first notice (14 July 2026) and USD 179,265,022 sold of USD 180,065,017 by the amendment (3 September 2026). No series and no investor in a filing. The lead (Prelude Ventures) and Idemitsu are on no primary page found: Prelude's portfolio page and Idemitsu's site carry nothing on the round by search; JERA's and Nabors's pages are in the store already. No press article was opened.
5. Critical Energy: NOT FOUND. No Form D under "Critical Energy" or "Critical Energy Systems" by search. MaC Venture Capital's portfolio page (read) lists it with no round, date or sum; Upfront's and MaC's job boards list it. Press only: TechCrunch, Latitude Media.
6. Hephae Energy Technology: NOT FOUND. By search, the Grantham Foundation's grants and investments page, Nabors's ventures page and Underground Ventures' portfolio list Hephae, but none speaks of the 2026 round, so none can stand as `more` to the Form D. Press only: Energy Capital (Houston), and a copy of the company's release on the National Law Review (an aggregator, not opened).
7. Zanskar, Series C lead: FOUND. Foley Hoag's own notice of 22 January 2026: it advised Spring Lane Capital "as lead investor in a $115 million Series C financing round". O'Melveny's notice (it advised Zanskar) is closed: robots file HTTP 403.
8. XGS Energy: PARTLY. Valo Ventures' portfolio page carries two dated headlines: "Completes Oversubscribed $20M Capital Raise" (Businesswire, May 21, 2024) and "XGS Energy Secures $13M" (Mar 27, 2025). Entered as two rounds with no lead and no investor, since the page names none. VoLo Earth's news page carries the first headline too (under its own posting date, February 3, 2025) and calls XGS a "Volo Earth Fund II company". Constellation, ClearSky and Aligned as investors of those rounds: on no primary page found. The second may be the financing of Aligned's "initial investment" of February 2025 in the store: said in its kind, not asserted.
9. Dandelion Energy, Series B lead: NOT FOUND. Breakthrough Energy's site shows only its job board for Dandelion. No press article opened.
10. GA Drilling, latest round: NOT FOUND on an open page. Taylor Wessing's notice (it advised GA Drilling) is closed: robots file HTTP 403. No investor page (Underground Ventures, Nabors, TomEnterprise) dates the round by search. The company's about page is said by a search summary to list two board members from TomEnterprise. Press only: Nordic 9.
11. Sage Geosystems, Series A: NOT FOUND. Its newsroom page has no word of it; the release is on Business Wire (closed). Press only: Axios, Canary Media, Journal of Petroleum Technology. No round of 2025 found.
12. One look each: Eden GeoPower, GreenFire Energy, Ignis Energy: a search each, no round of 2025 or 2026 beyond the store. Mazama Energy and Rodatherm Energy: not looked at, since the store holds their rounds of 2026.

## Hosts (robots as read_page reported; terms)
| host | robots | terms | pages asked |
|---|---|---|---|
| quidnetenergy.com | ok (crawl delay) | none linked (g4) | 2, 10 s apart |
| eavor.com | ok | none linked (g1) | 2, 10 s apart |
| sec.gov, data.sec.gov | ok (.gov) | agency | 2 Forms D 11 s apart, 1 filing list; the prospectus came from the kept copy |
| b.capital | ok | https://b.capital/terms/ read after the first page: no word on robots, spiders, scraping or automated access | 3 |
| foleyhoag.com, valoventures.org, voloearth.com, macventurecapital.com, sagegeosystems.com | ok | not looked for (one page each; g1 read Sage's) | 1 each |
| springlanecapital.com | ok | linked, not read | home page only, no cell |
| omm.com, taylorwessing.com | robots file HTTP 403 | not asked | none: in `permission` |

Said plainly: one page a command throughout. The three requests to b.capital were in separate turns with no timed sleep between them; by the clock readings they were more than 10 seconds apart, but I did not measure each gap.
