"""Session 11416 (chain 770, part C): the ready branch wip/ready-policy-ri-order, for Samuel's ruling on the
changed-since audit's policy finding 21 (docs/reviews/changed-since-audit-2026-11-28.md; the test that showed it on
main is wip/audit-changed-21, tests/test_audit_changed_21.py, carried here and turned to assert the change).

The change: warehouse/connectors/large_load_research.py reads changes_2026-11-26.csv (the research file that holds Rhode
Island Energy's extra-large load order of 20 November 2026, RI PUC Report and Order No. 25873, c701_changes-01) and
writes the window into the changes table's header ("Window: 2026-08-15 to 2026-11-13, the research pass's 90 days;
changes read since, to 2026-11-26"); warehouse/derived/large_load_rules_page.py carries it to the page file
(changes_window) and draws the Rhode Island change with the East; the three places that printed "13 November 2026" as
a literal (site/app/policy/StateLaws.tsx, site/app/cost-of-power/LargeLoadRules.tsx, site/lib/largeloadrules.ts's CSV
header) word it from the file. No web read: the order's row was read and filed by chain 701 on 26 November.

Measured: site/data/siting/large_load_rules.json rebuilt here from the research files alone (the connector with
--out-dir into runs/, then the page builder; on origin/main the same two steps reproduce main's file but for the
retrieved stamps): public changes 94 on origin/main, 95 here (Rhode Island 0 to 1, East 17 to 18 of the region
filter); held changes 4 both; rules 101 and laws 27 unchanged. The words: "in the 90 days to 13 November 2026" on
origin/main; here "in the 90 days to 13 November 2026 and those read since, to 26 November 2026", and the changes' span
"15 August to 13 November 2026, and those read since, to 26 November 2026". At landing the desk may rebuild the table
and the page file the same way (the retrieved stamps then change, nothing else).
"""
import csv
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
RES = os.path.join(ROOT, "docs", "research", "large_load")
URL = lambda *p: "file:///" + os.path.join(SITE, *p).replace("\\", "/")   # noqa: E731
JS = """
import fs from "node:fs";
const L = await import(process.argv[1]);
const file = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
const csv = L.changesCsv(file.changes.slice(0, 1), file, "/x", []);
console.log(JSON.stringify({ span: L.changesWindowWords(file), inw: L.changesInWords(file), old: L.changesWindowWords({}), oldIn: L.changesInWords({}), head: csv.split("\\n")[0] }));
"""


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def page():
    return json.loads(read("site", "data", "siting", "large_load_rules.json"))


class TheOrderIsLoaded(unittest.TestCase):
    def test_the_connector_reads_the_newest_research_file(self):
        m = re.search(r'"changes": "(changes_[0-9-]+\.csv)"', read("warehouse", "connectors", "large_load_research.py"))
        files = sorted(f for f in os.listdir(RES) if re.match(r"changes_\d{4}-\d{2}-\d{2}\.csv$", f))
        self.assertEqual(m.group(1), "changes_2026-11-26.csv")
        self.assertEqual(m.group(1), files[-1])

    def test_every_change_of_the_newest_research_file_is_on_the_site(self):
        files = sorted(f for f in os.listdir(RES) if re.match(r"changes_\d{4}-\d{2}-\d{2}\.csv$", f))
        with open(os.path.join(RES, files[-1]), encoding="utf-8") as f:
            research = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
        p = page()
        on_site = {c["id"] for c in p["changes"]} | {c["id"] for c in p["held_changes"]}
        self.assertEqual([r["change_id"] for r in research if r["change_id"] not in on_site], [])

    def test_the_page_file_counts(self):
        p = page()
        self.assertEqual(len(p["changes"]), 95)
        self.assertEqual(p["counts"]["changes"], 95)
        self.assertEqual(len(p["held_changes"]), 4)
        self.assertEqual(len(p["rules"]), 101)
        self.assertEqual(len(p["laws"]), 27)
        ri = [c for c in p["changes"] if c["state"] == "RI"]
        self.assertEqual([(c["id"], c["date"], c["kind"], c["group"]) for c in ri], [("c701_changes-01", "2026-11-20", "order issued", "east_changes")])
        self.assertEqual(p["changes"][0]["id"], "c701_changes-01")          # newest first
        self.assertEqual(p["changes_window"], {"start": "2026-08-15", "end": "2026-11-13", "read_to": "2026-11-26"})

    def test_the_window_is_read_from_the_research_file(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
        import large_load_research as R
        import large_load_rules_page as P
        self.assertEqual(R.window_of(RES, "changes_2026-11-26.csv"), ("2026-08-15", "2026-11-13", "2026-11-26"))
        self.assertEqual(R.window_of(RES, "changes_2026-11-13.csv"), ("2026-08-15", "2026-11-13", "2026-11-13"))
        head = ["Energy Research Warehouse (ERW): x", "Window: 2026-08-15 to 2026-11-13, the research pass's 90 days; changes read since, to 2026-11-26"]
        self.assertEqual(P.window_of(head), {"start": "2026-08-15", "end": "2026-11-13", "read_to": "2026-11-26"})
        self.assertIsNone(P.window_of(["Rows: 94 written"]))

    def test_no_literal_day_is_left(self):
        self.assertNotIn("in the 90 days to 13 November 2026)`", read("site", "app", "policy", "StateLaws.tsx"))
        self.assertIn('${file.window ?? "in the 90 days to 13 November 2026"}', read("site", "app", "policy", "StateLaws.tsx"))
        self.assertIn("window: changesInWords(ll)", read("site", "app", "policy", "page.tsx"))
        llr = read("site", "app", "cost-of-power", "LargeLoadRules.tsx")
        self.assertNotIn("13 November 2026", llr)
        self.assertEqual(llr.count("changesWindowWords(FILE)"), 2)
        self.assertIn("{changesInWords(FILE)}", llr)
        self.assertIn("large-load rules, ${changesWindowWords(file)}, the rows shown on", read("site", "lib", "largeloadrules.ts"))

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_the_words_the_pages_print(self):
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS,
                              URL("lib", "largeloadrules.ts"), os.path.join(SITE, "data", "siting", "large_load_rules.json")],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        r = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertEqual(r["span"], "15 August to 13 November 2026, and those read since, to 26 November 2026")
        self.assertEqual(r["inw"], "in the 90 days to 13 November 2026 and those read since, to 26 November 2026")
        self.assertEqual((r["old"], r["oldIn"]), ("15 August to 13 November 2026", "in the 90 days to 13 November 2026"))
        self.assertIn("large-load rules, 15 August to 13 November 2026, and those read since, to 26 November 2026, the rows shown on /x", r["head"])


if __name__ == "__main__":
    unittest.main()
