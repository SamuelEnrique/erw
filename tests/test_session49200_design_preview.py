"""Session 49200 (chain 1011, 30 December 2026): the three designs of chain 1001 as pages to click through on the live site.

Samuel's word of 30 December 2026: he cannot review a design from stills and wants to click through the real pages. So /design/front,
/design/grid and /design/board are on main in review: the internal view opens them, no visitor does, no menu or site map names them, and
each asks search engines to stay away. They replace nothing. Two changes he asked for are held here too: the banner's left shows the ERW's
mark as the site's menu draws it, with today's date in Pacific time beside it, and the head has a tenth link, Games.
Energy Research Warehouse (ERW)."""
import os
import re
import unittest

from open_pages import OPEN, status_of, visitor_gets

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
PAGES = ["/design/front", "/design/grid", "/design/board"]
DASHES = (chr(0x2014), chr(0x2013))


def src(*parts):
    with open(os.path.join(SITE, *parts), encoding="utf-8") as f:
        return f.read()


class InReview(unittest.TestCase):
    def test_each_page_has_its_line_and_it_says_review(self):
        release = src("lib", "release.ts")
        for p in PAGES:
            self.assertRegex(release, r'\n\s*"%s":\s*"review"' % re.escape(p), p)
            self.assertNotIn(p, OPEN)
        # "/design" is no page: the checks open every address the list names, so it has no line and is in review as any address without one
        self.assertNotRegex(release, r'\n\s*"/design":')
        self.assertFalse(os.path.exists(os.path.join(SITE, "app", "design", "page.tsx")))

    def test_a_visitor_meets_the_curtain_at_each_and_at_any_address_under_design(self):
        for p in [*PAGES, "/design", "/design/home-a", "/design/front/anything"]:
            self.assertEqual(status_of(p), "review", p)
            self.assertEqual(visitor_gets(p), "curtain", p)

    def test_no_menu_names_a_design_address(self):
        # the menu and the site map are drawn from lib/pages.ts and the open lines of lib/release.ts alone
        self.assertNotIn('"/design', src("lib", "pages.ts"))
        self.assertNotIn("/design", src("lib", "reviewer.ts"))
        self.assertIn("openPages()", src("app", "sitemap.ts"))

    def test_each_page_asks_search_engines_to_stay_away(self):
        for p in PAGES:
            page = src("app", *p.strip("/").split("/"), "page.tsx")
            self.assertIn("robots: { index: false, follow: false }", page, p)


class TheBanner(unittest.TestCase):
    def setUp(self):
        self.front = src("app", "design", "front", "page.tsx")
        self.sheet = src("app", "design", "grid", "Sheet.tsx")
        self.edition = src("app", "design", "front", "Edition.tsx")

    def test_the_strip_no_longer_reads_stanford(self):
        for name, text in (("front", self.front), ("sheet", self.sheet)):
            strip = text[text.index("f-edition"):text.index("f-edition") + 400]
            self.assertNotIn("Stanford", strip, name)
            self.assertIn("<Edition day=", strip, name)

    def test_the_grid_and_the_board_stand_in_the_sheet(self):
        for p in ("grid", "board"):
            self.assertIn("<Sheet ", src("app", "design", p, "page.tsx"), p)

    def test_the_mark_is_the_menus_own(self):
        # one drawing of the mark: the component the site's header uses, bars in cardinal and the word in ink
        self.assertIn('import { Wordmark } from "@/components/Wordmark";', self.edition)
        self.assertIn('import { Wordmark } from "@/components/Wordmark";', src("app", "layout.tsx"))
        mark = src("components", "Wordmark.tsx")
        self.assertIn('fill="#2E2D29"', mark)
        self.assertIn('fill="#8C1515"', mark)

    def test_the_date_is_todays_in_pacific_time_worked_out_in_the_browser(self):
        self.assertTrue(self.edition.startswith('"use client";'))
        self.assertIn('timeZone: "America/Los_Angeles"', self.edition)
        self.assertIn("new Date()", self.edition)
        self.assertIn("useSyncExternalStore(everyMinute, pacific, () => day)", self.edition)
        # no day is written into the pages' strip: each hands the server's Pacific day of that moment
        self.assertIn("const today = todayPacific()", self.front)
        self.assertIn("const t = todayPacific();", self.sheet)
        self.assertIsNone(re.search(r"<Edition day=[\"']", self.front + self.sheet))

    def test_no_dash(self):
        for text in (self.edition, self.sheet):
            for d in DASHES:
                self.assertNotIn(d, text)


class TenLinks(unittest.TestCase):
    def sections(self, text):
        line = re.search(r"const SECTIONS: \[string, string\]\[\] = (\[\[.*\]\]);", text).group(1)
        return re.findall(r'\["([^"]+)", "([^"]+)"\]', line)

    def test_both_heads_have_the_same_ten_and_games_is_one(self):
        front = self.sections(src("app", "design", "front", "page.tsx"))
        sheet = self.sections(src("app", "design", "grid", "Sheet.tsx"))
        self.assertEqual(front, sheet)
        self.assertEqual(len(front), 10)
        self.assertEqual([n for n, _ in front], ["Prices", "The grid", "Datacenters", "Storage", "Policy", "Research", "Forecast", "Games", "Data", "About"])

    def test_games_leads_where_the_menus_games_leads(self):
        pages = src("lib", "pages.ts")
        games = pages[pages.index('label: "Games"'):]
        first = re.search(r'\{ href: "([^"]+)"', games).group(1)
        self.assertEqual(dict(self.sections(src("app", "design", "grid", "Sheet.tsx")))["Games"], first)
        self.assertEqual(first, "/play/battery")


class ThePreviewsOpenEachOther(unittest.TestCase):
    """A click-through: the front page's own doors to the grid and the price board open their previews, as the sheet's head does."""

    def test_the_front_page_and_the_sheet_hold_the_same_two(self):
        want = 'const PREVIEW: Record<string, string> = { "/board": "/design/board", "/grid": "/design/grid" };'
        front = src("app", "design", "front", "page.tsx")
        self.assertIn(want, front)
        self.assertIn(want, src("app", "design", "grid", "Sheet.tsx"))
        self.assertIn("<a href={PREVIEW[h] ?? TO[h] ?? h}>", front)
        self.assertIn('<Link href={PREVIEW["/grid"]} prefetch={false}>Continued: The grid</Link>', front)
        self.assertIn('<a href={PREVIEW["/board"]}>Every price</a>', front)

    def test_the_index_still_names_the_tools_at_their_real_addresses(self):
        front = src("app", "design", "front", "page.tsx")
        self.assertIn('["/grid", "The grid",', front)
        self.assertIn('["/board", "The price board",', front)


class AnOldWeekIsNeverCalledTheLast(unittest.TestCase):
    def test_the_grid_page_says_last_only_by_the_calendar(self):
        page = src("app", "design", "grid", "page.tsx")
        self.assertIn("const today = todayPacific(), back = daysFrom(week.to, today), isLast = back <= 7 && back > new Date(`${today}T12:00:00Z`).getUTCDay(), "
                      'wk = isLast ? "this week" : "that week", Wk = isLast ? "This week" : "That week";', page)
        self.assertIn("{isLast ? <>The last whole week, {span(week.from, week.to)}</> : <>The week of {span(week.from, week.to)}</>}", page)
        self.assertEqual(page.count("The last whole week"), 1)

    def test_the_front_page_says_last_week_only_by_the_same_rule(self):
        front = src("app", "design", "front", "page.tsx")
        self.assertIn("const isLast = daysFrom(week.to, today) <= 7 && daysFrom(week.to, today) > new Date(`${today}T12:00:00Z`).getUTCDay();", front)
        self.assertIn('{isLast ? "last week" : `in the week to ${day(week.to)}`}', front)
        self.assertEqual(front.count('"last week"'), 1)

    def test_no_sentence_says_this_week_whatever_the_weeks_age(self):
        # every "this week" a reader can meet on the two pages stands beside its other reading, chosen by the calendar; the one
        # sentence built in facts.ts, away from the day, names no week of the calendar at all
        for rel in (("app", "design", "front", "page.tsx"), ("app", "design", "grid", "page.tsx")):
            text = src(*rel)
            for m in re.finditer(r"[Tt]his week", text):
                near = text[max(0, m.start() - 12):m.end() + 16]
                self.assertRegex(near, r'isLast \? "[Tt]his week" : "[Tt]hat week"', "%s: %s" % (rel[-1], near))
        self.assertNotRegex(src("app", "design", "grid", "facts.ts").split("// the same seven days of every year")[0].replace("this week's figure", ""), r"`[^`]*this week[^`]*`")
        self.assertIn("made the most of the week\\u2019s power", src("app", "design", "grid", "facts.ts"))

    def test_the_rule_itself(self):
        # week.to is a Saturday: it is the last whole week from the next day to the Saturday after, and not a day longer
        import datetime
        to = datetime.date(2026, 12, 26)
        def is_last(today):
            back = (today - to).days
            return back <= 7 and back > (today.weekday() + 1) % 7   # JavaScript's getUTCDay: Sunday is 0
        self.assertTrue(all(is_last(to + datetime.timedelta(days=d)) for d in range(1, 8)))
        self.assertFalse(is_last(to))
        self.assertFalse(is_last(to + datetime.timedelta(days=8)))
        self.assertFalse(is_last(to + datetime.timedelta(days=11)))


if __name__ == "__main__":
    unittest.main()
