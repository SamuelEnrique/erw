"""Chain 795 (29 November 2026): on /equities a filed figure under one million dollars is written to the thousand from the
exact filed dollars, so no filed figure reads "0" (docs/reviews/rulings-decided-2026-11-29.md; the browser read of 28
November, row EQ1). The site's own `millions` on the values the browser read names and on every newest revenue and filed
statement line of the page files; the value check holds the same rule.
"""
import glob
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
DATA = os.path.join(SITE, "data", "equities")
NODE = shutil.which("node")


def words(values):
    code = ("import fs from 'node:fs'; import { millions } from './lib/equities.ts';"
            "console.log(JSON.stringify(JSON.parse(fs.readFileSync(0, 'utf8')).map((v) => millions(v))));")
    p = subprocess.run([NODE, "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code], cwd=SITE, input=json.dumps(values),
                       capture_output=True, text=True, encoding="utf-8", timeout=120)
    if p.returncode != 0:
        raise AssertionError(p.stderr[-2000:])
    return json.loads(p.stdout)


@unittest.skipUnless(NODE, "node is not installed")
class TheFigure(unittest.TestCase):
    def test_small_figures_and_the_others(self):
        self.assertEqual(words([371936, 314073, 116000, 37000, -42000, 300, 0, 999700, 1000000, 1458800000, -2400000]),
                         ["0.372", "0.314", "0.116", "0.037", "-0.042", "0.0003", "0", "1.000", "1", "1,459", "-2"])

    @unittest.skipUnless(os.path.exists(os.path.join(DATA, "index.json")), "the page files are not in this checkout")
    def test_no_filed_figure_of_the_files_reads_none(self):
        with open(os.path.join(DATA, "index.json"), encoding="utf-8") as f:
            index = json.load(f)
        v = [c["newest_filed"]["revenue"]["v"] for c in index["companies"] if (c.get("newest_filed") or {}).get("revenue")]
        for path in sorted(glob.glob(os.path.join(DATA, "series", "*.json"))):
            with open(path, encoding="utf-8") as f:
                s = json.load(f)
            v += [r[c] for r in s.get("quarterly") or [] for c in (7, 8, 9, 10) if isinstance(r[c], (int, float))]
        w = words(v)
        self.assertEqual([x for x, t in zip(v, w) if x != 0 and float(t.replace(",", "")) == 0], [])
        self.assertTrue(v)


class TheCheck(unittest.TestCase):
    def test_the_value_check_holds_the_same_rule(self):
        with open(os.path.join(SITE, "scripts", "check-values.mjs"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn("const smallUsd = Number(raw) !== 0 && Math.abs(Number(raw)) < 1e6", s)
        self.assertEqual(s.count('toLocaleString("en-US", smallUsd)'), 1)
        self.assertIn(": smallUsd);", s)


if __name__ == "__main__":
    unittest.main()
