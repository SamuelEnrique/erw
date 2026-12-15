# A reader's own files beside the public record, on the reader's own machine (`erw.private`)

Energy Research Warehouse (ERW). Written by session 24004 (chain 915, 14 December 2026) as the one note for the private data path of the `erw` Python package: where a reader's own file is kept, how it is typed into the ERW's three table shapes, which public tables a run sets beside it, the arithmetic of every figure the bills run prints, the seal that keeps a run on the machine, the tests that hold the seal, and what the path does not do. It builds on the package's own-file check (`package/src/erw/ownfile.py`, chain 830). How a person uses it, step by step: [`docs/private_data.md`](../private_data.md).

**No private figure is in this note, in the repository or in any log.** The files the tests read are fixtures: invented numbers, each file named `fixture_...` and saying so on its first line (`package/tests/fixtures/private/`). No figure of a fixture is quoted here or in any other document, and a test fails if one is (`package/tests/test_private_run.py`, the last test).

**It is not a page.** Nothing here is on the site. It is code a reader runs on their own machine: `python -m erw.private`, or `from erw.private import ...`.

This note covers the workspace, the typing, the public side, the bills run, the load run, the meter run, the large-load run and the seal. The package's fourth run, on a rate plan's terms and a meter's peak, has a note of its own; the fifth kind of file below and the sixth run, which reads it, are in that note too (chain 906).

## 1. Three steps, kept apart

| Step | What it reads | What it writes | A connection |
|---|---|---|---|
| `add` | one file of the reader's | one typed table in `private/` | none |
| `pull` | a table's name, and a first and last date if the reader types them | one copy of a public ERW table in `public/` | yes, unless `--from-file` |
| a run (`bills`, `load`, `meter`, and the fourth run) | `private/` and `public/` | one new folder in `runs/` | none: sealed (section 6) |

The design rests on that separation. The one step with a connection takes a table's name, at most two dates (each checked to be a date) and nothing else, never opens `private/`, and refuses to start while a run is open. The steps that read the reader's rows open no connection. So no private value can reach a request, by accident or by a fault in the code: the code that sends and the code that reads private rows are never the same code, and a test reads the source to hold that (section 7).

## 2. The workspace

One folder, by default `erw-private` in the home folder, or the folder `ERW_PRIVATE_DIR` names:

| In it | What it is |
|---|---|
| `ERW_PRIVATE_WORKSPACE.txt` | what the folder is; a later call looks for it |
| `.gitignore` | one rule, `*`: if a repository is ever made around the folder, nothing in it is added |
| `private/` | the reader's rows, typed. Every row carries `source`, `retrieved_at` and `x_license` = `private` |
| `public/` | copies of public ERW tables, each with its license, version line, citation and the table's own header |
| `runs/<time>_<run>_<label>/` | one folder a run: the answer and the files that reproduce it |
| `log.csv` | what was typed, copied and run, and when: a table's name, its shape, a row count. No file name, no folder, no value |

A workspace is refused in two places, at `init` and again at every later call:

- **Inside a repository** (a folder with `.git`, `.hg` or `.svn` at or above it). A commit or a push would carry the rows out with no one meaning to send them.
- **Inside a folder a sync program copies to its servers** (a path with a part named OneDrive, Dropbox, Google Drive, My Drive, iCloud Drive, Mobile Documents or Box, or under the folder the system's `OneDrive` variables name). On many Windows machines the Documents folder is such a folder; the home folder itself usually is not.

The second list is a list of names. A sync program under another name, a network drive and a backup program are not recognized: the reader chooses the folder and the check catches the common mistakes.

## 3. Typing a file

`add` reads one file and writes one table in a standard shape ([`docs/datastandard.md`](../datastandard.md)). Five kinds.

**`bills`**: one row a bill, the columns `period_start`, `period_end`, `kwh`, `amount_usd`, and `demand_kw` if the bill has one.

| Rule | Why |
|---|---|
| One bill becomes two `series` rows, `billed_energy` in MWh (kWh divided by 1,000, in exact decimal arithmetic) and `billed_amount` in USD; a third, `billed_demand` in MW, when `demand_kw` is given | the standard's units hold no kWh and no kW |
| `ts_utc` is the period's first day at `00:00:00Z`; `x_period_end` is its last day, that day included; `freq` is the period's length in days (`P30D`) | the standard asks a period of a day or longer to be stamped at midnight UTC; a bill's days are calendar days at the site |
| A date is written `2026-09-01`. A number is a plain number with a point: no currency sign, no thousands separator | `03/04/2026` is two different days to two readers; a guess is worse than a refusal |
| A period that ends before it starts, a period over 100 days, energy below zero, and two bills that share a day are refused | each is most often a typing mistake; a bill for energy sent back to the grid is not read by this kind |
| `--state TX` writes `geo` = `US-TX` on every row | the bills run needs the place |

**`meter`**: one row an interval. Either the columns `start` and `kwh` (or `kw`), or a utility's export in the Green Button layout (`DATE`, `START TIME`, `USAGE`, with `TYPE` and `UNITS` when present).

| Rule | Why |
|---|---|
| One interval becomes one row: `energy_use` in MWh, or `load` in MW for a file in kW | as above |
| `ts_utc` is the interval's start in UTC. A file in local time needs `--tz` (a zone's name, `America/Chicago`); a file whose every row is written `2026-09-01T21:00:00Z` needs none | the standard stores UTC, and a file's clock is not in the file |
| The hour that happens twice when daylight saving ends: two rows in the file's order are read as the first and the second; one row alone is refused until the reader says which it is (`--ambiguous first` or `second`). A time in the hour that is skipped in spring is refused | the file is the only witness; nothing is assumed |
| Intervals of 15, 30 or 60 minutes, every row on that grid, no interval twice. A missing interval is an omitted row, and the table's header counts the gaps | the standard's rule for a gap |
| In an export, every line above the header row is passed over and never kept; rows of another service (gas) are passed over; a unit other than kWh is refused | those first lines hold a name, an address and an account number |
| In an export, only the date, the start time and the usage are read: a cost column, a notes column and the end time are not kept. A date written `9/1/2026` is read month first, as utilities in the US write it; the plain forms take `2026-09-01` alone | the export is the utility's own layout; a file the reader types has one form of date and no guess |

**`terms`**: one row a term of a contract or a rate plan, the columns `term`, `value`, `unit`, and `from` (the date the term holds from) or one date for the whole file (`--from`).

| Rule | Why |
|---|---|
| A term is one of a fixed list (`erw.private.TERMS`): energy rates, the demand charge, the fixed charge, the peak's hours and days, a contract's price, share and power, and the terms the fourth run reads | a free-text term could not be read by a run, and could hold anything |
| Each term is written in a unit of its list and converted exactly: cents per kWh and USD per MWh to USD per kWh; kW and kWh to MW and MWh; USD a month as USD; days as a count | the standard's closed list of units |
| `ts_utc` is the date the term holds from. A later value takes a later date; the same term twice from one date is refused | a run reads the terms in force on a day |

**`statements`** (chain 906): one row an interval of an owner's own statements: the energy delivered to the grid and drawn from it, the amounts paid, and the megawatts held in each ancillary service. Its time is read by the `meter` kind's rules, with the same code; its other rules are in the note of the run that reads it.

**`standard`**: a file already in one of the three shapes (`series`, `entities`, `events`). It is checked (section 4), its columns are kept as written, `retrieved_at` is filled where empty and `x_license` is set.

On every kind:

- The typed table is named `private_<label>_<kind>` (or `_series`, `_entities`, `_events`). The label is the reader's short name for the site, lowercase letters, digits and underscores, at most 20 characters. It is written into every row (`entity` = `private:<label>`), so it should name nothing a stranger could use.
- `source` is `private:<label>_<kind>`, `retrieved_at` is the moment the file was read, `x_license` is `private`. The table's header says `PRIVATE`, `License: private`, the kind, the read time, the rules applied and the SHA-256 of the reader's file.
- A file that says `FIXTURE` or `MADE UP` of itself, in its first line or in a line beginning with `#` among its first thirty, is typed into a table whose header keeps one fixed line saying so (`erw.private.workspace.MADE_UP_LINE`). The file's own words are not copied. The same words further down, in a row or a column's name, are not read: a real file may hold them.
- **What is never copied**: the name of the reader's file, its folder, the lines above an export's header row, and any column the kind does not name. A file with such a column is refused, not trimmed, and the refusal names the column and never its values.
- **What a spreadsheet leaves behind** (bills and terms files): a column with no name and no value, and the rows with no value at the file's end, are passed over, since a spreadsheet saves both around a table. A column with no name that holds a value is refused, and so is an empty row between two rows. A refusal names the row's own line in the file, blank lines counted.
- A refusal says what was found and what to write, and leaves nothing behind. It may quote the one cell that did not fit (a number written with a comma, say), so a refusal can show a value of the file on the reader's own screen; it is written to no file.
- The typed table is checked again after it is written. If it did not pass, it is removed: a fault of the code is not left in the workspace as data.

## 4. The check, and two differences from the warehouse's validator

`erw.private.check(path)` says which shape a file is, from its header row as the validator decides it, and whether it fits. A `series` file goes to `erw.check_file` (chain 830). An `entities` or `events` file is checked here under the validator's own check names. In a clone, `package/tests/test_private_intake.py` holds the lists (entity types, statuses, columns, units) equal to those of `warehouse/validate/erw_validate.py` and runs every typed fixture table through the validator itself.

Two differences, both on purpose and both stated in the report:

| The validator | A private table | Why |
|---|---|---|
| An `events` row needs a `source_url` | It may be empty | a contract in a drawer has no public address |
| An `entities` table with a `source_url` column needs an address on every row | A row may leave it empty | the same |

A `source_url` that is given must still be `http` or `https`: a path on the reader's disk is refused, since it would write a folder's name into the table.

The standard has no entity type for a customer's own site. A reader's `entities` file uses the types the standard has (`plant`, `data_center`, `company` and the rest); a site with none of them is carried by its label in the `series` tables. A new type is a change to the standard and is not made here.

## 5. The public side, the bills run, the load run and the meter run

### Which tables a run reads

`pull` copies a table only when `erw.license(table)` gives the verdict `public`. On 14 December 2026 the runs read seven: the bills run the first two, the load run the second, the meter run the third, and the large-load run (chain 906) the third and the four below it.

| Side | Table | The row read | License verdict |
|---|---|---|---|
| Retail | `eia_retail_electricity_prices` ([note](eia_retail_electricity_prices.md)) | `eia:retail_price:<state>:<sector>`, `retail_price`, USD/MWh, a month. Sector `RES`, `COM`, `IND` or `ALL` | public |
| Wholesale, Texas only | `ercot_peak_premium_monthly` ([note](ercot_peak_premium.md)) | `ercot:HB_HUBAVG` (or another ERCOT hub the reader names), `all_mean`: the plain mean of the month's 15-minute real-time settlement point prices, USD/MWh; and `n_intervals`, the count behind it | public |
| Wholesale by interval, Texas only | `ercot_all_hub_prices_history` | `ercot:HB_HUBAVG` (or another ERCOT hub the reader names), `spp_rtm`: ERCOT's real-time settlement point price at the hub for one 15-minute interval, USD/MWh | public |
| Average CO2 rate, Texas only | `carbon_intensity_hourly` ([note](emissions.md)) | `eia930:ERCO`, `intensity_demand`: EIA-930's CO2 consumed over demand in ERCOT's balancing authority, kgCO2/MWh, an hour | public |
| Marginal CO2 rate, Texas only | `epa_avert_marginal_co2_hourly` ([note](avert_marginal.md)) | `avert:texas`, `co2_rate_marginal`: AVERT's rate for each hour of 2023, kgCO2/MWh | public |
| Waits to connect, Texas only | `interconnection_durations_summary` ([note](interconnection_durations.md)) | `lbnl_durations:ercot`: the median and quartile months from request to operation and the count of projects, by year of operation | public |
| Large load status, Texas only | `ercot_large_load_status` ([note](ercot_large_load_status.md)) | `ercot:large_load`: the figures each of ERCOT's Large Load Interconnection Status Updates states in words, MW and counts | public |

**For a place outside Texas the wholesale columns are empty, and the answer says why.** The ERW's tables of monthly hub prices for the other grids carry the verdict `license needed` on this date, and a private run does not read a table that is not public. No price is borrowed from another place. A new place is one line in `erw.private.run.WHOLESALE` once a public table holds its price.

A run reads only a copy that `pull` placed (its first line says so). A file dropped into `public/` by hand is refused.

### The arithmetic

For each bill, with `E` its energy in MWh, `A` its amount in USD and `d` its days:

| Figure | Rule |
|---|---|
| The bill's own price | `A / E`, USD/MWh. Empty when `E` is zero |
| A monthly price over the bill's days | the mean over the `d` days, each day at the price of its own calendar month: the sum over the months of (days of the bill in the month times the month's price), over `d` |
| Retail price | that mean of the state's monthly retail price |
| The bill less retail | the bill's own price less the retail price, USD/MWh |
| The same energy at retail | retail price times `E`, USD; and `A` less it |
| Wholesale price | that mean of the hub's monthly price |
| Energy at the hub's price | wholesale price times `E`, USD; and its share of the bill, 100 times it over `A` |

In sum, over the bills that have the price in question for every one of their days: the energy, the amounts, the amount over the energy, the same energy at the public price (the sum of the bills' own products), and the difference. A bill without the price is in the first sum line (every bill) and in no other.

### What is left empty

- **A month the copy does not hold.** A bill with one such day has no price on that side: the cell is empty and the month is named in the row's last columns and in the answer. Nothing is estimated, carried over from the month before or taken from another sector or state.
- **A month the wholesale table holds in part.** A month counts only when `n_intervals` equals the number of 15-minute intervals of that calendar month on ERCOT's clock (`America/Chicago`): 96 a day, four fewer in the month daylight saving begins, four more in the month it ends. The month in progress, and a month with a missing interval, is named as held in part and not used.
- **A row of the copy without a number** is a month not held.

Two things about a copy are refused, not worked around: a row in a unit other than the one the run reads (`USD/MWh` for a price, `count` for the intervals), since nothing is converted; and a month the copy holds twice for the one entity and variable, since the run chooses no value.

### What the comparison is not

The answer states both in words, every time:

- The state's average price is the average over every customer of the sector in the state, on every utility and plan. A difference from it is a difference. It is not an overcharge and not a saving.
- The wholesale price is the hub's energy price alone. A bill also pays for delivery, capacity, programs and taxes. The share says how much of the bill the same energy at the hub's price would be; it is not what the energy cost the supplier.
- The mean over days gives each day of a month the month's one price. It does not weight by when in the month, or in the day, the reader used energy; a meter table would allow that, and this run does not do it.

The run states and compares. It gives no advice, and a test reads the answer for words of advice.

### The load run

`run_load` (`python -m erw.private load`) sets a contract for energy beside the market: a flat load's last twelve months at the hub's price, and the same months with a share of the energy at the contract's price. It is the contract arithmetic of the ERW's Datacenters page ([`datacenter_cost.md`](datacenter_cost.md), "The contract"; `site/lib/datacenter.ts`, `contractResult`). On the page the two terms are typed into a browser. Here they are the reader's typed terms, and the market is the wholesale table of the row above.

| The number | From | If it is not there |
|---|---|---|
| The load's size, MW | the term `contract_mw`, or typed for the run (`--mw`) | the page's starting value, 100 MW; the answer says so |
| The contract's price, USD/MWh | the term `contract_price`, or `--price` | the run is refused: no price is assumed |
| The share of the energy, percent | the term `contract_share`, or `--share` | refused: no share is assumed |

| Rule | Why |
|---|---|
| The twelve months are the last twelve the copy holds whole, by the count rule above. They must be twelve in a row: with one of them held in part the run is refused and names it. The span is never shortened, and no older month is taken in a missing one's place | a year with a month missing is not a year, and a reader should not have to find that out |
| The terms in force are, for each term, the newest value on or before the last day of the twelve months. One price and one share stand for all twelve months | the page's arithmetic takes one price; a contract whose price changed inside the span is not followed month by month, and the answer shows the date each term holds from |
| A flat load draws its size in every interval. Its energy in a month is its size times the month's hours (the intervals times 15 minutes); its cost at the hub is the month's mean price times that energy | exact for a flat load, since the table's mean is the plain mean of the month's intervals |
| The contracted share of the energy is bought at the contract's price and pays nothing to the market; the rest pays what the market cost. Each sum over the twelve months is also given per MWh, over the load's energy | the page's rule, in its own words |
| The answer also counts the months in which the contract's price was above the hub's monthly mean | it states and compares; it does not say which is preferable |
| The place is the state the terms file was typed with (`--state`). Texas only; another place is refused with the reason, and no price is borrowed | section 5, "Which tables a run reads" |
| Size from 0.1 to 10,000 MW (the page's limits), share from 0 to 100 percent, price not below zero | a number outside them is refused with where it came from |

What the answer says the figures are not: the wholesale energy at a hub and nothing else (no delivery, ancillary service or uplift charges, capacity charge, retailer's margin or taxes); a flat load's, not a load's with a shape of its own; the page's arithmetic, not a real contract with its shape, settlement point, collateral and term; a trading hub's price, not a load zone's; and twelve months that have passed, so that the difference between the two years is a difference and not a gain or a loss the reader would have had.

The run's folder holds `answer.txt`, `load_inputs.csv` (the three numbers with where each came from), `load_months.csv`, `load_figures.csv`, the reader's terms and the public rows used, `run.json`, `replicate.py` and `replicate.do`. Dollar figures here reach the millions, so this replication compares to one part in a million (and to 0.000001 for a figure below 1).

### The meter run

`run_meter` (`python -m erw.private meter`) sets the reader's own meter intervals beside the hub's price, interval by interval. The bills run and the load run read a month's mean; this run reads the intervals themselves, from `ercot_all_hub_prices_history`.

| Figure | Rule |
|---|---|
| The energy of a meter interval | as typed, in MWh |
| The price of a meter interval | the plain mean of the hub's 15-minute prices inside it: one for a meter of 15 minutes, two for 30, four for an hour. Only when the copy holds every one of them |
| Its cost at the hub | its energy times that price |
| The meter's own price | the costs summed, over the energy summed: the energy-weighted price, USD/MWh |
| The plain mean of the hub's price | the mean of the intervals' prices, each interval once |
| The same energy spread evenly | the plain mean times the energy, USD; and the cost at the hub less it |
| The meter's price less the plain mean | what the shape of the reader's use adds or takes away at the hub, USD/MWh |

| Rule | Why |
|---|---|
| A meter interval without every price inside it is not priced. It is counted, named by month in the answer, and left out of every sum but two: the count of intervals and the energy of all intervals | nothing is estimated, and a price is not carried from a neighbouring interval |
| The month of an interval is the month of its start on the grid's clock (`America/Chicago`) | the months of the monthly table are that clock's |
| Within a meter interval longer than 15 minutes, the energy is taken as even across the price intervals inside it | the meter says no more |
| Only the one hub's rows of the meter's span are read from the copy, in pieces | the table held 3,141,072 rows on 12 December 2026 (`warehouse/metadata/coverage.csv`); a reader pulls it from the meter's first day (`pull ercot_all_hub_prices_history --start 2026-01-01`), not whole |
| A copy in another unit and a price held twice for one interval are refused; a row without a number is an interval not held | as for the monthly copies: nothing is converted and nothing is chosen |
| The place is the state the meter was typed with (`--state`). Texas only (`erw.private.meter.INTERVAL`); another place is refused with the reason, and no price is borrowed | no other grid's interval prices are under a public license on this date |

What the answer says the figures are not: the wholesale energy at a hub and nothing else (no delivery, ancillary service or uplift charges, capacity charge, retailer's margin or taxes), so not what a retail plan charges and not a bill; a trading hub's price, not a load zone's and not the meter's own point on the grid; intervals that have passed. A difference between the two prices is a difference, not a gain or a loss the reader would have had.

The run's folder holds `answer.txt`, `meter_intervals.csv` (each interval with its start on the grid's clock, its energy, price and cost), `meter_months.csv`, `meter_figures.csv`, the reader's meter rows and the public rows used, `run.json`, `replicate.py` and `replicate.do`. The replication prices every interval again and compares each figure; it reads an interval's month from the run's own file and checks that the local start written there is the same moment as the UTC start.

**A copy from a file on the machine** (`pull TABLE --from-file PATH`, with `--start` and `--end` if wanted) keeps the rows starting in [start, end), the erw package's own rule, and says in its first line what was kept. A file over 64 MB is read and written in pieces of 200,000 rows and never held whole; a copy of more than 500,000 rows is checked against the standard on its first 200,000 rows, and its second line says so. Measured on the laptop that wrote this, on a file of 3,141,360 invented rows in the table's shape (a scale trial in a scratch folder, not the table): placed whole in 23.5 seconds with 206 MB held at the most, and the meter run on that copy in 6.7 seconds with 156 MB. Before the copy was made in pieces, a tenth of that file took 216 MB.

**Where the table can be read, on 14 December 2026.** `ercot_all_hub_prices_history` is public, but the live set does not hold it and no released Redivis version does: `pull` reads it on a machine that holds the warehouse's files, or from a copy of that file (`--from-file`). On the laptop that wrote this run the table could not be read, so the run has been made on a fixture written from the table's variables file (`warehouse/metadata/variables/ercot_all_hub_prices_history.yaml`) and not yet on the table itself.

**Made on the table itself** (chain 906, 14 December 2026), on the data machine, from its own copy of the table (`pull --from-file`, from 1 June 2026): the four commands exit 0 in about 10 seconds; the copy holds every row of the table from that day; each of the fixture meter's 72 hours is priced from four of the hub's 15-minute prices; the replication file reproduces every figure, and a reading of the table apart from the package gives them again. The meter was the fixture, so the answer says it is made up and no figure of it is written here.

### The large-load run

`run_large` (`python -m erw.private large`, chain 906) answers the second decision on the reader's own rows: a large load's contract, set on the load's own intervals beside the market, the grid's carbon at two rates, and what the public record holds of the wait to connect. It reads two private tables under one label, the load's intervals (kind `meter`) and its contract (kind `terms`), and the five public tables for Texas in "Which tables a run reads".

| Figure, for each interval | Rule |
|---|---|
| The hub's price | as in the meter run: the plain mean of the 15-minute prices inside the interval, only when every one is held |
| At the hub | the interval's energy times that price |
| The terms | for each of `contract_price` and `contract_share`, the newest value on or before the interval's start. A term that changes inside the span is followed interval by interval |
| On the contract | the share `s` of the interval's energy at the contract's price, and the rest, `1 - s`, at the hub's price in the same interval: the Datacenters page's contract arithmetic ([`datacenter_cost.md`](datacenter_cost.md), "The contract"), taken interval by interval |
| On a fixed block (since session 22114) | when the terms hold `contract_mw`, the newest value on or before the interval's start: the block's energy, `contract_mw` for the interval's length, at the contract's price, and the load's energy above the block bought, or below it sold, at the hub's price in the same interval. It is the same as the load bought at the hub plus the block times the contract's price less the hub's: a fixed volume settled against the hub |
| CO2 at the average rate | the energy times the grid's average rate of the hour the interval starts in, in tonnes |
| CO2 at the marginal rate | the energy times AVERT's rate for the interval's month and local standard hour (UTC-6): the mean of 2023's hours of that month and hour, the profile the ERW's other uses of the table read ([`avert_marginal.md`](avert_marginal.md), section 3) |

| Sum | Over |
|---|---|
| The energy at the hub and on the contract, and their difference, each also per MWh; the hub's plain mean; the count of intervals in which the contract's price was above the hub's | the compared intervals: those with every hub price inside them and both terms in force at their start |
| On the block, its difference from the hub, each also per MWh of the load; the block's energy; the energy bought above it and sold below it; the count of intervals in which the load was below the block | the intervals with every hub price inside them and `contract_mw` and the contract's price in force at their start |
| The tonnes at each rate, the load's energy-weighted rate and the plain mean of each, and the marginal tonnes less the average | the intervals with both rates |
| The count of intervals, their energy and the highest interval's power | every interval |

| Rule | Why |
|---|---|
| An interval without a price or without the terms is counted, named by month and left out of the money sums; one without the hour's average rate is left out of the carbon sums. Nothing is estimated | as in the meter run |
| The marginal profile is used only whole, 288 of 288 months and hours; with fewer the run is refused | a month and hour without a rate would leave some intervals with none |
| `contract_mw` is read only as the block. Terms without it leave the block's figures empty, and the answer says so; the share's arithmetic needs no size | the load's own intervals give its energy (session 22114: until then `contract_mw` was not read) |
| The meter and the terms are typed for one place. Terms typed for another are refused | one grid a run |
| The waits are public rows as written, never combined with the reader's figures: of Berkeley Lab's durations for ERCOT, every figure of the newest year that holds a median (the median and quartile months from request to operation, the count of projects, and the same over five years); of ERCOT's status reports, every figure of the newest report | no public table holds a large load's measured wait in Texas: ERCOT's reports name no request ([`datacenter_cost.md`](datacenter_cost.md), "How long a large load waits"). The durations are of projects that asked to connect to supply the grid, not of loads, and the report's figures are the whole system's totals. The answer says both |
| Texas only (`erw.private.large.PLACES`); another place is refused with the reason | no other grid has the five tables under a public license on this date |

What the answer says the figures are not: the wholesale energy at a hub and nothing else; the page's arithmetic taken interval by interval, not a real contract (no shape, settlement point, collateral or term); the block, a fixed volume with no shape by hour, no delivery point and no cap on the energy sold back; a trading hub's price, not a load zone's; at the average rate, the grid's mix in the hour, not the energy the load bought; at the marginal rate, 2023's fossil fleet, a short-run rate by month and hour of the day, which can run in the opposite direction to the average; the waits, the grid's and not the load's; and intervals that have passed.

The run's folder holds `answer.txt`, `large_intervals.csv`, `large_months.csv`, `large_figures.csv`, `large_waits.csv`, the reader's meter and terms rows and the public rows used, `run.json`, `replicate.py` and `replicate.do`. The replication makes every interval's figures again (the hub's price, the terms in force, the block, both rates), sums again, chooses the waits' rows again, and compares each with the run's.

**Made on the five tables themselves** (chain 906, 14 December 2026), on the data machine's own copies, with a made-up load and contract: every command exits 0, the replication reproduces every figure, and both rates of every interval match the ERW's own AVERT profile builder and the hourly table read apart from the package. The answer says it is made up, so no figure of it is written here.

## 6. The seal

Each run happens inside `erw.private.sealed(workspace)`. While it is open, six things raise `PrivateRunLeak` before they happen, and the run stops. `PrivateRunLeak` is not an `Exception` (it is a `BaseException`, as an interrupt from the keyboard is): a library that catches every `Exception` around its own work and carries on cannot hide a stop from the run. A logging handler that writes to a socket does exactly that, and on 14 December 2026 one was seen to: nothing was sent, and the call came back as if nothing had been tried. Code that means to catch a stop names it.

| Stopped | How it is seen |
|---|---|
| Reaching the network: a socket made at all, or one made earlier connecting, binding or sending to an address, a host name looked up, a request of `urllib`, `http.client`, `ftplib`, `smtplib` and their like, a browser opened; on Windows, a path that names another machine (`\\host\share`, `//host/share`, `\\?\UNC\...`), opened or listed even only to read it, since that reaches the machine and sends it the name | the interpreter's audit events for each; a path is read from its text alone, before it is resolved, since resolving one reaches it too (found on 14 December 2026: a read and a listing of `\\127.0.0.1\...` went through a seal to the machine's own file sharing) |
| Starting another program: `subprocess`, `os.system`, `os.exec`, `os.spawn`, `os.posix_spawn`, `os.startfile`, a fork, a process of `multiprocessing` by any of its methods (on Linux and macOS its spawn and forkserver methods and its resource tracker start one through `_posixsubprocess.fork_exec`, past `subprocess`); on Python 3.14, another Python process of the machine asked to run a script (`sys.remote_exec`) | the same; `_posixsubprocess.fork_exec` raises an event since Python 3.14 only, and on 3.12 and 3.13 it is in the next row but one |
| A write outside the workspace: a file opened for writing, a folder made, a file renamed, removed, copied or moved to a path whose real location (links and Windows junctions followed) is not under the workspace; on Linux and macOS, a name given with a folder held open by a number (`dir_fd`) is judged in that folder, and a bare name given to `os.open` for writing is refused, since its event does not say which folder it is relative to; a file's mode, owner, times, size or attributes changed through a number that holds it open (a file open only to read can be changed this way) is judged by where the file is, and refused where the system cannot say (Windows); a write to the Windows registry, to the system log or through a device's control call (`fcntl.ioctl`) | the `open` event with its mode, the events of `os` and `shutil` that change the disk, `_winapi.CopyFile2` (how `shutil.copy2` and `Path.copy` copy a file on Windows since Python 3.12, past `shutil.copyfile` and past `open`), and those of `winreg` and `syslog` |
| A database opened (`sqlite3`), wherever its file is | the `sqlite3` events. A database writes where its own statements say (`ATTACH DATABASE`, `VACUUM INTO`), which the hook cannot read; a run opens none |
| A call that raises no audit event for the hook to read (`erw.private.seal.PAST_THE_HOOK`): on Windows, the calls of the `_overlapped` module that connect a pipe by its name or a socket by its handle, and every operation of that module's `Overlapped` object but a read (so an asyncio loop still wakes itself, and connects, sends, writes and accepts nothing); `dbm.open` and its C modules; `os.mkfifo`, `os.mknod`; `readline`'s history files where the process has loaded it; `_posixsubprocess.fork_exec` (Linux and macOS, Python 3.12 and 3.13); `_posixshmem.shm_open` and `shm_unlink` (Linux and macOS: a block of shared memory made or removed by its name, as `multiprocessing.shared_memory` does; on Linux the block is a file under `/dev/shm` that outlives the run) | while a seal is open each of these names is replaced, in its module, by a refusal, and put back when the seal closes, also when the run fails. The list is what was found and is not claimed complete |
| A call into a library through `ctypes`: a library loaded, a function looked up, a function called, one found before the seal included; `ctypes` loaded for the first time | the `ctypes` events and the `import` event. What such a call does the hook cannot read, so inside a seal none is made; a run makes none. On Python 3.12 and 3.13 a call of a `ctypes` function raises no event (Python 3.14 raises one on every call; CPython's `Modules/_ctypes/callproc.c`), which the gate's first run on Linux, on 3.12, found on 14 December 2026: there, while a seal is open, every class of `ctypes` function is given a call that refuses, and `ctypes`' own base names a class whose call refuses, so that a class made inside the seal refuses too; all is put back when the seal closes |

How: one Python audit hook (`sys.addaudithook`), added the first time a seal is opened and idle whenever none is. While a seal is open Python also writes no bytecode files, since those land beside the modules, outside the workspace. Reading is not limited: a run reads its own code and the standard library from where they are installed.

**What the seal is not.** It is not a sandbox, and this note does not claim one:

- It sees what Python code does through the interpreter: this package, pandas' reading and writing of files, the standard library, `ctypes`. Code written to get around it (a C extension calling the operating system itself; on Python 3.12 and 3.13, a class of `ctypes` function written inside a seal on a reference to `ctypes`' base taken before it and applied to an address taken before it) is not seen.
- A connection opened before the seal and kept open could still carry bytes, and a file opened for writing before it could still be written: the hook sees a socket made or connected and a file opened, not each later send or write. (A socket made before the seal and not yet connected reaches nothing inside it: connecting, binding and sending to an address are each stopped.) The runs hold no connection and import no module that does (section 7's source test), and `pull` runs in its own call.
- Memory shared by name with another program of the same machine (on Windows a named memory map, a shared memory block, a named event or mutex) and an anonymous pipe are not stopped. None makes a file and none reaches the network; another program on the machine that knew the name could read such memory while the run is open. A run makes none. On Linux and macOS a shared memory block is made by name through `_posixshmem`, and that is refused (the table above): on Linux it is a file under `/dev/shm` that stays after the run.
- On Windows, a stat of a path that names another machine (`os.stat`, `os.path.exists`) raises no event, so it is not seen, and it reaches that machine. A folder of another machine already mounted (a mapped drive, a network mount on Linux or macOS) is a folder of this machine to every call, and is read as one. A run does neither: it reads its workspace and the public tables it was given.
- It guards one process. Another program on the machine (a backup, a sync client, an indexer) reads the disk as it always does: hence the workspace's place rules.

The wall the code cannot touch is the machine's own: **switch the network off, then run.** After the public tables are pulled, a run needs no connection, and with none the answer is the same file for file. [`docs/private_data.md`](../private_data.md) gives the steps.

## 7. The proof, as tests

`package/tests/` (pytest; every file read is a fixture, and no test reaches another machine: the one file that opens connections, the network sweep, opens them to a listener it starts itself on the same machine's own address, 127.0.0.1):

| Test file | What fails it |
|---|---|
| `test_private_seal.py`, the seal | inside a seal, any of: a connection, a name lookup, a request, a datagram, a second program, a file or folder written, copied, moved, renamed or removed outside the workspace, by a plain path, a path with `..`, a link or a Windows junction; a key written to the registry; a `ctypes` function called, looked up or loaded, and on Python 3.12 and 3.13 too, where a call raises no event (one test takes the way those take on any Python, and checks that everything is put back after), and `ctypes` loaded for the first time; a process started by each method of `multiprocessing`; on Python 3.14, another Python asked to run a script; a name given with a folder held open, or a file changed through a number that holds it open to read (those events given to the hook by hand, so that every system runs the test); a socket made; a new connection through an asyncio loop that existed before the seal (found on 14 December 2026: on Windows it went through, and a listener on the same machine got the bytes, until the making of a socket was stopped); a pipe or a socket reached through Windows' overlapped calls; a database opened, in the workspace or out of it; a call of a module made up for the test and put on the list of calls with no audit event, which must be refused while a seal is open and be itself again after. The same calls are then made with the seal closed and go through, so each try is real |
| `test_private_seal_sweep.py` | any of some 130 ways a Python process writes, changes or removes something on disk or starts another program (the built-in `open` in each writing mode, `os`, `pathlib`, `shutil`, `tempfile`, the archive and compression modules, `logging`, pandas' and numpy's writers, a relative path after a change of folder, a path with `..`; since 14 December 2026, after the gate's first run on Linux, C called through `ctypes` in four ways, a process by each method of `multiprocessing`, `os.posix_spawn`, a fork and `os.spawnv`, and on Linux and macOS a name given with a folder held open and a file changed through a number that holds it open to read) goes through a seal, or changes a byte, a time or a mode outside the workspace; and, for each way that is safe to carry out, the same call with no seal changes nothing outside, which would make the try an empty one. The sweep was written on 14 December 2026 after `shutil.copy2` and `Path.copy` copied a file out of a sealed workspace on Windows: the seal's own tests had tried `shutil.copy`, which goes another way |
| `test_private_seal_network.py` | any of some forty-five ways a Python process reaches another machine (a socket new or made before the seal, a socket by a name on disk or a pair of sockets, `urllib`, `http.client`, `ftplib`, `smtplib`, `poplib`, `imaplib`, `xmlrpc`, a certificate fetched, the logging handlers that write to a socket, to a web address or by mail, pandas reading an address, asyncio on a loop made before the seal or a new one, a datagram, a name looked up, a socket bound to listen, a browser opened) returns inside a seal, or is heard by a listener on the same machine; a stop is swallowed by the library that made the call, so that the lines after it run; and, for each way that is safe to carry out, the same call with no seal is not heard by the listener, which would make the try an empty one. On Windows also: a path that names another machine (`\\127.0.0.1\...`, this machine's own file sharing) opened, listed or resolved inside a seal. Written on 14 December 2026 after the logging handler above, and after a name looked up through an asyncio loop inside a seal was stopped while the loop waited for ever on Windows |
| `test_private_seal.py`, a run that leaks | a run whose arithmetic is replaced by one that connects, requests, writes outside or starts a program does not raise, or leaves a file outside, or leaves a run folder behind |
| `test_private_seal.py`, the test's own watch | with `socket.socket` and its neighbours replaced by functions that fail the test, and a second audit hook that shares no code with the seal writing down every file opened for writing: the whole path (typing four files, placing two public tables, both runs, both replication files, and the same again through the command line) opens a socket or writes one file outside the workspace |
| `test_private_seal.py`, `pull` | `pull` opens any file under `private/`; takes an argument a private row could ride in on; copies a table whose verdict is not `public`; runs inside a seal; places a private table as a public one |
| `test_private_seal.py`, the source | any module of `erw.private` imports something outside the standard library and pandas, other than `public.py` importing `erw` for its readers; or names `urllib`, `requests`, `http.client`, a socket call or `subprocess` outside the seal's own list of events |
| `test_private_intake.py` | a workspace is made inside a repository or a synced folder; a typed row lacks `source`, `retrieved_at` or the license; the reader's file name, folder, an export's account lines or a refused column's values appear in any file of the workspace or in the log; a misfit is typed instead of refused; in a clone, a typed table fails the warehouse's validator |
| `test_private_load.py` | a figure of the load run differs from the calculation by hand written in the test, or from the page's own two lines of arithmetic; a month held in part is used, or a span with a month missing is shortened; a term dated after the twelve months is used; a missing price or share is assumed; a place without a public wholesale table gets a figure; a run made to leak does not fail; its replication does not reproduce every figure |
| `test_private_madeup.py` | a run on the example files does not open its answer by saying they are made up, or does not write it in `run.json`; a file that says nothing of itself gets the line; the word in a row of a file is read as the file speaking of itself; the file's own first line is copied into the typed table |
| `test_private_pull.py` | a start or an end given with a file is passed over, or keeps other rows than those starting in [start, end); a file copied in pieces differs in a row from the same file copied whole, or the meter run's figures differ on it; a refused file leaves a part behind or takes away a copy already placed; a copy checked in part does not say so; the step opens a socket or writes outside the workspace |
| `test_private_meter.py` | a figure of the meter run differs from the calculation by hand written in the test; an interval without every price inside it is priced or filled; a month is not the grid's clock's; a copy in another unit, a price held twice, a copy without the meter's days, a place without a public interval table or a meter typed without a state is not refused; a row of another hub or of the day-ahead market is read; the run leaks; the replication file does not reproduce every figure, or still passes after a figure is changed |
| `test_private_large.py` | a figure of the large-load run differs from the calculation by hand written in the test (the energy at the hub and on the contract, the tonnes at both rates); an interval takes other terms than those in force at its start; an interval without a price, without the terms or without the hour's average rate enters a sum it is left out of; an interval's marginal rate is not the profile's for its month and local standard hour; a profile held in part is used; the waits' rows are not the newest as written, or the answer does not say they are not a load's; a missing copy, a meter without a state, terms of another place, a missing or out-of-range term, another place or an unknown hub is not refused; a run made to leak does not stop; the replication still passes after a figure is changed by hand |
| `test_private_run.py` | a figure differs from the calculation by hand written in the test; a month not held, or held in part, is filled; a place without a public wholesale table gets a wholesale figure; the answer holds a word of advice; a replication file does not reproduce every figure, or still passes after a figure is changed by hand; a document quotes a figure of a fixture's answer |

The limits of the proof are the seal's (section 6): the tests show what this code does, on Python's own account of it. They do not show what other software on the machine does.

## 8. The answer and its files

**An answer made from made-up files says so before anything else.** When a typed table's header holds the fixed line above, or a public copy's own header says `FIXTURE` or `MADE UP`, the answer's third line names the table, the lines end "So this answer is a demonstration of the form, not a finding.", and `run.json` holds `"made_up": true`. The example files of `package/tests/fixtures/private` all say so, so a trial on them cannot be read as a result. A file that says nothing of itself gets no such line; the package cannot know a made-up file that does not say what it is.

A run writes one folder and nothing else. The bills run's:

| File | What it is |
|---|---|
| `answer.txt` | the answer in words: what was set beside what, every figure, what is missing and why, what the comparison is not, each table with its license, version line and citation |
| `bills_vs_prices.csv` | one row a bill, every figure, to six decimals (the load run's files are in section 5) |
| `inputs_private.csv`, `inputs_public.csv` | the rows the run used: the reader's, and the public rows with table, license and, for a count, the intervals the month should hold |
| `run.json` | what was asked, the tables read and their version lines |
| `replicate.py` | recomputes every figure from the CSV files beside it and compares, within 0.000001. Standard library only; it opens no connection and writes nothing. Exit `0` every figure agrees, `1` one does not, `2` a file is missing |
| `replicate.do` | the same in Stata. **Not run**: Stata is not on the machine that wrote it, and the file says so in its first lines |

The folder can be copied elsewhere and reproduced alone: the replication reads only the files beside it. It holds the reader's figures and is as private as the bills.

## 9. What it does not do

- It reads CSV files. A bill on paper or in a PDF is typed by the reader into four columns.
- The Green Button reader was written without a real export at hand and is tested against a fixture made for the tests. It has not yet read a real utility's export; one that differs is refused in words, and nothing is typed from it.
- One wholesale place (section 5). No capacity, delivery or tax component is set beside a bill: the ERW holds none of them by place under a public license.
- A bill with energy sent back to the grid, a bill split into several rates, gas, and a meter in a unit other than kWh or kW are not read.
- The load run is a flat load's, and the meter run prices the energy a meter recorded. A load that turns off or moves its energy in answer to the price, as the Datacenters page also models, is not built here: the large-load run prices the shape the load's own intervals hold, and models no other.
- The meter run and the large-load run have been made on the real public tables with made-up meters and contracts only (section 5): no real meter's intervals and no real contract have been read.
- The warehouse's validator, uploader and loader do not yet know the license `private`. A typed table should never reach them, and the workspace's place rules are what keeps it away. One lock beside those rules is built: the gate's test `tests/test_session24003_private.py` searches every tracked `.csv`, `.tsv`, `.txt` and `.json` file for the lines the package writes at the top of a typed table and of an answer, for a run's manifest, and for rows whose `x_license` is `private`; a branch that holds one does not land. It reads tracked data files, not a note or a message someone pasted a figure into, and it stops a landing, not a push. A refusal by the validator, the uploader and the loader themselves is not built.
