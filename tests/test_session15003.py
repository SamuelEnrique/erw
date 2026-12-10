"""Chain 820, session 15003 (part B): the decision record, /internal/decisions and /internal/pages.

The worked records' file is whole and consistent; the two pages answer only to the internal view and have no menu link;
the battery tab's button is drawn only where the page hands it a record (the internal view); a record is never called a
saving. No network, no tables: the committed files only.
"""
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
WORKED = os.path.join(SITE, "data", "decisions", "worked.json")
NEW = [
    "site/app/internal/decisions/page.tsx", "site/app/internal/decisions/Decisions.tsx", "site/app/internal/pages/page.tsx",
    "site/lib/decisionrecord.ts", "site/lib/decisionworked.ts", "site/lib/decisiontables.ts", "site/scripts/c820-decisions-print.mjs",
    "warehouse/derived/decision_records.py", "docs/methods/decision_record.md",
]


def read(p):
    with open(os.path.join(ROOT, p) if not os.path.isabs(p) else p, encoding="utf-8") as f:
        return f.read()


class WorkedFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(read(WORKED))

    def test_three_records_in_order(self):
        # session 15005 (part D): the fourth, the large load's own gas plant
        self.assertEqual([r["kind"] for r in self.doc["records"]], ["battery", "load", "flexible", "gas"])

    def test_every_table_has_its_facts(self):
        for r in self.doc["records"]:
            for t in r["tables"]:
                f = self.doc["tables"].get(t)
                self.assertIsNotNone(f, t)
                for k in ("publishers", "license", "retrieved"):
                    self.assertTrue(f[k] and f[k] != "not registered", (t, k))

    def test_battery_two_hubs_two_hours(self):
        r = self.doc["records"][0]
        self.assertEqual((r["mw"], r["hours"], r["rte"], r["cycles"]), (100, 2, 86, 1))
        self.assertEqual([o["hub"] for o in r["options"]], ["HB_WEST", "HB_HOUSTON"])
        for o in r["options"]:
            self.assertEqual(len(o["months"]), 12)
            self.assertAlmostEqual(sum(o["revenue_usd_per_mw"]), o["revenue_usd_per_mw_year"], places=2)
            self.assertEqual(o["days_carbon"] + len(o["days_out_list"]), sum(o["days"]))

    def test_flexible_takes_the_same_energy(self):
        r = self.doc["records"][2]
        f, g = r["options"]
        self.assertEqual(f["mw"], 50)
        self.assertEqual(f["mw"] * f["hours"], r["energy_mwh"])
        self.assertAlmostEqual(g["mw"] * g["hours"], r["energy_mwh"], delta=0.5)  # the flat MW is kept to 4 decimals
        self.assertLessEqual(r["hours_kept"], r["hours_curtailed"])
        self.assertAlmostEqual(f["cost_usd"] / r["energy_mwh"], f["usd_per_mwh"], places=3)

    def test_load_intensity_months_are_local(self):
        r = self.doc["records"][1]
        for g in ("ercot", "caiso"):
            m = r["intensity"]["months"][g]
            for k, v in m.items():
                self.assertLessEqual(v[1], v[2], (g, k))
                self.assertIn(v[2], (672, 696, 720, 744), (g, k))


class Pages(unittest.TestCase):
    def test_internal_only(self):
        for p in ("site/app/internal/decisions/page.tsx", "site/app/internal/pages/page.tsx"):
            s = read(p)
            self.assertIn('import { internalRequest } from "@/lib/internalview";', s, p)
            self.assertRegex(s, r"if \(!\(await internalRequest\(\)\)\) notFound\(\);", p)
            self.assertIn('export const dynamic = "force-dynamic";', s, p)

    def test_index_links_decisions(self):
        self.assertIn('"/internal/decisions"', read("site/app/internal/pages/page.tsx"))

    def test_no_menu_or_release_line(self):
        self.assertNotIn("/internal/decisions", read("site/components/Nav.tsx"))
        self.assertNotIn("/internal/decisions", read("site/lib/release.ts"))
        self.assertNotIn("/internal/pages", read("site/lib/reviewer.ts"))

    def test_button_only_in_internal_view(self):
        page = read("site/app/cost-of-power/battery/page.tsx")
        self.assertRegex(page, r"record=\{internal \? \{ place: .*batteryTables\(\) \} : null\}")
        scen = read("site/app/cost-of-power/battery/Scenarios.tsx")
        self.assertIn("{record && carbon ? (", scen)
        self.assertIn("Record this comparison", scen)

    def test_never_savings_and_no_em_dash(self):
        for p in NEW:
            s = read(p)
            self.assertNotIn(chr(0x2014), s, p)
            self.assertNotIn(chr(0x2013), s, p)
            for m in re.finditer(r"[Ss]aving", s):
                around = s[max(0, m.start() - 60): m.end() + 20]
                self.assertRegex(around, r"not a\s+saving|not savings|never (called )?(a )?saving|never (as )?savings|no record calls it a saving|tax saving|bonus allowance", (p, around))


class RolledDigestHour(unittest.TestCase):
    """Session 15004: check-values notes a stored Digest's demand hour the live window has rolled past, and still fails one
    missing inside the window (the gate on fbc8443aa, 10 December 2026, stopped on /digest/2026-11-12)."""

    def test_rule(self):
        s = read("site/scripts/check-values.mjs")
        i = s.index("rolled out: the live set's window")
        block = s[s.rindex("if (!pass && /^digest_demand", 0, i): i]
        self.assertIn("(t === undefined || t === null)", block)
        self.assertIn('order: "ts_utc.asc", limit: "1"', block)
        self.assertIn("Date.parse(dts) < Date.parse(first.ts_utc)", block)
        # only before the window's first row: the FAIL line follows for any other hour
        self.assertIn('out.lines.push(`${pass ? "ok  " : "FAIL"}', s[i:i + 600])


if __name__ == "__main__":
    unittest.main()
