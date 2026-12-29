"""Chain 1010, item BAT-07: the battery page holds an income called capacity, and says for California what leaving it out means.

Energy Research Warehouse (ERW). "What a battery earns" counts energy and ancillary services. For a California battery
the page said only that resource adequacy is "not held". The owner's list (chain 1010, BAT-07): add an income called
capacity, 0 by default, in site/lib/battery/finance.ts, and for California say beside NPV that the page leaves resource
adequacy out, what it is worth for this battery, and what NPV would be with it; state no sign. Its test: capacity
112.51 raises the year's income by 112.51.

The list's figure of 10.11 per kW-month (the state regulator's 2026 benchmark) is a publisher's number, and the
repository holds no source for it. It is therefore not printed: the page says what each USD 1 per kW-month is worth for
this battery, and draws the list's sentence, with its link, once CAPACITY_BENCHMARK holds the figure and its source.

  1. the library: the income, 0 by default, read by every year's income; the power a full battery can hold for four
     hours; the library still imports nothing;
  2. the page: the sentence beside NPV for a grid in CAPACITY_BENCHMARK, and the old words of the capacity row stand;
  3. site/scripts/test-c1010-bat07.mjs (node, without a build; skipped where node or the site's packages are absent):
     112.51 raises each year's income by 112.51, NPV moves by the income after tax discounted over the life, 10.11 on
     0.927 MW is 112.51, and California's sentence is drawn from the table's months where it is on the machine;
  4. the method note says the same.

    python -m unittest tests.test_c1010_bat07 -v
"""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheLibrary(unittest.TestCase):
    def test_the_income_is_in_every_years_income_and_is_0_by_default(self):
        lib = src("site", "lib", "battery", "finance.ts")
        self.assertIn("export type Ctx = { peak?: number; hours?: number; capacity?: number };", lib)
        self.assertIn("export const capacityYear = (ctx: Ctx = {}) => ctx.capacity ?? 0;", lib)
        self.assertIn("capacityYear(ctx) + (t <= debtYears(a) ? contractYear(a) + merchantShare(a) * revenueInYear(a, revKw, t, ctx) : revenueInYear(a, revKw, t, ctx));", lib)
        self.assertIn("export const RA_HOURS = 4;", lib)
        self.assertIn("export const heldMw = (rte: number, dur: number, hours = RA_HOURS) => Math.min(1, (dur * Math.sqrt(rte / 100)) / hours);", lib)
        self.assertNotRegex(lib, r"(?m)^import ")
        self.assertNotIn(EM, lib)

    def test_no_benchmark_is_typed_without_its_source(self):
        lib = src("site", "lib", "batterystack.ts")
        self.assertIn("export const CAPACITY_BENCHMARK: Record<string, CapacityBenchmark | null> = { caiso: null };", lib)
        # what the capacity row of the income table says stands
        self.assertIn("Not held: California's resource adequacy prices are contract statistics, not yet in the warehouse", lib)
        for p in (("site", "lib", "batterystack.ts"), ("site", "lib", "battery", "finance.ts"), ("site", "app", "cost-of-power", "battery", "Scenarios.tsx")):
            self.assertNotIn("10.11", src(*p), p)
            self.assertNotIn("112.51", src(*p), p)


class ThePage(unittest.TestCase):
    def test_the_sentence_stands_beside_npv_in_both_places(self):
        view = src("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertIn('<CapacityLeftOut x={x} where="headline" a={a} kw={kw} ctx={ctx} />', view)
        self.assertIn('<CapacityLeftOut x={x} where="sentence" a={s.a} kw={cols.a.rev?.l12 ?? null} ctx={ctx} />', view)
        self.assertIn("if (!(x.grid in CAPACITY_BENCHMARK)) return null;", view)
        self.assertIn("Leaves out resource adequacy, about USD", view)
        self.assertIn("With it this battery&apos;s NPV would be", view)
        self.assertIn("Leaves out resource adequacy, and this page holds no price of it.", view)
        self.assertNotIn(EM, view)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are not on this machine")
    def test_the_arithmetic_and_the_page_drawn(self):
        env = dict(os.environ)
        if not env.get("ERW_TABLES_DIR"):
            main = os.path.join(os.path.dirname(ROOT), "erw", "warehouse", "output")
            if os.path.isdir(main):
                env["ERW_TABLES_DIR"] = main
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-bat07.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=900, env=env)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-1500:] + (r.stderr or "")[-3000:])
        self.assertIn("ok: capacity 112.51 raises each year's income by 112.51; a full 4-hour battery holds 0.927 MW for four hours;", r.stdout)


class TheNote(unittest.TestCase):
    def test_the_method_note_says_the_same(self):
        note = src("docs", "methods", "battery_earns_algorithm.md")
        line = next(x for x in note.splitlines() if x.startswith("- **No capacity payment.**"))
        self.assertIn("ERCOT has none (an energy-only market); California's resource adequacy prices are contract statistics, not yet in the warehouse", line)
        self.assertIn("chain 1010, item BAT-07", line)
        self.assertIn("an income called capacity, USD per kW a year, 0 by default", line)
        self.assertIn("`min(1, D x eta / 4)`", line)
        self.assertIn("not reproduced", line)
        self.assertNotIn("10.11", line)
        self.assertNotIn(EM, line)
        self.assertNotIn("runs/", line)


if __name__ == "__main__":
    unittest.main()
