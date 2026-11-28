"""Session 11412 (changed since audit, policy finding 1): the large-load changes are held at 13 November because three
places on the site print that day as a literal.

The policy audit's finding 5 (landed as d745d7f6a) made the laws block on /policy?view=monitor say "(N changes in the 90
days to 13 November 2026)", the day the changes' research window ended. The day is written into the code, not read from
the file, as it is in the All grids tab's caption (site/app/cost-of-power/LargeLoadRules.tsx) and the changes' CSV
header (site/lib/largeloadrules.ts). On 26 November the desk then kept the changes at 13 November so that the words
stay true (bbc0fd205: large_load_research.py reads changes_2026-11-13.csv, "the changes stay at 13 November while the
pages word their window so"), and Rhode Island Energy's extra-large load order of 20 November 2026 (Report and Order No.
25873, c701_changes-01), read and filed in changes_2026-11-26.csv, is in no page file. Its rule (c701_unreached-01) is
on the site; its change is not.

Not fixed: loading the change moves a count a reader sees (Rhode Island 0 to 1 change; the public changes 94 to 95),
and the words must then read their window from the file. For Samuel's ruling, default left as it is. This test fails
while the newest research file holds a change the page's file lacks.
"""
import csv
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RES = os.path.join(ROOT, "docs", "research", "large_load")


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def research_changes(name):
    with open(os.path.join(RES, name), encoding="utf-8") as f:
        return list(csv.DictReader(ln for ln in f if not ln.startswith("#")))


class TheChangesWaitForTheWords(unittest.TestCase):
    def test_the_words_print_the_window_as_a_literal(self):
        self.assertIn("in the 90 days to 13 November 2026)", read("site", "app", "policy", "StateLaws.tsx"))
        self.assertIn("in the 90 days to 13 November 2026", read("site", "app", "cost-of-power", "LargeLoadRules.tsx"))
        self.assertIn("15 August to 13 November 2026", read("site", "lib", "largeloadrules.ts"))

    def test_the_connector_reads_the_changes_of_13_november(self):
        m = re.search(r'"changes": "(changes_[0-9-]+\.csv)"', read("warehouse", "connectors", "large_load_research.py"))
        self.assertEqual(m.group(1), "changes_2026-11-13.csv")

    def test_every_change_of_the_newest_research_file_is_on_the_site(self):
        files = sorted(f for f in os.listdir(RES) if re.match(r"changes_\d{4}-\d{2}-\d{2}\.csv$", f))
        newest = files[-1]
        page = json.loads(read("site", "data", "siting", "large_load_rules.json"))
        on_site = {c["id"] for c in page["changes"]} | {c["id"] for c in page["held_changes"]}
        missing = [(r["change_id"], r["state"], r["date"]) for r in research_changes(newest) if r["change_id"] not in on_site]
        self.assertEqual(missing, [], "changes read and filed in %s that no page file holds" % newest)


if __name__ == "__main__":
    unittest.main()
