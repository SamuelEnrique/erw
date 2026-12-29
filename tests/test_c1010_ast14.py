"""Chain 1010, Part 2, item AST-14: the state filter's hover on /policy says "Most news releases carry no state."

Energy Research Warehouse (ERW). A record of the monitor is made of Federal Register documents or of news releases
(the NRC's, DOE's and the California commission's: the document ids nrc, doe and cpuc of the record's history). A
release's text is not held, so its state is read from its title alone. In the file of 28 December 2026, 277 records
are made of releases only and 202 of them carry no state. The page counts this from its own rows
(lib/policymonitor.ts, releasesOf) and adds the sentence to the State filter's hover while it is true; nothing is
typed. The count is made again here from the file.

    python -m unittest tests.test_c1010_ast14 -v
"""

import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
LIB = "file:///" + os.path.join(SITE, "lib", "policymonitor.ts").replace("\\", "/")
FILE = os.path.join(SITE, "data", "policy", "monitor.json")
SAID = "Most news releases carry no state."
WAS = "A state the record's documents apply to."
FEEDS = {"nrc", "doe", "cpuc"}
JS = """
const M = await import(process.argv[1]);
const fs = await import("node:fs");
const rows = JSON.parse(fs.readFileSync(process.argv[2], "utf-8")).rows;
const R = (id, doc, states) => ({ id, date: "2026-10-01", first: "2026-10-01", body: "NRC", instrument: "announcement", title: "t", status: "announced", n: 1, states, history: [`2026-10-01 announcement announced ${doc}`], bears_on: { table: "policy_actions", page: "/policy" } });
const placed = [R("a", "nrc:1", ["TX"]), R("b", "doe:2", ["CA"]), R("c", "cpuc:3", []), R("d", "federalregister:4", []), R("e", "federalregister:5", [])];
const half = [R("a", "nrc:1", ["TX"]), R("b", "doe:2", [])];
const W = process.argv[3];
console.log(JSON.stringify({ file: M.releasesOf(rows), why: M.stateWhy(rows, W), placed: M.releasesOf(placed), whyPlaced: M.stateWhy(placed, W), whyHalf: M.stateWhy(half, W), whyNone: M.stateWhy([], W) }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def counted():
    """Records made of news releases only, and those of them with no state, from the file."""
    with open(FILE, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    n = none = 0
    for r in rows:
        ids = [d for h in r.get("history") or [] for d in (h.split(" ")[3] if len(h.split(" ")) > 3 else "").split(",") if d]
        if ids and all(d.split(":")[0] in FEEDS for d in ids):
            n += 1
            none += 0 if r.get("states") else 1
    return n, none


@unittest.skipUnless(NODE and os.path.isfile(FILE), "node or the monitor's file is not on this machine")
class TheCount(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", JS, LIB, FILE, WAS], capture_output=True, text=True, encoding="utf-8", timeout=300)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        cls.r = json.loads(out.stdout.strip().splitlines()[-1])

    def test_the_sentence_is_true_of_the_file(self):
        n, none = counted()
        self.assertGreater(n, 100)
        self.assertGreater(none * 2, n, f"{none} of {n} releases carry no state: no longer most")
        self.assertEqual(self.r["file"], {"releases": n, "noState": none})

    def test_the_hover_keeps_its_words_and_adds_the_sentence(self):
        self.assertTrue(self.r["why"].startswith(WAS))
        self.assertTrue(self.r["why"].endswith(" " + SAID))
        self.assertEqual(self.r["why"].count(SAID), 1)

    def test_it_is_not_said_where_it_is_not_true(self):
        self.assertEqual(self.r["placed"], {"releases": 3, "noState": 1})
        for k in ("whyPlaced", "whyHalf", "whyNone"):
            self.assertTrue(self.r[k].startswith(WAS), k)
            self.assertNotIn(SAID, self.r[k], k)

    def test_nothing_is_counted_by_hand(self):
        view = src("site", "app", "policy", "MonitorView.tsx")
        self.assertIn("why={stateWhy(rows, \"A state the record's documents apply to.", view)
        self.assertNotIn(SAID, view)
        self.assertEqual(src("site", "lib", "policymonitor.ts").count(SAID), 1)


class TheHover(unittest.TestCase):
    def test_the_state_filters_hover_says_it_on_the_page(self):
        if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
            self.skipTest("site/node_modules is not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as f:
                json.dump({"draws": [{"id": "policy", "page": "../app/policy/page.tsx", "query": {}}]}, f)
            try:
                r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                                   cwd=SITE, capture_output=True, text=True, timeout=600)
            except (OSError, subprocess.TimeoutExpired) as exc:
                self.skipTest(f"node did not answer: {exc}")
            self.assertEqual(r.returncode, 0, r.stderr[-1500:])
            with open(out, encoding="utf-8") as f:
                page = json.load(f)["policy"]
        self.assertIsInstance(page, str, page)
        hovers = [html.unescape(m.group(1)) for m in re.finditer(r'<legend[^>]*title="([^"]*)"[^>]*>State', page)]
        self.assertEqual(len(hovers), 1, "the State filter's legend with its hover")
        self.assertTrue(hovers[0].startswith(WAS))
        self.assertTrue(hovers[0].endswith(SAID))
        self.assertEqual(html.unescape(page).count(SAID), 1)


if __name__ == "__main__":
    unittest.main()
