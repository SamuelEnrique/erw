"""Chain 1010, item FOR-14 (the words part): PJM's peak hour is not scored on /forecast while EIA's file stamps PJM's
forecast an hour early.

Energy Research Warehouse (ERW). The table of the day's peak said PJM named the peak hour exactly on 12.4 percent of
days and the ERW on 50.5. PJM's forecast, as filed on Form EIA-930, fits the demand of the next hour (the place file's
operator_filing: best_shift_hours 1, and an error under 0.8 of the unmoved one), so its highest hour is an hour off by
the stamp, not by the forecaster. Until the builder moves the hours (the item's second part, which needs a rebuild), the
operator's two rows of the peak's hour are held for ba-pjm and region-mida with the reason, in sight under the table.

  1. the rule (site/lib/predictlines.ts stampedEarly) picks ba-pjm and region-mida alone on the committed files;
  2. their pages hold the sentence, "not scored" in the operator's cells of the hour, and no figure of the file's
     operator hour_exact_pct or hour_within_1_pct; the error of the peak's size stays;
  3. Texas is as it was;
  4. the method note no longer says "most strikingly in MIDA and PJM".

    python -m unittest tests.test_c1010_for14 -v
"""

import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
PREDICT = os.path.join(SITE, "data", "predict")
SENTENCE = "PJM's forecast is stamped an hour early in EIA's file, so its peak hour is not scored here."
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


def stamped_early(ser):
    check = (ser or {}).get("operator_filing") or {}
    shift = check.get("shift_mape_last_2_years") or {}
    return check.get("best_shift_hours") == 1 and shift.get("0") and shift.get("1") is not None and shift["1"] < 0.8 * shift["0"]


def draw(queries):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        spec, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(spec, "w", encoding="utf-8") as f:
            json.dump({"queries": queries, "keep": "html"}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-forecast-draw.mjs", spec, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return {g["query"]["a"]: g["html"] for g in json.load(f)}


def words(html):
    t = re.sub(r"<title>[^<]*</title>", " ", html)
    t = re.sub(r"<[^>]+>", " ", t).replace("&#x27;", "'").replace("&amp;", "&").replace("&quot;", '"')
    return re.sub(r"\s+", " ", t)


def peak_of(html):
    at = html.index('data-fc-peak="1"')
    return html[at:html.index("</table>", at)], html[at:html.index("</table>", at) + 1200]


class AsDrawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = load("index.json")
        cls.early = sorted(p["place"] for p in cls.index["places"] if stamped_early(load(p["file"])["series"].get("demand")))
        cls.html = draw([{"a": k, "s": "demand"} for k in ["ba-pjm", "region-mida", "region-tex"]])

    def test_the_rule_picks_pjms_two_places(self):
        self.assertEqual(self.early, ["ba-pjm", "region-mida"])

    def test_the_operators_peak_hour_is_held_with_the_reason(self):
        for k in ("ba-pjm", "region-mida"):
            table, around = peak_of(self.html[k])
            op = load(f"{k}.json")["series"]["demand"]["peak"]
            self.assertNotIn("peak/last_2_years/methods/operator/hour_exact_pct", table, k)
            self.assertNotIn("peak/backtest/methods/operator/hour_exact_pct", table, k)
            self.assertNotIn("peak/last_2_years/methods/operator/hour_within_1_pct", table, k)
            self.assertNotIn("peak/backtest/methods/operator/hour_within_1_pct", table, k)
            # the figure the table printed: the operator's share of days with the hour exactly right, as the page writes it
            for span in ("last_2_years", "backtest"):
                was = op[span]["methods"]["operator"]["hour_exact_pct"]
                self.assertNotIn(f'data-raw="{was}"', table, k)
            self.assertEqual(table.count(">not scored<"), 4, k)
            self.assertIn(SENTENCE, words(around), k)
            # in sight: the sentence is no hover alone and stands in no closed fold
            self.assertRegex(around, r'<p[^>]*data-fc-peak-held="[^"]*"[^>]*>', k)
            # what stays: the error of the peak's size, and the ERW's own hour
            self.assertIn("peak/last_2_years/methods/operator/mape", table, k)
            self.assertIn("peak/last_2_years/methods/erw/hour_exact_pct", table, k)
            self.assertNotIn(EM, self.html[k])

    def test_texas_is_as_it_was(self):
        table, around = peak_of(self.html["region-tex"])
        self.assertIn("peak/last_2_years/methods/operator/hour_exact_pct", table)
        self.assertNotIn("not scored", table)
        self.assertNotIn("stamped an hour early", words(around))


class TheWords(unittest.TestCase):
    def test_the_method_note(self):
        note = src("docs", "methods", "predict.md")
        self.assertNotIn("most strikingly in MIDA and PJM", note)
        self.assertNotIn("most strikingly", note)
        self.assertIn("stamped an hour early", note)

    def test_the_sentence_is_written_once(self):
        self.assertEqual(src("site", "lib", "predictlines.ts").count("is stamped an hour early in EIA's file, so its peak hour is not scored here."), 1)
        self.assertNotIn(EM, src("site", "lib", "predictlines.ts"))


if __name__ == "__main__":
    unittest.main()
