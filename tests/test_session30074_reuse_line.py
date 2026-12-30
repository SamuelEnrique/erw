"""Session 30074 (chain 970, row AF7): under each finding of Research stands the reuse line in the words Samuel approved on 22 December 2026, with
the publisher's name. The site's own rule run in node on the site's own findings and cards; skipped where node is not here."""
import glob
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
WORDS = "You may quote this and reprint the chart. Credit: Energy Research Warehouse, from"


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheLine(unittest.TestCase):
    def test_the_words_are_the_ones_approved(self):
        self.assertIn(f'export const REUSE = "{WORDS}";', read("site", "lib", "reuse.ts"))
        self.assertIn(WORDS, read("docs", "reviews", "rulings-2026-12-22.md"))

    def test_it_stands_under_the_daily_finding_and_the_card(self):
        self.assertIn("{reuseLine([f.publisher])}", read("site", "components", "research", "Daily.tsx"))
        self.assertIn("{cardReuse(card.source_line)}", read("site", "components", "analysis", "FindingCard.tsx"))

    def test_every_daily_finding_names_its_publisher(self):
        for f in json.loads(read("site", "data", "findings", "daily", "findings.json")):
            self.assertTrue(f.get("publisher", "").strip(), f["id"])

    def test_each_card_credits_the_publishers_its_source_line_names(self):
        if not shutil.which("node"):
            self.skipTest("node is not here")
        lines = {}
        for p in glob.glob(os.path.join(SITE, "data", "findings", "*.json")):
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            if isinstance(d, dict) and "source_line" in d:
                lines[os.path.basename(p)[:-5]] = d["source_line"]
        code = ("const r = await import('./lib/reuse.ts'); const L = JSON.parse(process.env.LINES);"
                "console.log(JSON.stringify(Object.fromEntries(Object.entries(L).map(([k, v]) => [k, r.cardReuse(v)]))));")
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code], cwd=SITE, capture_output=True,
                           text=True, encoding="utf-8", timeout=60, env={**os.environ, "LINES": json.dumps(lines)})
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual(got["who_rescues_whom"], f"{WORDS} U.S. Energy Information Administration (EIA).")
        self.assertEqual(got["queue_divorce"], f"{WORDS} Lawrence Berkeley National Laboratory and National Center for Health Statistics (CDC).")
        self.assertIsNone(got["impact_study"])          # its line names ERW tables alone, one of them with a held grid
        self.assertIsNone(got["batteries_lunch_grids"])
        for k, v in got.items():
            for grid in ("NYISO", "PJM", "MISO", "ISO-NE"):
                self.assertNotIn(grid, v or "", k)


if __name__ == "__main__":
    unittest.main()
