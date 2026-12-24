# g4 note: companies the first gatherers did not reach, and four gaps (chain 996, 24 December 2026)

Fill: `g4_fill.json`, `cells_check.py check` clean (7 companies, 41 entries: 33 cells and 8 rounds). 24 web searches used. Clock: 09:22 to 09:38 UTC by `date -u`.
New companies (5): Critical Energy 7 cells, no round; Ignis Energy 6 cells, 1 round; Quidnet Energy 5 cells, 2 rounds; TLS Geothermics 7 cells, 3 rounds; AlterG Resources 6 cells, no round. Gap rows (2): Hephae Energy Technology 1 cell (place) and 2 rounds from its Form D filings; Dig Energy 1 cell (US work). Nothing new was found for Dandelion Energy or Darcy Solutions, so they have no row here.
Three of the five new ones need the editor's eye on belonging, said in each `in_niche` line: Quidnet (stores pressure, not heat; its technology now belongs to Hunt Consolidated), AlterG (no investor on any page), TLS and Ignis (finders of hidden hydrothermal resources, like Zanskar).

## Hosts (robots as read_page reported; terms)
| host | robots | terms page | what the terms say of automated access |
|---|---|---|---|
| ignisenergy.com | ok | none linked (cookie and contacts privacy policy only) | n/a; 12 pages |
| criticalenergy.com | ok | none linked | n/a; 3 pages |
| quidnetenergy.com | ok (file sets a crawl delay) | none linked | n/a; 5 pages after the home page kept by g3 |
| tls-geothermics.com | ok | none linked | n/a; 4 pages |
| altergresources.com | ok | none linked (one-page site) | n/a |
| azollaventures.com | ok (file sets a crawl delay) | none linked | n/a; 3 pages |
| blog.humbaventures.com | ok | Substack's terms link in the footer, not read | one page only |
| ugv.co | ok | none linked | home page (one request; portfolio was kept by g2) |
| baseloadcap.com, exceedgeoenergy.com, huntconsolidated.com | ok | none linked (privacy only; not looked for on exceedgeoenergy.com) | 2 pages each, no cell; companies dropped |
| 17shoals.com, alfa8.co, alfa8.com (another firm of the same name, my mistake), gv.com, alignedclimatecapital.com, attheu.utah.edu, upfront.com, susaventures.com | ok | not needed | one page each, no cell |
| energy.gov, data.sec.gov, sec.gov | ok (.gov) | agency hosts | 2, 1 and 2 pages; SEC read with the owner's contact string by the reader |
| Refused | enduranceenergy.com (robots disallows); mantleenergy.com (robots file not read, host did not answer) | | in `permission`; the three newswires were not asked |

Said plainly: never two pages of one host in one command, but I did not time the gap between commands. The 11 requests to ignisenergy.com fell between 09:23:41 and 09:29:32 UTC and some neighbours may be under 10 seconds apart; the same may hold for azollaventures.com (three requests in about 35 seconds) and quidnetenergy.com. The filer number of Hephae came from a search result (an aggregator's page) and was then confirmed on data.sec.gov.

## Not found, and what the writer should know
- Critical Energy: its seed round. Its own update list carries only the headline "SpaceX alum nabs $22M" and "MaC Venture Capital is excited to announce investment into Critical", both dated 06.18.26; the leads the press names (Susa Ventures, Upfront Ventures) have no readable page on it, and no Form D was found. Place and status rest on an essay by an investor at Humba Ventures that the company links; the essay does not itself say Humba invested.
- Ignis Energy: founders, people. Its sheet of September 2025 lists "Founder Round ~US$5.0M" (undated, not entered) and "Raising ~US$80M Series B" (no close found). The page on Weepah Hills is dated 16 September 2026 yet says the first well spudded on 25 September 2026: the cell says only "September 2026".
- Hephae: both Form D filings give 2023 as the year of incorporation, against "Founded 2020" on Underground Ventures' page (g2's cell). The 2026 sum (USD 17,800,464) includes USD 6,300,469.75 of converted SAFEs, close to the 2024 filing's USD 6,345,377: do not add the two. No series and no investor is named in a filing; the press list of investors is on no page read.
- Dig Energy: Azolla Ventures' page of 10 September 2026 says Dig "announced a $5 million funding round" about a year before and worked in "a barn in New Hampshire"; no year in figures and no investor, so no round and no place were entered.
- TLS Geothermics: its sums are in euros as the page words them; the parent's city is on no page read.
- AlterG Resources: founding year, any round. The Department of Energy's page gives no sum per project.

## Dropped (reasons in `dropped`)
Mantle Energy and Endurance Energy (no primary page could be read); Exceed Geo Energy (no investor shown); Baseload Capital (an investment platform for conventional projects); Geothermal Technologies Inc, Canary, Sunstone (no such company found by one search each); Geothermal Strategy Partners (consulting spinout). Leads for a later pass, all on the Department of Energy's list of 21 projects (energy.gov, 21 September 2026): Oriah Geothermal, DAVINCI EP, GeoAlaska; the list also names LiPower Geothermal, INTEK, Hexagon Energy, San Ildefonso Services, Raser Power Systems and Invenergy, none looked at.
