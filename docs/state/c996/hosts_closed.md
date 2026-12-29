# Hosts closed to the reader, as found on 24 December 2026 (chain 996)

Energy Research Warehouse (ERW). The rule of this chain: no source whose terms bar automated readers, and no page a
robots file refuses. This is the list the gatherers, the second readers and the writer keep to. Nothing on these
hosts is cited in the thesis, and no cell rests on one. A fact that only such a page gives is left out or found on
another primary page (an SEC filing, an investor's own page, an agency). The words of each refusal are in the
gatherers' notes (`store/g1_note.md` to `g4_note.md`, `a_notes.md`).

## Closed by their terms of use (a robots file may allow them)

| Host | What its terms say | Found by |
|---|---|---|
| quaise.com | bar "any robot, spider or other automatic device" | g1 |
| mazamaenergy.com | the same words | g1 |
| cthermal.com | forbid any robot, spider, scrape or data mining | g3 |
| dandelionenergy.com | forbid copying any part of the site by automated or other scraping | g3 |
| elementalimpact.com | bar automated access (bot, script, spider, scraper) | g2 |
| thinkgeoenergy.com | section 5: no automated or systematic methods to scrape, harvest or bulk-download content, nor to supply automated commercial content services with it | the orchestrator, read at `/about/terms-conditions/` |
| prnewswire.com, substack.com (every name under it) | refused by `read_page.py` itself: licensed terms that need permission | the reader |
| primary.vc, bvp.com, collabfund.com | bar robots, spiders, scraping or automated access (venture firms, part A) | part A |

## Closed by their robots files

| Host | What the file does | Found by |
|---|---|---|
| fervoenergy.com, zanskar.com | shut ClaudeBot out by name | g1 |
| energyimpactpartners.com | shuts ClaudeBot, anthropic-ai and Claude-Web out by name | part A |
| medium.com | shuts the reader out by name | g2 |
| earthbridgeenergy.com | disallows the pages | g3 |
| xgsenergy.com, greenfireenergy.com, anzupartners.com, globenewswire.com, afmc.af.mil | the robots file answers HTTP 403, so nothing may be asked | g1, g2, g3 |
| businesswire.com | the robots file times out | g1, g2, g3 |
| hephaeet.com, brightcoreenergy.com, safar.partners | the robots file answers HTTP 202 | g1, g2, g3 |
| sec.gov `cgi-bin/browse-edgar` (the company look-up) | disallowed; filings are reached through `data.sec.gov/submissions/` | g1, g2, g3 |

## Found closed in the second window (passes 4 to 8, from 18:40 UTC on 24 December)

| Host | What closes it | Found by |
|---|---|---|
| omm.com | the robots file answers HTTP 403 | g12 |
| eigpartners.com | the robots file answers HTTP 202 | g12 |
| heatmap.news | shuts anthropic-ai out by name | g12 |
| worldoil.com | shuts ClaudeBot out by name | g12, and a reader of pass 3 |
| api.www.sbir.gov | the robots file answers HTTP 403 | g13 |
| nrel.gov | the robots file cannot be read | g13 |
| techcrunch.com, thenextweb.com, techtimes.com, betakit.com, builtin.com, utahbusiness.com, venturecapitaljournal.com (pei.group), blog.humbaventures.com | papers and one firm's Substack found closed by the first window's gatherers of the press tier (their notes: `store/g9_reported.md`, `store/g11_facts.md`, `store/g12_facts.md`) | g9, g11, g12 |
| energytech.com (endeavorbusinessmedia.com) | its terms could not be found, so no article was opened | g12 |
| 400cenergy.com `/media` | the company's own page, but its items are a closed paper's pieces under that paper's name: not used | g13 |
| springlanecapital.com | its terms bar automated means | g15 |
| startupresearcher.com | the robots file answers HTTP 429, twice | g14 |
| cdn.prod.website-files.com | the robots file answers HTTP 403 (gadrilling.com's terms document sits there, so no new row rests on gadrilling.com) | g14 |
| natlawreview.com | refused by the reader: its terms need permission | a reader of pass 4 |
| sltrib.com | disallows the pages | a reader of pass 4, g16 |
| axios.com | answers HTTP 403 to the reader | g15 |
| capestation.com | Fervo's site for its plant (a search result shows pages on seismicity there). Held closed as the company's own site, since fervoenergy.com shuts the reader out by name; its own robots file was not asked. For Samuel's ruling | g16 |
| the deal databases (cbinsights.com, dealroom.co, preqin.com, pitchbook.com, crunchbase.com, tracxn.com) | data vendors: not opened, not cited | g15's brief |
| renewablesnow.com | its terms bar crawling, scraping, bots and the training of AI | a reader of pass 5, g19 |
| interestingengineering.com | its terms bar automated means | g19 |
| datacenterdynamics.com | its robots file shuts ClaudeBot out by name | g19 |
| ktvz.com | its robots file shuts ClaudeBot out by name | g17 |
| swri.org | its terms bar storing or reproducing without permission | g17 |
| slb.com | its terms bar automated systems for commercial objectives | g17 |
| yespress.io | a release service's page of Mazama Energy: held closed without asking, as the company's own site is closed | g17 |
| idahopower.com | its terms bar scraping, robots and data mining | g18 |
| tikr.com | its terms page could not be read, so nothing was opened | g18 |
| nasdaq.com | its robots file timed out, so nothing was asked | g18 |
| congress.gov | its robots file shuts ClaudeBot out by name; nothing was taken (25 December) | g21 |
| blade-energy.com, weatherford.com | their terms bar "any robot, spider or other automatic device, process or means to access the Website for any purpose" (29 December) | g22 |
| halliburton.com | its terms bar any page scrape, robot, spider or other automatic script (29 December) | g22 |
| energyconnects.com | its robots file shuts ClaudeBot out by name (29 December) | g22 |
| nov.com, assets.nov.com | the terms page shows the reader a title and menus and no text, so its terms could not be read: held closed. One specification sheet was opened before that was seen; no row is made of it (29 December) | g22 |
| breakthroughenergy.org | the terms address gives the reader only the home page's text, so its terms could not be read: held closed, nothing opened (29 December) | g23 |

Terms that allow reading and bar reproducing: goodwinlaw.com (g12), dcvc.com and justclimate.com (g15). Their
pages were read; the fact stands in our words, the page's own words are copied into no file of this chain, and
the second reader describes where on the page the fact stands instead of quoting it.

Hosts that publish no terms of use at all (teverra.com, terraferno.com, ozarkic.com, birchgeothermal.com,
altergresources.com, criticalenergy.com, 400cenergy.com, ugv.co), or only a privacy policy (gadrilling.com,
edengeopower.com), were read after their robots files, at most three pages each: there are no terms to bar it.
Whether "terms read before any page" means such a host is not read at all is for Samuel's ruling.

## What this costs the thesis

All three newswires are closed, and so are the own sites of Fervo Energy, Zanskar, Quaise Energy, Mazama Energy,
XGS Energy and GreenFire Energy. A round that was told only in a release on one of them is missing its investors
or its sum, and the thesis says so where it matters. Forms D on sec.gov give sums and dates of first sale without
investors' names.

## For Samuel's ruling

The market store of chains 975 and 995 holds sources on some of these hosts: the geothermal report of 22 December
cites thinkgeoenergy.com 20 times, zanskargeothermal.substack.com 5 times, xgsenergy.com, quaise.com and cthermal.com
3 times each, and mazamaenergy.com and elementalimpact.com once each. Their terms were not read then
(`read_page.py` obeys robots files and a list of licensed vendors; it does not read a host's terms). This chain cites
none of them. Whether those cells of the store stay, and whether permission is asked of the six companies and the
newswires, is his to rule.
