"""Session 14000 (chain 800, look B): /ask to its mockup (docs/brand/lookb-artboards.md, "## Ask").

Energy Research Warehouse (ERW). The question at the left in a fog panel of 320 px, the answer at the right; the page's
two views (Ask, Method note) at the right of the heading's row; four starters open and four in a fold, none lost; the
panel's last line says the day's count the server binds at. No network, no model, no build.

    python -m unittest tests.test_session14000_ask_look -v
"""

import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheAskPage(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "ask", "page.tsx")
        self.w = src("site", "app", "ask", "AskWarehouse.tsx")

    def test_two_columns_question_left_answer_right(self):
        self.assertIn('className="grid items-start gap-x-12 gap-y-10 lg:grid-cols-[320px_minmax(0,1fr)]"', self.w)
        self.assertIn('className="flex flex-col gap-[18px] bg-paper p-6" data-ask-panel="1"', self.w)
        self.assertLess(self.w.index('data-ask-panel="1"'), self.w.index('data-ask-results="1"'))
        # the answers stand at the right, and until the first, the page's line
        self.assertIn(") : intro ?? null}", self.w)

    def test_the_views_and_the_heading(self):
        self.assertIn('<nav aria-label="Views" className="flex flex-wrap gap-6 text-[15px]" data-ask-views="1">', self.page)
        self.assertIn('<span aria-current="page" className="border-b-2 border-accent pb-0.5 font-semibold">Ask</span>', self.page)
        self.assertIn('<Link href="/data/methods/ask_answers">Method note</Link>', self.page)
        self.assertIn('font-serif text-[38px] font-semibold', self.page)

    def test_no_starter_is_lost(self):
        self.assertIn("export const STARTERS_SHOWN = 4;", self.w)
        self.assertIn("const shownStarters = starters.slice(0, STARTERS_SHOWN), moreStarters = starters.slice(STARTERS_SHOWN);", self.w)
        self.assertIn('<Fold label="More questions" value={String(moreStarters.length)}>', self.w)
        self.assertEqual(self.w.count("{shownStarters.map(starterButton)}") + self.w.count("{moreStarters.map(starterButton)}"), 2)
        self.assertIn("Or start with one of these", self.w)

    def test_the_hover_became_the_mockups_fold_and_the_count_is_read(self):
        self.assertIn('<Fold label="What Ask can answer, and what it cannot" id="ask-how">', self.page)
        self.assertIn("const perDay = askReviewDay();", self.page)
        self.assertIn("At most 10 questions an hour, and {perDay} a day.", self.page)
        self.assertNotIn("20 a day", self.page)
        self.assertIn("Up to {perDay} questions a day. An answer can take up to two minutes.", self.w)
        # no figure typed into either line but the hour's 10, as before
        self.assertIsNone(re.search(r"Up to \d", self.w))


if __name__ == "__main__":
    unittest.main()


class TheStoredAnswer(unittest.TestCase):
    """The mockup's answer at the right: one stored ERCOT answer until the reader's first, never a model call."""

    def setUp(self):
        self.page = src("site", "app", "ask", "page.tsx")
        self.s = src("site", "app", "ask", "StoredAnswer.tsx")

    def test_stored_never_sent_and_never_a_held_table(self):
        self.assertIn('gridAskExamples("ercot", now)', self.s)
        self.assertIn("!e.held && e.sources.length > 0", self.s)
        for word in ("fetch(", "/api/ask", "anthropic"):
            self.assertNotIn(word, self.s)
        self.assertIn("Nothing here is sent or asked again.", self.s)
        self.assertIn("read {dayWords(e.asked_at_utc)}", self.s)   # each figure with its table, filter and day

    def test_on_the_general_page_only_in_the_intro(self):
        self.assertIn("{g ? null : <StoredAnswer />}", self.page)
        self.assertLess(self.page.index("intro={"), self.page.index("<StoredAnswer />"))
        self.assertLess(self.page.index("<StoredAnswer />"), self.page.index("about={"))
