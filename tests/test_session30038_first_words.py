"""Session 30038 (chain 970, rows C990-11, 20 and 22): what a visitor meets first on /policy, /states and /ai-energy."""
import glob
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "warehouse", "derived"), os.path.join(ROOT, "warehouse")]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class ThePolicyPage(unittest.TestCase):
    def test_a_held_list_is_not_what_the_menu_opens(self):
        self.assertIn('viewOf(q, licenseNeededTables().includes("policy_actions"))', src("site", "app", "policy", "page.tsx"))
        self.assertIn('q.view === undefined && listHeld ? "monitor" : "all"', src("site", "lib", "policyweek.ts"))

    def test_the_laws_are_counted_once(self):
        s = src("site", "app", "policy", "StateLaws.tsx")
        self.assertIn("<span data-laws-total={total}>{total}</span>", s)
        for key in ("largeload|laws|held", "largeload|laws|public"):
            self.assertEqual(s.count(f'data-check="{key}"'), 1)


class TheStatesPage(unittest.TestCase):
    def test_no_reason_names_the_search_itself(self):
        import states_page
        n = 0
        for path in glob.glob(os.path.join(ROOT, "site", "data", "states", "*.json")):
            with open(path, encoding="utf-8") as f:
                d = json.load(f)
            j = d.get("large_load_laws") if isinstance(d, dict) else None
            if not j or j["laws"]:
                continue
            n += 1
            self.assertNotRegex(j["reason"], r"(?i)session|robots|https?:|\.gov|HTTP \d|/[a-z]+/", path)
            status, words = states_page.research_status(d["state"])
            self.assertEqual((j["research_status"], j["reason"], j["research_detail"]), (status, states_page.reader_words(d["state"], status, words), words), path)
        self.assertGreater(n, 0)

    def test_a_search_that_found_nothing_is_not_a_proof(self):
        import states_page
        self.assertIn("not ruled out", states_page.reader_words("KY", "none found", "x"))
        self.assertEqual(states_page.reader_words("TX", *states_page.research_status("TX")),
                         "Texas's S.B. 6 is not listed, because an official copy that may be read automatically has not been found")


class TheAiEnergyTable(unittest.TestCase):
    def test_the_figure_stands_second_and_the_exponent_is_raised(self):
        s = src("site", "app", "ai-energy", "page.tsx")
        self.assertIn('head={["Publisher", "Figure", "Publication", "What it measures", "Of what", "The publication\'s words"]}', s)
        self.assertLess(s.index('data-ai-row={r.event_id}'), s.index("data-fig={`v-${r.event_id}`}"))
        self.assertLess(s.index("data-fig={`v-${r.event_id}`}"), s.index("href={r.source_url}"))
        self.assertIsNotNone(re.fullmatch(r"^(.*×10)([−-]?\d+)$", "1.0×10−4"))
        self.assertIn(r"/^(.*×10)([−-]?\d+)$/", s)


if __name__ == "__main__":
    unittest.main()
