"""Chain 1010, Part 2, the sentences of /forecast: FOR-03, FOR-10, FOR-11, FOR-13, FOR-15, FOR-19, FOR-20.

Energy Research Warehouse (ERW). One test a sentence: it is drawn, outside a closed fold (FOR-15 names a hover and a
note), and every figure in it is worked out again here from the page's own files (site/data/predict, and the small
file site/data/predict_band_cold.json that warehouse/predict/band_cold_days.py writes from the tables).

    python -m unittest tests.test_c1010_forecast_sentences -v

With ERW_AUDIT_TABLES set to the folder of the ERW's tables, the band file is worked out again from the tables.
"""

import csv
import datetime as dt
import html as htmllib
import importlib.util
import io
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
PREDICT = os.path.join(SITE, "data", "predict")
EM = chr(0x2014)
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
TEX = "region-tex"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(*p):
    with open(os.path.join(SITE, "data", *p), encoding="utf-8") as f:
        return json.load(f)


def long_day(day):
    d = dt.date.fromisoformat(day[:10])
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def ledger(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        body = "\n".join(x for x in f.read().splitlines() if x and not x.startswith("#"))
    return list(csv.DictReader(io.StringIO(body)))


def forecasts(rows):
    """{(place, target day): (made, first hour of the day)} of a ledger's rows."""
    out = {}
    for r in rows:
        k = (r["place"], r["target_day"])
        made, begins = out.get(k, (r["made_utc"], r["ts_utc"]))
        out[k] = (min(made, r["made_utc"]), min(begins, r["ts_utc"]))
    return out


def score_rows(series, cut):
    s = load("predict", "scores.json")
    c = {n: i for i, n in enumerate(s["rows_columns"])}
    out = {}
    for r in s["rows"]:
        if r[c["series"]] == series and r[c["cut"]] == cut:
            out.setdefault(r[c["place"]], {})[r[c["method"]]] = r[c["mape"]]
    return out


def draw(queries):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"queries": queries, "keep": "html"}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-forecast-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return [g["html"] for g in json.load(f)]


class TheSentences(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        top = score_rows("demand", "top10")
        # a place whose forecast did not lose to the plain rule on its ten highest-demand days draws no sentence
        cls.won = next(p for p, m in sorted(top.items()) if isinstance(m.get("erw"), (int, float)) and isinstance(m.get("yesterday"), (int, float))
                       and f"{m['erw']:.1f}" < f"{m['yesterday']:.1f}" and m["erw"] < m["yesterday"])
        cls.demand, cls.price, cls.other = draw([{"a": TEX, "s": "demand"}, {"a": TEX, "s": "price"}, {"a": cls.won, "s": "demand"}])

    def open_at(self, page, mark):
        """The element that carries `mark`, and that it stands in no fold."""
        m = re.search(r"<(p|span)[^>]*" + re.escape(mark) + r"[^>]*>[\s\S]*?</\1>", page)
        self.assertIsNotNone(m, f"{mark} is not drawn")
        before = page[:m.start()]
        self.assertEqual(before.count("<details"), before.count("</details>"), f"{mark} stands in a fold")
        return m

    def test_for03_after_the_lead(self):
        m = self.open_at(self.demand, 'data-fc-no-weather="1"')
        words = text(m.group(0))
        self.assertIn("It reads no weather forecast, and its newest demand is two days old, so it misses cold fronts and heat waves.", words)
        self.assertLess(m.start(), self.demand.index('data-license-line="1"'), "it stands in the lead, above the line under it")
        self.assertGreater(m.start(), self.demand.index("how each has scored against what happened"))
        # the files say both halves: the rule of the hour the forecast is made, and no weather in a method of the ERW forecast
        index = load("predict", "index.json")
        self.assertIn("through 23:00 local two days before the day", index["made_rule"])
        for mth in load("predict", "scores.json")["methods"]:
            if mth["id"] in ("yesterday", "week_ago", "regression", "regression_recent"):
                self.assertNotRegex(mth["what"], r"temperature|weather", mth["id"])
        # "usually closer": counted by the page, and true of the score file read whole
        c = re.search(r'data-fc-operator-closer="(\d+)/(\d+)"', self.demand)
        self.assertIsNotNone(c)
        closer, of = int(c.group(1)), int(c.group(2))
        both = {p: m2 for p, m2 in score_rows("demand", "last_2_years").items() if isinstance(m2.get("erw"), (int, float)) and isinstance(m2.get("operator"), (int, float))}
        all_closer = sum(1 for m2 in both.values() if m2["operator"] < m2["erw"])
        self.assertLessEqual(of, len(both))
        self.assertLessEqual(closer, all_closer)
        self.assertGreater(closer * 2, of)
        self.assertGreater(all_closer * 2, len(both))
        self.assertIn("The operator's own forecast reads the weather and is usually closer.", words)
        self.assertIn(f"in {closer} of the {of} places", htmllib.unescape(m.group(0)))
        # the lead is the page's own, the same on the price tab
        self.assertIn('data-fc-no-weather="1"', self.price)

    def test_for10_under_the_peak_table(self):
        m = self.open_at(self.demand, f'data-fc-top10="{TEX}"')
        got = score_rows("demand", "top10")[TEX]
        self.assertGreater(got["erw"], got["yesterday"])
        self.assertEqual(text(m.group(0)), f"On the ten highest-demand days this forecast missed by {got['erw']:.1f} percent, more than repeating the hour two days before ({got['yesterday']:.1f}); the operator's missed by {got['operator']:.1f}.")
        self.assertGreater(m.start(), self.demand.index('data-fc-table="peak"'))
        self.assertLess(m.start(), self.demand.index('data-fc-weather="1"'))
        self.assertNotIn("data-fc-top10=", self.other, f"{self.won}: the forecast did not lose there")

    def test_for11_under_the_band_table(self):
        m = self.open_at(self.demand, 'data-fc-band-cold="a"')
        f = load("predict_band_cold.json")
        ten = lambda v: int(round(v / 10.0) * 10)  # noqa: E731
        d0, d1 = dt.date.fromisoformat(f["first_day"]), dt.date.fromisoformat(f["last_day"])
        want = (f"The band is as wide on a calm day as before a cold front. From {MONTHS[d0.month - 1]} {d0.year} to {MONTHS[d1.month - 1]} {d1.year} it held about "
                f"{ten(f['all']['inside_pct'])} percent of all hours in Texas, but {ten(f['cold']['inside_pct'])} percent on the coldest twentieth of days.")
        self.assertEqual(text(m.group(0)), want)
        self.assertEqual(want, "The band is as wide on a calm day as before a cold front. From December 2024 to December 2026 it held about 80 percent of all hours in Texas, "
                               "but 40 percent on the coldest twentieth of days.", "the owner's sentence, to the figures the file gives")
        self.assertLess(abs(f["cold"]["width_pct"] - f["other_days"]["width_pct"]), 0.5, "as wide on the coldest days as on the others")
        why = htmllib.unescape(re.search(r'title="([^"]*)"', m.group(0)).group(1))
        self.assertIn(f"{f['all']['inside_pct']:.1f} percent of {f['all']['hours']:,} hours", why)
        self.assertIn(f"{f['cold']['inside_pct']:.1f} percent of the {f['cold']['hours']:,} hours of the {f['cold']['days']} coldest days", why)
        # the file's share of all hours is the place file's own, to half a point
        band = load("predict", "region-tex.json")["series"]["demand"]["band_coverage"]
        self.assertLess(abs(band["inside_pct"] - f["all"]["inside_pct"]), 0.5)
        band_at = self.demand.index('data-fc-band="a"')
        self.assertGreater(m.start(), band_at)
        self.assertLess(m.start(), self.demand.index("data-fc-band-fold=", band_at))
        self.assertNotIn("data-fc-band-cold=", self.price, "the sentence is of the demand forecast's band")

    def test_for13_beside_the_download(self):
        for page, name, series in ((self.demand, "ledger_demand.csv", "demand"), (self.price, "ledger_price.csv", "price")):
            f = forecasts(ledger(name))
            days = sorted({d for _, d in f})
            span = (dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days + 1
            after = sum(1 for made, begins in f.values() if made >= begins)
            m = self.open_at(page, f'data-fc-ledger-issued="{len(days)}/{span}"')
            self.assertEqual(after, 0, series)
            self.assertEqual(text(m.group(0)), f"Forecasts were issued on {len(days)} of the {span} days since {long_day(days[0])}. None was written afterwards.", series)
            li = re.search(r'<li data-fc-download="ledger">[\s\S]*?</li>', page)
            self.assertIn(m.group(0), li.group(0), "beside the ledger's download")

    def test_for15_what_the_line_with_the_weather_known_shows(self):
        new = "it shows how far this one method gets when the weather is known; a better use of the weather gets further"
        old = "how much of the regression's error a perfect weather forecast could remove"
        self.assertIn(new, src("warehouse", "predict", "run.py"))
        self.assertNotIn(old, src("warehouse", "predict", "run.py"))
        note = " ".join(src("docs", "methods", "predict.md").split())
        self.assertGreaterEqual(note.count(new), 2, "where the line is defined and where its table is read")
        self.assertNotIn(old, note)
        # the page says it on the hover of the table's heading, whatever the age of the file
        block = self.demand[self.demand.index('data-fc-weather="1"'):]
        head = htmllib.unescape(block[:block.index("</h4>")])
        self.assertIn(new, head)
        self.assertNotIn(old, htmllib.unescape(self.demand))

    def test_for19_beside_the_price_line(self):
        m = self.open_at(self.price, 'data-fc-price-made="a"')
        ser = load("predict", "region-tex.json")["series"]["price"]
        made = ser["made_utc"]
        hour = int(re.search(r"scored as made at (\d{1,2}):00 UTC the day before", load("predict", "index.json")["made_rule"]).group(1))
        mine = {d: v for (p, d), v in forecasts(ledger("ledger_price.csv")).items() if p == TEX}
        later = sum(1 for d, (mk, _) in mine.items() if mk > f"{(dt.date.fromisoformat(d) - dt.timedelta(days=1)).isoformat()}T{hour:02d}:00:00Z")
        self.assertGreater(later, 0)
        self.assertEqual(text(m.group(0)), f"Made at {made[11:16]} UTC on {long_day(made)}. So far {later} of {len(mine)} live price forecasts were made later than the hour these scores assume.")
        at = self.price.index('data-fc-tomorrow="a"')
        self.assertGreater(m.start(), at)
        self.assertLess(m.start(), self.price.index("<svg", at), "above the chart of the price line")
        self.assertNotIn("data-fc-price-made=", self.demand)

    def test_for20_under_the_wind_scores(self):
        m = self.open_at(self.demand, 'data-fc-wind-no-weather="a"')
        self.assertEqual(text(m.group(0)), "The wind line reads no weather.")
        ws = load("predict", "wind_solar.json")
        self.assertIn("no weather enters", ws["made_rule"])
        at = self.demand.index('data-fc-line-scores="a"')
        self.assertGreater(m.start(), self.demand.index("</table>", at))
        self.assertLess(m.start(), self.demand.index("data-fc-net-fold=", at))

    def test_no_em_dash_and_nothing_typed(self):
        lib = src("site", "lib", "predictsentences.ts")
        for p in (("site", "lib", "predictsentences.ts"), ("site", "app", "forecast", "view.tsx"), ("site", "app", "forecast", "lines.tsx"),
                  ("warehouse", "predict", "band_cold_days.py"), ("docs", "methods", "predict.md")):
            self.assertNotIn(EM, src(*p), p)
        self.assertNotRegex(lib, r"\b(79\.9|42\.1|40\.2|39\.8)\b|\b1[012] of [123]\d\b")


@unittest.skipUnless(os.environ.get("ERW_AUDIT_TABLES") and os.path.exists(os.path.join(os.environ.get("ERW_AUDIT_TABLES", ""), "predict_demand_backtest.csv")),
                     "the ERW's tables are not held here (set ERW_AUDIT_TABLES to their folder)")
class TheBandFileFromTheTables(unittest.TestCase):
    def test_the_file_is_what_the_script_gives(self):
        spec = importlib.util.spec_from_file_location("band_cold_days", os.path.join(ROOT, "warehouse", "predict", "band_cold_days.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        got = mod.work(os.environ["ERW_AUDIT_TABLES"])
        f = load("predict_band_cold.json")
        for k in ("first_day", "last_day", "all", "cold", "other_days", "temperature", "readings"):
            self.assertEqual(got[k], f[k], k)


if __name__ == "__main__":
    unittest.main()
