"""Session 49600 (chain 1017, 1 January 2027): the new home page as a preview at /design/home.

The roadmap of 31 December 2026 (docs/reviews/review-2026-12-31-design-roadmap.md on wip/c1014-roadmap, section 6a): version A's first
screen with version B's cards. Samuel's rules for the page, held here from its source files and its data (the drawn page is measured in
a browser after each pass: docs/state/c1017/pass-NN/measure.json, held by the last class):

1. one fact of twelve words at most over the map of the week, a play control, five live figures that are doors; then cards, the day's
   chart and approved findings only, never the two withdrawn SPP items (159 and 114 of the year-end page);
2. 300 words on the page at most, 40 on the first screen at 1440 and 25 at 390; no confession, no board of fourteen prices, no feature
   studies, no index of every tool, no sources section: each figure carries a mark that opens a source card;
3. motion is CSS only, each piece with a reduced-motion twin;
4. the head: the mark and today's Pacific date at the left, six tabs, Ask at the right, About and Data in the foot;
6. held grids show no price; every number is the warehouse's own.
Energy Research Warehouse (ERW)."""
import glob
import json
import os
import re
import unittest

from open_pages import OPEN, status_of, visitor_gets

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
HOME = os.path.join(SITE, "app", "design", "home")
PAGE = "/design/home"
DASHES = (chr(0x2014), chr(0x2013))
WORDS_PAGE, WORDS_FIRST_1440, WORDS_FIRST_390, FACT_WORDS = 300, 40, 25, 12


def src(*parts):
    with open(os.path.join(SITE, *parts), encoding="utf-8") as f:
        return f.read()


def home(name):
    with open(os.path.join(HOME, name), encoding="utf-8") as f:
        return f.read()


FILES = sorted(f for f in os.listdir(HOME) if os.path.isfile(os.path.join(HOME, f))) + [os.path.join("[id]", "page.tsx")] if os.path.isdir(HOME) else []


class APreviewThatReplacesNothing(unittest.TestCase):
    def test_it_is_in_review_and_a_visitor_meets_the_curtain(self):
        self.assertRegex(src("lib", "release.ts"), r'\n\s*"%s":\s*"review"' % re.escape(PAGE))
        self.assertNotIn(PAGE, OPEN)
        self.assertEqual(status_of(PAGE), "review")
        self.assertEqual(visitor_gets(PAGE), "curtain")

    def test_no_menu_names_it_and_search_engines_are_asked_to_stay_away(self):
        self.assertNotIn('"/design', src("lib", "pages.ts"))
        self.assertIn("robots: { index: false, follow: false }", home("page.tsx"))

    def test_the_home_page_itself_does_not_know_of_it(self):
        self.assertNotIn("design/home", src("app", "page.tsx"))
        self.assertNotIn("design/home", src("app", "layout.tsx"))

    def test_the_value_checker_reads_its_figures(self):
        self.assertIn('PAGES.push("/design/home")', src("scripts", "check-values.mjs"))


class TheHead(unittest.TestCase):
    def setUp(self):
        self.page = home("Head.tsx")

    def test_both_pages_wear_it(self):
        for page in (home("page.tsx"), home(os.path.join("[id]", "page.tsx"))):
            self.assertIn("<Head ", page)
            self.assertIn("<Foot />", page)

    def test_six_tabs_in_the_roadmaps_order(self):
        tabs = re.search(r"const TABS[^=]*=\s*(\[\[.*?\]\]);", self.page, re.S).group(1)
        self.assertEqual(re.findall(r'\["([A-Za-z]+)",', tabs), ["Prices", "Grid", "Build", "Tools", "News", "Learn"])

    def test_the_mark_and_the_pacific_date_at_the_left_and_ask_at_the_right(self):
        head = self.page[self.page.index('className="hp-head"'):self.page.index("</header>")]
        self.assertLess(head.index("<Edition day={todayPacific()}"), head.index("<nav"))
        self.assertLess(head.index("</nav>"), head.index('href="/ask"'))
        # the mark is drawn in the dark ink on this page
        self.assertRegex(home("home.css"), r"\.hp-head \[data-mark\] rect[^{]*\{\s*fill: var\(--ink\)")

    def test_about_and_data_are_in_the_foot_and_not_in_the_head(self):
        foot = self.page[self.page.index('className="hp-foot"'):self.page.index("</footer>")]
        self.assertIn('href="/about"', foot)
        self.assertIn('href="/data"', foot)
        head = self.page[self.page.index('className="hp-head"'):self.page.index("</header>")]
        self.assertNotIn("/about", head)
        self.assertNotIn("/data", head)


class WhatThePageLeavesOut(unittest.TestCase):
    def test_none_of_the_old_sections(self):
        text = "\n".join(home(f) for f in FILES if f.endswith((".tsx", ".ts")))
        for gone in ("A confession", "Sources and methods", "Faults in our sources", "Inside the warehouse", "board14", "YearStrips", "OneDay", "Tables and fine print"):
            self.assertNotIn(gone, text, gone)

    def test_every_figure_has_its_mark(self):
        page = home("page.tsx")
        # the fact, each tile and each card: a mark after it and the source card the mark opens. In a headline and in a card's
        # sentence the mark stands inside the words and its card outside them (pass 2), so the two are written apart there
        for figure in ('id="fact"', "id={`card-${c.id}`}"):
            self.assertIn(f"<SourceMark {figure}", page)
            self.assertIn(f"<SourceCard {figure}", page)
        self.assertIn("<Source id={`tile-${t.id}`}", page)
        # the card opens with the browser's own popover and no script of the page's
        card = home("Source.tsx")
        self.assertIn('popover="auto"', card)
        self.assertNotIn('"use client"', card)

    def test_no_raw_markup_and_no_long_dash(self):
        for f in FILES:
            text = home(f)
            self.assertNotIn("dangerouslySetInnerHTML", text, f)
            for d in DASHES:
                self.assertNotIn(d, text, f)


class TheFiguresAreTheWarehousesOwn(unittest.TestCase):
    def setUp(self):
        self.page, self.facts = home("page.tsx"), home("facts.ts")

    def test_five_tiles_each_a_checked_number_and_a_door(self):
        tiles = self.page[self.page.index("async function tiles()"):self.page.index("const vars")]
        self.assertEqual(len(re.findall(r"\{ id: \"[a-z]+\", label: ", tiles)), 5)
        self.assertEqual(len(re.findall(r"<Num check=", tiles)), 5)
        self.assertEqual(len(re.findall(r'href: "/[a-z?=/-]+"', tiles)), 5)
        # a failed read is never filled in
        self.assertIn("no data", self.page)

    def test_a_card_opens_into_a_page_of_its_own_and_only_the_front_pages_cards_have_one(self):
        card = home(os.path.join("[id]", "page.tsx"))
        self.assertIn("export const dynamicParams = false;", card)
        self.assertIn("return cards.map((c) => ({ id: c.id }));", card)
        self.assertIn("robots: { index: false, follow: false }", card)
        # the same two names on the card and on its page: the plate and the sentence travel between them
        for name in ("viewTransitionName: `hp-${c.id}`", "viewTransitionName: `hp-say-${c.id}`"):
            self.assertIn(name, card)
            self.assertIn(name, self.page)
        self.assertNotIn("lib/supabase", card)

    def test_the_only_power_price_is_texass(self):
        text = "\n".join(home(f) for f in FILES)
        self.assertEqual(set(re.findall(r'"([a-z]+:[A-Z_]+)"', self.page)), {"ercot:HB_HUBAVG"})
        for held in ("nyiso:", "isone:", "miso:", "pjm:"):
            self.assertNotIn(held, text, held)

    def test_no_number_of_the_lead_is_typed(self):
        self.assertIn('from "../front/facts"', self.facts)
        self.assertNotRegex(self.facts, r"\bn:\s*\d")
        self.assertIn("if (factWords > FACT_MAX) throw", self.facts)
        self.assertIn("FACT_MAX = %d" % FACT_WORDS, self.facts)


class TheCards(unittest.TestCase):
    def setUp(self):
        self.facts = home("facts.ts")
        with open(os.path.join(SITE, "data", "findings", "daily", "findings.json"), encoding="utf-8") as f:
            self.findings = json.load(f)
        self.drawn = set(re.findall(r'"([a-z0-9]+)"', re.search(r"DRAWN[^=]*=\s*new Set\(\[(.*?)\]\)", home("pic.ts")).group(1)))
        self.sentence_max = int(re.search(r"SENTENCE_MAX = (\d+)", self.facts).group(1))
        self.cards_max = int(re.search(r"CARDS_MAX = (\d+)", self.facts).group(1))

    def test_only_approved_findings_are_read(self):
        self.assertIn('import { approvedFindings } from "@/lib/daily";', self.facts)
        self.assertNotIn("awaitingFindings", self.facts)
        self.assertNotIn("findings.json", "\n".join(l for l in self.facts.splitlines() if l.lstrip().startswith("import")))
        self.assertIn("f.approved !== true", self.facts)
        for gone in ("/internal/", "docs/findings", "catalogue.json", "yearend"):
            self.assertNotIn(gone, self.facts, gone)

    def test_the_two_withdrawn_items_can_never_be_a_card(self):
        barred = re.search(r"const BARRED_TABLE = /(.+?)/i;", self.facts).group(1)
        rule = re.compile(barred, re.I)
        self.assertTrue(rule.search("spp_curtailment_daily"))
        self.assertTrue(rule.search("iso_curtailment_monthly_spp"))
        self.assertIn("barred([c.table], c.fact)", self.facts)
        self.assertIn("barred(f.table,", self.facts)
        for f in self.findings:
            if f.get("approved") is True:
                self.assertFalse(any(rule.search(t) for t in f["table"]), f["id"])

    def picked(self):
        ok = [f for f in self.findings if f.get("approved") is True and f["chart"]["type"] in self.drawn and len(f["sentence"].split()) <= self.sentence_max]
        thread = re.compile(re.search(r"const THREAD = /(.+?)/i;", self.facts).group(1), re.I)
        newest = sorted(ok, key=lambda f: f["date"], reverse=True)
        on = [f for f in newest if thread.search("%s %s %s" % (f.get("title", ""), f.get("topic", ""), f["sentence"]))]
        return (on + [f for f in newest if f not in on])[: self.cards_max - 1]

    def test_each_card_is_one_sentence(self):
        for f in self.picked():
            body = f["sentence"].strip()
            self.assertTrue(body.endswith("."), f["id"])
            self.assertNotRegex(body[:-1], r"[a-z]\. [A-Z]", f["id"])

    def test_the_words_fit_the_page(self):
        # an upper bound from the files: the first screen at its ceiling, each card's sentence, its date and the figures beside its picture
        cards = sum(len(f["sentence"].split()) for f in self.picked())
        chart = self.sentence_max
        beside = self.cards_max * (2 + 6)
        self.assertLessEqual(WORDS_FIRST_1440 + chart + cards + beside, WORDS_PAGE)


class MotionIsCssAndHasItsTwin(unittest.TestCase):
    def setUp(self):
        self.css = home("home.css")
        at = self.css.index("@media (prefers-reduced-motion: reduce)")
        self.moving, self.still = self.css[:at], self.css[at:]

    def test_no_animation_library(self):
        with open(os.path.join(SITE, "package.json"), encoding="utf-8") as f:
            deps = json.load(f)
        for lib in ("gsap", "framer-motion", "motion", "lottie-web", "react-spring", "animejs"):
            self.assertNotIn(lib, {**deps.get("dependencies", {}), **deps.get("devDependencies", {})}, lib)
        for f in FILES:
            self.assertNotRegex(home(f), r"from \"(gsap|framer-motion|motion|lottie|react-spring)", f)
            self.assertNotIn("requestAnimationFrame", home(f), f)

    def test_every_piece_that_moves_is_named_in_the_reduced_motion_block(self):
        rules = re.findall(r"([^{}]+)\{([^{}]*)\}", self.moving)
        missing = []
        for selector, body in rules:
            if not re.search(r"(?<![-\w])(animation|transition):", body):
                continue
            last =re.findall(r"\.(h[pmc]-[a-z0-9-]+)", selector.split(",")[0])
            if last and not any("." + c in self.still for c in last):
                missing.append(selector.strip())
        self.assertEqual(missing, [])

    def test_the_four_motions_samuel_asked_for(self):
        # the map plays by itself, the lead number counts up once, a tile ticks when its figure refreshes, a card lifts and opens into its page
        self.assertIn("@keyframes hm-flow", self.css)
        self.assertIn("setInterval", home("Wires.tsx"))
        self.assertIn("@property --hp-n", self.css)
        self.assertRegex(self.css, r"\.hp-count::after \{[^}]*animation: hp-count [^;]*both")
        self.assertIn("router.refresh()", home("Tick.tsx"))
        self.assertIn("@keyframes hp-roll", self.css)
        self.assertIn(".hc-open:hover .hc-plate { transform: translate(", self.css)
        self.assertIn("@view-transition { navigation: auto; }", self.css)
        self.assertIn("@view-transition { navigation: none; }", self.still)

    def test_the_map_stands_still_until_asked_where_less_motion_is_wanted(self):
        wires = home("Wires.tsx")
        self.assertIn("prefers-reduced-motion: reduce", wires)
        self.assertIn("choice ?? !reduced", wires)
        self.assertIn(".hm-dots { animation: none;", self.still)


class TheDrawnPageAsMeasured(unittest.TestCase):
    """The newest pass's measurement of the drawn page (docs/state/c1017/tools/capture.mjs), where one has been kept."""

    def newest(self):
        files = sorted(glob.glob(os.path.join(ROOT, "docs", "state", "c1017", "pass-*", "measure.json")))
        if not files:
            self.skipTest("no pass has been measured yet")
        with open(files[-1], encoding="utf-8") as f:
            return json.load(f)

    def test_the_word_budget(self):
        # "between": the words under the page's root less its head and foot, as the roadmap counts them (section 6c)
        m = self.newest()["widths"]
        wide, phone = m["1440"], m["390"]
        for width in (wide, phone):
            self.assertTrue(width["head_found"] and width["foot_found"])
            self.assertLessEqual(width["words"]["page"]["between"], WORDS_PAGE)
            self.assertFalse(width["sideways_scroll"])
        self.assertLessEqual(wide["words"]["first_screen"]["between"], WORDS_FIRST_1440)
        self.assertLessEqual(phone["words"]["first_screen"]["between"], WORDS_FIRST_390)


if __name__ == "__main__":
    unittest.main()
