"""Chain 1010, item AST-04, the page's part (lane "sit", session 49101): a withdrawn record has no next step.

Energy Research Warehouse (ERW). /policy's monitor drew a next step and a line in the month ahead for a record that was
withdrawn: the NRC's withdrawal of the AP1000 design certification renewal still read "takes effect" on the date of the
rule it withdrew. And four DOE direct final rules, whose effective date later notices delayed again and again, read
"takes effect" on dates that are the notices' own record dates.

  1. a withdrawn record has no next step (lib/policymonitor.ts, nextOf) and no line in the month ahead (calendarOf);
     the AP1000 record is the list's test;
  2. the four DOE records print no date until the builder reads their notices again: their next step is undated, they
     have no line in the month ahead, and they sort with the records that have no date;
  3. every other record's next step is what it was.

    python -m unittest tests.test_c1010_ast04 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
LIB = "file:///" + os.path.join(SITE, "lib", "policymonitor.ts").replace("\\", "/")
FILE = os.path.join(SITE, "data", "policy", "monitor.json")
AP1000 = "nrc:NRC-2026-2377"
DOE = ["docket:DOE-HQ-2025-0014", "docket:DOE-HQ-2025-0015", "docket:DOE-HQ-2025-0024", "docket:DOE-HQ-2025-0025"]
JS = """
const M = await import(process.argv[1]);
const fs = await import("node:fs");
const file = JSON.parse(fs.readFileSync(process.argv[2], "utf-8"));
const rows = file.rows, by = Object.fromEntries(rows.map((r) => [r.id, r]));
const days = ["2026-11-01", "2026-12-01", "2026-12-20", "2026-12-29"];
const R = (o) => ({ id: "x", date: "2026-10-01", first: "2026-10-01", body: "FERC", instrument: "rule", title: "t", status: "issued", n: 1, bears_on: { table: "policy_actions", page: "/policy" }, ...o });
const steps = [{ kind: "effective", date: "2027-01-10", words: "w", event_id: "e1" }];
const made = [R({ id: "live", steps }), R({ id: "gone", status: "withdrawn", steps }), R({ id: "gone2", status: "withdrawn", next: { step: "takes effect", date: "2027-01-10", words: "w" } })];
const sorted = M.sortRows(rows, "next", "asc", "2026-12-01").map((r) => r.id);
const dated = rows.filter((r) => M.nextOf(r, "2026-12-01") && M.nextOf(r, "2026-12-01").date).length;
const csv = M.toCsv([by[process.argv[3]]], file.built, "2026-12-20").split("\\n")[2];
console.log(JSON.stringify({
  ap: by[process.argv[3]] ? { status: by[process.argv[3]].status, steps: (by[process.argv[3]].steps ?? []).length, next: days.map((d) => M.nextOf(by[process.argv[3]], d)) } : null,
  withdrawn: rows.filter((r) => r.status === "withdrawn").length,
  withdrawnWithNext: rows.filter((r) => r.status === "withdrawn" && days.some((d) => M.nextOf(r, d) !== null)).map((r) => r.id),
  withdrawnAhead: days.flatMap((d) => M.calendarOf(rows, d).ahead.filter((a) => a.row.status === "withdrawn").map((a) => a.row.id)),
  list: Object.keys(M.DATES_NOT_READ ?? {}).sort(),
  doe: process.argv.slice(4).map((id) => by[id] ? { id, body: by[id].body, next: M.nextOf(by[id], "2026-12-20"), ahead: days.flatMap((d) => M.calendarOf(rows, d).ahead.filter((a) => a.row.id === id)).length, place: sorted.indexOf(id) } : { id, missing: true }),
  dated, n: rows.length,
  others: rows.filter((r) => r.status !== "withdrawn" && !process.argv.slice(4).includes(r.id)).filter((r) => { const st = [...(r.steps ?? [])]; const nx = M.nextOf(r, "2026-12-20"); return (st.length || r.next) ? nx === null || nx.undated : nx !== null; }).length,
  made: made.map((r) => M.nextOf(r, "2026-12-20")), madeAhead: M.calendarOf(made, "2026-12-20").ahead.map((a) => a.row.id),
  csv,
}));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(NODE and os.path.isfile(FILE), "node or the monitor's file is not on this machine")
class TheMonitor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", JS, LIB, FILE, AP1000, *DOE], capture_output=True, text=True, encoding="utf-8", timeout=300)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        cls.r = json.loads(out.stdout.strip().splitlines()[-1])

    def test_the_ap1000_record_has_no_next_step(self):
        ap = self.r["ap"]
        self.assertIsNotNone(ap, "the AP1000 withdrawal is not in the file any more: find the list's record again")
        self.assertEqual(ap["status"], "withdrawn")
        self.assertGreater(ap["steps"], 0)   # the file still holds the dates of the rule it withdrew
        self.assertEqual(ap["next"], [None, None, None, None])

    def test_no_withdrawn_record_has_a_next_step_or_a_line_ahead(self):
        self.assertGreater(self.r["withdrawn"], 0)
        self.assertEqual(self.r["withdrawnWithNext"], [])
        self.assertEqual(self.r["withdrawnAhead"], [])

    def test_a_made_up_record(self):
        live, gone, gone2 = self.r["made"]
        self.assertEqual((live["date"], live["passed"]), ("2027-01-10", False))
        self.assertIsNone(gone)
        self.assertIsNone(gone2)
        self.assertEqual(self.r["madeAhead"], ["live"])

    def test_the_four_doe_delays_print_no_date(self):
        self.assertEqual(self.r["list"], DOE)
        for d in self.r["doe"]:
            self.assertNotIn("missing", d, d["id"])
            self.assertEqual(d["body"], "DOE")
            self.assertEqual(d["next"]["date"], "", d["id"])
            self.assertTrue(d["next"]["undated"], d["id"])
            self.assertFalse(d["next"]["passed"], d["id"])
            self.assertIn("delayed", d["next"]["words"])
            self.assertEqual(d["ahead"], 0, d["id"])
            self.assertGreaterEqual(d["place"], self.r["dated"], "a record with no date sorts after every dated one")

    def test_every_other_record_keeps_its_next_step(self):
        self.assertEqual(self.r["others"], 0)

    def test_the_download_gives_the_withdrawn_record_no_step(self):
        import csv as _csv
        cells = next(_csv.reader([self.r["csv"]]))
        self.assertEqual(cells[0], AP1000)
        self.assertEqual(cells[11:14], ["", "", ""])   # next step, its date, its words


class TheView(unittest.TestCase):
    def test_the_cell_of_an_undated_step(self):
        v = src("site", "app", "policy", "MonitorView.tsx")
        self.assertIn('data-monitor-undated="1"', v)
        self.assertIn("nx?.undated ?", v)

    def test_the_method_note(self):
        note = src("docs", "methods", "policy_monitor.md")
        self.assertIn("A withdrawn record has no next step", note)


if __name__ == "__main__":
    unittest.main()
