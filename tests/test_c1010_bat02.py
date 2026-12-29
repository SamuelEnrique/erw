"""Chain 1010, the battery tab's sentences (/cost-of-power/battery): BAT-02, BAT-08, BAT-11, BAT-13, BAT-15, BAT-16,
BAT-17, one test an item. BAT-05 and BAT-09 are held to not being printed: their figures were not reproduced.

Energy Research Warehouse (ERW).

  BAT-02  by the coverage: "This is coverage on prices known in advance. Banks ask about 2.0 times of expected cash flow
          from a battery with no contract." The 2.0 is typed once with the document the repository already cites.
  BAT-08  the NPV sentence with no credit set ends ", with no investment tax credit. At the 30 percent federal credit,
          for a project that qualifies, it would be <computed>."
  BAT-11  in the note under the income: "The battery is always available and returns 86 percent of what it takes in.
          Texas's real batteries returned 82 percent" over the months ERCOT's telemetry holds. The share of time out of
          service is not printed: it was not reproduced.
  BAT-13  after "assumed never called": "For regulation that is not so: ERCOT's batteries moved about 17 percent of an
          award in each hour." What the call is worth on this year's months is not printed: it was not reproduced.
  BAT-15  a visitor is shown the note that ERCOT's twelve months end where they do.
  BAT-16  the NPV row's note: "Revenue is held flat in money for the life, less the fade, and so is fixed O&M."
  BAT-17  the cycles field's source: "The degradation below does not follow the cycles."

site/scripts/test-c1010-bat02.mjs draws the page's pieces in node, no build, and prints one line of results, one an
item (skipped where node or the site's packages are absent). The fleet's two figures come from
site/data/battery_fleet_telemetry.json, written by warehouse/derived/battery_fleet_telemetry.py: the script is run here
on a made-up table whose answer is known, and, where the real table is on the machine (ERW_TABLES_DIR), the file is
held to it.

    python -m unittest tests.test_c1010_bat02 -v
"""

import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
TABLES = os.environ.get("ERW_TABLES_DIR", "")
PAGE = ("site", "app", "cost-of-power", "battery", "page.tsx")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def telemetry():
    spec = importlib.util.spec_from_file_location("battery_fleet_telemetry", os.path.join(ROOT, "warehouse", "derived", "battery_fleet_telemetry.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Drawn(unittest.TestCase):
    out = None

    @classmethod
    def setUpClass(cls):
        if not shutil.which("node") or not os.path.isdir(os.path.join(SITE, "node_modules")):
            raise unittest.SkipTest("node or the site's packages are not on this machine")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-bat02.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
        lines = [ln for ln in r.stdout.splitlines() if ln.startswith("{")]
        if not lines:
            raise AssertionError("the node script printed no result: " + r.stdout[-800:] + r.stderr[-2500:])
        cls.out = json.loads(lines[-1])

    def test_bat02_what_banks_ask(self):
        self.assertEqual(self.out.get("BAT-02"), "ok")

    def test_bat08_the_credit(self):
        self.assertEqual(self.out.get("BAT-08"), "ok")

    def test_bat11_always_available(self):
        self.assertEqual(self.out.get("BAT-11"), "ok")

    def test_bat13_regulation_is_called(self):
        self.assertEqual(self.out.get("BAT-13"), "ok")

    def test_bat16_held_flat(self):
        self.assertEqual(self.out.get("BAT-16"), "ok")

    def test_bat17_degradation_and_cycles(self):
        self.assertEqual(self.out.get("BAT-17"), "ok")


class ThePage(unittest.TestCase):
    def test_bat15_a_visitor_is_shown_where_ercots_months_end(self):
        p = src(*PAGE)
        self.assertIn('const ercotWaits = asked.grid === "ercot" && lastHeld !== null && behind >= 2;', p)
        self.assertNotIn("const ercotWaits = internal &&", p)
        at = p.index('data-ercot-months-wait="1"')
        opened = p.rindex("{ercotWaits && lastHeld ? (", 0, at)
        self.assertLess(at - opened, 200, "the note hangs on that one condition")
        note = p[at:at + 700]
        self.assertIn("last twelve months end with {monthName(lastHeld)} and stay there for now.", note)
        self.assertIn("robots", note)   # the note is the one the internal view had, whole

    def test_what_was_not_reproduced_is_not_printed(self):
        # BAT-05 (about USD 61), BAT-09 (86 percent, USD 62.73), BAT-11's 6.5 percent, BAT-13's about USD 74
        for p in (PAGE, ("site", "app", "cost-of-power", "battery", "Said.tsx"), ("site", "app", "cost-of-power", "battery", "Scenarios.tsx"),
                  ("site", "lib", "battery", "said.ts"), ("site", "lib", "battery", "telemetry.ts")):
            text = src(*p)
            for typed in ("USD 61", "62.73", "6.5 percent", "USD 74", "fourteen days before"):
                self.assertNotIn(typed, text, p)
            self.assertNotIn(EM, text, p)

    def test_the_fleets_figures_are_not_typed(self):
        for p in (PAGE, ("site", "app", "cost-of-power", "battery", "Said.tsx"), ("site", "lib", "battery", "telemetry.ts")):
            text = src(*p)
            for typed in ("82 percent", "17 percent", "0.8229", "0.168", "0.181"):
                self.assertNotIn(typed, text, p)

    def test_the_method_note_says_them(self):
        note = src("docs", "methods", "battery_earns_algorithm.md")
        for said in ("Banks ask about 2.0 times of expected cash flow from a battery with no contract.",
                     "with no investment tax credit. At the 30 percent federal credit, for a project that qualifies, it would be",
                     "The battery is always available and returns 86 percent of what it takes in.",
                     "For regulation that is not so: ERCOT's batteries moved about 17 percent of an award in each hour.",
                     "Revenue is held flat in money for the life, less the fade, and so is fixed O&M.",
                     "The degradation below does not follow the cycles."):
            self.assertIn(said, note)
        self.assertNotIn(EM, note)


class TheTelemetry(unittest.TestCase):
    COLS = ("entity,variable,ts_utc,value,x_sced_runs,x_discharge_mwh,x_charge_mwh,x_base_point_mwh,x_as_regup_mwh,x_as_regdn_mwh,"
            "x_as_rrspfr_mwh,x_as_rrsffr_mwh,x_as_rrsufr_mwh,x_as_ecrs_mwh,x_as_nspin_mwh")

    def table(self, folder, lines, header=True):
        with open(os.path.join(folder, "ercot_sced_esr_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
            if header:
                f.write("# made up for a test\n# Operating days held: 2, 2030-01-01 to 2030-01-02 (local, Central).\n# Retrieved: 20300103T000000Z (UTC) by a test\n# Source: a test\n")
            f.write(self.COLS + "\n")
            for ln in lines:
                f.write(ln + "\n")

    def test_on_a_made_up_table(self):
        mod = telemetry()
        # two resources. Regulation alone in four hours: output off the base point by 0.2 of Reg Up and 0.1 of Reg Down
        # exactly; an hour with another reserve, an hour of few SCED runs and an hour of a small award are left out of that
        rows = [
            "ercot:A,net_output_mwh,2030-01-01T06:00:00Z,12,12,12,0,10,10,0,0,0,0,0,0",       # +2 = 0.2 x 10
            "ercot:A,net_output_mwh,2030-01-01T07:00:00Z,-22,12,0,-22,-20,0,20,0,0,0,0,0",    # -2 = -0.1 x 20
            "ercot:B,net_output_mwh,2030-01-01T06:00:00Z,3,12,5,-2,2,10,10,0,0,0,0,0",        # +1 = 0.2 x 10 - 0.1 x 10
            "ercot:B,net_output_mwh,2030-01-01T07:00:00Z,6,12,6,0,5,5,0,0,0,0,0,0",           # +1 = 0.2 x 5
            "ercot:B,net_output_mwh,2030-01-01T08:00:00Z,9,12,9,0,0,10,0,0,0,0,4,0",          # holds ECRS too: left out
            "ercot:B,net_output_mwh,2030-01-01T09:00:00Z,9,3,9,0,0,10,0,0,0,0,0,0",           # 3 SCED runs: left out
            "ercot:B,net_output_mwh,2030-01-01T10:00:00Z,-13,12,0,-13,0,0.4,0.2,0,0,0,0,0",   # a small award: left out
            "ercot:B,other_variable,2030-01-01T10:00:00Z,99,12,99,-99,0,0,0,0,0,0,0,0",       # not the variable
        ]
        with tempfile.TemporaryDirectory() as d:
            self.table(d, rows)
            out = mod.build(d)
        self.assertEqual(out["resources"], 2)
        self.assertEqual(out["resource_hours"], 7)
        self.assertEqual(out["discharge_mwh"], 41.0)
        self.assertEqual(out["charge_mwh"], 37.0)
        self.assertEqual(out["round_trip"], round(41 / 37, 4))
        self.assertEqual((out["first_day"], out["last_day"], out["operating_days"]), ("2030-01-01", "2030-01-02", 2))
        self.assertEqual(out["regulation"]["resource_hours"], 4)
        self.assertAlmostEqual(out["regulation"]["up"], 0.2, places=4)
        self.assertAlmostEqual(out["regulation"]["down"], 0.1, places=4)

    def test_nothing_is_written_without_the_table_or_its_days(self):
        mod = telemetry()
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(SystemExit):
                mod.build(d)
            self.table(d, ["ercot:A,net_output_mwh,2030-01-01T06:00:00Z,12,12,12,-5,10,10,0,0,0,0,0,0"], header=False)
            with self.assertRaises(SystemExit):
                mod.build(d)
            self.table(d, [])
            with self.assertRaises(SystemExit):
                mod.build(d)

    def test_the_file_the_page_reads(self):
        f = json.loads(src("site", "data", "battery_fleet_telemetry.json"))
        self.assertEqual(f["table"], "ercot_sced_esr_hourly")
        self.assertEqual(f["built_by"], "warehouse/derived/battery_fleet_telemetry.py")
        self.assertEqual(f["round_trip"], round(f["discharge_mwh"] / f["charge_mwh"], 4))
        self.assertTrue(0.5 < f["round_trip"] < 1)
        self.assertTrue(0 < f["regulation"]["up"] < 1 and 0 < f["regulation"]["down"] < 1)
        self.assertLess(os.path.getsize(os.path.join(ROOT, "site", "data", "battery_fleet_telemetry.json")), 5000)

    def test_on_the_table_itself(self):
        if not TABLES or not os.path.exists(os.path.join(TABLES, "ercot_sced_esr_hourly.csv")):
            raise unittest.SkipTest("ercot_sced_esr_hourly is not on this machine (ERW_TABLES_DIR)")
        out = telemetry().build(TABLES)
        f = json.loads(src("site", "data", "battery_fleet_telemetry.json"))
        for k in ("resources", "resource_hours", "discharge_mwh", "charge_mwh", "round_trip", "first_day", "last_day", "regulation"):
            self.assertEqual(out[k], f[k], k)


if __name__ == "__main__":
    unittest.main()
