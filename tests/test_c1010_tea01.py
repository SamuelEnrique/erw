"""Chain 1010, item TEA-01 (session 49101): three battery questions add the thirty latest days and name them.

Energy Research Warehouse (ERW). /learn/problems compared one day with one day: "Know your grid" question 3 took "the
latest day both are held" for the batteries of ERCOT and CAISO, question 5 one day of ERCOT's batteries against one day
of its demand, and "Storage and taxes" question 1 added seven days. One day of batteries is an odd day as often as not.

Now each adds the thirty latest days and names the first and the last:
  A3  "Over the thirty latest days both are held (<first> to <last>), how many MWh did batteries discharge ..."
  A5  "... over the thirty latest days in a row that are held whole (<first> to <last>, Central time) ..."
  D1  "Over the thirty latest days held (<first> to <last>) ..."
With fewer held, each says how many. The days are chosen in site/lib/problemdays.ts, and the replication
(replication/problem_sets/replicate.py) chooses them the same way. Every figure is a sum over one unbroken range, the
check key scripts/check-values.mjs adds again from the live set.

The replication's kept reads are of 16 November 2026: they are recorded again at the end of the group, as the owner's
list orders, and tests/test_session7534_problem_sets.py's two tests of the kept figures wait for that.

    python -m unittest tests.test_c1010_tea01 -v
"""

import importlib.util
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def replicate():
    spec = importlib.util.spec_from_file_location("ps_replicate", os.path.join(ROOT, "replication", "problem_sets", "replicate.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def days(first, n):
    import datetime as dt
    d = dt.date.fromisoformat(first)
    return [(d + dt.timedelta(days=i)).isoformat() for i in range(n)]


class TheDays(unittest.TestCase):
    def test_the_sites_choice(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or site/node_modules is not on this machine")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-c1010-tea01.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        self.assertIn("ok: test-c1010-tea01", r.stdout)

    def test_the_replication_chooses_the_same_days(self):
        m = replicate()
        forty = days("2026-11-15", 40)
        no_tenth = [d for d in forty if d != "2026-12-10"]
        self.assertEqual(m.day_count(30), "thirty")
        both = m.latest_common_days(forty, forty)
        self.assertEqual((len(both), both[0], both[-1]), (30, "2026-11-25", "2026-12-24"))
        self.assertEqual(m.latest_common_days(no_tenth, no_tenth)[0], "2026-11-24")
        one = m.latest_common_days(forty, no_tenth)
        self.assertEqual((len(one), one[0], one[-1]), (14, "2026-12-11", "2026-12-24"))
        self.assertEqual(m.latest_common_days(forty, []), [])
        self.assertEqual(len(m.latest_run(forty)), 30)
        self.assertEqual(m.latest_run(no_tenth), days("2026-12-11", 14))
        self.assertEqual(m.latest_run([]), [])


class TheQuestions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = src("site", "lib", "problems.ts")

    def block(self, qid, n=3200):
        at = self.p.index(f'id: "{qid}"')
        return self.p[at - 2600:at + n]

    def test_a3_adds_the_days_both_hold_and_names_them(self):
        b = self.block("a3")
        self.assertIn("const d30 = latestCommonDays(daysOf(E), daysOf(\"caiso:ISO\"));", b)
        self.assertIn("q: `Over the ${n30} latest days both are held (${d30[0]} to ${d30.at(-1)}), how many MWh did batteries discharge in ERCOT and in CAISO?", b)
        self.assertIn("k: `series_sum|${S}|mwh_discharged|${from}|${to}|${e}`", b)
        self.assertNotIn('q: "On the latest day both are held, how many MWh did batteries discharge', self.p)
        self.assertIn("const LOOK = 75 * DAY;", self.p)

    def test_a5_adds_a_run_of_whole_days(self):
        b = self.block("a5")
        self.assertIn("const r5 = latestRun(eDays.filter((d) => localDay(d).whole));", b)
        self.assertIn("over the ${n5} latest days in a row that are held whole (${first} to ${last}, Central time)", b)
        self.assertIn("q: `What share of ERCOT's demand ${asked} did its batteries' discharge equal?`", b)
        self.assertIn("Not held yet: no day of the batteries' table has every hour of ERCOT's demand in the live set.", b)    # kept

    def test_d1_adds_thirty_days(self):
        d = self.p[self.p.index("async function setD()"):self.p.index('id: "d1"') + 1500]
        self.assertIn("since: iso(Date.now() - 75 * DAY)", d)
        self.assertIn("const last7 = latestDays(days);", d)
        self.assertIn("const howMany = dayCount(last7.length);", d)
        self.assertIn("Over the ${howMany} latest days held (${last7[0]} to ${last7.at(-1)})", d)
        self.assertIn("so thirty days are fairer", d)
        self.assertNotIn("days.slice(-7)", self.p)

    def test_the_decisions_and_the_note_say_thirty(self):
        dec = src("site", "app", "learn", "problems", "Decisions.tsx")
        self.assertIn("Question 1 adds the thirty latest days the daily cycle table holds for ERCOT in the last 75 days", dec)
        self.assertIn("Know your grid's question 3 adds the thirty latest days both grids hold in the last 75 days and names the first and the last", dec)
        self.assertIn("the latest run of up to thirty days in a row that the batteries' table holds", dec)
        note = src("docs", "methods", "problem_sets.md")
        self.assertIn("| A3 | `storage_daily_cycle` | The thirty latest days both ERCOT", note)
        self.assertIn("| A5 | `storage_daily_cycle`, `eia930_all_demand` | The latest run of up to thirty days in a row", note)
        self.assertIn("| D1 | `storage_daily_cycle` | The thirty latest days ERCOT holds in the last 75 days", note)
        self.assertNotIn("| `seven-days` | D1's week | the seven latest days held in 45 days |", note)
        for text in (dec, note, src("site", "lib", "problemdays.ts")):
            self.assertNotIn(chr(0x2014), text)

    def test_the_replication_follows(self):
        r = src("replication", "problem_sets", "replicate.py")
        self.assertIn("d30 = latest_common_days(map(day_of, dis[E]), map(day_of, dis[\"caiso:ISO\"]))", r)
        self.assertIn("r5 = latest_run(d for d in e_days if local_day(d)[2])", r)
        self.assertIn("last7 = days[-THIRTY:]", r)


if __name__ == "__main__":
    unittest.main()
