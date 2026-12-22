"""Session 30058 (the rest of row C990-38): the resources map's layer notes and the sources of /terms lose the session and
ruling that made them, and the map links to its method note instead of printing it, session log and all, under the map."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class WordsLeft(unittest.TestCase):
    def test_the_map_links_to_its_note(self):
        v = src("site", "app", "resources", "view.tsx")
        self.assertIn("{publicText(l.notes_for_method)}", v)
        self.assertIn('href="/data/methods/resources"', v)
        self.assertNotIn("dangerouslySetInnerHTML", v)
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "methods", "resources.md")))

    def test_the_terms_page_reads_each_report_through_the_rule(self):
        t = src("site", "app", "terms", "page.tsx")
        self.assertEqual(t.count("publicText(s.report)"), 2)
        self.assertNotIn(">{s.report}<", t)


if __name__ == "__main__":
    unittest.main()
