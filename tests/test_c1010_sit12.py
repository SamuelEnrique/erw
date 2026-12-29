"""Chain 1010, item SIT-12 (lane "sit", session 49101): "Withdrawn, of the MW whose request ended".

Energy Research Warehouse (ERW). The places table under the All grids tab of /cost-of-power has a column of the
interconnection queue it called "Share withdrawn, historically". The figure is narrower than those words: of the
megawatts of requests entered 2000 to 2020 whose request has ended (withdrawn or operating), the share withdrawn. A
request still waiting is in neither part, so the figure is not the share of everything that entered a queue, and a
reader who took it for that would read it too high. The label now says what the figure is, and the column's hover says
which requests are counted and which are left out. No figure moves.

The label is the builder's (warehouse/derived/siting_regions.py), written into the page's two files that carry
columns (site/data/siting/regions/index.json and table.json). The builder is not run in this chain: the label alone was
replaced in the two files, which a build would write the same.

    python -m unittest tests.test_c1010_sit12 -v
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
OLD = "Share withdrawn, historically"
NEW = "Withdrawn, of the MW whose request ended"
KEY = "queue.withdrawn_share_pct"
SCRIPT = """
const R = await import('./app/cost-of-power/regions.ts');
const col = (key) => ({ key, section: 'queue', unit: 'pct' });
process.stdout.write(JSON.stringify({ withdrawn: R.columnNote(col('queue.withdrawn_share_pct')), active: R.columnNote(col('queue.active_mw')),
  price: R.columnNote({ key: 'price.mean', section: 'price', unit: 'USD/MWh' }) }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheLabel(unittest.TestCase):
    def test_the_builder_writes_the_new_label_in_both_places(self):
        b = src("warehouse", "derived", "siting_regions.py")
        self.assertIn(f'("withdrawn_share_pct", "{NEW}", "pct")', b)
        self.assertIn(f'("{KEY}", "queue", "{NEW}", "pct")', b)
        self.assertNotIn(OLD, b)

    def test_the_figure_is_what_the_label_says(self):
        # the builder's own lines: requests entered 2000 to 2020 that ended, the withdrawn megawatts over both
        b = src("warehouse", "derived", "siting_regions.py")
        self.assertIn('ended = rows[(rows.q_year >= 2000) & (rows.q_year <= 2020) & rows.q_status.isin(["withdrawn", "operational"])]', b)
        self.assertIn('share = ended[ended.q_status == "withdrawn"].mw.sum() / tot * 100 if tot else None', b)
        self.assertIn('"requests entered 2000 to 2020"', b)

    def test_the_pages_files_carry_it(self):
        table = json.loads(src("site", "data", "siting", "regions", "table.json"))
        cols = [c for c in table["columns"] if c["key"] == KEY]
        self.assertEqual(len(cols), 1)
        self.assertEqual(cols[0]["label"], NEW)
        index = json.loads(src("site", "data", "siting", "regions", "index.json"))
        queue = [s for s in index["sections"] if s["id"] == "queue"]
        self.assertEqual(len(queue), 1)
        self.assertEqual([c["label"] for c in queue[0]["counts"] if c["key"] == "withdrawn_share_pct"], [NEW])

    def test_the_old_words_stand_nowhere_a_page_or_a_test_reads(self):
        folders = [("site", "data", "siting", "regions"), ("tests", "fixtures", "siting_regions"), ("site", "app", "cost-of-power")]
        seen = 0
        for parts in folders:
            for base, _, names in os.walk(os.path.join(ROOT, *parts)):
                for n in names:
                    if not n.endswith((".json", ".py", ".ts", ".tsx")):
                        continue
                    seen += 1
                    with open(os.path.join(base, n), encoding="utf-8") as f:
                        self.assertNotIn(OLD, f.read(), os.path.join(base, n))
        self.assertGreater(seen, 40)

    def test_the_method_note(self):
        note = src("docs", "methods", "siting_regions.md")
        self.assertIn(NEW, note)
        self.assertIn("still waiting", note)
        self.assertNotIn(chr(0x2014), note)


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "needs node and site/node_modules")
class TheHover(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run(["node", "--no-warnings", "--input-type=module", "-e", SCRIPT], cwd=SITE, capture_output=True, text=True, timeout=300, encoding="utf-8")
        if r.returncode != 0:
            raise AssertionError(r.stderr[-3000:])
        cls.d = json.loads(r.stdout)

    def test_the_column_says_which_requests_it_counts(self):
        w = self.d["withdrawn"]
        self.assertIn("requests entered 2000 to 2020", w)
        self.assertIn("still waiting", w)
        self.assertIn("left out", w)
        # and keeps what every queue column says: the queue is of generators, not of loads
        self.assertIn("not loads", w)

    def test_the_other_columns_are_as_they_were(self):
        d = self.d
        self.assertEqual(d["active"], "Berkeley Lab's queue holds generators and storage asking to connect to the grid, not loads: a large load's own wait is not in it.")
        self.assertNotIn("2000 to 2020", d["price"])


if __name__ == "__main__":
    unittest.main()
