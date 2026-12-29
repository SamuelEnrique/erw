"""Chain 1010, item FOR-05: CAISO's wind and solar forecast is also scored against the output it forecasts, which is the
output before curtailment.

Energy Research Warehouse (ERW). /forecast set CAISO's day-ahead solar forecast against the output after curtailment and
printed 14.08 percent of mean output, worse than the ERW's 13.27. CAISO forecasts what its plants could give. The page
file already holds the same hours scored against output plus the curtailment CAISO reports (wind_solar.json,
fuels.<fuel>.summary.with_operator_available); the page did not draw it. Scored so, CAISO's solar forecast misses by
6.62 percent and the ERW's by 16.54.

  1. /forecast for ba-ciso draws the file's with_operator_available rows for wind and solar, named "the same hours,
     curtailed output added back", every figure with its key into the file, and under the table the sentence with the
     day the row is held to, read from the file;
  2. Texas, whose file holds no such row, is as it was;
  3. /demand's country view, under CAISO's own table of wind and solar: what that table is scored against, and the
     figure against the output before curtailment, from the same file.

    python -m unittest tests.test_c1010_for05 -v
"""

import datetime
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SENTENCE = "CAISO forecasts what its plants could give, so its forecast is scored against output plus what CAISO curtailed. Held to {day}."


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def wind_solar():
    return json.loads(src("site", "data", "predict", "wind_solar.json"))


def caiso():
    ws = wind_solar()
    for i, p in enumerate(ws["places"]):
        if p["place"] == "grid-caiso":
            return i, p
    raise AssertionError("the wind and solar file holds no entry grid-caiso")


def long_day(day):
    d = datetime.date.fromisoformat(day)
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def two(v):
    return f"{v:,.2f}"


def run(script, spec):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump(spec, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", f"scripts/{script}", sp, out],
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


class TheForecastPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        got = run("c1010-forecast-draw.mjs", {"queries": [{"a": "ba-ciso", "s": "demand"}, {"a": "region-tex", "s": "demand"}], "keep": "html"})
        cls.html = {g["query"]["a"]: g["html"] for g in got}
        cls.pi, cls.place = caiso()

    def table(self, k):
        html = self.html[k]
        at = html.index('data-fc-line-scores="a"')
        return html[at:html.index("</table>", at) + 1500]

    def test_the_rows_are_drawn_from_the_file(self):
        t = self.table("ba-ciso")
        w = words(t)
        for fuel in ("wind", "solar"):
            part = self.place["fuels"][fuel]["summary"]["with_operator_available"]
            self.assertIsNotNone(part, fuel)
            for m in ("erw", "operator"):
                v = part["nmae_pct"][m]
                key = f'data-check="pf|predict/wind_solar.json|places/{self.pi}/fuels/{fuel}/summary/with_operator_available/nmae_pct/{m}" data-raw="{v}"'
                self.assertIn(key, t, f"{fuel} {m}")
                self.assertIn(two(v), w, f"{fuel} {m}")
            self.assertIn(f"{fuel.capitalize()}, the same hours, curtailed output added back", w)

    def test_solar_reads_6_62_and_16_54_on_the_files_of_25_december(self):
        part = self.place["fuels"]["solar"]["summary"]["with_operator_available"]
        if wind_solar()["built"][:10] == "2026-12-25":
            self.assertEqual((part["nmae_pct"]["operator"], part["nmae_pct"]["erw"]), (6.62, 16.54))
            w = words(self.table("ba-ciso"))
            self.assertIn("6.62", w)
            self.assertIn("16.54", w)

    def test_the_sentence_names_the_day_the_row_is_held_to(self):
        last = max(self.place["fuels"][f]["summary"]["with_operator_available"]["last_day"] for f in ("wind", "solar"))
        t = self.table("ba-ciso")
        self.assertIn(SENTENCE.format(day=long_day(last)), words(t))
        self.assertRegex(t, r'<p[^>]*data-fc-available="a"')
        self.assertNotIn(EM, self.html["ba-ciso"])

    def test_texas_is_as_it_was(self):
        t = self.table("region-tex")
        self.assertNotIn("with_operator_available", t)
        self.assertNotIn("curtailed", words(t))


class TheCountryView(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        comp = "../components/demand/CountryForecast.tsx"
        slot = lambda level, code, name: {"mark": "a", "place": {"level": level, "code": code}, "name": name}
        cls.html = run("c1010-page-draw.mjs", {"draws": [
            {"id": "ciso", "component": comp, "name": "CountryForecast", "props": {"slots": [slot("ba", "CISO", "California Independent System Operator")], "two": ""}},
            {"id": "cal", "component": comp, "name": "CountryForecast", "props": {"slots": [slot("region", "CAL", "California")], "two": ""}},
            {"id": "tex", "component": comp, "name": "CountryForecast", "props": {"slots": [slot("region", "TEX", "Texas")], "two": ""}}]})
        for k, v in cls.html.items():
            if isinstance(v, dict):
                raise AssertionError(f"{k}: {v.get('error')}")
        cls.pi, cls.place = caiso()

    def test_under_caisos_table(self):
        solar = self.place["fuels"]["solar"]["summary"]["with_operator_available"]
        wind = self.place["fuels"]["wind"]["summary"]["with_operator_available"]
        for k in ("ciso", "cal"):
            html = self.html[k]
            at = html.index('data-cdf-renew="CAISO"')
            under = html[html.index("</table>", at):html.index("</table>", at) + 2500]
            w = words(under)
            self.assertIn("CAISO forecasts what its plants could give", w, k)
            self.assertIn("output plus what CAISO curtailed", w, k)
            self.assertIn(two(solar["nmae_pct"]["operator"]), w, k)
            self.assertIn(two(wind["nmae_pct"]["operator"]), w, k)
            self.assertIn(f"Held to {long_day(max(solar['last_day'], wind['last_day']))}.", w, k)
            self.assertIn(f'places/{self.pi}/fuels/solar/summary/with_operator_available/nmae_pct/operator', under, k)

    def test_texas_has_no_such_line(self):
        self.assertNotIn("curtailed", words(self.html["tex"]))


class TheCode(unittest.TestCase):
    def test_the_span_is_named_once(self):
        lib = src("site", "lib", "predictlines.ts")
        self.assertIn('["with_operator_available", "the same hours, curtailed output added back"]', lib)
        self.assertEqual(lib.count("CAISO forecasts what its plants could give, so its forecast is scored against output plus what CAISO curtailed."), 1)

    def test_no_figure_is_typed(self):
        for name in ("site/app/forecast/lines.tsx", "site/components/demand/CountryForecast.tsx", "site/lib/predictlines.ts"):
            code = src(*name.split("/"))
            for typed in ("6.62", "16.54", "13.99", "3 December 2026"):
                self.assertNotIn(typed, code, f"{name} types {typed}")
            self.assertNotIn(EM, code, name)


if __name__ == "__main__":
    unittest.main()
