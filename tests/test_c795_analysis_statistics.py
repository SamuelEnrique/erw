"""The deep hunt's drafts carry the statistics block with the claims counted over the whole hunt (the Automated Analysis audit
of 26 November, finding 6, decided by chain 795 on 29 November 2026: docs/reviews/rulings-decided-2026-11-29.md). Energy
Research Warehouse (ERW).

Held here, on made-up series and files (no real figure): a family's own count is never given as the hunt's; with every
family's file the count and the q-value are the whole hunt's; a missing file, or a file that keeps no p-value, is said; a
stored draft gains the block and nothing else of it moves; the list of families is the modules' own runs.

    python -m pytest -q tests/test_c795_analysis_statistics.py
"""
import csv
import json
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIND = os.path.join(ROOT, "warehouse", "analysis", "findings")
DEEP = os.path.join(FIND, "deep")
for p in (FIND, DEEP, os.path.join(ROOT, "warehouse")):
    sys.path.insert(0, p)
import builder  # noqa: E402
import findings_common as common  # noqa: E402
import hunt  # noqa: E402
import hunt_measures as hm  # noqa: E402
import whole_hunt  # noqa: E402

FAMILIES = {795: ["testfam", "other", "events"]}


def synthetic(region_specs, years=range(2015, 2026)):
    def fn(in_dir):
        rows, tables = [], {}
        for region, slope in region_specs:
            for i, y in enumerate(years):
                step = 3.0 if (slope == "step" and y >= 2021) else 0.0
                v = 50 + step + (0 if slope == "step" else slope * i) + (0.3 if i % 2 else -0.3)
                rows.append(hm._row(region, f"Place {region}", y, v, 8760))
            tables[region] = ["test_table"]
        return {"rows": rows, "tables": tables}
    return fn


def put(root, family, results, day="2026-11-19"):
    d = os.path.join(root, day, family)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, family + ".json"), "w", encoding="utf-8") as f:
        json.dump({"family": family, "results": results}, f)


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = os.path.join(self.d.name, "runs")
        for p in (mock.patch.dict(whole_hunt.HUNTS, FAMILIES), mock.patch.object(builder, "CHAIN", 795), mock.patch.object(builder, "DOCS", os.path.join(self.d.name, "docs")),
                  mock.patch.object(hunt, "blocked_grids", lambda meta_dir=None: set())):
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.d.cleanup)

    def run_family(self, specs):
        P = builder.candidate("test_measure", "testfam", synthetic(specs), "USD per MWh", 2, 8000, 1.0, "A TEST MEASURE", "a test measure",
                              lambda w: f"the test measure at {w}", "A test's limits.",
                              lambda region: {"py": '"""a script"""\nprint(1)\n', "do": "* a do-file\n\nclear all\n"}, consequence=2)
        s = builder.run("testfam", [P], self.d.name, dry_run=False, log=lambda m: None, out_root=self.root, load=lambda built, log: [x["id"] for x in built])
        day = sorted(os.listdir(self.root))[-1]
        return s, [json.load(open(os.path.join(self.root, day, "testfam", i + ".json"), encoding="utf-8")) for i in s["drafts"]]


class TheWholeHunt(Base):
    def test_a_familys_own_count_is_never_the_hunts(self):
        _, rows = self.run_family([("ercot_A", 3.0), ("ercot_B", -0.05)])
        st = rows[0]["card"]["statistics"]
        self.assertEqual(st["session"], 361)
        self.assertIsNone(st["round"]["claims_tested"])
        self.assertIsNone(st["round"]["q_bh"])
        self.assertIn("How many claims this hunt tested is not held: the files of 2 of its 3 families are not held", rows[0]["card"]["footnote"])
        self.assertNotIn("This hunt tested", rows[0]["card"]["footnote"])
        self.assertFalse(st["shape"]["step_better"])

    def test_with_every_family_the_count_and_the_q_are_the_hunts(self):
        put(self.root, "other", [{"candidate": "c", "region": str(i), "passed": i == 0, "p_trend": 0.2 + 0.05 * i} for i in range(8)] + [{"candidate": "c", "region": "held", "reason": "held"}])
        put(self.root, "events", [{"candidate": "e", "region": "x", "passed": True}])
        s, rows = self.run_family([("ercot_A", 3.0), ("ercot_B", -0.05)])
        rd = rows[0]["card"]["statistics"]["round"]
        self.assertEqual((rd["claims_tested"], rd["claims_passing"], rd["claims_with_a_trend_p"], rd["families"]), (11, 3, 10, 3))   # 2 here, 8, 1
        ps = [r["p_trend"] for r in s["results"]] + [0.2 + 0.05 * i for i in range(8)]
        want = common.bh_q(ps)[[r["region"] for r in s["results"]].index("ercot_A")]
        self.assertAlmostEqual(rd["q_bh"], want, places=12)
        own = common.bh_q([r["p_trend"] for r in s["results"]])[[r["region"] for r in s["results"]].index("ercot_A")]
        self.assertGreater(rd["q_bh"], own)                                        # over the whole hunt the q-value is the larger
        self.assertIn("This hunt tested 11 claims over its 3 families and 3 passed its tests; this claim's q-value over the whole hunt is", rows[0]["card"]["footnote"])
        self.assertIn("(a caveat, not a test).", rows[0]["card"]["footnote"])

    def test_a_file_with_no_p_value_gives_the_count_and_no_q(self):
        put(self.root, "other", [{"candidate": "c", "region": "1", "passed": True}])
        put(self.root, "events", [{"candidate": "e", "region": "x", "passed": False}])
        _, rows = self.run_family([("ercot_A", 3.0)])
        rd = rows[0]["card"]["statistics"]["round"]
        self.assertEqual((rd["claims_tested"], rd["claims_passing"], rd["q_bh"], rd["claims_with_a_trend_p"]), (3, 2, None, None))
        self.assertIn("its q-value over the whole hunt is not held (the files of 1 of its 3 families keep no p-value of their claims)", rows[0]["card"]["footnote"])

    def test_a_step_is_said_to_be_one(self):
        _, rows = self.run_family([("ercot_S", "step")])
        self.assertTrue(rows[0]["card"]["statistics"]["shape"]["step_better"])
        self.assertIn(" Its shape: a step, not a trend", rows[0]["card"]["footnote"])

    def test_the_newest_file_of_a_family_is_read_and_a_hunt_not_listed_is_not_held(self):
        put(self.root, "other", [{"candidate": "c", "region": "1", "passed": True, "p_trend": 0.5}], day="2026-11-18")
        put(self.root, "other", [], day="2026-11-19")
        put(self.root, "events", [])
        w = whole_hunt.read(795, self.root, instead={"testfam": []})
        self.assertEqual((w["held"], w["claims_tested"]), (True, 0))
        self.assertFalse(whole_hunt.read(1, self.root)["held"])


class AStoredDraft(Base):
    def card(self):
        return {"footnote": "A draft.", "chart": {"kind": "flag_line", "x": ["2015", "2016", "2017", "2018", "2019", "2020"], "series": [{"values": [1.0, 2.0, 3.0, 4.0, 5.0, 7.0]}]},
                "numbers": {"change": 6.0}, "hunt": {"family": "testfam", "pattern": "c", "region": "r", "chain": 795}}

    def test_the_block_is_added_and_nothing_else_moves(self):
        before = self.card()
        after = whole_hunt.attach(before, whole_hunt.read(795, self.root))
        self.assertEqual(before, self.card())
        self.assertTrue(after["footnote"].startswith("A draft. How many claims this hunt tested is not held"))
        self.assertAlmostEqual(after["statistics"]["round"]["p_trend"], common.trend_p(range(2015, 2021), [1, 2, 3, 4, 5, 7]), places=12)
        for k in ("chart", "numbers", "hunt"):
            self.assertEqual(after[k], before[k])
        for f in FAMILIES[795]:
            put(self.root, f, [{"candidate": "c", "region": "r", "passed": True, "p_trend": 0.01}] if f == "testfam" else [])
        again = whole_hunt.attach(after, whole_hunt.read(795, self.root))
        self.assertEqual(again["statistics"]["round"]["q_bh"], 0.01)
        self.assertEqual(again["footnote"].count("hunt"), whole_hunt.footnote(again["statistics"]).count("hunt"))   # the sentence is replaced, not added twice
        self.assertNotIn("not held", again["footnote"])

    def test_only_the_card_of_a_draft_in_state_draft_is_written(self):
        with open(os.path.join(DEEP, "whole_hunt.py"), encoding="utf-8") as f:
            t = f.read()
        self.assertIn('params={"id": f"eq.{d[\'id\']}", "state": "eq.draft"}, data=json.dumps({"card": attach(d["card"], whole)}', t)
        self.assertNotIn('"state":', t.replace('"state": "eq.draft"', ""))


class TheFamilies(unittest.TestCase):
    def test_the_list_is_the_modules_own_runs(self):
        runs = {164: set(), 502: {"events", "large_load", "large_load_size", "the_rest"}}
        for name in sorted(os.listdir(DEEP)):
            if not name.endswith(".py") or name == "builder.py":
                continue
            with open(os.path.join(DEEP, name), encoding="utf-8") as f:
                t = f.read()
            m = re.search(r"^\s+builder\.run\((.+?), (?:cands|CANDIDATES|UTIL|REVISIONS)", t, re.M)
            if not m:
                continue
            fam = re.search(r'^FAMILY = "([a-z_0-9]+)"', t, re.M)
            e = m.group(1)
            plain = re.findall(r'"([a-z_0-9]+)"', e)
            if e.startswith("FAMILY"):
                fams = {fam.group(1)} if "if" in e or e == "FAMILY" else set()
                fams |= {fam.group(1) + s for s in plain}
            else:
                fams = set(plain)
            runs[502 if "import hourly930" in t else 164] |= fams
        self.assertEqual({k: set(v) for k, v in whole_hunt.HUNTS.items() if k in (164, 502)}, runs)

    def test_draft_33_is_a_step_by_the_engines_own_rule(self):
        with open(os.path.join(ROOT, "docs", "findings", "weather", "cdd-wd-tex.csv"), encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(ln for ln in f if not ln.startswith("#")) if r["full_year"] == "1"]
        sh = common.step_or_trend([int(float(r["year"])) for r in rows], [float(r["value"]) for r in rows])
        self.assertTrue(sh["step_better"])
        self.assertEqual(int(sh["break_year"]), 2022)

    def test_the_card_says_a_count_not_held(self):
        with open(os.path.join(ROOT, "site", "components", "analysis", "FindingCard.tsx"), encoding="utf-8") as f:
            t = f.read()
        self.assertIn("tested is not held: {rd.not_held}.", t)
        self.assertIn("The q-value is not held: {rd.q_not_held}.", t)


if __name__ == "__main__":
    unittest.main()
