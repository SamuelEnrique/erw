"""Chain 1010, item FOR-21: the demand forecast's hours are 25 to 48 hours after the last hour it reads.

Energy Research Warehouse (ERW). The method note and the review of the ground said "28 to 52 hours". The forecast for
a place's day T reads the place's demand through the hour starting 23:00 local on day T-2, and day T's hours start at
00:00 and 23:00 local: 25 and 48 hours later, in every clock. The test works the two figures out from the rule and
again from every place file whose forecast is the day-ahead one (horizon_days 2): the hours from inputs_through_utc to
the first and the last hour forecast.

    python -m unittest tests.test_c1010_for21 -v
"""

import datetime as dt
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PREDICT = os.path.join(ROOT, "site", "data", "predict")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def utc(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def ranges():
    """(place, first, last): the hours from the last hour read to the first and the last hour forecast."""
    with open(os.path.join(PREDICT, "index.json"), encoding="utf-8") as f:
        index = json.load(f)
    out = []
    for p in index["places"]:
        with open(os.path.join(PREDICT, p["file"]), encoding="utf-8") as f:
            ser = (json.load(f).get("series") or {}).get("demand") or {}
        rows, cols = ser.get("tomorrow") or [], ser.get("tomorrow_columns") or []
        if ser.get("status") != "shown" or ser.get("horizon_days") != 2 or not rows or not ser.get("inputs_through_utc"):
            continue
        at = cols.index("ts_utc")
        read = utc(ser["inputs_through_utc"])
        hours = sorted((utc(r[at]) - read).total_seconds() / 3600 for r in rows)
        out.append((p["place"], hours[0], hours[-1], len(rows)))
    return out


class TheRule(unittest.TestCase):
    def test_from_the_rule(self):
        # the last hour read starts 23:00 local on day T-2; day T's hours start 00:00 to 23:00 local
        read = dt.datetime(2026, 12, 24, 23)
        day = [dt.datetime(2026, 12, 26, h) for h in range(24)]
        hours = [(h - read).total_seconds() / 3600 for h in day]
        self.assertEqual((min(hours), max(hours)), (25.0, 48.0))

    def test_from_the_files(self):
        got = ranges()
        self.assertGreaterEqual(len(got), 30, "too few places hold a day-ahead forecast to check")
        for place, first, last, n in got:
            self.assertEqual(n, 24, place)
            self.assertEqual((first, last), (25.0, 48.0), place)


class TheWords(unittest.TestCase):
    def test_the_method_note(self):
        note = src("docs", "methods", "predict.md")
        self.assertIn("the forecast's hours are 25 to 48 hours after its last hour read", note)
        self.assertNotIn("28 to 52 hours", note)

    def test_the_review_of_the_ground(self):
        review = src("docs", "reviews", "predict-ground-2026-11-26.md")
        self.assertIn("25 to 48 hours", review)
        self.assertNotIn("28 and 52 hours", review)
        self.assertNotIn("28 to 52 hours", review)


if __name__ == "__main__":
    unittest.main()
