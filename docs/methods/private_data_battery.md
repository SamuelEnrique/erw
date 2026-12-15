# The private battery run: what a battery saves a customer, on the reader's own terms and meter (`erw.private.run_battery`)

Energy Research Warehouse (ERW). Written by session 24004 (chain 915, 14 December 2026). This is one of the private data path's runs, and since chain 906 two: sections 1 to 5, what a battery saves a customer; section 6, an owner's statements beside the public prices and both carbon rates. The path itself (the workspace, the typing of a reader's files, the seal that keeps a run on the machine, the tests that hold it) is in [`private_data.md`](private_data.md), and every rule there holds here. This note says only what this run adds: where each of the tool's nine numbers comes from, and what is refused.

**No private figure is in this note.** The tests read fixtures (`package/tests/fixtures/private/`): invented, named as fixtures. No figure of a fixture's answer is quoted here.

## 1. What the run is

The ERW's tool "What a battery saves a customer" ([`battery_customer.md`](battery_customer.md)) asks a visitor for nine numbers and does arithmetic on them in the browser. This run does the same arithmetic on the reader's own machine, with the reader's typed tables in place of the fields a visitor types and, where the reader's terms say, in place of the tool's three starting values.

The arithmetic is the tool's and is not restated here: [`battery_customer.md`](battery_customer.md), section 3. `erw.private.run.saving` is a port of it. In a clone, `package/tests/test_private_run.py` runs every case of `replication/battery_customer/cases.json` that has nine numbers through both and compares every figure, and holds the nine fields' limits equal to the tool's.

**The run reads no ERW table**, as the tool reads none. It reads two private tables: `private_<label>_terms` and `private_<label>_meter`.

## 2. Where each of the nine numbers comes from

| The tool's field | In the private run | If it is not there |
|---|---|---|
| `peakKw`, the site's peak | the meter table's highest interval, in kW: for an `energy_use` table, the interval's kWh over the interval's length in hours; for a `load` table, the interval's kW | the run is refused: there is no meter table |
| `demandCharge` | the term `demand_charge`, USD per kW a month | refused. A plan with no demand charge writes `0`; nothing is assumed |
| `peakRate`, `offPeakRate` | the terms `energy_rate_peak` and `energy_rate_offpeak`; or, for a plan with one rate, `energy_rate` for both | refused |
| `batteryKw`, `batteryKwh` | typed for the run (`--battery-kw`, `--battery-kwh`); else the terms `battery_power` and `battery_energy` | refused: no size is assumed |
| `peakHours` | the term `peak_end_hour` less the term `peak_start_hour` | the tool's starting value, 4 hours |
| `days`, the days a month the peak rate applies | the term `peak_days_per_month` | the tool's starting value, 21 |
| `roundTrip` | typed for the run (`--round-trip`); else the term `round_trip` | the tool's starting value, 86 percent |

Rules:

- **The terms in force.** A terms file may hold a term from several dates. The run takes, for each term, the newest value that holds on or before the day of the meter table's last interval. A value from a later date is not used.
- **Every number says where it came from.** The answer lists the nine with their origin in words: the reader's terms with the term and its date, the reader's meter with the interval, typed for this run, or the tool's starting value. `battery_inputs.csv` holds the same.
- **The tool's limits hold.** A number outside what the tool takes (its note, section 2) is refused with the number and its origin. A rate above USD 1 per kWh is most often a rate written in cents, and the refusal says so.
- **A starting value is the tool's, not the reader's.** The three that can fall back are the three the tool itself starts filled; their sources are in the tool's note. The answer marks each one used.

## 3. What the peak is, and is not

The site's peak is the highest interval the meter table holds. Three things follow, and the answer states the first:

- A table that covers part of a year may miss the year's peak.
- A utility bills demand on the interval its tariff names. A meter table with longer intervals gives the mean over each, which is at or below the highest demand inside it.
- The peak is taken over every hour of the table, not over the plan's peak hours alone, and over the whole table, not month by month. What a second demand charge and a plan with seasons do to the tool's figures is in the tool's note, section 6; the run reads the terms in force on one day and models neither.

## 4. The answer and its files

One folder under `runs/`, written inside the seal:

| File | What it is |
|---|---|
| `answer.txt` | the nine numbers with their origins, the tool's figures in words, what the figures are not, the sources |
| `battery_inputs.csv` | the nine numbers: field, value, unit, origin |
| `battery_figures.csv` | each figure of the arithmetic, to six decimals |
| `inputs_private_terms.csv`, `inputs_private_meter.csv` | the reader's rows the run read |
| `run.json` | what was asked |
| `replicate.py` | recomputes every figure from `battery_inputs.csv` and compares. Standard library only, no connection, nothing written |
| `replicate.do` | the same in Stata. **Not run**: Stata is not on the machine that wrote it |

## 5. What the figures are not

As the tool's note says of the page (its section 10), and as the answer repeats: the figures are the saving on the bill alone, modeled on nine numbers. The price of the battery, its upkeep and wear, taxes, fixed charges, solar and any program payment are not in them. They give no payback and no return, and the run gives no advice.

The run compares nothing with the public record: the tool reads no table. The path's other runs do ([`private_data.md`](private_data.md), section 5), and so does the second run below.

## 6. The second run: an owner's statements beside the public prices and both carbon rates (`erw.private.run_revenue`)

Written by session 22113 (chain 906, 15 December 2026). The third of the decisions the ERW answers in dollars and tons ("which site, which battery or which contract"), on the reader's own rows. Every rule of [`private_data.md`](private_data.md) holds here: the workspace, the typing, `pull`, the seal and the answer's files.

### The kind it reads: `statements`

One row an interval of a battery's statements, the columns `start`, `discharged_mwh`, `charged_mwh` and `energy_usd`, and any of `as_usd` (the interval's ancillary service amount) and the megawatts held in each service, `regup_mw`, `regdn_mw`, `rrs_mw`, `ecrs_mw` and `nonspin_mw`.

| Rule | Why |
|---|---|
| One interval becomes up to nine rows, one a line: `discharged` and `charged` in MWh, `energy_amount` and `as_amount` in USD, `held_regup` (and the other services) in MW | a statement's lines are separate quantities; one row each keeps the standard's shape |
| `ts_utc`, the zone, the hour that happens twice, the grid of 15, 30 or 60 minutes and a missing interval: as the `meter` kind's rules ([`private_data.md`](private_data.md), section 3), read by the same code | one rule for an interval's time, whatever the file |
| Energy and megawatts held are zero or more; charging is written in `charged_mwh`, never as a negative discharge. An amount may be negative (paid by the owner) | a sign typed two ways would be read one way |
| An empty cell of an optional column is a line the statement does not give for that interval: no row is written. A service with no row in an interval is read by the run as 0 MW held; an interval with no `as_amount` row is not compared | an empty cell is not a zero amount |

### The tables it reads

Each public by `erw.license` on 15 December 2026, and each for Texas; the two carbon rates' tables are those of [`private_data.md`](private_data.md), section 5, "Which tables a run reads".

| Side | Table | The row read | License verdict |
|---|---|---|---|
| Settlement point prices by interval, Texas only | `ercot_rtm_node_prices` | `ercot:<settlement point>`, `spp_rtm`: ERCOT's real-time settlement point price at a storage resource's settlement point, a hub or a load zone, for one 15-minute interval, USD/MWh. ERCOT lists seven days of it; the ERW keeps what it read from 28 September 2026 | public |
| Ancillary service prices, Texas only | `ercot_as_prices` | `ercot:REGUP`, `REGDN`, `RRS`, `ECRS`, `NSPIN`, `mcpc_dam`: the day-ahead market clearing price for capacity of each service, USD per MW for one hour | public |

### The run

`run_revenue` (`python -m erw.private revenue`, chain 906) answers the third decision on the reader's own rows: what a battery's owner was paid, set beside what the public record holds for the same intervals at the same place. It reads one private table, the owner's statement lines (kind `statements`, typed with `--state TX`), and the battery's settlement point as ERCOT writes it (`--node`). It reads its prices and the hub's from `ercot_rtm_node_prices`, the services' prices from `ercot_as_prices` (only when the statements hold a service), and the two carbon rates as the large-load run does.

| Figure, for each interval | Rule |
|---|---|
| The point's price and the hub's | as in the meter run: the plain mean of the 15-minute prices inside the interval, only when every one is held. The interval is priced when both are |
| At the point, at the hub | the net energy (discharged less charged) times each price |
| The statements less the point | the statement's energy amount less the net energy at the point's price: what the real-time price at the point does not explain (the day-ahead settlement, charges and adjustments the statements' lines do not separate). The run states it and does not split it |
| Each service | the megawatts held, times the clearing price of the hour the interval starts in, times the interval's length in hours. The interval's ancillary figure is held only when every service it held (more than 0 MW) has that price; an interval that held none has 0 at the prices |
| The statements less the prices | the statement's ancillary amount less the held megawatts at the clearing prices, where the statement gives an amount |
| CO2 avoided at the average rate | the net energy times the grid's average rate of the hour the interval starts in, in tonnes: positive is avoided, negative added, the battery tab's sign ([`battery_carbon.md`](battery_carbon.md), section 1) |
| CO2 avoided at the marginal rate | the net energy times AVERT's rate for the interval's month and local standard hour, as in the large-load run |

| Sum | Over |
|---|---|
| The statements' energy amount, the net energy at the point and at the hub, their differences; the point's price weighted by the energy discharged and by the energy charged, and their difference; the plain means of the point and the hub | the priced intervals |
| The megawatt-hours held and their value at the clearing prices, by service and together | the intervals with the price of every service they held |
| The statements' ancillary amount beside the same intervals at the prices | those of them whose statement gives an amount |
| The energy discharged and charged, the CO2 of each at both rates, the CO2 avoided, and the rate weighted by discharge and by charge | the local days kept |
| The count of intervals, the energy each way, discharged over charged (over the span, not an efficiency test), the highest interval each way, and the statements' amounts | every interval |

| Rule | Why |
|---|---|
| An interval without every price of the point and the hub inside it is counted, named by month and left out of the energy sums; one without the price of a service it held is left out of the ancillary sums. Nothing is estimated | as in the meter run |
| A local day (the grid's clock) is in the CO2 sums only when every interval of it that moved energy has the hour's average rate. The days left out are named, in the answer and in `revenue_days_left_out.csv`. An idle interval needs no rate | the battery tab's rule ([`battery_carbon.md`](battery_carbon.md), section 2): no day counts a charge without its discharge |
| The marginal profile is used only whole, 288 of 288 months and hours | as in the large-load run |
| The node is a settlement point's name in capital letters, digits and underscores; the hub is one of ERCOT's hubs, and not the node | a name the table does not hold is refused, with the pull to make, before any figure is written |
| Texas only (`erw.private.revenue.NODES`); another place is refused with the reason | no other grid has its settlement points' interval prices and its services' prices under a public license on this date |

What the answer says the figures are not: real-time prices of energy, while a battery is also settled in the day-ahead market and its statements carry charges, uplift and adjustments that no public price gives (the difference holds all of them together); the held megawatts at the day-ahead clearing price, while since 5 December 2025 ERCOT also prices the services in real time and the table does not hold those prices (a service's deployment energy is in the energy lines); at the average rate, the grid's mix in the hour, not the energy the battery took; at the marginal rate, 2023's fossil fleet by month and hour of the day; and intervals that have passed.

The run's folder holds `answer.txt`, `revenue_intervals.csv`, `revenue_months.csv`, `revenue_figures.csv`, `revenue_days_left_out.csv`, the reader's statement rows and the public rows used, `run.json`, `replicate.py` and `replicate.do`. The replication makes every interval's figures again (both prices, each service's price, both rates), chooses the days kept again, sums again by month and over all, and compares each with the run's.

**Made on the four tables themselves** (chain 906, 15 December 2026), on the data machine's own copies, at a storage resource's real settlement point, with a made-up battery's statements for three days of October 2026: every command exits 0, the replication reproduces every figure, and the prices, the clearing price and both rates of every interval match the tables read apart from the package and the ERW's own AVERT profile builder. The answer says it is made up, so no figure of it is written here.

### The test that holds it

| Test file | What fails it |
|---|---|
| `test_private_revenue.py` | a figure of the battery revenue run differs from the calculation by hand written in the test (the energy at the point and the hub, the services at their prices, the tonnes at both rates); an interval without every price, or without the price of a service it held, enters a sum it is left out of; a day with a charge or discharge in an hour without the average rate is kept, or an idle interval needs a rate; the statements kind types a negative energy, a column it does not name, a number with a sign, an interval twice or a file with no zone; a missing copy, statements without a state, another place, a node not written as ERCOT writes it, an unknown hub, the hub as the node or a node the copy does not hold is not refused; a run made to leak does not stop; the replication still passes after a figure, an interval's CO2 or ancillary figure, or a day left out is changed by hand |

### What it does not do

- The battery revenue run has been made on the real public tables with made-up statements only: no real battery's statement has been read, and the statements kind's columns are the run's own, not a settlement statement's layout, which the reader types into them.
- The battery revenue run reads ERCOT's settlement points from 28 September 2026 on, since ERCOT lists seven days of the prices and the ERW keeps what it read; statements of an earlier day are counted and left out of the energy sums. The services' prices are the day-ahead clearing prices only, and on 15 December 2026 the ERW's table of them runs to 30 October 2026: a later interval that held a service is counted and left out of the ancillary sums.
