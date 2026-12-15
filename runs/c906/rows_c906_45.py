"""Chain 906, session 22114: landing rows C906-4 (the battery revenue run) and C906-5 (the fixed block) for chain 900.

    python runs/c906/rows_c906_45.py "SUITE_SENTENCE"
"""
import sys
from pathlib import Path

suite = sys.argv[1]
p = Path("docs/state/landing_request_window1.md")
s = p.read_text(encoding="utf-8")
lines = s.split("\n")
i = next(k for k, x in enumerate(lines) if x.startswith("| C906-3 |"))
assert not any(x.startswith("| C906-4 |") for x in lines)

row4 = ("| C906-4 | Branch `wip/c906-battery-revenue`, its code and method notes as of `9c9535e4a`, from window 2 (chain 906, "
        "the third decision): `wip/c906-large-load` (row C906-2, which carries C906-1) at `78783719f` and, on it, the "
        "battery revenue run. Against main at `0850d15cd`: 95 files, C906-1's, C906-2's and this run's, none a line of "
        "`scripts/scv_freeze.py files` (339 lines, 0 in common; `check` exit 0), none under `site/`. New: "
        "`package/src/erw/private/revenue.py`, `package/tests/test_private_revenue.py`, the made-up fixtures and their "
        "maker (`make_fixtures_revenue.py`), and `runs/c906` scripts with their output. Extended: `intake.py` (a fifth "
        "kind, `statements`; the meter kind's time reading shared), `public.py` (several entities in one read), the CLI "
        "and the package's exports (`revenue`, `run_revenue`), `tests/test_session24003_private.py` (runs the new file, "
        "holds `revenue.py` to the seal and the license mark, admits the third fixture maker), "
        "`docs/methods/private_data_battery.md` (section 6), `docs/methods/private_data.md` (the fifth kind, in neutral "
        "words: that note may name no battery or storage word, ruling of 4 December), `docs/private_data.md`, "
        "`package/README.md`. Later commits on the branch are documents under `docs/state` and `docs/reviews` and "
        "`runs/c906` only "
        "| **The third decision on the private path: a battery owner's own statements beside the public prices and both "
        "carbon rates of its node.** `python -m erw.private revenue --label L --node POINT` reads the owner's statement "
        "lines (kind `statements`: per interval the MWh discharged and charged, the energy amount, and if held the "
        "ancillary amount and the MW held in each of five services) and four public tables, each `public` by "
        "`erw.license`: `ercot_rtm_node_prices` (the point's and the hub's 15-minute real-time prices), "
        "`ercot_as_prices` (the services' day-ahead clearing prices), `carbon_intensity_hourly` (`eia930:ERCO`) and "
        "`epa_avert_marginal_co2_hourly` (`avert:texas`). For each interval: the statement's energy amount beside the "
        "same net energy at the point's and at the hub's price; the MW held at the hour's clearing price; the CO2 moved "
        "at the hour's average rate and at AVERT's rate, with the battery tab's sign (avoided positive) and its rule for "
        "days (a day with energy moved in an hour without the average rate is left out whole, and named). The "
        "statements less the point's price is stated and not split. It is sealed, and writes CSV, `replicate.py` and "
        "`replicate.do`. Texas only; another place is refused with the reason "
        "| **Windows, no Linux here** (no WSL, no container). `test_private_revenue.py`: 17 tests against a calculation "
        "by hand from the fixtures' rules (each sum, what each interval and day is left out of, the kind's typing and "
        "refusals, the run's refusals, a leak stopped, the path under the test's watch, the replication failing when a "
        "figure is changed by hand). Python 3.14.7: the package's tests 569 passed; Python 3.12.10: the eleven private "
        "files 464 passed; both exit 0. `tests.test_session24003_private` OK; the 14 modules that read the method notes "
        "and the private documents, 378 OK. **On the four real tables** (the data machine's copies, read-only; a "
        "made-up battery at a real storage point, `ADL_RN`, 1 to 3 October 2026, so no figure is written): every "
        "command exits 0, `replicate.py` 8169 of 8169, and `runs/c906/check_revenue_real.py` (pandas and the battery "
        "tab's own AVERT profile, no `erw.private`) gives the same prices and both rates for all 288 intervals "
        "(largest difference 1.1e-13). " + suite + " **Not run:** Stata (none here) "
        "| Lands after C906-2, through a `task/` branch with rule 8's snapshot. Expected: 0 differences on the 29 live "
        "pages. `/data/methods/private_data` changes by the fifth kind's paragraph, and no page links to it; the "
        "battery note is shut by its name. Landed whole, the branch brings C906-1 and C906-2 too; it carries no other "
        "change of their files. Review page, question 5 (default yes) | Can wait | requested |")

row5 = ("| C906-5 | Branch `wip/c906-large-block`, its code and method note as of `1032e29e3`, from window 2 (chain 906, "
        "Part C goes on): `wip/c906-battery-revenue` (row C906-4) at `e4f128083` and, on it, the large-load run's fixed "
        "block. Against main at `0850d15cd`: 109 files, none a line of `scripts/scv_freeze.py files` (`check` exit 0), "
        "none under `site/`. Changed past C906-4: `package/src/erw/private/large.py`, "
        "`package/tests/test_private_large.py`, `docs/methods/private_data.md` (the large-load section), "
        "`docs/private_data.md`, and `runs/c906` scripts with their output. Later commits on the branch are documents "
        "under `docs/state` and `docs/reviews` and `runs/c906` only "
        "| **The large-load run reads `contract_mw` as a fixed block.** Its answer had said \"a block of fixed megawatts "
        "is not modeled\". Now, when the terms hold `contract_mw`: the block's energy (its MW for the interval's length) "
        "at the contract's price, and the load's energy above it bought, or below it sold, at the hub's price in the "
        "same interval, beside the share's arithmetic. Three figures an interval, eleven sums, two month columns; "
        "`replicate.py` and `replicate.do` make them again. Terms without `contract_mw` leave the block empty, and the "
        "answer says so "
        "| **Windows, no Linux here.** `test_private_large.py`: 21 tests (two new), the fixture's 60 MW block against "
        "its 50 MW load worked by hand. Python 3.12.10: the eleven private files 466 passed; Python 3.14.7: the "
        "package's tests 571 passed; both exit 0; `tests.test_session24003_private` OK; the 14 note-reading modules "
        "378 OK. **On the real hub table** (read-only; the made-up fixture load and contract): every command exits 0, "
        "`replicate.py` 4971 of 4971, and `runs/c906/check_block_real.py` (pandas, no `erw.private`) makes each "
        "interval's block figure and the nine sums again, largest difference 0 USD. The whole suite was run on C906-4, "
        "not on this head: the block changes only the private package's large-load module, its test and two documents, "
        "all run above. **Not run:** Stata (none here) "
        "| Lands after C906-4, through a `task/` branch with rule 8's snapshot. Expected: 0 differences on the 29 live "
        "pages. `/data/methods/private_data` changes by the large-load section's block lines, and no page links to it. "
        "Review page, question 6 (default yes) | Can wait | requested |")

for row in (row4, row5):
    assert chr(0x2014) not in row and chr(0x2013) not in row and row.count(" | ") >= 5
lines[i + 1:i + 1] = [row4, row5]
p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print("rows added after line", i + 1)
