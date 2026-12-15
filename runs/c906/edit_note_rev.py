"""Chain 906, session 22113: the method note's words for the battery revenue run (docs/methods/private_data.md)."""
from pathlib import Path

p = Path("docs/methods/private_data.md")
s = p.read_text(encoding="utf-8")


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


rep("This note covers the workspace, the typing, the public side, the bills run, the load run, the meter run and the "
    "seal.",
    "This note covers the workspace, the typing, the public side, the bills run, the load run, the meter run, the "
    "large-load run, the battery revenue run and the seal.")
rep("([`docs/datastandard.md`](../datastandard.md)). Four kinds.",
    "([`docs/datastandard.md`](../datastandard.md)). Five kinds.")
rep("**`standard`**: a file already in one of the three shapes",
    """**`statements`** (chain 906): one row an interval of a battery's statements, the columns `start`, `discharged_mwh`, `charged_mwh` and `energy_usd`, and any of `as_usd` (the interval's ancillary service amount) and the megawatts held in each service, `regup_mw`, `regdn_mw`, `rrs_mw`, `ecrs_mw` and `nonspin_mw`.

| Rule | Why |
|---|---|
| One interval becomes up to nine rows, one a line: `discharged` and `charged` in MWh, `energy_amount` and `as_amount` in USD, `held_regup` (and the other services) in MW | a statement's lines are separate quantities; one row each keeps the standard's shape |
| `ts_utc`, the zone, the hour that happens twice, the grid of 15, 30 or 60 minutes and a missing interval: as the `meter` kind's rules above, read by the same code | one rule for an interval's time, whatever the file |
| Energy and megawatts held are zero or more; charging is written in `charged_mwh`, never as a negative discharge. An amount may be negative (paid by the owner) | a sign typed two ways would be read one way |
| An empty cell of an optional column is a line the statement does not give for that interval: no row is written. A service with no row in an interval is read by the run as 0 MW held; an interval with no `as_amount` row is not compared | an empty cell is not a zero amount |

**`standard`**: a file already in one of the three shapes""")
rep("On 14 December 2026 the runs read seven: the bills run the first two, the load run the second, the meter run the "
    "third, and the large-load run (chain 906) the third and the four below it.",
    "On 14 December 2026 the runs read seven: the bills run the first two, the load run the second, the meter run the "
    "third, and the large-load run (chain 906) the third and the four below it. On 15 December 2026 the battery "
    "revenue run (chain 906) reads the last two and the two carbon rates' tables.")
rep("| Large load status, Texas only | `ercot_large_load_status` ([note](ercot_large_load_status.md)) | `ercot:large_load`: the figures each of ERCOT's Large Load Interconnection Status Updates states in words, MW and counts | public |\n",
    "| Large load status, Texas only | `ercot_large_load_status` ([note](ercot_large_load_status.md)) | `ercot:large_load`: the figures each of ERCOT's Large Load Interconnection Status Updates states in words, MW and counts | public |\n"
    "| Settlement point prices by interval, Texas only | `ercot_rtm_node_prices` | `ercot:<settlement point>`, `spp_rtm`: ERCOT's real-time settlement point price at a storage resource's settlement point, a hub or a load zone, for one 15-minute interval, USD/MWh. ERCOT lists seven days of it; the ERW keeps what it read from 28 September 2026 | public |\n"
    "| Ancillary service prices, Texas only | `ercot_as_prices` | `ercot:REGUP`, `REGDN`, `RRS`, `ECRS`, `NSPIN`, `mcpc_dam`: the day-ahead market clearing price for capacity of each service, USD per MW for one hour | public |\n")
rep("""## 6. The seal
""", """### The battery revenue run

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

## 6. The seal
""")
rep("| `test_private_run.py` | a figure differs from the calculation by hand written in the test;",
    "| `test_private_revenue.py` | a figure of the battery revenue run differs from the calculation by hand written in the test (the energy at the point and the hub, the services at their prices, the tonnes at both rates); an interval without every price, or without the price of a service it held, enters a sum it is left out of; a day with a charge or discharge in an hour without the average rate is kept, or an idle interval needs a rate; the statements kind types a negative energy, a column it does not name, a number with a sign, an interval twice or a file with no zone; a missing copy, statements without a state, another place, a node not written as ERCOT writes it, an unknown hub, the hub as the node or a node the copy does not hold is not refused; a run made to leak does not stop; the replication still passes after a figure, an interval's CO2 or ancillary figure, or a day left out is changed by hand |\n"
    "| `test_private_run.py` | a figure differs from the calculation by hand written in the test;")
rep("- The meter run and the large-load run have been made on the real public tables with made-up meters and contracts "
    "only (section 5): no real meter's intervals and no real contract have been read.",
    "- The meter run and the large-load run have been made on the real public tables with made-up meters and contracts "
    "only (section 5): no real meter's intervals and no real contract have been read. The battery revenue run has "
    "been made on them with made-up statements only: no real battery's statement has been read, and the statements "
    "kind's columns are the run's own, not a settlement statement's layout, which the reader types into them.\n"
    "- The battery revenue run reads ERCOT's settlement points from 28 September 2026 on, since ERCOT lists seven days "
    "of the prices and the ERW keeps what it read; statements of an earlier day are counted and left out of the energy "
    "sums. The services' prices are the day-ahead clearing prices only.")
p.write_text(s, encoding="utf-8", newline="\n")
print("ok", s.count(chr(0x2014)), s.count(chr(0x2013)))
