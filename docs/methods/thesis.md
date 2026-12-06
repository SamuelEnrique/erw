# Thesis Builder: what the report is

Thesis Builder maps one niche for an investor. You type a niche on `/thesis`, with a stage and a geography if you want them, and press Run. Some minutes later the report is on the page, in tabs. This note says what each tab holds, where its numbers come from and what the placeholders mean.

The tool is internal. Runs and their results are kept in an internal table of the ERW, `thesis_runs`. They are not published, not part of any public dataset, and the page has no download.

## Since 9 October 2026: the market is the ERW's work, the companies come from a connector

The owner's ruling of 8 October 2026. A run now studies the market of one niche: what it is, five trends each drawn with a real series, where capital goes, policy, risks, the incumbents its sources name, and timing. **The ERW does not search for companies.** The company landscape, the deal funnel, the pipeline, success stories and investors are filled from a data provider (PitchBook or Harmonic) once its answer is pasted; until then each of those tabs shows "Connect PitchBook or Harmonic to fill this" and the columns it will hold. The report is neutral: it describes the market and never argues which company or approach will win.

**A niche, not a sector.** The form refuses a sector ("geothermal", "oil & gas") or a market topic ("oil & gas demand") before anything is spent, and offers three to five narrower niches to click. A niche names what a startup sells, or to whom. A curated table answers the common broad inputs; for another input one small model call gives the narrower niches, and if it fails the rules decide alone. "Run anyway" starts the run all the same; the run is then marked "run anyway" beside its niche, with the reason on hover.

| Tab | What it holds (a run since 9 October 2026) |
|---|---|
| Scope and definitions | What the niche is, what is in scope and out, its sub-segments, the terms a newcomer needs |
| Trends | Five trends. Each has one sentence, its Fact, with its number, and one chart of a real series with the publisher's source line under it (the values themselves fold out below it). A trend that no real series measures says "no real series: not drawn" and has no chart |
| Capital | Where money goes, from public sources only: programs, grants, loans, project finance and announced rounds |
| Policy | The ERW's own policy actions (its policy monitor's tables) that bear on the niche |
| Risks | What could go wrong for the market, and what is not known |
| Incumbents | The established companies the sources name as active in the niche, and their role |
| Timing | Whether the market is still being installed (research, pilots, first demonstrations) or already deploying, with the evidence |
| References | Every source the report cites, with its link and the day it was read |
| Company landscape, Deal funnel, Pipeline map, Success stories, Investors | Connector tabs: "Connect PitchBook or Harmonic to fill this", with their columns. Once a PitchBook answer is pasted they hold its companies, every row labeled PitchBook's: the landscape all of them; the funnel each as sourced from PitchBook; the pipeline those at an early stage (seed to series B, grants, accelerators); success stories those acquired, merged or listed; investors each investor named and the companies of the answer it backed |

**The series a trend is drawn with.** The ERW's own tables first (its source tables of a monthly, weekly or annual interval); otherwise the U.S. Energy Information Administration's API. A small model picks, for each trend, the one series that measures it or the activity it is about, or none; a series about something else is never used to fill a gap. A series is drawn as its publisher gives it: every value as published, at its own frequency, never filled, smoothed or rescaled. The Fact sentence is written from the series' own numbers (or from the cited pages when there is no series) and every number in it is checked against those: a sentence holding a number no source holds is not shown, and the trend's cited claim stands in its place.

The publishers the ruling named and what was done with each (read 9 October 2026):

| Publisher | Used | Terms, word for word |
|---|---|---|
| EIA (api.eia.gov, API v2, with the ERW's key) | Yes | "U.S. government publications are in the public domain and are not subject to copyright protection. You may use and/or distribute any of our data, files, databases, reports, graphs, charts, and other information products that are on our website or that you receive through our email distribution service. However, if you use or reproduce any of our information products, you should use an acknowledgment, which includes the publication date, such as: "Source: U.S. Energy Information Administration (Oct 2008)."" (www.eia.gov/about/copyrights_reuse.php, SHA-256 28ef6560399ba7c7..., read 06:59:31 UTC). Every EIA chart's source line is written that way. api.eia.gov holds no robots.txt: every path answers with the API's own "No api_key was supplied" |
| Census (api.census.gov) | No | A key is required. Session 175 (10 October 2026): the host answered the request for its robots.txt with "Request Rejected" (HTML), and a keyless County Business Patterns request with HTTP 302 to https://api.census.gov/data/missing_key.html; the ERW holds no Census key (a free one is given at api.census.gov/data/key_signup.html). Session 169 had read: its robots.txt allows the path, but the API answered "Missing Key" to a request without one, and the ERW holds no Census key. Its terms ask that a product using it say: "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau." (www.census.gov/data/developers/about/terms-of-service.html, SHA-256 12659f08763e185b..., read 06:59:32 UTC) |
| BLS (api.bls.gov) | No | Its robots.txt reads "User-agent: *" and "Disallow: /", and www.bls.gov refused the request for its terms (HTTP 403) |
| FRED (fred.stlouisfed.org, the public CSV endpoint `graph/fredgraph.csv?id=`) | No: set aside pending the Bank's written permission (used from 10 October 2026 until it was set aside; see below the table) | Its API needs a key the ERW does not hold; the CSV endpoint needs none. Its robots.txt (`User-agent: *`, Crawl-delay 1) disallows six paths (graph-landing.php, image.php, fredgraph.png, searchresults, the glance widget, seriesBeta) and nothing else, so fredgraph.csv is allowed. The FRED Services Terms of Use (fred.stlouisfed.org/legal/, SHA-256 `af2581168ca11fa3...`, read 03:28 UTC): "FRED provides data and data services to the public for non-commercial, educational, and personal uses subject to a few prohibitions."; permitted: "Conduct research", "View, download, and print FRED content", "Create individual visualizations of FRED data"; prohibited: to "Use scripts, spiders, scrapers, bots, or any manual or automatic technology, tool, software, process, or device to access or collect information from the FRED Services in any manner that is excessive, disruptive, or adversely impacts the stability, performance, or availability of the FRED Services" (the FAQ's "Don't do any data mining, scraping or extraction of FRED data" is that clause in short; the FAQ itself says "For complete information see the full FRED Services Terms of Use"). A run asks for at most five CSVs, one a second, and cites each as FRED's "Cite" tab does: "<title> [<id>], retrieved from FRED, Federal Reserve Bank of St. Louis; https://fred.stlouisfed.org/series/<id>, <date>". Eighteen monthly series are in the catalog (prices, industrial production, employment, producer and consumer price indexes, power construction spending, the 10-year yield), each titled as FRED lists it; the CSV's header must name the series asked for |

Until FRED was set aside, a run asked the EIA and FRED for at most five series together (one request each, and each host's robots file), under a ceiling of 20 requests a run.

**FRED is set aside.** A trend's series now comes from the ERW's own tables or from the EIA's API, and from nothing else: FRED's series are no longer offered to the run, and no run asks FRED for anything. The warehouse's license verdict on FRED (`warehouse/metadata/license_verdicts.csv`) reads its terms as needing written permission: without the Bank's prior written consent no one may "Store, cache, or archive any portion of the FRED® Services or FRED® Content" or "incorporate any FRED® Content in any database", and a run keeps its series in the internal table `thesis_runs`. The warehouse's own FRED tables were retired on the same verdict. The eighteen FRED entries described in the row above stay in the code, unused, until that permission is held. A run now asks only the EIA for its outside series, at most five, under the same ceiling of 20 requests. (session 12410)

**Runs written before 9 October 2026** open as they always did: their company landscape, deal funnel and pipeline map are drawn exactly as before, with every PitchBook figure; their trends keep the table and chart they had. They have no Timing tab (it says so); their References tab lists the sources they cite; their Success stories and Investors tabs are connector tabs.

## Since 6 December 2026: what a run adds, and what it leaves out

Session 14500, the owner's bar of 6 December 2026 for a report a venture investor reads: the niche defined sharply; every trend with a real number, a chart from a real series and its source; the companies named right, each with its status and its latest round where a source gives it; what changed in the last twelve months; the open questions; neutral; no projection, no seller of market reports, no figure of a grid held for a license, no filler sentence. A run written from this day differs from the table above in these ways. A report is the tool's own output and is never edited by hand: each rule below is in the runner (`warehouse/thesis/run.py`, `series.py`, `build.py`) and pinned by `tests/test_session14500_thesis.py`.

**A second reading pass.** After the market pass, a second pass on the small model, with six searches, looks for three things the first was not asked for: what changed in the niche in the last twelve months, each event with its date; for each company the sources tie to the niche, whether it is listed or privately held and, for a private one, its latest announced round (its name, amount, month and lead investors) from the company's own announcement or the press; and the open questions the sources themselves raise. It reads no licensed database and no seller of market reports, and it builds no list of startups: the company landscape, the funnel and the pipeline stay connector tabs. Both passes are told which pages to cite: the page that first reports a fact (the company, a regulator, an agency, a national laboratory, a filing, the established press), never a page that only summarises others.

**Companies.** Each company has a status (Public, Private, Subsidiary, State-owned, Government, Nonprofit, or none when no source states it). The SEC's list of tickers decides a listed company: one on it is Public whatever the notes say, a short name is matched to the one issuer whose name begins with it, and a government body whose bonds trade is not made Public by it. A Public company has no round. A company that is not listed has its latest round where a cited passage gives it, "not disclosed" when the sources give none, and "not confirmed" when the round's figures are in no cited passage. A company whose line is in no cited passage, or whose line says only that some page lists it, is left out.

**The last twelve months, and the open questions.** The Timing tab lists at most eight dated events of the twelve months before the run, newest first; a date is written at the precision its source writes it (a day, a month or a year), and an event with a figure no cited passage holds is left out. The Risks tab ends with the open questions, each with why it is open and its sources.

**Trends.** Up to five are asked for, each written from one of the offered series: the run first asks a small model for up to twelve words that the titles of series about the niche would hold (for grid-enhancing technologies: transmission, congestion, curtailment, queue), offers the eighty series nearest the niche and those words, and the writer chooses its trends from that list, never the other way round. When three or more are drawn, a trend no real series measures is left out of the report (the run's log says which); with fewer drawn, all stay and each undrawn one says so. A series is not drawn when its latest value is three calendar years back or more, when it holds the same latest value as another trend's chart (one measure under two publishers' names), or when it is a series of PJM, MISO, NYISO, ISO-NE or SPP, which the ERW holds for a license. A drawn trend's Fact states the series' latest value, its change from a year earlier (a monthly value against the same month a year earlier, never the month before) and one longer change (over five or ten years, or since its highest value); when the written Fact does not state the latest value, the runner writes the series' own figures first, in code. The Fact says what the series counts in the words of its table's own description.

**What is cut.** A sentence, or a clause after a semicolon, that holds a number no cited passage holds is cut, where a run before this day showed it with "(not confirmed: ...)" beside it; when the figure stands in a passage another source of the run gives, that source joins the row's sources (at most two) and the sentence stays. A name's own number ("Unit 1", "Part 53") is not a figure. A sentence that names PJM, MISO, NYISO, ISO-NE or SPP beside a measured quantity is cut, whoever published the figure. A market size, a growth rate to a future year or a forecast of a market's value is cut, whoever repeats it. A Capital row whose amount is in no cited passage is left out, and amounts are written one way ("1.52 billion USD"). At most ten policy actions are shown, one a docket, picked on the run's own model: only actions that name the niche's own subject.

**The writing is whole or asked for again.** A writing answer that lacks the Fact of a drawn trend, ends one in an ellipsis, or gives no timing sentence is asked for once more, and the run goes on with the better of the two. A Fact that still does not state its series' latest value begins with a line written in code from the series itself. For a yearly series the writer is given the change from a year earlier and over five and ten years, and the last twelve values, so that a Fact compares with recent years and not with a first year decades back. A sentence about "the series" itself and a bracketed remark of the writer's about its notes are taken out.

**Which series are offered.** A series is ranked first by how many of the niche's own words its title holds, then by whether its table is a US one. No series about batteries or storage is offered and a trend whose title is about them is deleted (the owner's word of 6 December 2026); no series of a grid whose figures the ERW may not show is offered.

**What it costs.** Eight calls, nine when the writing is asked for again (two reading passes and the policy pick among them; the series pick and the policy pick now run on the writer's model), at most USD 1.00 a run as before; the runs of 6 December cost USD 0.55 to 0.67 and took about three minutes on the data machine.

## The tabs of a run written before 9 October 2026

| Tab | What it holds |
|---|---|
| Scope and definitions | What the niche is, the terms a newcomer needs, its value chain, and the neighbouring niches kept out |
| Trends | Five numbered trends. Each has a Fact paragraph, a table and a chart drawn from that table |
| Company landscape | The companies on the map, each with the trends it serves and the reason it is there, in one sentence from a source |
| Deal funnel | Every organisation the run found, the stage of the funnel it reached, why it stopped there, its score, and where it was found |
| Pipeline map | The companies selected from the landscape, with founders, the signal that surfaced them, the route in, and the size of their market where a source gives one |
| Capital | Rounds, grants, project finance and acquisitions in the niche |
| Incumbents | The large players and public comparables, each with the one metric that matters |
| Risks | What could break the thesis, and what is not known |
| Policy | The ERW's own policy actions that bear on the niche |

## Where a number comes from

Every fact, row and figure carries the sources it rests on, as small numbered links. A source is either a web page the run fetched or a table of the ERW.

**Every number is checked against the fetched sources its row cites.** A short cell whose number is not found there is replaced by "not confirmed". A sentence (40 characters or more) keeps its words and its numbers and is followed by "(not confirmed: ...)", naming each number no cited source holds, so the reader sees both the sentence and which of its numbers no source gives (session 10236's audit counted 80 such numbers in 49 texts of the five runs saved on 6 October 2026). A trend's written Fact holding such a number is not shown: the trend's cited claim stands in its place. Nothing is estimated to fill a gap, and nothing is smoothed.

Since 4 December 2026 (session 12410, window 3's hostile read of the five reports shown to a reviewer): a fact (a trend's, or the sentence at the head of a tab) none of whose figures a cited source holds is written "not confirmed" whole, not kept with every figure tagged; a number inside an identifier (a CVE number, a docket number) is a name and is not checked as a figure; a year a publisher projected (the EIA-411 years marked projected) is not drawn as an observation; an amount carries its currency once; and the web search returns no page of the licensed databases (PitchBook, Crunchbase, Harmonic), whose figures come only through the user's own account, nor of four market-report sites whose market sizes the five runs cited (marketintelo.com, dataintelo.com, verifiedmarketreports.com, market.us). A data vendor's public page is still read, and labeled. A chart drawn from an ERW table names the table's publishers in its source line, through the tables a derived table is computed from (Berkeley Lab for the interconnection durations). A Seed, Series or other venture round is not written for a company that the report's own Incumbents give a ticker or call public, or that the SEC's list of tickers has on an exchange: a listed company raises no such round (one run had written a Series C for SolarEdge, from a market-report site). An incumbent whose name, less its corporate suffixes, is the name of an exchange-listed company in the SEC's list of tickers takes that ticker, and a kind that calls it private is replaced; a written ticker that the list holds for another company (HY is Hyster-Yale's, not Hitachi's) or for none is blanked, never guessed, and every change is logged (a machine without the list changes nothing). A trend is not drawn with a series that measures what an earlier trend's chart measures: the same table, entity and variable, the same EIA series, or Berkeley Lab's median time from request to operation read once in years and once in months. A median or total from a summary that counts its projects or requests is not drawn from, or to, a year that counts fewer than five of them (one run compared 2025 with 1999, a year of one project). A figure the writer states as the drawn series' value for a year the series holds, in the series' own unit, is compared with that value at its own precision and replaced by it when they differ, the title's figure too ("The 2025 median build took 61 months" over a chart of 65.3); no model is asked again, and a figure in another unit or in a sentence without a drawn series (a capacity factor beside a series in MWh, the Timing tab) is not read by this rule. A Capital amount in a currency is kept only when a cited passage writes its number within 25 characters of that currency's word or sign; else it is written as not disclosed (one run turned "combined 4 GW" into 4 billion dollars).

Since 5 December 2026 (session 13501, the owner's word that report mills and pitchbook.com are blocked): the web search is told 48 hosts it never returns, each with every subdomain: the three licensed databases (pitchbook.com, crunchbase.com, harmonic.ai) and the report mills, sites whose business is selling syndicated "market size and forecast" reports (marketsandmarkets.com, grandviewresearch.com, precedenceresearch.com, mordorintelligence.com, fortunebusinessinsights.com, alliedmarketresearch.com, researchandmarkets.com, imarcgroup.com, expertmarketresearch.com, verifiedmarketresearch.com and 30 more, 40 in all, listed in `warehouse/thesis/build.py` REPORT_MILLS), the release wire openPR, which such sellers fill, and four sites of machine-written "statistics" and "best software" lists (gitnux.org, zipdo.co, worldmetrics.org, wifitalents.com). Their free pages give a market size, a growth rate to a future year and a list of "key players" with no method a reader can check, and a projection is not a measured figure. The same list is refused by the fetcher ("not fetched: market-report site"), and a cited address on it never becomes a source of a report, whatever the search returns. GlobeNewswire, PR Newswire, Business Wire and the other wires stay readable, since they carry the companies' own announcements of a round, a grant or an acquisition; an address on a wire whose path names a market report, a forecast span of years or a CAGR is dropped as a source. A niche that names no oil or gas word is offered no oil or gas policy action because a word matched ("transmission" had brought in a rule on natural gas transmission facilities). A run from a working copy that reads the warehouse's tables through `--in-dir` reads the SEC's list of tickers beside them.

## The placeholders

| On the page | Meaning |
|---|---|
| not disclosed | No fetched source gives this |
| not confirmed | A figure was offered but does not appear in a fetched source, so it is not shown. After a sentence, "(not confirmed: ...)" names the numbers in it that no cited source holds |
| not held yet | The ERW has no source for this |
| PitchBook pending | Asked of PitchBook; shown when the PitchBook answer is submitted |

Each placeholder says why on hover.

## Which companies are on the map

This section and the next describe a run written before 9 October 2026. A run since then searches for no company: its company tabs hold only what a data provider's pasted answer gives, labeled with the provider's name, with no score of the ERW's.

A company is on the landscape when it is a private company, fits the stage and geography you asked for, and a fetched source ties it to at least one of the five trends. Its row says which trends and why.

An organisation that does not meet this is not dropped silently: it stays in the Deal funnel with the stage it reached and the reason it stopped, for example "outside the geography asked for" or "no fetched source ties it to one of the five trends".

In such a run companies came from three places: the ERW's own companies and deals tables, web search, and PitchBook (below). The funnel says which for each.

## The confidence score

In a run written before 9 October 2026, each company has a score from 0 to 100 that says how well documented it is, with one line beside it saying what it rests on. A high score means several independent, recent sources agree and the company or an investor confirms its stage and funding. It is a measure of the evidence, not of the company's quality.

## PitchBook

The ERW cannot sign in to PitchBook and holds no PitchBook data of its own. A finished run shows a request: the companies it wants looked up, and a text to paste into a Claude chat that has your own PitchBook connector. That Claude returns the figures in a stated format, you paste its answer into the box on `/thesis`, and the report completes.

- Every figure from PitchBook is labeled "PitchBook" wherever it is shown, and is never mixed into a figure from another source.
- PitchBook's figures are shown as PitchBook returned them, through your own account. The ERW does not check them.
- They are kept with the run, in the internal table, and nowhere else.
- The key in the request works once, for that run only.

## Harmonic and Crunchbase

Since session 150 the same stage takes two more providers. In the panel of a finished run you choose the provider before copying the request: PitchBook (chosen when the panel opens), Harmonic or Crunchbase. The request text changes with the choice, and the answer box takes only the format of the provider chosen: given another provider's answer it stores nothing and says which format it was given.

- **Whose data it is.** As with PitchBook, the ERW signs in to neither and holds no data of theirs. What you paste is your own licensed copy, brought by you from your own account and shown to you. It is not published, not redistributed and not kept in the public warehouse: it is kept with the run, in the internal tables, and nowhere else.
- **The label.** Every figure a provider supplied stands with that provider's name. The label's hover says where the figure came from, the provider's own sentence on redistribution where its public terms could be read, the format, when the answer was pasted and the first characters of the hash of the pasted text. A figure with no provider keeps the label it has always had.
- **Where two providers differ.** When two providers give the same fact differently (total raised, the last round's date or amount, the post-money valuation, the headquarters, the founding year, the number of employees, the founders, the investors, the lead investors of the last round), each value is shown as its provider gave it and the lines are marked "differs". None is averaged, none is preferred and none is dropped. Descriptions and other prose are shown side by side and are not marked.
- **Which fields are read.** Only fields that the provider's own public documentation names, under its own names. Anything else in an answer is kept exactly as given, is not used for any figure, and is counted beside its company as "not mapped", with its names on hover.
- **Harmonic's amounts.** Harmonic's documentation does not state the currency of a company's total funding or last round, so those two are shown as the plain numbers Harmonic returned. Its valuations are documented as US dollars.
- **Crunchbase's employees.** Crunchbase gives a range, not a count. It is shown as the range and is marked as differing from another provider's count only when the count falls outside it.

## What the report cannot tell you

- **It finds what is written down.** A company with no public trace, in stealth or with no press, is not found.
- **The landscape depends on the trends.** A real company in the niche that no source ties to one of the run's five trends is in the funnel, not on the map.
- **Two runs of the same niche are not identical.** Web search returns different pages on different days. Run a niche again if a company you expected is missing, and read the funnel.
- **A source can be wrong.** The report repeats what its sources say, with the link, so you can read the source yourself.

## The page as it stands (session 334, 20 October 2026)

- **Version 1, as it stands.** The owner's roadmap holds version 2 (the next builder) on hold; this pass changed no
  feature of the page.
- **The charts** of a report (the trends, the funnel of a run written before 9 October) are drawn in SVG through the
  site's shared chart set since session 318; no value moved.
- **No download, no checked number**: the runs are an internal table read through functions that check the internal
  token (the opening of this note), so `check-values`, which asks with the public key, reads none of them, and the page
  offers no file. `check-thesis` reads the page; its report tabs are proven only against its stand-in
  (`site/scripts/thesis-stub.mjs`), as the check itself says.
