"""Chain 1010, item FOR-08: the simple rule the page called "Yesterday" reads the hour two days before, and says so.

Energy Research Warehouse (ERW). The demand forecast for a day is made at 20:00 UTC the day before it, when the latest
whole day held is two days before the day forecast. The plain rule the page sets beside the forecast repeats that day's
hours, so it is the same hour two days before, not yesterday's. The same holds for wind, solar and the real-time price.
Only the day-ahead price's rule repeats the day before (its prices are published before the forecast is made).

  1. the files: the column `yesterday` equals what happened 48 hours earlier for demand, wind, solar and the real-time
     price, and 24 hours earlier for the day-ahead price (counted here, the reason for the names);
  2. the page for demand names the rule "Two days before" ("Same hour two days before" in full) and nowhere "Yesterday";
  3. the page for the day-ahead price keeps "Yesterday" in its own tables, and names the real-time price's rule
     "Two days before";
  4. the sentence above the charts: "simply repeating the hour two days before" for demand, "the day before" for price.

    python -m unittest tests.test_c1010_for08 -v
"""

import datetime
import html as htmllib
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


def lag(cols, rows):
    """Of the hours whose `yesterday` is held and whose actual 24 or 48 hours earlier is held: how many equal each."""
    at = {c: i for i, c in enumerate(cols)}
    actual = {r[at["ts_utc"]]: r[at["actual"]] for r in rows}
    out = {24: 0, 48: 0, "n": 0}
    for r in rows:
        y = r[at["yesterday"]]
        if y is None:
            continue
        t = datetime.datetime.strptime(r[at["ts_utc"]], "%Y-%m-%dT%H:%M:%SZ")
        seen = False
        for h in (24, 48):
            a = actual.get((t - datetime.timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ"))
            if a is not None:
                seen = True
                out[h] += 1 if abs(a - y) < 0.006 else 0
        out["n"] += 1 if seen else 0
    return out


def draw(queries, keep):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"queries": queries, "keep": keep}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-forecast-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


class TheFiles(unittest.TestCase):
    """The reason for the names, counted: nine hours in ten or more of each line match the lag the page now says."""

    def check(self, got, hours, what):
        self.assertGreater(got["n"], 100, what)
        self.assertGreaterEqual(got[hours] / got["n"], 0.9, f"{what}: {got}")
        self.assertLess(got[72 - hours] / got["n"], 0.5, f"{what}: {got}")

    def test_demand_and_the_day_ahead_price(self):
        for place in ("region-tex", "region-cal"):
            d = load(f"{place}.json")["series"]
            self.check(lag(d["demand"]["history_columns"], d["demand"]["history"]), 48, f"{place} demand")
            self.check(lag(d["price"]["history_columns"], d["price"]["history"]), 24, f"{place} day-ahead price")

    def test_wind_solar_and_the_real_time_price(self):
        ws = load("wind_solar.json")
        tex = next(p for p in ws["places"] if p["place"] == "region-tex")
        self.check(lag(tex["fuels"]["wind"]["history_columns"], tex["fuels"]["wind"]["history"]), 48, "Texas wind")
        self.assertGreaterEqual(lag(tex["fuels"]["solar"]["history_columns"], tex["fuels"]["solar"]["history"])[48], 700, "Texas solar")
        rt = load("rt_price.json")["hubs"][0]
        self.check(lag(rt["history_columns"], rt["history"]), 48, f"{rt['hub']} real-time price")
        hub = load("price_hubs.json")["hubs"][0]
        self.check(lag(hub["history_columns"], hub["history"]), 24, f"{hub['hub']} day-ahead price")


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        got = draw([{"a": "region-tex", "s": "demand"}, {"a": "region-tex", "s": "price"}], "html")
        cls.html = {g["query"]["s"]: g["html"] for g in got}
        cls.text = {k: htmllib.unescape(v) for k, v in cls.html.items()}

    def test_demand_names_the_rule_two_days_before(self):
        html, text = self.html["demand"], self.text["demand"]
        self.assertNotIn(">Yesterday<", html)
        self.assertNotIn("Same hour yesterday", text)
        self.assertGreaterEqual(html.count(">Two days before<"), 5)
        self.assertIn("Same hour two days before: the same local hour of the latest whole day", text)
        self.assertIn("Same hour two days before, Texas,", text)
        self.assertNotIn(EM, html)

    def test_the_day_ahead_price_keeps_its_name(self):
        html, text = self.html["price"], self.text["price"]
        month = html[html.index('data-fc-cut="month"'):html.index('data-fc-cut="other"')]
        self.assertIn(">Yesterday<", month)
        self.assertNotIn(">Two days before<", month)
        self.assertIn("Same hour yesterday, Texas,", text)
        self.assertIn("method: Same hour yesterday", text)

    def test_the_real_time_price_is_two_days_before(self):
        html, text = self.html["price"], self.text["price"]
        self.assertIn('data-fc-rt="a"', html)
        self.assertNotIn("Same hour yesterday: the real-time price", text)
        self.assertIn("Same hour two days before: the real-time price of the same local hour two days before", text)
        hub = re.search(r'data-fc-rt-hub="([^"]+)"', html).group(1)
        self.assertNotIn(f"Same hour yesterday, {hub},", text)
        self.assertIn(f"Same hour two days before, {hub},", text)
        # the real-time block ends where the table of every place (the day-ahead price's) begins
        rt = html[html.index('data-fc-rt="a"'):html.index("data-fc-all=")]
        self.assertIn(">Two days before<", rt)
        self.assertNotIn(">Yesterday<", rt)
        every = html[html.index("data-fc-all="):]
        self.assertIn(">Yesterday<", every)
        self.assertNotIn(">Two days before<", every)


class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        index = json.loads(src("site", "data", "predict", "index.json"))
        places = [p["place"] for p in index["places"]]
        cls.got = draw([{"a": p, "s": s} for p in places for s in ("demand", "price")], "verdict")

    def test_the_rival_is_named_by_what_it_reads(self):
        seen = {"demand": 0, "price": 0}
        for g in self.got:
            if g.get("rival") != "yesterday":
                continue
            s, words = g["query"]["s"], g["words"]
            seen[s] += 1
            if s == "demand":
                self.assertIn("simply repeating the hour two days before by", words, g["query"])
                self.assertNotIn("repeating the day before", words, g["query"])
            else:
                self.assertIn("simply repeating the day before by", words, g["query"])
                self.assertNotIn("two days before", words, g["query"])
        self.assertGreater(seen["demand"], 0, "no demand place has the two-days-before rule as its rival on these files")


class TheCode(unittest.TestCase):
    def test_the_names_are_written_once(self):
        lib = src("site", "lib", "predict.ts")
        self.assertEqual(lib.count('"Same hour two days before"'), 1)
        self.assertEqual(lib.count('"Two days before"'), 1)
        self.assertIn('yesterday: "Same hour yesterday"', lib, "the day-ahead price keeps its name")
        self.assertNotIn(EM, lib)


if __name__ == "__main__":
    unittest.main()
