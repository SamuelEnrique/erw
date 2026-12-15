"""Chain 906, session 22113: the review page's bullets for the third decision (Part E)."""
from pathlib import Path

p = Path("docs/reviews/review-2026-12-14-window2-private.md")
s = p.read_text(encoding="utf-8")


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


rep("""## Part D: the nine niches, ready for their writer (no model call)""",
    """## Part E: the third decision, a battery owner's own statements (15 December)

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

## Part D: the nine niches, ready for their writer (no model call)""")
rep("""4. Should a Thesis Builder run leave out a publisher's newest month""",
    """5. May the battery revenue run land as row C906-4, after C906-2, under the same terms? Default: yes (the same
   package, its shut method note, no page, no visitor change).
4. Should a Thesis Builder run leave out a publisher's newest month""")
assert chr(0x2014) not in s
p.write_text(s, encoding="utf-8", newline="\n")
