"""Session 12213 (chain 800, the payload mend): the Grid tool's battery content is not in a reviewer's HTML or payload.

Energy Research Warehouse (ERW). Samuel's word of 4 December 2026: batteries are out of the review, and no battery,
storage, seller or game name is in what a reviewer's browser receives. Session 12210 hid the Grid tool's battery
sections and prose behind ReviewerSwitch and NotForReviewer (site/components/grid/ReviewerSafe.tsx), client components
that decide at render time; but children a server component hands to a client component are serialised into the
page's payload (the self.__next_f.push chunks in the HTML) whether drawn or not, so every hidden battery word still
reached a reviewer. The mend: the server components wrap that content in InternalOnly
(site/components/grid/InternalOnly.tsx), a server component that asks the request for the internal view's cookie
(site/lib/internalview.ts, the proxy's own test) and returns its children only then. What it does not return is never
serialised. /grid is drawn for each request already (it reads its query), so reading the cookie there costs no cache.

The tests read source files; the one that runs the cookie test under node is skipped when node cannot strip TypeScript.
No network, no model, no build, no data written.

    python -m unittest tests.test_session12213_grid_payload -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
DASHES = (chr(0x2014), chr(0x2013))
BATTERY = re.compile(r"batter|storage", re.I)
CLIENT_WRAPPERS = re.compile(r"\b(NotForReviewer|ReviewerSwitch|useReviewerView)\b")
# the server files of the Grid views that draw what only the internal view is drawn
SERVER_FILES = (
    ("app", "grid", "page.tsx"),
    ("app", "grid", "RegionTool.tsx"),
    ("components", "grid", "NetworkView.tsx"),
    ("components", "grid", "RegionViews.tsx"),
    ("components", "grid", "Reliability.tsx"),
    ("components", "grid", "YourGrid.tsx"),
)
CHANGED = SERVER_FILES + (("components", "grid", "InternalOnly.tsx"), ("components", "grid", "ReviewerSafe.tsx"), ("lib", "internalview.ts"))


def site(*parts):
    with open(os.path.join(SITE, *parts), encoding="utf-8") as f:
        return f.read()


def is_client(text):
    return bool(re.match(r'\s*(//[^\n]*\n\s*)*["\']use client["\']', text))


def code_of(text):
    """The file without its comments: // lines and {/* */} blocks."""
    text = re.sub(r"\{/\*.*?\*/\}", "", text, flags=re.S)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("//"))


def otherwise_at(code, i):
    """The value of an otherwise= attribute that starts at i: a quoted string, or a {...} with its braces balanced."""
    if code[i] == '"':
        return code[i:code.index('"', i + 1) + 1]
    assert code[i] == "{", code[i:i + 40]
    depth = 0
    for j in range(i, len(code)):
        depth += {"{": 1, "}": -1}.get(code[j], 0)
        if depth == 0:
            return code[i:j + 1]
    raise AssertionError("unbalanced braces after otherwise=")


def site_sources():
    for top in ("app", "components", "lib"):
        for dirpath, _dirs, files in os.walk(os.path.join(SITE, top)):
            if "node_modules" in dirpath or "_retired" in dirpath:
                continue
            for name in files:
                if name.endswith((".ts", ".tsx")):
                    path = os.path.join(dirpath, name)
                    with open(path, encoding="utf-8") as f:
                        yield os.path.relpath(path, SITE).replace("\\", "/"), f.read()


class TheServerWrapper(unittest.TestCase):
    def test_internal_only_is_a_server_component_that_asks_the_request(self):
        s = site("components", "grid", "InternalOnly.tsx")
        self.assertFalse(is_client(s), "InternalOnly must be a server component")
        self.assertIn('import { internalRequest } from "@/lib/internalview";', s)
        self.assertIn("export async function InternalOnly({ otherwise = null, children }", s)
        self.assertIn("return <>{(await internalRequest()) ? children : otherwise}</>;", s)

    def test_the_request_is_read_with_the_proxys_own_test_and_nothing_else(self):
        s = site("lib", "internalview.ts")
        self.assertIn('import "server-only";', s)
        self.assertIn('import { cookies } from "next/headers";', s)
        self.assertIn('import { COOKIE, cookieOpens } from "@/lib/release";', s)
        self.assertIn("const have = (await cookies()).get(COOKIE)?.value;", s)
        self.assertIn("return cookieOpens(have, process.env.INTERNAL_COSTS_TOKEN);", s)
        code = code_of(s)
        # never the reviewer's cookie, never the readable view cookie, which opens nothing
        for word in ("REVIEWER_COOKIE", "reviewerOf", "VIEW", "erw_view", "erw_reviewer"):
            self.assertNotIn(word, code)
        # the cookie is the httpOnly one the proxy checks
        self.assertIn('export const COOKIE = "erw_internal";', site("lib", "release.ts"))

    def test_the_cookie_test_refuses_a_request_without_the_internal_unlock(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not on this machine")
        path = os.path.join(SITE, "lib", "release.ts").replace("\\", "/")
        script = (
            f"import('file:///{path.lstrip('/')}').then(async (m) => {{ const t = 'x'.repeat(40); const d = await m.digest(t);"
            "console.log(JSON.stringify([await m.cookieOpens(undefined, t), await m.cookieOpens('', t), await m.cookieOpens(d, undefined),"
            "await m.cookieOpens(d.slice(0, 63) + (d[63] === '0' ? '1' : '0'), t), await m.cookieOpens(d, t)])); })"
        )
        r = subprocess.run([node, "--experimental-strip-types", "--no-warnings", "-e", script], capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            self.skipTest(f"node cannot run TypeScript here: {r.stderr.strip()[:200]}")
        # no cookie, an empty cookie, no token on the server, a wrong digest: refused; the right digest: opens
        self.assertEqual(r.stdout.strip(), "[false,false,false,false,true]")


class NoServerChildrenIntoClientWrappers(unittest.TestCase):
    def test_no_server_file_of_the_grid_views_uses_reviewer_safe(self):
        for parts in SERVER_FILES:
            s = site(*parts)
            self.assertFalse(is_client(s), "/".join(parts))
            self.assertNotIn("ReviewerSafe", code_of(s), "/".join(parts))
            self.assertIsNone(CLIENT_WRAPPERS.search(code_of(s)), "/".join(parts))
            self.assertIn("InternalOnly", s, "/".join(parts))

    def test_every_user_of_reviewer_safe_is_a_client_module(self):
        files = dict(site_sources())
        users = {p for p, s in files.items() if "ReviewerSafe" in code_of(s) and not p.endswith("ReviewerSafe.tsx")}
        self.assertTrue(users)
        for p in sorted(users):
            if is_client(files[p]):
                continue
            # a file without the directive is a client module only when every file that imports it is one
            stem = os.path.splitext(os.path.basename(p))[0]
            importers = [q for q, s in files.items() if re.search(r'from "[^"]*/' + re.escape(stem) + r'"', code_of(s))]
            self.assertTrue(importers, p)
            for q in importers:
                self.assertTrue(is_client(files[q]), f"{p} uses ReviewerSafe and is imported by the server file {q}")

    def test_what_the_internal_view_alone_is_drawn_sits_inside_internal_only(self):
        y = site("components", "grid", "YourGrid.tsx")
        self.assertIn('<InternalOnly><Section title="Batteries" aside={<><Chip tier="derived" /></>}><Batteries g={g} d={d} /></Section></InternalOnly>', y)
        self.assertEqual(code_of(y).count("<Batteries "), 1)
        r = site("components", "grid", "Reliability.tsx")
        self.assertIn('<InternalOnly><th className="py-1 pr-3 text-right">Batteries at the evening peak</th></InternalOnly>', r)
        self.assertIn('<InternalOnly><td className="py-1 pr-3 text-right tabular-nums">{x.S.get(d) ?', r)
        self.assertIn('<InternalOnly><li data-decision="storage">', site("app", "grid", "RegionTool.tsx"))
        self.assertIn('<InternalOnly otherwise={label(key)}><span title={battery}', site("components", "grid", "RegionViews.tsx"))

    def test_what_a_reviewer_is_drawn_names_no_battery(self):
        seen = 0
        for parts in SERVER_FILES:
            code = code_of(site(*parts))
            # what each wrapper draws for any request but the internal view's: its `otherwise`
            for m in re.finditer(r"<InternalOnly otherwise=", code):
                shown = otherwise_at(code, m.end())
                seen += 1
                # the license lines filter the battery and storage tables out by these very words; nothing else may name one
                shown = shown.replace("!/batter|storage/.test(t)", "").replace('t !== "eia930_all_storage" && t !== "caiso_battery_storage"', "")
                self.assertIsNone(BATTERY.search(shown), ("/".join(parts), shown[:160]))
        self.assertGreaterEqual(seen, 7)


class TheNetworksProps(unittest.TestCase):
    def test_the_battery_series_are_handed_to_the_client_only_for_the_internal_view(self):
        n = site("components", "grid", "NetworkView.tsx")
        self.assertIn("const internal = await internalRequest();", n)
        self.assertIn("const extras = internal ? read : { ...read, batteries: {}, batterySource: {} };", n)
        # the line that draws the network keeps its props (tests of sessions 93, 299 and 8602 pin it): extras is the stripped copy
        self.assertIn("<Network snap={snap} supply={supply} live={extras} v3={{ index, complete }} page={{ keep, node, shape }} />", n)
        self.assertEqual(code_of(n).count("<Network "), 1)
        self.assertNotIn("={read}", n)   # the whole read is handed to nothing but the copy
        # the server figures under it are server components and keep reading the whole extras
        self.assertFalse(is_client(site("components", "grid", "NetworkFigures.tsx")))


class TheCacheIsKept(unittest.TestCase):
    def test_only_the_grid_tools_tree_reads_the_request(self):
        files = dict(site_sources())
        # components/research/InternalOnly.tsx is Research's own client wrapper, another file of the same name
        readers = {p for p, s in files.items() if re.search(r'from "(@/components/grid/|\./)InternalOnly"|from "@/lib/internalview"', code_of(s))
                   and not p.startswith("components/research/") and not p.startswith("app/research/")}
        allowed = {"/".join(p) for p in SERVER_FILES} | {"components/grid/InternalOnly.tsx"}
        # chain 800, session 13012 (G1, P8): the internal view's form of four cached pages, drawn for each request under
        # /internal (force-dynamic, reached by the proxy's rewrite for the internal cookie alone): the pages it draws stay cached
        readers_full = {"app/internal/full/[...path]/page.tsx"}
        self.assertIn("export const dynamic = \"force-dynamic\";", files["app/internal/full/[...path]/page.tsx"])
        allowed = allowed | readers_full
        # chain 800, session 13060 (the laptop's audit rows LA28, LA29 and LA48): the Mix view's controls leave the held
        # grids' chips and options out for any request but the internal view's (MixView is reached from /grid alone, drawn
        # for each request already); and the internal view's forms of two files the Grid tool fetches, route handlers
        # under /internal drawn for each request (force-dynamic), whose reviewer's forms stay made once at build
        readers_13060 = {"components/grid/MixView.tsx", "app/internal/full/grid/authority/[code]/route.ts", "app/internal/full/grid/story/[event]/route.ts"}
        for f in readers_13060 - {"components/grid/MixView.tsx"}:
            self.assertIn("export const dynamic = \"force-dynamic\";", files[f])
        allowed = allowed | readers_13060
        # chain 800, session 13090 (the laptop's audit rows LA15 to LA17): the Mix tab's latest hour and yesterday's block
        # fold the storage group into Other for any request but the internal view's; both are drawn by /grid alone
        # (NowView by the grid's page, Conditions by the page and NowView), which is drawn for each request already
        allowed = allowed | {"components/grid/NowView.tsx", "components/grid/Conditions.tsx"}
        # chain 800, session 13131 (the laptop's audit row LA83, a check of LA28's mend): the Gravity tab's table of the seven
        # grids names a held grid without a link to its page for any request but the internal view's; ExchangeView is drawn
        # by the grid's page alone, which is drawn for each request already
        allowed = allowed | {"components/grid/ExchangeView.tsx"}
        # chain 800, session 13000 (the laptop's audit row LA86, written in session 13120): the internal view's form of the
        # price map the Grid tool fetches, a route handler under /internal drawn for each request, as the two above
        readers_13120 = {"app/internal/full/grid/prices-map/route.ts"}
        for f in readers_13120:
            self.assertIn("export const dynamic = \"force-dynamic\";", files[f])
        allowed = allowed | readers_13120
        # chain 800, session 14100 (the reviewer link audit's F1 to F3): Datacenters draws its three CSV links for the
        # internal view alone (their routes answer 404 to anyone else while the page is in review); the page is drawn
        # for each request already (force-dynamic), so nothing cached is lost
        readers_14100 = {"app/cost-of-power/page.tsx"}
        for f in readers_14100:
            self.assertIn("export const dynamic = \"force-dynamic\";", files[f])
        allowed = allowed | readers_14100
        # chain 800, session 14100 (helper, wip/c800-s141-gen; Samuel's part F): What a generator earns draws its section on
        # negative prices and the credit election for the internal view alone (GeneratorElection.tsx); the page is drawn
        # for each request already (force-dynamic), so nothing cached is lost
        readers_14101 = {"app/cost-of-power/seller/page.tsx"}
        for f in readers_14101:
            self.assertIn("export const dynamic = \"force-dynamic\";", files[f])
        allowed = allowed | readers_14101
        # chain 820, session 15003 (part B): the internal index and the Decisions page, two pages under /internal that
        # answer the internal view alone (a 404 to anyone else) and are drawn for each request (force-dynamic)
        readers_15003 = {"app/internal/pages/page.tsx", "app/internal/decisions/page.tsx"}
        for f in readers_15003:
            self.assertIn("export const dynamic = \"force-dynamic\";", files[f])
        allowed = allowed | readers_15003
        # chain 820, session 15004 (part C): Curtailment draws Texas by zone and hour for the internal view alone; the page
        # read its search parameters already, so it was drawn for each request before (force-dynamic says so)
        readers_15004 = {"app/curtailment/page.tsx"}
        for f in readers_15004:
            self.assertIn("export const dynamic = \"force-dynamic\";", files[f])
        allowed = allowed | readers_15004
        self.assertEqual({q for q, s in files.items() if re.search(r'from "[^"]*/ExchangeView"', code_of(s))}, {"app/grid/page.tsx"})
        self.assertTrue(readers)
        self.assertLessEqual(readers, allowed, readers - allowed)
        # and the components that read it are reached from /grid alone, which is drawn for each request already
        for stem in ("NetworkView", "RegionViews", "Reliability", "YourGrid", "NowView", "RegionTool"):
            importers = {q for q, s in files.items() if re.search(r'from "[^"]*/' + stem + r'"', code_of(s))}
            # chain 800 (the Grid's look B, session 13041): RegionSelect, drawn by the grid's page and RegionTool alone, draws RegionViews' absent line
            self.assertLessEqual(importers, allowed | {"components/grid/NowView.tsx", "components/grid/RegionSelect.tsx"}, (stem, importers))

    def test_the_grid_page_is_drawn_for_each_request_by_its_query(self):
        p = site("app", "grid", "page.tsx")
        self.assertIn("const sp = await searchParams;", p)
        self.assertNotIn("force-static", p)
        self.assertNotIn("generateStaticParams", p)
        # the data reads keep their own cache, whatever the page reads
        self.assertIn("next: { revalidate, tags: [table] }", site("lib", "supabase.ts"))


class NoDashes(unittest.TestCase):
    def test_none_in_what_the_session_wrote(self):
        for parts in CHANGED:
            s = site(*parts)
            for d in DASHES:
                self.assertNotIn(d, s, "/".join(parts))
        with open(__file__, encoding="utf-8") as f:
            s = f.read()
        for d in DASHES:
            self.assertNotIn(d, s)


if __name__ == "__main__":
    unittest.main()
