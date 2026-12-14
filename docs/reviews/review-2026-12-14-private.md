# Review, 14 December 2026: the private data path (chain 915, portable laptop)

Branch `wip/c915-private-data`. Nothing is on main. Model spend: USD 0.

**The landing row is on the branch too, not on main** (the chain's rule: branches only). Window 1 does not see it in its own file. To read it: `git show origin/wip/c915-private-data:docs/state/landing_request_window1.md` (the last section, row C915-1). Question 4 below.

## What you can do now

- Type your own bills, meter intervals or rate terms into a folder on your machine, and set them beside public ERW tables there. The answer stays in that folder with the CSV, Python and Stata files that reproduce it.
- How: [`docs/private_data.md`](../private_data.md), seven steps. Every rule: [`docs/methods/private_data.md`](../methods/private_data.md) and [`docs/methods/private_data_battery.md`](../methods/private_data_battery.md).
- **No real bill, name, address or account number goes into the repository, a commit message, a log or a chat.** The workspace cannot be made inside the repository or OneDrive: the tool refuses.

## Try it in five minutes, with made-up files

On the portable laptop, in PowerShell, from `C:\Users\lossa\Documents\erw`. The first line is needed only until the branch lands.

```
$env:PYTHONPATH = "C:\Users\lossa\Documents\erw-c915\package\src"
$f = "C:\Users\lossa\Documents\erw-c915\package\tests\fixtures\private"
.venv\Scripts\python.exe -m erw.private init
.venv\Scripts\python.exe -m erw.private add $f\fixture_bills.csv --label try --kind bills --state TX
.venv\Scripts\python.exe -m erw.private pull eia_retail_electricity_prices --backend live
.venv\Scripts\python.exe -m erw.private pull ercot_peak_premium_monthly --backend live
.venv\Scripts\python.exe -m erw.private bills --label try
```

What you should see:

- `init` prints `C:\Users\lossa\erw-private`.
- `add` prints "Typed as series: private/private_try_bills.csv, 12 rows" and "Nothing was sent".
- Each `pull` prints "Copied" with a row count. This is the only step that uses the network.
- `bills` prints six bill rows, each with a retail price and a wholesale price, then "In sum", then "Nothing was sent". It names December 2026 as a month held in part and not used.
- The bills are fixtures (invented). The prices beside them are the ERW's real public rows. So the answer is a demonstration, not a finding: do not quote it. Since session 24007 the answer says this itself, in its third line ("FIXTURE. The file typed as private_try_bills said in its first lines that it is made up").
- Then: airplane mode on, run the last line again. Same answer.
- To clear it: `.venv\Scripts\python.exe -m erw.private add ... --replace` types over a table; deleting `C:\Users\lossa\erw-private` removes everything.

## With your own bills

- Type each bill as one row: `period_start,period_end,kwh,amount_usd`. Four columns, nothing else. Keep the file outside the repository.
- Use your own label and your state. Outside Texas you get the retail side only (see below).
- A refusal may quote the cell that did not fit. That is your figure on your screen. If you ask a session for help, describe the refusal; do not paste it.

## What was built

- `package/src/erw/private/`, eleven files: the workspace, the typing, the check for entities and events, the copy of public tables, the four runs (bills, battery, load, meter), the replication files, the seal, the command line.
- Three steps kept apart. `add` opens no connection. `pull` takes a table's name and at most two dates, and never opens your rows. A run is sealed.
- The seal stops, before it happens: a connection, a second program, a write outside the workspace (the Windows registry included), a call into a library through `ctypes`, a database opened.
- **Two holes in the seal found and closed (13:34 and 13:40 UTC).** No run of the package used either; each was a way the seal let through. (1) On Windows, an asyncio loop made before the seal could open a new connection inside it: a test listener on this laptop received the bytes. The seal now stops any socket being made. (2) `shutil.copy2` and `Path.copy` copied a file out of a sealed workspace, by a Windows call the seal did not list. It is listed now.
- **A third fault, found and closed (about 14:00 UTC).** A logging handler that writes to a socket caught the seal's stop as an error of its own and carried on. Nothing was sent, but a run would have gone on to write its answer. A stop of the seal is now a kind of error that such code does not catch. No run of the package logs to a socket.
- So two sweeps were written. The first: 94 ways a Python process writes, changes or removes something on disk, each tried inside a seal and, where safe, again with none to show the try is real. The second (about 14:15 UTC): 41 ways it reaches another machine, tried against a listener on this laptop's own address, 127.0.0.1; nothing leaves the laptop. On this laptop every one is stopped. The second sweep found a fourth fault, closed too: on Windows a name looked up through an asyncio loop inside a seal was stopped, and the loop then waited for ever. Three things go through and the method note says so: a named memory map, a shared memory block, an anonymous pipe. None is a file or a connection.
- A bills or terms file saved from a spreadsheet is read as it is saved: empty columns to the right and empty rows at the end are passed over. Dates must be `2026-09-01` and numbers plain; anything else is refused with its line and what to write.
- Tests: 426 in the nine files `package/tests/test_private_*.py`, 164 of them the first sweep and 77 the second (420 pass, 6 skipped on Windows: five calls of the sweep that are not on Windows or need a package not installed, and a symbolic link this account may not make; a Windows junction stands in for it there). `tests/test_session24003_private.py` runs them inside the landing gate.
- Fixtures: `package/tests/fixtures/private/`, every file named `fixture_...` and saying so. A test fails if a figure of a fixture's answer appears in a document.

## For your read

- **The seal is not a sandbox.** It is a Python audit hook. It stops this code and pandas. It does not stop code written to evade it, or other programs on the machine. The documents say so. The stronger proof is airplane mode.
- **Wholesale is Texas only.** The first plan named `cost_of_power_monthly`; it is "license needed", as are the all-grid hub tables. The only public monthly wholesale price is ERCOT's (`ercot_peak_premium_monthly`). For other states the column is empty and says why.
- **The retail comparison is against a state average.** The answer says each time that a difference is not an overcharge or a saving.
- **The load run** is the Datacenters page's contract arithmetic: a flat load's last twelve whole months at ERCOT's hub price, beside the same months with a share of the energy at your contract's price. Texas only. A missing price or share is refused; only the size falls back, to the page's 100 MW, and the answer says so. One price stands for all twelve months.
- **The meter run** (added at 12:46 UTC) prices each interval of your meter at ERCOT's hub price for that 15-minute interval, and sets the sum beside the same energy spread evenly. Texas only. An interval the price table does not hold whole is counted and left out. **It has run on a fixture only:** the table it reads (`ercot_all_hub_prices_history`, public) is not in the live set or a released Redivis version, and this laptop holds no copy. Its first run on the real table is on a machine that holds the warehouse's files.
- **The battery run** is the customer battery tool's arithmetic with your terms and your meter's peak. A missing rate or size is refused; only the tool's own three starting values (4 hours, 21 days, 86 percent) can fall back, and the answer marks each.
- **Two notes, not one.** Every file in `docs/methods` becomes a page a reviewer can open unless its name shuts it. So the path's note names no battery, and the battery run has `private_data_battery.md`, which the name shuts. A test holds both.
- **One new address after landing:** `/data/methods/private_data`. No page links to it.
- **Stata files are written, not run.** No Stata on this laptop. Each file says so.
- **The utility download reader (Green Button) has not read a real export.** Only a fixture. Your first real file is its first test; the two-column form is the fallback.
- **Run on Windows only.** The gate's Linux will be the first to run the symbolic-link case and the two sweeps. If a call of a sweep goes through a seal there, the gate fails: that is a way through on Linux this laptop could not see, to be closed, not skipped.
- **The whole suite did not finish on this laptop.** Claude Code stopped it for low memory with 17 of 46 processes ended, all OK (5,180 tests). It was not started again. In its place, on the branch with main merged in: the package's nine test files, the gate's own test, the 57 other modules that read the method notes, the reviewer rule, the site's file lists and the landing files, and the eight test modules chain 900's second landing added or changed. All OK (1,078 tests beside the package's 426). The rest is the gate's to run when window 1 lands the row.
- **The landing row is C915-1**, the last section of `docs/state/landing_request_window1.md` on the branch. Main moved five times during the chain; each time it was merged in and the row brought up. Twice another window had added to the end of that file: main's file was taken whole and this section put after it.
- **One figure of fact in the how-to:** on 14 December 2026 the retail table's last month is September 2026 (read from the table).

## Not done

- A large load that turns off or moves its energy in answer to the price. The load run is a flat load's; the meter run prices what a meter recorded.
- The meter run on the real interval table (see above).
- Bills with energy sent back to the grid, bills split across rates, gas, PDFs.
- A refusal by the validator, the uploader and the loader of any file whose header says `License: private` (question 3). Built in its place for now: the gate's test stops a landing when a tracked data file is a typed private table, a private answer, a run's manifest or rows marked `private`. It stops a landing, not a push.
- `docs/methods/packages.md` and `package/llms.txt` do not name `erw.private` yet (the first is the three packages' one specification; the second is generated).
- No real bill was read by this chain, and none was asked for.

## Questions (yes or no; the default holds after 24 hours)

1. May the row land before the reviewers' freeze ends on 20 December? It changes no frozen file and no page; it adds the one address above. **Default: yes**, window 1 lands it when its own queue allows. Window 1 has to be told, or question 4 answered yes: the row is not in its file on main.
2. A private events table may leave `source_url` empty (a contract has no public address), and so may a row of a private entities table. The warehouse's validator requires it. Keep the two differences? **Default: yes.**
3. Should a later chain teach the validator, the uploader and the loader to refuse any file whose header says `License: private`? **Default: yes**, as a row for the data machine after 20 December.
4. Should a session put row C915-1's section on main as a documents-only commit, so that window 1's file holds it? This chain's rule was branches only, so it did not. **Default: no**; window 1 reads the row from the branch with the command at the top of this page.
5. Should a chain build a public monthly wholesale table for a second grid, so the wholesale column opens outside Texas? **Default: no**, until you name the grid.
