"""Chain 800, sessions 13010 to 13012 (Samuel's word of 5 December 2026, items G1 and P8): what a reviewer's browser
receives, not only what it shows.

G1: "decide reviewer status on the server so no battery or held-grid data is in the page payload a reviewer receives,
not only hidden from view, with a test that greps the payload". P8: "no repository link in a reviewer's view".

The design is written at the top of site/lib/fullpaths.ts: the reviewer's form of a cached page is the page; the
internal view's fuller form of /data, /terms, the method notes and the Flex Alert page is drawn at
/internal/full/<page>, which the proxy reaches by a rewrite for a valid internal cookie alone.

The payload test is site/scripts/check-reviewer-payload.mjs, a step of the gate (scripts/land_check.py,
check_reviewer_payload, after the build). Here:
  - the static checks: the files, the proxy's rewrite before the line the earlier tests pin, the gate's step, no dash;
  - the script's judge on six made-up payloads (no build needed): a battery word or held grid's name carried and not
    shown fails, one shown is counted, a held name beside "license needed" or inside an address passes, the
    repository's address fails;
  - the script itself against a build, when site/.next/BUILD_ID exists and is newer than every source file of the
    site (a stale build would judge old code), on a few pages of each kind; the gate runs every page. In the gate
    the suite runs before the build, so this part skips there.
"""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
SCRIPT = os.path.join(SITE, "scripts", "check-reviewer-payload.mjs")
NEW_FILES = [
    ("site", "scripts", "check-reviewer-payload.mjs"),
    ("site", "lib", "fullpaths.ts"),
    ("site", "lib", "fullview.ts"),
    ("site", "lib", "repolinks.ts"),
    ("site", "app", "internal", "full", "[...path]", "page.tsx"),
    ("tests", "test_session13010_reviewer_payload.py"),
]
# a few pages of each kind, for the run against a local build (the gate's step reads every page)
# chain 800, session 13000: the curtailment note is shut to a reviewer since L21 (NEVER, laptop LB11); a note a
# reviewer opens takes its place
SAMPLE = ["/terms", "/data", "/data/methods/hub_price_comparison", "/grid/caiso/alerts", "/grid?grid=caiso&view=mix", "/start"]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def node():
    n = shutil.which("node")
    if not n:
        raise unittest.SkipTest("node is not on the path")
    return n


class TheFiles(unittest.TestCase):
    def test_a_each_file_is_there_without_a_dash(self):
        for parts in NEW_FILES:
            text = src(*parts)
            self.assertNotIn(chr(0x2014), text, os.path.join(*parts))
            self.assertNotIn(chr(0x2013), text, os.path.join(*parts))

    def test_b_the_proxy_rewrites_an_internal_cookie_before_the_pinned_line(self):
        proxy = src("site", "proxy.ts")
        self.assertIn('import { fullViewOf } from "@/lib/fullpaths";', proxy)
        rewrite = "if (full && (await cookieOpens(have, token))) {"
        pinned = "if (await cookieOpens(have, token)) return NextResponse.next();"
        self.assertIn(rewrite, proxy)
        self.assertIn(pinned, proxy)
        self.assertLess(proxy.index(rewrite), proxy.index(pinned))
        self.assertIn("return NextResponse.rewrite(url);", proxy[proxy.index(rewrite):proxy.index(pinned)])

    def test_c_the_full_view_lists_the_four_cached_pages_and_answers_only_the_cookie(self):
        paths = src("site", "lib", "fullpaths.ts")
        self.assertIn('export const FULL_VIEW_ROOT = "/internal/full";', paths)
        for page in (r"/^\/data$/", r"/^\/terms$/", r"/^\/grid\/caiso\/alerts$/", r"/^\/data\/methods\/[A-Za-z0-9_-]+$/"):
            self.assertIn(page, paths)
        self.assertNotIn("import ", paths)   # the proxy reads it: no server module behind it
        page = src("site", "app", "internal", "full", "[...path]", "page.tsx")
        self.assertIn('export const dynamic = "force-dynamic";', page)
        body = page[page.index("export default async function FullView"):]
        self.assertLess(body.index("if (!(await internalRequest())) notFound();"), body.index("markFullView();"))
        view = src("site", "lib", "fullview.ts")
        self.assertIn('import "server-only";', view)
        self.assertIn("const box = cache(", view)

    def test_d_the_four_pages_draw_the_repository_only_in_the_full_view(self):
        for parts in (("site", "app", "terms", "page.tsx"), ("site", "app", "data", "page.tsx"),
                      ("site", "app", "data", "methods", "[slug]", "page.tsx"), ("site", "app", "grid", "caiso", "alerts", "page.tsx")):
            text = src(*parts)
            self.assertIn('from "@/lib/fullview";', text, os.path.join(*parts))
            self.assertIn("fullView()", text, os.path.join(*parts))

    def test_e_the_gate_runs_the_script_after_the_build(self):
        lc = src("scripts", "land_check.py")
        steps = re.search(r"STEPS = \[(.*?)\]", lc, re.S).group(1)
        names = re.findall(r'"([a-z_]+)"', steps)
        self.assertIn("check_reviewer_payload", names)
        self.assertLess(names.index("build"), names.index("check_reviewer_payload"))
        self.assertEqual(names[-1], "stop")
        self.assertIn('return self.node_check("check_reviewer_payload", "check-reviewer-payload.mjs")', lc)


JUDGE = r"""
import { pathToFileURL } from "node:url";
const m = await import(pathToFileURL(process.env.ERW_PAYLOAD_SCRIPT).href);   // not argv: the script runs its scan when argv[1] names it
const shown = m.shownOfHtml("<html><head><title>Grid</title></head><body><p>Prices by hour. Storage 120 MW.</p></body></html>");
const f = (o) => `0:${JSON.stringify(o)}\n`;
const cases = {
  hidden_battery: f(["$", "p", null, { children: "Battery margin of 4 hours" }]),
  shown_storage: f(["$", "p", null, { children: "Storage 120 MW." }]),
  hidden_held: f(["$", "td", null, { children: "PJM West Hub 41.20" }]),
  held_note: f(["$", "td", null, { children: "PJM: license needed" }]),
  held_address: f(["$", "a", null, { href: "/grid?grid=pjm", children: "x" }]),
  repo: f(["$", "a", null, { href: "https://github.com/SamuelEnrique/erw/blob/main/docs/x.md", children: "x" }]),
};
const out = {};
for (const [k, body] of Object.entries(cases)) {
  const v = m.judge(body, shown, false);
  out[k] = { hidden: v.hidden.map((h) => h.rule), repo: v.repo.length, seen: v.seen };
}
console.log(JSON.stringify(out));
"""


class TheJudge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run([node(), "--no-warnings", "--input-type=module", "-e", JUDGE],
                           cwd=SITE, capture_output=True, text=True, timeout=120, env=dict(os.environ, ERW_PAYLOAD_SCRIPT=SCRIPT))
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.out = json.loads(r.stdout)

    def test_a_a_battery_word_carried_and_not_shown_fails(self):
        self.assertEqual(self.out["hidden_battery"]["hidden"], ["battery"])

    def test_b_a_battery_word_the_page_shows_is_counted_not_failed(self):
        self.assertEqual(self.out["shown_storage"]["hidden"], [])
        self.assertEqual(self.out["shown_storage"]["seen"]["battery"], 1)

    def test_c_a_held_grid_carried_and_not_shown_fails(self):
        self.assertEqual(self.out["hidden_held"]["hidden"], ["held"])

    def test_d_a_held_grid_beside_license_needed_or_in_an_address_passes(self):
        self.assertEqual(self.out["held_note"]["hidden"], [])
        self.assertEqual(self.out["held_address"]["hidden"], [])

    def test_e_the_repository_address_fails(self):
        self.assertEqual(self.out["repo"]["repo"], 1)
        self.assertEqual(self.out["hidden_battery"]["repo"], 0)


def newest_source():
    newest = os.path.getmtime(os.path.join(SITE, "proxy.ts"))
    # the code alone: the build rewrites site/data/policy/paused.json, which a session then restores
    for top in ("app", "lib", "components"):
        for d, _, files in os.walk(os.path.join(SITE, top)):
            for f in files:
                newest = max(newest, os.path.getmtime(os.path.join(d, f)))
    return newest


class AgainstABuild(unittest.TestCase):
    def test_a_a_reviewer_receives_no_hidden_battery_or_held_word_and_no_repository_link(self):
        build = os.path.join(SITE, ".next", "BUILD_ID")
        if not os.path.exists(build):
            self.skipTest("no build (site/.next/BUILD_ID): the gate's check_reviewer_payload step reads every page after its build")
        if os.path.getmtime(build) < newest_source():
            self.skipTest("the build is older than the site's sources: it would judge old code")
        if not os.path.isdir(os.path.join(SITE, "node_modules", "next")):
            self.skipTest("no node_modules/next to start the build with")
        env = dict(os.environ, MSYS_NO_PATHCONV="1")
        r = subprocess.run([node(), "scripts/check-reviewer-payload.mjs", "--pages", ",".join(SAMPLE)],
                           cwd=SITE, capture_output=True, text=True, timeout=600, env=env)
        self.assertEqual(r.returncode, 0, r.stdout[-4000:] + r.stderr[-2000:])
        self.assertIn("check-reviewer-payload: passed", r.stdout)


if __name__ == "__main__":
    unittest.main()
