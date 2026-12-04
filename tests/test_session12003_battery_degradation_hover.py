"""Chain 795 (29 November 2026), the battery audit of 20 November, finding 4: the degradation default stays Lazard's 2.6 percent,
and its hover gives the measured other case. The two NPVs are the page's own library's (run by Node) at 1.1 and at 2.6 percent on
the public dispatch file's revenue (USD 80.4016 per kW), before tax; the shares are the audit's."""
import json
import os
import re
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIB = "file:///" + os.path.join(ROOT, "site", "lib", "battery", "finance.ts").replace("\\", "/")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheHover(unittest.TestCase):
    def test_the_figures(self):
        js = ("const F = await import(process.argv[1]); const a = { ...F.defaultsOf({ capex: 1110, fom: 22 }), tax: 0 };"
              "console.log(JSON.stringify({ deg: a.deg, hover: F.SPECS.deg.hover, at: [1.1, 2.6].map((deg) => F.npv(12, F.flows({ ...a, deg }, 80.4016))) }));")
        out = subprocess.run(["node", "--input-type=module", "-e", js, LIB], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        r = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertEqual(r["deg"], 2.6)
        self.assertEqual([f"{v:.2f}" for v in r["at"]], ["-658.47", "-704.23"])
        self.assertIn("USD -658.47 per kW against -704.23, both before tax", r["hover"])
        audit = src("docs", "reviews", "battery-model-audit-2026-11-20.md")
        sec = audit[audit.index("## 4."):audit.index("## 5.")]
        for n in ("98.91", "90.26", "79.34", "97.40", "78.89", "60.62"):
            self.assertIn(n, r["hover"])
            self.assertIn(n, sec)
        # about 1.1 percent a year: 79.34 percent after nineteen years
        self.assertAlmostEqual(100 * (1 - 0.7934 ** (1 / 19)), 1.2, places=1)
        self.assertAlmostEqual(100 * (1 - 0.9891), 1.1, places=1)

    def test_it_is_drawn_as_a_hover(self):
        self.assertIsNotNone(re.search(r"sp\.hover \? <Tip id=", src("site", "app", "cost-of-power", "battery", "Scenarios.tsx")))


if __name__ == "__main__":
    unittest.main()
