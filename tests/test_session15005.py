"""Chain 820, session 15005 (part A item 5): the CO2 row on the generator tab, at the grid's average rate.

warehouse/derived/generator_carbon.py writes site/data/seller/carbon.json; site/lib/seller/carbon.ts reads it; the row
is drawn by site/app/cost-of-power/seller/SellerScenarios.tsx for the internal view alone. Method:
docs/methods/battery_carbon.md, section 6.
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFile(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(read("site", "data", "seller", "carbon.json"))
        self.snap = json.loads(read("site", "data", "merchant_snapshot.json"))

    def test_sources_named(self):
        d = self.d
        self.assertEqual(d["built_by"], "warehouse/derived/generator_carbon.py")
        self.assertEqual(d["intensity"]["table"], "carbon_intensity_hourly")
        self.assertIn("Average, not marginal", d["what"])
        for g in ("ercot", "caiso"):
            self.assertIn("eia860m_operating_generators", d["tables"][g])
            self.assertNotIn("\\", d["tables"][g])
            self.assertNotIn("runs/", d["tables"][g])

    def test_the_hours_are_the_models(self):
        # the builder refuses unless each month's output equals the snapshot's; the file it wrote must still agree with
        # the snapshot it names (a newer snapshot means the file is built again)
        if self.snap["built"] != self.d["snapshot_built"]:
            self.skipTest("merchant_snapshot.json was built again after carbon.json: build carbon.json again")
        for g, cases in self.d["cases"].items():
            for fuel, c in cases.items():
                if "months" not in c:
                    continue
                self.assertEqual(len(c["months"]), 12, (g, fuel))
                want = sum(self.snap["isos"][g]["months"][m][fuel]["energy_per_mw"] for m in c["months"])
                self.assertAlmostEqual(c["mwh_per_mw"], want, delta=0.001 * 12, msg=(g, fuel))

    def test_tons_are_rate_times_energy(self):
        for g, cases in self.d["cases"].items():
            for fuel, c in cases.items():
                if "t_per_mw" not in c:
                    continue
                self.assertAlmostEqual(c["t_per_mw"], c["kg_per_mwh"] * c["mwh_per_mw_carbon"] / 1000, delta=0.01, msg=(g, fuel))
                self.assertLessEqual(c["mwh_per_mw_carbon"], c["mwh_per_mw"] + 1e-6)
                self.assertGreater(c["t_per_mw"], 0)


class ThePage(unittest.TestCase):
    def test_internal_view_only(self):
        p = read("site", "app", "cost-of-power", "seller", "page.tsx")
        self.assertIn('carbon={internal && (x.asset === "solar" || x.asset === "wind") ? sellerCarbon(iso, x.asset) : null}', p)
        s = read("site", "app", "cost-of-power", "seller", "SellerScenarios.tsx")
        self.assertIn("...(carbon ? [row(\"co2\"", s)
        self.assertIn("not the CO2 it displaces", s)
        self.assertIn("B less A: 0 t", s)
        # chain 840 (part A): the panel also takes the marginal row's type; it still imports types only, never the file
        self.assertIn('import type { SellerCarbon, SellerCarbonMarginal } from "@/lib/seller/carbon";', s)
        self.assertNotIn('import { SellerCarbon', s)

    def test_lib_reads_only_the_file(self):
        s = read("site", "lib", "seller", "carbon.ts")
        self.assertIn('import file from "@/data/seller/carbon.json";', s)
        self.assertNotIn("server-only", s)

    def test_no_em_dash_and_never_savings(self):
        for p in (("warehouse", "derived", "generator_carbon.py"), ("site", "lib", "seller", "carbon.ts"),
                  ("site", "app", "cost-of-power", "seller", "SellerScenarios.tsx"), ("docs", "methods", "battery_carbon.md"), ("tests", "test_session15005.py")):
            s = read(*p)
            self.assertNotIn(chr(0x2014), s, p)
            self.assertNotIn(chr(0x2013), s, p)
        self.assertNotRegex(read("site", "lib", "seller", "carbon.ts"), r"[Ss]aving")


if __name__ == "__main__":
    unittest.main()
