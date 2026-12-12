"""Chain 870, session 17030 (Samuel's part D of 11 December 2026): Decisions record 4 lets the reader choose the
turbine's heat rate, EIA's tested fleet rate (10,975 Btu per kWh, the default) or EIA AEO2026's new unit (9,447), each
sourced; only the heat rate changes with the choice.
"""

import json
import os
import shutil
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class HeatRateChoice(unittest.TestCase):
    def test_the_builder_carries_the_fleet_rate_with_its_source(self):
        import decision_records as dr
        f = dr.GAS_PLANT["fleet"]
        self.assertEqual(f["heat_rate_btu_per_kwh"], 10975)
        self.assertEqual(f["url"], "https://www.eia.gov/electricity/annual/xls/epa_08_02.xlsx")
        self.assertIn("Table 8.2", f["source"])
        self.assertIn("Gas Turbine", f["source"])
        self.assertIn("full load", f["what"])
        self.assertEqual(dr.GAS_PLANT["heat_rate_btu_per_kwh"], 9447)   # the new unit stays as it was

    def test_the_built_files_hold_it_and_nothing_else_moved(self):
        import decision_records as dr
        for name in ("worked.json", "worked_marginal.json"):
            doc = json.loads(read("site", "data", "decisions", name))
            p = doc["records"][3]["plant"]
            self.assertEqual(p["fleet"], dr.GAS_PLANT["fleet"], name)
            self.assertEqual(p["heat_rate_btu_per_kwh"], 9447, name)
            self.assertEqual(doc["built"][:10], "2026-12-10", name)   # not rebuilt: only the key was added (runs/c870/add_fleet.py)

    def test_the_page_offers_both_and_opens_at_the_fleet(self):
        w = read("site", "lib", "decisionworked.ts")
        self.assertIn('function gasRecord(W: WorkedFile = WORKED, rate: HeatRate = "fleet"): DecisionRecord {', w)
        self.assertIn('const heat = fl ? fl.heat_rate_btu_per_kwh : p.heat_rate_btu_per_kwh;', w)
        self.assertIn("const mmbtuPerMwh = heat / 1000;", w)
        self.assertIn("gasRecord(WORKED_M, rate)", w)
        d = read("site", "app", "internal", "decisions", "Decisions.tsx")
        self.assertIn('const [rate, setRate] = useState<"fleet" | "new">("fleet");', d)
        self.assertIn('chooser={r.id === "worked-gas" ? chooser : undefined}', d)
        pg = read("site", "app", "internal", "decisions", "page.tsx")
        self.assertIn('const byRate = { fleet: worked, new: workedRecords("new") };', pg)
        m = read("docs", "methods", "decision_record.md")
        self.assertIn("10,975 Btu per kWh", m)

    def test_no_dash(self):
        for p in (("site", "lib", "decisionworked.ts"), ("site", "app", "internal", "decisions", "Decisions.tsx"),
                  ("site", "app", "internal", "decisions", "page.tsx"), ("docs", "methods", "decision_record.md"),
                  ("warehouse", "derived", "decision_records.py"), ("tests", "test_session17030.py")):
            t = read(*p)
            self.assertNotIn(chr(0x2014), t, p)
            self.assertNotIn(chr(0x2013), t, p)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or site/node_modules not here")
    def test_the_figures_at_each_rate(self):
        # record 4 as the page computes it: at the new unit's rate the figures of 10 December (friday.md) come back to the
        # dollar and the ton; at the fleet's rate the turbine's tons are 300 MW x 8,664 hours x 10.975 MMBtu x 52.91 kg
        js = ("const W = await import('./lib/decisionworked.ts');"
              "const o = {};"
              "for (const k of ['fleet','new']) { const r = W.workedRecords(k).find((x) => x.id === 'worked-gas');"
              " o[k] = { a: r.a.usd, b: r.b.usd, at: r.a.t, bt: r.b.t, ma: r.tm.a, mb: r.tm.b, n: W.heatRateChoices().length }; }"
              "console.log(JSON.stringify(o));")
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=SITE,
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr)
        o = json.loads(r.stdout.strip().splitlines()[-1])
        new, fleet = o["new"], o["fleet"]
        self.assertEqual(round(new["b"] - new["a"]), 18048565)
        self.assertEqual(round(new["bt"]) - round(new["at"]), 508295)
        self.assertEqual(round(new["mb"]) - round(new["ma"]), -149524)
        self.assertEqual(round(fleet["bt"]), round(300 * 8664 * 10.975 * 52.91 / 1000))
        self.assertEqual(round(fleet["mb"]) - round(fleet["ma"]), 60612)       # at the fleet's rate the marginal sign does not turn
        self.assertEqual((fleet["a"], fleet["at"], fleet["ma"]), (new["a"], new["at"], new["ma"]))   # the grid does not move
        self.assertEqual(fleet["n"], 2)


if __name__ == "__main__":
    unittest.main()
