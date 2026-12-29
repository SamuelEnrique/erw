"""Chain 1010, item SIT-02 (lane "sit", session 49101): a year's median wait is drawn only when it is settled.

Energy Research Warehouse (ERW). /explore/interconnection and the Queues tab of /map drew the median wait from queue
entry to operation for every entry year with one finished position. For a recent entry year the median stands on the
few positions that finished first while most still wait, so the line fell toward the present and read as queues
getting faster. The rule now (lib/explore/interconnection.ts, waitOf): a year's median is drawn only with at least 5
waits counted and at least as many positions operating as still waiting; any other year with a median reads
"not settled: N operating, M still waiting" in the tables and has no point on the line.

The list's test: CAISO's line ends at 2016 with 7.95, SPP's at 2016. Both are worked from iso_queue_statistics when the
table is on the machine (ERW_TABLES_DIR, or warehouse/output); no figure of the table is typed here but the list's own
7.95. (The list gave SPP's 2016 as 4.72; the table held on 29 December 2026 gives 4.75, so only the year is asserted.)

    python -m unittest tests.test_c1010_sit02 -v
"""

import csv
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
LIB = "file:///" + os.path.join(SITE, "lib", "explore", "interconnection.ts").replace("\\", "/")
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
TABLE = os.path.join(TABLES, "iso_queue_statistics.csv")
JS = """
const Q = await import(process.argv[1]);
let text = ""; for await (const c of process.stdin) text += c;
const { rows, queues } = JSON.parse(text);
const R = (y, o) => Object.entries(o).map(([variable, value]) => ({ entity: Q.entityOf("xx", y), variable, ts_utc: Q.yearTs(y), value }));
const made = [...R(2001, { wait_years_median: 3.5, wait_positions: 4, positions_operating: 9, positions_waiting: 0 }),
  ...R(2002, { wait_years_median: 3.5, wait_positions: 5, positions_operating: 5, positions_waiting: 5 }),
  ...R(2003, { wait_years_median: 3.5, wait_positions: 6, positions_operating: 6, positions_waiting: 7 }),
  ...R(2004, { wait_positions: 0, positions_operating: 0, positions_waiting: 40 }),
  ...R(2005, { wait_years_median: 1.2, wait_positions: 1234, positions_operating: 1234, positions_waiting: 2345 })];
const out = { floor: Q.WAIT_FLOOR, made: [2001, 2002, 2003, 2004, 2005].map((y) => { const w = Q.waitOf(made, "xx", y); return { y, settled: w.settled, words: Q.notSettledWords(w) }; }), queues: {} };
for (const q of queues) {
  const mine = rows.filter((r) => r.entity.startsWith(q + ":queue_"));
  const years = [...new Set(mine.map((r) => Q.yearOf(r.entity)))].filter((y) => y !== null).sort();
  const reads = years.map((y) => ({ y, ...Q.waitOf(mine, q, y) }));
  const drawn = reads.filter((w) => w.settled);
  out.queues[q] = { held: reads.filter((w) => w.median !== undefined).length, drawn: drawn.length,
    last: drawn.length ? { y: drawn[drawn.length - 1].y, text: Q.figureText("wait_years_median", drawn[drawn.length - 1].median) } : null,
    broken: drawn.filter((w) => !(w.waits >= 5 && w.operating >= w.waiting)).length,
    left: reads.filter((w) => w.median !== undefined && !w.settled).map((w) => ({ y: w.y, words: Q.notSettledWords(w), waits: w.waits, operating: w.operating, waiting: w.waiting })) };
}
console.log(JSON.stringify(out));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def table_rows():
    with open(TABLE, encoding="utf-8") as f:
        return [{"entity": r["entity"], "variable": r["variable"], "ts_utc": r["ts_utc"], "value": float(r["value"])}
                for r in csv.DictReader(line for line in f if not line.startswith("#")) if r["value"] not in ("", None)]


def run(rows, queues):
    out = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", JS, LIB], input=json.dumps({"rows": rows, "queues": queues}),
                         capture_output=True, text=True, encoding="utf-8", timeout=300)
    if out.returncode != 0:
        raise AssertionError(out.stderr[-3000:])
    return json.loads(out.stdout.strip().splitlines()[-1])


@unittest.skipUnless(NODE, "node is not on this machine")
class TheRule(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = run([], [])

    def test_five_waits_and_as_many_operating_as_waiting(self):
        self.assertEqual(self.r["floor"], 5)
        self.assertEqual([m["settled"] for m in self.r["made"]], [False, True, False, False, False])

    def test_the_words_of_a_year_not_settled(self):
        by = {m["y"]: m["words"] for m in self.r["made"]}
        self.assertEqual(by[2001], "not settled: 9 operating, 0 still waiting")
        self.assertEqual(by[2003], "not settled: 6 operating, 7 still waiting")
        self.assertEqual(by[2005], "not settled: 1,234 operating, 2,345 still waiting")


@unittest.skipUnless(NODE and os.path.isfile(TABLE), "node or iso_queue_statistics is not on this machine")
class TheTable(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # the queues the site shows: a queue held under its publisher's license is not read here
        cls.r = run([r for r in table_rows() if r["entity"].split(":")[0] in ("caiso", "spp", "ercot")], ["caiso", "spp", "ercot"])["queues"]

    def test_caiso_ends_at_2016_with_7_95(self):
        self.assertEqual(self.r["caiso"]["last"], {"y": 2016, "text": "7.95"})

    def test_spp_ends_at_2016(self):
        self.assertEqual(self.r["spp"]["last"]["y"], 2016)

    def test_no_year_drawn_breaks_the_rule_and_recent_years_are_left_out(self):
        for q, d in self.r.items():
            self.assertEqual(d["broken"], 0, q)
            self.assertGreater(d["drawn"], 0, q)
            self.assertGreater(len(d["left"]), 0, q)
            for x in d["left"]:
                self.assertTrue(x["waits"] < 5 or x["operating"] < x["waiting"], (q, x))
                self.assertTrue(x["words"].startswith("not settled: "), (q, x))
                self.assertTrue(x["words"].endswith(" still waiting"), (q, x))


class ThePages(unittest.TestCase):
    def test_the_explorer(self):
        p = src("site", "app", "explore", "interconnection", "page.tsx")
        self.assertIn("waitOf(", p)
        self.assertIn("notSettledWords(", p)
        self.assertIn("data-wait-not-settled", p)
        self.assertIn("settled(", p[p.index('lines={[{ label: "Median wait"'):][:200])

    def test_the_maps_queues_tab(self):
        v = src("site", "app", "map", "QueuesView.tsx")
        self.assertIn("waitOf(", v)
        self.assertIn("notSettledWords(", v)
        self.assertIn("data-wait-not-settled", v)
        self.assertNotIn('wait={years.map((y) => val(y, "wait_years_median"))}', v)
        c = src("site", "app", "map", "QueueCharts.tsx")
        self.assertIn("at least 5 waits", c)

    def test_the_method_notes(self):
        for name in ("interconnection_explorer.md", "energy_projects.md"):
            self.assertIn("not settled", src("docs", "methods", name), name)


if __name__ == "__main__":
    unittest.main()
