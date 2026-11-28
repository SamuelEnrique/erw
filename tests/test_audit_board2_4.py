"""Second audit of the price board, finding 4 (session 11411, docs/reviews/board-model-audit-2026-11-28.md): the implied
heat rate rows' interval words (the "Interval:" line of the name's hover) were the fuels' default, STEP_BASIS["D"]: "A
daily value as the publisher reports it, dated its trading or operating day (a fuel or a rate has no weekend or
holiday value)". The heat rate is the board's own ratio of the hub's day-ahead mean over Henry Hub, and has a value on
weekends and holidays: on the file of 28 November 2026 its newest is Saturday 21 November, on Tuesday 17 November's gas.

1. The measured fact, on the file. Passes on main (on the file of 28 November; skipped on another).
2. The fix on this branch, words only (the builder's): the heat rows carry HEAT_BASIS. It reaches the page at the data
   machine's next build. Fails on main. No figure moves."""
import datetime as dt
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DERIVED = os.path.join(ROOT, "warehouse", "derived")
SITE = os.path.join(ROOT, "site")
BUILT = "2026-11-28T03:44:37Z"


def builder():
    if DERIVED not in sys.path:
        sys.path.insert(0, DERIVED)
    import board_page  # noqa: E402
    return board_page


class HeatRateIntervalWords(unittest.TestCase):
    def test_the_heat_rows_hold_weekend_values_under_words_that_say_none(self):
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        if b["built"] != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {b['built']}")
        heat = [r for r in b["rows"] if r["id"].endswith("-heat") and r.get("status") == "ok"]
        self.assertEqual(len(heat), 3)
        for r in heat:
            self.assertIn("no weekend or holiday value", r["basis"])
            self.assertEqual(dt.date.fromisoformat(r["last"]["t"][:10]).weekday(), 5)        # Saturday 21 November
            self.assertEqual(r["inputs"]["gas_t"], "2026-11-17")
            with open(os.path.join(SITE, "public", "board", "s", r["id"] + ".json"), encoding="utf-8") as f:
                s = json.load(f)
            t0 = dt.date.fromisoformat(s["t0"][:10])
            weekend = sum(1 for d in s["d"] if (t0 + dt.timedelta(days=d)).weekday() >= 5)
            self.assertGreater(weekend, 100, r["id"])

    def test_the_builder_gives_the_heat_rows_their_own_words(self):
        bp = builder()
        self.assertTrue(hasattr(bp, "HEAT_BASIS"))
        self.assertIn("not a published value", bp.HEAT_BASIS)
        self.assertIn("a value on weekends and holidays", bp.HEAT_BASIS)
        self.assertNotIn("as the publisher reports it", bp.HEAT_BASIS)
        with open(os.path.join(DERIVED, "board_page.py"), encoding="utf-8") as f:
            src = f.read()
        heat_add = src.split('f"{entity}|heat"', 1)[1].split("\n        b.add(", 1)[0]
        self.assertIn("basis=HEAT_BASIS", heat_add)
        with open(os.path.join(ROOT, "docs", "methods", "price_board.md"), encoding="utf-8") as f:
            self.assertIn("Its interval words (`HEAT_BASIS`, session 11411", f.read())


if __name__ == "__main__":
    unittest.main()
