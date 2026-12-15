# Your own files beside the public record, on your own machine

Energy Research Warehouse (ERW). Written by session 24004 (chain 915, 14 December 2026). This is the how-to. The rules and their reasons are in [`docs/methods/private_data.md`](methods/private_data.md) and, for the battery run, [`docs/methods/private_data_battery.md`](methods/private_data_battery.md).

What it does: you type your own electricity bills, your meter's intervals or a contract's terms into a folder on your machine, copy the public ERW tables you need into the same folder, and run a comparison there. The answer is written in that folder with the files that reproduce it. Your files are read on your machine. They are sent nowhere.

## The one rule

**No real bill, name, address or account number goes into the repository, a commit message, a log, an issue or a chat.** That includes a figure from a bill, a line of an answer, a screenshot of one, and the text of a refusal that quotes a cell of your file. The tool is built so that this takes no effort (your workspace cannot be inside a repository, and the tool writes only there), but the tool cannot stop a copy and paste. Read anything before you paste it.

Every example file in the repository is a fixture: invented numbers, the file named `fixture_...`, in `package/tests/fixtures/private/`. They show each form. They are not anyone's bills. Each says `FIXTURE` in its first line, and a run that reads one opens its answer by saying so: "a demonstration of the form, not a finding".

## Before you start

- Python 3.9 or later with the `erw` package from a clone of the repository (`pip install -e package`, or the repository's own `.venv`).
- A folder for the workspace **outside the repository and outside OneDrive, Dropbox, Google Drive, iCloud and Box**. The default is `erw-private` in your home folder (`C:\Users\<you>\erw-private`). Keep it on this machine's own disk: on Windows the seal refuses every path of another machine (`\\server\share\...`), so no run can be made in a workspace there. On Windows the Documents folder is often inside OneDrive: do not use it. The tool refuses a folder inside a repository or a synced folder and says why.
- Your files as CSV. The tool does not read a PDF: you type a bill's four numbers yourself.

The commands below are written `python -m erw.private`. In the repository on Windows that is `.venv\Scripts\python.exe -m erw.private`.

## 1. Make the workspace

```
python -m erw.private init
```

It prints the folder. To use another folder, name it (`init D:\private\erw`) and pass `--workspace D:\private\erw` to every later command, or set `ERW_PRIVATE_DIR` once.

## 2. Write your files

Keep them anywhere outside the repository. Four plain forms.

**Bills**, one row a bill. `period_end` is the last day the bill covers, that day included.

```
period_start,period_end,kwh,amount_usd
```

Dates as `2026-09-01`. Numbers plain, with a point: no `$`, no comma in a thousand. Add a fifth column `demand_kw` if the bill has a billed demand. **No other column**: not the account, not the address, not the utility's name. The tool refuses a file that has one.

**Meter intervals.** Either your utility's download as it comes (the Green Button CSV: columns `DATE`, `START TIME`, `USAGE`), or two columns:

```
start,kwh
```

with `start` as `2026-09-01 14:00` on your local clock (you name the clock in step 3), or `2026-09-01T21:00:00Z` in UTC. Intervals of 15, 30 or 60 minutes. A utility's download opens with lines that hold your name, address and account number: the tool passes over them and keeps none of them. You do not need to remove them, and you may.

**Terms** of your rate plan or contract, one row a term:

```
term,value,unit,from
```

| `term` | `unit` |
|---|---|
| `energy_rate` (a plan with one rate) | `USD/kWh`, `cents/kWh` or `USD/MWh` |
| `energy_rate_peak`, `energy_rate_offpeak` | the same |
| `demand_charge` (write `0` if your plan has none) | `USD/kW-month` |
| `fixed_charge` | `USD/month` |
| `peak_start_hour`, `peak_end_hour` | `hour` (16 and 21 for 4 pm to 9 pm) |
| `peak_days_per_month` | `days` |
| `battery_power`, `battery_energy`, `round_trip` | `kW` or `MW`; `kWh` or `MWh`; `pct` |
| `contract_price`, `contract_share`, `contract_mw` | `USD/MWh` or `USD/kWh`; `pct`; `MW` or `kW` |

`from` is the date the term holds from. When a rate changed, write the term twice with its two dates.

**A battery's statements**, one row an interval (15, 30 or 60 minutes), the lines you copy from your statements:

```
start,discharged_mwh,charged_mwh,energy_usd,as_usd,regup_mw,regdn_mw,rrs_mw,ecrs_mw,nonspin_mw
```

The first four columns are needed: `start` as for a meter, the energy delivered to the grid and the energy drawn from it in MWh (both zero or more), and the interval's energy amount in USD (paid to you positive, paid by you negative). The others are optional: the interval's ancillary service amount in USD and the megawatts held in each service. Leave a cell empty when the statement gives no such line for that interval. **No other column**: not the resource's name, not the account.

A fifth kind, `standard`, takes a file already in one of the ERW's shapes (`series`, `entities`, `events`): see [`docs/datastandard.md`](datastandard.md).

## 3. Check and type them

`check` reads a file and says whether it fits. It writes nothing.

```
python -m erw.private check my_file.csv
```

`add` types a file into the workspace. Choose a short label for the site (`home`, `site1`). The label is written into every row, so make it nothing a stranger could use: not a street, not a name.

```
python -m erw.private add bills.csv --label home --kind bills --state TX
python -m erw.private add usage.csv --label home --kind meter --tz America/Chicago --state TX
python -m erw.private add plan.csv  --label home --kind terms
python -m erw.private add contract.csv --label site1 --kind terms --state TX
python -m erw.private add statements.csv --label bess1 --kind statements --tz America/Chicago --state TX
```

`--state` is your state's two letters. `--tz` is your clock's zone name (`America/Los_Angeles`, `America/New_York`). Each command says what it typed and how many rows. A file that does not fit is refused with what to change, and nothing is added. To type a corrected file over the old table, add `--replace`.

A refusal may quote the cell that did not fit. That is a value of yours on your screen: do not paste it elsewhere.

## 4. Copy the public tables (the one step with a connection)

```
python -m erw.private pull eia_retail_electricity_prices
python -m erw.private pull ercot_peak_premium_monthly
python -m erw.private pull ercot_all_hub_prices_history --start 2026-01-01
```

The first is the retail side for every state. The second is the wholesale side, held for Texas only (see "What it cannot do yet"). `pull` reads from wherever your `erw` package reads ([`package/README.md`](../package/README.md), "Where the tables come from"); add `--backend live` or `--backend redivis` to choose. If the table is not where the package looked, the command says so and copies nothing: name the other backend. On a machine that already has the table as a file, `--from-file PATH` places that copy and opens no connection.

The third is for the meter run and the large-load run: ERCOT's hub prices by 15-minute interval. It is a long table, so name the first day of your meter with `--start` and do not copy it whole. On 14 December 2026 the live set does not hold it and no released Redivis version does: it is read on a machine that holds the warehouse's files (see "What it cannot do yet"). There, `pull ercot_all_hub_prices_history --from-file PATH --start 2026-01-01` keeps the rows from that day on; a long file is copied in pieces and is never held whole in memory.

The large-load run reads four more, each public and each for Texas: the grid's average carbon rate by hour, AVERT's marginal rate, Berkeley Lab's months from request to operation for the grid's projects, and ERCOT's large load status reports:

```
python -m erw.private pull carbon_intensity_hourly --start 2026-01-01
python -m erw.private pull epa_avert_marginal_co2_hourly
python -m erw.private pull interconnection_durations_summary
python -m erw.private pull ercot_large_load_status
```

Name the first day of your load's intervals with `--start` for the first; copy the other three whole.

The battery revenue run reads the carbon rates' two tables above and two more, each public and each for Texas: ERCOT's real-time prices at every storage resource's settlement point, the hubs and the load zones by 15-minute interval, and the day-ahead clearing prices of the ancillary services by hour:

```
python -m erw.private pull ercot_rtm_node_prices --start 2026-10-01
python -m erw.private pull ercot_as_prices --start 2026-10-01
```

Name the first day of your statements with `--start` for both. The first is a long table: ERCOT lists seven days of these prices, and the ERW keeps what it read from 28 September 2026 on, so statements of an earlier day cannot be priced. The second is needed only when your statements hold a service.

What this step tells the other side: that your machine asked for a named public table. It takes a table's name (and a first and a last date, if you type `--start` or `--end`) and nothing else, and it never opens your `private` folder. It copies only a table whose license is public.

## 5. Run

```
python -m erw.private bills --label home
python -m erw.private battery --label home --battery-kw 5 --battery-kwh 13.5
python -m erw.private load --label site1
python -m erw.private meter --label home
python -m erw.private large --label site1
python -m erw.private revenue --label bess1 --node ADL_RN
```

`bills` sets each bill beside the state's average retail price for the sector (`--sector RES`, `COM`, `IND` or `ALL`) and, in Texas, beside the wholesale price at ERCOT's hub average (`--hub ercot:HB_NORTH` for another hub). `battery` runs the ERW's customer battery arithmetic with your terms and your meter's peak in place of the fields a visitor types; the two sizes in the example line are placeholders for the battery you are asking about, and you can write them in the terms file instead. `load` takes a contract for energy (the terms `contract_price`, `contract_share` and `contract_mw`, typed with `--state TX`) and sets a flat load's last twelve whole months at ERCOT's hub price beside the same months with that share of the energy at the contract's price; `--mw`, `--price` and `--share`, typed for a run, take the place of the file's terms for that run. `meter` prices each interval of your meter at ERCOT's hub price for that interval and sets the sum beside the same energy spread evenly over the same intervals; the meter must be typed with `--state TX`, and an interval the price table does not hold whole is counted and left out. `large` takes a large load's own intervals (a meter file typed with `--kind meter --state TX`) and its contract (a terms file under the same label, with `contract_price` and `contract_share`, and `contract_mw` if the contract is a fixed block). In each interval it sets the energy at ERCOT's hub price beside the same energy on the contract, by the terms in force at the interval's start; with `contract_mw`, also the block at the contract's price and the energy above or below it at the hub's price. It gives the CO2 of the same energy at the grid's average rate of the hour and at AVERT's marginal rate, and beside them what the public record holds of the wait to connect in Texas, which is not a load's own wait. `revenue` takes a battery's statements (typed with `--kind statements --state TX`) and its settlement point as ERCOT writes it (`--node`; the name stays on your machine). In each interval it sets the statement's energy amount beside the same net energy at the point's real-time price and at the hub's, the megawatts held in each service beside the day-ahead clearing price of the hour, and the CO2 the battery moved at the grid's average rate of the hour and at AVERT's marginal rate. The difference between your statements and the point's price is what the real-time price does not explain (the day-ahead settlement, charges, adjustments): the run states it and does not split it. A day with a charge or a discharge in an hour without the average rate is left out of the CO2 sums whole, and named.

Each run prints its answer and writes a folder under `runs` in the workspace:

| File | What it is |
|---|---|
| `answer.txt` | the answer in words, with what is missing and why, and each table's license and citation |
| the `.csv` files | every figure, and the rows the run used |
| `replicate.py`, `replicate.do` | the Python and Stata files that recompute every figure from the CSV files beside them |

To reproduce: in the run's folder, `python replicate.py`. It prints each figure beside the run's and ends `N of N figures inside the tolerance`. The Stata file does the same; it was written on a machine without Stata and has not been run.

A cell is empty when the public table does not hold the month. On 14 December 2026 the retail table's last month is September 2026, and a month in progress is never used. The answer names the month. Nothing is estimated.

## 6. See for yourself that nothing leaves

Three ways, the first the strongest:

1. **Switch the network off, then run.** After step 4, turn on airplane mode (or pull the cable) and run step 5 and `replicate.py`. Everything works, and the answer is the same. Step 4 is the only step that fails without a network.
2. **Run the tests.** From the repository: `python -m pytest package/tests/test_private_seal.py -v`. They try to connect, to start a program and to write outside a workspace during a run, and each try must be stopped; then they walk the whole path with sockets replaced by a function that fails the test.
3. **Read the code.** `package/src/erw/private/` is ten short files. Only `public.py` (step 4) imports anything that can open a connection.

What this does not cover: other software on your machine. A backup or a sync program reads your disk whatever the ERW does, which is why the workspace is kept out of synced folders. And your terminal keeps what a run printed until you close it.

## 7. Clean up

Everything is in the one folder. `python -m erw.private list` says what it holds. To remove a run, delete its folder under `runs`. To remove everything, delete the workspace folder. Nothing of your files is kept anywhere else: no cache, no copy, no record outside the folder. (Step 4 reads a public table through the `erw` package, which on a machine that holds the tables as files keeps its own small cache about those public files under `~/.cache/erw`. It holds nothing of yours: step 4 never opens your rows.)

## What never to do

- Do not move or copy the workspace, or any file from its `private` or `runs` folders, into the repository or a synced folder.
- Do not paste an answer, a row or a refusal into a commit message, an issue, a session report or a chat with an assistant. To report a fault, reproduce it with a fixture file first.
- Do not turn one of your files into a test fixture. A fixture is invented from nothing.
- Do not name a label after a street, a person or an account.

If a file does get added by mistake: the gate's test (`tests/test_session24003_private.py`) searches every tracked `.csv`, `.tsv`, `.txt` and `.json` file for the first lines the package writes on a typed table and on an answer, for a run's manifest and for rows whose `x_license` is `private`, and a branch that holds one does not land. That is a stop before `main`, not before a push: a branch pushed to GitHub is already public. So look before you commit (`git status`), and if one was pushed, take it out of the branch's history, not only out of the next commit.

## What it cannot do yet

- **Wholesale outside Texas.** The ERW's monthly hub prices for the other grids are not under a public license on 14 December 2026, and a private run reads public tables only. For another state the wholesale columns are empty and the answer says so. The retail side works for every state.
- **A real utility download.** The Green Button reader is tested on a fixture made for the tests, not yet on a real utility's file. If yours is refused, the two-column form always works.
- Bills with energy sent back to the grid, bills split across several rates, gas, and PDFs.
- A large load that turns off or moves its energy in answer to the price. The load run is a flat load's, and Texas only; the large-load run prices the shape its own intervals hold and models no other.
- **A real meter, contract or statement.** The meter run and the large-load run have been made on the real public tables on 14 December 2026 (chain 906), with the example meter and contract only, so their answers said they were made up. The battery revenue run was made on them on 15 December 2026 with made-up statements only. Its columns are its own, not a settlement statement's layout: you type your statement's lines into them. Interval prices, both carbon rates and the waits outside Texas are not under a public license together.
