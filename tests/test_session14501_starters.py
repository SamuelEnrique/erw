"""Chain 805, session 14501 (lab-desktop window 2, 6 December 2026): the starters of /ask on the day the review
committee gets its link. Eight, the two an investor asks first leading them, none about a battery or storage, none
naming a held or paused grid, none asking for advice; each of the two new ones names a closed period and a table the
license file does not hold.

What can be read without a model, a network or a build. Each new starter was asked once (as a reviewer, on a local
build of main, 6 December 21:55 UTC) and its figure was equal to the live set; the five askings the file's own rule
names were not made, because the day's model spend was stopped (runs/c805/ask_dec6.md). The file says so itself.
"""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def starters():
    s = src("site", "lib", "chat", "starters.ts")
    return re.findall(r'\{ topic: "([^"]+)", question: "([^"]+)" \}', s)


class Starters(unittest.TestCase):
    def test_eight_and_the_two_an_investor_asks_first_lead(self):
        got = starters()
        self.assertEqual(len(got), 8)
        self.assertEqual([t for t, _ in got], ["large loads", "time to power", "prices", "demand", "curtailment", "queues", "datacenters", "across grids"])
        self.assertEqual(got[0][1], "How many megawatts of large loads, such as datacenters, had ERCOT approved to energize as of its June 2026 status report?")
        self.assertEqual(got[1][1], "By Berkeley Lab's count, how many months did the typical power project that began operating in ERCOT in 2025 take from its interconnection request to operation?")

    def test_none_about_a_battery_a_held_grid_or_advice(self):
        for _, q in starters():
            low = q.lower()
            self.assertNotRegex(low, r"batter|storage")
            self.assertNotRegex(low, r"\b(miso|pjm|nyiso|iso-ne|new york|new england)\b")
            self.assertNotRegex(low, r"\b(should|invest|buy|sell|best|worth)\b")
            self.assertTrue(q.endswith("?"))
            self.assertNotRegex(q, "[" + chr(0x2014) + chr(0x2013) + "]")

    def test_the_two_new_starters_read_tables_no_license_holds(self):
        """ercot_large_load_status (ERCOT's own report) and interconnection_durations_summary (Berkeley Lab's Queued Up)
        are public and not in the license file's held tables; the chat's briefing names both."""
        held = json.loads(src("site", "data", "license_status.json"))["tables"]
        briefing = src("package", "llms.txt")
        for table in ("ercot_large_load_status", "interconnection_durations_summary"):
            self.assertNotIn(table, held)
            self.assertIn(f"`{table}`", briefing)
            self.assertNotRegex(table, r"batter|storage|shoulder|merchant_revenue")   # lib/chat/tools.ts CLOSED_TO_REVIEWER

    def test_the_file_says_how_far_the_two_were_proven(self):
        s = src("site", "lib", "chat", "starters.ts")
        self.assertIn("asked once", s)
        self.assertIn("The five askings were not made", s)
        self.assertNotIn("was asked five times on a local build as a reviewer", s)

    def test_the_page_shows_four_and_folds_four(self):
        w = src("site", "app", "ask", "AskWarehouse.tsx")
        self.assertIn("export const STARTERS_SHOWN = 4;", w)
        self.assertIn("STARTERS.map((s) => s.question)", src("site", "app", "ask", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
