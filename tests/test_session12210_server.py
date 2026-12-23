"""Session 12210 (chain 800, hostile read item 10): the reviewer's view is the server's, the in-review page's heading is
generic, and the closed tools' files are gated (rows R1-menu, D4, P6, P7 and M10 of docs/state/landing_request_window1.md;
docs/reviews/scv-2026-12-04/hostile-read.md, item 10).

Energy Research Warehouse (ERW). Samuel's word of 4 December 2026: "reviewer status decided on the server, so no
battery, storage, seller or game name is in the HTML a reviewer receives; site/public/seller gated; the in-review page's
heading generic". No network, no model, no build. The tests read the source files; where node and the site's loader
are there, they also run the menu's filter and the proxy's rule.

    python -m unittest tests.test_session12210_server -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest
from open_pages import visitor_gets  # noqa: E402  (session 30079: the one list)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
CLOSED_WORDS = re.compile(r"batter|storage|seller|game|generator|shoulder", re.I)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def node():
    n = shutil.which("node")
    if not n:
        raise unittest.SkipTest("node is not on the path")
    return n


def run_js(code):
    r = subprocess.run([node(), "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code],
                       cwd=SITE, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise AssertionError(r.stderr[-3000:])
    return json.loads(r.stdout)


def site_files(ext=(".tsx", ".ts")):
    for base, dirs, files in os.walk(SITE):
        dirs[:] = [d for d in dirs if d not in ("node_modules", ".next", "_retired")]
        for f in files:
            if f.endswith(ext):
                yield os.path.join(base, f)


class TheServersView(unittest.TestCase):
    """R1-menu and D4: the HTML a server renders is the reviewer's view, and the fuller views come in the browser."""

    def test_r1_menu_the_server_and_an_unknown_browser_get_the_reviewers_view(self):
        rv = src("site", "components", "Reviewer.tsx")
        # three values; the server's snapshot is "unknown", and useReviewer() is false only for "visitor"
        self.assertIn('export type ReviewerState = "unknown" | "reviewer" | "visitor";', rv)
        self.assertIn('let state: ReviewerState = "unknown";', rv)
        self.assertIn('return useSyncExternalStore(subscribe, () => state, () => "unknown");', rv)
        self.assertIn('return useReviewerState() !== "visitor";', rv)
        self.assertIn('state = j.reviewer ? "reviewer" : "visitor";', rv)
        # no answer (an error, a refused request) leaves "unknown", never the visitor's wider view
        self.assertIn('if (!j || typeof j.reviewer !== "boolean") return;', rv)
        self.assertNotIn("() => false", rv)
        nav = src("site", "components", "Nav.tsx")
        self.assertIn("const narrow = useReviewer() && !internal;", nav)
        self.assertIn("const reviewer = siteOpen() ? known : narrow;", nav)  # session 30077: the visitor's menu once the site is open
        # session 14000 (look B): the reviewer's menu is lib/reviewer.ts REVIEWER_NAV, the mockup's six plain links
        self.assertIn("{reviewer ? REVIEWER_NAV.map((n) => (", nav)
        self.assertIn(")) : menus.map((g, gi) => {", nav)
        self.assertIn('<span hidden={reviewer} className="nav-aside', nav)

    def test_r1_menu_the_reviewers_menu_names_no_closed_tool(self):
        # session 14000 (look B): Nav.tsx draws lib/reviewer.ts REVIEWER_NAV for a reviewer (until 14000 REVIEWER_MENUS,
        # lib/pages.ts's groups filtered by reviewerMay)
        out = run_js(
            'const p = await import("./lib/pages.ts"); const r = await import("./lib/reviewer.ts");'
            "const name = (x) => x.menu ?? x.label;"
            "const words = r.REVIEWER_NAV.flatMap((x) => [x.label, x.href]);"
            "const all = p.GROUPS.filter((g) => !g.aside).flatMap((g) => [...g.pages, ...(g.sub?.pages ?? [])].map(name));"
            "console.log(JSON.stringify({ words, all }));")
        self.assertTrue(out["words"], "the reviewer's menu is not empty")
        for w in out["words"]:
            self.assertIsNone(CLOSED_WORDS.search(w), w)
        self.assertNotIn("Games", out["words"])
        # the visitor's menu, drawn only once /api/reviewer answers "not a reviewer", does hold them: the proof the filter bites
        for w in ("Batteries", "Home battery game", "The EV game"):
            self.assertIn(w, out["all"])

    def test_d4_every_view_wider_than_the_reviewers_waits_for_the_answer(self):
        users = []
        for f in site_files():
            t = open(f, encoding="utf-8").read()
            if "useReviewer()" in t and not f.endswith(os.path.join("components", "Reviewer.tsx")):
                users.append(os.path.relpath(f, SITE).replace(os.sep, "/"))
                # every caller lets the internal view win, so the internal view still replaces the server's at hydration
                for line in t.splitlines():
                    if "useReviewer()" in line and "import" not in line and not line.strip().startswith(("//", "*", "/*")):
                        self.assertIn("useReviewer() && !internal", line, f)
        self.assertGreaterEqual(set(users), {"components/Nav.tsx", "components/SiteLink.tsx", "components/GateRestore.tsx", "app/cost-of-power/Tabs.tsx"})
        tabs = src("site", "app", "cost-of-power", "Tabs.tsx")
        # the tab "What a battery earns" is drawn only after reviewer turns false
        self.assertLess(tabs.index("if (reviewer) return null;"), tabs.index('"What a battery earns"'))
        link = src("site", "components", "SiteLink.tsx")
        self.assertLess(link.index("if (reviewer && gated(href)) return <span"), link.index('<span className="gate-label">in review</span>'))
        # a listed page is a link only once the answer is "reviewer": the HTML every browser receives links no page in
        # review, as session 67 ruled, and scripts/check-routes.mjs asks the built HTML for the reviewer's menu and no
        # closed page's name
        self.assertIn('const knownReviewer = useReviewerState() === "reviewer" && !internal;', link)
        self.assertIn("if (knownReviewer && gated(href) && reviewerMay(href)) return <Link", link)
        self.assertIn('if (knownReviewer && href === "/") return <Link {...props} href="/start" />;', link)
        routes = src("site", "scripts", "check-routes.mjs")
        self.assertIn("for (const p of LISTED.filter((x) => NEVER.test(x.href))) {", routes)
        self.assertIn("msgs.push(`the HTML names the closed page", routes)
        self.assertIn("a page in review is a link on the home page", routes)
        # GateRestore removes and rewrites links only for a browser known to be a reviewer's: what it removes cannot come back
        gr = src("site", "components", "GateRestore.tsx")
        self.assertIn('const knownReviewer = useReviewerState() === "reviewer" && !internal;', gr)
        self.assertIn("if (!internal && !knownReviewer) return;", gr)
        self.assertIn("if (knownReviewer && !reviewerMay(s.dataset.gateHref!)) {", gr)
        self.assertIn("}, [internal, knownReviewer, path]);", gr)


class TheInReviewPage(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "in-review", "page.tsx")
        self.code = re.sub(r"^\s*//.*$", "", self.page, flags=re.M)

    def test_p6_one_generic_heading_names_no_tool(self):
        self.assertIn('<h1 className="mb-2 font-serif text-3xl text-accent">In review</h1>', self.page)
        self.assertEqual(len(re.findall(r"<h1\b", self.page)), 1)
        self.assertNotIn("nameOf", self.code)
        self.assertNotIn("hit.label", self.code)
        self.assertIsNone(CLOSED_WORDS.search(self.code.split("export default")[1].split("<ToolSection")[0]))
        # a reviewer is offered no open page the reviewer link does not open (the demos), decided on the server
        self.assertIn("(await cookies()).get(REVIEWER_COOKIE)?.value", self.page)
        self.assertIn('RELEASE[p.href] === "live" && (!reviewer || reviewerMay(p.href))', self.page)

    def test_p7_the_address_asked_for_is_never_printed(self):
        self.assertNotIn("searchParams", self.code)
        self.assertNotIn("sp.path", self.code)
        self.assertNotRegex(self.code, r"\{path\b")
        self.assertIn("export default async function InReview() {", self.page)


class TheClosedFiles(unittest.TestCase):
    """M10: the seller's and the battery page's files under site/public answer 404 without the internal cookie."""

    def test_m10_the_rule_and_the_matcher(self):
        p = src("site", "proxy.ts")
        self.assertIn("export const CLOSED_FILES = /^\\/+(seller|battery)\\/(.*\\/)?[^/]*\\.[a-z0-9]+\\/*$/i;", p)
        self.assertIn('if (closedFile(path)) return "closed";', p)
        matcher = p.split("matcher:")[1]
        self.assertIn("(?!/*(?:[sS][eE][lL][lL][eE][rR]|[bB][aA][tT][tT][eE][rR][yY])/)(?![a-zA-Z0-9%]*%)", matcher)
        # session 5101's exception stands, and the folders are the two closed tools' own
        self.assertIn("(?!.*\\\\.[rR][sS][cC]$).*\\\\.[a-zA-Z0-9]+$", matcher)
        for f in ("erw_2026_generator_hourly.csv", "erw_2026_generator_replication.do", "erw_2026_generator_replication.py"):
            self.assertTrue(os.path.exists(os.path.join(SITE, "public", "seller", f)), f)
        self.assertTrue(os.path.exists(os.path.join(SITE, "public", "battery", "erw_2026_battery_dispatch.csv")))
        # the demos' films are served by a route, not from site/public: the gate cannot touch them
        self.assertIn('src={`/demos/media/${id}`}', src("site", "app", "demos", "Film.tsx"))

    def test_m10_a_visitor_and_a_reviewer_get_404_and_the_matcher_runs_there(self):
        out = run_js(
            'const proxy = await import("./proxy.ts");'
            "const inner = proxy.config.matcher[0].slice(2, -1).replaceAll('/', '\\\\/');"
            "const re = new RegExp(`^(?:\\\\/(_next\\\\/data\\\\/[^/]{1,}))?(?:\\\\/(${inner}))(\\\\.json|\\\\.rsc|\\\\.segments\\\\/.+\\\\.segment\\\\.rsc)?[\\\\/#\\\\?]?$`);"
            "const closed = ['/seller/erw_2026_generator_hourly.csv', '/seller/erw_2026_generator_replication.do', '/seller/erw_2026_generator_replication.py',"
            "  '/seller/prices/ercot_2025.json', '/battery/erw_2026_battery_dispatch.csv', '/battery/erw_2026_battery_replication.py',"
            "  '/Seller/erw_2026_generator_hourly.csv', '/BATTERY/erw_2026_battery_dispatch.csv', '//seller/erw_2026_generator_hourly.csv', '/%73eller/erw_2026_generator_hourly.csv'];"
            "const open = ['/fonts/Inter-Variable.ttf', '/brand/erw-favicon.svg', '/cost-of-power/battery/months.csv', '/llms.txt', '/favicon.ico', '/grid/erw_2026_grid_replication.csv'];"
            "const rel = await import('./lib/release.ts'); const kept = { ...rel.RELEASE };"   # session 30081: closed is what they are while their pages are in review
            "for (const p of ['/cost-of-power/battery', '/cost-of-power/seller', '/board']) rel.RELEASE[p] = 'review';"
            "const shut = closed.map((p) => [p, proxy.visitorGets(p), proxy.reviewerGets(p), re.test(p)]); Object.assign(rel.RELEASE, kept);"
            "console.log(JSON.stringify({"
            "  closed: shut,"
            "  open: open.map((p) => [p, proxy.visitorGets(p), re.test(p)]),"
            "  customer: proxy.visitorGets('/battery/customer'), seller: proxy.visitorGets('/cost-of-power/seller'),"
            "}));")
        for p, visitor, reviewer, runs in out["closed"]:
            self.assertEqual(visitor, "closed", p)
            self.assertFalse(reviewer, p)
            self.assertTrue(runs, f"the proxy does not run at {p}")
        for p, visitor, runs in out["open"]:
            self.assertEqual(visitor, "open", p)
            self.assertFalse(runs, f"the proxy now runs at {p}")
        # a page under /battery keeps the curtain, not a 404
        self.assertEqual(out["customer"], visitor_gets("/battery/customer"))
        self.assertEqual(out["seller"], visitor_gets("/cost-of-power/seller"))

    def test_m10_the_internal_cookie_still_opens_the_file(self):
        p = src("site", "proxy.ts")
        body = p[p.index("export async function proxy"):]
        # the internal cookie is asked before the 404 the closed file is answered
        self.assertLess(body.index("if (await cookieOpens(have, token)) return NextResponse.next();"), body.index('if (gets === "closed") {'))


class NoDash(unittest.TestCase):
    def test_no_em_or_en_dash(self):
        for parts in (("site", "components", "Reviewer.tsx"), ("site", "components", "Nav.tsx"), ("site", "components", "GateRestore.tsx"),
                      ("site", "components", "SiteLink.tsx"), ("site", "components", "Internal.tsx"), ("site", "proxy.ts"),
                      ("site", "app", "in-review", "page.tsx"), ("tests", "test_session12210_server.py")):
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


if __name__ == "__main__":
    unittest.main()
