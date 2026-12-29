"""Chain 1010, item TEA-03 (session 49101): California, August 2020, in "When the grid broke".

Energy Research Warehouse (ERW). Question 2 closed with "The outages came before demand peaked: supply fell short, not
demand alone." The hours say more. Rotating outages came on 14 and 15 August as the sun set. The highest hour of demand
was on the 18th (46,643 MW, against 46,024 MW on the 14th), and the highest hour of demand less wind and solar, what
every other plant had to meet, was on the 14th (41,499 MW in the hour from 7 p.m. Pacific, against 41,322 MW).

Now the question closes with "The outages of 14 and 15 August came as the sun set. The 18th had the higher demand, and
the 14th the higher demand less wind and solar.", composed by site/lib/caisoaugust.ts from
site/data/caiso_aug2020_net.json, and its steps print the two peaks with their check keys. No new question.

    python -m unittest tests.test_c1010_tea03 -v
"""

import csv
import importlib.util
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
MAIN_TABLES = os.environ.get("ERW_TABLES") or os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def builder():
    spec = importlib.util.spec_from_file_location("caiso_aug2020_net", os.path.join(ROOT, "warehouse", "derived", "caiso_aug2020_net.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TEA03(unittest.TestCase):
    def test_the_file_is_what_the_builder_writes(self):
        m = builder()
        self.assertEqual(m.main(["--check", "--tables", os.path.join(ROOT, "no-such-folder")]), 0)       # from the file's own hours
        d = json.loads(src("site", "data", "caiso_aug2020_net.json"))
        self.assertEqual(d["outage_days"], ["2020-08-14", "2020-08-15"])
        self.assertEqual((d["days"]["2020-08-14"]["peak_demand_mw"], d["days"]["2020-08-18"]["peak_demand_mw"]), (46024.0, 46643.0))
        self.assertEqual((round(d["days"]["2020-08-14"]["peak_net_mw"]), round(d["days"]["2020-08-18"]["peak_net_mw"])), (41499, 41322))
        self.assertEqual((d["days"]["2020-08-14"]["peak_net_hour_local"], d["days"]["2020-08-18"]["peak_net_hour_local"]), (19, 18))

    def test_the_file_agrees_with_the_tables_when_they_are_here(self):
        if not all(os.path.isfile(os.path.join(MAIN_TABLES, t + ".csv")) for t in ("eia930_ba_demand_hourly", "caiso_fuel_supply_history")):
            self.skipTest("the two tables are not on this machine (set ERW_TABLES to read them)")
        self.assertEqual(builder().main(["--check", "--tables", MAIN_TABLES]), 0)

    def test_the_two_peaks_are_the_event_tables_own(self):
        path = os.path.join(MAIN_TABLES, "event_window_daily.csv")
        if not os.path.isfile(path):
            self.skipTest("event_window_daily is not on this machine (set ERW_TABLES to read it)")
        got = {}
        with open(path, encoding="utf-8", newline="") as f:
            for line in f:
                if line.startswith("eia930:CISO,demand_max_mw,2020-08-1") and "caiso_heat_2020" in line:
                    row = next(csv.reader([line]))
                    got[row[2][:10]] = float(row[3])
        self.assertEqual((got["2020-08-14"], got["2020-08-18"]), (46024.0, 46643.0))

    def test_the_question_prints_the_peaks_and_the_sentence(self):
        p = src("site", "lib", "problems.ts")
        c2 = p[p.index('const cai = await ev("caiso_heat_2020"'):p.index('const pj = await ev("elliott_2022"')]
        self.assertIn('const cmw = await ev("caiso_heat_2020", "eia930:CISO", "demand_max_mw");', c2)
        self.assertIn('r(M14, "caiso_heat_2020", "MW")', c2)
        self.assertIn('r(MH, "caiso_heat_2020", "MW")', c2)
        self.assertIn('calc("diff", CH, C14, "percentage points"), "."], ...peaks],', c2)
        self.assertIn("why: august2020Words(),", c2)
        self.assertNotIn('why: "The outages came before demand peaked: supply fell short, not demand alone."', p)
        self.assertEqual(p.count('id: "c2"'), 1)
        self.assertNotIn('id: "c6"', p)                                                                  # no new question
        self.assertIn("The outages of ${Number(first.slice(8, 10))} and ${Number(second.slice(8, 10))} August came as the sun set.",
                      src("site", "lib", "caisoaugust.ts"))

    def test_the_sentence_is_composed_from_the_file(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or site/node_modules is not on this machine")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-c1010-tea03.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        self.assertIn("ok: test-c1010-tea03", r.stdout)

    def test_the_note_and_the_replication_follow(self):
        note = src("docs", "methods", "problem_sets.md")
        self.assertIn("the 18th had the higher demand, and the 14th the higher demand less wind and solar (41,499 MW", note)
        self.assertIn('o.put(r.key("eia930:CISO", "demand_max_mw", c14), cmw[c14])', src("replication", "problem_sets", "replicate.py"))
        for parts in (("site", "lib", "caisoaugust.ts"), ("warehouse", "derived", "caiso_aug2020_net.py"), ("site", "data", "caiso_aug2020_net.json")):
            self.assertNotIn(chr(0x2014), src(*parts), parts)


if __name__ == "__main__":
    unittest.main()
