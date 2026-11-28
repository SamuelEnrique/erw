"""What changed since the audits, gate 3 of 28 November (session 11417, docs/reviews/changed-since-audit-2026-11-28.md,
finding 61, for Samuel's ruling; a row for the page's owner): chain 730's v9 wind and solar file
(site/data/predict/wind_solar.json, built 10:04 UTC 28 November, landed with gate 3) adds three generation-only
balancing authorities, AVRN, GRID and GWA, each with shown_for ["region-nw"] and the words "shown on its region's place
file beside the region's own entry". The page shows one entry a place: windSolarFor (site/lib/predictlines.ts) takes
the FIRST entry whose shown_for names the place, and region-nw's own entry comes first. So no address of /forecast
draws the three, and the Northwest's net demand, wind and solar CSV (netCsv) carries none of them. Their mean output
over the file's history: AVRN wind 254.6 MW, GRID wind 213.6 MW and solar 31.4 MW, GWA wind 34.4 MW (the Northwest's
own wind 6,036.2 MW, solar 2,354.0 MW; whether EIA's Northwest total already holds the three was not checked here).

Passes on main: it shows the finding. Drawing the three would add figures a reader sees, so nothing is changed here.

Session 11418 (wip/ready-forecast-nw-genonly, the other choice readied): windSolarFor still takes the region's own entry
(the Northwest's own lines do not move), and windSolarBeside now gives the three beside it; the test asserts that.
What a reader sees is tested in tests/test_ready_forecast_nw_genonly.py."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "site", "data", "predict", "wind_solar.json")
LIB = os.path.join(ROOT, "site", "lib", "predictlines.ts")
BUILT = "2026-11-28T10:04:23Z"
GEN_ONLY = ["ba-avrn", "ba-grid", "ba-gwa"]


def wind_solar_for(places, place):
    """site/lib/predictlines.ts windSolarFor, for a file that carries shown_for: the first entry naming the place."""
    for e in places:
        if place in (e.get("shown_for") or []):
            return e["place"]
    return None


class GenerationOnlyEntries(unittest.TestCase):
    def setUp(self):
        with open(FILE, encoding="utf-8") as f:
            self.ws = json.load(f)
        if self.ws.get("built") != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {self.ws.get('built')}")

    def test_the_file_says_the_three_are_shown_beside_the_region(self):
        by = {e["place"]: e for e in self.ws["places"]}
        for k in GEN_ONLY:
            self.assertEqual(by[k].get("shown_for"), ["region-nw"], k)
            self.assertIn("beside the region's own entry", by[k].get("generation_only", ""), k)
            self.assertEqual(by[k]["fuels"]["wind"]["status"], "shown", k)

    def test_the_own_entry_is_still_the_regions(self):
        # session 11418: the place's own entry is unchanged; the three are not it, they are drawn beside it
        places = self.ws["places"]
        named = {p for e in places for p in (e.get("shown_for") or [])}
        shown = {wind_solar_for(places, p) for p in named}
        self.assertEqual(wind_solar_for(places, "region-nw"), "region-nw")
        for k in GEN_ONLY:
            self.assertNotIn(k, shown, k)

    def test_the_page_takes_one_entry_a_place_and_draws_the_three_beside_it(self):
        with open(LIB, encoding="utf-8") as f:
            src = f.read()
        body = re.search(r"export function windSolarFor\(.*?\n}\n", src, re.S).group(0)
        self.assertIn("findIndex((p) => (p.shown_for ?? []).includes(place))", body)
        self.assertNotIn("filter(", body)
        beside = re.search(r"export function windSolarBeside\(.*?\n}\n", src, re.S).group(0)
        self.assertIn("pi !== own?.pi && !!p.generation_only && (p.shown_for ?? []).includes(place)", beside)
        csv = re.search(r"export function netCsv\(.*?\n}\n", src, re.S).group(0)
        self.assertIn("windSolarBeside(file, place.place)", csv)
        with open(os.path.join(ROOT, "site", "app", "forecast", "lines.tsx"), encoding="utf-8") as f:
            self.assertIn("windSolarBeside(ws, slot.place.place)", f.read())


if __name__ == "__main__":
    unittest.main()
