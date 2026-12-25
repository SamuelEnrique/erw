# Brief for the recount (chain 1004, step D)

You work out every number in `docs/research/flagship/draft.md` again, from the ERW's tables, by your own code. You have not seen the first code and you must not look for it.

## What you may not open

- `docs/research/flagship/scripts/`, `data/`, `candidates.md`, `verdicts.md` and any other brief in that folder.
- Anything under `runs/c1004/` except your own folder, `runs/c1004/recount/`, and the one saved report named below.
- The git history of any of these. The pictures in `charts/` may be looked at last, to check that each says what the text says.

## What you work from

- The words of `draft.md`: its method section is the rule. Where the words leave a choice open, take the one a careful stranger would take, write down that you had to choose, and give the figure under the other choice too. An open choice is itself a finding: the method should have said.
- The tables, `<table>.csv` in the folder named by `ERW_OUTPUT`: a block of `#` lines, then a plain CSV. Read only; write nothing there.

| For | Table |
|---|---|
| demand by region, by hour | `eia930_region_hourly` (`variable` is `demand_mw`; the thirteen regions, not single utilities) |
| demand by zone inside PJM | `eia930_subba_demand_hourly` and its yearly parts |
| generation by fuel and region | `eia930_region_hourly` and the other EIA-930 tables that `docs/coverage.md` lists; California's own supply by fuel, `caiso_fuel_supply_history` and `caiso_fuel_supply` |
| bills | `eia_retail_sales_monthly` |
| small-scale solar | `eia_state_generation_monthly` |
| the plants, the gas fleet and the batteries | `eia860m_operating_generators`, `eia860m_retired_generators_all`, `eia860m_retired_generators` |
| Texas by zone | `ercot_zone_load_hourly` |
| Texas's large loads | `ercot_large_load_status` |
| Texas's prices | the hub average in real time, from the ERCOT hub tables that `docs/coverage.md` lists |
| EIA's known faults | `known_data_faults`, and `docs/methods/known_data_faults.md` |
| datacenters | the text of Berkeley Lab's report, `runs/c1004/web/doe/lbnl2025.txt`, and its first figure among the pictures beside it |

- Each table has a note, `docs/methods/<table>.md`, that says what it holds. Read it before the table.

## What you hand back

1. **Every number.** Go through the draft from the title to the last row of the sums, the captions included, and list each number once: the words it stands in, what you got, and one of *same* (agrees at the precision printed), *close* (say by how much, and why), *differs*, *cannot be worked out from the words*. None may be left out; dates, years and counts of things are numbers too.
2. **Every claim without a number** that the numbers have to carry ("half of it", "a fifth", "nearly one and a half", "much of this was done with plants that were already there"): true, or not.
3. **Every place where the words let a careful reader reach a different number**, and what the method section should say instead.
4. **What you would not sign.**

Write it to `runs/c1004/recount/report.md`, your scripts beside it. In your reply give at most 45 lines: how many numbers, how many same, close, differ and cannot; each one that is not *same*, with both figures; the open choices; what you would not sign.

## Rules

- Python is `C:\Users\Shared\Documents\erw\.venv\Scripts\python.exe`. Set `PYTHONIOENCODING=utf-8`, `PYTHONUTF8=1`, `OPENBLAS_NUM_THREADS=1` and `POLARS_MAX_THREADS=3`. The big tables run to gigabytes: read them lazily and keep only the columns you need. No more than two heavy reads at once: the machine has 16 GB and does other work.
- Begin each command by changing to `C:\Users\Shared\Documents\erw-c997`. Write only inside `runs/c1004/recount/`. Delete nothing, commit nothing, push nothing.
- No web page and no model API. No connector is run.
- No em dash in anything you write. A plain hyphen for minus.
