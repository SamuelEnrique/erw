"""Session 12213 (chain 800): the gated link's words, the open notes' prose, and the battery files of shared folders.

Energy Research Warehouse (ERW). Samuel's ruling of 4 December 2026: batteries are out of the review. No battery,
storage, seller or game name is in the HTML a reviewer receives, and no battery tool, page or finding is linked or
named to a reviewer. Three gaps, three groups of tests:

  (a) TheHeldLink: rendered markdown turns a link to a page in review into a span; until this session the span kept
      the link's words and its address (data-gate-href), so a note a reviewer may open carried a battery or seller
      page's name and address. A link to a page NEVER shuts (site/lib/reviewer.ts) is now a span with neither
      (site/lib/markdown.ts, HELD_SPAN), the same for every reader, since the note is one static page.
  (b) TheOpenNotes: the open notes that named a battery or seller page, tool or finding in their own prose name none;
      what they said is kept, unchanged, in notes NEVER shuts (automated_analysis_findings_batteries,
      price_years_battery_seller), and problem_sets is shut whole.
  (c) TheHeldFiles: the battery, storage, seller and game files of site/public/findings, site/public/board/s and
      site/public/problems answer 404 without the internal cookie (site/proxy.ts, HELD_FILES), and the matcher runs
      there; the other files of those folders stay open.

No network, no model, no build. Where node is there the proxy's rule runs (the site's loader stands in for
next/server); the markdown renderer runs only where the site's packages are installed (it imports marked).

    python -m unittest tests.test_session12213_gate_words -v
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
WORDS = re.compile(r"batter|storage|seller|game|shoulder", re.I)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def ts_regex(text, name):
    m = re.search(r"export const " + name + r" = /(.+)/([a-z]*);", text)
    return re.compile(m.group(1).replace("\\/", "/"), re.I if "i" in m.group(2) else 0)


NEVER = ts_regex(src("site", "lib", "reviewer.ts"), "NEVER")
_w = re.search(r"const NOTE_WORDS = /(.+)/([a-z]*);", src("site", "lib", "datasources.ts"))
NOTE_WORDS = re.compile(_w.group(1), re.I)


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


# addresses a reviewer may never open, as a note links them
HELD = ["/cost-of-power/battery", "/cost-of-power/seller", "/cost-of-power/battery?grid=caiso#scenarios", "/storage",
        "/shoulder", "/battery/customer", "/play/ev", "/demos/battery", "/data/methods/battery_stack",
        "/data/methods/storage_buildout", "/data/methods/generator_earns_algorithm", "/data/methods/pjm_hub_prices",
        "/data/methods/automated_analysis_findings_batteries", "/data/methods/price_years_battery_seller",
        "/data/methods/problem_sets", "/data/methods/problem_sets#set-d", "/research/2026-W45", "/grid/pjm"]
# addresses a reviewer may open (or a page in review NEVER does not shut): the span keeps its address
OPEN = ["/data/methods/cost_of_power", "/data/methods/price_years", "/data/methods/automated_analysis_findings",
        "/research/card/gas_sets_price", "/grid", "/data"]


class TheHeldLink(unittest.TestCase):
    def test_a_the_server_draws_a_held_link_without_its_address_or_words(self):
        md = src("site", "lib", "markdown.ts")
        self.assertIn('import { NEVER, plainPath } from "@/lib/reviewer";', md)
        self.assertIn("export function heldLink(href: string): boolean {\n  return NEVER.test(plainPath(href));\n}", md)
        span = re.search(r"export const HELD_SPAN = `([^`]*)`;", md).group(1)
        self.assertNotIn("data-gate-href", span)
        self.assertNotIn("href", span)
        self.assertIsNone(WORDS.search(span), span)
        self.assertIn(">a page in review</span>", span)
        self.assertIn('data-gate-held="1"', span)
        # the held test comes first: a held page is never given the span that keeps the address, gated or live
        body = md[md.index("export function gateLinks"):md.index("export const HELD_SPAN")]
        self.assertLess(body.index("heldLink(href) ? HELD_SPAN"), body.index("gated(href) ?"))

    def test_a_never_holds_every_held_address_and_none_of_the_open_ones(self):
        for p in HELD:
            plain = p.split("?")[0].split("#")[0]
            self.assertTrue(NEVER.search(plain), p)
        for p in OPEN:
            self.assertFalse(NEVER.search(p), p)

    def test_a_the_reviewers_browser_removes_a_lone_held_item_and_restores_nothing(self):
        g = src("site", "components", "GateRestore.tsx")
        self.assertIn('document.querySelectorAll<HTMLElement>("span[data-gate-held]")', g)
        held = g[g.index("span[data-gate-held]"):g.index("span[data-gate-href]")]
        self.assertIn("if (knownReviewer) {", g[:g.index("span[data-gate-held]")])
        self.assertNotIn("createElement", held)
        self.assertNotIn("href", held.replace("span[data-gate-href]", ""))

    def test_a_the_renderer_run(self):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "marked")):
            self.skipTest("the site's packages are not installed here (lib/markdown.ts imports marked)")
        links = "".join(f'<p>See <a href="{p}">the battery tool, What a generator earns, the seller tab</a>.</p>' for p in HELD + OPEN)
        out = run_js('const m = await import("./lib/markdown.ts");'
                     f"const html = m.gateLinks({json.dumps(links)});"
                     "console.log(JSON.stringify({ parts: html.split('</p>').filter(Boolean) }));")
        parts = out["parts"]
        self.assertEqual(len(parts), len(HELD) + len(OPEN))
        for p, part in zip(HELD, parts[:len(HELD)]):
            self.assertIn('data-gate-held="1"', part, p)
            self.assertNotIn("data-gate-href", part, p)
            self.assertNotIn(p.split("?")[0], part, p)
            self.assertIsNone(WORDS.search(part), (p, part))
        for p, part in zip(OPEN, parts[len(HELD):]):
            self.assertNotIn("data-gate-held", part, p)


# the open notes this session reworded (and the twelve of session 12410, held by its own test)
# chain 800, session 13000: shut to a reviewer since the laptop's audit rows LB11, LB15 and LB16 (5 December 2026,
# agreed with window 2): they still describe a battery table or switch or print a held grid's rows; NEVER now names them
FIXED = ("cost_of_power", "impossible_hours", "grid_network", "eia_regional_retail_fuel_prices",
         "eia_retail_electricity_prices", "scarcity_hours_by_grid", "eia930_daily_demand",
         "automated_analysis", "automated_analysis_findings", "price_years")

# names of a battery, storage, seller or game page, tool or finding. The battery as a technology in a publisher's data
# (EIA-930's battery series, CAISO's batteries, ERCOT's storage resources, EIA's gas storage) is data, not a name here
NAMES = ("/cost-of-power/battery", "/cost-of-power/seller", "/battery/customer", "`/shoulder`", "/play/", "`/storage`",
         "What a battery earns", "What a generator earns", "what a generator earns", "battery page", "battery pages",
         "seller page", "seller tab", "The seller's side", "Storage page", "EV game", "ev_game.md", "Games menu",
         "battery_game.md", "battery_earns_algorithm", "battery_stack.md", "battery_stack_stress_daily",
         "lib/batterystack.ts", "lib/seller2.ts", "lib/merchant.ts", "replication/battery/", "battery pack",
         "batteries_lunch", "batteries_curtailment", "siting_battery_swing", "Batteries ate their own lunch",
         "batteries cut curtailment", "battery-spike", "Per GW of batteries", "x_tool` | `battery`",
         "table and page built from it")


class TheOpenNotes(unittest.TestCase):
    def test_b_each_fixed_note_is_open_and_names_no_battery_or_seller_page(self):
        for slug in FIXED:
            self.assertFalse(NEVER.search("/data/methods/" + slug), slug)
            self.assertFalse(NOTE_WORDS.search(slug), slug)
            note = src("docs", "methods", slug + ".md")
            for words in NAMES:
                self.assertNotIn(words, note, f"{slug}.md names {words!r}")

    def test_b_no_open_note_links_a_page_by_those_words(self):
        link = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
        for f in sorted(os.listdir(os.path.join(ROOT, "docs", "methods"))):
            slug = f[:-3]
            if not f.endswith(".md") or NEVER.search("/data/methods/" + slug) or NOTE_WORDS.search(slug):
                continue
            for text, href in link.findall(src("docs", "methods", f)):
                if href.startswith("http"):
                    continue   # a publisher's own address (a gas storage report) is data
                self.assertIsNone(WORDS.search(href), f"{slug}: {href}")
                self.assertIsNone(WORDS.search(text), f"{slug}: {text}")

    def test_b_the_moved_words_are_kept_in_shut_notes(self):
        for slug in ("automated_analysis_findings_batteries", "price_years_battery_seller", "problem_sets"):
            self.assertTrue(NEVER.search("/data/methods/" + slug), slug)
        held = src("docs", "methods", "automated_analysis_findings_batteries.md")
        for h in ('## Finding 1: "Batteries ate their own lunch?" (econometric)',
                  '## Finding 7: "By how much do batteries cut curtailment" (econometric, session 174)',
                  '### Finding 8: "Batteries ate their own lunch? Five grids" (econometric, `batteries_lunch_grids`)',
                  '### Finding 10: "By how much do batteries cut curtailment, hour by hour" (econometric, `batteries_curtailment_hourly`)',
                  "| `siting_battery_swing_min_days` |", "ERCOT's battery-spike multiple: HC1 2.316 (p 0.00001)"):
            self.assertIn(h, held, h)
        py = src("docs", "methods", "price_years_battery_seller.md")
        self.assertIn("| `x_tool` | `battery` (What a battery earns, `/cost-of-power/battery`), `generator` (What a generator earns, `/cost-of-power/seller`)", py)
        self.assertIn("moved here unchanged", py)
        # the open notes keep their places: a stub where a section stood, the datacenter's rows in the price years
        aaf = src("docs", "methods", "automated_analysis_findings.md")
        for h in ("## Finding 1\n", "## Finding 7\n", "### Finding 8\n", "### Finding 10\n", "### Finding 9:"):
            self.assertIn(h, aaf, h)
        self.assertIn("| `datacenter` | ERCOT (fourteen regions", src("docs", "methods", "price_years.md"))

    def test_b_the_cross_checks_still_find_their_rows(self):
        aaf = src("docs", "methods", "automated_analysis_findings.md")
        for find in ("the median real-time price", "the 99.9th percentile", "Requests withdrawn, 2000 to 2020", "The marriage and divorce rates"):
            self.assertIn(find, aaf, find)

    def test_no_dash(self):
        for parts in [("docs", "methods", s + ".md") for s in FIXED + ("automated_analysis_findings_batteries", "price_years_battery_seller")] + [
                ("site", "lib", "markdown.ts"), ("site", "components", "GateRestore.tsx"), ("site", "proxy.ts"),
                ("site", "lib", "reviewer.ts"), ("tests", "test_session12213_gate_words.py")]:
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


def public_files(folder):
    base = os.path.join(SITE, "public", *folder.split("/"))
    for d, _dirs, files in os.walk(base):
        for f in files:
            yield "/" + os.path.relpath(os.path.join(d, f), os.path.join(SITE, "public")).replace(os.sep, "/")


def analysis_files():
    """The files scripts/build-content.mjs copies from docs/analysis to site/public/analysis-files, as addresses."""
    base = os.path.join(ROOT, "docs", "analysis")
    for d, _dirs, files in os.walk(base):
        for f in files:
            if re.search(r"\.(png|json|txt)$", f):
                yield "/analysis-files/" + os.path.relpath(os.path.join(d, f), base).replace(os.sep, "/")


# chain 800, session 13060 (rows LA1 and LA2): which of them a reviewer may not read: a battery word in the path, a week
# folder, a gallery template named for a held grid or watch_dam_awards (storage awards), the three lists, the cards' pictures
# (chain 800, session 13000: and watch_spp_regup, held by warehouse/analysis/watch.py's HELD_WATCH)
_HELD_ANALYSIS = re.compile(r"batter|storage|seller|game|shoulder|^/analysis-files/\d{4}-W\d{2}/|^/analysis-files/gallery/(watch_nyiso_reg|watch_dam_awards|watch_spp_regup)/"
                            r"|^/analysis-files/(templates|tables|gallery/index)\.json$|^/analysis-files/findings/.*_(1080x1350|1600x900)\.png$", re.I)
ANALYSIS_HELD = sorted(f for f in analysis_files() if _HELD_ANALYSIS.search(f))
ANALYSIS_OPEN = sorted(f for f in analysis_files() if not _HELD_ANALYSIS.search(f))


class TheHeldFiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = src("site", "proxy.ts")
        cls.named = [f for folder in ("findings", "board/s", "problems") for f in public_files(folder) if WORDS.search(f.rsplit("/", 1)[1])]
        cards = {}
        for f in os.listdir(os.path.join(SITE, "data", "findings")):
            if f.endswith(".json") and f != "catalogue.json":
                with open(os.path.join(SITE, "data", "findings", f), encoding="utf-8") as fh:
                    c = json.load(fh)
                if isinstance(c, dict) and c.get("downloads"):
                    cards[c.get("card_id", f[:-5])] = sorted(v for v in c["downloads"].values() if v)
        cls.battery_downloads = ["/findings/" + x for k, v in cards.items() if WORDS.search(k) for x in v]
        # session 30080: the two cards that hold the Texas commission's transmission charge are shut too, with their files
        shut = [k for k in cards if k in ("siting_gigawatt", "siting_flexible")]
        cls.battery_downloads += ["/findings/" + x for k in shut for x in cards[k]]
        cls.open_downloads = ["/findings/" + x for k, v in cards.items() if not WORDS.search(k) and k not in shut for x in v]

    def test_c_the_rule_and_the_matcher(self):
        self.assertIn("export const HELD_FILES = /", self.p)
        self.assertIn("return CLOSED_FILES.test(p) || HELD_FILES.test(p);", self.p)
        matcher = self.p.split("matcher:")[1]
        self.assertIn("(?!/*(?:[fF][iI][nN][dD][iI][nN][gG][sS]|[bB][oO][aA][rR][dD]|[pP][rR][oO][bB][lL][eE][mM][sS])/)(?!/*(?:[sS][eE][lL][lL][eE][rR]", matcher)
        # the files on disk this session found: 22 under findings, 35 under board/s, 15 under problems (4 December 2026)
        by = {k: [f for f in self.named if f.startswith(f"/{k}/")] for k in ("findings", "board", "problems")}
        self.assertGreaterEqual(len(by["findings"]), 22, by["findings"])
        self.assertGreaterEqual(len(by["board"]), 35, by["board"])
        self.assertGreaterEqual(len(by["problems"]), 15, by["problems"])
        self.assertTrue(self.battery_downloads)
        self.assertIn("/findings/erw_2026_caiso_curtailment_hourly.csv", self.battery_downloads)

    def test_c_a_visitor_and_a_reviewer_get_404_and_the_matcher_runs_there(self):
        closed = sorted(set(self.named + self.battery_downloads + [
            "/findings/erw_2026_research_replication.py", "/problems/2026-11-21/networks-and-money-e4.csv",
            "/FINDINGS/batteries_lunch.do", "//findings/batteries_lunch.py", "/%66indings/batteries_lunch.py",
            "/board/s/ercot-hb-north-da-battery.json"]
            # session 13011 (chain 800, window 2's finding FR1): every card's rendered pictures, on disk and two spellings
            + [f for f in public_files("findings") if re.search(r"_(1080x1350|1600x900)\.png$", f)]
            + ["/findings/gas_sets_price_1080x1350.png", "/findings/queue_divorce_1600x900.png",
               "/FINDINGS/negative_prices_west_1600x900.PNG", "//findings/who_rescues_whom_1080x1350.png"]
            # chain 800, session 13060 (the laptop's audit rows LA1, LA2 and LA48): the battery, storage, week, held grid's
            # and list files of site/public/analysis-files (the build's copy of docs/analysis), and the network stories
            + ANALYSIS_HELD + ["/network/story_east_heat_2025.json", "/network/story_uri_2021.json",
               "/NETWORK/story_uri_2021.json", "//network/story_east_heat_2025.json", "/%6Eetwork/story_uri_2021.json",
               "/Analysis-Files/gallery/watch_nyiso_reg/.json", "//analysis-files/2026-W45/results.json"]
            # chain 800, session 13122 (the laptop's audit rows LA71 to LA77): every file of site/public/problems and of
            # site/public/attention, on disk and in other spellings
            + list(public_files("problems")) + list(public_files("attention"))
            + ["/problems/2026-10-15/prices-and-your-bill-b2.csv", "/problems/2026-11-21/networks-and-money-e3.csv",
               "/problems/2026-11-21/know-your-grid-a3.csv", "/problems/2026-11-21/when-the-grid-broke-c3.csv",
               "/PROBLEMS/2026-11-20/know-your-grid-a5.csv", "//attention/stories/2026-10-05.json",
               "/Attention/stories/2026-11-02.json", "/attention/stories/2026-10-12.JSON"]))
        # chain 800, session 13122 (rows LA71 to LA77): /problems/2026-11-21/know-your-grid-a3.csv stood here as an open
        # file of that folder; the whole folder now answers 404 without the internal cookie (proxy.ts HELD_FILES), so the
        # open file named in its place is the brand's lockup
        # chain 800, session 13060 (the laptop's audit row LA48): /network/story_uri_2021.json stood here as an open file of
        # another folder; the Network view's stories now answer 404 without the internal cookie (they carried battery keys,
        # proxy.ts HELD_FILES), so the open file of that folder named here is the boundaries' file instead
        opened = sorted(set(self.open_downloads + [
            "/findings/queue_divorce.py", "/findings/peak_hour_moved.py", "/board/s/eia-henry-hub-spot.json",
            "/board/s/eia-nw2-epg0-swo-r48-bcf.json", "/brand/erw-lockup.svg",
            "/network/ba_boundaries.json", "/grid/erw_2026_grid_replication.csv", "/fonts/Inter-Variable.ttf"] + ANALYSIS_OPEN))
        out = run_js(
            'const proxy = await import("./proxy.ts");'
            "const inner = proxy.config.matcher[0].slice(2, -1).replaceAll('/', '\\\\/');"
            "const re = new RegExp(`^(?:\\\\/(_next\\\\/data\\\\/[^/]{1,}))?(?:\\\\/(${inner}))(\\\\.json|\\\\.rsc|\\\\.segments\\\\/.+\\\\.segment\\\\.rsc)?[\\\\/#\\\\?]?$`);"
            f"const closed = {json.dumps(closed)}; const opened = {json.dumps(opened)};"
            "const rel = await import('./lib/release.ts'); const kept = { ...rel.RELEASE };"   # session 30081: closed is what they are while their pages are in review
            "for (const p of ['/cost-of-power/battery', '/cost-of-power/seller', '/board']) rel.RELEASE[p] = 'review';"
            "const shut = closed.map((p) => [p, proxy.visitorGets(p), proxy.reviewerGets(p), re.test(p)]); Object.assign(rel.RELEASE, kept);"
            "console.log(JSON.stringify({"
            "  closed: shut,"
            "  opened: opened.map((p) => [p, proxy.visitorGets(p)]),"
            "  pages: ['/research', '/research/card/gas_sets_price', '/board', '/learn/problems/storage-and-taxes'].map((p) => [p, proxy.visitorGets(p)]),"
            "}));")
        for p, visitor, reviewer, runs in out["closed"]:
            self.assertEqual(visitor, "closed", p)
            self.assertFalse(reviewer, p)
            if not p.startswith("/%"):
                self.assertTrue(runs, f"the proxy does not run at {p}")
        for p, visitor in out["opened"]:
            self.assertEqual(visitor, "open", p)
        # pages keep the curtain, not a 404
        for p, visitor in out["pages"]:
            self.assertEqual(visitor, visitor_gets(p), p)

    def test_c_the_internal_cookie_still_opens_them(self):
        body = self.p[self.p.index("export async function proxy"):]
        self.assertLess(body.index("if (await cookieOpens(have, token)) return NextResponse.next();"), body.index('if (gets === "closed") {'))


if __name__ == "__main__":
    unittest.main()
