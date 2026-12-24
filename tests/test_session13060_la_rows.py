"""Chain 800, sessions 13060 to 13062: the portable laptop's audit of main (5 December 2026), window 1's gate and public
file rows LA1, LA2, LA10, LA11, LA28, LA29 and LA48 (docs/state/landing_request_window1.md).

Energy Research Warehouse (ERW). Samuel's rulings: batteries are out (no battery or storage file, page, name or figure
reaches a reviewer; a grid's own totals that include batteries stay whole); held grids (PJM, MISO, NYISO, ISO-NE) show
"license needed" and no figure of their own operator; PJM stays internal. One test class a row:

  LA1   the battery, storage, week and list files of site/public/analysis-files answer 404 without the internal cookie
  LA2   NYISO's own regulation chart (gallery/watch_nyiso_reg) answers 404, and /research's gallery does not list it
  LA10  /api/play/top, /score and /finish answer 404 while the game is in review, but for the internal view
  LA11  a held grid chosen by ba, node or any spelling gridBy reads is refused to a reviewer, and the page stops it too
  LA28  the held grids' picker segments, chips and select options are left out on the server
  LA29  /grid/authority/<code> as a reviewer receives it carries no storage key, plant or project; totals stay whole
  LA48  the Network view's stories are read at /grid/story/<event> without their batteries; the files answer 404

LA3, LA53, LA54 and the held-grid half of LA29 wait for Samuel's ruling on EIA's figures for a held grid; nothing here
decides them. No network, no model, no build: the proxy's rules and the pure functions run in node where it is.

    python -m unittest tests.test_session13060_la_rows -v
"""
import glob
import json
import os
import re
import shutil
import subprocess
import unittest

from open_pages import release_line, visitor_gets  # noqa: E402  (session 30079: the one list)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
WORDS = re.compile(r"batter|storage", re.I)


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
                       cwd=SITE, capture_output=True, text=True, timeout=180, encoding="utf-8")
    if r.returncode != 0:
        raise AssertionError(r.stderr[-3000:])
    return json.loads(r.stdout)


def gets(paths):
    """visitorGets and reviewerGets of the proxy, and whether its matcher runs there."""
    return run_js(
        'const proxy = await import("./proxy.ts");'
        "const inner = proxy.config.matcher[0].slice(2, -1).replaceAll('/', '\\\\/');"
        "const re = new RegExp(`^(?:\\\\/(_next\\\\/data\\\\/[^/]{1,}))?(?:\\\\/(${inner}))(\\\\.json|\\\\.rsc|\\\\.segments\\\\/.+\\\\.segment\\\\.rsc)?[\\\\/#\\\\?]?$`);"
        f"const paths = {json.dumps(paths)};"
        "console.log(JSON.stringify(paths.map((p) => [p, proxy.visitorGets(p), proxy.reviewerGets(p), re.test(p)])));")


NEW_FILES = [("site", "lib", "playgate.ts"), ("site", "lib", "heldnodes.ts"), ("site", "lib", "withoutstorage.ts"), ("site", "lib", "stories.ts"),
             ("site", "app", "grid", "story", "[event]", "route.ts"), ("site", "app", "internal", "full", "grid", "story", "[event]", "route.ts"),
             ("site", "app", "internal", "full", "grid", "authority", "[code]", "route.ts"), ("tests", "test_session13060_la_rows.py")]


class TheFiles(unittest.TestCase):
    def test_no_dash(self):
        for parts in NEW_FILES + [("site", "proxy.ts"), ("site", "lib", "reviewer.ts"), ("site", "app", "grid", "page.tsx"),
                                  ("site", "components", "grid", "MixView.tsx"), ("site", "app", "network", "Network.tsx"),
                                  ("site", "lib", "fullpaths.ts"), ("site", "lib", "researchhide.ts"), ("site", "scripts", "check-reviewer-payload.mjs")]:
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)

    def test_the_payload_script_reads_the_typed_addresses(self):
        s = src("site", "scripts", "check-reviewer-payload.mjs")
        for a in ("/analysis-files/gallery/watch_nyiso_reg/.json", "/network/story_east_heat_2025.json", "/api/play/top?", "/grid?ba=pjm",
                  "/grid?node=NYIS", "/grid?grid=iso-ne", "/grid?grid=pjm.", "/grid/authority/erco", "/grid/story/east_heat_2025"):
            self.assertIn(a, s, a)
        for name in ("export const REFUSED = [", "export const NARROW = [", "export const OPENED = ["):
            self.assertIn(name, s)
        # it reads the query's grid words from lib/reviewer.ts itself, ba and node among them
        self.assertIn("/export const GRID_KEYS = \\[([^\\]]+)\\];/", s)


ANALYSIS_HELD = ["/analysis-files/findings/batteries_lunch_1600x900.png", "/analysis-files/findings/batteries_curtailment_1600x900.png",
                 "/analysis-files/findings/gas_sets_price_1600x900.png",
                 "/analysis-files/gallery/storage_evening_peak/window=30.json", "/analysis-files/gallery/watch_battery_discharge_us/.json",
                 "/analysis-files/gallery/watch_battery_model_ercot/.json", "/analysis-files/gallery/watch_storage_buildout/.json",
                 "/analysis-files/gallery/watch_storage_buildout_ercot/.json", "/analysis-files/gallery/watch_dam_awards/.json",
                 "/analysis-files/gallery/watch_spp_regup/.json",  # chain 800, session 13000: held by HELD_WATCH
                 "/analysis-files/2026-W45/chart_of_the_week.json", "/analysis-files/2026-W40/results.json", "/analysis-files/2026-W39/chart_email.png",
                 "/analysis-files/social/2026-W45_watch_battery_discharge_us_social_1080x1080.png",
                 "/analysis-files/social/2026-W41_watch_battery_discharge_us_caption.txt",
                 "/analysis-files/gallery/index.json", "/analysis-files/templates.json", "/analysis-files/tables.json",
                 "/ANALYSIS-FILES/2026-w45/results.json", "//analysis-files/gallery/storage_evening_peak/window=7.json"]
ANALYSIS_OPEN = ["/analysis-files/gallery/watch_wti/.json", "/analysis-files/gallery/watch_henry_hub/.json",
                 "/analysis-files/gallery/forecast_error/ba=erco_window=7.json", "/analysis-files/social/2026-W44_watch_wti_caption.txt",
                 "/analysis-files/gallery/peak_premium_block/iso=ercot_window=30.json", "/network/ba_boundaries.json", "/network/daily_index.json"]


class LA1TheAnalysisFiles(unittest.TestCase):
    def test_held_files_answer_404_and_the_matcher_runs_there(self):
        for p, visitor, reviewer, runs in gets(ANALYSIS_HELD):
            self.assertEqual(visitor, "closed", p)
            self.assertFalse(reviewer, p)
            self.assertTrue(runs, f"the proxy does not run at {p}")

    def test_the_others_stay_open(self):
        for p, visitor, _reviewer, _runs in gets(ANALYSIS_OPEN):
            self.assertEqual(visitor, "open", p)

    def test_the_internal_cookie_still_opens_them(self):
        p = src("site", "proxy.ts")
        body = p[p.index("export async function proxy"):]
        self.assertLess(body.index("if (await cookieOpens(have, token)) return NextResponse.next();"), body.index('if (gets === "closed") {'))
        self.assertIn("analysis-files", p[p.index("export const HELD_FILES"):p.index("export function closedFile")])

    def test_the_build_still_copies_every_file(self):
        # nothing is removed from docs/analysis or from the build's copy: the gate is the proxy's
        b = src("site", "scripts", "build-content.mjs")
        self.assertIn('filter: (src) => fs.statSync(src).isDirectory() || /\\.(png|json|txt)$/.test(src),', b)
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "analysis", "gallery", "watch_nyiso_reg", ".json")))


class LA2TheHeldGridsChart(unittest.TestCase):
    def test_the_file_answers_404(self):
        for p, visitor, reviewer, runs in gets(["/analysis-files/gallery/watch_nyiso_reg/.json", "/Analysis-Files/gallery/watch_nyiso_reg/.json"]):
            self.assertEqual(visitor, "closed", p)
            self.assertFalse(reviewer, p)
            self.assertTrue(runs, p)

    def test_the_gallery_a_reviewer_reads_does_not_list_it(self):
        out = run_js('const h = await import("./lib/researchhide.ts");'
                     'const t = (template, title, tables) => h.templateShown({ template, title, tables });'
                     'console.log(JSON.stringify([t("watch_nyiso_reg", "NYISO regulation, day-ahead"), t("x", "PJM West Hub"), t("watch_iso-ne_y", "z"),'
                     ' t("peak_premium_block", "Peak premium by time of day", ["iso_rtm_hub_prices", "nyiso_rtm_zone_prices"]),'
                     ' t("watch_ulsd_ny", "Diesel at New York Harbor"), t("watch_caiso_regup", "CAISO regulation up")]));')
        self.assertEqual(out, [False, False, False, True, True, True])

    def test_the_line_stays_stopped_while_its_table_is_held(self):
        w = src("warehouse", "analysis", "watch.py")
        self.assertIn('HELD_WATCH = [s for s in WATCH if s["entity"].split(":", 1)[0] in held_grids() and "price" in s["table"]]', w)
        self.assertIn("WATCH = [s for s in WATCH if s not in HELD_WATCH]", w)


class LA10TheGamesRoutes(unittest.TestCase):
    def test_each_route_asks_the_gate_first(self):
        for name, head in (("top", "export async function GET(req: Request) {\n"), ("score", "export async function POST(req: Request) {\n"),
                           ("finish", "export async function POST(req: Request) {\n")):
            r = src("site", "app", "api", "play", name, "route.ts")
            self.assertIn('import { playClosed } from "@/lib/playgate";', r)
            body = r[r.index(head) + len(head):]
            if name == "top":
                self.assertTrue(body.lstrip().startswith("// chain 800"), name)
                self.assertLess(body.index("const closed = await playClosed(req);"), body.index("fail("), name)
            else:
                # a POST asks the origin first (another site's page: 403, scripts/check-security.mjs), then the gate, then the limit
                self.assertLess(body.index("if (!sameOrigin(req))"), body.index("const closed = await playClosed(req);"), name)
                self.assertLess(body.index("const closed = await playClosed(req);"), body.index("if (!allow(clientIp(req))"), name)
            self.assertIn("if (closed) return closed;", body)

    def test_the_gate_is_the_internal_cookie_while_the_page_is_in_review(self):
        g = src("site", "lib", "playgate.ts")
        self.assertIn('export const PLAY_PAGE = "/play/battery";', g)
        self.assertIn('if (statusOf(PLAY_PAGE) === "live") return null;', g)
        self.assertIn('if (await internalOk(internalCookieOf(req.headers.get("cookie")))) return null;', g)
        self.assertIn("return new NextResponse(null, { status: 404,", g)
        self.assertIn(release_line("/play/battery") + ",", src("site", "lib", "release.ts"))


class LA11HeldGridsByAnyWord(unittest.TestCase):
    def test_a_reviewer_is_refused_every_form(self):
        refused = ["ba=pjm", "ba=miso", "ba=nyis", "ba=isne", "node=PJM", "node=MISO", "node=NYIS", "node=ISNE", "grid=iso-ne",
                   "grid=pjm.", "grid=p-j-m", "grid=ISO-NE", "grid=PJM", "grids=ercot,pjm", "view=network&node=PJM", "view=mix&ba=pjm",
                   "region=MIDA&node=PJM", "grid=%70jm"]
        allowed = ["ba=erco", "ba=us48", "node=ERCO", "grid=ercot", "grid=caiso&view=mix", "node=BPAT", "grids=ercot,caiso", ""]
        out = run_js('const r = await import("./lib/reviewer.ts");'
                     f"const a = {json.dumps(refused)}; const b = {json.dumps(allowed)};"
                     "console.log(JSON.stringify({ a: a.map((q) => [q, r.queryMay(q), r.reviewerMay(`/grid?${q}`)]), b: b.map((q) => [q, r.queryMay(q), r.reviewerMay(`/grid?${q}`)]) }));")
        for q, may, page in out["a"]:
            self.assertFalse(may, q)
            self.assertFalse(page, q)
        for q, may, page in out["b"]:
            self.assertTrue(may, q)
            self.assertTrue(page, q)

    def test_the_word_is_read_as_gridby_reads_it(self):
        r = src("site", "lib", "reviewer.ts")
        self.assertIn('export const GRID_KEYS = ["grid", "grids", "area", "iso", "ba", "node"];', r)
        self.assertIn('return HELD_GRID.test(word.toLowerCase().replace(/[^a-z0-9]/g, ""));', r)
        g = src("site", "lib", "gridtool.ts")
        self.assertIn('const w = (word ?? "").trim().toLowerCase().replace(/[^a-z0-9]/g, "");', g)

    def test_the_page_stops_a_held_grid_behind_the_proxy(self):
        p = src("site", "app", "grid", "page.tsx")
        stop = 'if (!internal && (HELD_GRID.test(grid.slug) || heldWord(one(sp.node) ?? "") || heldWord(p.node ?? ""))) return <HeldGrid slug={HELD_GRID.test(grid.slug) ? grid.slug : null} />;'   # session 30039: a page of words, no longer a bare 404
        self.assertIn(stop, p)
        # before the region's tool and before any read
        self.assertLess(p.index(stop), p.index("if (inRegion) return <RegionTool "))
        self.assertLess(p.index(stop), p.index("await load(cfg)"))
        self.assertIn('return { title: "The grid" };', p)


class LA28HeldGridsNamesOnTheServer(unittest.TestCase):
    def test_the_picker(self):
        p = src("site", "app", "grid", "page.tsx")
        self.assertIn("GRID_CHOICES.filter((g) => internal || !HELD_GRID.test(g.slug)).map((g) =>", p)

    def test_the_chips_and_the_select(self):
        m = src("site", "components", "grid", "MixView.tsx")
        controls = m[m.index("async function Controls"):m.index("async function NowView")]
        self.assertIn("const grids = (await internalRequest()) ? GRIDS : GRIDS.filter((g) => !HELD_GRID.test(g.slug));", controls)
        self.assertEqual(controls.count('<Chips label="Select grids" items={grids.map((g)'), 3)
        self.assertNotIn('items={GRIDS.map(', controls)
        self.assertIn("options={((await internalRequest()) ? BAS : BAS.filter((b) => !HELD_GRID.test(b.code))).map((b) =>", m)
        # every held grid of the two lists is one HELD_GRID names
        held = re.compile(r"^(pjm|miso|nyiso|nyis|isone|isne)$", re.I)
        slugs = re.findall(r'\{ slug: "([a-z0-9]+)", name:', src("site", "lib", "mix2.ts"))
        codes = re.findall(r'\{ code: "([a-z0-9]+)", entity:', src("site", "lib", "regions.ts"))
        self.assertEqual(sorted(s for s in slugs if held.match(s)), ["isone", "miso", "nyiso", "pjm"])
        self.assertEqual(sorted(c for c in codes if held.match(c)), ["isne", "miso", "nyis", "pjm"])


    def test_the_network_snapshot_carries_no_held_operator_label(self):
        # session 13063: found by the payload check once the picker left NYISO out: the snapshot's node.iso carried it unseen
        v = src("site", "components", "grid", "NetworkView.tsx")
        self.assertIn("const { snap, from } = heldNodesOut(pickSnapshot(await fetchHourly(HOURLY), committed), await internalRequest());", v)
        out = run_js('const h = await import("./lib/heldnodes.ts");'
                     'const read = { from: "x", snap: { hours: [], nodes: [{ id: "NYIS", iso: "NYISO", demand_mw: 1 }, { id: "ISNE", iso: "ISO-NE" }, { id: "PJM", iso: "PJM" },'
                     ' { id: "MISO", iso: "MISO" }, { id: "ERCO", iso: "ERCOT" }, { id: "BPAT", iso: null }] } };'
                     'const r = h.heldNodesOut(read, false), i = h.heldNodesOut(read, true);'
                     'console.log(JSON.stringify([r.snap.nodes.map((n) => n.iso), r.snap.nodes[0].demand_mw, i === read, read.snap.nodes[0].iso]));')
        self.assertEqual(out, [[None, None, None, None, "ERCOT", None], 1, True, "NYISO"])


def strip_all(paths):
    return run_js('import fs from "node:fs";'
                  'const w = await import("./lib/withoutstorage.ts");'
                  f"const paths = {json.dumps(paths)};"
                  "console.log(JSON.stringify(paths.map((p) => { const raw = fs.readFileSync(p); const whole = JSON.parse(raw); const t = w.withoutStorageText(new Uint8Array(raw));"
                  " return [p, t, whole.owns?.total_mw ?? null, whole.burns?.net_generation_mwh ?? null]; })));")


class LA29AuthorityWithoutStorage(unittest.TestCase):
    def test_every_file_as_a_reviewer_receives_it(self):
        files = sorted(glob.glob(os.path.join(SITE, "data", "regions", "authority", "*.json")))
        self.assertGreater(len(files), 50)
        with_words = 0
        for p, text, total, net in strip_all(files):
            with open(p, encoding="utf-8") as f:
                raw = f.read()
            with_words += bool(WORDS.search(raw))
            self.assertIsNone(WORDS.search(text), p)
            j = json.loads(text)
            # the totals stay whole (Samuel's ruling: a grid's own totals that include batteries stay)
            self.assertEqual((j.get("owns") or {}).get("total_mw"), total, p)
            self.assertEqual((j.get("burns") or {}).get("net_generation_mwh"), net, p)
        self.assertGreater(with_words, 10)

    def test_the_route_and_the_internal_form(self):
        r = src("site", "app", "grid", "authority", "[code]", "route.ts")
        self.assertIn("return new Response(withoutStorageText(new Uint8Array(body)), { headers });", r)
        self.assertIn('export const dynamic = "force-static";', r)
        full = src("site", "app", "internal", "full", "grid", "authority", "[code]", "route.ts")
        self.assertIn('export const dynamic = "force-dynamic";', full)
        self.assertLess(full.index("if (!(await internalRequest())) return new Response(null, { status: 404"), full.index("authorityBody(code)"))
        out = run_js('const f = await import("./lib/fullpaths.ts");'
                     'console.log(JSON.stringify(["/grid/authority/erco", "/grid/authority/pjm", "/grid/story/east_heat_2025", "/grid/authority/erco.json", "/grid"].map((p) => f.fullViewOf(p))));')
        self.assertEqual(out, ["/internal/full/grid/authority/erco", "/internal/full/grid/authority/pjm", "/internal/full/grid/story/east_heat_2025", None, None])
        self.assertIn('"/internal/full/grid/**/*": ["./data/regions/authority/*.json", "./public/network/story_*.json"],', src("site", "next.config.ts"))


class LA48TheStories(unittest.TestCase):
    def test_the_reviewers_form_has_no_batteries(self):
        files = sorted(glob.glob(os.path.join(SITE, "public", "network", "story_*.json")))
        self.assertEqual(len(files), 2)
        for p, text, _t, _n in strip_all(files):
            self.assertIsNone(WORDS.search(text), p)
            j = json.loads(text)
            self.assertNotIn("batteries", j)
            self.assertNotIn("batteries_reported", j["missing"])
            self.assertNotIn("eia930_all_storage", j["source"])
            # the rest of the story is as it was
            with open(p, encoding="utf-8") as f:
                whole = json.load(f)
            for k in ("links", "demand", "intensity", "hub_prices", "hours"):
                self.assertEqual(j[k], whole[k], (p, k))

    def test_the_view_reads_the_route_and_the_files_answer_404(self):
        n = src("site", "app", "network", "Network.tsx")
        self.assertIn('uri_2021: { label: "Texas during Uri", file: "/grid/story/uri_2021" },', n)
        self.assertIn('east_heat_2025: { label: "The June 2025 heat", file: "/grid/story/east_heat_2025" },', n)
        self.assertNotIn('"/network/story_', n)
        self.assertIn("s.batteries?.[id]?.[h] ?? null", n)
        self.assertIn("s.missing.batteries_reported?.length", n)
        for p, visitor, reviewer, runs in gets(["/network/story_east_heat_2025.json", "/network/story_uri_2021.json", "/Network/story_uri_2021.json"]):
            self.assertEqual(visitor, "closed", p)
            self.assertFalse(reviewer, p)
            self.assertTrue(runs, p)
        # the route is a page path under /grid: the curtain for a visitor, open to a reviewer
        for p, visitor, reviewer, _runs in gets(["/grid/story/east_heat_2025", "/grid/authority/erco"]):
            self.assertEqual(visitor, visitor_gets(p), p)
            self.assertTrue(reviewer, p)
        full = src("site", "app", "internal", "full", "grid", "story", "[event]", "route.ts")
        self.assertLess(full.index("if (!(await internalRequest())) return new Response(null, { status: 404"), full.index("storyBody(event)"))


if __name__ == "__main__":
    unittest.main()
