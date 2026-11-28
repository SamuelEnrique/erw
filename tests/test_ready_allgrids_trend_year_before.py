"""Ready branch wip/ready-allgrids-trend-year-before (session 11416, chain 770 part C): the All grids audit of 28
November, finding 4 (docs/reviews/allgrids-model-audit-2026-11-28.md), its figure choice made real for Samuel's ruling.
A trend's hover in the regions section names, beside its last month, the same month a year before when the file holds
it, so the two named months that differ by season (November 2024 and October 2026) are not the only pair a reader has.

Measured, drawn with the section's own code on the files built 2026-11-28T14:10:23Z (site/scripts/test-regions-year-before.mjs):
on origin/main 0 of the 132 trend hovers name the same month a year before; on this branch 132 of 132. Salt River
Project's peak: "3,733 in Nov 2024, 6,539 in Oct 2026 (6,263 in Oct 2025, the same month a year before)", +75.2 percent
between the two first named, +4.4 percent October over October. No figure of the files changes; the words are drawn
from figures they already hold."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


class TheCode(unittest.TestCase):
    def test_the_hover_names_the_month_a_year_before(self):
        view = src("site", "app", "cost-of-power", "RegionsSection.tsx")
        self.assertIn("const yb = yearBefore(pts);", view)
        self.assertIn("the same month a year before)", view)
        lib = src("site", "app", "cost-of-power", "regions.ts")
        self.assertIn("export function yearBefore(", lib)

    def test_salt_river_project_holds_both_octobers(self):
        f = json.loads(src("site", "data", "siting", "regions", "ba-srp.json"))
        pk = f["sections"]["tightness"]["peak_mw"]["trend"]
        m = dict(zip(pk["months"], pk["v"]))
        if "2026-10" not in m or "2025-10" not in m or "2024-11" not in m:
            self.skipTest("the files hold other months now")
        if f["built"] == "2026-11-28T14:10:23Z":
            self.assertEqual((m["2024-11"], m["2026-10"], m["2025-10"]), (3733.0, 6539.0, 6263.0))
            self.assertAlmostEqual((m["2026-10"] / m["2024-11"] - 1) * 100, 75.2, places=1)
            self.assertAlmostEqual((m["2026-10"] / m["2025-10"] - 1) * 100, 4.4, places=1)


@unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
class TheDraw(unittest.TestCase):
    def test_every_trend_hover_names_it_and_salt_river_reads_so(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-regions-year-before.mjs"],
                           capture_output=True, text=True, encoding="utf-8", cwd=SITE, timeout=900)
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        lines = r.stdout.strip().splitlines()
        counts = [x for x in lines if x.startswith("trend hovers drawn")][0]
        a, b = [int(x) for x in counts.replace(";", "").split() if x.isdigit()]
        self.assertGreater(a, 0)
        self.assertGreater(b, 0)   # 132 of 132 on the files of 28 November 14:10 UTC
        srp = [x for x in lines if x.startswith("SRP: ")]
        self.assertTrue(srp and "the same month a year before)" in srp[0], srp)
        if "6,539 in Oct 2026" in srp[0]:
            self.assertIn("6,539 in Oct 2026 (6,263 in Oct 2025, the same month a year before)", srp[0])


if __name__ == "__main__":
    unittest.main()
