"""Chain 1010, Part 2, item TAX-21 (lane "sit", session 49101): the gasoline finding of Research's daily queue says that
1987's gap is "the smallest in nominal dollars".

Energy Research Warehouse (ERW). The finding gasoline_over_crude (site/data/findings/daily/findings.json) read "Gulf
Coast gasoline averaged USD 19.33 a barrel above WTI crude in 2025, against USD 2.04 in 1987, in nominal dollars." The
words are added after 1987's gap. They hold on the finding's own rows: of its 39 yearly gaps, 1987's is the least. The
test works that out from the rows, so a rebuilt file whose first year is no longer the least fails here.

    python -m unittest tests.test_c1010_tax21 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
HAS_NODE = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
WANT = "Gulf Coast gasoline averaged USD 19.33 a barrel above WTI crude in 2025, against USD 2.04 in 1987, the smallest in nominal dollars."


def finding():
    with open(os.path.join(SITE, "data", "findings", "daily", "findings.json"), encoding="utf-8") as f:
        return next(x for x in json.load(f) if x["id"] == "gasoline_over_crude")


class TheFinding(unittest.TestCase):
    def test_the_sentence(self):
        self.assertEqual(finding()["sentence"], WANT)

    def test_1987_is_the_least_of_the_findings_own_rows(self):
        f = finding()
        cols = f["csv"]["columns"]
        rows = [dict(zip(cols, r)) for r in f["csv"]["rows"]]
        self.assertEqual(len(rows), 39)
        least = min(rows, key=lambda r: r["gap_usd_per_barrel"])
        self.assertEqual((least["year"], least["gap_usd_per_barrel"]), ("1987", 2.04))
        self.assertEqual(sorted(r["gap_usd_per_barrel"] for r in rows)[1], 2.6)          # the next, 1999's, is well clear of it
        last = rows[-1]
        self.assertEqual((last["year"], last["gap_usd_per_barrel"]), ("2025", 19.33))
        # the chart's own series says the same
        c = f["chart"]
        gaps = [round(u - l, 2) for u, l in zip(c["upper"]["values"], c["lower"]["values"])]
        self.assertEqual(c["x"][gaps.index(min(gaps))], "1987")

    def test_the_generator_writes_the_words_only_when_they_hold(self):
        with open(os.path.join(ROOT, "docs", "reviews", "scv-2026-12-04", "research-queue", "build_queue.py"), encoding="utf-8") as f:
            b = f.read()
        self.assertIn("{'the smallest ' if least else ''}in nominal dollars.", b)
        self.assertIn("least = gap0 <= min(", b)

    @unittest.skipUnless(HAS_NODE, "node and site/node_modules are needed to draw the page")
    def test_it_is_drawn_outside_a_fold(self):
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-daily-draw.mjs", "gasoline_over_crude"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        o = json.loads(r.stdout)
        self.assertEqual(o["drawn"], WANT)
        self.assertIn(WANT, o["shut"])


if __name__ == "__main__":
    unittest.main()
