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
