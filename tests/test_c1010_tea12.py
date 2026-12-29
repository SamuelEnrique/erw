"""Chain 1010, item TEA-12 (session 49101): "Networks and money" question 5 names its normal days.

Energy Research Warehouse (ERW). The question set a solar plant's money over Winter Storm Uri "against as many normal
days before the storm". The days it is set against are not days before the storm: they are the same dates (7 to 24
February) of 2019 and 2020, the baseline days of the event, 18 of each year in site/data/merchant_snapshot.json.

Now the question reads "against as many normal days: the average of the same dates in 2019 and 2020", and the step that
forms the normal day says the same. The years are read from the snapshot, not typed. The figures and their keys stay.

    python -m unittest tests.test_c1010_tea12 -v
"""

import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA12(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = src("site", "lib", "problems.ts")
        cls.p = p
        cls.e5 = p[p.index('const ev = "uri_2021";'):p.index("// session 3650: the worked example, question 3's method on the held month before")]

    def test_the_question_names_the_days(self):
        self.assertIn("hub average earn, against as many normal days: ${sameDates}?`", self.e5)
        self.assertIn("const sameDates = `the average of the same dates in ${", self.e5)
        self.assertNotIn("normal days before the storm", self.p)
        self.assertIn("[`A normal day: ${sameDates}, the baseline days of the same event: `, baseDay,", self.e5)

    def test_the_years_are_read_from_the_snapshot(self):
        self.assertIn("const baseYears = [...new Set((M.isos[sol.iso].stress?.[ev]?.days ?? []).filter((d) => !d.window).map((d) => d.day.slice(0, 4)))].sort();", self.e5)
        days = json.loads(src("site", "data", "merchant_snapshot.json"))["isos"]["ercot"]["stress"]["uri_2021"]["days"]
        base = [d["day"] for d in days if not d["window"]]
        storm = [d["day"] for d in days if d["window"]]
        self.assertEqual(sorted({d[:4] for d in base}), ["2019", "2020"])               # so the words read "in 2019 and 2020"
        # the same dates: each baseline year holds the storm's own month-days
        for year in ("2019", "2020"):
            self.assertEqual(sorted(d[5:] for d in base if d.startswith(year)), sorted(d[5:] for d in storm))

    def test_the_figures_and_the_ruled_words_stay(self):
        self.assertIn('mrs("base_window", st.baseMean * st.days, "USD")', self.e5)
        self.assertIn("against as many normal days", self.e5)                              # ruling 6a's words (tests/test_session288.py)
        self.assertIn("the average of the same dates in 2019 and 2020 for Uri", src("docs", "methods", "problem_sets.md"))
        self.assertNotIn(chr(0x2014), self.p)


if __name__ == "__main__":
    unittest.main()
