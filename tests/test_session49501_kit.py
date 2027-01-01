"""Sessions 49501 to 49505 (chain 1016, 1 January 2027): the shared kit, its page, and the front page without its sources block.

Samuel's review of 30 December 2026: sources and methods do not sit on a page (a reader reaches a source by clicking its citation), and
the pages have no motion. This test holds the citation card (site/lib/citation.ts, site/components/kit/Cited.tsx), the five motion pieces
(Motion.tsx, kit.css) with their reduced-motion twins, /design/kit, and the words that left /design/front for docs/methods/front_page.md.
Energy Research Warehouse (ERW)."""
import json
import os
import re
import shutil
import subprocess
import sys
import unittest

from open_pages import status_of, visitor_gets

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
KIT = ["site/components/kit/Cited.tsx", "site/components/kit/Motion.tsx", "site/components/kit/kit.css", "site/lib/citation.ts",
       "site/app/design/kit/page.tsx", "site/app/design/kit/Again.tsx", "site/app/design/front/cites.ts", "docs/methods/front_page.md",
       "site/scripts/word-budget.mjs", "site/scripts/check-words.mjs"]


def src(path):
    with open(os.path.join(ROOT, *path.split("/")), encoding="utf-8") as f:
        return f.read()


def node(code):
    r = subprocess.run([NODE, "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code], cwd=SITE, capture_output=True,
                       text=True, encoding="utf-8", timeout=120)
    return r


class TheCard(unittest.TestCase):
    def test_the_card_is_the_browsers_own_popover_with_a_name_and_a_way_out(self):
        t = src("site/components/kit/Cited.tsx")
        for part in ('popover="auto"', "popoverTarget={id}", 'role="dialog"', "aria-label={`Source: ${c.what}`}", 'popoverTargetAction="hide"', "k.focus("):
            self.assertIn(part, t)
        # the source, the table, when it was read, and the ways to the method, the file and the license
        for part in ("{t.source}", "{t.name}", "{c.readWords}", "/data/methods/${c.method}", "/api/download?table=${t.name}", 'href="/data/licenses"'):
            self.assertIn(part, t)

    def test_a_held_grids_notice_is_on_the_page_and_not_in_the_card(self):
        t = src("site/components/kit/Cited.tsx")
        notice, card = t.index("<Held grids={c.held} />"), t.index('<span popover="auto"')
        self.assertLess(notice, card)
        self.assertNotIn("Held", t[card:])

    def test_no_browser_side_file_takes_the_citation_records(self):
        for p in ("site/components/kit/Cited.tsx", "site/app/design/front/Lead.tsx", "site/app/design/kit/Again.tsx"):
            for line in src(p).splitlines():
                if "@/lib/citation" in line or "/cites" in line:
                    self.assertIn("import type", line, p)

    @unittest.skipUnless(NODE, "node is not here")
    def test_what_a_card_says_is_read_from_the_records(self):
        r = node("""import { citation, sourceOf } from "@/lib/citation";
          const day = new Date("2027-01-01T12:00:00Z"), at = "2026-12-30T12:03:14Z";
          const c = citation({ what: "power", read: at, method: "front_page", tables: [["iso_hub_prices_history", ["caiso", "spp"]], "eia930_all_demand"], csv: ["eia930_all_demand"], asked: ["nyiso", "isone", "pjm", "ercot"] }, day);
          const bad = [() => sourceOf("no_such_table"), () => citation({ what: "x", read: "yesterday", method: "m", tables: [] }), () => citation({ what: "x", read: at, method: "m", tables: [], csv: ["eia930_all_demand"] })]
            .map((f) => { try { f(); return "said nothing"; } catch (e) { return "threw"; } });
          console.log(JSON.stringify({ c, bad }));""")
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        hub, load = got["c"]["tables"]
        self.assertEqual(got["c"]["held"], ["NYISO", "ISO-NE", "PJM"])
        self.assertEqual(got["c"]["readWords"], "30 December 2026, 12:03 UTC")
        self.assertIn("(CAISO)", hub["source"])
        self.assertIn("(SPP)", hub["source"])
        self.assertNotRegex(hub["source"], r"PAUSED|MISO|NYISO")
        self.assertRegex(hub["license"], r"^public for CAISO and SPP; license needed for ")
        self.assertEqual([hub["csv"], load["csv"], load["license"]], ["held", "yes", "public"])
        self.assertEqual(got["bad"], ["threw"] * 3)

    def test_a_file_is_offered_only_for_a_table_of_the_live_set(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "supabase"))
        try:
            import load
        finally:
            sys.path.pop(0)
        offered = set()
        for p in ("site/app/design/front/cites.ts", "site/app/design/kit/page.tsx"):
            for names in re.findall(r"csv: \[([^\]]*)\]", src(p)):
                offered |= set(re.findall(r'"([^"]+)"', names))
        self.assertTrue(offered)
        for t in sorted(offered):
            self.assertIsNotNone(load.live_rule(t), t)
            self.assertNotIn(t, load.LIVE.get("catalogue_hold") or [], t)
            self.assertNotIn(t, load.LIVE.get("review_hold") or [], t)


class TheMotion(unittest.TestCase):
    def test_every_movement_stands_inside_no_preference(self):
        css = re.sub(r"/\*.*?\*/", "", src("site/components/kit/kit.css"), flags=re.S)
        start = css.index("@media screen and (prefers-reduced-motion: no-preference)")
        depth, end = 0, start
        for end in range(css.index("{", start), len(css)):
            depth += {"{": 1, "}": -1}.get(css[end], 0)
            if depth == 0:
                break
        still = css[:start] + css[end + 1:]
        self.assertNotRegex(still, r"(?<![\w-])(animation|animation-trigger|transition|timeline-trigger)\s*:")
        self.assertIn("@media (prefers-reduced-motion: reduce) { @view-transition { navigation: none; } }", still)
        # each rule that moves leaves out an element under data-still, which shows the twin to anyone
        for rule in re.findall(r"([^{}]+)\{[^{}]*(?:animation|transition|transform|timeline-trigger)[^{}]*\}", css[start:end]):
            self.assertIn(":not([data-still])", rule)

    def test_no_library_and_no_script_of_its_own(self):
        t = src("site/components/kit/Motion.tsx")
        self.assertNotIn('"use client"', t)
        self.assertEqual(set(re.findall(r'from "([^"]+)"', t)), {"react"})
        deps = json.loads(src("site/package.json"))
        self.assertFalse([d for d in {**deps["dependencies"], **deps["devDependencies"]} if re.search(r"gsap|motion|anime|lottie|spring", d)])

    def test_the_card_and_the_page_it_opens_carry_one_name(self):
        name = re.search(r'viewTransitionName: "([^"]+)"', src("site/app/design/front/page.tsx")).group(1)
        self.assertIn('name="%s"' % name, src("site/app/design/kit/page.tsx"))


class ThePages(unittest.TestCase):
    def test_the_kits_page_is_in_review_unindexed_and_in_no_menu(self):
        self.assertRegex(src("site/lib/release.ts"), r'\n\s*"/design/kit":\s*"review"')
        self.assertEqual([status_of("/design/kit"), visitor_gets("/design/kit")], ["review", "curtain"])
        self.assertIn("robots: { index: false, follow: false }", src("site/app/design/kit/page.tsx"))
        for p in ("site/lib/pages.ts", "site/lib/reviewer.ts", "site/components/Nav.tsx"):
            self.assertNotIn("/design/kit", src(p))

    def test_the_kits_page_types_no_figure(self):
        page = src("site/app/design/kit/page.tsx")
        body = re.sub(r'className="[^"]*"|//[^\n]*', "", page[page.index("export default"):])
        self.assertEqual([x for x in re.findall(r"(?<![\w.])\d+(?:\.\d+)?", body) if x not in ("0", "1", "100")], [])
        for piece in ("Cited", "CountUp", "DrawnLine", "DrawnBars", "LiftCard", "Enter"):
            self.assertIn("<" + piece, page)

    def test_the_front_page_has_no_sources_block_and_every_card_leads_to_a_section(self):
        page = src("site/app/design/front/page.tsx")
        for gone in ("Sources and methods", "f-tables", "#note-", "<Note", 'id="note-'):
            for p in ("page.tsx", "Lead.tsx", "Features.tsx"):
                self.assertNotIn(gone, src("site/app/design/front/" + p))
        for card in ("importsCite", "flowsCite", "boardCite", "yearCite", "mixCite", "toolsCite(filesBuilt)"):
            self.assertIn("<Cited c={%s} />" % card, page)
        self.assertIn("we do not hold a license or permission to publish one", page)   # the notice stays on the page
        heads = {re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^## (.+)$", src("docs/methods/front_page.md"), flags=re.M)}
        parts = set(re.findall(r'part: "([^"]+)"', src("site/app/design/front/cites.ts") + src("site/app/design/kit/page.tsx")))
        self.assertEqual(len(parts), 6)
        self.assertLessEqual(parts, heads)

    def test_every_table_of_a_card_is_in_the_methods_note(self):
        note = src("docs/methods/front_page.md")
        for t in re.findall(r'"((?:eia|iso|ercot|ba|carb|frb)[a-z0-9]*_[a-z0-9_]+)"', src("site/app/design/front/cites.ts")):
            self.assertIn("`%s`" % t, note)

    def test_no_long_dash(self):
        for p in KIT:
            for d in (0x2014, 0x2013):
                self.assertNotIn(chr(d), src(p), p)


if __name__ == "__main__":
    unittest.main()
