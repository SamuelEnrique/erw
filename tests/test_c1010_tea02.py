"""Chain 1010, item TEA-02 (session 49101): "Know your grid" questions 1 and 2 ask of ERCOT and SPP.

Energy Research Warehouse (ERW). Questions 1 and 2 (the highest hour of demand, and the share of generation from
natural gas, on the newest UTC day held in full) asked of ERCOT and CAISO. A UTC day ends at 4 p.m. or 5 p.m. in
California, in the middle of its evening peak, and at 6 p.m. or 7 p.m. in Texas: the two grids' "day" was not the same
stretch of their own day. ERCOT and SPP both run on Central time, so one UTC day cuts both at the same local hour.

Now questions 1 and 2 and the worked example ask of ERCOT and SPP (eia930:SWPP); questions 3 and 4 still set ERCOT
beside CAISO. The pair is named once, in site/lib/gridday.ts, which scripts/check-values.mjs reads for the day's check.

    python -m unittest tests.test_c1010_tea02 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA02(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = src("site", "lib", "problems.ts")
        cls.a = cls.p[cls.p.index("async function setA()"):cls.p.index("// ---------------------------------------------------------------- set B")]

    def test_the_pair_is_named_once_and_read_by_the_page(self):
        self.assertIn('entities: ["eia930:ERCO", "eia930:SWPP"],', src("site", "lib", "gridday.ts"))
        self.assertIn("SP = KNOW_YOUR_GRID.entities[1];", self.a)
        self.assertIn('const dem = await series(D, { variable: "demand_mw", entities: [E, SP], since });', self.a)
        self.assertEqual(self.a.count("entities: [E, SP], since"), 3)          # demand, and the two generation variables

    def test_question_one_and_two_and_the_example_ask_of_spp(self):
        a1 = self.a[self.a.index('id: "a1"'):self.a.index('id: "a2"')]
        self.assertIn("what was the highest hour of demand in ERCOT and in SPP? ERCOT's peak was how many times SPP's?", a1)
        self.assertIn("Both operators run on Central time, so the UTC day cuts both grids at the same local hour.", a1)
        self.assertNotIn("CAISO", a1.split("// session 46")[0])
        a2 = self.a[self.a.index('id: "a2"'):self.a.index('id: "a3"')]
        self.assertIn("what share of ERCOT's and of SPP's net generation came from natural gas?", a2)
        self.assertIn('["SPP: ", gC, " from gas of ", tC, " in all: ", calc("pct", gC, tC, "%"), "."]', a2)
        self.assertNotIn('"CAISO', a2[:a2.index("why:")])
        ax = self.a[self.a.index('id: "ax"'):]
        self.assertIn("what was the highest hour of demand in ERCOT and in SPP, and ERCOT's peak was how many times SPP's?", ax)
        self.assertNotIn("CAISO", ax)
        self.assertIn("const pE = peak(E), pC = peak(SP);", self.a)
        self.assertIn("const xE = peakOn(E), xC = peakOn(SP);", self.a)

    def test_questions_three_and_four_still_set_ercot_beside_caiso(self):
        a3 = self.a[self.a.index('id: "a3"'):self.a.index('id: "a5"')]
        self.assertIn("how many MWh did batteries discharge in ERCOT and in CAISO?", a3)
        self.assertIn("what was the carbon intensity of generation in ERCOT and in CAISO", a3)

    def test_the_note_the_decisions_and_the_replication_follow(self):
        note = src("docs", "methods", "problem_sets.md")
        self.assertIn("(24 hours, ERCOT and SPP, demand and both generation variables): each grid's highest hour, ERCOT's over SPP's.", note)
        self.assertIn("| A2 | `eia930_all_generation` | The same day, ERCOT and SPP:", note)
        self.assertIn("for ERCOT and SPP: both operators run on Central time", src("site", "app", "learn", "problems", "Decisions.tsx"))
        r = src("replication", "problem_sets", "replicate.py")
        self.assertIn('E, CA, SP = "eia930:ERCO", "eia930:CISO", "eia930:SWPP"', r)
        self.assertIn('o.calc("ratio", pk[E], pk[SP])', r)
        self.assertIn('o.calc("ratio", xp[E], xp[SP])', r)
        self.assertIn('ci = {e: C.get(e, "intensity_generation") for e in (E, CA)}', r)        # question 4 is left
        for text in (note, self.p, src("site", "lib", "gridday.ts")):
            self.assertNotIn(chr(0x2014), text)

    def test_the_days_rule_takes_the_new_pair(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or site/node_modules is not on this machine")
        code = ("const G = await import('./lib/gridday.ts');"
                "const hours = (e, v, d, n) => Array.from({ length: n }, (_, h) => ({ entity: e, variable: v, ts_utc: `${d}T${String(h).padStart(2, '0')}:00:00Z` }));"
                "const E = G.KNOW_YOUR_GRID.entities;"
                "const rows = [...hours(E[0], 'demand_mw', '2026-12-27', 24), ...hours(E[1], 'demand_mw', '2026-12-27', 24),"
                " ...hours(E[0], 'demand_mw', '2026-12-28', 24), ...hours(E[1], 'demand_mw', '2026-12-28', 23),"
                " ...hours('eia930:CISO', 'demand_mw', '2026-12-28', 24)];"
                "console.log(JSON.stringify({ E, d: G.newestCommonFullDay([{ table: 't', variables: ['demand_mw'], rows }], E) }));")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        out = re.search(r"\{.*\}", r.stdout).group(0)
        # SPP lacks an hour of the 28th, so the day is the 27th, whatever California holds
        self.assertEqual(out, '{"E":["eia930:ERCO","eia930:SWPP"],"d":"2026-12-27"}')


if __name__ == "__main__":
    unittest.main()
