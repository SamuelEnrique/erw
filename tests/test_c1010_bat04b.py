"""Chain 1010, item BAT-04, its second commit (lane gen): the storm days solved again under the cap of 2022.

Energy Research Warehouse (ERW). The first commit (f3379f6391, tests/test_c1010_bat04.py) named the two caps and said
the page gave no figure for a week under the lower one: "the model was not solved again on capped prices". The owner's
list asks that a repeat of the storm be held to the cap. This commit solves the storm window again with the model's own
day solver, every hour's energy price and every reserve's price held to USD 5,000, and the page says the two sums
beside the stress test's repeats: for the 4-hour battery with perfect foresight USD 1,274 per kW, not 3,106.

The list's own figure, USD 936 per kW under a cap that falls to 2,000 after twelve hours, could not be worked out again
(docs/methods/battery_stack.md lists the readings tried), so the test also holds that neither 936 nor the 2,000 is
drawn and that the repeats are not changed.

  1. the page file: six batteries, each capped sum smaller than its as-cleared sum, the cap the storm file's own;
  2. the page's function and sentence (node, without a build; skipped where the site's packages are absent);
  3. where the tables are on the machine (warehouse/output, or the folder ERW_TABLES_DIR names): the as-cleared sums are
     the stress table's own rows for the window, and one battery is solved again and equals the file;
  4. the solver on a made-up day: holding prices to a cap never raises the day's income;
  5. the words: the stress box draws the sentence, the note says what was and was not reproduced.

    python -m unittest tests.test_c1010_bat04b -v
"""

import csv
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
STRESS = os.path.join(TABLES, "battery_stack_stress_daily.csv")
NEEDED = ("ercot_as_prices.csv", "iso_rtm_hub_prices.csv", "ercot_all_hub_prices_history.csv")
EM = chr(0x2014)
FILES = ["site/app/cost-of-power/battery/Storm.tsx", "site/lib/battery/storm.ts", "site/data/battery_storm_capped.json",
         "warehouse/derived/battery_storm_capped.py", "tests/test_c1010_bat04b.py", "docs/methods/battery_stack.md"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def capped_file():
    return json.loads(src("site", "data", "battery_storm_capped.json"))


class TheFile(unittest.TestCase):
    def test_six_batteries_each_smaller_under_the_cap(self):
        d = capped_file()
        storm = json.loads(src("site", "data", "battery_storm_reserve.json"))
        self.assertEqual((d["event"], d["from"], d["to"], d["unit"]), ("uri_2021", "2021-02-07", "2021-02-24", "USD/MW"))
        self.assertEqual(d["cap_usd_per_mwh"], storm["cap_since_usd_per_mwh"])
        self.assertEqual(d["cap_since_day"], storm["cap_since_day"])
        self.assertEqual(sorted(d["cases"]), sorted(f"{s}_{h}h" for s in ("foresight", "dayahead") for h in (2, 4, 8)))
        for k, c in d["cases"].items():
            self.assertEqual(c["days"], 18, k)
            self.assertTrue(0 < c["capped"] < c["as_cleared"], k)
        for s in ("foresight", "dayahead"):       # more hours of storage never earn less, capped or not
            for f in ("as_cleared", "capped"):
                self.assertTrue(d["cases"][f"{s}_2h"][f] <= d["cases"][f"{s}_4h"][f] <= d["cases"][f"{s}_8h"][f], (s, f))

    def test_the_default_battery(self):
        c = capped_file()["cases"]["foresight_4h"]
        self.assertEqual(f"{c['capped'] / 1000:,.0f}", "1,274")       # chain 1003's "at most about 1,274 per kW"
        self.assertEqual(f"{c['as_cleared'] / 1000:,.0f}", "3,106")


class TheSolver(unittest.TestCase):
    def test_a_cap_never_raises_a_days_income(self):
        import battery_stack as bs
        import battery_storm_capped as bc
        import numpy as np
        energy = [30.0] * 6 + [20.0] * 6 + [9000.0] * 6 + [40.0] * 6          # a made-up day, used only to test the solver
        reserve = [[5.0] * 12 + [12000.0] * 6 + [5.0] * 6]
        spec = ((True, 1.0),)
        free = bs.solve_day(np.array(energy), [np.array(r) for r in reserve], spec, 4)["total"]
        low = bs.solve_day(np.array(bc.held(energy, 5000)), [np.array(bc.held(r, 5000)) for r in reserve], spec, 4)["total"]
        self.assertTrue(0 < low < free, (low, free))
        self.assertEqual(bc.held([1.0, 5000.0, 5000.01, 25674.3], 5000), [1.0, 5000.0, 5000.0, 5000.0])


@unittest.skipUnless(os.path.exists(STRESS), "battery_stack_stress_daily is not on this machine")
class OnTheStressTable(unittest.TestCase):
    def test_the_as_cleared_sums_are_the_stress_tables(self):
        d = capped_file()
        sums = {}
        with open(STRESS, encoding="utf-8", newline="") as f:
            rows = csv.DictReader(line for line in f if not line.startswith("#"))
            for r in rows:
                if r["entity"] == "ercot:HB_HUBAVG" and r["event"] == d["event"] and r["x_metric"] == "revenue_total_usd_per_mw":
                    k = f"{r['x_strategy']}_{r['x_duration_hours']}h"
                    sums.setdefault(k, []).append(float(r["value"]))
        for k, c in d["cases"].items():
            self.assertEqual(len(sums[k]), c["days"], k)
            self.assertAlmostEqual(sum(sums[k]), c["as_cleared"], delta=0.5, msg=k)   # the table's rows carry four decimals


@unittest.skipUnless(all(os.path.exists(os.path.join(TABLES, n)) for n in NEEDED), "the price tables are not on this machine")
class OnThePrices(unittest.TestCase):
    def test_the_builder_gives_the_file_as_it_stands(self):
        # run in its own process: the builder points the price readers at the folder named
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "data"))
            r = subprocess.run([sys.executable, os.path.join(ROOT, "warehouse", "derived", "battery_storm_capped.py"), "--in-dir", TABLES,
                                "--site-dir", tmp], capture_output=True, text=True, encoding="utf-8", timeout=1200,
                               env=dict(os.environ, OPENBLAS_NUM_THREADS="1"))
            self.assertEqual(r.returncode, 0, r.stderr[-800:])
            with open(os.path.join(tmp, "data", "battery_storm_capped.json"), encoding="utf-8") as f:
                self.assertEqual(json.load(f)["cases"], capped_file()["cases"])


class AsDrawn(unittest.TestCase):
    def test_the_sentence(self):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            raise unittest.SkipTest("the site's packages are not installed here")
        script = ("import { createElement as h } from 'react'; import { renderToStaticMarkup } from 'react-dom/server';"
                  "const { StormCapped } = await import('./app/cost-of-power/battery/Storm.tsx');"
                  "const { stormCapped, STORM_CAPPED, STORM, spanWords } = await import('./lib/battery/storm.ts');"
                  "const out = { drawn: {}, wrongCap: stormCapped('foresight', 4, { ...STORM_CAPPED, cap_usd_per_mwh: 1 }), "
                  "none: stormCapped('foresight', 6), upside: stormCapped('foresight', 4, { ...STORM_CAPPED, cases: { foresight_4h: { as_cleared: 1, capped: 2, days: 18 } } }), "
                  "span: [spanWords('2021-02-07', '2021-02-24'), spanWords('2021-01-30', '2021-02-02')] };"
                  "for (const s of ['foresight', 'dayahead']) for (const d of [2, 4, 8]) out.drawn[`${s}_${d}h`] = renderToStaticMarkup(h(StormCapped, { strat: s, dur: d }));"
                  "out.absent = renderToStaticMarkup(h(StormCapped, { strat: 'foresight', dur: 6 }));"
                  "process.stdout.write(JSON.stringify(out));")
        try:
            out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", script],
                                 cwd=SITE, capture_output=True, text=True, timeout=180, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if out.returncode != 0:
            raise AssertionError(out.stderr[-1200:])
        got = json.loads(out.stdout)
        words = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).replace("&#x27;", "'").strip()
        d = capped_file()
        for k, c in d["cases"].items():
            self.assertEqual(words(got["drawn"][k]), (
                f"With every hour's price for energy and for each reserve held to that cap of USD 5,000, the model gives this battery "
                f"USD {c['capped'] / 1000:,.0f} per kW for the 18 days of the storm (7 to 24 February 2021) at its own settings, not "
                f"{c['as_cleared'] / 1000:,.0f}. That is a flat cap and nothing more, and the repeats on this page are not held to it: "
                f"each still pays the prices as they cleared."), k)
            self.assertIn(f'data-storm-capped="{c["capped"] / 1000:.2f}"', got["drawn"][k])
        self.assertIn("USD 1,274 per kW", got["drawn"]["foresight_4h"])
        self.assertIn("not 3,106.", words(got["drawn"]["foresight_4h"]))
        for k in d["cases"]:                       # the list's figure and its second cap were not reproduced: neither is drawn
            self.assertNotIn("936", got["drawn"][k])
            self.assertNotIn("2,000", got["drawn"][k])
        self.assertEqual(got["absent"], "")
        self.assertIsNone(got["none"])
        self.assertIsNone(got["wrongCap"])         # a file under another cap than the sentence names says nothing
        self.assertIsNone(got["upside"])           # a capped sum above the as-cleared sum says nothing
        self.assertEqual(got["span"], ["7 to 24 February 2021", "30 January 2021 to 2 February 2021"])


class TheWords(unittest.TestCase):
    def test_the_stress_box_draws_it_for_the_battery_in_view(self):
        sc = src("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertIn("with no cap applied. <StormCap />{peak.strat && peak.dur ? <> <StormCapped strat={peak.strat} dur={peak.dur} /></> : null}", sc)
        page = src("site", "app", "cost-of-power", "battery", "page.tsx")
        self.assertIn("event: peakEvent.event, strat: x.strat, dur: x.dur", page)

    def test_the_repeats_are_not_changed(self):
        # a repeat still adds the stress table's window figure: nothing in the stress arithmetic reads the capped file
        for name in ("site/lib/battery/finance.ts", "site/lib/batterystack.ts", "site/lib/battery/view.ts", "site/app/cost-of-power/battery/Results.tsx"):
            if os.path.exists(os.path.join(ROOT, *name.split("/"))):
                self.assertNotRegex(src(*name.split("/")), r"stormCapped|battery_storm_capped|STORM_CAPPED", name)

    def test_no_figure_is_typed(self):
        for name in ("site/app/cost-of-power/battery/Storm.tsx", "site/lib/battery/storm.ts"):
            code = "\n".join(line for line in src(*name.split("/")).splitlines() if not line.lstrip().startswith("//"))
            for typed in ("1,274", "1274", "3,106", "3105", "936", "2,000", "2000", "5,000", "5000"):
                self.assertNotIn(typed, code, f"{name} types {typed}")

    def test_the_note_says_what_was_and_was_not_reproduced(self):
        n = src("docs", "methods", "battery_stack.md")
        self.assertIn("**The same days under the cap of 2022", n)
        self.assertIn("USD 1,274.46 per kW capped", n)
        self.assertIn("this is that figure, now reproduced", n)
        self.assertIn("So 936 is not on the page, the 2,000 is not on the page, and the stress test's repeats are not changed", n)
        self.assertNotIn("that figure was not reproduced here and is not on the page", n)

    def test_no_em_dash(self):
        for name in FILES:
            self.assertNotIn(EM, src(*name.split("/")), name)


if __name__ == "__main__":
    unittest.main()
