"""Session 30067 (row C990-57 of the launch audit): /congestion opens with its answer, computed from its own lists' first rows; what
an element is leads its row and the code stands under it; the figure a list ranks by is its second column."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


class CongestionWords(unittest.TestCase):
    def test_the_page_drawn(self):
        exe = shutil.which("node")
        if not exe or not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            self.skipTest("node or the site's packages are not here")
        r = subprocess.run([exe, "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/draw-congestion-lead.mjs"],
                           capture_output=True, text=True, encoding="utf-8", timeout=120, cwd=SITE)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        with open(os.path.join(SITE, "data", "conditions", "congestion.json"), encoding="utf-8") as f:
            F = json.load(f)
        lines = [json.loads(x) for x in r.stdout.splitlines() if x.startswith("{")]
        self.assertEqual(len(lines), 4)
        for d in lines:
            op = d["q"].get("op", "spp")
            O = F["constraints"][op]
            year = d["q"].get("year", O["years"][-1])
            top = O["top"][year]
            fig = lambda k: O["constraints"][k] if year == "all" else O["constraints"][k]["by_year"][year]
            c, h = fig(top["by_cost"][0]), fig(top["by_hours"][0])
            # chain 1010, PRI-01 moved this pin: the lead held "summed to <sum> USD per MWh over the <n> hours". A sum of
            # prices over hours is not a price per MWh; the lead now gives the average over every hour of the period
            # (the sum over the hours of the days held) and the mean over the hours bound. The sum stays in its column.
            days = sum(O["days_held"].values()) if year == "all" else O["days_held"][year]
            self.assertIn(f": {c['cost'] / (days * 24):,.2f} USD per MWh over every hour of the period, {c['abs_mean']:,.2f} over the {c['hours']:,} hours it bound.", d["lead"])
            self.assertNotIn("summed to", d["lead"])
            if top["by_cost"][0] != top["by_hours"][0]:
                self.assertIn(f"in {h['hours']:,} hours.", d["lead"])
            hours, cost = d["tables"]
            self.assertEqual(hours["head"][1], "Hours bound")
            self.assertEqual(hours["first"][1], f"{h['hours']:,}")
            self.assertTrue(cost["head"][1].startswith("Summed"))
            self.assertEqual(cost["first"][1], f"{round(c['cost']):,}")

    def test_the_page_says_it_in_its_code(self):
        with open(os.path.join(SITE, "app", "congestion", "page.tsx"), encoding="utf-8") as f:
            p = f.read()
        self.assertIn("identifies(words) ? constraintLabel(c) : words", p)
        self.assertIn('rowOf("cost")', p)


if __name__ == "__main__":
    unittest.main()
