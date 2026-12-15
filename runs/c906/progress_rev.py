"""Chain 906, session 22113: progress lines for the third decision (the battery revenue run)."""
from pathlib import Path

p = Path("docs/state/progress_c906.md")
s = p.read_text(encoding="utf-8")
anchor = "\n## To finish\n"
assert s.count(anchor) == 1
lines = """- 01:20 Session 22112 (sessions 22112 to 22129 checked free on every branch's commit messages and main's files).
  Resumed from the line above on `origin/wip/c906-large-load` (`78783719f`). Parts C and D stand as rows C906-2 and
  C906-3; what is left of them needs Linux (C906-1's gate) or the key (1 January 2027). The third private decision
  begins on a new branch, `wip/c906-battery-revenue`, from C906-2's head; the documents go on it from here.
- 01:27 (`76e78b913`) A fifth kind, `statements`: a battery's statement lines, one row an interval (`start`,
  `discharged_mwh`, `charged_mwh`, `energy_usd`; optional `as_usd` and the MW held in each of five services). The
  meter kind's time reading is now one function both kinds call (`_interval_times`); `read_public_rows` takes several
  entities in one pass. The meter, intake and large-load tests: 106 passed.
- 01:31 (`6d5d123a9`) `erw/private/revenue.py`, `python -m erw.private revenue --label L --node POINT`: the owner's
  statements beside the real-time price of the battery's own settlement point and of the hub
  (`ercot_rtm_node_prices`, both `public`), the held MW at the day-ahead clearing price of each service
  (`ercot_as_prices`, `public`), and the CO2 moved at the hour's average rate and AVERT's marginal rate (the
  large-load run's two tables), with the battery tab's sign (avoided positive) and its rule for days: a local day
  with a charge or discharge in an hour without the average rate is left out whole and named. The statements less the
  point's price is stated and not split. CSV files, `replicate.py` (standard library) and `replicate.do` (Stata, not
  run: none here).
- 01:33 (`454839656`) The fixtures (`make_fixtures_revenue.py`): a made-up battery over three July days, a made-up
  point's and hub's prices with one quarter left out, made-up Regulation Up prices with one hour left out; the day
  with the average rate's missing hour is a charging day. A smoke run: the replication matches every figure.
- 01:34 (`c7a007a27`) `package/tests/test_private_revenue.py`, 17 tests against a calculation by hand from the
  fixtures' rules: each sum, what each interval and day is left out of, the statements kind's typing and its seven
  refusals, the run's refusals (no state, another place, a node not written as ERCOT writes it, an unknown hub, the
  hub as the node, a node the copy lacks, a profile held in part, each missing copy), a leak stopped, the path under
  the test's own watch, and the replication failing when a sum, an interval's CO2 or ancillary figure, or a day left
  out is changed by hand. Python 3.14: the package's tests 569 passed (exit 0). Python 3.12.10: the eleven private
  files 464 passed (exit 0); the whole package folder on 3.12 fails only `test_codebook_api.py`'s three tests, for
  want of `yaml` in that scratch venv.
- 01:38 (`dd18932d3`) The gate's `tests/test_session24003_private.py` runs the new file, holds `revenue.py` to the
  seal and the license mark, admits the third fixture maker: OK (9 tests).
- 01:39 (`ca45c6589`) On the real tables, read-only from the data machine's copies, at a storage resource's real
  settlement point (`ADL_RN`) with a made-up battery's statements for 1 to 3 October 2026
  (`runs/c906/trial_revenue_real.sh`): every command exits 0; `replicate.py` matches every figure;
  `runs/c906/check_revenue_real.py` (pandas and the battery tab's own AVERT profile, no `erw.private`) gives the same
  point and hub prices, Regulation Up prices and both rates for all 288 intervals (largest difference 1.1e-13 kg).
  No figure is written: the statements are made up.
- 01:44 (`9c9535e4a`) The method. A first draft in the open note `docs/methods/private_data.md` failed two tests:
  that note may name no battery or storage word (the ruling of 4 December: a reviewer may not open such a page).
  The run's method is now `docs/methods/private_data_battery.md`, section 6 (shut by its name, as the customer
  battery run's note is); the open note names the fifth kind in neutral words and points there. The how-to
  (`docs/private_data.md`) and the package README. The 14 modules that read the method notes and the private
  documents: 378 OK (`test_session177` left out: it reads an archive report this sparse worktree lacks).
- 01:45 The whole suite on the branch at `9c9535e4a` (a fast-forward of main `0850d15cd`), in window 2's folder on a
  local branch `wip/c906-rev-suite` (`scripts/suite_gate.py`, `runs/c906/full_suite_e.out`).
"""
s = s.replace(anchor, "\n" + lines.rstrip("\n") + "\n" + anchor, 1)
p.write_text(s, encoding="utf-8", newline="\n")
