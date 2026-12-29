"""Chain 1010, item FOR-17 (the words version, in the page): no forecast where the demand EIA prints has stopped
behaving like demand.

Energy Research Warehouse (ERW). The rule: when the plain rule's percent error over the last 30 days (the same hour two
days before, summary.last_30_days.mape.yesterday of the place's file) is above 2.5 times its mean over the last two
years (scores.json, cut last_2_years), the place's demand is not a series a forecast can be made of, and the page writes
none: "No forecast: the demand EIA prints for this utility has not behaved like demand since April 2026." The month is
the first of the unbroken run of months the filing check flags up to the newest. A region whose sum holds such an
authority is held with the reason. On the committed files the rule flags Salt River Project (ba-srp) alone of 64
places, so the Southwest (region-sw) is held with it. The fault is in the register and in the site's copy of it.

The forecast build is to apply the same rule (warehouse/predict/run.py): needs rebuild.

    python -m unittest tests.test_c1010_for17 -v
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
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
FAULT = "eia930_srp_demand_not_like_demand"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def load(name):
    with open(os.path.join(PREDICT, name), encoding="utf-8") as f:
        return json.load(f)


def two_year_mape():
    sc = load("scores.json")
    at = {c: i for i, c in enumerate(sc["rows_columns"])}
    return {r[at["place"]]: r[at["mape"]] for r in sc["rows"]
            if r[at["series"]] == "demand" and r[at["cut"]] == "last_2_years" and r[at["method"]] == "yesterday"}


def flagged():
    """The rule, worked out from the files: {place: (ratio, since)}."""
    two, out = two_year_mape(), {}
    for p in load("index.json")["places"]:
        ser = (load(p["file"]).get("series") or {}).get("demand") or {}
        now = (((ser.get("summary") or {}).get("last_30_days") or {}).get("mape") or {}).get("yesterday")
        base = two.get(p["place"])
        if isinstance(now, (int, float)) and isinstance(base, (int, float)) and base > 0 and now > 2.5 * base:
            of = ser.get("operator_filing") or {}
            cols = of.get("months_columns") or []
            since = None
            if "flagged" in cols:
                for m in reversed(of.get("months") or []):
                    if m[cols.index("flagged")] is not True:
                        break
                    since = m[cols.index("month")]
            out[p["place"]] = (now / base, since)
    return out


def month_words(month):
    return f"{MONTHS[int(month[5:7]) - 1]} {month[:4]}"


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
            return {g["query"]["a"]: g["html"] for g in json.load(f)}


def text(html):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", html)))


class TheRule(unittest.TestCase):
    def test_it_flags_salt_river_project_alone_of_64(self):
        self.assertEqual(len(load("index.json")["places"]), 64)
        got = flagged()
        self.assertEqual(sorted(got), ["ba-srp"], got)
        ratio, since = got["ba-srp"]
        self.assertGreater(ratio, 2.5)
        if load("index.json")["built"][:10] == "2026-12-25":
            self.assertEqual(since, "2026-04")
            self.assertAlmostEqual(ratio, 3.42, delta=0.01)


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = draw([{"a": p, "s": "demand"} for p in ("ba-srp", "region-sw", "region-tex", "ba-azps")])
        cls.since = month_words(flagged()["ba-srp"][1])

    def test_salt_river_project_has_no_forecast(self):
        html = self.html["ba-srp"]
        self.assertIn(f"No forecast: the demand EIA prints for this utility has not behaved like demand since {self.since}.", text(html))
        self.assertIn('data-fc-no-forecast="a"', html)
        self.assertIn('data-fc-tomorrow="a" data-fc-shown="0"', html)
        self.assertNotIn('data-fc-verdict="a"', html)
        self.assertNotIn(EM, html)

    def test_the_southwest_is_held_with_the_reason(self):
        html = self.html["region-sw"]
        name = next(p["name"] for p in load("index.json")["places"] if p["place"] == "ba-srp")
        self.assertIn(f"No forecast: the Southwest's demand includes that of {name}, and the demand EIA prints for that utility has not behaved like demand since {self.since}.", text(html))
        self.assertIn('data-fc-tomorrow="a" data-fc-shown="0"', html)
        self.assertNotIn('data-fc-verdict="a"', html)

    def test_every_other_place_is_as_it_was(self):
        for place in ("region-tex", "ba-azps"):
            html = self.html[place]
            self.assertIn('data-fc-tomorrow="a" data-fc-shown="1"', html, place)
            self.assertIn('data-fc-verdict="a"', html, place)
            self.assertNotIn("No forecast:", text(html), place)
            self.assertNotIn("data-fc-no-forecast", html, place)


class TheDownloads(unittest.TestCase):
    def test_the_csv_routes_read_the_place_through_the_same_hold(self):
        for route in ("rows", "net"):
            code = src("site", "app", "forecast", route, "route.ts")
            self.assertIn("predictPlaceHeld(", code, route)


class TheDeploy(unittest.TestCase):
    def test_the_regions_index_travels_with_the_page_and_its_downloads(self):
        # a region is held by its authorities, which the regions' index names: without the file the hold would be
        # silent on the deployed page
        config = src("site", "next.config.ts")
        line = next(ln for ln in config.splitlines() if "FOR-17" not in ln and '"./data/regions/index.json"' in ln and "/forecast/rows" in ln)
        for route in ('"/forecast"', '"/forecast/rows"', '"/forecast/net"'):
            self.assertIn(route, line)
        with open(os.path.join(SITE, "data", "regions", "index.json"), encoding="utf-8") as f:
            regions = {r["code"]: r["bas"] for r in json.load(f)["regions"]}
        self.assertIn("SRP", regions["SW"])
        self.assertEqual(sum("SRP" in bas for bas in regions.values()), 1)


class TheRegister(unittest.TestCase):
    def test_the_fault_is_in_the_register_and_in_the_sites_copy(self):
        register = src("warehouse", "faults", "faults.yaml")
        self.assertNotIn(EM, register)
        ids = re.findall(r"^  - id: ([a-z0-9_]+)$", register, flags=re.M)
        self.assertIn(FAULT, ids)
        self.assertEqual(len(ids), len(set(ids)))
        site = json.loads(src("site", "data", "data_faults.json"))
        self.assertEqual(sorted(r["id"] for r in site["rows"]), sorted(ids))
        self.assertEqual(site["faults"], len(ids))
        self.assertEqual(sum(site["by_status"].values()), len(ids))
        self.assertEqual(sum(site["by_resolution"].values()), len(ids))
        row = next(r for r in site["rows"] if r["id"] == FAULT)
        self.assertIn("Salt River Project", row["title"])
        self.assertEqual(row["first"], "2026-04-01")
        self.assertEqual(row["resolution"], "open")
        self.assertIn("eia930_ba_demand_hourly", row["tables"])


class TheCode(unittest.TestCase):
    def test_the_rule_and_the_words_are_written_once(self):
        lib = src("site", "lib", "predict.ts")
        self.assertEqual(lib.count("NOT_DEMAND_RATIO = 2.5"), 1)
        self.assertEqual(lib.count("has not behaved like demand"), 1)
        view = src("site", "app", "forecast", "view.tsx")
        self.assertNotIn("has not behaved like demand", view)
        self.assertNotIn("April 2026", view)
        self.assertNotIn("April 2026", lib)


if __name__ == "__main__":
    unittest.main()
