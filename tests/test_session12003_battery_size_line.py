"""Chain 795 (29 November 2026), the battery audit of 20 November, finding 7: a line that warns above 500 MW, not a cap.

The line is drawn for ERCOT only (the one grid the audit measured), only above 500 MW, its figures on hover and equal to the
audit's; the field's bound stays 5,000 and no figure of the page reads the line."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheSizeLine(unittest.TestCase):
    def test_the_line_and_its_figures(self):
        form = src("site", "app", "cost-of-power", "battery", "BatteryForm.tsx")
        self.assertIn("export const SIZE_LINE_MW = 500;", form)
        self.assertIn('{x.grid === "ercot" && x.mw > SIZE_LINE_MW ? (', form)
        self.assertIn("MW sells more regulation than ERCOT buys<Tip", form)
        self.assertIn('min={1} max={5000}', form)                          # a line, not a cap
        line = form[form.index("data-size-line"):]
        self.assertNotIn("text-muted", line[:line.index("</p>")].split("<Tip")[0])   # no grey text
        tip = re.search(r'export const SIZE_TIP = "(.*?)";', form).group(1)
        audit = src("docs", "reviews", "battery-model-audit-2026-11-20.md")
        sec = audit[audit.index("## 7."):audit.index("## 8.")]
        for words in ("387 MW", "393 MW", "672 hours", "September 2026", "47 percent", "2.7"):
            self.assertIn(words, tip)
            self.assertIn(words, sec)
        for n in ("79 percent", "83 percent", "10.8", "27.0"):
            self.assertIn(n, tip)
            self.assertIn(n, sec)

    def test_no_figure_reads_it(self):
        for p in (("site", "lib", "batterystack.ts"), ("site", "lib", "battery", "finance.ts")):
            self.assertNotIn("SIZE_LINE", src(*p))

    def test_the_note_says_it(self):
        self.assertIn("a line that warns, not a cap; no figure moves", src("docs", "methods", "battery_earns_algorithm.md"))


if __name__ == "__main__":
    unittest.main()
