"""Chain 1010, item TEA-04 (session 49101): why Uri's price stood at the cap, and how much of the money came after.

Energy Research Warehouse (ERW). The problem sets said that Uri's prices "sat at the cap for days" and gave no reason;
the Uri page said the price was "held at the market's ceiling" and did not say who held it or why.

Now, in the first question of "When the grid broke" and on /events/uri-2021: "While customers were being cut off, the
price ERCOT's market computed fell as low as 1,549 dollars in one hour of 15 February, so the Public Utility
Commission of Texas ordered it held at the cap." And in the storm question of "Networks and money": "28 percent of the
storm's money came in the 33 hours after the last order to cut load was lifted."

Neither figure is typed. warehouse/derived/uri_after_shed.py writes site/data/uri_after_shed.json from the merchant
snapshot's hourly hub prices (the lowest hour of 15 February 2021 is 1,549.16; the price stood at the cap for all of
18 February and the first nine hours of the 19th, 33 hours) and Texas's hourly solar output of 19 February (to split
that day's money at 09:00: 28.41 percent). site/lib/uristorm.ts writes the sentences from the file. The keyed figures
of both questions stay as they were.

    python -m unittest tests.test_c1010_tea04 -v
"""

import importlib.util
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
MAIN_TABLES = os.path.join(ROOT, "warehouse", "output")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def builder():
    path = os.path.join(ROOT, "warehouse", "derived", "uri_after_shed.py")
    if not os.path.isfile(path):
        raise AssertionError("warehouse/derived/uri_after_shed.py is not there")
    spec = importlib.util.spec_from_file_location("uri_after_shed", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheFile(unittest.TestCase):
    def test_the_file_is_what_the_script_writes_from_the_snapshot(self):
        m = builder()
        old = json.loads(src("site", "data", "uri_after_shed.json"))
        self.assertEqual(src("site", "data", "uri_after_shed.json"),
                         m.text(old["split_day_solar_mw_by_local_hour"], old["split_day_solar_from"]))

    def test_the_figures(self):
        d = json.loads(src("site", "data", "uri_after_shed.json"))
        self.assertEqual((d["low_day"], d["low_usd_mwh"], d["low_hour_local"]), ("2021-02-15", 1549.16, 14))
        self.assertEqual((d["after_from"], d["after_to"], d["hours_after"]), ("2021-02-18T00:00", "2021-02-19T09:00", 33))
        self.assertEqual(d["share_after_pct"], 28.41)

    def test_the_solar_hours_are_the_tables_where_it_is_on_the_machine(self):
        m = builder()
        hours, _ = m.table_hours(MAIN_TABLES)
        if hours is None:
            self.skipTest("eia930_region_fuel_hourly is not on this machine")
        self.assertEqual(hours, json.loads(src("site", "data", "uri_after_shed.json"))["split_day_solar_mw_by_local_hour"])


class TheWords(unittest.TestCase):
    def test_the_problem_sets_print_both_sentences_from_the_lib(self):
        p = src("site", "lib", "problems.ts")
        self.assertIn('import { uriAfterShedWords, uriOrderWords } from "@/lib/uristorm";', p)
        c1 = p[p.index('id: "c1"'):p.index('id: "c1"') + 2500]
        self.assertIn("${uriOrderWords()}", c1[c1.index("why:"):c1.index("why:") + 400])
        self.assertIn("Scarcity pricing lets the price rise to the cap when supply fails", c1)          # what it had
        e5 = p[p.index('id: "e5"'):p.index('id: "e5"') + 3500]
        why = e5[e5.index("why:"):e5.index("why:") + 500]
        self.assertIn("uriAfterShedWords()", why)
        self.assertIn("Uri's prices sat at the cap for days", why)                                       # what it had

    def test_the_uri_page_prints_the_first_sentence_outside_any_fold(self):
        page = src("site", "app", "events", "uri-2021", "page.tsx")
        self.assertIn('import { uriOrderWords } from "@/lib/uristorm";', page)
        at = page.index('<span data-uri-order="1">{uriOrderWords()}</span>')
        self.assertLess(page.index('data-uri-ceiling="1"'), at)
        para = page[page.rindex("<p", 0, at):at]
        self.assertNotIn("<details", para)
        self.assertNotIn("<Fold", para)

    def test_no_figure_is_typed(self):
        for p in (("site", "lib", "uristorm.ts"), ("site", "lib", "problems.ts"), ("site", "app", "events", "uri-2021", "page.tsx")):
            code = "\n".join(ln.split("//")[0] for ln in src(*p).split("\n"))
            self.assertNotIn("1,549", code, p)
            self.assertNotIn("33 hours", code, p)
            self.assertNotIn("28 percent", code, p)
            self.assertNotIn(chr(0x2014), src(*p))

    def test_the_sentences_and_the_count(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or site/node_modules is not on this machine")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-c1010-tea04.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        self.assertIn("ok: test-c1010-tea04", r.stdout)


if __name__ == "__main__":
    unittest.main()
