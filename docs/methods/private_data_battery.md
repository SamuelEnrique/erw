# The private battery run: what a battery saves a customer, on the reader's own terms and meter (`erw.private.run_battery`)

Energy Research Warehouse (ERW). Written by session 24004 (chain 915, 14 December 2026). This is the second run of the private data path. The path itself (the workspace, the typing of a reader's files, the seal that keeps a run on the machine, the tests that hold it) is in [`private_data.md`](private_data.md), and every rule there holds here. This note says only what this run adds: where each of the tool's nine numbers comes from, and what is refused.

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

The run compares nothing with the public record: it is the one decision of the path where the reader's own contract terms stand where the tool's defaults stood. The decision for a large load, with a contract's price, share and power, is not built; those terms are typed and wait for it.
