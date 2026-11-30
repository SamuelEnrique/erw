"""Session 11412 (changed since audit, battery finding 2): the battery's two do-files dated their expected values 19
October 2026 over the values of 26 November.

On 26 November 2026 (commit bc6412977, the battery audit's finding 11) both do-files' expected values moved to the window
November 2025 to October 2026 (80.40 per kW, coverage 2.58, NPV USD -70,423,260 for 100 MW, IRR -9.3), while the line
above them still read "the Python mirror beside it printed these lines on 19 October 2026", the day the values of the
window October 2025 to September 2026 (81.40, 2.63, -69,779,883, -8.8) were printed. The line now names the window and
the day the values were written. Words only, in a comment line of each file: no figure moves, and the line
test_session304 pins (the session 304 heading) is kept word for word.

The values themselves are right: replication/battery/replicate.py gives 22 of 22 inside the tolerance on 28 November
2026, and an independent restatement from the public file gives the same 16 headline figures
(docs/reviews/changed-since-audit-2026-11-28/battery/restate.out).
"""
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LINE = ("* the Python mirror beside it printed these lines for the window November 2025 to October 2026, as written on 26 "
        "November 2026 (session 10000; the lines of 19 October 2026 were those of the window October 2025 to September 2026):")
FILES = (("replication", "battery", "replicate.do"), ("site", "public", "battery", "erw_2026_battery_replication.do"))


def read(p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheDoFilesDateTheirValues(unittest.TestCase):
    def test_each_names_the_window_its_values_are_of(self):
        for p in FILES:
            head = read(p)[:3000]
            self.assertIn(LINE, head, "/".join(p))
            self.assertNotIn("printed these lines on 19 October 2026:", head, "/".join(p))
            self.assertIn("* Expected values (session 304, 19 October 2026): what this file displays at the page's defaults, equal to the page value by value;", head)

    def test_the_values_below_it_are_the_new_windows(self):
        for p in FILES:
            head = read(p)[:3000]
            for v in ("all streams, USD per kW: 80.40", "debt coverage, last twelve months, times: 2.58",
                      "NPV at the hurdle rate, USD for 100 MW: -70,423,260", "IRR, percent a year: -9.3"):
                self.assertIn(v, head, "/".join(p))
            self.assertNotIn(chr(0x2014), read(p))

    def test_the_comment_line_holds_no_comma_quote_that_stata_reads(self):
        for p in FILES:
            line = [ln for ln in read(p).splitlines() if ln.startswith("* the Python mirror beside it")][0]
            self.assertTrue(line.startswith("* "))
            self.assertNotIn('"', line)


if __name__ == "__main__":
    unittest.main()
