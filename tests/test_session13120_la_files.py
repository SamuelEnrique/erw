"""Chain 800, sessions 13120 to 13125: the portable laptop's audit of main (5 December 2026), window 1's file and route
rows LA4, LA71 to LA78, LA84, LA86 and LA87 (docs/state/landing_request_window1.md).

Energy Research Warehouse (ERW). Samuel's rulings: batteries are out (no battery or storage file, page, name or figure
reaches a reviewer); the seller's tables are held; held grids (PJM, MISO, NYISO, ISO-NE) show "license needed" and no
figure of their own operator. One test class a row or a group of rows:

  LA4        the Grid's stored Ask examples leave out a capture rate, a capture price and merchant_revenue_monthly
  LA71-LA77  every file of site/public/problems and site/public/attention answers 404 without the internal cookie
  LA78       the datacenter downloads name /data/methods/cost_of_power, not the repository or a shut note
  LA84       GET /api/entity answers 404 without the internal cookie while /map is in review
  LA86       /grid/prices-map as a reviewer receives it carries no held grid's price points or table names
  LA87       "BESS" is a battery word of lib/withoutstorage.ts

EIA's own figures for a held grid (LA3, LA77's question, LA79, LA80, LA86's names in `bas`) wait for Samuel's question 11;
nothing here decides them. No network, no model, no build.

    python -m unittest tests.test_session13120_la_files -v
"""
import json
import os
import re
import shutil
import subprocess
import unittest

from open_pages import release_line, visitor_gets  # noqa: E402  (session 30079: the one list)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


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


def public_files(folder):
    base = os.path.join(SITE, "public", folder)
    for d, _dirs, files in os.walk(base):
        for f in files:
            yield "/" + os.path.relpath(os.path.join(d, f), os.path.join(SITE, "public")).replace(os.sep, "/")


NEW_FILES = [("tests", "test_session13120_la_files.py"), ("site", "app", "internal", "full", "grid", "prices-map", "route.ts"),
             ("site", "app", "grid", "prices-map", "route.ts"), ("site", "app", "api", "entity", "route.ts"), ("site", "lib", "heldnodes.ts"),
             ("site", "lib", "playgate.ts"), ("site", "lib", "withoutstorage.ts"), ("site", "lib", "fullpaths.ts"), ("site", "proxy.ts"),
             ("site", "scripts", "build-grid-ask-examples.mjs"), ("site", "scripts", "check-reviewer-payload.mjs"),
             ("warehouse", "derived", "datacenter_hourly_export.py")]


class TheFiles(unittest.TestCase):
    def test_no_dash(self):
        for parts in NEW_FILES:
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)

    def test_the_payload_script_reads_the_new_addresses(self):
        s = src("site", "scripts", "check-reviewer-payload.mjs")
        for a in ("/problems/2026-10-15/prices-and-your-bill-b2.csv", "/problems/2026-11-21/networks-and-money-e3.csv",
                  "/problems/2026-11-21/know-your-grid-a3.csv", "/problems/2026-11-21/when-the-grid-broke-c3.csv",
                  "/attention/stories/2026-10-05.json", "/api/entity?table=energy_projects&id=", "/grid/authority/glhb",
                  "/grid/authority/walc", '"/grid/prices-map"'):
            self.assertIn(a, s, a)
        self.assertIn('export const NARROW_HELD = { "/grid/prices-map": ', s)


SELLER = re.compile(r"capture[ _](rate|price)|merchant_revenue", re.I)


class LA4TheAskExamples(unittest.TestCase):
    def test_no_stored_answer_names_the_sellers_measures(self):
        d = json.loads(src("site", "data", "grid_ask_examples.json"))
        n = 0
        for slug, g in d["grids"].items():
            for e in g["examples"]:
                n += 1
                self.assertIsNone(SELLER.search(e["question"] + " " + e["answer"]), (slug, e["id"]))
                for s in e["sources"]:
                    self.assertIsNone(SELLER.search(" ".join(s["tables"]) + " " + s["filter"]), (slug, e["id"]))
        self.assertGreater(n, 10)
        # ERCOT keeps five: the capture rate's place is taken by the grid's next answer
        self.assertEqual(len(d["grids"]["ercot"]["examples"]), 5)
        self.assertNotIn("s302:q03", [e["id"] for e in d["grids"]["ercot"]["examples"]])

    def test_the_builder_holds_the_rule_and_reads_no_network(self):
        b = src("site", "scripts", "build-grid-ask-examples.mjs")
        self.assertIn("export const SELLER_WORDS = /capture[ _](rate|price)|merchant_revenue/i;", b)
        self.assertIn("if (namesSeller(q))", b)
        self.assertLess(b.index("if (namesBatteries(q))"), b.index("if (namesSeller(q))"))
        self.assertNotRegex(b, r"\bfetch\(|https?://")

    def test_a_tool_result_alone_does_not_leave_an_answer_out(self):
        out = run_js('const B = await import("./scripts/build-grid-ask-examples.mjs");'
                     'const q = (over) => ({ question: "What was the price?", answer: "12.34", ...over });'
                     'console.log(JSON.stringify([B.namesSeller(q({})), B.namesSeller(q({ question: "wind capture rate?" })),'
                     ' B.namesSeller(q({ trace: [{ tool: "query", input: { table: "merchant_revenue_monthly" }, out: {} }] })),'
                     ' B.namesSeller(q({ trace: [{ tool: "tables", input: {}, out: { tables: ["merchant_revenue_monthly"] } }] }))]));')
        self.assertEqual(out, [False, True, True, False])


class LA71To77TheTwoFolders(unittest.TestCase):
    def test_every_file_answers_404_and_the_matcher_runs_there(self):
        files = list(public_files("problems")) + list(public_files("attention"))
        self.assertGreater(len([f for f in files if f.startswith("/problems/")]), 30)
        self.assertGreaterEqual(len([f for f in files if f.startswith("/attention/")]), 5)
        extra = ["/PROBLEMS/2026-11-21/know-your-grid-a5.csv", "//attention/stories/2026-10-05.json", "/Attention/stories/2026-11-02.JSON",
                 "/%70roblems/2026-11-21/know-your-grid-a3.csv"]
        for p, visitor, reviewer, runs in gets(files + extra):
            self.assertEqual(visitor, "closed", p)
            self.assertFalse(reviewer, p)
            if not p.startswith("/%"):
                self.assertTrue(runs, f"the proxy does not run at {p}")

    def test_the_pages_keep_the_curtain(self):
        for p, visitor, _reviewer, _runs in gets(["/attention", "/learn/problems/know-your-grid", "/learn/problems/know-your-grid/2026-11-21"]):
            self.assertEqual(visitor, visitor_gets(p), p)

    def test_no_page_a_reviewer_opens_fetches_them(self):
        hits = []
        for base in ("app", "components", "lib"):
            for d, _dirs, files in os.walk(os.path.join(SITE, base)):
                if "_retired" in d:
                    continue
                for f in files:
                    if f.endswith((".ts", ".tsx")):
                        t = open(os.path.join(d, f), encoding="utf-8").read()
                        if re.search(r"fetch\(\s*[`'\"]/(problems|attention)/", t):
                            hits.append(os.path.relpath(os.path.join(d, f), SITE).replace(os.sep, "/"))
        # the one fetch is /attention's own view, a page in review that only the internal view opens
        self.assertEqual(hits, ["app/attention/AttentionView.tsx"])

    def test_the_internal_cookie_still_opens_them(self):
        p = src("site", "proxy.ts")
        body = p[p.index("export async function proxy"):]
        self.assertLess(body.index("if (await cookieOpens(have, token)) return NextResponse.next();"), body.index('if (gets === "closed") {'))
        held = p[p.index("export const HELD_FILES"):p.index("export function closedFile")]
        self.assertIn("|problems\\/(?:.*\\/)?[^/]*\\.[a-z0-9]+|attention\\/(?:.*\\/)?[^/]*\\.[a-z0-9]+)", held)

    def test_nothing_is_removed(self):
        self.assertTrue(os.path.exists(os.path.join(SITE, "public", "problems", "2026-10-15", "prices-and-your-bill-b2.csv")))
        self.assertTrue(os.path.exists(os.path.join(SITE, "public", "attention", "stories", "2026-10-05.json")))


class LA78TheDatacenterDownloads(unittest.TestCase):
    def test_the_files_name_the_open_note(self):
        hourly = src("site", "public", "datacenter", "erw_2026_datacenter_hourly.csv").split("\n", 16)[:15]
        text = "\n".join(hourly)
        self.assertIn("(method: /data/methods/cost_of_power)", text)
        for name in ("erw_2026_datacenter_hourly.csv", "erw_2026_datacenter_replication.do", "erw_2026_datacenter_replication.py"):
            t = src("site", "public", "datacenter", name)
            head = "\n".join(t.split("\n")[:20])
            self.assertNotIn("github.com", head, name)
            self.assertNotIn("datacenter_pays_algorithm", head, name)
            self.assertIn("/data/methods/cost_of_power", head, name)

    def test_the_writers(self):
        e = src("warehouse", "derived", "datacenter_hourly_export.py")
        self.assertNotIn("https://github.com/SamuelEnrique/erw/blob/main/docs/methods/datacenter_pays_algorithm.md", e)
        self.assertIn("\"The page's arithmetic (method: /data/methods/cost_of_power): ", e)
        c = src("site", "scripts", "write-datacenter-carbon.py")
        self.assertIn("\"# The page's arithmetic (method: /data/methods/cost_of_power): ", c)
        # the note stays open to a reviewer
        out = run_js('const r = await import("./lib/reviewer.ts"); console.log(JSON.stringify([r.reviewerMay("/data/methods/cost_of_power"), r.reviewerMay("/data/methods/datacenter_pays_algorithm")]));')
        self.assertEqual(out, [True, False])


class LA84TheEntityRoute(unittest.TestCase):
    def test_the_route_asks_the_gate_after_the_shape_and_before_any_read(self):
        r = src("site", "app", "api", "entity", "route.ts")
        self.assertIn('import { MAP_PAGE, pageRouteClosed } from "@/lib/playgate";', r)
        self.assertLess(r.index("if (!TABLES.has(table) || !id || id.length > 200) {"), r.index("const closed = await pageRouteClosed(req, MAP_PAGE);"))
        self.assertLess(r.index("const closed = await pageRouteClosed(req, MAP_PAGE);"), r.index("await limited(req"))
        self.assertLess(r.index("if (closed) return closed;"), r.index("await entity(table, id)"))
        self.assertNotIn('{ headers: { "Cache-Control": "public, max-age=3600" } }', r)

    def test_the_gate(self):
        g = src("site", "lib", "playgate.ts")
        self.assertIn('export const MAP_PAGE = "/map";', g)
        body = g[g.index("export async function pageRouteClosed"):g.index("export const MAP_PAGE")]
        self.assertIn('if (statusOf(page) === "live") return null;', body)
        self.assertIn('if (await internalOk(internalCookieOf(req.headers.get("cookie")))) return null;', body)
        self.assertIn("return new NextResponse(null, { status: 404,", body)
        self.assertIn(release_line("/map") + ",", src("site", "lib", "release.ts"))


class LA86ThePriceMap(unittest.TestCase):
    def test_the_reviewers_form(self):
        out = run_js('import fs from "node:fs";'
                     'const h = await import("./lib/heldnodes.ts");'
                     'const raw = fs.readFileSync("data/regions/prices_map.json");'
                     'const whole = JSON.parse(raw); const t = h.heldPricesText(new Uint8Array(raw)); const j = JSON.parse(t);'
                     'console.log(JSON.stringify({ t, whole, j }));')
        t, whole, j = out["t"], out["whole"], out["j"]
        self.assertNotIn('"nodes"', t)
        self.assertIsNone(re.search(r"(?:^|[^a-z])(?:pjm|miso|nyiso|isone)_[a-z_]*prices", t, re.I))
        self.assertIsNone(re.search(r"batter|storage", t, re.I))
        # what the map draws is as it was: the prices, the areas' states and words, the grids' list
        for k in ("hubs", "bas", "measures", "rules", "built", "license"):
            self.assertEqual(j[k], whole[k], k)
        self.assertEqual([g["grid"] for g in j["grids"]], [g["grid"] for g in whole["grids"]])
        self.assertEqual([g.get("state") for g in j["grids"]], [g.get("state") for g in whole["grids"]])
        self.assertTrue(any("nodes" in g for g in whole["grids"]))
        self.assertEqual(sorted(set(whole["tables"]) - set(j["tables"])),
                         ["isone_dam_zone_prices", "isone_rtm_zone_prices", "isone_rtm_zone_prices_hourly", "nyiso_dam_zone_prices", "nyiso_rtm_zone_prices"])
        # every table the drawn prices came from stays named
        self.assertTrue({h["table"] for h in whole["hubs"]} <= set(j["tables"]))

    def test_the_route_and_the_internal_form(self):
        r = src("site", "app", "grid", "prices-map", "route.ts")
        self.assertIn("return new Response(heldPricesText(new Uint8Array(body)), { headers });", r)
        full = src("site", "app", "internal", "full", "grid", "prices-map", "route.ts")
        self.assertIn('export const dynamic = "force-dynamic";', full)
        self.assertLess(full.index("if (!(await internalRequest())) return new Response(null, { status: 404"), full.index("fs.readFileSync("))
        out = run_js('const f = await import("./lib/fullpaths.ts");'
                     'console.log(JSON.stringify(["/grid/prices-map", "/grid/prices-map/", "/grid/prices-map.json", "/grid/prices-mapx"].map((p) => f.fullViewOf(p))));')
        self.assertEqual(out, ["/internal/full/grid/prices-map", "/internal/full/grid/prices-map", None, None])
        self.assertIn('traced["/internal/full/grid/prices-map"] = [...(traced["/internal/full/grid/prices-map"] ?? []), "./data/regions/prices_map.json"];', src("site", "next.config.ts"))
        # the route is a page path under /grid: the curtain for a visitor, open to a reviewer
        for p, visitor, reviewer, _runs in gets(["/grid/prices-map"]):
            self.assertEqual(visitor, visitor_gets(p), p)
            self.assertTrue(reviewer, p)


class LA87Bess(unittest.TestCase):
    def test_the_word(self):
        out = run_js('const w = await import("./lib/withoutstorage.ts");'
                     'const x = { owns: { largest_plants: [{ name: "Joppa", operator: "Joppa BESS LLC" }, { name: "Roadrunner Solar and BESS" },'
                     ' { name: "Bessemer City" }, { name: "Kuna BESS, LLC" }, { name: "Coal one" }] } };'
                     'console.log(JSON.stringify(w.withoutStorage(x)));')
        self.assertEqual(out, {"owns": {"largest_plants": [{"name": "Bessemer City"}, {"name": "Coal one"}]}})

    def test_the_two_files_as_a_reviewer_receives_them(self):
        out = run_js('import fs from "node:fs";'
                     'const w = await import("./lib/withoutstorage.ts");'
                     'console.log(JSON.stringify(["glhb", "walc", "ipco", "pge", "cplw"].map((c) => w.withoutStorageText(new Uint8Array(fs.readFileSync(`data/regions/authority/${c}.json`))))));')
        for t in out:
            self.assertIsNone(re.search(r"(?:^|[^a-z])bess(?:[^a-z]|$)|batter|storage", t, re.I))


if __name__ == "__main__":
    unittest.main()
