"""Session 30010 (chain 970): the utilities' SEC filings on the Datacenters grid view. The two built files agree with each
other; the builder refuses what the page may not draw; a figure's check reads the file's own row."""
import csv
import json
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import utility_filings_view as v  # noqa: E402

DOC = os.path.join(ROOT, "site", "data", "datacenter", "utility_filings.json")
CSV = os.path.join(ROOT, "site", "public", "datacenter", "erw_2026_utility_large_load_filings.csv")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Built(unittest.TestCase):
    def setUp(self):
        self.doc, self.rows = json.loads(src("site", "data", "datacenter", "utility_filings.json")), {r["id"]: r for r in v.rd(CSV)}

    def test_every_drawn_figure_is_the_files_own_row(self):
        for x in self.doc["lines"] + self.doc["parts"]:
            r = self.rows[x["id"]]
            self.assertEqual((float(r["mw"]), r["stage"], r["filed"], r["source_url"], r["state"] or None), (x["mw"], x["stage"], x["filed"], x["url"], x["state"]))
            self.assertEqual(r["not_sure"] or None, x["unsure"])

    def test_counts_are_the_files(self):
        self.assertEqual(self.doc["rows"], len(self.rows))
        self.assertEqual(self.doc["rows_not_sure"], sum(1 for r in self.rows.values() if r["not_sure"]))
        self.assertEqual(self.doc["rows_not_sure"], 47)      # ruling Q1: the 47 unsure rows are marked

    def test_every_row_is_from_the_sec(self):
        self.assertTrue(all(r["source_url"].startswith("https://www.sec.gov/Archives/") for r in self.rows.values()))

    def test_the_gigawatt_list_is_signed_and_large_enough(self):
        by = {x["id"]: x for x in self.doc["lines"] + self.doc["parts"]}
        for i in self.doc["one_customer"] + self.doc["several"]:
            self.assertEqual(by[i]["stage"], "under agreement")
            self.assertGreaterEqual(by[i]["mw"], 1000)
        self.assertTrue(all(by[i]["one"] for i in self.doc["one_customer"]))
        self.assertFalse(any(by[i]["unsure"] for i in self.doc["one_customer"]))


class Refuses(unittest.TestCase):
    ROW = dict(event_id="c925:0000000000000001", event_date="2026-11-01", status="asked", mw="500", parties="A Co", source_url="https://www.sec.gov/Archives/a",
               x_grid="ERCOT", x_state="TX", x_slug="a", x_whose="the company's own", x_load_kind="data centers", x_parent="A", x_form="10-Q", x_measure_words="")
    LINE = dict(event_id="c925:0000000000000001", grid="ercot", company="A", says="s", caution="", one_customer="no")

    def wrong(self, row=None, line=None, again=False):
        r, c = {**self.ROW, **(row or {})}, {**self.LINE, **(line or {})}
        return v.build([r], [c, c] if again else [c], [], [])[2]

    def test_a_good_line_passes(self):
        self.assertEqual(self.wrong(), [])

    def test_each_rule(self):
        for kw in (dict(row={"x_whose": "a grid operator's"}), dict(row={"x_load_kind": "not data centers: oil"}), dict(row={"status": "not stated"}), dict(row={"x_grid": "PJM"}),
                   dict(line={"grid": "elsewhere"}), dict(line={"event_id": "c925:0000000000000002"}), dict(again=True)):
            self.assertTrue(self.wrong(**kw), kw)


class Page(unittest.TestCase):
    def test_the_view_draws_it_and_the_checker_reads_the_file(self):
        self.assertIn("<UtilityFilings />", src("site", "app", "datacenters", "page.tsx"))
        self.assertIn('p[0] === "llf"', src("site", "scripts", "check-values.mjs"))
        body = src("site", "app", "datacenters", "UtilityFilings.tsx")
        self.assertIn("Do not add these figures", body)
        self.assertEqual(set(re.findall(r'\["([a-z]+)", "', src("site", "lib", "datacenter", "filings.ts"))), set(v.ORDER))


if __name__ == "__main__":
    unittest.main()
