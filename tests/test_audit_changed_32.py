"""Changed since its audit, /companies, finding 2, words only (session 11412, docs/reviews/changed-since-audit-2026-11-28.md).

The company files rebuilt on 26 November read EIA-860M's operating inventory of October 2026 and its planned inventory
of September 2026 (the index's own source lines). /companies' source line spoke of "EIA-860M's monthly inventory" as one
input, and a company's Planned hover of "planned generators it would operate", while 61 generators (5,906.7 MW) are in
both. The fix: vintageWords (site/lib/companydb.ts) builds the sentence from the index's source lines whenever the two
months differ, and both pages print it; the method note says the same with the size. No figure moves.

1. The rebuilt index's two source lines name different months. Passes on main.
2. The pages print the sentence, computed, and the note says it. Fails on main."""
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def flat(s):
    return " ".join(s.split())


class TwoMonthsSaid(unittest.TestCase):
    def test_the_index_names_two_months(self):
        s = json.loads(src("site", "data", "companies", "index.json"))["sources"]
        months = [re.search(r"as of ([A-Z][a-z]+ \d{4})", s[t]).group(1)
                  for t in ("eia860m_operating_generators", "eia860m_planned_generators")]
        # chain 790: the files move on (EIA-860M's October planned inventory came on 29 November 2026); the fault was two different months unsaid
        self.assertTrue(all(re.fullmatch(r"[A-Z][a-z]+ 20\d\d", m) for m in months), months)

    def test_the_pages_say_it(self):
        lib = flat(src("site", "lib", "companydb.ts"))
        self.assertIn("export function vintageWords(sources: Record<string, string>): string", lib)
        self.assertIn('op && pl && op !== pl', lib)
        self.assertIn("so a generator that began operating between the two is counted in both, in operating and in planned MW.", lib)
        page = flat(src("site", "app", "companies", "page.tsx"))
        self.assertIn("{vintageWords(ix.sources) ? ` ${vintageWords(ix.sources)}` : \"\"}", page)
        one = flat(src("site", "app", "companies", "[id]", "page.tsx"))
        self.assertIn("it would operate (EIA-860M).${vintageWords(ix.sources) ?", one)
        note = flat(src("docs", "methods", "companies.md"))
        self.assertIn("61 generators at 51 companies, 5,906.7 MW", note)


if __name__ == "__main__":
    unittest.main()
