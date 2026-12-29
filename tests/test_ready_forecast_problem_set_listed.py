"""The forecast's problem set is listed (session 12005, chain 795; decided by Samuel, 30 November 2026,
docs/reviews/for-samuel-2026-11-30.md, item 7; readied by session 11408).

/learn/problems/a-forecasts-report-card is in SETS with the sets of the whole country (its module in COUNTRY and the
guide; site/lib/problems.ts), its three choices in PROBLEM_DECISIONS (site/app/learn/problems/Decisions.tsx) and in
docs/methods/problem_sets.md's list. The index listed 10 sets with 2 waiting; it lists 11 with 1 waiting. No dated edition
holds it until the next one is built. Its replication is in replication/problem_sets/replicate_country.py and .do."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheReportCardIsListed(unittest.TestCase):
    def test_in_the_lists(self):
        t = src("site", "lib", "problems.ts")
        self.assertIn("  REPORT.META,\n];", t)
        self.assertIn("Object.fromEntries([TRADE, STORM, GROUND, WHERE, AUTH, REPORT].map((m) => [m.META.slug, m]))", t)
        self.assertIn("const WAITING_MODULES = [PRODUCER];", t)
        d = src("site", "app", "learn", "problems", "Decisions.tsx")
        self.assertIn('import { DECISIONS as REPORT_DECISIONS } from "@/lib/problemsets/a-forecasts-report-card";', d)
        self.assertIn("  ...REPORT_DECISIONS,\n];", d)

    def test_the_note(self):
        n = src("docs", "methods", "problem_sets.md")
        for key in ("report-card-place", "report-card-hours", "report-card-same-hours"):
            self.assertRegex(n, rf"(?m)^\| `{key}` \|")
        self.assertIn("**Listed (decided by Samuel, 30 November 2026,", n)

    def test_its_replication_is_written(self):
        self.assertIn('S, F = "a-forecasts-report-card", "predict/scores.json"', src("replication", "problem_sets", "replicate_country.py"))
        self.assertIn('if kind == "min"', src("replication", "problem_sets", "replicate_country.do"))
        self.assertNotIn("still to be written", src("docs", "methods", "problem_sets.md"))

    def test_the_counts_elsewhere(self):
        """The pages that counted five sets: none now says a count the index does not have."""
        self.assertIn('line: "Eleven sets of questions for a class:', src("site", "lib", "pages.ts"))
        self.assertIn("(Problem sets): Eleven sets of questions for a class:", src("package", "llms.txt"))

    def test_no_edition_holds_it_yet(self):
        # chain 1010 (TEA-18): "yet" ended on 29 December 2026, when one new edition was built from every listed set.
        # The three editions built before the set was listed still do not hold it
        for name in ("2026-10-15.json", "2026-11-20.json", "2026-11-21.json"):
            self.assertNotIn("a-forecasts-report-card", src("site", "data", "problem_editions", name), name)
        self.assertIsNone(re.search(r"a-forecasts-report-card", src("site", "lib", "release.ts")))


if __name__ == "__main__":
    unittest.main()
