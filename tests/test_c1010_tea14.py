"""Chain 1010, item TEA-14 (session 49101): "When the grid broke" question 3 names its two baseline days.

Energy Research Warehouse (ERW). The question asks how far PJM's highest hour of Winter Storm Elliott stood "above the
same weekdays of 2021 and 2020" and answers 41.76 percent for 23 December 2022. An event's baseline is the same weekday
364 and 728 days earlier. For 23 December 2022 those are 24 December 2021 and 25 December 2020: Christmas Eve and
Christmas Day, when demand is low. The page did not say so.

Now a step gives the two days, and the closing sentence adds "The two baseline days are 24 December 2021 and 25
December 2020, when offices and factories were shut." The days are worked out from the peak day, not typed.

    python -m unittest tests.test_c1010_tea14 -v
"""

import datetime
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA14(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        p = src("site", "lib", "problems.ts")
        cls.p = p
        cls.c3 = p[p.index('const pj = await ev("elliott_2022", "eia930:PJM", "demand_max_mw");'):p.index('const e23 = await ev("ercot_heat_2023", "ercot:HB_HUBAVG", "rt_max");')]

    def test_the_sentence(self):
        self.assertIn('The two baseline days are ${dateWords(pBase[0])} and ${dateWords(pBase[1])}${pShut ? ", when offices and factories were shut" : ""}.`', self.c3)
        self.assertIn("Winter peaks can rival summer ones when a cold snap meets electric heating and failing plants. The two baseline days are", self.c3)
        self.assertIn("[`The baseline of ${day(ptop.ts_utc)} is the same weekday 364 and 728 days earlier: ${pBase[0]} and ${pBase[1]}.`]", self.c3)

    def test_the_days_are_worked_out(self):
        self.assertIn("const pBase = [364, 728].map((n) => backDay(day(ptop.ts_utc), n));", self.c3)
        self.assertIn('const pShut = pBase.every((d) => d.slice(5) === "12-24" || d.slice(5) === "12-25");', self.c3)
        # the offsets are the event's own
        el = json.loads(src("site", "data", "regions", "events", "elliott_2022.json"))
        self.assertEqual(el["baseline_offsets_days"], [364, 728])
        # and for the day the method note names as PJM's peak, they are the two days of the sentence
        peak = datetime.date(2022, 12, 23)
        self.assertEqual([(peak - datetime.timedelta(days=n)).isoformat() for n in (364, 728)], ["2021-12-24", "2020-12-25"])
        self.assertEqual({(peak - datetime.timedelta(days=n)).weekday() for n in (0, 364, 728)}, {peak.weekday()})   # the same weekday
        row = next(ln for ln in src("docs", "methods", "problem_sets.md").split("\n") if ln.startswith("| C3 |"))
        self.assertIn("for 23 December 2022 they are 24 December 2021 and 25 December 2020, when offices and factories were shut", row)

    def test_the_replication_checks_the_days(self):
        rep = src("replication", "problem_sets", "replicate.py")
        self.assertIn('o.words["c3"] += [day_of(ptop)] + [(date.fromisoformat(day_of(ptop)) - timedelta(days=n)).isoformat() for n in (364, 728)]', rep)

    def test_it_is_drawn(self):
        page = src("site", "app", "learn", "problems", "[slug]", "page.tsx")
        self.assertIn("Why it matters: {q.why}", page)
        self.assertIn("{q.steps.map((s, i) => <li key={i}><Parts parts={s} /></li>)}", page)
        self.assertNotIn(chr(0x2014), self.p)


if __name__ == "__main__":
    unittest.main()
