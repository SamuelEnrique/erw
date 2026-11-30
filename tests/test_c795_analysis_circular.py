"""The deep hunt's cheapest hour by a circular mean, with claim tests that handle the wrap at midnight (the Automated Analysis
audit of 26 November, finding 4, decided by chain 795 on 29 November 2026: docs/reviews/rulings-decided-2026-11-29.md).
Energy Research Warehouse (ERW).

Held here, on made-up hours and years (no real figure): days cheapest at 23:00 and 01:00 average to midnight; a year moving
from 23.5 to 0.5 moves by one hour; a run of years across midnight is a steady rise with the trend and the tests of the
same run in the daytime; a measure with no period is tested as before; the draft's Python mirror computes the same claim,
and the reproductions the same mean.

    python -m pytest -q tests/test_c795_analysis_circular.py
"""
import math
import os
import subprocess
import sys
import tempfile
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIND = os.path.join(ROOT, "warehouse", "analysis", "findings")
DEEP = os.path.join(FIND, "deep")
for p in (FIND, DEEP, os.path.join(ROOT, "warehouse")):
    sys.path.insert(0, p)
import builder  # noqa: E402
import findings_common as common  # noqa: E402
import hunt  # noqa: E402

P24 = dict(hunt.family("cheapest_hour", "cheapest_hour", "hours after local midnight", 1, 330, 0.5, "T", "L"), period=24)
P0 = {k: v for k, v in P24.items() if k != "period"}


def claim(values, P, first=2015):
    return hunt.test_claim({str(first + i): (v, 365) for i, v in enumerate(values)}, P, first + len(values))


def hours_of(days=40, a=23, b=1):
    rows, start = [], pd.Timestamp("2024-01-01 06:00", tz="UTC")
    for d in range(days):
        cheap = a if d % 2 == 0 else b
        for lh in range(24):
            rows.append({"hour": start + pd.Timedelta(days=d, hours=lh), "rt": 10.0 if lh == cheap else 30.0 + lh % 5, "lhour": lh,
                         "day": f"2024-{1 + d // 28:02d}-{1 + d % 28:02d}", "year": 2024})
    return pd.DataFrame(rows)


def run(g):
    import prices
    import prices_markets
    saved = prices.nodes
    prices.nodes = lambda in_dir=None: [("ercot_HB_TEST", "a test hub", "HB_TEST", g, "a table")]
    try:
        return [r["value"] for r in prices_markets.cheapest_hour(None)["rows"]]
    finally:
        prices.nodes = saved


class TheMean(unittest.TestCase):
    def test_night_hours_average_to_midnight(self):
        v = run(hours_of())
        self.assertEqual(len(v), 1)
        self.assertTrue(v[0] < 1e-6 or v[0] > 24 - 1e-6, v[0])

    def test_hours_that_do_not_wrap_are_their_mean(self):
        self.assertAlmostEqual(run(hours_of(a=9, b=11))[0], 10.0, places=6)

    def test_the_reproductions_say_the_same(self):
        import prices_markets
        with open(prices_markets.__file__, encoding="utf-8") as f:
            t = f.read()
        self.assertIn("np.arctan2(np.sin(a).mean(), np.cos(a).mean())", t)
        self.assertIn('"generate double measure = mod(atan2(s, c) * 24 / (2 * _pi), 24)"', t)
        self.assertNotIn("float(s['lhour'].mean())", t)
        self.assertEqual([x["name"] for x in prices_markets.CANDIDATES if x.get("period")], ["cheapest_hour"])


class TheWrapAtMidnight(unittest.TestCase):
    def test_from_23_5_to_0_5_is_one_hour(self):
        self.assertEqual(hunt.unwrapped([23.5, 0.5], 24), [23.5, 24.5])
        self.assertEqual(hunt.unwrapped([0.5, 23.5], 24), [0.5, -0.5])
        c = claim([23.5, 0.5], P24)
        self.assertAlmostEqual(c["change"], 1.0, places=12)
        self.assertEqual(c["direction"], "up")
        self.assertEqual((c["first"], c["last"]), (23.5, 0.5))          # the hours as measured are what is printed
        self.assertAlmostEqual(claim([23.5, 0.5], P0)["change"], -23.0, places=12)

    def test_a_run_across_midnight_is_tested_as_the_same_run_by_day(self):
        night = [(22.6 + 0.5 * i + (0.05 if i % 2 else -0.05)) % 24 for i in range(8)]
        day = [9.6 + 0.5 * i + (0.05 if i % 2 else -0.05) for i in range(8)]
        a, b = claim(night, P24), claim(day, P24)
        self.assertEqual([t["passed"] for t in a["tests"]], [t["passed"] for t in b["tests"]])
        self.assertTrue(a["passed"])
        for k in ("change", "strength", "typical_move", "p_trend"):
            self.assertAlmostEqual(a[k], b[k], places=3 if k == "strength" else 9)
        self.assertLess(a["p_trend"], 1e-6)
        self.assertLess(night[-1] - night[0], 0)                        # on the hours as they are printed the rise reads as a fall
        self.assertGreater(common.trend_p(range(8), night), 1e-3)
        self.assertEqual(a["shape"]["step_better"], b["shape"]["step_better"])
        self.assertEqual((a["direction"], claim(night, P0)["direction"]), ("up", "down"))   # with no period the same rise is tested as a fall

    def test_hours_that_never_cross_midnight_are_tested_as_before(self):
        v = [2.5, 4.1, 6.0, 7.2, 8.8, 9.9, 10.6]
        self.assertEqual(claim(v, P24), claim(v, P0))

    def test_a_measure_with_no_period_is_unchanged(self):
        v = [10.0, 80.0, 3.0, 95.0]
        c = claim(v, P0)
        self.assertEqual((c["first"], c["last"], c["change"], c["values"]), (10.0, 95.0, 85.0, v))

    def test_the_sentence_says_the_move_round_the_clock(self):
        P = builder.candidate("cheapest_hour", "prices", None, "hours after local midnight", 1, 330, 0.5, "T", "L", lambda w: f"the hour at {w}", "x", None)
        P["period"] = 24
        s = builder.sentence(P, "a hub", claim([23.5, 23.9, 0.5], P))
        self.assertIn("was 0.5 hours after local midnight in 2017, against 23.5 hours after local midnight in 2015", s)
        self.assertTrue(s.endswith(" Round the clock that is 1.0 hours later."), s)
        self.assertNotIn("Round the clock", builder.sentence({k: v for k, v in P.items() if k != "period"}, "a hub", claim([1.0, 2.0], P0)))

    def test_the_mirrors_read_the_same_line(self):
        values = [22.6, 23.2, 23.9, 0.3, 0.8]
        P = builder.candidate("cheapest_hour", "prices", None, "hours after local midnight", 1, 330, 0.5, "T", "L", lambda w: w, "x", None)
        P["period"] = 24
        series = {str(2020 + i): (v, 365) for i, v in enumerate(values)}
        c = hunt.test_claim(series, P, 2030)
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write(builder.csv_text(P, "r", "a hub", series, c, ["t"]))
            do, py = builder.mirrors(P, "r", c, "a.csv", "a.py")
            with open(os.path.join(d, "a.py"), "w", encoding="utf-8", newline="\n") as f:
                f.write(py)
            out = subprocess.run([sys.executable, "a.py", "a.csv"], cwd=d, capture_output=True, text=True).stdout
        change = float(out.splitlines()[0].rsplit("change ", 1)[1])
        self.assertTrue(math.isclose(change, c["change"], abs_tol=1e-9), out)
        self.assertTrue(math.isclose(change, 2.2, abs_tol=1e-9), out)
        self.assertIn("4 of 4 full years after 2020 on the claim's side: pass", out)
        self.assertIn("by full_year: replace value = value + 24 * ceil((value[_n - 1] - value) / 24 - 0.5) if _n > 1 & full_year == 1", do)
        self.assertLess(do.index("sort full_year year"), do.index("scalar first_value"))
        plain_do, plain_py = builder.mirrors({k: v for k, v in P.items() if k != "period"}, "r", c, "a.csv", "a.py")
        self.assertNotIn("ceil(", plain_do)
        self.assertNotIn("nearest the year before", plain_py)


if __name__ == "__main__":
    unittest.main()
