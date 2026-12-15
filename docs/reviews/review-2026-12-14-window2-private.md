# Window 2, Monday 14 December 2026 (chain 906): the private data path, for your read

Short bullets, newest first. Times UTC. Model spend: USD 0 (no model API called). One line a step:
`docs/state/progress_c906.md`. This window lands nothing; its rows are for chain 900.

## Where it stands (01:50 UTC, 15 December)

- **Part A, the gate's Linux find: closed, waiting on chain 900's gate.** Row C906-1, branch
  `wip/c906-private-ready` (main, plus the private path, plus the mend). It replaces C915-1.
- **Part B, the meter run on a real public table: done (21:46).** It works on the real ERCOT hub table. Its answer
  is made up, because the meter is the fixture, so no figure of it is written anywhere.
- **Part C, the second decision: built, tested, ready for chain 900 (row C906-2).** A large load's own intervals on its
  own contract, set beside the hub's price, the grid's two carbon rates and the waits to connect. Branch
  `wip/c906-large-load`, which lands after C906-1.
- **Part D, Thesis Builder ready for its writer: the nine niches built (22:21), four faults mended (22:41).**
  Row C906-3, branch `wip/c906-thesis-ready`: `docs/state/c906/ready/`, plus two small code mends in the thesis
  package.
- **Part E, the third decision: built, tested, ready for chain 900 (row C906-4).** A battery owner's own statements,
  interval by interval, beside its settlement point's and the hub's prices, the services' prices and the grid's two
  carbon rates. Branch `wip/c906-battery-revenue`, which lands after C906-2.
- **Part C goes on: a contract as a fixed block (row C906-5).** The large-load run now reads `contract_mw`: the
  block at the contract's price, the energy above it bought and below it sold at the hub's price. Until now
  the answer said a block was not modeled. Branch `wip/c906-large-block`, which lands after C906-4.

## Part E: the third decision, a battery owner's own statements (15 December)

- **What it is:** `python -m erw.private revenue --label bess1 --node ADL_RN`. The owner types the statements' lines,
  one row an interval: energy delivered and drawn, the energy amount, and, if they have them, the ancillary amount
  and the megawatts held in each service. The answer stays on the owner's machine, with CSV, Python and Stata files.
- **Per interval, beside the statements:**
  - the same net energy at the real-time price of the battery's own settlement point, and at the hub's;
  - the megawatts held in each service, at that hour's day-ahead clearing price;
  - the CO2 the battery moved, at the grid's average rate of the hour and at AVERT's marginal rate.
- **What it says and does not split:** the statements less the point's real-time price. That difference holds the
  day-ahead settlement, charges and adjustments together; no public price separates them.
- **Its rules, taken from the battery tab:**
  - CO2 avoided is positive, added negative;
  - a day with a charge or a discharge in an hour without the average rate is left out of the CO2 sums whole, and
    named, so no day counts a charge without its discharge.
- **Proof:**
  - 17 tests against a calculation by hand;
  - the gate's private test now runs them;
  - Python 3.14: the package's tests 569 passed. Python 3.12: the private files 464 passed.
- **On the real tables** (a made-up battery at a real storage point, `ADL_RN`, 1 to 3 October 2026, so no figure
  is written):
  - every step exits 0, and the replication matches every figure;
  - a separate script, without the package, gives the same prices and both rates for all 288 intervals.
- **Its method is in the shut note** (`docs/methods/private_data_battery.md`, section 6). The open note may not use
  the words battery or storage (your ruling of 4 December), and two tests failed on my first draft there.
- **Limits:**
  - ERCOT lists seven days of point prices; the ERW keeps what it read from 28 September 2026 on;
  - the services' prices are day-ahead only, and the ERW's table of them ends 30 October 2026;
  - the statements' columns are the run's own, not ERCOT's statement layout: the owner types the lines into them;
  - no real statement has been read, and Stata has not been run.

## Part D: the nine niches, ready for their writer (no model call)

- **For each niche that fits:**
  - the list of series a run shows its writer, in its order and word for word;
  - each chart a run can draw.
- **The series list is the run's own code.** One thing differs: the small call that suggests extra words is not
  made, and the run does what it does when that call fails. The niche's own series, and the trends the writer is told
  to put on them, do not depend on that call.
- **Checked apart:** the run itself was started with a stand-in that refuses every model call, and stopped before its
  first search. In all nine niches it gave the same list.
- **Charts:** read again from today's tables. All 20 warehouse charts give the same values as chain 905's build at
  13:00. The one geothermal chart from EIA's API was copied, not fetched again.
- **What a run still needs when the key returns (1 January 2027):**
  - the writer;
  - the small words call;
  - research.
  - Three niches have their events store already (LNG, time to connect, curtailment). Six have none.
  - For those three, the events block the writer would get today is built too: LNG 28 events, time to connect 20,
    curtailment 18. One each of LNG and time to connect drops out of the year's window by 1 January.
- **On 1 January 2027, even with no new data:** all nine still pass the fit check, with the same charts.
- Each chart's own Python file rebuilds its chart from the table alone: 20 of 20 the same.
  Each niche also has its chart values in one table (`series_values.csv`).
- **For your read: time to connect depends on a table fix not yet landed (window 2's row 58, for window 1).**
  - Chain 905's runs read Berkeley Lab's own median months from a corrected copy.
  - A run started from the site reads the warehouse's table instead. For 2025 that gives 65.3 months, up from 61.4.
    Berkeley Lab's own table gives 60.82, down from 62.71: the year's direction reverses.
- **Four faults found while building, mended (row C906-3):**
  - five niches' own series reached the writer as column names, for example "rins generated, d3"; they now carry the
    publisher's own words;
  - the sentence the run writes in code said "532,547 MMcf in 1 September 2026" for every monthly series; it now says
    "September 2026";
  - CAISO's yearly queue counts read as days ("50 in 1 January 2025"); they now read as years;
  - a table rebuilt from the warehouse's archive (106 of 734 on the data machine, the LCFS credit price among them) was
    described to the writer by the restore's note instead of what it holds; the run now reads the table's own header.
  - Tests: 1080 pass. The lists were checked again: all nine the same.
  - The whole suite on the branch: the same 17 failures as main in this folder, none of them the branch's.
- **For your read (not mended):** the RNG niche's first chart, D3 RINs, falls from 135.9 million in August 2026 to
  16.4 million in September, the newest month of EPA's file. D6 in the same file falls about 8%. The table's own
  header says its latest year is partial and EPA corrects figures. Should a run draw a publisher's newest month when
  the table says it may be partial? (Question 4.)

## Part C: a large load's own contract, on its own intervals

- **What it is:** `python -m erw.private large`. The reader types two files under one label: the load's intervals and
  the contract's terms (price and share). The answer stays on the reader's machine, with CSV, Python and Stata files.
- **Per interval:**
  - the energy at ERCOT's hub price, and the same energy on the contract, by the terms in force at that moment;
  - the CO2 at the grid's average rate of the hour (EIA-930), and at the marginal rate (EPA AVERT, 2023 fleet, by
    month and hour).
- **Beside it, as written:**
  - Berkeley Lab's months from request to operation for ERCOT's projects;
  - ERCOT's own large load status report.
  - The answer says that neither is a load's wait: no public table holds one for Texas.
- **Proof:**
  - 19 tests against a calculation by hand;
  - the gate's private test now runs them;
  - Python 3.12: 444 passed; 3.14: 456 passed.
  - The whole suite, on the branch merged with main: 17 failures. Main itself fails the same 17 in this folder
    (its site setup), so they are not the branch's.
  - Again after the two seal mends: 18 failures. The 18th fails on main itself since midnight (a Digest page test
    whose 33-day window ran out); chain 910 has its mend.
- **On the real tables** (a made-up load and contract, so no figure is written):
  - every step exits 0;
  - the replication matched 4085 of 4085 figures;
  - both carbon rates matched the battery tab's own AVERT reader and the hourly table read separately, exactly.
- **Not here:** a real meter or contract; Stata (none on this machine); a grid other than ERCOT.
- **For your read:**
  - the contract is the Datacenters page's (a share at the contract price, the rest at the hub), taken interval by
    interval;
  - a fixed-megawatt block contract is not modeled.

## Part B: the meter run on the real hub table

- **What ran:** the four commands of the laptop's note, step 3, word for word. The table was read from the data
  machine's own copy, read-only. The workspace was a scratch folder, outside any repository.
- **Result:** all four exit 0, in about 10 seconds.
  - The copy holds 140148 rows: the table's every row from 1 June 2026 to its last interval (13 December).
  - 72 of 72 meter hours were priced, each from four 15-minute hub prices.
- **Checked twice:**
  - the run's own `replicate.py` matched 308 of 308 figures;
  - a separate script that reads the table without the package gave the same figures to fifteen decimals.
- **Not real figures:** the meter is the made-up fixture, and the answer says so in its third line.
- **Stata:** not run (none on this machine).

## Part A: the hole the gate found, and its relatives

- **What failed (18:56, window 1's gate on Linux, Python 3.12):** inside a seal, a C function found before the seal
  was called through ctypes, and nothing stopped it.
- **Why the laptop did not see it:** on Python 3.12 and 3.13 such a call raises no audit event. Python 3.14 (the
  laptop's) raises one on every call. Read in CPython's own source. The hole depended on the Python version, on every
  system, not only on Linux.
- **Seen here on Windows with Python 3.12:** the old seal let a ctypes call write a file outside the workspace.
- **The mend:** on 3.12 and 3.13 every ctypes function refuses while a seal is open, and everything is put back when
  it closes.
- **Relatives found and closed the same evening** (CPython's source, and every audit event of 3.12, 3.13 and 3.14
  compared):
  - multiprocessing's spawn and forkserver starts on Linux and macOS (no event on 3.12 and 3.13);
  - `sys.remote_exec` on 3.14: another Python process made to run a script; seen here to write a file;
  - on Linux and macOS, a file name given relative to a folder held open: the seal judged it from the current folder;
  - a file held open only to read whose mode, owner, times or attributes are changed through it;
  - `fcntl.ioctl`;
  - (23:47) shared memory made by name on Linux and macOS. On Linux it is a file under `/dev/shm` that stays after
    the run. The method note had said such memory makes no file; it now says this, and the seal refuses it.
  - (00:00) on Windows, a path that names another machine (`\\host\share`). Reading or listing one went
    through the seal and reached the machine's file sharing (here only this machine's own, at 127.0.0.1).
    Judging a write to one reached it before refusing. Now refused from the path's text, before anything
    touches it.
- **Tests:** the write sweep 93 to 129 ways, the network sweep 41 to 45. On Windows: Python 3.12, 425 passed;
  Python 3.14, 437 passed; none failed. After the shared memory mend: 427 and 439 passed; after the network path
  mend: 429 and 441; none failed.
- **Not run: Linux.** This machine has no WSL and no container. The gate's Linux run is the first for 27 sweep lines
  that exist only on Linux and macOS. The row asks chain 900 to gate it there.
- **Still not stopped, as the method note says:** a connection or file opened before the seal; memory shared by name
  with another program (on Windows); a C extension; on 3.12 and 3.13, a ctypes class written by hand inside a
  seal on a reference taken before it; on Windows, a stat of a path of another machine (no event), and a folder
  of another machine already mounted.

## Questions (yes or no; the default holds after 24 hours)

**Samuel's answers, 15 December 02:15 PST (written by chain 900, session 21037):** questions 1, 2, 3, 5 and 6: yes, now,
not after 24 hours; question 4: no change. Rows C906-1 to C906-5 had already landed in their order, each after the
gate passed on Linux (C906-1 merged 02:53 UTC as `d4daecf48`; C906-2 to C906-5 merged 04:38 UTC as `d4a2956fb`).

1. May the private path land before the freeze ends on 20 December, if the gate passes on Linux? Default: yes (it
   changes nothing a visitor sees; the laptop's question 1, unchanged).
2. May the large-load run land with it, as row C906-2, under the same terms? Default: yes (the same internal note,
   no page, no visitor change).
3. May the thesis mends and the ready niches land, as row C906-3? Default: yes (the thesis package and documents
   only; no page, no visitor change; the thesis method notes wait after the freeze).
4. Should a Thesis Builder run leave out a publisher's newest month when the table's own header says the latest year
   is partial (EPA's RIN file: D3 at 16.4 million in September 2026 against 135.9 million in August)? Default: no
   change (the run draws it as the table holds it, and a reader may fail the report for it).
5. May the battery revenue run land as row C906-4, after C906-2, under the same terms? Default: yes (the same
   package, its shut method note, no page, no visitor change).
6. May the fixed block land as row C906-5, after C906-4? Default: yes (the large-load run's own figures gain
   the block; no page, no visitor change).
