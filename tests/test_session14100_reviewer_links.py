"""Chain 800, session 14100: every link a reviewer's page renders leads to a page a reviewer can open.

Energy Research Warehouse (ERW). Samuel's rule of 6 December 2026: "every link and button on every reviewer page leads to a
page a reviewer can open, never to the in-review page." The audit (runs/c800/s141/links/audit.md, not in git) found five
faults on window 1's pages, mended here:
  F1 to F3  /cost-of-power drew three CSV links whose routes answer 404 to all but the internal view while the page is in
            review; the links are drawn for the internal view alone (components/grid/InternalOnly.tsx, on the server).
  F4        All grids drew a box for each held grid (PJM, MISO, NYISO, ISO-NE); ticked and shown, it sent a reviewer to
            ?grid=pjm, the in-review page. The boxes are not drawn for a reviewer.
  F5        the Network view wrote a reviewer's pick of a held grid into the address (node=PJM), which a reload answers with
            the in-review page. It is left out of the address for a reviewer.
The check itself is site/scripts/check-reviewer-links.mjs: it serves the build as a reviewer and judges every <a href> and
<form action> of the HTML the server renders on every page a reviewer may open.

    python -m unittest tests.test_session14100_reviewer_links -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
SCRIPT = os.path.join(SITE, "scripts", "check-reviewer-links.mjs")

# window 1's pages (the start page, the Grid tool and its views, Datacenters and All grids, Research)
WINDOW1 = ["/start", "/grid", "/grid?grid=ercot&view=network", "/grid?grid=caiso&view=mix", "/grid?grid=spp&view=clean",
           "/grid?grid=us48&view=gravity", "/grid/caiso/alerts", "/cost-of-power", "/cost-of-power?view=allgrids", "/research"]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def node():
    n = shutil.which("node")
    if not n:
        raise unittest.SkipTest("node is not on the path")
    return n


def run_js(code):
    r = subprocess.run([node(), "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise AssertionError(r.stderr[-3000:])
    return json.loads(r.stdout)


class TheJudgement(unittest.TestCase):
    """The script's own rules, on links written here."""

    @classmethod
    def setUpClass(cls):
        html = (
            '<header><a href="/start">ERW</a><a href="/grid">Grid</a></header>'
            '<main><a href="/cost-of-power/battery">What a battery earns</a>'
            '<a href="/grid?grid=pjm&amp;view=mix">PJM</a>'
            '<a href="/grid?grid=ercot&amp;view=mix">ERCOT</a>'
            '<a href="#scenarios">scenario A</a>'
            '<a href="/digest">Digest</a>'
            '<a href="https://www.eia.gov/opendata/">EIA</a>'
            '<a href="https://github.com/someone/erw">code</a>'
            '<a href="/cost-of-power/months.csv?grid=ercot">CSV</a>'
            '<form action="/storage" method="get"><button>Go</button></form>'
            '<script>self.__next_f.push([1,"<a href=\\"/play\\">x</a>"])</script></main>'
        )
        cls.out = run_js(
            "const m = await import('./scripts/check-reviewer-links.mjs');"
            f"const html = {json.dumps(html)};"
            "const links = m.linksOfHtml(html);"
            "const answer = (to) => to.startsWith('/cost-of-power/months.csv') ? 'status 404' : 'open';"
            "console.log(JSON.stringify({ links: links.map((l) => [l.kind, l.href]),"
            "  faults: Object.fromEntries(links.map((l) => [l.href, m.judgeLink(l.href, '/cost-of-power', answer)])) }));"
        )

    def test_a_every_link_and_form_is_read_and_scripts_are_not(self):
        hrefs = [h for _, h in self.out["links"]]
        self.assertIn("/grid?grid=pjm&view=mix", hrefs)   # the entity undone
        self.assertIn(["form", "/storage"], self.out["links"])
        self.assertNotIn("/play", hrefs)                   # a string of the flight payload is not a drawn link
        self.assertEqual(len(hrefs), 11)

    def test_b_open_pages_places_and_other_sites_pass(self):
        f = self.out["faults"]
        for ok in ("/start", "/grid", "/grid?grid=ercot&view=mix", "#scenarios", "https://www.eia.gov/opendata/"):
            self.assertIsNone(f[ok], ok)

    def test_c_a_closed_page_a_held_grid_a_file_that_404s_and_the_repository_fail(self):
        f = self.out["faults"]
        self.assertIn("not on the reviewer's list", f["/cost-of-power/battery"])
        self.assertIn("not on the reviewer's list", f["/grid?grid=pjm&view=mix"])
        self.assertIn("not on the reviewer's list", f["/digest"])
        self.assertIn("not on the reviewer's list", f["/storage"])
        self.assertEqual(f["/cost-of-power/months.csv?grid=ercot"], "answers the reviewer status 404")
        self.assertEqual(f["https://github.com/someone/erw"], "the repository's address")


class TheMends(unittest.TestCase):
    """F1 to F5 in the sources."""

    def test_f1_f3_the_csv_links_are_the_internal_views(self):
        page = src("site", "app", "cost-of-power", "page.tsx")
        self.assertIn('import { InternalOnly } from "@/components/grid/InternalOnly";', page)
        inside = re.findall(r"<InternalOnly>(.*?)</InternalOnly>", page, flags=re.S)
        joined = " ".join(inside)
        for words in ("Every month, CSV", "The other tables, CSV", "The tariff lines as filed, CSV"):
            self.assertIn(words, joined, words)
        outside = re.sub(r"<InternalOnly>.*?</InternalOnly>", "", page, flags=re.S)
        for a in ("download>Every month, CSV</a>", "download>The other tables, CSV</a>", "download>The tariff lines as filed, CSV</a>"):
            self.assertNotIn(a, outside, a)
        # the routes still refuse all but the internal view while the page is in review: the reason for the mend
        for r in ("months.csv", "tables.csv"):
            self.assertIn("if (!(await internalView()) && statusOf(\"/cost-of-power\") === \"review\")", src("site", "app", "cost-of-power", r, "route.ts"))

    def test_f4_all_grids_draws_no_held_grids_box_for_a_reviewer(self):
        form = src("site", "app", "cost-of-power", "AllGridsForm.tsx")
        self.assertIn("const reviewer = useReviewerView();", form)
        self.assertIn('{GRID_ORDER.filter((g) => !(reviewer && heldWord(g))).map((g) => <label key={g} className="flex items-center gap-1" data-grid={g}>', form)
        self.assertNotIn("{GRID_ORDER.map((g) => <label", form)
        out = run_js(
            "const r = await import('./lib/reviewer.ts');"
            "const order = ['ercot', 'caiso', 'nyiso', 'isone', 'spp', 'miso', 'pjm'];"
            "console.log(JSON.stringify(order.filter((g) => !r.heldWord(g))));"
        )
        self.assertEqual(out, ["ercot", "caiso", "spp"])
        # app/globals.css hides a held grid's label[data-grid] for a reviewer too
        css = src("site", "app", "globals.css")
        self.assertIn('html[data-reviewer] label[data-grid="pjm"]', css)

    def test_f5_the_network_writes_no_held_pick_into_a_reviewers_address(self):
        net = src("site", "app", "network", "Network.tsx")
        self.assertIn("grid: pick && !(reviewer && heldWord(pick.id)) ? pick.id : null,", net)
        self.assertIn('import { heldWord } from "@/lib/reviewer";', net)
        out = run_js(
            "const r = await import('./lib/reviewer.ts');"
            "console.log(JSON.stringify(['PJM', 'MISO', 'NYIS', 'ISNE', 'ERCO', 'CISO', 'SWPP'].map((c) => r.heldWord(c))));"
        )
        self.assertEqual(out, [True, True, True, True, False, False, False])

    def test_the_reviewers_menu_and_footer_open(self):
        out = run_js(
            "const r = await import('./lib/reviewer.ts');"
            "console.log(JSON.stringify([...r.REVIEWER_NAV.map((n) => n.href), '/start', '/data', '/terms', '/privacy'].filter((h) => !r.reviewerMay(h))));"
        )
        self.assertEqual(out, [])
        layout = src("site", "app", "layout.tsx")
        for h in ('<Link href="/data" gate="quiet">', '<Link href="/terms">', '<Link href="/privacy">'):
            self.assertIn(h, layout)


def newest_source():
    newest = os.path.getmtime(os.path.join(SITE, "proxy.ts"))
    for top in ("app", "lib", "components"):
        for d, _, files in os.walk(os.path.join(SITE, top)):
            for f in files:
                newest = max(newest, os.path.getmtime(os.path.join(d, f)))
    return newest


class AgainstABuild(unittest.TestCase):
    """Every href and form action the server renders for a reviewer on window 1's pages opens to the reviewer."""

    def test_every_href_a_reviewer_page_renders_is_in_the_open_list(self):
        build = os.path.join(SITE, ".next", "BUILD_ID")
        if not os.path.exists(build):
            self.skipTest("no build (site/.next/BUILD_ID)")
        if os.path.getmtime(build) < newest_source():
            self.skipTest("the build is older than the site's sources: it would judge old code")
        if not os.path.isdir(os.path.join(SITE, "node_modules", "next")):
            self.skipTest("no node_modules/next to start the build with")
        env = dict(os.environ, MSYS_NO_PATHCONV="1")
        r = subprocess.run([node(), "scripts/check-reviewer-links.mjs", "--pages", ",".join(WINDOW1)],
                           cwd=SITE, capture_output=True, text=True, timeout=600, env=env)
        self.assertEqual(r.returncode, 0, r.stdout[-4000:] + r.stderr[-2000:])
        self.assertIn("check-reviewer-links: passed", r.stdout)


if __name__ == "__main__":
    unittest.main()
