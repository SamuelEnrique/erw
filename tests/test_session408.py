"""Session 408: every page that shows a warehouse figure is read by check-values (chain 015, 21 October 2026).

Energy Research Warehouse (ERW). site/scripts/check-values.mjs reads a list of addresses and compares each number a
page draws through components/Num.tsx with Supabase. This test holds that list against the routes under site/app/:
a route whose page shows a warehouse figure must be in it, or in EXEMPT below with the reason it is not.

The rule, decided by code (the chain's words: "a page whose code renders a Num with a check key or reads Supabase
through lib/supabase.ts"):

- a route is a folder of site/app/ (outside _retired) that holds a page.tsx; its address is the folder's path, a
  [segment] matching any one segment of an address;
- the page's code is its page.tsx and every file of the site it imports, followed through imports ("@/..." and
  relative ones; a layout is not the page's code);
- it shows a warehouse figure when that code holds a "<Num ... check=" (followed through every file), or when it
  reaches lib/supabase.ts through app/ and lib/ files (a shared component's own read, such as the citation's dates
  or the download buttons, is the component's, not the page's figure);
- it is read when some address of the list (its path, the query set aside) matches the route.

The list is the script's own (`node scripts/check-values.mjs --list`, which stops before any request), so a page a
later session adds, in the literal list or with PAGES.push, is seen as the script reads it. Nothing here sets the
environment, reads a table or makes a request.
"""

import datetime as dt
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
APP = os.path.join(SITE, "app")
COMPONENTS = os.path.join(SITE, "components") + os.sep
SUPABASE = os.path.normpath(os.path.join(SITE, "lib", "supabase.ts"))
CODE = (".ts", ".tsx", ".js", ".mjs")
RESOLVE = ["", ".ts", ".tsx", ".js", ".mjs", "/index.ts", "/index.tsx"]
IMPORT = re.compile(r"""(?:import|export)\s[^;]*?from\s+["']([^"']+)["']|import\s*\(\s*["']([^"']+)["']\s*\)|import\s+["']([^"']+)["']""", re.S)
NUM = re.compile(r"<Num\b[^>]*\bcheck=")

# The routes that show a figure by the rule and are not read, each with its reason (session 408). A route here must
# still exist, must still show a figure by the rule, and must not be in the list: an exemption that no longer holds fails.
EXEMPT = {
    "/internal/ask": "the internal view's ledger of Ask questions (the site's own table), not a warehouse figure",
    "/internal/costs": "the internal view's model spend (the site's own ledger), not a warehouse figure",
    # chain 800, session 13012 (G1, P8): the internal view's second form of /data, /terms, the method notes and the Flex
    # Alert page, reached by the proxy's rewrite at the pages' own addresses; it answers 404 without the internal cookie
    "/internal/full/[...path]": "the internal view's form of /data, /terms, /data/methods/<note> and /grid/caiso/alerts (lib/fullpaths.ts), whose figures check-values reads at those pages' own addresses; it answers 404 without the internal cookie",
    "/internal/health": "the internal view's run health (the runs' own records), not a figure a reader reads",
    "/internal/usage": "the internal view's usage counts (the site's own ledger), not a warehouse figure",
    "/internal/waits": "the internal view's list of what waits for the owner, not a warehouse figure",
    "/internal/holds": "the internal view's list of held figures that show (docs/licenses_holds.csv, session 587): addresses, tables and verdicts, no warehouse figure; it reaches lib/supabase.ts only through lib/thesis/server.ts's internalOk",
    "/internal/siting-gaps": "the internal view's list of the All grids tab's cells not held (site/data/siting/gaps.json, session 713): words only, no figure; it reaches lib/supabase.ts only through lib/thesis/server.ts's internalOk",
    "/internal/research": "the internal view's answers to typed questions (chain 825): each card's figures are computed from the warehouse by warehouse/analysis/research, reprinted by its own Python file and checked by hand against the tables; it answers 404 without the internal cookie and no public page shows them",
    "/internal/findings": "draft finding cards waiting for review; a card's figures are read once it is published, on /research and /research/card/<id>",
    "/thesis": "internal (the Thesis Builder): the runs of its own tables, checked by scripts/check-thesis.mjs",
    "/thesis/next-generation-geothermal": "internal (chain 1002): one finished report, its text word for word from a file (site/data/thesis); its composed pages are held to that text by tests/test_c1002_geothermal.py, and it reaches lib/supabase.ts only through lib/thesis/server.ts's internalOk",
    "/thesis/on-site-power-for-ai-datacenters": "internal (chain 1002, entered by chain 1012): one draft report, its text word for word from a file (site/data/thesis); its composed pages' marks, counts and sums are held by tests/test_c1002_aipower.py, the figures were held to chain 998's store by that chain's own check, and it reaches lib/supabase.ts only through lib/thesis/server.ts's internalOk",
    "/thesis/paper/us-lng-export-terminals": "internal (chain 1002, at this address since chain 1012): the same finished report as /thesis/us-lng-export-terminals in the paper look, its text word for word from a file (site/data/thesis); its composed pages are held to that text by tests/test_c1002_thesis_look.py, and it reaches lib/supabase.ts only through lib/thesis/server.ts's internalOk",
    "/thesis/us-lng-export-terminals": "internal (chain 985): one finished report, word for word from a file (site/data/thesis); its figures are the report's own, held to it by tests/test_c985_report_view.py, and it reaches lib/supabase.ts only through lib/thesis/server.ts's internalOk",
    "/design/look/batteries": "a preview for one reader (chain 1002): it calls the page of /cost-of-power/battery itself and changes only the frame, so its figures are read there",
    "/design/look/curtailment": "a preview for one reader (chain 1002): it calls the page of /curtailment itself and changes only the frame, so its figures are read there",
    "/design/look/datacenters": "a preview for one reader (chain 1002): it calls the page of /cost-of-power itself and changes only the frame, so its figures are read there",
    "/design/look/ev": "a preview for one reader (chain 1002): it calls the page of /play/ev itself and changes only the frame, so its figures are read there",
    "/design/look/generators": "a preview for one reader (chain 1002): it calls the page of /cost-of-power/seller itself and changes only the frame, so its figures are read there",
    "/design/look/grid": "a preview for one reader (chain 1002): it calls the page of /grid itself and changes only the frame, so its figures are read there",
    "/design/look/home-battery": "a preview for one reader (chain 1002): it calls the page of /play/battery itself and changes only the frame, so its figures are read there",
    "/design/look/map": "a preview for one reader (chain 1002): it calls the page of /map itself and changes only the frame, so its figures are read there",
    "/design/look/policy": "a preview for one reader (chain 1002): it calls the page of /policy itself and changes only the frame, so its figures are read there",
    "/design/look/research": "a preview for one reader (chain 1002): it calls the page of /research itself and changes only the frame, so its figures are read there",
    "/design/look/storage": "a preview for one reader (chain 1002): it calls the page of /storage itself and changes only the frame, so its figures are read there",
    "/about": "chain 805: counts of the live catalogue itself (public tables, their rows, publishers), not a value of a table; its before and after is a file checked against iso_rtm_hub_prices when written (site/scripts/write-about-sample.py); it draws no Num",
    "/severance/finder": "internal (the refund finder): its flags are a file on the server (warehouse/derived/severance_screen.py), not a read of the live set; it reaches lib/supabase.ts only through lib/guard.ts, which counts a try of the internal token (session 9812)",
    "/severance/lease/real": "internal: the RRC lease table lives on a warehouse machine, not on the site's server; its prices go to the client lease tool, which draws no Num",
    "/learn/problems": "the index of the problem sets: it imports lib/problems.ts for the sets' titles and draws no figure",
    "/learn/problems/[slug]/[edition]": "a dated edition: its numbers are the day's, from a file (lib/problemEditions.ts), not the live table's",
    "/learn/problems/[slug]/[edition]/teacher": "a dated edition's teacher copy: the day's numbers from a file (lib/problemEditions.ts), not the live table's",
}
# Chain 1011 (session 49200, 30 December 2026): chain 985's design drafts, which came to main with wip/c1001-front so that Samuel can
# click through three designs. Each is a frame drawn for his pick, in review, named by no menu and no site map, and none becomes a
# page a visitor opens at its /design address. They share app/design/_lib/facts.ts, which reads the newest prices as the home page
# does (lib/data.ts latestPrices, a held grid left out by components/Num.tsx's heldBy); check-values reads those figures at "/" and
# "/board". Named one by one, so a design page added later is weighed on its own. (/design/front, /design/grid and /design/board draw
# from files, site/data/design1001, and show no figure by this rule; tests/test_session49201_design_pages.py holds their files.)
DESIGN_985 = ("about-a about-b aiq-a aiq-b alrt-a alrt-b ask-a ask-b askt-a askt-b award-a award-b bat-a bat-b big-a big-b bill-a bill-b "
              "board-a board-b card-a card-b cheap-a cheap-b clean-a clean-b comp-a comp-b cond-a cond-b cust-a cust-b dc-a dc-b dcg-a dcg-b "
              "demand-a demand-b demo-a demo-b ercot-a ercot-b ev-a ev-b evnt-a evnt-b evts-a evts-b fault-a fault-b firm-a firm-b fore-a fore-b "
              "gen-a gen-b gnd-a gnd-b grid-a grid-b home-a home-b home-c hub-a hub-b impact-a impact-b ind-a ind-b jam-a jam-b less-a less-b "
              "map-a map-b outq-a outq-b own-a own-b peak-a peak-b plac-a plac-b play-a play-b policy-a policy-b prices-a prices-b priv-a priv-b "
              "pset-a pset-b qmap-a qmap-b queue-a queue-b research-a research-b sales-a sales-b sever-a sever-b shut-a shut-b spare-a spare-b "
              "state-a state-b stop-a stop-b stor-a stor-b storage-a storage-b stpol-a stpol-b supply-a supply-b tabl-a tabl-b term-a term-b "
              "thesis-a thesis-b thesis-c tour-a tour-b trade-a trade-b waste-a waste-b wire-a wire-b").split()
EXEMPT.update({f"/design/{name}": "a design draft for one reader (chain 985), in review: a frame for Samuel's pick, not a page a visitor opens; "
                                  "its newest prices are read as the home page reads them (app/design/_lib/facts.ts), and those are checked at / and /board"
               for name in DESIGN_985})


def resolve(frm, spec):
    if spec.startswith("@/"):
        base = os.path.join(SITE, spec[2:])
    elif spec.startswith("."):
        base = os.path.normpath(os.path.join(os.path.dirname(frm), spec))
    else:
        return None
    for ext in RESOLVE:
        f = base + ext
        if os.path.isfile(f) and f.endswith(CODE):
            return os.path.normpath(f)
    return None


_DEPS = {}
_TEXT = {}


def text(f):
    if f not in _TEXT:
        with open(f, encoding="utf-8") as h:
            _TEXT[f] = h.read()
    return _TEXT[f]


def deps(f):
    if f not in _DEPS:
        out = set()
        for m in IMPORT.finditer(text(f)):
            r = resolve(f, m.group(1) or m.group(2) or m.group(3))
            if r:
                out.add(r)
        _DEPS[f] = out
    return _DEPS[f]


def closure(start, through_components):
    seen, todo = set(), [start]
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        seen.add(f)
        for g in deps(f):
            if through_components or not g.startswith(COMPONENTS):
                todo.append(g)
    return seen


def routes():
    """{route: (renders a Num with a check key, reads Supabase)} for every page under site/app/."""
    out = {}
    for d, _, files in os.walk(APP):
        if "page.tsx" not in files:
            continue
        rel = os.path.relpath(d, APP).replace("\\", "/")
        if rel.split("/")[0] == "_retired":
            continue
        page = os.path.normpath(os.path.join(d, "page.tsx"))
        num = any(NUM.search(text(f)) for f in closure(page, True))
        supa = SUPABASE in closure(page, False)
        out["/" if rel == "." else "/" + rel] = (num, supa)
    return out


def shows_a_figure():
    return sorted(r for r, (num, supa) in routes().items() if num or supa)


def matches(route, address):
    want = [s for s in route.split("/") if s]
    got = [s for s in address.split("?")[0].split("/") if s]
    return len(want) == len(got) and all((w.startswith("[") and w.endswith("]")) or w == g for w, g in zip(want, got))


def listed():
    exe = shutil.which("node")
    if not exe:
        raise unittest.SkipTest("node is not on this machine")
    r = subprocess.run([exe, "scripts/check-values.mjs", "--list"], cwd=SITE, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise AssertionError(r.stderr[-2000:])
    got = json.loads(r.stdout.strip().splitlines()[-1])
    return got["pages"] + got["internal"]


class TheRule(unittest.TestCase):
    def test_the_rule_sees_what_it_should(self):
        rs = routes()
        # a page that draws Num with its keys; a page whose lib reads Supabase; a page of words only
        self.assertTrue(rs["/cost-of-power/battery"][0])
        self.assertTrue(rs["/contracts"][1])
        self.assertEqual(rs["/terms"], (False, False))
        # a shared component's own read is not the page's: the faults page reaches lib/supabase.ts only through the citation
        self.assertFalse(rs["/data/faults"][1])
        # a dynamic route keeps its brackets
        self.assertIn("/prices/[entity]", rs)

    def test_the_address_match(self):
        self.assertTrue(matches("/prices/[entity]", "/prices/ercot%3AHB_HUBAVG"))
        self.assertTrue(matches("/grid", "/grid?grid=ercot&view=clean"))
        self.assertTrue(matches("/", "/"))
        self.assertFalse(matches("/", "/board"))
        self.assertFalse(matches("/cost-of-power/battery", "/cost-of-power/battery/awards"))


# Chain 910 (find C910-F10, 15 December 2026). check-values lists a dated Digest for 33 days from its day (the live set keeps its ISO
# prices 35 days; an older Digest is traced by scripts/check_digest.py against the warehouse's CSVs). The newest Digest was 2026-11-12, so
# from 00:00 UTC on 15 December the list held no /digest/<day> address and this test failed on main with no change of code. A route whose
# only addresses are dated files has nothing to be read when no file is that young: it is then not asked for, and is asked for again the
# day a Digest within the window exists. The window below is the script's own figure (site/scripts/check-values.mjs, "33 * 86_400_000").
DATED = {"/digest/[date]": (os.path.join(ROOT, "docs", "digest"), re.compile(r"^(\d{4}-\d{2}-\d{2})\.md$"), 33)}


def nothing_young(route, now=None):
    """True when the route's addresses come from dated files and none is within the script's window: nothing of it can be listed."""
    if route not in DATED:
        return False
    folder, pattern, days = DATED[route]
    now = now or dt.datetime.now(dt.timezone.utc)
    for name in os.listdir(folder):
        m = pattern.match(name)
        if m and now - dt.datetime.fromisoformat(m.group(1) + "T00:00:00+00:00") <= dt.timedelta(days=days):
            return False
    return True


class EveryRouteIsRead(unittest.TestCase):
    def test_a_route_that_shows_a_figure_is_read_or_exempt(self):
        addresses = listed()
        missing = [r for r in shows_a_figure() if r not in EXEMPT and not any(matches(r, a) for a in addresses) and not nothing_young(r)]
        self.assertEqual(missing, [], "routes that show a warehouse figure and are not in site/scripts/check-values.mjs "
                                      "(add an address of each to PAGES, or to EXEMPT here with its reason)")

    def test_a_dated_route_is_asked_for_only_while_a_file_is_young(self):
        # chain 910 (find C910-F10): the rule itself, on the files of this checkout at two times chosen from the newest Digest's own day
        folder, pattern, days = DATED["/digest/[date]"]
        newest = max(m.group(1) for m in map(pattern.match, os.listdir(folder)) if m)
        day = dt.datetime.fromisoformat(newest + "T00:00:00+00:00")
        self.assertFalse(nothing_young("/digest/[date]", now=day + dt.timedelta(days=days)))                       # the last moment it is listed
        self.assertTrue(nothing_young("/digest/[date]", now=day + dt.timedelta(days=days, seconds=1)))            # and the first it is not
        self.assertFalse(nothing_young("/grid"))                                                                    # no other route is let off
        self.assertFalse(nothing_young("/digest"))
        # the window is the script's own figure
        self.assertIn(f"<= {days} * 86_400_000", text(os.path.join(SITE, "scripts", "check-values.mjs")))

    def test_each_exemption_still_holds(self):
        addresses = listed()
        figure = set(shows_a_figure())
        for r, why in EXEMPT.items():
            self.assertIn(r, figure, f"{r} no longer shows a figure by the rule (or no longer exists): take it out of EXEMPT")
            self.assertFalse(any(matches(r, a) for a in addresses), f"{r} is read by check-values now: take it out of EXEMPT")
            self.assertGreater(len(why), 20)

    def test_the_two_pages_added_here_are_read_with_a_floor(self):
        addresses = listed()
        with open(os.path.join(SITE, "scripts", "check-values-floor.json"), encoding="utf-8") as f:
            floor = json.load(f)["floor"]
        for page in ("/contracts", "/cost-of-power/battery/awards"):
            self.assertIn(page, addresses)
            self.assertIn(page, floor)

    def test_no_address_is_read_twice(self):
        addresses = listed()
        self.assertEqual(sorted(a for a in set(addresses) if addresses.count(a) > 1), [])


class TheScript(unittest.TestCase):
    def test_the_list_mode_stops_before_any_variable_or_request(self):
        with open(os.path.join(SITE, "scripts", "check-values.mjs"), encoding="utf-8") as f:
            cv = f.read()
        stop = cv.index('if (process.argv[2] === "--list")')
        self.assertLess(stop, cv.index('const origin = new URL(env("SUPABASE_URL")).origin;'))
        self.assertGreater(stop, cv.index("const INTERNAL = ["))
        self.assertIn('PAGES.push("/contracts", "/cost-of-power/battery/awards");', cv)
        self.assertIn("has no floor in scripts/check-values-floor.json", cv)


if __name__ == "__main__":
    unittest.main()
