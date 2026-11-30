"""Session 11418 (chain 770, part C; finding 61 of the section "Gate 3 of 28 November" in
docs/reviews/changed-since-audit-2026-11-28.md; the weekend page's line on /forecast): the wind and solar file
(site/data/predict/wind_solar.json, built 10:04 UTC 28 November) names three generation-only balancing authorities for
the Northwest, AVRN, GRID and GWA, "shown on its region's place file beside the region's own entry". On this branch the
Northwest's view of /forecast draws each of them beside the region's own past-day chart, and its net demand, wind and
solar CSV carries their rows under their own ids; none of the Northwest's own figures moves.

Measured on origin/main (4eee46d1e): no block, no row, the three named 0 times on the page. On this branch: 3 blocks
(AVRN wind, GRID wind and solar, GWA wind; each forecast and what happened, so 8 lines), 24 hours each on 25 November;
the CSV's mean of what happened AVRN wind 254.6 MW, GRID wind 213.6 and solar 31.4, GWA wind 34.4 over 841 hours each.
The page with the new block taken out, and the CSV's Northwest rows and header, are byte for byte the page and CSV of
origin/main (their hashes below)."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
FILE = os.path.join(SITE, "data", "predict", "wind_solar.json")
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))
BUILT = "2026-11-28T10:04:23Z"
GEN_ONLY = ["ba-avrn", "ba-grid", "ba-gwa"]
# origin/main's page for the Northwest and its CSV (the Northwest's own rows and header), drawn by the same script
# chain 795: the heading reads "Forecast for Saturday 28 Nov 2026" where it read "Tomorrow" (25 characters more; 40eb953283445f24, 893228 before)
OWN_HTML_SHA, OWN_HTML_LEN, OWN_CSV_SHA = "5c076bcbafea0bc5", 893253, "5db43b9719d2c01d"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def beside(places, place):
    """site/lib/predictlines.ts windSolarBeside: the entries other than the place's own that name it and carry generation_only."""
    own = next((i for i, e in enumerate(places) if place in (e.get("shown_for") or [])), None)
    return [e["place"] for i, e in enumerate(places) if i != own and e.get("generation_only") and place in (e.get("shown_for") or [])]


class TheFile(unittest.TestCase):
    def setUp(self):
        with open(FILE, encoding="utf-8") as f:
            self.ws = json.load(f)

    def test_the_three_are_beside_the_northwest_and_nowhere_else(self):
        places = self.ws["places"]
        self.assertEqual(beside(places, "region-nw"), GEN_ONLY)
        named = {p for e in places for p in (e.get("shown_for") or [])}
        self.assertEqual({p for p in named if beside(places, p)}, {"region-nw"})

    def test_the_code_reads_the_files_words(self):
        lib = src("site", "lib", "predictlines.ts")
        self.assertIn("export function windSolarBeside(", lib)
        self.assertIn("generation_only?: string | null", lib)
        body = re.search(r"export function netCsv\(.*?\n}\n", lib, re.S).group(0)
        self.assertIn("windSolarBeside(file, place.place)", body)
        lines = src("site", "app", "forecast", "lines.tsx")
        self.assertIn("windSolarBeside(ws, slot.place.place)", lines)
        self.assertIn("function BesideDay(", lines)
        # the chart says EIA's total of the region already counts the authority's output (data request 99)
        self.assertIn("own total, as EIA publishes it, already counts this output", lines)


@unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
class WhatAReaderSees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FILE, encoding="utf-8") as f:
            if json.load(f).get("built") != BUILT:
                raise unittest.SkipTest(f"the measured file was built {BUILT}")
        r = subprocess.run([NODE, "--import", "./scripts/events-page-register.mjs", "scripts/test-forecast-beside.mjs"],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
        if r.returncode != 0:
            raise AssertionError(f"the drawing script failed: {r.stderr[-2000:]}")
        cls.d = json.loads(r.stdout.strip().splitlines()[-1])

    def test_each_is_drawn_beside_the_northwest(self):
        b = {x["id"]: x for x in self.d["blocks"]}
        self.assertEqual(list(b), GEN_ONLY)
        self.assertEqual(b["ba-avrn"]["lines"], ["Wind", "Wind, actual"])
        self.assertEqual(b["ba-grid"]["lines"], ["Solar", "Solar, actual", "Wind", "Wind, actual"])
        self.assertEqual(b["ba-gwa"]["lines"], ["Wind", "Wind, actual"])
        for k in GEN_ONLY:
            self.assertEqual((b[k]["day"], b[k]["hours"]), ("2026-11-25", 24), k)
            self.assertIn(f"({k}), beside Northwest", b[k]["title"], k)

    def test_the_csv_carries_their_rows_and_the_means(self):
        rows = self.d["rows"]
        mean = lambda k: round(rows[k]["actual_sum"] / rows[k]["actual_n"], 1)
        self.assertEqual(mean("ba-avrn|wind|history"), 254.6)
        self.assertEqual(mean("ba-grid|wind|history"), 213.6)
        self.assertEqual(mean("ba-grid|solar|history"), 31.4)
        self.assertEqual(mean("ba-gwa|wind|history"), 34.4)
        for k in ("ba-avrn|wind", "ba-grid|wind", "ba-grid|solar", "ba-gwa|wind"):
            self.assertEqual((rows[f"{k}|history"]["rows"], rows[f"{k}|tomorrow"]["rows"]), (841, 24), k)
        self.assertNotIn("ba-avrn|solar|history", rows)
        self.assertEqual(len(self.d["beside_header"]), 3)

    def test_none_of_the_northwests_own_figures_moves(self):
        rows = self.d["rows"]
        self.assertEqual(mean_of(rows, "region-nw|wind|history"), 6036.2)
        self.assertEqual(mean_of(rows, "region-nw|solar|history"), 2354.0)
        self.assertEqual((self.d["own_html_sha"], self.d["own_html_len"]), (OWN_HTML_SHA, OWN_HTML_LEN))
        self.assertEqual(self.d["own_csv_sha"], OWN_CSV_SHA)


def mean_of(rows, k):
    return round(rows[k]["actual_sum"] / rows[k]["actual_n"], 1)


class NoEmDash(unittest.TestCase):
    def test_no_em_dash(self):
        for p in (("site", "lib", "predictlines.ts"), ("site", "app", "forecast", "lines.tsx"), ("site", "scripts", "test-forecast-beside.mjs"), ("tests", "test_ready_forecast_nw_genonly.py")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
