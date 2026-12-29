"""Chain 1010, item GEN-14: the method note sets the gas peaker's 2024 beside the market monitor's figure in the same
unit, per kW-year.

Energy Research Warehouse (ERW). The cross-check row of the generator tab's note set the model's margin of USD 34.01
per MWh run beside the monitor's 68 and called the gap -33.99 per MWh. The monitor's net revenue of a new combustion
turbine is a figure per kW of capacity and year, as its cost of new entry is; the model's figure in that unit is USD
71.59 per kW-year. The owner's list (chain 1010, GEN-14): "ERCOT gas peaker, 2024: USD 71.59 per kW-year against the
monitor's 68, +5 percent."

  1. the row and the ruling's line in the note: the list's words, the gap worked out from the two figures, and no
     figure per MWh set against the monitor's;
  2. the model's own 2024 (site/scripts/test-c1010-gen14.mjs: node, without a build; skipped where node or the site's
     packages are absent) is the 71.59 the note prints, over the hours and at the margin per MWh it prints.

    python -m unittest tests.test_c1010_gen14 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
OURS, THEIRS = 71.59, 68


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def note():
    return src("docs", "methods", "generator_earns_algorithm.md")


class TheNote(unittest.TestCase):
    def row(self):
        return next(x for x in note().splitlines() if x.startswith("| ERCOT gas peaker, 2024:"))

    def test_the_row_says_what_the_list_says(self):
        row = self.row()
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        self.assertEqual(len(cells), 5, "our figure, the published figure, the source, the gap, the reason")
        self.assertIn("ERCOT gas peaker, 2024: USD 71.59 per kW-year", cells[0])
        self.assertIn("USD 68 per kW-year", cells[1])
        self.assertIn("potomaceconomics.com/wp-content/uploads/2025/06/2024-State-of-the-Market-Report.pdf", cells[2])
        gap, pct = OURS - THEIRS, round(100 * (OURS / THEIRS - 1))
        self.assertEqual(pct, 5)
        self.assertEqual(cells[3], f"+{gap:.2f} per kW-year, +{pct} percent")
        self.assertIn("ERCOT gas peaker, 2024: USD 71.59 per kW-year against the monitor's 68, +5 percent.", row)

    def test_no_figure_per_mwh_is_set_against_the_monitors(self):
        row = self.row()
        self.assertNotIn("-33.99", row)
        self.assertNotIn("68 per MWh", row)
        self.assertNotIn("$68 per MWh", note())
        self.assertNotIn("so it sits below", row)
        self.assertNotIn(EM, row)

    def test_the_rulings_line_says_the_same(self):
        line = next(x for x in note().splitlines() if x.startswith("- **6a:**"))
        self.assertIn("averaged USD 68 per kW-year in 2024 against a cost of new entry of 102 to 106", line)
        self.assertIn("ERCOT gas peaker, 2024: USD 71.59 per kW-year against the monitor's 68, +5 percent.", line)
        self.assertNotIn("68 per MWh", line)
        self.assertIn("the page counts 21 published figures", line)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_the_models_own_2024_is_the_figure_printed(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-gen14.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        m = re.search(r"ok: ([\d.]+) USD per kW-year over (\d+) MWh per MW, ([\d.]+) USD per MWh run", r.stdout)
        self.assertIsNotNone(m, r.stdout[-400:])
        self.assertEqual(float(m.group(1)), OURS)
        row = self.row()
        self.assertIn(f"USD {m.group(1)} per kW-year", row)
        self.assertIn(f"{int(m.group(2)):,} MWh per MW", row)
        self.assertIn(f"USD {m.group(3)} per MWh run", row)


if __name__ == "__main__":
    unittest.main()
