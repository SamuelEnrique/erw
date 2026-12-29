"""Chain 1010, item FOR-06 (the words part): the operator's filed forecast is not scored against demand it does not
cover, on /demand's country view and on /conditions.

Energy Research Warehouse (ERW). "Forecast against actual" printed a mean miss of 35.36 percent for Puget Sound Energy
and 22.68 for Duke Energy Florida as if the forecasters had missed by that much. For eight authorities (AVA, FPC, GVL,
LGEE, PSEI, SEC, SPA, TEPC) EIA itself says the comparison is not very meaningful, and for California EIA's demand
counts the charging of the grid's batteries, which CAISO's forecast does not.

  1. each of the eight: the row reads "Not compared." with EIA's reason, in sight, and none of the file's figures,
     charts or tables is drawn for it;
  2. CISO and the California region: the figures stay, and above the table stands the sentence on the batteries;
  3. Texas is as it was;
  4. /conditions for CAISO: the same sentence under the demand chart; for ERCOT, none;
  5. the list of the eight is written once (site/lib/predict.ts).

The second part of the item (warehouse/derived/siting_regions.py holds operator_mape_pct for the eight and CISO) needs
a rebuild and is not made here.

    python -m unittest tests.test_c1010_for06 -v
"""

import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EIGHT = ["AVA", "FPC", "GVL", "LGEE", "PSEI", "SEC", "SPA", "TEPC"]
NOT_COMPARED = ("Not compared. EIA says setting this authority's forecast beside its demand is not very meaningful: much of "
                "the demand it serves lies outside its lines, or others serve demand inside them.")
CHARGING = ("EIA's demand for California counts the power the grid's batteries take to charge and CAISO's forecast does "
            "not, so the midday gap is charging, not forecast error.")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def forecast_file(level, code):
    p = ("forecast", f"{code.lower()}.json") if level == "region" else ("forecast", "ba", f"{code.lower()}.json")
    return json.loads(src("site", "data", "regions", *p))


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        spec, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(spec, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", spec, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            got = json.load(f)
    for k, v in got.items():
        if isinstance(v, dict):
            raise AssertionError(f"{k}: {v.get('error')}")
    return got


def words(html):
    t = re.sub(r"<title>[^<]*</title>", " ", html)
    t = re.sub(r"<[^>]+>", " ", t).replace("&#x27;", "'").replace("&amp;", "&").replace("&quot;", '"')
    return re.sub(r"\s+", " ", t)


def two(v):
    return f"{v:,.2f}"


class AsDrawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        comp = "../components/demand/CountryForecast.tsx"
        slot = lambda level, code: {"mark": "a", "place": {"level": level, "code": code}, "name": forecast_file(level, code)["name"]}
        draws = [{"id": f"ba-{c}", "component": comp, "name": "CountryForecast", "props": {"slots": [slot("ba", c)], "two": ""}} for c in EIGHT + ["CISO", "ERCO"]]
        draws.append({"id": "cal", "component": comp, "name": "CountryForecast", "props": {"slots": [slot("region", "CAL")], "two": ""}})
        draws.append({"id": "pair", "component": comp, "name": "CountryForecast", "props": {"slots": [slot("ba", "PSEI"), dict(slot("ba", "ERCO"), mark="b")], "two": ""}})
        draws.append({"id": "conditions-caiso", "page": "../app/conditions/page.tsx", "query": {"a": "caiso"}})
        draws.append({"id": "conditions-ercot", "page": "../app/conditions/page.tsx", "query": {"a": "ercot"}})
        cls.html = draw(draws)

    def test_the_eight_are_not_compared(self):
        for code in EIGHT:
            html = self.html[f"ba-{code}"]
            w = words(html)
            o = forecast_file("ba", code)["overall"]
            self.assertIn(NOT_COMPARED, w, code)
            self.assertIn('data-cdf-not-compared="a"', html, code)
            for v in (o["mape_pct"], o["wape_pct"]):
                self.assertNotIn(two(v), w, f"{code}: {v}")
            self.assertNotIn("data-cdf-daily", html, code)
            self.assertNotIn("data-cdf-extremes", html, code)
            self.assertNotIn('data-n="cdf|a|', html, code)
            self.assertNotIn(EM, html)

    def test_puget_sound_holds_no_35_36(self):
        w = words(self.html["ba-PSEI"])
        self.assertIn("Not compared", w)
        self.assertNotIn("35.36", w)

    def test_beside_another_place_only_the_eight_are_held_back(self):
        html = self.html["pair"]
        self.assertIn('data-cdf-not-compared="a"', html)
        self.assertNotIn('data-cdf-not-compared="b"', html)
        self.assertIn('data-n="cdf|b|mape"', html)
        self.assertNotIn('data-n="cdf|a|', html)
        self.assertIn('data-cdf-daily="b"', html)
        self.assertNotIn('data-cdf-daily="a"', html)

    def test_california_keeps_its_figures_and_says_what_the_gap_is(self):
        for key, level, code in (("ba-CISO", "ba", "CISO"), ("cal", "region", "CAL")):
            html = self.html[key]
            w = words(html)
            self.assertIn(CHARGING, w, key)
            self.assertLess(html.index("data-cdf-california"), html.index("<table"), key)
            self.assertIn(two(forecast_file(level, code)["overall"]["mape_pct"]), w, key)
            self.assertNotIn("Not compared", w, key)

    def test_texas_is_as_it_was(self):
        w = words(self.html["ba-ERCO"])
        self.assertNotIn("Not compared", w)
        self.assertNotIn("batteries", w)
        self.assertIn(two(forecast_file("ba", "ERCO")["overall"]["mape_pct"]), w)

    def test_conditions_says_it_under_californias_demand_chart(self):
        html = self.html["conditions-caiso"]
        at = html.index("Demand and the day-ahead forecast, MW")
        end = html.index("Out of service", at)
        under = words(html[at:end])
        self.assertIn(CHARGING, under)
        self.assertIn("batteries", under)
        self.assertEqual(words(html).count(CHARGING), 1)
        self.assertNotIn("batteries take to charge", words(self.html["conditions-ercot"]))


class TheCode(unittest.TestCase):
    def test_the_list_is_written_once(self):
        self.assertNotIn('"PSEI"', src("site", "components", "demand", "CountryForecast.tsx"))
        self.assertIn("EIA_NOT_COMPARED", src("site", "components", "demand", "CountryForecast.tsx"))
        self.assertEqual(src("site", "lib", "predict.ts").count('"AVA", "FPC", "GVL", "LGEE", "PSEI", "SEC", "SPA", "TEPC"'), 1)

    def test_the_sentences_are_written_once(self):
        lib = src("site", "lib", "predict.ts")
        self.assertEqual(lib.count("so the midday gap is charging, not forecast error."), 1)
        self.assertEqual(lib.count("Not compared. EIA says setting this authority's forecast beside its demand is not very meaningful"), 1)

    def test_no_em_dash(self):
        for name in ("site/components/demand/CountryForecast.tsx", "site/app/conditions/page.tsx", "site/lib/predict.ts", "site/scripts/c1010-page-draw.mjs"):
            self.assertNotIn(EM, src(*name.split("/")), name)


if __name__ == "__main__":
    unittest.main()
