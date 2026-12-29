"""Chain 1010, item QRY-03 (session 49101): the home-and-prompts finding says "typical", and what typical is.

Energy Research Warehouse (ERW). One of the thirty candidate findings of chain 980 (docs/state/c980/findings) read
"The average American home uses as much electricity in a day as 120,000 of Google's AI text prompts." The figure it
divides by is Google's median Gemini Apps text prompt, 0.24 Wh, and Google's paper says why it prints a median: the
spread is skewed by prompts that use far more, so the arithmetic mean is higher, and the paper prints no mean. A
reader takes "prompts" for average prompts, and 120,000 average prompts would use more than a home's day.

The sentence now says "120,000 typical Gemini text prompts", and the small line and the note say "Typical is the
median. The average is higher, and Google does not print it."

The count is worked out again where the machine holds EIA's table (the main checkout's eia_retail_sales_monthly):
the average home's 2025 sales a day over 0.24 Wh, 119,764, which is 120,000 to the nearest thousand.

    python -m unittest tests.test_c1010_qry03 -v
"""

import csv
import importlib.util
import json
import os
import statistics
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HERE = os.path.join(ROOT, "docs", "state", "c980", "findings")
SENTENCE = "The average American home uses as much electricity in a day as 120,000 typical Gemini text prompts."
TYPICAL = "Typical is the median. The average is higher, and Google does not print it."


def load(name):
    spec = importlib.util.spec_from_file_location("c980_" + name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheWords(unittest.TestCase):
    def test_the_sentence_and_the_small_line(self):
        row = next(w for w in load("words").W if w[0] == "prompt")
        self.assertEqual(row[1], SENTENCE)
        self.assertLessEqual(len(row[1].split()), 25)
        self.assertIn(TYPICAL, row[3])
        self.assertIn("Source: Google, its median Gemini text prompt, 2025; EIA, the average home, 2025", row[3])   # what it had
        self.assertIn("Pictures, video and the training of the models are not in it.", row[3])

    def test_the_note(self):
        d = load("details").D["prompt"]
        self.assertIn(TYPICAL, d[4])
        self.assertIn("It is Google's own figure for its own median text prompt (0.24 watt-hours, August 2025)", d[4])   # what it had

    def test_the_candidates_file_follows_the_words(self):
        row = next(w for w in load("words").W if w[0] == "prompt")
        with open(os.path.join(HERE, "candidates.json"), encoding="utf-8") as f:
            c = next(x for x in json.load(f)["candidates"] if x["id"] == "prompt")
        self.assertEqual((c["sentence"], c["title"], c["source"], c["size"]), tuple(row[1:]))

    def test_no_em_dash(self):
        for name in ("words.py", "details.py", "candidates.json"):
            with open(os.path.join(HERE, name), encoding="utf-8") as f:
                self.assertNotIn(chr(0x2014), f.read(), name)


class TheFigure(unittest.TestCase):
    def test_googles_figure_is_a_median(self):
        with open(os.path.join(ROOT, "site", "data", "ai_energy.json"), encoding="utf-8") as f:
            rows = json.load(f)["rows"]
        r = next(x for x in rows if x["x_subject"] == "the median Gemini Apps text prompt" and x["x_unit"] == "Wh")
        self.assertEqual(r["x_value"], 0.24)
        self.assertIn("median", r["x_printed"])

    def test_the_count_worked_out_again(self):
        path = None
        for root in (ROOT, os.environ.get("ERW_MAIN", r"C:\Users\Shared\Documents\erw")):
            p = os.path.join(root, "warehouse", "output", "eia_retail_sales_monthly.csv")
            if os.path.isfile(p):
                path = p
                break
        if not path:
            self.skipTest("EIA's retail sales table is not on this machine")
        sales, homes = {}, {}
        with open(path, encoding="utf-8", newline="") as f:
            lines = f.readlines()
        n = next(i for i, ln in enumerate(lines) if not ln.startswith("#"))      # header lines skipped by count
        for r in csv.DictReader(lines[n:]):
            e = r["entity"].split(":")
            if r["entity"].endswith(":RES") and e[2] == "US" and r["ts_utc"].startswith("2025"):
                if r["variable"] == "retail_sales":
                    self.assertEqual(r["unit"], "MWh")
                    sales[r["ts_utc"][:7]] = float(r["value"])
                elif r["variable"] == "customers":
                    homes[r["ts_utc"][:7]] = float(r["value"])
        self.assertEqual((len(sales), len(homes)), (12, 12))
        kwh_a_day = sum(sales.values()) * 1000 / statistics.mean(homes.values()) / 365
        self.assertEqual(round(kwh_a_day * 1000 / 0.24, -3), 120000)


if __name__ == "__main__":
    unittest.main()
