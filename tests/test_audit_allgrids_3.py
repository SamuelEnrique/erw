"""Session 11415 (chain 770, part D), finding 3 of docs/reviews/allgrids-model-audit-2026-11-28.md: what the regions
section's hovers did not say.

On the All grids tab (https://erw-flame.vercel.app/cost-of-power?view=allgrids#regions) the day-ahead price column read
"Day-ahead price, mean, USD/MWh. Period: 1 Nov 2025 to 31 Oct 2026. Sources: CAISO, SPP, ERCOT, one a place": no hub
(each figure is the place's reference hub, a trading hub: ERCOT Hub Average, CAISO SP15, SPP North; a load in ERCOT
settles at its load zone, USD 0.28 to 4.42 above the Hub Average over the same months), no clock (the periods are UTC
days), no dollars (each hour's own, and the five whole years each year's own). The queue's "Active requests" are
Berkeley Lab's generators and storage, not loads, and nothing said so. Words only: no figure moves.

    python -m pytest tests/test_audit_allgrids_3.py
"""
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))
EM = chr(0x2014)


class TheHoversSayWhereWhenAndInWhatDollars(unittest.TestCase):
    @unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
    def test_drawn_with_the_sites_own_code(self):
        r = subprocess.run([NODE, "--import", "./scripts/tsx-register.mjs", "scripts/test-audit-allgrids-3.mjs"],
                           capture_output=True, text=True, encoding="utf-8", cwd=SITE, timeout=900)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:] + r.stderr[-1000:])
        self.assertRegex(r.stdout, r"ok: \d+ checks of finding 3")

    def test_the_words_are_in_the_code_and_carry_no_em_dash(self):
        for name in ("regions.ts", "RegionsSection.tsx"):
            with open(os.path.join(SITE, "app", "cost-of-power", name), encoding="utf-8") as fh:
                code = fh.read()
            self.assertNotIn(EM, code, name)
        with open(os.path.join(SITE, "app", "cost-of-power", "regions.ts"), encoding="utf-8") as fh:
            code = fh.read()
        for words in ("a trading hub, not the price where a load settles", "Hours in UTC", "not adjusted for inflation",
                      "generators and storage asking to connect to the grid, not loads", ", UTC days"):
            self.assertIn(words, code)


if __name__ == "__main__":
    unittest.main()
