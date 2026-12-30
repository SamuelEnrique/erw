"""Session 30063 (the launch audit's readers): no page names the master plan's numbering, a server's setting or a session's
to-do to a reader; the deals tracker draws no form while its whole table is held; the network's age is said against the clock
first."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, "site", *p), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


class SmallWords(unittest.TestCase):
    def test_the_words(self):
        self.assertNotIn(">Kind (master plan", src("app", "deals", "v2", "view.tsx"))
        self.assertNotIn('choice: "The kinds of master plan', src("app", "deals", "Decisions.tsx"))
        self.assertNotIn("waits for a license column", src("app", "deals", "Held.tsx"))
        self.assertNotIn("(INTERNAL_COSTS_TOKEN)", src("app", "contracts", "read.ts"))
        self.assertNotIn("The industries drawn first", src("app", "industry", "page.tsx"))

    def test_no_form_and_no_narrow_column_while_held(self):
        v = src("app", "deals", "v2", "view.tsx")
        held = "!read.ok && isLicenseReason(read.reason) ? "
        self.assertIn('<div className={' + held + '"" : "grid gap-8 lg:grid-cols-[290px_minmax(0,1fr)]"}>', v)
        self.assertIn("{" + held + "null : <aside>", v)

    def test_the_age_is_against_the_clock_first(self):
        n = src("components", "grid", "NetworkView.tsx")
        self.assertLess(n.index("hours before this page was drawn"), n.index("hours before EIA was last read"))


if __name__ == "__main__":
    unittest.main()
