"""Session 30046 (chain 970, row C990-10): the seller page's price-year menu opens on the page's own twelve months, and each window names its months."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheMenu(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not on this machine")
    def test_the_months_are_in_the_label(self):
        base = "entity:'e',variable:'v',ts:'t',unit:'u',value:1"
        js = ("const p = await import('./lib/priceyears.ts'); console.log(JSON.stringify(["
              f"p.windowWords({{id:'last_12',kind:'last_12',from:'2025-11',to:'2026-10',months:12,whole:true,{base}}}).label,"
              f"p.windowWords({{id:'year_2026',kind:'year',from:'2026-01',to:'2026-10',months:10,whole:false,{base}}}).label,"
              f"p.windowWords({{id:'year_2025',kind:'year',from:'2025-01',to:'2025-12',months:12,whole:true,{base}}}).label]));")
        r = subprocess.run([shutil.which("node"), "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"),
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        self.assertEqual(json.loads(r.stdout.strip().splitlines()[-1]),
                         ["The last twelve months, November 2025 to October 2026 (default)", "2026, 10 months held, January to October (their sum, not a full year)", "2025"])

    def test_the_default_is_the_headlines_own_figure(self):
        m = src("site", "app", "cost-of-power", "seller", "model.ts")
        self.assertIn("{ ...w, value: s.twelve!.revenue_kw, from: s.twelve!.from, to: s.twelve!.to }", m)
        self.assertIn("twelve: win && winSpan ? { revenueKw: win.value", m)                   # a window chosen is still the table's
        self.assertIn(": s.twelve ? { revenueKw: s.twelve.revenue_kw", m)                     # and the default the snapshot's
        self.assertIn("<PriceYearsNav ws={M.pyShown}", src("site", "app", "cost-of-power", "seller", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
