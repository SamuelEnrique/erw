"""Session 13500 (chain 805, the long run of 5 December 2026): Samuel's yes to question 8 of the review page
(docs/reviews/scv-2026-12-04.md, hostile read P4 and P9). /privacy names Thesis Builder and the request for an analysis
under "What else the site stores", and Resend, GitHub Actions and Anthropic for Thesis under "Other parties", in the
words drafted on the review page."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def page():
    with open(os.path.join(ROOT, "site", "app", "privacy", "page.tsx"), encoding="utf-8") as f:
        text = f.read()
    text = text.replace("&apos;", "'")
    return re.sub(r"\s+", " ", text)


class PrivacyQuestion8(unittest.TestCase):
    def test_thesis_line(self):
        self.assertIn("<strong>Thesis Builder.</strong> Each thesis you start, the report written for it and the times, stored with "
                      "the run; with a review link, the link's label. The thesis is sent to a Claude model from Anthropic, on "
                      "GitHub's servers, to write the report.", page())

    def test_analysis_line(self):
        self.assertIn("<strong>Ask for an analysis.</strong> Your question and the email address you give, stored with the request "
                      "so that a person can answer you by email.", page())

    def test_other_parties(self):
        p = page()
        others = p[p.index('id="others"'):]
        self.assertIn("Sign-up emails are sent through Resend. Thesis Builder's runs are carried out by GitHub Actions, and the "
                      "thesis goes to Anthropic's Claude.", others)

    def test_both_lines_under_what_else(self):
        p = page()
        block = p[p.index('id="else"'):p.index('id="others"')]
        self.assertIn("Thesis Builder.", block)
        self.assertIn("Ask for an analysis.", block)

    def test_no_em_dash(self):
        self.assertNotIn(chr(0x2014), page())


if __name__ == "__main__":
    unittest.main()
