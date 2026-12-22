"""Row C990-39 (chain 970): each demo can be paused, says it is a recording, and states its finding in the film's own figures."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFindings(unittest.TestCase):
    def test_every_figure_is_in_the_record_of_the_films(self):
        record = src("docs", "reviews", "demos-2026-11-29.md")
        findings = re.findall(r'finding: "([^"]+)"', src("site", "lib", "demos.ts"))
        self.assertEqual(len(findings), 3)
        for f in findings:
            figures = re.findall(r"USD \d+\.\d\d|\d+\.\d\d percent", f)
            self.assertGreaterEqual(len(figures), 2, f)
            for x in figures:
                self.assertIn(x, record)

    def test_the_film_has_a_pause_button_and_a_label(self):
        self.assertIn('"Pause" : "Play"', src("site", "app", "demos", "Film.tsx"))
        self.assertIn("prefers-reduced-motion", src("site", "app", "demos", "Film.tsx"))
        self.assertIn("A recording of the page", src("site", "app", "demos", "DemoVideo.tsx"))


if __name__ == "__main__":
    unittest.main()
