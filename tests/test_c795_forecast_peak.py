"""/forecast, the day's peak table in "Every place", read from one file (decided by chain 795 on 29 November 2026:
docs/reviews/rulings-decided-2026-11-29.md). Energy Research Warehouse (ERW). The score file holds the 64 places' scores of
the day's peak (series demand_peak, cut last_2_years), so no place file is opened for the table; they are held here equal to
the place files' own records. site/scripts/test-forecast-peak.mjs draws the table from its fixture.

    python -m pytest -q tests/test_c795_forecast_peak.py
"""
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
PREDICT = os.path.join(SITE, "data", "predict")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


class OneFile(unittest.TestCase):
    def test_the_table_opens_no_place_file(self):
        view = src("site", "app", "forecast", "view.tsx")
        block = view[view.index("function AllPlacesPeak("):view.index("/** How /demand's country view")]
        self.assertIn('scoresByPlace(scores, "demand_peak", "last_2_years")', block)
        for words in ("predictPlace", "p.file", ".sort("):
            self.assertNotIn(words, block)
        self.assertIn('words="not built yet"', block)
        self.assertIn('{q.s === "demand" ? <AllPlacesPeak', view)

    def test_the_score_file_holds_what_the_place_files_hold(self):
        scores, index = load("scores.json"), load("index.json")
        cols = scores["rows_columns"]
        rows = {(r[0], r[2]): dict(zip(cols, r)) for r in scores["rows"] if r[1] == "demand_peak" and r[3] == "last_2_years"}
        shown = [p for p in index["places"] if p["series"]["demand"]["status"] == "shown"]
        self.assertGreater(len(shown), 60)
        for p in shown:
            pk = load(p["file"])["series"]["demand"]["peak"]["last_2_years"]
            for m in ("erw", "operator", "yesterday", "week_ago"):
                r, v = rows.get((p["place"], m)), pk["methods"].get(m)
                self.assertIsNotNone(r, (p["place"], m))
                if v is None:
                    self.assertIsNone(r["mae"], (p["place"], m))
                else:
                    self.assertEqual((r["hours"], r["mae"], r["mape"]), (pk["days"], v["mae"], v["mape"]), (p["place"], m))

    def test_the_note(self):
        n = src("docs", "methods", "predict.md")
        self.assertIn("**On the page, every place** (decided by chain 795 on 29 November 2026", n)
        self.assertIn("rows of the series `demand_peak` (cuts `all` and `last_2_years`", src("docs", "state", "page_files_predict.md"))

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_drawing(self):
        out = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/test-forecast-peak.mjs"], cwd=SITE,
                             capture_output=True, text=True, encoding="utf-8", timeout=600)
        self.assertEqual(out.returncode, 0, out.stdout[-3000:] + out.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
