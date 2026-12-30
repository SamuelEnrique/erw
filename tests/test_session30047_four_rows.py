"""Session 30047 (chain 970, rows C990-49, 51, 52 and 53): the battery's first sentence says it is a model's run, California's few newest
requests are explained on the map, the queue page leads with the newest year's wait, and a region with too few hours gives no total."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def node(js):
    r = subprocess.run([shutil.which("node"), "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"),
                       capture_output=True, text=True, encoding="utf-8", timeout=120)
    if r.returncode:
        raise AssertionError(r.stderr[-800:])
    return json.loads(r.stdout.strip().splitlines()[-1])


class TheWords(unittest.TestCase):
    def test_the_battery_would_have_earned(self):
        s = src("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertEqual(s.count("battery in {gridName} would have earned USD"), 2)
        self.assertNotIn("battery in {gridName} earned USD", s)
        self.assertIn('x.strat === "foresight" ? "with perfect foresight of prices" : "on a schedule set by the day-ahead prices"', s)

    def test_california_is_explained_in_the_explorers_words(self):
        self.assertIn("  caiso: EXPLORER.caiso,", src("site", "app", "map", "QueuesView.tsx"))


@unittest.skipUnless(shutil.which("node"), "node is not on this machine")
class TheRules(unittest.TestCase):
    def test_the_newest_wait_needs_thirty_requests_in_the_last_year(self):
        with open(os.path.join(ROOT, "site", "data", "queues.json"), encoding="utf-8") as f:
            q = json.load(f)
        got = node("const q = await import('./lib/queues.ts'); const { readFileSync } = await import('node:fs'); const f = JSON.parse(readFileSync('data/queues.json','utf8'));"
                   "console.log(JSON.stringify(Object.fromEntries(Object.entries(f.views).map(([k, v]) => [k, q.newestWait(v, f.last_year)?.on_requests_dated ?? null]))));")
        for k, v in q["views"].items():
            on = v["on"].get(str(q["last_year"]))
            want = on["on_requests_dated"] if on and on["on_requests_dated"] >= 30 else None
            self.assertEqual(got[k], want, k)
        self.assertIsNotNone(got["us|all"])

    def test_a_region_with_two_days_of_ninety_two_has_no_total(self):
        got = node("const c = await import('./lib/countryfiles.ts'); const { readFileSync } = await import('node:fs');"
                   "const f = (e) => c.summarize(JSON.parse(readFileSync(`data/regions/events/${e}.json`,'utf8')));"
                   "console.log(JSON.stringify([f('covid_2020').filter((r) => r.short).map((r) => r.code), f('elliott_2022').filter((r) => r.short).map((r) => r.code), c.reached(f('uri_2021')).some((r) => r.code === 'SW')]));")
        self.assertIn("NW", got[0])
        self.assertNotIn("CAR", got[0])
        self.assertEqual(got[1], [])
        self.assertFalse(got[2])


if __name__ == "__main__":
    unittest.main()
