"""Chain 1010, items FOR-01 and FOR-02: /forecast sets the operator's forecast beside the ERW's only where the two
measure the same demand.

Energy Research Warehouse (ERW). The sentence above the charts said "The ERW's was closer" than the operator's in 18 of
the 64 places on the files of 25 December 2026. In all but one of them the forecast the operator files on Form EIA-930
does not cover the demand it is scored against: ERW's own check flags a month of the 30 days (a level more than 5
percent off for a whole month), or the authority is one of the eight EIA itself says not to compare, or the place is
California, where EIA's demand counts the charging of the grid's batteries and CAISO's forecast does not.

The rule (site/lib/predict.ts operatorRule): the operator is the rival only if no month of the 30 days is flagged in the
place file's operator_filing, the authority is not AVA, FPC, GVL, LGEE, PSEI, SEC, SPA or TEPC, and the place is not
ba-ciso or region-cal. Otherwise the rival is the better simple guess, the paragraph says why, and the tables of every
place print "not comparable" in the operator's cell.

  1. the rule, worked out here from the committed files without the site's code, is what the page draws for every place;
  2. no place the rule sets aside says the ERW or the operator was closer than the other;
  3. California's words and the other places' words, as drawn;
  4. the tables of every place;
  5. the method note no longer says the ERW is ahead outright in the Northwest;
  6. the four endings of session 30033 stay.

    python -m unittest tests.test_c1010_for01 -v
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
EIGHT = {"AVA", "FPC", "GVL", "LGEE", "PSEI", "SEC", "SPA", "TEPC"}
CALIFORNIA = {"ba-ciso", "region-cal"}
EM = chr(0x2014)
NOT_SAME = "The forecast this operator files with EIA does not cover the same demand in these weeks, so the two are not set against each other."
CAL = ("CAISO's own forecast is not set beside it. EIA's demand for California counts the power the grid's batteries take "
       "to charge, and CAISO's forecast does not.")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


def rule(place, ser):
    """None when the operator's forecast may be set beside the ERW's, else the reason: california, eia or flagged."""
    if place["place"] in CALIFORNIA:
        return "california"
    if place["kind"] == "ba" and place["eia930"] in EIGHT:
        return "eia"
    part = ser["summary"]["last_30_days"]
    check = ser.get("operator_filing")
    if check and part.get("first_day") and part.get("last_day"):
        col = {n: i for i, n in enumerate(check["months_columns"])}
        for row in check["months"]:
            if part["first_day"][:7] <= row[col["month"]] <= part["last_day"][:7] and row[col["flagged"]]:
                return "flagged"
    return None


def draw(queries, keep):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        spec, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(spec, "w", encoding="utf-8") as f:
            json.dump({"queries": queries, "keep": keep}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-forecast-draw.mjs", spec, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def words(html):
    t = re.sub(r"<title>[^<]*</title>", " ", html)
    t = re.sub(r"<[^>]+>", " ", t).replace("&#x27;", "'").replace("&amp;", "&").replace("&quot;", '"')
    return re.sub(r"\s+", " ", t)


class TheRuleAsDrawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = load("index.json")
        cls.places = {p["place"]: p for p in cls.index["places"]}
        cls.series = {}
        for p in cls.index["places"]:
            ser = load(p["file"])["series"].get("demand")
            if ser and ser.get("status") == "shown":
                cls.series[p["place"]] = ser
        cls.why = {k: rule(cls.places[k], s) for k, s in cls.series.items()}
        got = draw([{"a": k, "s": "demand"} for k in cls.series], "verdict")
        cls.drawn = {g["query"]["a"]: g for g in got}
        # chain 1010, FOR-17: a place whose printed demand has stopped behaving like demand has no forecast and so no
        # sentence above the charts; the rule of this test is held to every other place (test_c1010_for17 holds those)
        cls.held = sorted(k for k, g in cls.drawn.items() if g["words"] is None)
        cls.why_every = dict(cls.why)  # the tables of every place keep each place's row, a held place's too
        for k in cls.held:
            del cls.series[k], cls.why[k], cls.drawn[k]

    def test_only_the_places_with_no_forecast_have_no_sentence(self):
        # the plain rule's 30 day percent error above 2.5 times its two year mean, or a region (whose sum holds such a place)
        sc = load("scores.json")
        at = {c: i for i, c in enumerate(sc["rows_columns"])}
        two = {r[at["place"]]: r[at["mape"]] for r in sc["rows"]
               if r[at["series"]] == "demand" and r[at["cut"]] == "last_2_years" and r[at["method"]] == "yesterday"}
        own = []
        for p in self.index["places"]:
            ser = load(p["file"])["series"].get("demand") or {}
            now = (((ser.get("summary") or {}).get("last_30_days") or {}).get("mape") or {}).get("yesterday")
            if now is not None and two.get(p["place"]) and now > 2.5 * two[p["place"]]:
                own.append(p["place"])
        self.assertLessEqual(len(self.held), 2 * len(own))
        for k in self.held:
            self.assertTrue(k in own or self.places[k]["kind"] == "region", k)
        for k in own:
            self.assertIn(k, self.held)

    def scores(self, k):
        got = self.series[k]["summary"]["last_30_days"]["mape"]
        return got.get("erw"), got.get("operator")

    def test_the_files_hold_the_places(self):
        self.assertGreaterEqual(len(self.series), 50)
        self.assertTrue(any(v == "flagged" for v in self.why.values()))
        self.assertTrue(any(v is None for v in self.why.values()))

    def test_the_erw_is_called_closer_than_the_operator_only_where_the_rule_allows(self):
        want = set()
        for k in self.series:
            erw, op = self.scores(k)
            if self.why[k] is None and erw is not None and op is not None and f"{erw:.2f}" != f"{op:.2f}" and erw < op:
                want.add(k)
        said = {k for k, g in self.drawn.items() if g["rival"] == "operator" and g["closer"] == "erw"}
        self.assertEqual(said, want)
        # on the files of 25 December 2026 that is PacifiCorp East alone; WALC joins it in a month its filing passes
        for k in said:
            self.assertIsNone(self.why[k])
            self.assertIn("The ERW's was closer.", self.drawn[k]["words"])

    def test_a_place_set_aside_names_no_operator_figure(self):
        for k, why in self.why.items():
            g = self.drawn[k]
            self.assertIsNotNone(g["words"], k)
            if why is None:
                erw, op = self.scores(k)
                if op is not None:
                    self.assertEqual(g["rival"], "operator", k)
                    self.assertIn("the operator's own by", g["words"], k)
                self.assertNotIn("not set against each other", g["words"], k)
                continue
            self.assertIn(g["rival"], ("yesterday", "week_ago"), k)
            self.assertEqual(g["why"], why, k)
            self.assertNotIn("the operator's own by", g["words"], k)
            self.assertNotIn("The operator's was closer.", g["words"], k)
            self.assertTrue(g["words"].endswith(CAL if why == "california" else NOT_SAME), f"{k}: {g['words']}")

    def test_california(self):
        for k in sorted(CALIFORNIA & set(self.series)):
            w = self.drawn[k]["words"]
            self.assertIn(CAL, w, k)
            self.assertNotIn(NOT_SAME, w, k)

    def test_the_tables_of_every_place(self):
        html = draw([{"a": "region-tex", "s": "demand"}, {"a": "region-tex", "s": "price"}], "html")
        demand, price = html[0]["html"], html[1]["html"]
        aside = {k for k, v in self.why_every.items() if v is not None}
        every = demand[demand.index("data-fc-all="):demand.index("data-fc-all-peak=")]
        peak = demand[demand.index("data-fc-all-peak="):]
        self.assertEqual(set(re.findall(r'data-fc-not-comparable="([^"]+)"', every)), aside)
        self.assertEqual(set(re.findall(r'data-fc-not-comparable="([^"]+)"', peak)), aside)
        self.assertEqual(len(re.findall(r">not comparable<", every)), len(aside))
        self.assertNotIn("data-fc-not-comparable", price)
        self.assertNotIn(EM, demand)
        for junk in ("undefined", "NaN", "[object Object]"):
            self.assertNotIn(junk, words(demand))


class TheWords(unittest.TestCase):
    def test_the_method_note(self):
        note = src("docs", "methods", "predict.md")
        self.assertNotIn("ahead outright in the Northwest", note)
        self.assertNotIn("ahead outright", note)
        self.assertIn("not set against each other", note)

    def test_the_four_endings_stay(self):
        s = src("site", "app", "forecast", "view.tsx")
        for end in ("The ERW's was closer.", "The operator's was closer.", "The simple guess was closer.", "The two did equally well."):
            self.assertIn(end, s)
        lib = src("site", "lib", "predict.ts")
        self.assertIn(NOT_SAME, lib)
        self.assertIn(CAL, lib)
        self.assertIn("{NOT_COMPARED_WORDS[aside]}", s)

    def test_the_list_is_written_once(self):
        lib = src("site", "lib", "predict.ts")
        self.assertIn('["AVA", "FPC", "GVL", "LGEE", "PSEI", "SEC", "SPA", "TEPC"]', lib)
        self.assertNotIn('"PSEI"', src("site", "app", "forecast", "view.tsx"))

    def test_no_em_dash(self):
        for name in ("site/app/forecast/view.tsx", "site/lib/predict.ts", "site/scripts/c1010-forecast-draw.mjs", "docs/methods/predict.md"):
            self.assertNotIn(EM, src(*name.split("/")), name)


if __name__ == "__main__":
    unittest.main()
