"""Chain 1010, item FOR-12: a price whose chosen method is the day before's price says so, and its line is named so.

Energy Research Warehouse (ERW). For Texas the rule that chooses the price method has chosen the plain one since May
2020: no ERW method has beaten the day before's price over the two years it reads. The page drew that line as the "ERW
forecast", set it against itself and ended "The two did equally well." It now says, wherever a hub's own method is the
day before's price and none of the rule's other methods has a lower error over two years: "At this hub no ERW method has
beaten the day before's price over two years, so the line drawn is the day before's price.", and the line is named "The
day before's price". A hub whose method is a forecast keeps it (California's SP15 and NP15).

    python -m unittest tests.test_c1010_for12 -v
"""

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
SENTENCE = "At this hub no ERW method has beaten the day before's price over two years, so the line drawn is the day before's price."
LINE = "The day before's price"
ENDINGS = ("The ERW's was closer.", "The operator's was closer.", "The simple guess was closer.", "The two did equally well.")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


def day_before(x):
    """The rule, worked out from a file's entry: the method is the plain one and no other has a lower two year error."""
    if not x or x.get("status") != "shown" or x.get("method") != "yesterday":
        return False
    m = x.get("method_mae_last_2_years") or {}
    y = m.get("yesterday")
    return isinstance(y, (int, float)) and all(not isinstance(v, (int, float)) or v >= y for k, v in m.items() if k != "yesterday")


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


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))


class TheSentenceAboveTheCharts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.want = {}
        for p in load("index.json")["places"]:
            ser = (load(p["file"]).get("series") or {}).get("price")
            if ser and ser.get("status") == "shown":
                cls.want[p["place"]] = day_before(ser)
        cls.got = {g["query"]["a"]: g for g in draw([{"a": k, "s": "price"} for k in cls.want], "verdict")}

    def test_the_files_hold_both_kinds(self):
        self.assertTrue(self.want.get("region-tex"), "Texas's price method is the day before's price on these files")
        self.assertFalse(self.want.get("region-cal"), "California's is a forecast")

    def test_each_place_follows_its_own_method(self):
        for place, plain in self.want.items():
            w = self.got[place]["words"]
            self.assertIsNotNone(w, place)
            if plain:
                self.assertTrue(w.startswith(SENTENCE), f"{place}: {w}")
                for end in ENDINGS:
                    self.assertNotIn(end, w, place)
                self.assertNotIn("the ERW's forecast of price", w, place)
            else:
                self.assertNotIn("the line drawn is the day before's price", w, place)
                self.assertTrue(any(end in w for end in ENDINGS), f"{place}: {w}")

    def test_texas_holds_no_equally_well(self):
        w = self.got["region-tex"]["words"]
        self.assertNotIn("The two did equally well", w)
        self.assertRegex(w, r"it missed by [\d.,]+ USD/MWh on average")


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hubs = load("price_hubs.json")["hubs"]
        cls.plain = next(h["hub"] for h in hubs if h["hub"].startswith("ercot:") and day_before(h))
        cls.kept = next(h["hub"] for h in hubs if h["hub"].startswith("caiso:") and h.get("status") == "shown" and not day_before(h))
        got = draw([{"a": "region-tex", "s": "price", "hub": cls.plain}, {"a": "region-cal", "s": "price", "hub": cls.kept}], "html")
        cls.html = {g["query"]["a"]: g["html"] for g in got}

    def test_texas(self):
        html = self.html["region-tex"]
        t = text(html)
        self.assertNotIn("The two did equally well", t)
        self.assertIn(SENTENCE, t)
        # the line of the day forecast now is named for what it is, in the chart of the place's own hub
        tomorrow = html[html.index('data-fc-tomorrow="a"'):html.index('data-fc-verdict') if html.index('data-fc-verdict') > html.index('data-fc-tomorrow="a"') else html.index('data-fc-summary="1"')]
        self.assertIn(LINE, htmllib.unescape(tomorrow))
        self.assertNotIn(EM, html)

    def test_a_hub_of_texas_drawn_under_more_hubs(self):
        html = self.html["region-tex"]
        self.assertIn(f'data-fc-hub-drawn="{self.plain}"', html)
        block = html[html.index('data-fc-dah="'):]
        self.assertIn(SENTENCE, text(block))
        self.assertIn(LINE, htmllib.unescape(block))

    def test_california_keeps_its_forecast(self):
        html = self.html["region-cal"]
        self.assertIn(f'data-fc-hub-drawn="{self.kept}"', html)
        t = htmllib.unescape(html)
        self.assertNotIn("the line drawn is the day before's price", t)
        self.assertNotIn(LINE, t)


class TheCode(unittest.TestCase):
    def test_the_words_are_written_once(self):
        lib = src("site", "lib", "predict.ts")
        self.assertEqual(lib.count(SENTENCE), 1)
        for name in ("site/app/forecast/view.tsx", "site/app/forecast/realtime.tsx"):
            code = src(*name.split("/"))
            self.assertNotIn("no ERW method has beaten", code, name)
            self.assertIn("dayBeforeDrawn(", code, name)
            self.assertNotIn(EM, code, name)


if __name__ == "__main__":
    unittest.main()
