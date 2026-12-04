"""Session 11408, decided by chain 795 on 29 November 2026 (the battery audit of 20 November, finding 8,
docs/reviews/battery-model-audit-2026-11-20.md): the NPV to
equity after federal income tax, an assumption (21 percent by default, letter w), with 5-year MACRS depreciation (half-year convention) on a basis cut by
half the investment tax credit, the debt's interest deductible and a loss used as it arises.

1. The page's library (site/lib/battery/finance.ts, run by Node) equals an independent mirror written here, at the
   page's headline revenue read from the public dispatch file (USD 80.4016 per kW, the file of 26 November):
   NPV -583.94 per kW with no credit, -276.74 with the 30 percent credit; IRR none (two rates set NPV to zero); at a
   rate of 0 the figures before tax to the digit: -704.23, -371.23, IRR -9.3.
2. The credit's default is still 0; the headline revenue, coverage and toll do not move. The chart's cash to equity is
   the flow NPV discounts.
3. The decision and the note's section 12 say the NPV is after tax, word for word alike, and nothing says "No tax"."""
import csv
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIB = "file:///" + os.path.join(ROOT, "site", "lib", "battery", "finance.ts").replace("\\", "/")
CSV = os.path.join(ROOT, "site", "public", "battery", "erw_2026_battery_dispatch.csv")
NOTE = os.path.join(ROOT, "docs", "methods", "battery_earns_algorithm.md")
DECISIONS = os.path.join(ROOT, "site", "lib", "decisions.ts")
MACRS5 = [0.20, 0.32, 0.192, 0.1152, 0.1152, 0.0576]


def headline():
    with open(CSV, encoding="utf-8") as f:
        rows = [r for r in csv.reader(f) if r and not r[0].startswith("#")]
    ix = {c: i for i, c in enumerate(rows[0])}
    tot = sum(float(r[ix["revenue_total_usd"]]) for r in rows[1:] if r[ix["in_last_twelve"]] == "1")
    return round(tot / 1000, 4)


def page(R):
    js = ("const F = await import(process.argv[1]);"
          "const a = F.defaultsOf({ capex: 1110, fom: 22 }); const R = Number(process.argv[2]);"
          "console.log(JSON.stringify({ a, base: F.npv(a.hurdle, F.flows(a, R)), credit: F.npv(a.hurdle, F.flows({ ...a, itc: 30 }, R)),"
          " cov: F.coverage(a, R), toll: F.breakevenToll(a), tax: F.TAX_RATE, irr: F.irr(F.flows(a, R)), pay: F.paybackYear(F.flows(a, R)),"
          " base0: F.npv(a.hurdle, F.flows({ ...a, tax: 0 }, R)), credit0: F.npv(a.hurdle, F.flows({ ...a, tax: 0, itc: 30 }, R)), irr0: F.irr(F.flows({ ...a, tax: 0 }, R)),"
          " forty: F.npv(a.hurdle, F.flows({ ...a, tax: 40 }, R)), cash: F.projection(a, R).map((r) => r.afterDebt), fl: F.flows(a, R),"
          " two: [-56, -53, -12, -9].map((r) => F.npv(r, F.flows(a, R))) }));")
    out = subprocess.run(["node", "--input-type=module", "-e", js, LIB, str(R)], capture_output=True, text=True, timeout=60)
    if out.returncode != 0:
        raise AssertionError(out.stderr)
    return json.loads(out.stdout.strip().splitlines()[-1])


def mirror(a, R, itc, tax=0.21):
    rate, share, n = a["rate"] / 100, a["share"] / 100, min(a["term"], a["life"])
    ds = a["capex"] * share * rate / (1 - (1 + rate) ** -n)
    bal, basis = a["capex"] * share, a["capex"] * (1 - itc / 2)
    fl = [-a["capex"] * (1 - share) + a["capex"] * itc]
    for t in range(1, a["life"] + 1):
        rev = R * (1 - a["deg"] / 100) ** (t - 1)
        interest = bal * rate if t <= n else 0.0
        bal -= (ds - interest) if t <= n else 0.0
        dep = basis * MACRS5[t - 1] if t <= len(MACRS5) else 0.0
        fl.append(rev - a["fom"] - (ds if t <= n else 0.0) - tax * (rev - a["fom"] - interest - dep))
    return sum(f / (1 + a["hurdle"] / 100) ** t for t, f in enumerate(fl))


class AfterTax(unittest.TestCase):
    def test_the_library_is_after_tax(self):
        R = headline()
        self.assertAlmostEqual(R, 80.4016, places=4)
        p = page(R)
        self.assertEqual((p["a"]["itc"], p["a"]["tax"], p["tax"]), (0, 21, 21))
        self.assertAlmostEqual(p["base"], mirror(p["a"], R, 0.0), places=6)
        self.assertAlmostEqual(p["credit"], mirror(p["a"], R, 0.30), places=6)
        self.assertAlmostEqual(p["base"], -583.94, places=2)
        self.assertAlmostEqual(p["credit"], -276.74, places=2)
        self.assertAlmostEqual(p["cov"], 2.5829, places=4)    # coverage does not move
        self.assertAlmostEqual(p["toll"], 4.1887, places=4)   # nor the toll
        self.assertAlmostEqual(p["forty"], mirror(p["a"], R, 0.0, 0.40), places=6)
        self.assertAlmostEqual(p["forty"], -475.10, places=2)
        for t, v in enumerate(p["cash"], 1):
            self.assertAlmostEqual(v, p["fl"][t], places=9)
        self.assertIsNone(p["pay"])
        # the IRR is none because two rates set NPV to zero, not because none does
        self.assertIsNone(p["irr"])
        self.assertEqual([v > 0 for v in p["two"]], [False, True, True, False])

    def test_a_rate_of_zero_is_before_tax(self):
        R = headline()
        p = page(R)
        self.assertAlmostEqual(p["base0"], mirror(p["a"], R, 0.0, 0.0), places=9)
        self.assertAlmostEqual(p["base0"], -704.23, places=2)
        self.assertAlmostEqual(p["credit0"], -371.23, places=2)
        self.assertAlmostEqual(p["irr0"], -9.26, places=2)

    def test_the_words_say_after_tax(self):
        words = "after the debt payments and federal income tax, discounted at 12 percent, Lazard's cost of equity. The tax rate is an assumption, 21 percent by default"
        with open(NOTE, encoding="utf-8") as f:
            note = f.read()
        with open(DECISIONS, encoding="utf-8") as f:
            dec = f.read()
        self.assertIn("14. The NPV is to equity, " + words, note)
        self.assertIn("The NPV is to equity, " + words, dec)
        self.assertNotIn("No tax, no tax credit", note)
        self.assertNotIn("no depreciation, no tax, no basis adjustment", note)
        self.assertIn("no state income tax; Lazard's own after-tax figure", note)


if __name__ == "__main__":
    unittest.main()
