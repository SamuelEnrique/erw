"""Chain 1010, item FOR-04: /forecast says that its last 30 days are a backtest, and on how many of them the ERW issued
a forecast.

Energy Research Warehouse (ERW). "Over the last 30 days the ERW's forecast ... missed by" read as a record of forecasts
issued. On the files of 25 December 2026 a forecast was issued on the day (the rows' kind "live") on 10 of Texas's 30
days; the other 20 days' forecasts were made afterwards by the walk-forward backtest. The sentence now begins "In a
backtest of the last 30 days" and ends "ERW issued a forecast on N of those 30 days.", N counted by the page from the
rows' kind column, and the report card's table says the same.

  1. for every place and both series, the count the page draws is the count of the file's rows, worked out again here;
  2. Texas, demand and price: "backtest" and "N of those 30 days" above the charts and under the report card's table;
  3. no number of days is typed in the page's code.

    python -m unittest tests.test_c1010_for04 -v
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
PREDICT = os.path.join(SITE, "data", "predict")
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


def issued(ser):
    """(days a forecast was issued on, days of the span, rows of the span made by the backtest), from the file's rows."""
    part = ser["summary"]["last_30_days"]
    first, last = part["first_day"], part["last_day"]
    col = {n: i for i, n in enumerate(ser["history_columns"])}
    live, back = set(), 0
    for r in ser["history"]:
        day = r[col["local_day"]]
        if day is None or not (first <= day <= last) or r[col["erw"]] is None:
            continue
        if r[col["kind"]] == "live":
            live.add(day)
        elif r[col["kind"]] == "backtest":
            back += 1
    span = (datetime.date.fromisoformat(last) - datetime.date.fromisoformat(first)).days + 1
    return len(live), span, back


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


class EveryPlace(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.want = {}
        for p in load("index.json")["places"]:
            f = load(p["file"])
            for s in ("demand", "price"):
                ser = f["series"].get(s)
                if ser and ser.get("status") == "shown" and ser.get("summary"):
                    cls.want[(p["place"], s)] = issued(ser)
        got = draw([{"a": k, "s": s} for k, s in cls.want], "verdict")
        cls.drawn = {(g["query"]["a"], g["query"]["s"]): g for g in got}

    def test_the_count_is_the_rows(self):
        self.assertGreaterEqual(len(self.want), 60)
        seen = 0
        for key, (n, span, back) in self.want.items():
            w = self.drawn[key]["words"]
            if w is None:
                continue
            seen += 1
            if back:
                self.assertIn("backtest", w, key)
                self.assertNotIn("Over the last 30 days", w, key)
                self.assertIn(f"ERW issued a forecast on {n} of those {span} days.", w, key)
            else:
                self.assertIn(f"ERW issued a forecast on each of those {span} days.", w, key)
        self.assertGreaterEqual(seen, 60)

    def test_texas(self):
        for s in ("demand", "price"):
            n, span, back = self.want[("region-tex", s)]
            self.assertEqual(span, 30)
            self.assertGreater(back, 0)
            self.assertTrue(0 < n < 30, n)
            w = self.drawn[("region-tex", s)]["words"]
            if s == "demand":
                self.assertTrue(w.startswith("In a backtest of the last 30 days the ERW's forecast of "), w)
            else:
                # FOR-12 (the same chain): Texas's price line is the day before's price, and the paragraph says that
                # first; the 30 days are still called a backtest and the days issued are still counted
                self.assertIn("In a backtest of the last 30 days it missed by ", w)
            self.assertIn(f"{n} of those 30 days", w)

    def test_the_report_card_says_it_too(self):
        html = draw([{"a": "region-tex", "s": "demand"}], "html")[0]["html"]
        n, span, _ = self.want[("region-tex", "demand")]
        at = html.index('data-fc-summary="1"')
        card = words(html[at:html.index("</table>", at) + 900])
        self.assertIn("A backtest of the last 30 days", card)
        self.assertIn(f"ERW issued a forecast on {n} of those {span} days.", card)
        self.assertIn(f'data-fc-issued="a" data-fc-issued-days="{n}"', html)
        self.assertNotIn(EM, html)


class TheCode(unittest.TestCase):
    def test_the_days_are_counted_not_typed(self):
        v = src("site", "app", "forecast", "view.tsx")
        self.assertIn("issuedDays(", v)
        self.assertNotRegex(v, r"forecast on \d+ of those")
        self.assertIn("h.kind === \"live\"", src("site", "lib", "predict.ts"))

    def test_no_em_dash(self):
        for name in ("site/app/forecast/view.tsx", "site/lib/predict.ts"):
            self.assertNotIn(EM, src(*name.split("/")), name)


if __name__ == "__main__":
    unittest.main()
