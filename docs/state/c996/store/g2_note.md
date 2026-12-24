# g2 note: suppliers of next-generation geothermal (chain 996, 24 December 2026)

Fill: `g2_fill.json`, `cells_check.py check` clean (7 companies, 50 entries: 42 cells and 8 rounds). 20 web searches used. Clock: 09:03 to 09:21 UTC by `date -u`.
Counts: GA Drilling 8 cells, 2 rounds; Eden GeoPower 8 cells, 4 rounds; Teverra 6 cells; Ozark Integrated Circuits 7 cells, 1 round; Dig Energy 4 cells; 400C Energy 5 cells, 1 round (added); Hephae 4 cells. Total 42 cells and 8 rounds.

## Hosts (robots as read_page reported; terms)
| host | robots | terms page | what the terms say of automated access |
|---|---|---|---|
| gadrilling.com | ok | "Terms & Condition" is a purchase conditions PDF on a CDN, not read; privacy policy read | nothing on automated access |
| edengeopower.com | ok | none linked (privacy policy only) | n/a |
| teverra.com | ok | none linked | n/a |
| ozarkic.com | ok | none linked | n/a |
| dig.energy | ok | none linked | n/a (one page) |
| 400cenergy.com | ok | none linked (Wix site) | n/a |
| ugv.co | ok | none linked | n/a (three requests, 11 s apart) |
| avila.vc | ok | avila.vc/terms-and-conditions, read | no word on automated access, scraping or robots |
| azollaventures.com, investor.nabors.com, nabors.com | ok | one page each, terms not needed | n/a |
| terrawave.energy | ok | terrawave.energy/terms-of-use, read | bars only malicious robots and undue load; company dropped |
| elementalimpact.com | ok | elemental-impact-website-terms-conditions, read | BARS automated access (bot, script, spider, scraper): stopped, in `permission`, no cell uses it |
| energy.gov, content.govdelivery.com | ok | agency hosts | n/a; energy.gov answered 503 on one later page, not retried |
| prnewswire.com | reader refuses: "its terms need permission" | | in `permission` |
| businesswire.com / globenewswire.com | robots file not read (timeout / HTTP 403) | | in `permission` |
| medium.com / sec.gov company lookup | robots shut the reader out | | in `permission` |
| hephaeet.com | robots file answers HTTP 202 | | in `permission` |
Also one or two pages each, then dropped: canopusdrillingsolutions.com (two pages, no terms link seen), borobotics.ch, generalhypersonics.com, stradaglobal.com, terraferno.com, foroenergy.com. Hosts that do not resolve: particledrilling.com, digenergy.com, undergroundventures.vc, 400c.energy, sanvean.com.

Said plainly: before the orchestrator's caution on crawl delay arrived, I asked several pages of one host within the same second (gadrilling.com, edengeopower.com, teverra.com, ozarkic.com, 400cenergy.com). After it, one page a host a command, 11 s apart.

## Not found (detail in each company's `not_found`)
- GA Drilling: total raised; the investors and day of the USD 44.1 million round (its page names none; the Business Wire release could not be read); the April 2024 first close of USD 15 million (GlobeNewswire refused). The round is dated 2026 though the page calls it a round "of 2025": the page describes February 2026 as past.
- Eden GeoPower: people; nothing on its site after February 2024, and one search found no 2025 or 2026 round.
- Teverra and Ozark IC: no equity round on any page; both are grant and contract funded as far as their pages show. Keep or drop is the editor's call.
- Dig Energy: place, founding year, US work and the seed round (USD 5 million, September 2025, led by Azolla Ventures and Avila VC per search results) wait on PR Newswire or Business Wire.
- Hephae: place, status, US work, total and both rounds (USD 4 million in 2024, USD 17.8 million Series A in July 2026 per search results) wait on hephaeet.com or a newswire. Only investor pages (ugv.co, nabors.com) bear its four cells.
- 400C Energy: founders, founding year, any equity round.

## Dropped (reasons in `dropped`)
Petrolern (is Teverra), HyperSciences (now General Hypersonics, launch), Strada Global, Particle Drilling, Canopus (Dutch, no US work), Borobotics (Swiss, no US work); from reading: TerraWave Energy (Israel, no US work on its pages), TerraFerno (Calgary), Foro Energy (not pursued).

Lead for others: Critical Energy (modular geothermal power plants, founded 2024, founder Spencer Jackson, per ugv.co/portfolio, which gives year and founders for six suppliers): power conversion, outside this segment.
