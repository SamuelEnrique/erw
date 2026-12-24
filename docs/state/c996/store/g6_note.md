# g6 note: the companies three investors missed (chain 996, 24 December 2026)

Fill: `g6_fill.json`, 4 companies, 22 cells (19 cells, 3 rounds), `cells_check.py check` clean. 21 web searches of about 25. Kept: TerraFerno, TerraWave Energy, Criterion Energy Partners, EnergySource Minerals. Dropped 8, permission 5. No company added from the investors' pages.

**For the orchestrator's call, before the writer:** TerraFerno and TerraWave Energy have NO US office, project or customer on any primary page read. Both are kept because the task named them and their profiles stand on primary pages; each `in_niche` line says so. By the brief's rule (US work) either may be moved to `dropped`. Criterion's cells are all of 8 March 2022 (its investor's release); nothing newer could be read.

## Hosts

| Host | Robots (as read_page said) | Terms page | What the terms say of automated access |
|---|---|---|---|
| terraferno.com | allowed | none linked (one page, 7 links) | nothing to read |
| terrawave.energy | allowed | /terms-of-use, read before the second page | no word on scraping, crawlers or automated readers; they bar copying or reproducing the site's materials, any "robot, virus, malware" meant to damage the site, and an unreasonable load. 4 pages read. For Samuel's ruling whether "copy, reproduce" closes it |
| ugv.co | allowed | none linked | 2 pages (portfolio, home) |
| exceedgeoenergy.com | allowed | none linked | 3 pages read; /our-people and /our-projects lead to a login |
| esminerals.com | allowed | none linked (privacy only) | 4 pages (home, about, news, contact) |
| sig.com, sig-ssi.com | allowed | privacy statement only | one page each; holdings shown as logos with links, no names in the text |
| alfa8.co | allowed | privacy only | one page, no portfolio. alfa8.com is another firm (Baltimore), one page, not used |
| baseloadcap.com, celsiusenergy.com, borobotics.ch, canopusdrillingsolutions.com (2), trustventures.com (2, one HTTP 404), ucalgary.ca | allowed | not looked for | one page each unless said, no cell rests on them |
| s202.q4cdn.com (Patterson-UTI's investor files), search.open.canada.ca | allowed | not looked for | one page each; cells rest on them |
| energy.gov | allowed (.gov) | .gov | 2 pages read, 2 addresses answered HTTP 404 |
| Refused or silent | brightcoreenergy.com and nomadicvp.com (robots HTTP 202); criterionep.com, oriahgeothermal.com, geoalaska.com, ssi.fund (no answer); terrathermo-eu.squarespace.com (robots disallows) | | |

One page a command; a second request to a host came after `sleep 10` or in a later command (canopusdrillingsolutions.com and the esminerals.com contact page had no explicit wait, only the time between two commands).

## Not found, and what the writer should know
- TerraFerno: its seed (CAD 15.5 million, co-led by Underground Ventures and alfa8, 16 December 2026) is in the press only, so `rounds` is empty and `raised_total` is not found. ugv.co names it (founded 2024, Iain Hollan); sig-ssi.com links to it without a name. Place and status rest on a Government of Canada grant record (CAD 60,000, 2025), a Canadian agency and not a US one.
- TerraWave Energy: the round of USD 22 million rests on a headline the company lists in its own newsroom (6 December 2026); no investor is named in any page's text (logos only), so `investors` is empty. Place not found: the terms name Terra Wave Energy Ltd. under Israeli law, which is not a stated head office.
- Criterion: place, year, people, total and today's status not found. One round: Patterson-UTI's strategic investment of 8 March 2022, no sum.
- EnergySource Minerals: founders, year, problem, people, total not found. Its Department of Energy conditional commitment is in `status` only (the sum is on energy.gov, whose article answered HTTP 404 twice). The date 25 January 2025 is the company's own listing; a search summary gave 15 January.
- The Department of Energy page read (energy.gov, "Pilots and Demonstrations") names Oriah, DAVINCI EP and GeoAlaska; I did not find its date of 21 September 2026 on the page, so the dropped lines carry no date.

## Dropped (the exact lines are in the fill)
Oriah Geothermal, Exceed Geo Energy, DAVINCI EP, GeoAlaska (no founder, funding or venture backing on a primary page; DAVINCI's project is hydrothermal by the Department's own words), Baseload Capital (an investor), Celsius Energy (French, no US work), Canopus Drilling Solutions and Borobotics (seen on ugv.co; no US word on their home pages, by a word search only).

## Permission, not dropped
EarthBridge Energy (robots disallows, not asked again) and Brightcore Energy (robots HTTP 202, tried once): neither is judged.
