# g3 note: geothermal heat, storage and reuse (chain 996, 24 December 2026)

Fill: `g3_fill.json`, 8 companies, 72 cells (50 cells, 22 rounds), `cells_check.py check` clean. 21 web searches of about 30. Filled: Bedrock Energy, Dandelion Energy, Darcy Solutions, Gradient Geothermal, Controlled Thermal Resources, CeraPhi Energy, Geothermix, ICE Thermal Harvesting (added from the DOE page). Nine was the aim; eight could be borne by pages.

## Hosts

| Host | Robots (as read_page said) | Terms page | What the terms say of automated access |
|---|---|---|---|
| bedrockenergy.com | allowed | none linked (privacy policy only) | nothing read |
| dandelionenergy.com | allowed | /terms-of-use | forbid copying any part of the site by automated or other scraping, and robots faster than a person: stopped after the home page, in `permission` |
| cthermal.com | allowed | /website-terms | forbid any robot, spider, scrape or data mining: stopped after the home page, in `permission`; SEC exhibits used |
| gradientgeothermal.com | allowed | none linked | one page read |
| darcysolutions.com | allowed | none linked (privacy policy only) | nothing read; 4 pages |
| ceraphi.com | allowed | none linked (privacy policy only) | nothing read; 4 pages |
| ice-th.com | allowed | none linked | 2 pages |
| celsiusenergy.com | allowed | /conditions-numeriques/ linked, not read | legal notice read as second page; company dropped, no cell |
| elementalimpact.com, x.company, stellantis.com, research.umn.edu | allowed | not looked for | one page each |
| alignedclimatecapital.com, huntconsolidated.com | allowed | not looked for before the second page (my fault) | 2 pages each, no cell rests on them |
| sec.gov, data.sec.gov, energy.gov | allowed (.gov) | .gov | SEC read with the owner's contact string by the reader |
| quidnetenergy.com, esminerals.com, geo2watts.com | allowed | not looked for | one page each, no cell |
| Refused | earthbridgeenergy.com (robots disallows); brightcoreenergy.com (robots HTTP 202); criterionep.com, nrel.gov, mantleenergy.com (no answer); prnewswire.com (terms need permission); businesswire.com (robots timeout, twice); globenewswire.com (robots HTTP 403); EDGAR company look-up (robots disallows) | | |

All three newswires were closed to the reader, which is why several rounds rest on Form D filings (sums and first-sale dates, no investor names) or are missing. One lapse before the orchestrator's caution: seven Form D pages of sec.gov were asked in one command, and some hosts had two pages asked within seconds. After the caution, one host a command and 10 seconds apart.

## Not found, and what the writer should know
- Dandelion: founders, people, total raised, status, and its Series C (a search summary says USD 40 million led by GV, September 2024, on PR Newswire). Form D sums stand for its rounds of 2017 to 2022.
- Bedrock: people, total raised. The 2023 and 2025 rounds rest on headlines the company lists on its own news page (no investors there); the releases are on closed newswires. A Form D of 1 December 2026 gives USD 27,624,991 sold from 10 September 2026, more than the USD 24 million of the release.
- Darcy: the Series B (about USD 15 million, Aligned Climate Capital and Büetigen) is in `status`, not in `rounds`: the release page carries no date. Total raised not found.
- Gradient: year founded, people, money raised. It is held in X Machina's portfolio, not shown to be venture backed.
- Controlled Thermal Resources: year founded, founders, people. Merger with Plum Acquisition Corp. IV not closed at the latest filing read (27 November 2026). Its field is hydrothermal: edge of the niche.
- CeraPhi: founders, people, total. US link is one phrase (consulting projects in the USA).
- Geothermix, ICE Thermal Harvesting: no venture round shown for Geothermix; ICE's news page ends in October 2023.

## Dropped
- Transitional Energy: folded into Gradient Geothermal (Gradient's own page), carried there.
- EarthBridge Energy, Criterion Energy Partners, Brightcore Energy: no primary page could be read (see Refused). Brightcore also looks private-equity owned and mostly solar, by search summaries only.
- Celsius Energy: French, site hosted by SLB, no US work on the pages read.
- Seen and not added: Quidnet Energy (its page says Hunt Consolidated acquired its technology), EnergySource Minerals (one thin page), Geo2Watts (page without text), Mantle Energy (a Hunt Energy spin-out by search summaries; release on PR Newswire, refused).
