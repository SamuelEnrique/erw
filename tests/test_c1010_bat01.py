"""Chain 1010, item BAT-01: a modeled battery "would have earned", and real batteries earned far less.

Energy Research Warehouse (ERW). /cost-of-power/battery said in its lead and in three more sentences that a battery
"earned" what the model gives it. The battery is a model. The owner's list (chain 1010, BAT-01): "earned" becomes
"would have earned", and under the headline the page says "Real batteries earned far less. From February to July 2026
this battery would have earned USD 31.19 per kW; Texas's whole fleet, which holds 1.83 hours on average, earned 7.17.",
the pair taken from the awards page's data. The three question headings stay.

  1. the words: the lead, the bad month's note and its choice in the box, the largest month's sentence and the line of
     the years say "would have earned"; the heading "What did it earn?" stands; "earned" alone is said only of real
     batteries;
  2. the pair, added up here in Python from the page file (site/data/battery_real_fleet.json): over the months the
     fleet's table holds whole, the model's 4-hour battery on perfect foresight makes USD 31.19 per kW and the fleet
     USD 7.17, February to July 2026;
  3. the file is what its script gives from the two tables, and each month is the table's own row, where the tables
     are on the machine (warehouse/output, or the folder ERW_TABLES_DIR names); the script writes nothing when no
     month is whole (made-up tables of a few rows, used only to test that refusal and the reader);
  4. the page's own arithmetic and the sentence as drawn (node, without a build; skipped where node or the site's
     packages are absent);
  5. the page makes no new read of the live set, draws the sentence under the headline for ERCOT only, and the note
     says how it is counted.

    python -m unittest tests.test_c1010_bat01 -v
"""

import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
HAVE_TABLES = all(os.path.isfile(os.path.join(TABLES, t + ".csv")) for t in ("ercot_storage_rt_monthly", "battery_stack_monthly"))
EM = chr(0x2014)
BATTERY = ("site", "app", "cost-of-power", "battery")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def code(text):
    """A file without its comments, so that a comment's words are not taken for the page's."""
    text = re.sub(r"\{/\*.*?\*/\}", "", text, flags=re.S)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return "\n".join(line.split("   // ")[0] for line in text.splitlines() if not line.lstrip().startswith("//"))


def page_file():
    return json.loads(src("site", "data", "battery_real_fleet.json"))


class TheWords(unittest.TestCase):
    def test_the_lead(self):
        page = src(*BATTERY, "page.tsx")
        self.assertIn("lead={<>What a grid battery would have earned from energy and from ancillary services together, by year and by stream,", page)

    def test_the_bad_month(self):
        self.assertIn("to {monthName(w36.to)} would have earned this or less", src(*BATTERY, "Scenarios.tsx"))
        self.assertIn('words: "one month in ten of the last 36 would have earned this or less"', src("site", "lib", "battery", "view.ts"))

    def test_the_largest_month(self):
        self.assertIn("percent of everything this battery would have earned in the {held.length} months held;", src(*BATTERY, "page.tsx"))

    def test_the_line_of_the_years(self):
        years = src(*BATTERY, "Years.tsx")
        self.assertIn("one cycle a day, would have earned {one(bw.high)} in its highest whole year held and {one(bw.low)} in its", years)

    def test_the_question_headings_stay(self):
        page = src(*BATTERY, "page.tsx")
        self.assertIn('<ToolSection title="What did it earn?" id="earned">', page)

    def test_earned_alone_is_said_only_of_real_batteries(self):
        keep = {
            "page.tsx": ["with a full year of operation earned about USD"],                   # CAISO's market monitor, real batteries
            "Scenarios.tsx": [], "Years.tsx": [],
            "RealFleet.tsx": ["Real batteries earned", "on average, earned"],              # the fleet's own figure
        }
        for name, want in keep.items():
            text = code(src(*BATTERY, name))
            text = re.sub(r'id="earned"|#earned\b|"earned"', "", text)                        # the section's anchor, not a sentence
            bare = [m.start() for m in re.finditer(r"\bearned\b", text)
                    if not re.search(r"would (?:not )?have $", text[max(0, m.start() - 16):m.start()])]
            got = [text[max(0, i - 40):i + 18] for i in bare]
            self.assertEqual(len(got), len(want), f"{name}: {got}")
            for w in want:
                self.assertTrue(any(w in text[max(0, i - 60):i + 40] for i in bare), f"{name}: {w}")


class ThePair(unittest.TestCase):
    def test_added_up_from_the_page_file(self):
        d = page_file()
        self.assertEqual(d["months"], ["2026-02", "2026-03", "2026-04", "2026-05", "2026-06", "2026-07"])
        self.assertEqual(sorted(d["fleet"]), d["months"])
        self.assertEqual(round(sum(d["fleet"][m] for m in d["months"]) / 1000, 2), 7.17)
        self.assertEqual(round(sum(d["model"]["foresight_4h"][m] for m in d["months"]) / 1000, 2), 31.19)
        self.assertEqual((d["fleet_table"], d["fleet_entity"], d["fleet_variable"]), ("ercot_storage_rt_monthly", "ercot:esr_fleet", "revenue_market_hub_usd_per_mw"))
        self.assertEqual((d["model_table"], d["model_entity"]), ("battery_stack_monthly", "ercot:HB_HUBAVG"))
        self.assertEqual(sorted(d["model"]), sorted(f"{s}_{h}h" for s in ("dayahead", "foresight") for h in (2, 4, 8)))
        for case, months in d["model"].items():
            self.assertTrue(set(months) <= set(d["months"]), case)        # never a month the fleet's table does not hold whole
        self.assertFalse(set(d["partial"]) & set(d["months"]))

    def test_no_whole_month_writes_nothing_and_a_hash_drops_no_row(self):
        import battery_real_fleet as b
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "site", "data"))
            head = "# Retrieved: made-up rows, used only to test the script\nentity,variable,ts_utc,value,note\n"
            with open(os.path.join(tmp, "ercot_storage_rt_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write(head)
                f.write("ercot:esr_fleet,days_held,2026-08-01T00:00:00Z,27,unit #2\n")
                f.write("ercot:esr_fleet,days_in_month,2026-08-01T00:00:00Z,31,\n")
                f.write("ercot:esr_fleet,revenue_market_hub_usd_per_mw,2026-08-01T00:00:00Z,1000,\n")
                f.write("ercot:esr_class_under_2h,revenue_market_hub_usd_per_mw,2026-08-01T00:00:00Z,5,\n")
            with open(os.path.join(tmp, "battery_stack_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write(head)
            by, said = b.rows_of(os.path.join(tmp, "ercot_storage_rt_monthly.csv"), "ercot:esr_fleet", {"days_held", "days_in_month"})
            self.assertEqual(by, {"days_held": {"2026-08": 27.0}, "days_in_month": {"2026-08": 31.0}})
            self.assertEqual(said, ["Retrieved: made-up rows, used only to test the script"])
            with self.assertRaises(RuntimeError):
                b.build(tmp)
            self.assertEqual(b.main(["--in-dir", tmp, "--site-dir", os.path.join(tmp, "site")]), 1)
            self.assertEqual(os.listdir(os.path.join(tmp, "site", "data")), [])

    @unittest.skipUnless(HAVE_TABLES, "the two tables are not on this machine")
    def test_each_month_is_the_tables_own_row(self):
        d = page_file()

        def table(name, entity):
            with open(os.path.join(TABLES, name + ".csv"), encoding="utf-8", newline="") as f:
                body = [line for line in f if not line.startswith("#")]
            return {(r["variable"], r["ts_utc"][:7]): float(r["value"]) for r in csv.DictReader(body) if r["entity"] == entity}

        fleet, model = table(d["fleet_table"], d["fleet_entity"]), table(d["model_table"], d["model_entity"])
        for m in d["months"]:
            if ("days_held", m) not in fleet:       # a month the table has since dropped is not compared
                continue
            self.assertEqual(fleet[("days_held", m)], fleet[("days_in_month", m)], m)
            self.assertAlmostEqual(fleet[(d["fleet_variable"], m)], d["fleet"][m], places=4, msg=m)
            # the fleet's figure is its day-ahead awards and its real-time deviations, added
            self.assertAlmostEqual(fleet[("revenue_da_usd_per_mw", m)] + fleet[("revenue_rt_deviation_hub_usd_per_mw", m)], d["fleet"][m], delta=0.01)
            for case, months in d["model"].items():
                self.assertAlmostEqual(model[(f"{case}_revenue_total_usd_per_mw", m)], months[m], places=4, msg=f"{case} {m}")
                self.assertEqual(model[(f"{case}_days_held", m)], model[(f"{case}_days_in_month", m)], f"{case} {m}")

    @unittest.skipUnless(HAVE_TABLES and not os.environ.get("ERW_TABLES_DIR"), "the tables of this checkout are not on this machine")
    def test_the_file_is_what_the_script_gives_today(self):
        # only against this checkout's own tables: a newer month of ERCOT's disclosures in another folder is not a fault of the file
        import battery_real_fleet as b
        self.assertEqual(b.build(TABLES), page_file())


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are absent")
class TheSentenceAsDrawn(unittest.TestCase):
    def test_drawn(self):
        r = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-bat01.mjs"], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-3000:] + (r.stderr or "")[-3000:])


class ThePage(unittest.TestCase):
    def test_under_the_headline_for_ercot_only_and_no_new_read(self):
        page = src(*BATTERY, "page.tsx")
        self.assertRegex(page, r"<BatteryHeadline ms=\{ms\} x=\{x\} gridName=\{g\.name\} gridFrom=\{g\.from\} />\s*\n\s*\{/\*[^\n]*BAT-01[^\n]*\*/\}\s*\n\s*\{real \? <RealFleet ")
        self.assertIn('const real = x.grid === "ercot" && g.entity === REAL_FLEET.model_entity && read.ok ? realFleet(x.strat, x.dur) : null;', page)
        self.assertEqual(page.count("rest<"), 0)
        self.assertEqual(src(*BATTERY, "read.ts").count("rest<"), 2)                 # as tests 148 and 178 hold it
        self.assertIn('import data from "@/data/battery_real_fleet.json";', src("site", "lib", "battery", "realfleet.ts"))
        self.assertIn('<a id="real-fleet"></a>', src("docs", "methods", "battery_earns_algorithm.md"))
        self.assertIn("const REAL_FLEET_NOTE = `${ALGORITHM}#real-fleet`;", page)

    def test_the_fleets_hours_carry_their_source(self):
        lib = src("site", "lib", "battery", "realfleet.ts")
        self.assertIn("hours: 1.83", lib)
        self.assertIn("Potomac Economics", lib)
        self.assertIn("https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf", lib)
        # no figure of the pair is typed: the page adds both up from the file
        for typed in ("31.19", "7.17"):
            for p in (("site", "lib", "battery", "realfleet.ts"), (*BATTERY, "RealFleet.tsx"), (*BATTERY, "page.tsx")):
                self.assertNotIn(typed, code(src(*p)), f"{typed} in {p[-1]}")

    def test_the_note(self):
        n = src("docs", "methods", "battery_earns_algorithm.md")
        self.assertIn("Real batteries earned far less", n)
        self.assertIn("`ercot_storage_rt_monthly`", n)
        self.assertIn("would have earned", n)

    def test_no_em_dash(self):
        for p in ((*BATTERY, "Scenarios.tsx"), (*BATTERY, "Years.tsx"), (*BATTERY, "page.tsx"), (*BATTERY, "RealFleet.tsx"),
                  ("site", "lib", "battery", "view.ts"), ("site", "lib", "battery", "realfleet.ts"), ("docs", "methods", "battery_earns_algorithm.md"),
                  ("tests", "test_c1010_bat01.py"), ("site", "scripts", "test-c1010-bat01.mjs"), ("site", "data", "battery_real_fleet.json"),
                  ("warehouse", "derived", "battery_real_fleet.py")):
            self.assertNotIn(EM, src(*p), "/".join(p))


if __name__ == "__main__":
    unittest.main()
