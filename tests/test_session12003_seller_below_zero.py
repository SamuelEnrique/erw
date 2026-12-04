"""Chain 795 (29 November 2026), the generator audit of 20 November, finding 6: the merchant plant still sells every hour, and the
page says what that is in California, in the audit's figures with their window. The sentence is for California's solar alone."""
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheSentence(unittest.TestCase):
    def test_the_figures_are_the_audits(self):
        page = src("site", "app", "cost-of-power", "seller", "page.tsx")
        i = page.index('data-sells-below-zero="caiso"')
        words = " ".join(page[i:page.index("</p>", i)].split())
        self.assertIn('{iso === "caiso" && x.asset === "solar" ? (', page[:i])
        self.assertIn("sells 32 percent of its energy below zero, and stopping would add 20.5 percent: over November 2025 to September 2026, at SP15", words)
        audit = src("docs", "reviews", "generator-model-audit-2026-11-20.md")
        sec = audit[audit.index("## 6."):audit.index("## 7.")]
        for n in ("26.82", "5.49", "611 MWh", "32.32"):
            self.assertIn(n, words)
            self.assertIn(n, sec)
        self.assertIn("32.3 percent of its energy", sec)
        self.assertIn("+20.5 percent", sec)
        self.assertAlmostEqual(100 * (26.82 + 5.49) / 26.82 - 100, 20.5, places=1)
        self.assertNotIn("text-muted", words)

    def test_the_note_says_it_and_the_rule_stays(self):
        note = src("docs", "methods", "generator_earns_algorithm.md")
        self.assertIn('<a id="below-zero"></a>**A price below zero.** Solar and wind sell every hour', note)
        self.assertIn("32.3 percent of its energy, for USD -5.49 per kW", note)


if __name__ == "__main__":
    unittest.main()
