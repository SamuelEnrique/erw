"""Chain 1010, item AIE-02 (session 49101): Ask says what its check of numbers does, and what it does not prove.

Energy Research Warehouse (ERW). /ask said "Every figure is checked against the results of the queries made for it",
and the list of pages said "every number in the answer comes from a table it read". The check is narrower and wider
than that. It looks for each number of a draft among the numbers of the queries made, of their results and of the
question itself (site/lib/chat/ask.ts: the sources begin with what was given and each call adds its result, and for
Ask ERCOT its input; warehouse/chat/ask.py adds the input of every call). And it matches digits: a figure that stands in a result passes whatever place, day or unit the sentence
gives it.

  1. the page, the hover under an answer, the list of pages and the method note say what is sent back;
  2. the page, the hover and the note say what the check does not prove;
  3. the old words are gone, also from the three documents that copy the list of pages;
  4. the code still does what the words say.

    python -m unittest tests.test_c1010_aie02 -v
"""

import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SENT_BACK = ("A draft with a number that stands neither in the queries made for it, nor in their results, nor in your "
             "question is sent back.")
DIGITS = ("The check matches digits. It does not prove that the figure belongs to the place, the day or the unit the "
          "sentence names, so read the table beside it.")
OLD_PAGE = "Every figure is checked against the results of the queries made for it."
OLD_LINE = "every number in the answer comes from a table it read"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class WhatIsSentBack(unittest.TestCase):
    def test_the_page_says_it_in_its_first_paragraph(self):
        page = src("site", "app", "ask", "page.tsx")
        intro = page[page.index('data-ask-intro="1"'):]
        intro = intro[:intro.index("</p>")]
        self.assertIn(SENT_BACK, intro)
        self.assertIn(DIGITS, intro)

    def test_the_hover_under_an_answer(self):
        w = src("site", "app", "ask", "AskWarehouse.tsx")
        tip = next(line for line in w.splitlines() if 'label="how this answer was made"' in line)
        self.assertIn(SENT_BACK, tip)
        self.assertIn(DIGITS, tip)
        self.assertIn("no figure is shown", tip)

    def test_the_list_of_pages_and_its_three_copies(self):
        line = next(x for x in src("site", "lib", "pages.ts").splitlines() if 'href: "/ask"' in x)
        self.assertIn(SENT_BACK, line)
        for doc in (("docs", "OVERVIEW.md"), ("docs", "tools.md"), ("package", "llms.txt")):
            self.assertIn(SENT_BACK.rstrip("."), src(*doc), doc[-1])

    def test_the_method_note(self):
        note = src("docs", "methods", "ask_answers.md")
        part = note[note.index("## How an answer is checked"):]
        self.assertIn(SENT_BACK, part)
        self.assertIn(DIGITS, part)
        self.assertIn("If it fails again, no figure is shown", part)


class TheOldWordsAreGone(unittest.TestCase):
    def test_no_page_says_every_figure_is_checked_against_the_results(self):
        self.assertNotIn(OLD_PAGE, src("site", "app", "ask", "page.tsx"))
        self.assertNotIn("a number that is not found there is not shown", src("site", "app", "ask", "AskWarehouse.tsx"))

    def test_no_list_says_every_number_comes_from_a_table(self):
        for doc in (("site", "lib", "pages.ts"), ("docs", "OVERVIEW.md"), ("docs", "tools.md"), ("package", "llms.txt")):
            self.assertNotIn(OLD_LINE, src(*doc), doc[-1])

    def test_the_note_no_longer_says_the_check_proves_where_a_figure_came_from(self):
        note = src("docs", "methods", "ask_answers.md")
        self.assertNotIn("The check proves that a figure came from a query result.", note)
        self.assertNotIn(chr(0x2014), note)


class TheCodeDoesWhatTheWordsSay(unittest.TestCase):
    def test_the_sources_are_the_question_the_queries_and_their_results(self):
        ask = src("site", "lib", "chat", "ask.ts")
        self.assertIn("const sources: string[] = [...given];", ask)
        self.assertIn("sources.push(...profile.sourceTexts(name, input, out));", ask)
        self.assertIn("sources.push(JSON.stringify(out), JSON.stringify(raw));", ask)
        self.assertIn("const bad = unverified(draft.answer, sources);", ask)
        self.assertIn("sources += [text, json.dumps(b.input)]", src("warehouse", "chat", "ask.py"))


if __name__ == "__main__":
    unittest.main()
