"""Chain 906, Part C: the method note docs/methods/private_data.md brought to the large-load run, and to Part B's run of
the meter path on the real table. Exact replacements; each old text must occur once. No word the reviewer's rule shuts
(batter, storage, shoulder, seller, game) is written: the note is a page."""
import re
import sys

PATH = "docs/methods/private_data.md"

LARGE = """### The large-load run

`run_large` (`python -m erw.private large`, chain 906) answers the second decision on the reader's own rows: a large load's contract, set on the load's own intervals beside the market, the grid's carbon at two rates, and what the public record holds of the wait to connect. It reads two private tables under one label, the load's intervals (kind `meter`) and its contract (kind `terms`), and the five public tables for Texas in "Which tables a run reads".

| Figure, for each interval | Rule |
|---|---|
| The hub's price | as in the meter run: the plain mean of the 15-minute prices inside the interval, only when every one is held |
| At the hub | the interval's energy times that price |
| The terms | for each of `contract_price` and `contract_share`, the newest value on or before the interval's start. A term that changes inside the span is followed interval by interval |
| On the contract | the share `s` of the interval's energy at the contract's price, and the rest, `1 - s`, at the hub's price in the same interval: the Datacenters page's contract arithmetic ([`datacenter_cost.md`](datacenter_cost.md), "The contract"), taken interval by interval |
| CO2 at the average rate | the energy times the grid's average rate of the hour the interval starts in, in tonnes |
| CO2 at the marginal rate | the energy times AVERT's rate for the interval's month and local standard hour (UTC-6): the mean of 2023's hours of that month and hour, the profile the ERW's other uses of the table read ([`avert_marginal.md`](avert_marginal.md), section 3) |

| Sum | Over |
|---|---|
| The energy at the hub and on the contract, and their difference, each also per MWh; the hub's plain mean; the count of intervals in which the contract's price was above the hub's | the compared intervals: those with every hub price inside them and both terms in force at their start |
| The tonnes at each rate, the load's energy-weighted rate and the plain mean of each, and the marginal tonnes less the average | the intervals with both rates |
| The count of intervals, their energy and the highest interval's power | every interval |

| Rule | Why |
|---|---|
| An interval without a price or without the terms is counted, named by month and left out of the money sums; one without the hour's average rate is left out of the carbon sums. Nothing is estimated | as in the meter run |
| The marginal profile is used only whole, 288 of 288 months and hours; with fewer the run is refused | a month and hour without a rate would leave some intervals with none |
| `contract_mw` is not read, and the answer says so | the load's own intervals give its size |
| The meter and the terms are typed for one place. Terms typed for another are refused | one grid a run |
| The waits are public rows as written, never combined with the reader's figures: of Berkeley Lab's durations for ERCOT, every figure of the newest year that holds a median (the median and quartile months from request to operation, the count of projects, and the same over five years); of ERCOT's status reports, every figure of the newest report | no public table holds a large load's measured wait in Texas: ERCOT's reports name no request ([`datacenter_cost.md`](datacenter_cost.md), "How long a large load waits"). The durations are of projects that asked to connect to supply the grid, not of loads, and the report's figures are the whole system's totals. The answer says both |
| Texas only (`erw.private.large.PLACES`); another place is refused with the reason | no other grid has the five tables under a public license on this date |

What the answer says the figures are not: the wholesale energy at a hub and nothing else; the page's arithmetic taken interval by interval, not a real contract (no shape, settlement point, collateral or term; a block of fixed megawatts is not modeled); a trading hub's price, not a load zone's; at the average rate, the grid's mix in the hour, not the energy the load bought; at the marginal rate, 2023's fossil fleet, a short-run rate by month and hour of the day, which can run in the opposite direction to the average; the waits, the grid's and not the load's; and intervals that have passed.

The run's folder holds `answer.txt`, `large_intervals.csv`, `large_months.csv`, `large_figures.csv`, `large_waits.csv`, the reader's meter and terms rows and the public rows used, `run.json`, `replicate.py` and `replicate.do`. The replication makes every interval's figures again (the hub's price, the terms in force, both rates), sums again, chooses the waits' rows again, and compares each with the run's.

**Made on the five tables themselves** (chain 906, 14 December 2026), on the data machine's own copies, with a made-up load and contract: every command exits 0, the replication reproduces every figure, and both rates of every interval match the ERW's own AVERT profile builder and the hourly table read apart from the package. The answer says it is made up, so no figure of it is written here.

## 6. The seal"""

EDITS = [
    ("On 14 December 2026 the runs read three: the bills run the first two, the load run the second, the meter run the third.",
     "On 14 December 2026 the runs read seven: the bills run the first two, the load run the second, the meter run the third, and the large-load run (chain 906) the third and the four below it."),
    ("| public |\n\n| Wholesale by interval, Texas only |",
     "| public |\n| Wholesale by interval, Texas only |"),
    ("ERCOT's real-time settlement point price at the hub for one 15-minute interval, USD/MWh | public |\n",
     "ERCOT's real-time settlement point price at the hub for one 15-minute interval, USD/MWh | public |\n"
     "| Average CO2 rate, Texas only | `carbon_intensity_hourly` ([note](emissions.md)) | `eia930:ERCO`, `intensity_demand`: EIA-930's CO2 consumed over demand in ERCOT's balancing authority, kgCO2/MWh, an hour | public |\n"
     "| Marginal CO2 rate, Texas only | `epa_avert_marginal_co2_hourly` ([note](avert_marginal.md)) | `avert:texas`, `co2_rate_marginal`: AVERT's rate for each hour of 2023, kgCO2/MWh | public |\n"
     "| Waits to connect, Texas only | `interconnection_durations_summary` ([note](interconnection_durations.md)) | `lbnl_durations:ercot`: the median and quartile months from request to operation and the count of projects, by year of operation | public |\n"
     "| Large load status, Texas only | `ercot_large_load_status` ([note](ercot_large_load_status.md)) | `ercot:large_load`: the figures each of ERCOT's Large Load Interconnection Status Updates states in words, MW and counts | public |\n"),
    ("so the run has been made on a fixture written from the table's variables file (`warehouse/metadata/variables/ercot_all_hub_prices_history.yaml`) and not yet on the table itself.",
     "so the run has been made on a fixture written from the table's variables file (`warehouse/metadata/variables/ercot_all_hub_prices_history.yaml`) and not yet on the table itself.\n\n"
     "**Made on the table itself** (chain 906, 14 December 2026), on the data machine, from its own copy of the table (`pull --from-file`, from 1 June 2026): the four commands exit 0 in about 10 seconds; the copy holds every row of the table from that day; each of the fixture meter's 72 hours is priced from four of the hub's 15-minute prices; the replication file reproduces every figure, and a reading of the table apart from the package gives them again. The meter was the fixture, so the answer says it is made up and no figure of it is written here."),
    ("\n## 6. The seal", "\n" + LARGE),
    ("| `test_private_run.py` | a figure differs from the calculation by hand written in the test;",
     "| `test_private_large.py` | a figure of the large-load run differs from the calculation by hand written in the test (the energy at the hub and on the contract, the tonnes at both rates); an interval takes other terms than those in force at its start; an interval without a price, without the terms or without the hour's average rate enters a sum it is left out of; an interval's marginal rate is not the profile's for its month and local standard hour; a profile held in part is used; the waits' rows are not the newest as written, or the answer does not say they are not a load's; a missing copy, a meter without a state, terms of another place, a missing or out-of-range term, another place or an unknown hub is not refused; a run made to leak does not stop; the replication still passes after a figure is changed by hand |\n"
     "| `test_private_run.py` | a figure differs from the calculation by hand written in the test;"),
    ("- The meter run has not yet been made on the real interval table (section 5, \"The meter run\").",
     "- The meter run and the large-load run have been made on the real public tables with made-up meters and contracts only (section 5): no real meter's intervals and no real contract have been read."),
    ("A load that turns off or moves its energy in answer to the price, as the Datacenters page also models, is not built here.",
     "A load that turns off or moves its energy in answer to the price, as the Datacenters page also models, is not built here: the large-load run prices the shape the load's own intervals hold, and models no other."),
]

text = open(PATH, encoding="utf-8").read()
bad = 0
for old, new in EDITS:
    n = text.count(old)
    if n != 1:
        print(f"{n} of {old[:70]!r}")
        bad += 1
        continue
    text = text.replace(old, new)
shut = sorted(set(re.findall(r"batter\w*|storage|shoulder|seller|game\w*", text, re.I)))
print("shut words:", shut, "dashes:", text.count(chr(0x2014)), text.count(chr(0x2013)))
if bad or shut:
    sys.exit(1)
open(PATH, "w", encoding="utf-8", newline="").write(text)
print("written")
