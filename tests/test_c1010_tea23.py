"""Chain 1010, item TEA-23 (session 49101): the tour shows no stop whose page is shut, and says the Digest is a paused
archive.

Energy Research Warehouse (ERW). Two faults in the guided tour (/tour):

  1. Once the site is open, the menu and the home page name a page only while its line of the release list is live
     (site/lib/openpages.ts, named). The tour did not ask: it listed every stop, and a visitor pressing "Open" on a
     stop whose page is still in review met the in-review page. Now the tour's first page, each stop's page and the
     progress bar read the stops through one filter (site/app/tour/stops.ts over the plain function of
     site/app/tour/shown.ts), and a shut stop is on none of them. The filter is not in site/lib/tour.ts, which plain
     node loads (site/scripts/check-tour.mjs) and which stays the whole written path.
  2. Stop 7 called the Energy Digest "the weekday brief: the day's energy news". No Digest has been written since the
     issue of 12 November 2026 (site/lib/pages.ts, NEWSLETTERS_PAUSED). While that switch is on, the stop says "an
     archive, paused since 12 November 2026", the day read from the newest Digest held, not typed.

    python -m unittest tests.test_c1010_tea23 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
TOUR = ("site", "app", "tour")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFilterIsInThePages(unittest.TestCase):
    def test_the_three_files_read_the_shown_stops(self):
        for name in (("page.tsx",), ("[stop]", "page.tsx"), ("TourBar.tsx",)):
            text = src(*TOUR, *name)
            self.assertIn("shownStops()", text, name)
            self.assertRegex(text, r'import \{[^}]*shownStops[^}]*\} from "\.\.?/stops";', name)

    def test_no_file_of_the_three_draws_the_whole_list(self):
        for name in (("page.tsx",), ("TourBar.tsx",)):
            self.assertNotIn("STOPS.map(", src(*TOUR, *name), name)
            self.assertNotIn("STOPS.length", src(*TOUR, *name).replace("RULED_STOPS.length", ""), name)
        stop = src(*TOUR, "[stop]", "page.tsx")
        self.assertNotIn("STOPS[n", stop)                 # the stop drawn, and the next one, come from the shown stops
        self.assertIn("return STOPS.map((_, i) => ({ stop: String(i + 1) }));", stop)   # a build still makes every address; a shut one answers not found
        self.assertIn("if (!n) notFound();", stop)

    def test_the_list_plain_node_loads_is_not_filtered(self):
        lib = src("site", "lib", "tour.ts")
        self.assertNotRegex(lib, r"^import ", "site/lib/tour.ts imports nothing")
        self.assertNotIn("openpages", lib)
        self.assertNotIn("release", lib.split("export type Stop")[1])
        self.assertIn("export const STOPS: Stop[] = [...RULED_STOPS, ...NEW_STOPS.filter((s) => s.landed)];", lib)

    def test_the_filter_asks_the_release_list_and_the_pause_switch(self):
        stops = src(*TOUR, "stops.ts")
        self.assertIn('import { named } from "@/lib/openpages";', stops)
        self.assertIn('import { NEWSLETTERS_PAUSED } from "@/lib/pages";', stops)
        self.assertIn("digestDates()[0]", stops)
        self.assertIn("shownOf(STOPS, named, NEWSLETTERS_PAUSED, digestDates()[0])", stops)
        shown = src(*TOUR, "shown.ts")
        self.assertNotRegex(shown, r'^import (?!type )', "the plain function imports no code")
        self.assertNotRegex(shown, r"\b20\d\d\b", "no day is typed in the function")


class TheDigestsStop(unittest.TestCase):
    def test_the_newest_digest_held_is_of_12_november_2026(self):
        days = sorted(f[:-3] for f in os.listdir(os.path.join(ROOT, "docs", "digest")) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.md", f))
        self.assertEqual(days[-1], "2026-11-12")
        self.assertIn("export const NEWSLETTERS_PAUSED: boolean = true;", src("site", "lib", "pages.ts"))

    def test_the_words(self):
        shown = src(*TOUR, "shown.ts")
        self.assertIn("an archive, paused since ${dayWords(newest)}", shown)


class AsDrawn(unittest.TestCase):
    def test_node(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or the site's packages are absent: node --import ./scripts/alias-register.mjs scripts/test-c1010-tea23.mjs")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-c1010-tea23.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-1500:])
        self.assertIn("ok", r.stdout)


if __name__ == "__main__":
    unittest.main()
