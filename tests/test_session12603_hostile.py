"""Session 12603 (chain 810, 4 December 2026): window 3's hostile read of the daily Research findings, rows R2 and R4 to
R10 (docs/reviews/scv-2026-12-04/hostile-read.md on main), mended in the builder (build_queue.py), the findings file it
writes, the review document's writer (write_doc.py) and the page's facts (Daily.tsx, lib/dailyrules.ts). No figure
moved: only words. One plain-sentence test per row.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "docs", "reviews", "scv-2026-12-04", "research-queue")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def finding(fid):
    for f in json.loads(src("site", "data", "findings", "daily", "findings.json")):
        if f["id"] == fid:
            return f
    raise AssertionError(f"no finding {fid}")


def written_doc():
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "research-queue.md")
        p = subprocess.run([sys.executable, os.path.join(QUEUE, "write_doc.py"), out], capture_output=True, text=True, encoding="utf-8", timeout=120)
        if p.returncode != 0:
            raise AssertionError(p.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return f.read()


class HostileRead(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = written_doc()
        cls.builder = src("docs", "reviews", "scv-2026-12-04", "research-queue", "build_queue.py")

    def test_r2_the_review_document_says_the_sentences_the_page_shows(self):
        """R2: the document the owner approves is written from the findings file, so it says gas 40.9 percent and
        Virginia 87 TWh of 1,503, the page's figures, and every finding's sentence word for word."""
        for f in json.loads(src("site", "data", "findings", "daily", "findings.json"))[:14]:
            self.assertIn(f"- **The figure:** {f['sentence']}", self.doc, f["id"])
        self.assertIn("natural gas generated 40.9 percent in 2025", self.doc)
        self.assertIn("Virginia bought 87 TWh of electricity in 2025, number 4 among the states, of 1,503 TWh", self.doc)
        self.assertNotIn("natural gas generated 40.8", self.doc)

    def test_r4_the_co2_finding_names_both_scopes(self):
        """R4: the power sector's CO2 is divided by every sector's generation, and the title and sentence say both."""
        f = finding("power_co2_per_mwh")
        self.assertTrue(f["title"].startswith("Power-sector CO2 per MWh of all U.S. generation, "))
        self.assertIn("electric power sector emitted 362 kg of CO2 per MWh of all U.S. net generation in 2022", f["sentence"])
        self.assertIn("power-sector CO2 per MWh of all sectors' generation", f["source"])
        self.assertLessEqual(len(f["source"]), 320)
        self.assertNotIn("CO2 emitted per MWh of U.S. electricity", self.builder)

    def test_r5_the_datacenter_sentence_says_nominal(self):
        """R5: the datacenter construction dollars are nominal, said in the sentence itself."""
        f = finding("datacenter_construction")
        self.assertTrue(f["sentence"].endswith("against USD 1.8 billion in 2014, in nominal dollars."), f["sentence"])

    def test_r6_the_reactor_finding_is_the_average_reported_reactor(self):
        """R6: an unweighted mean over the reactors reported, units at 0 counted: the average reported reactor's power
        level, not the fleet's output."""
        f = finding("reactor_output_by_week")
        self.assertIn("the average reported U.S. reactor ran at 97.4 percent of full power", f["sentence"])
        self.assertIn("reactors reported at 0 percent included", f["sentence"])
        self.assertNotIn("fleet", f["sentence"])
        self.assertTrue(f["title"].startswith("U.S. reactor power level by week of the year, "))

    def test_r7_the_ercot_title_says_percent_of_the_all_hours_mean(self):
        """R7: the ERCOT chart is a percent of each zone's all-hours mean, and its title says so."""
        f = finding("ercot_midday_price")
        self.assertEqual(f["title"], "Midday real-time price as a percent of the all-hours mean")
        self.assertNotIn("Midday power price", self.builder)

    def test_r8_no_word_on_chance_only_arithmetic_checked_two_ways(self):
        """R8: the review document says the arithmetic was checked two ways and says nothing of chance."""
        self.assertIn("the arithmetic of all 734 figures was checked two ways", self.doc)
        self.assertEqual(self.doc.count("figures checked two ways."), 14)
        for gone in ("by chance", "p under", "734 of 734", "Sign-flip"):
            self.assertNotIn(gone, self.doc)
        self.assertNotIn("734 of 734", src("site", "app", "research", "page.tsx"))

    def test_r9_the_facts_say_when_the_publishers_data_were_taken(self):
        """R9: each finding's facts say the day the warehouse took its table from the publisher beside the ERW's read."""
        daily = src("site", "components", "research", "Daily.tsx")
        self.assertIn("<time dateTime={f.read}>{dayWords(f.read)}</time> from the warehouse; {takenWords(f)}</dd>", daily)
        rules = src("site", "lib", "dailyrules.ts")
        self.assertIn("return `taken from the publisher on ${dayWords(f.retrieved)}${f.table.length > 1 ? \" (the earliest of its tables)\" : \"\"}`;", rules)
        self.assertIn("**Taken from the publisher:** 2 October 2026 (the earliest of its tables). **Read by the ERW:** 4 December 2026.", self.doc)
        for f in json.loads(src("site", "data", "findings", "daily", "findings.json")):
            self.assertLessEqual(f["retrieved"], f["read"], f["id"])

    def test_r10_the_queue_wait_says_2014_was_a_high_year_from_the_tables_figures(self):
        """R10: 2014 (3.9 years) was a high year: every year from 2015 to 2020 had a lower median, 2021 a higher one, as
        the chart's own figures show."""
        f = finding("queue_wait_to_operation")
        self.assertIn("against 3.9 years for those of 2014, a high year: the median was lower in every year from 2015 to 2020.", f["sentence"])
        v = {r["label"]: r["value"] for r in f["chart"]["rows"]}
        self.assertTrue(all(v[str(y)] < v["2014"] for y in range(2015, 2021)))
        self.assertGreaterEqual(v["2021"], v["2014"])


if __name__ == "__main__":
    unittest.main()
