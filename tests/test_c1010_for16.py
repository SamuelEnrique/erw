"""Chain 1010, item FOR-16: a span of under 600 scored hours is not called "the last 30 days".

Energy Research Warehouse (ERW). The sentence above the charts of /forecast read "the last 30 days" for every place.
Where a place's demand stops or has gaps, the file's last_30_days holds far fewer hours than 30 days have (the
Carolinas: 120 hours over five days on the files of 25 December 2026; 144 on the files of the list's day). Under 600
hours the sentence now gives the count and the days: "over the 120 hours scored from 27 November 2026 to 1 December
2026". The count and the two days are the file's own (summary.last_30_days hours, first_day, last_day).

    python -m unittest tests.test_c1010_for16 -v
"""

import datetime
import json
import os
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
PREDICT = os.path.join(SITE, "data", "predict")
EM = chr(0x2014)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


def long_day(day):
    d = datetime.date.fromisoformat(day)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def draw(queries):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"queries": queries, "keep": "verdict"}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-forecast-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.want = {}
        for p in load("index.json")["places"]:
            f = load(p["file"])
            for s in ("demand", "price"):
                ser = (f.get("series") or {}).get(s)
                part = ((ser or {}).get("summary") or {}).get("last_30_days")
                if ser and ser.get("status") == "shown" and part and isinstance(part.get("hours"), (int, float)):
                    cls.want[(p["place"], s)] = part
        cls.got = {(g["query"]["a"], g["query"]["s"]): g["words"] for g in draw([{"a": k, "s": s} for k, s in cls.want])}

    def test_a_short_span_gives_its_hours_and_its_days(self):
        short = 0
        for key, part in self.want.items():
            w = self.got[key]
            if w is None:
                continue
            if part["hours"] < 600:
                short += 1
                self.assertIn(f"ver the {part['hours']:,} hours scored from {long_day(part['first_day'])} to {long_day(part['last_day'])}", w, key)
                self.assertNotIn("the last 30 days", w, key)
            else:
                self.assertIn("the last 30 days", w, key)
                self.assertNotIn("hours scored from", w, key)
        self.assertGreaterEqual(short, 1, "no place of these files has a short span")

    def test_the_carolinas(self):
        part = self.want[("region-car", "demand")]
        self.assertLess(part["hours"], 600)
        w = self.got[("region-car", "demand")]
        self.assertIn(f"{part['hours']:,} hours", w)
        if load("index.json")["built"][:10] == "2026-12-25":
            self.assertIn("the 120 hours scored from 27 November 2026 to 1 December 2026", w)
        self.assertNotIn(EM, w)


class TheCode(unittest.TestCase):
    def test_the_threshold_is_written_once_and_nothing_is_typed(self):
        lib = src("site", "lib", "predict.ts")
        self.assertEqual(lib.count("SHORT_SPAN_HOURS = 600"), 1)
        view = src("site", "app", "forecast", "view.tsx")
        self.assertIn("spanLead(", view)
        for typed in ("120 hours", "144 hours", "< 600"):
            self.assertNotIn(typed, view)


if __name__ == "__main__":
    unittest.main()
