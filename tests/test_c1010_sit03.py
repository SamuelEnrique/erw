"""Chain 1010, item SIT-03 (lane "sit", session 49101): a shifting load spreads its energy over the day's other hours.

Energy Research Warehouse (ERW). "Your load" on /cost-of-power lets a load move a share of each day's energy out of the
day's dearest hours. Until this chain the energy was added to the same number of the day's cheapest hours alone, so the
load drew twice its size in them: a 100 MW load asked for a 200 MW connection, which the page did not say. Now the
load is off in the day's dearest hours (24 x share of them, the last in part) and draws the same energy in the day's
other hours at one level, 24 / (24 - hours off) times its average: 1.25 at the default 20 percent. The page says what
that asks: "needs a 125 MW connection to serve 100 MW on average".

The owner's list gives the test: no weight above 1.25; the last twelve months read 27.05 (ERCOT's North load zone, real
time, 20 percent, on the page's files of 26 December 2026; 25.05 before).

    python -m unittest tests.test_c1010_sit03 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
BUILT = "2026-12-26T15:39:23Z"
WORDS = "needs a 125 MW connection to serve 100 MW on average"
DAY = [5, 17, 3, 22, 9, 14, 1, 24, 11, 7, 19, 2, 13, 21, 6, 16, 10, 4, 23, 8, 18, 12, 20, 15]
SCRIPT = """
const L = await import('./lib/datacenter.ts');
const W = await import('./scripts/datacenter-ways.mjs');
const X = { run: 'shift', n: 0, pct: 0, shift: 20 };
const day = %s;
const p = [...day, ...day.map((v) => 100 - v), ...day];
const page = W.pageOf({ run: 'shift' });
const ruled = L.monthsRuled(page.files, page.x.region, page.x.buy, page.x, 'forecast');
const fore = L.monthsRuled(page.files, page.x.region, page.x.buy, page.x, 'hindsight');
let top = 0, days = 0, odd = 0;
for (const [y, ws] of ruled.weights) {
  const pr = ruled.prices.get(y);
  for (const v of ws) if (v > top) top = v;
  for (let d = 0; d + 24 <= ws.length; d += 24) {
    let s = 0, held = 0;
    for (let i = d; i < d + 24; i++) { s += ws[i]; if (pr[i] !== null) held++; }
    if (held < 24) continue;
    days++; if (Math.abs(s - 24) > 1e-9) odd++;
  }
}
const lf = L.lastTwelve(fore.months);
const fn = (name, ...a) => (typeof L[name] === 'function' ? L[name](...a) : null);
process.stdout.write(JSON.stringify({
  built: W.INDEX.built, x: page.x, w: L.weights(p, X), rw: L.ruleWeights([p.map((v) => 2 * v)], [p], X).w[0],
  half: L.weights(day, { ...X, shift: 50 }), none: L.weights(day, { ...X, shift: 0 }),
  top, days, odd, per: page.s12 ? page.s12.per : null, energy: page.s12 ? page.s12.energy : null, held: page.s12 ? page.s12.held : null,
  from: page.l12 ? page.l12[0].m : null, to: page.l12 ? page.l12[11].m : null, foreseen: lf ? L.span(lf).per : null,
  label: L.RUNS.shift, load: L.loadWords(page.x), rule: L.ruleWords(X),
  conn: fn('connectionWords', { mw: 100, shift: 20 }), conn250: fn('connectionWords', { mw: 250, shift: 20 }), conn50: fn('connectionWords', { mw: 100, shift: 50 }),
  level: fn('shiftOf', 20),
}));
""" % json.dumps(DAY)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "needs node and site/node_modules")
class TheShiftingLoad(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", SCRIPT], cwd=SITE, capture_output=True, text=True, timeout=600, encoding="utf-8")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.d = json.loads(r.stdout)

    def day(self, w, prices):
        """One made day: off in the four dearest hours, a fifth of the fifth, 1.25 in the nineteen others."""
        order = sorted(range(24), key=lambda i: -prices[i])
        for j, i in enumerate(order):
            want = 0 if j < 4 else 0.25 if j == 4 else 1.25
            self.assertAlmostEqual(w[i], want, places=12, msg=f"the {j + 1}th dearest hour")
        self.assertAlmostEqual(sum(w), 24, places=9)

    def test_a_made_day_is_off_in_its_dearest_hours_and_level_in_the_others(self):
        w = self.d["w"]
        self.day(w[0:24], DAY)
        self.day(w[24:48], [100 - v for v in DAY])
        self.day(w[48:72], DAY)

    def test_the_rule_does_the_same_by_the_day_ahead_order(self):
        rw = self.d["rw"]
        self.day(rw[0:24], DAY)
        self.day(rw[24:48], [100 - v for v in DAY])

    def test_no_weight_is_above_1_25(self):
        d = self.d
        self.assertLessEqual(max(d["w"]), 1.25 + 1e-12)
        self.assertLessEqual(max(d["rw"]), 1.25 + 1e-12)
        self.assertLessEqual(d["top"], 1.25 + 1e-12, "the page's own files, every year held")
        self.assertAlmostEqual(d["top"], 1.25, places=12)
        self.assertEqual(d["level"]["level"], 1.25)

    def test_every_whole_day_of_the_pages_files_keeps_its_energy(self):
        d = self.d
        self.assertGreater(d["days"], 3000)
        self.assertEqual(d["odd"], 0)
        self.assertAlmostEqual(d["energy"], d["held"], places=6, msg="the last twelve months: the same MWh as a flat load")

    def test_the_last_twelve_months_read_27_05(self):
        d = self.d
        self.assertEqual((d["x"]["grid"], d["x"]["region"], d["x"]["buy"], d["x"]["shift"]), ("ercot", "LZ_NORTH", "rt", 20))
        self.assertGreaterEqual(d["per"], d["foreseen"] - 1e-9, "the rule never beats the day's own best choice")
        if d["built"] != BUILT:
            self.skipTest(f"the page's files were built again ({d['built']}): the list's 27.05 is of the files of {BUILT}")
        self.assertEqual((d["from"], d["to"]), ("2025-12", "2026-11"))
        self.assertEqual(f"{d['per']:.2f}", "27.05")

    def test_half_the_day_asks_for_twice_the_load_and_none_for_no_more(self):
        d = self.d
        self.assertEqual(sorted(set(d["half"])), [0, 2])
        self.assertEqual(d["half"].count(0), 12)
        self.assertEqual(set(d["none"]), {1})
        self.assertEqual(d["conn50"], "needs a 200 MW connection to serve 100 MW on average")

    def test_the_page_says_what_the_level_asks_of_the_connection(self):
        d = self.d
        self.assertEqual(d["conn"], WORDS)
        self.assertEqual(d["conn250"], "needs a 312.5 MW connection to serve 250 MW on average")
        self.assertIn(WORDS, d["load"])
        page = src("site", "app", "cost-of-power", "page.tsx")
        self.assertIn("connectionWords(x)", page)
        self.assertIn("data-shift-connection", page)

    def test_no_word_says_the_energy_goes_to_the_cheapest_hours(self):
        d = self.d
        for k in ("label", "load", "rule"):
            self.assertNotIn("cheapest", d[k], k)
        self.assertIn("4.8 dearest day-ahead hours", d["rule"])
        self.assertIn("1.25 times its average", d["rule"])
        self.assertNotIn("moved to the day's cheapest hours", src("site", "app", "cost-of-power", "model.ts"))
        # a shifting load is off in whole hours now: no line may say it never is
        self.assertNotIn("no hour is off", src("site", "app", "cost-of-power", "LoadScenarios.tsx"))
        self.assertNotIn("never off for a whole hour", src("site", "app", "cost-of-power", "tables.csv", "route.ts"))

    def test_the_method_notes_state_the_rule(self):
        cost, alg = src("docs", "methods", "datacenter_cost.md"), src("docs", "methods", "datacenter_pays_algorithm.md")
        self.assertIn(WORDS, cost)
        self.assertNotIn("its cheapest day-ahead hours", cost)
        self.assertNotIn("never off for a whole hour", cost)
        self.assertIn("24 / (24 - h)", alg)
        self.assertNotIn("rises by 1 in the same number of cheapest ones", alg)
        self.assertIn("27.05", alg)
        for name, text in (("datacenter_cost.md", cost), ("datacenter_pays_algorithm.md", alg)):
            self.assertNotIn(chr(0x2014), text, name)


if __name__ == "__main__":
    unittest.main()
