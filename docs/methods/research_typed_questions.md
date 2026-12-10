# Research by typed question: method

Energy Research Warehouse (ERW), chain 825 (sessions 15200 to 15399, 10 December 2026). An internal page, `/internal/research`, takes a question in a person's own words and answers it from the warehouse: one sentence with its number, one chart drawn with the finding card, the rows behind the number with each table's publisher, license and read day, and a Python and a Stata file that reproduce the number. A question the warehouse cannot answer honestly gets a plain refusal that says what is held and what is not. No model writes any part of an answer. The page is in the internal view only (404 without the internal cookie); the public Research page is unchanged.

## The engine

- `warehouse/analysis/research/engine.py` holds the question modules (`q_*.py` in the same folder). Each module declares the words a question must hold to be its own (`MATCH`: groups of words, every group matched), the tables it reads (`TABLES`), and for a table that mixes publishers, which publishers' rows it reads (`READS`).
- **The pick.** A question goes to the module all of whose word groups it matches, the most groups first. A question that names a grid whose data the ERW holds only under a license it does not have (NYISO, ISO-NE, MISO) is refused, naming the grid and why. A question no module matches is refused with what the modules can answer and what is not held.
- **The license guard.** Before a table is read, `common.may_read` checks it: a public table is read; a table marked "license needed" is read only for the publishers the module names, and only when none of them is held. A held publisher's rows are never read for an answer.
- **The answer.** `compute` reads the tables from the warehouse's output directory and returns the rows; `numbers` computes every number of the card from those rows alone; `card` writes the sentence, the chart (a finding card chart: `lines`, `bars_free` or `line_with_fleet`), the callouts and the paragraph from the numbers. The CSV carries every row under comment lines naming the question, the time it was computed, the module, and each table with its publisher, license and read day (the `Retrieved` line of the table's header).
- **The files.** Each answer writes its CSV, a Python file and a Stata do-file. The Python file reads the CSV and prints each number as `key=value`; the engine runs it and compares each number with the card's (`reproduced.python_all_matched`). The Stata file computes the same numbers to the owner's rules (no line continuation, every variable destrung with force). Stata is not on the machine that computed the stored answers: the files were written and the Python run there, and the Stata state is said, "not run here".

## The typed path

`/internal/research` posts a question to `/internal/research/ask`, which queues it as a row of `public.analysis_requests` with the finding `research_question` (the same queue as the findings, migration 027; internal token, same-origin only). The data machine's worker (`warehouse/analysis/findings/worker.py`) answers it with the engine and writes the card into the row; the page reads it back every 15 seconds through `GET /api/analysis?id=`. When the data machine is off the row stays queued and the page says so. The CSV, Python and Stata files of a live answer are made in the browser from what the card carries.

The five stored answers on the page are built by `warehouse/analysis/research/build_page.py` into `site/data/research/answers.json`; a card whose Python file does not reprint every number is not written.

## The five questions (10 December 2026)

1. **Did the Texas evening premium fall as batteries were added?** `ercot_peak_premium_annual` (HB_BUSAVG, peak minus midday median) beside `storage_buildout_monthly` (ERCOT battery power in operation, December of each year), from the first year with 100 MW or more of batteries. It did not fall: it rose from USD 0.52 per MWh in 2019 to USD 13.65 in 2025, highest in 2022, as the fleet grew from 107 MW to 13,909 MW. A comparison of two series over years, not a causal estimate.
2. **In which hours does a 2-hour Texas battery earn half its revenue?** `ercot_all_hub_prices_history`, real time, HB_BUSAVG, the last full year: the 15-minute prices averaged to hours on the UTC hour, then placed on the Central clock; the battery discharges 1 MW in the two dearest hours of each day; the fewest hours that hold half of that revenue. Charging cost, losses and ancillary services are left out.
3. **Where did curtailment rise fastest in two years?** `iso_curtailment_monthly`, wind and solar curtailed, the twelve months to the latest month every grid held reports, against the same twelve months two years before. CAISO and SPP only: ERCOT's curtailment is not in the table, and the held grids are not read.
4. **The share of ERCOT's approved large load drawn at its joint peak** (in place of "New York's large-load waits against the rules"). `ercot_large_load_status`: the observed simultaneous peak over the load approved to energize, in the latest report against the report about a year before. The New York question was replaced because the warehouse cannot answer it honestly: NYISO's data is held under a license the ERW does not have, the table of waits is internal, and no New York rule on how long a large load may wait is among the rules the ERW shows. Typed, the New York question gets the refusal.
5. **The cheapest against the dearest public grid for a flat load this year.** Day-ahead hourly prices from `ercot_all_hub_prices_history`, `iso_hub_prices_history` and `iso_dam_hub_prices` (CAISO, ERCOT and SPP rows only): every hour from 1 January (00:00 UTC) that all five hubs hold. A hub's price is its plain mean over those hours; a grid's is the plain mean of its main hubs (ERCOT HB_HUBAVG; CAISO SP15 and NP15; SPP North and South). Day-ahead energy only: no transmission, capacity or delivery charge. PJM's prices are not in the warehouse.

Each question was asked three times in three wordings; a question was kept only if the three answers agreed. Each headline number was checked by hand against the tables by another route (`runs/c825/research_handcheck.py`: the csv module and not pandas, the daily curtailment tables and not the monthly one, the 15-minute history streamed line by line): 23 checks, all matched.

## Five more questions (10 December 2026, part D)

Chosen across the system (gas, oil, nuclear, carbon, data center construction); none reads a table the first five read, nor one another's.

6. **US gas in storage this week against a year before and the five-year average.** `eia_gas_storage_weekly`, Lower 48 working gas: the latest week against the same week 364 days before, and the plain mean of the same week in each of the five years before. EIA computes its own five-year average, which can differ slightly where report weeks shift.
7. **The state whose crude output grew most over a year.** `eia_crude_production_state_monthly`, field production in thousand barrels a day, the latest month every state holds against the same month a year before; the federal offshore Gulf is shown, not ranked; Alaska's North Slope subtotal left out.
8. **US nuclear capacity out of service this year.** `eia_nuclear_outages_daily`, capacity in outage and fleet capacity each day from 1 January to the latest day, against the same days of last year: the mean, the share and the worst day.
9. **The California carbon allowance at auction over a year.** `carb_auction_allowance_prices`, the current-vintage settlement price at the latest auction against the auction four quarters before, with the range since the first auction held and the share sold.
10. **US private spending on data center construction.** `census_c30_construction_monthly`, value put in place, not seasonally adjusted, the twelve months to the latest month against the twelve before, and each whole year.

Each was asked three times in three wordings (fifteen asks, all agreeing, every Python file reprinting its numbers); twenty figures were checked by another route, the csv module on the raw tables with no code shared with the modules, and all twenty matched (`docs/state/c825/research10_handcheck.out`).

## Refusing a near answer (the laptop's rows FV7 to FV11, 10 December 2026)

- A held grid's place is read before any answer is picked: NYISO with "NY", "NYC", Manhattan and Long Island; ISO-NE with Boston and the six New England states; MISO with Minnesota, Michigan, Wisconsin, Iowa and their cities. PJM and its cities (Chicago, Philadelphia, Pittsburgh) are named as not held. Words are matched whole, so "any" is not "ny" (`warehouse/analysis/research/engine_places.py`).
- Each answer names the places (`PLACES`) and the measures (`COVERS`) it gives. A question that names another place (Virginia, Hawaii, a state for the national gas card) or another measure (a wait, a payment, emissions, load, a 4-hour battery) is refused, saying which answer was nearest and what it covers. Of the thirty wordings asked before this rule, one is now refused, rightly: "How long do large loads in Texas wait to connect, and how much of what ERCOT approved is drawing power?" asks a wait the card does not give.
- Every card says, under the question as typed, what it answers ("This card answers").
- A table's line names the publishers whose rows were read, and the newest read day of those rows; a table that also holds a held grid says so ("the table also holds ISO-NE, MISO, NYISO under a license the ERW does not have, not read here").
- The two cards priced at `HB_BUSAVG` call it ERCOT's bus average, as `docs/methods/ercot_peak_premium.md` does, apart from the hub average `HB_HUBAVG` the flat-load card and the battery tab use.
- Probe of 29 questions after the mends: `docs/state/c825/research_pick_probe.out`.

## What it does not do

It answers only the questions its modules know, and refuses the rest; it never guesses a table for a question it does not know. It never reads a held publisher's rows. It writes no warehouse table and takes no data lock.
