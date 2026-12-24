"""Session 14000 (chain 800, look B): the reviewer's header menu is the mockups' six plain links.

Energy Research Warehouse (ERW). The mockup header (docs/brand/lookb-artboards.md, every section's <header>) names
Grid, Datacenters, Ask, Research, Thesis Builder and About, in that order, and nothing else. Until this session a
reviewer's menu was lib/pages.ts's groups filtered by the reviewer list: "Grid" a dropdown with its grids, "Economics"
and "Analysis" as menus, and Data and Terms under About. No network, no model, no build.

    python -m unittest tests.test_session14000_reviewer_nav -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")

WANT = [
    ["Grid", "/grid"],
    ["Datacenters", "/cost-of-power"],
    ["Ask", "/ask"],
    ["Research", "/research"],
    ["Thesis Builder", "/thesis"],
    ["About", "/about"],
]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def run_js(code):
    n = shutil.which("node")
    if not n:
        raise unittest.SkipTest("node is not on the path")
    r = subprocess.run([n, "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code],
                       cwd=SITE, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise AssertionError(r.stderr[-3000:])
    return json.loads(r.stdout)


class TheReviewersMenu(unittest.TestCase):
    def test_the_list_is_exactly_the_six_of_the_mockup(self):
        out = run_js('const r = await import("./lib/reviewer.ts");'
                     "console.log(JSON.stringify({ nav: r.REVIEWER_NAV.map((x) => [x.label, x.href]),"
                     " may: r.REVIEWER_NAV.map((x) => r.reviewerMay(x.href)) }));")
        self.assertEqual(out["nav"], WANT)
        # every one is a page the reviewer link opens
        self.assertEqual(out["may"], [True] * 6)

    def test_the_mockup_header_names_the_same_six(self):
        art = src("docs", "brand", "lookb-artboards.md")
        head = art[art.index('<nav aria-label="Main"'):]
        head = head[:head.index("</nav>")]
        for label, _ in WANT:
            self.assertIn(f">{label}</a>", head)
        self.assertEqual(head.count("<a "), 6)

    def test_nav_draws_the_list_as_plain_links_for_a_reviewer_only(self):
        nav = src("site", "components", "Nav.tsx")
        self.assertIn('import { REVIEWER_NAV } from "@/lib/reviewer";', nav)
        self.assertIn("{reviewer ? REVIEWER_NAV.map((n) => (", nav)
        # the reviewer's branch is links only: no <details>, no dropdown, before the visitor's and internal view's menus
        branch = nav[nav.index("{reviewer ? REVIEWER_NAV.map((n) => ("):nav.index(")) : menus.map((g, gi) => {")]
        self.assertNotIn("<details", branch)
        self.assertNotIn("<summary", branch)
        self.assertIn("data-reviewer-nav={n.href}", branch)
        # the internal view wins over the reviewer's (as before) and keeps lib/pages.ts's menus
        self.assertIn("const narrow = useReviewer() && !internal;", nav)
        self.assertIn("const reviewer = siteOpen() ? known : narrow;", nav)  # session 30077: the visitor's menu once the site is open
        self.assertNotIn("REVIEWER_MENUS", nav)
        # the route check asks the HTML for the six by their data attribute
        routes = src("site", "scripts", "check-routes.mjs")
        self.assertIn('home.html.includes(`data-reviewer-nav="${n.href}"`)', routes)


if __name__ == "__main__":
    unittest.main()
