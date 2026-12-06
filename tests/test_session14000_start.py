"""Session 14000 (chain 800, Samuel's word of 5 December 2026, 17:45 PST): /start to the mockup "Start" of
docs/brand/lookb-artboards.md, and the counts on /start, /about and /data led by the whole warehouse as STATUS.md has it.

- The counts: scripts/build-content.mjs reads STATUS.md (tables and rows, all and public, and when it was generated) and
  the pages draw them with one part, components/look/WarehouseCounts.tsx; no count is typed in a page.
- One answer first: the box prices a datacenter's power with the Datacenters page's own model (loadModel), so its figures
  are the full page's for the same load.
- Today's finding with its chart, chosen by the date from the approved findings only; with none, a live grid chart.
- The five tools as a table, each with one figure read live and what it is; the doors' steps and the counts' words fold.
Read from the source files and from STATUS.md. Energy Research Warehouse (ERW). No request, no model call."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class Counts(unittest.TestCase):
    def test_the_status_file_is_read_at_build_never_typed(self):
        bc = src("site", "scripts", "build-content.mjs")
        self.assertIn('const p = path.join(repo, "STATUS.md");', bc)
        self.assertIn("warehouse_status: warehouseStatus(),", bc)
        # the rows the reader takes are the rows build_status.py writes
        status = src("STATUS.md")
        for label in ("All", "Public"):
            self.assertRegex(status, rf"(?m)^\| {label} \| [0-9,]+ \| [0-9,]+ \|")
        self.assertRegex(status, r"(?m)^Generated \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC")
        builder = src("warehouse", "metadata", "build_status.py")
        self.assertIn('f"| All | {len(cov)} | {cov[\'n_rows\'].sum():,} |",', builder)
        self.assertIn('f"| Public | {len(pub)} | {pub[\'n_rows\'].sum():,} |",', builder)

    def test_three_pages_draw_one_part(self):
        for page in (("site", "app", "start", "page.tsx"), ("site", "app", "about", "page.tsx"), ("site", "app", "data", "page.tsx")):
            text = src(*page)
            self.assertIn("<WarehouseCounts", text, page)
            self.assertIn("status={DOCS.warehouse_status}", text, page)
            self.assertIsNone(re.search(r"\b\d{1,3},\d{3},\d{3}\b", text), f"{page}: a typed count")


class Start(unittest.TestCase):
    def setUp(self):
        self.page = src("site", "app", "start", "page.tsx")
        self.finding = src("site", "app", "start", "StartFinding.tsx")

    def test_one_answer_first_from_the_datacenter_model(self):
        self.assertIn('import { inputsFrom, loadModel } from "@/app/cost-of-power/model";', self.page)
        self.assertIn('<form action="/start" method="get"', self.page)
        self.assertIn('<select name="grid"', self.page)
        self.assertIn('<input name="mw"', self.page)
        self.assertIn(">Show</button>", self.page)
        self.assertIn("Object.entries(INDEX.grids)", self.page)   # the grids the Datacenters page prices; held ones are INDEX.blank
        self.assertIn("gpuHour(s12.per!, DEFAULTS.gpu, DEFAULTS.pue).toFixed(4)", self.page)
        self.assertIn('data-start-full="1">Open Datacenters</Link>', self.page)
        self.assertLess(self.page.index('data-start-answer='), self.page.index("<StartFinding"))
        self.assertLess(self.page.index("<StartFinding"), self.page.index('data-start-tools="1"'))

    def test_the_finding_by_date_from_the_approved_only_never_an_empty_slot(self):
        self.assertIn("approvedFindings()", self.page)
        self.assertNotIn("awaitingFindings", self.page + self.finding)
        self.assertIn("pickDay(approved, today)", self.finding)
        self.assertIn("setToday(todayPacific())", self.finding)
        self.assertIn("if (!f) return <>{fallback}</>;", self.finding)
        self.assertIn('data-start-finding="grid"', self.page)
        self.assertIn('import "@/components/research/motion/motion.css";', self.page)
        # the mockup "Start": the finding's sentence is read before its chart
        self.assertLess(self.finding.index('data-start-finding-sentence="1"'), self.finding.index("<Stage key={f.id} f={f} />"))

    def test_five_tools_each_with_a_live_figure(self):
        rows = re.findall(r'<Row id="(\w+)" href="([^"]+)" title="([^"]+)"', self.page)
        self.assertEqual(rows, [("grid", "/grid", "The grid"), ("datacenters", "/cost-of-power", "Datacenters"), ("ask", "/ask", "Ask"),
                                ("research", "/research", "Research"), ("thesis", "/thesis", "Thesis Builder")])
        self.assertIn('newest(DEMAND, "eia930:US48", "demand_mw")', self.page)   # the newest hour: no window to empty
        self.assertIn("<Num check={`series|${DEMAND}|", self.page)
        self.assertIn("STARTERS.length", self.page)
        self.assertIn("showcaseFor(true)[0]", self.page)

    def test_no_battery_and_no_held_grid_named(self):
        for text in (self.page, self.finding):
            text = re.sub(r"/\*.*?\*/", "", re.sub(r"(?m)^\s*//.*$", "", text), flags=re.S)   # what is drawn, not the comments
            self.assertIsNone(re.search(r"(?i)batter|storage|\bPJM\b|\bMISO\b|NYISO|ISO-NE", text))


if __name__ == "__main__":
    unittest.main()


class RegionWords(unittest.TestCase):
    """A cold read (review page, question 4): the region in words on /start, the code after it."""

    def test_named_by_the_index_or_by_the_code_it_spells(self):
        page = src("site", "app", "start", "page.tsx")
        self.assertIn("regions.find((r) => r.id === x.region)?.name ?? hubName(x.region)", page)
        self.assertIn("`the ${regionName} (${x.region})`", page)
        self.assertIn("/^TH_([A-Z0-9]+)_GEN-APND$/", page)
        self.assertIn("/^SPP(NORTH|SOUTH)_HUB$/", page)
