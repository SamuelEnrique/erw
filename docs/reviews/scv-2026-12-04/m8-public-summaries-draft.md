# M8: a short public summary for each open tool (a draft for Samuel)

Fault M8 of the hostile read of 4 December 2026: every method note a reviewer may open at /data/methods/ reads as a work log, with session and chain numbers, file paths, queue files and the machines named (the grid network's note is about 19,000 words). The read offered two fixes: shut the list of notes on /data to reviewers, or write a short public summary for each open tool. Samuel has not ruled. This file drafts the second option so the two can be compared. Nothing in it is live: no page, note or table was changed, and each summary below would stand in front of its full note only if Samuel chooses this option.

Each summary was written from the notes named under it and, where a note and the page differ, from the page's code. It names no session, chain, file or machine, and quotes no figure of a grid whose prices are held.

## Datacenters (/cost-of-power)

**What it shows.** What a datacenter or other large load would have paid for wholesale power at a US hub or load zone over the last twelve months, and whether the power will be there, how clean it is and how soon it can be had. The reader sets the size, how the load runs (flat, off in the dearest hours, or shifting energy to cheaper hours) and how it buys, and compares two scenarios. The All grids view puts every region in one table.

**Whose data.** Power prices from ERCOT, CAISO and SPP. Demand, carbon, generators and utility sales from the U.S. Energy Information Administration (EIA). Plant emissions from the EPA's eGRID. Queue data from Lawrence Berkeley National Laboratory. Texas delivery tariffs of Oncor, CenterPoint Energy, AEP Texas and Texas-New Mexico Power, and the Public Utility Commission of Texas's transmission rate. Large-load rules from utilities' and regulators' documents.

**Method.** A flat load's cost per MWh is the mean of the hourly prices over the newest twelve months that each hold at least 95 percent of their hours; nothing is filled. A flexible load decides each hour only on day-ahead prices published before it; the same load with every price foreseen stands beside it, as the most it could have saved. Power per GPU-hour is the cost per MWh times the power per GPU times the overhead ratio, over 1,000.

**What it does not claim.** The price is wholesale energy, an average over a hub or zone, not what one site pays: delivery, ancillary services, losses, retail margin and taxes are not in it. Time to connect is a generator's wait, not a load's. NYISO and ISO-NE read "license needed", PJM needs a licensed source, and MISO is paused.

**The full notes:** /data/methods/datacenter_cost, /data/methods/siting (the All grids view) and /data/methods/cost_of_power.

Read from: datacenter_cost, siting, cost_of_power (and the page's code for the three answers).

## Grid (/grid)

**What it shows.** The US power system hour by hour, for the Lower 48, the seven grid operators' areas and the EIA's thirteen regions, in four tabs. Network draws power flowing between balancing authorities, as a network or on a map. Mix gives generation by source and demand. Clean gives the carbon-free share of generation. Gravity places each grid nearer the centre the more of its power it imports. A grid's panel adds its generators, trading partners, queue and known datacenters.

**Whose data.** The EIA's Form EIA-930: hourly demand, generation by source, interchange and the EIA's CO2 estimates; and its monthly generator inventory. For California's generation since 16 December 2025, when the EIA's series changed, CAISO's own supply by fuel. Queue positions from the operators' own queues.

**Method.** Each tie between two authorities is counted once, as the authority whose code sorts first reported it, or from the other's report with its sign turned. The newest hour shown is the latest in which at least 90 percent as many pairs reported as in the median hour, so a half-filled hour is not drawn. Carbon intensity is CO2 from generation over net generation. An hour is used only when it is above zero, within a quarter of the median of the four hours around it, and between one third and three times the grid's own median; a value that fails becomes a blank, never filled.

**What it does not claim.** Interchange runs about two days behind the clock, because the EIA publishes a local day's interchange on the second morning after it. The EIA reports totals between authorities, not flows on lines. Generation is what the grid's plants produced, not what its customers used, and carbon is an average, not the marginal plant.

**The full notes:** /data/methods/grid_network, /data/methods/generation_mix_hourly, /data/methods/emissions and /data/methods/impossible_hours.

Read from: grid_network, generation_mix_hourly, clean_energy, emissions, impossible_hours, authority_facts, california_reliability, energy_projects, datacenter_facilities (and the Grid tool's code for its tabs and panel).

## Research (/research)

**What it shows.** Charts and short findings computed by code from the warehouse's public tables: a form for a reader's own question, which a person answers by email; today's chart, a record or unusual move the daily scan found; this week's chart, chosen by a fixed rule; a library of finding cards, each with its data, its Python and a Stata do-file to download; and an archive.

**Whose data.** Whatever public tables a chart reads, each named on its card with its publisher: for example the EIA's grid and fuel price series, the public power prices of ERCOT, CAISO and SPP, and Lawrence Berkeley National Laboratory's interconnection queue data.

**Method.** Each day a scan reads every public table with a time axis and flags five kinds of news: a record high or low, a first negative price, a spike beyond a multiple of the series' own history, a weekly change outside its five-year range, and a break between two series that normally move together. A value is judged only once it has settled, and a paused publisher, a known gap or a recorded data fault is never flagged. Each week every measure's change is ranked among that measure's own earlier changes, and the highest rank is the chart of the week; a count of what the ERW itself has collected never wins. A model drafts the week's note, and every number in it must appear in the chart's own sentences.

**What it does not claim.** A flag is a statement about a table, not about the world, until a person has read the rows. Scanning thousands of series raises some flags by chance, and each run records how many to expect. No card reaches the library before the owner approves it.

**The full notes:** /data/methods/automated_analysis, /data/methods/automated_analysis_scanner and /data/methods/automated_analysis_findings.

Read from: automated_analysis, automated_analysis_scanner, automated_analysis_findings.

## Ask (/ask)

Ask already has such a summary, written for a public reader: /data/methods/ask_answers, about 500 words. It says what Ask reads, how an answer's numbers are checked and what it will not do. It is the model the four summaries above follow, and needs no draft here.

Read from: ask_answers.

## Thesis Builder (/thesis)

**What it shows.** A map of one niche's market for an investor. The reader types a niche, with a stage and a geography if wanted, and some minutes later a report opens in tabs: scope, five trends each drawn with a real series, capital, policy, risks, incumbents, timing and references. The form refuses a whole sector and offers narrower niches. The company tabs are filled only from an answer the reader pastes from their own PitchBook, Harmonic or Crunchbase account; until then each says so. A review link allows two runs.

**Whose data.** A trend's series comes from the ERW's own tables first, each naming its publishers, otherwise from the EIA's API. Other facts come from web pages found by search, each cited with its link and the day it was read; the search returns no page of the licensed company databases. The Policy tab reads the ERW's policy monitor.

**Method.** Anthropic's Claude models research the niche through web search and the warehouse's tables. For each trend a model picks the one series that measures it, or none; a series is drawn as published, never filled, smoothed or rescaled. Every number is checked against the sources its row cites: a cell that fails reads "not confirmed", and so does a fact none of whose figures a source holds. A company the SEC's list of tickers shows as listed is given no venture round.

**What it does not claim.** The report describes the market and never argues which company or approach will win. It finds only what is written down, two runs of one niche can differ, and a source can be wrong: every link lets the reader check. A provider's figures are shown as returned, labelled, unchecked. Runs are kept internal, with no download.

**The full note:** /data/methods/thesis.

Read from: thesis (and the Thesis Builder's code for its sources and models).

## What the drafting found in the notes

- The thesis note still names FRED as a source of trend series. The code has set FRED aside under the warehouse's license verdict, so the summary above names only the ERW's tables and the EIA. The note's FRED row would mislead a reviewer as it stands.
- The datacenter_cost note's "Will the power be there" counts the hours at or above 95 percent of the year's highest demand. The page now counts the hours of the last twelve months at a price of USD 1,000 per MWh or more, with California's emergency notices beside them. The summary describes neither in detail, so it holds whichever the note ends up saying.
- The cost_of_power note describes an earlier form of the page (a flat load against the cheapest 80 percent of hours). It is open to reviewers as the page's own method, but the page a reviewer sees is the one datacenter_cost describes.
