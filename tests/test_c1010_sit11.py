"""Chain 1010, item SIT-11, an OWNER item (lane "sit", session 49101): the datacenter film's line, and /demos drawn
from the films that are open.

Energy Research Warehouse (ERW). For Samuel's ruling (his open question 5 of 21 December 2026, the four open demo
pages). Two things, and the release list (site/lib/release.ts) is not touched: every film is as open as it was.

  1. The line under the datacenter film said "Describe a load and what it pays changes". The film shows wholesale
     energy alone, with no delivery, transmission or fees, which is not what a datacenter pays. It now reads
     "Describe a load and its wholesale energy cost changes".
  2. /demos drew every film of its list whatever the status of the film's own page. A film has its page's status: were
     one film's page put back in review, a visitor's player on /demos would ask for a film the curtain refuses and
     stand empty. /demos now draws the films whose own page is open (shownDemos), counts them in its first line, and
     the page of one film links back in the same count. With the list as it is, all three are drawn as before.

    python -m unittest tests.test_c1010_sit11 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
LINE = "Describe a load and its wholesale energy cost changes: when it turns off, then its size; then the hubs of two grids side by side."
SCRIPT = """
const D = await import('./lib/demos.ts');
const R = await import('./lib/release.ts');
const shut = (...ids) => (p) => (ids.some((i) => p === '/demos/' + i) ? 'review' : R.statusOf(p));
const ids = (st) => (typeof D.shownDemos === 'function' ? D.shownDemos(st).map((d) => d.id) : null);
const w = (name, n) => (typeof D[name] === 'function' ? D[name](n) : null);
process.stdout.write(JSON.stringify({
  demos: D.DEMOS.map((d) => ({ id: d.id, title: d.title, line: d.line, href: d.href })),
  status: ['/demos', '/demos/battery', '/demos/network', '/demos/datacenter'].map((p) => R.statusOf(p)),
  now: ids(R.statusOf), one: ids(shut('datacenter')), two: ids(shut('datacenter', 'battery')), none: ids(() => 'review'),
  tools: [0, 1, 2, 3].map((n) => w('toolsWords', n)), all: [1, 2, 3].map((n) => w('allDemosWords', n)),
}));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "needs node and site/node_modules")
class TheFilmsDrawn(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", SCRIPT], cwd=SITE, capture_output=True, text=True, timeout=300, encoding="utf-8")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.d = json.loads(r.stdout)

    def test_the_datacenter_film_s_line(self):
        by = {x["id"]: x for x in self.d["demos"]}
        self.assertEqual(by["datacenter"]["line"], LINE)
        self.assertNotIn("what it pays changes", by["datacenter"]["line"])
        # the two other films' lines and every title and address are as they were
        self.assertEqual(by["battery"]["line"], "Change an assumption and the answer changes: how long the battery lasts, then how it is scheduled.")
        self.assertEqual(by["network"]["line"], "Who sends power to whom, hour by hour: California's evening on the map, then Texas during Uri in three dimensions.")
        self.assertEqual([(x["id"], x["title"], x["href"]) for x in self.d["demos"]],
                         [("battery", "What a battery earns", "/cost-of-power/battery"), ("network", "The power grid as a network", "/network"),
                          ("datacenter", "What a datacenter pays", "/cost-of-power")])

    def test_the_release_list_is_as_it_was_and_all_three_are_drawn(self):
        self.assertEqual(self.d["status"], ["live"] * 4)
        self.assertEqual(self.d["now"], ["battery", "network", "datacenter"])

    def test_a_film_whose_page_is_shut_is_not_drawn(self):
        d = self.d
        self.assertEqual(d["one"], ["battery", "network"])
        self.assertEqual(d["two"], ["network"])
        self.assertEqual(d["none"], [])

    def test_the_count_in_words_follows_the_films_drawn(self):
        self.assertEqual(self.d["tools"], ["No tools", "One tool", "Two tools", "Three tools"])
        self.assertEqual(self.d["all"], ["The demos page", "Both demos", "All three demos"])


class ThePages(unittest.TestCase):
    def test_demos_draws_the_open_films_and_counts_them(self):
        page = src("site", "app", "demos", "page.tsx")
        self.assertIn("shownDemos(statusOf)", page)
        self.assertNotIn("{DEMOS.map(", page)
        self.assertIn("toolsWords(demos.length)", page)
        self.assertIn("ten seconds each, recorded from the real pages.", page)

    def test_one_film_s_page_links_back_in_the_same_count(self):
        one = src("site", "app", "demos", "[id]", "page.tsx")
        self.assertIn("allDemosWords(shownDemos(statusOf).length)", one)

    def test_the_library_reads_no_new_file_and_imports_nothing_new(self):
        lib = src("site", "lib", "demos.ts")
        self.assertEqual([ln for ln in lib.split("\n") if ln.startswith("import ")], ['import fs from "node:fs";', 'import path from "node:path";'])
        self.assertNotIn(chr(0x2014), lib)


if __name__ == "__main__":
    unittest.main()
