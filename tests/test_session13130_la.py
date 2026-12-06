"""Sessions 13130 to 13139 (chain 800, desktop window 1): the portable laptop's audit rows of 5 December 2026 on
Datacenters, /start and the Grid's pickers (docs/state/landing_request_window1.md).

- LA65: the Fold "Power per GPU" states scenario A's power per GPU and overhead ratio, read in the browser as the
  headline's GPU-hour figure reads them (GpuOfA beside GpuHourOfA, LoadHeadline.tsx); it printed the defaults.
- LA66: the headline figure takes no source line; the chart's line under it (hostile read D8) stays.
- LA67: the cost table's words across the figure columns are held to 68 characters a line.
- LA68: only the newest year of the year chart is "to date"; an earlier short year says its months.
- LA69: the tip of "How to compare" says scenario A sets the power per GPU-hour above, not the headline.
- LA82: /start's steps and the four smaller doors' lines are held to 68 characters a line.
- LA83: a check of LA28's mend: the Grid's pickers are drawn from the grids a reviewer may open, on the server; the
  Gravity tab's table of the seven grids names a held grid without a link to its page for a reviewer (session 13131).
- LA90: /start's Thesis words and the Run box cannot part silently: migration 041's row in the record of migrations
  applied by hand and THESIS_REVIEW_CAP move together, or this test fails.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Datacenters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = src("site", "app", "cost-of-power", "page.tsx")
        cls.head = src("site", "app", "cost-of-power", "LoadHeadline.tsx")

    def test_la65_the_fold_reads_scenario_a(self):
        self.assertIn('import { GpuHourOfA, GpuOfA } from "./LoadHeadline";', self.page)
        self.assertIn('<Fold label="Power per GPU" value={<span data-fold-gpu="1"><GpuOfA /></span>}>', self.page)
        self.assertIn('<GpuOfA sentence />: set in <a href="#scenarios">scenario A</a>.', self.page)
        # the server's defaults are no longer written as scenario A's
        self.assertNotIn("${x.gpu} kW, overhead ratio ${x.pue}", self.page)
        self.assertNotIn("{x.gpu} kW per GPU at an overhead ratio of {x.pue}", self.page)
        part = self.head[self.head.index("export function GpuOfA"):]
        part = part[:part.index("\n}\n")]
        self.assertIn("useScenarios<Assumptions>()", part)
        self.assertIn("s.a.gpu", part)
        self.assertIn("s.a.pue", part)
        # the closed value's words at the defaults are what the server wrote
        self.assertIn("`${s.a.gpu} kW, overhead ratio ${s.a.pue}`", part)

    def test_la66_one_source_line(self):
        start = self.page.index("<HeadlineFigure value={two(s12.per)}")
        head = self.page[start:self.page.index("<YearBars ", start)]
        self.assertNotIn("source=", head)
        self.assertNotIn("Hourly {market} prices at {place} ({(side?.tables ?? INDEX.tables)", self.page)
        self.assertIn('source={side ? <span data-cards-source="1">Source of the figures above and of this chart:', self.page)

    def test_la67_wide_cell_measure(self):
        table = src("site", "components", "look", "CostTable.tsx")
        self.assertIn('<div data-wide-measure="1" className="max-w-[68ch]">{r.wide}</div>', table)

    def test_la68_only_the_newest_year_is_to_date(self):
        self.assertIn("partialSays={Object.fromEntries(ys.filter((r) => !r.complete).map((r) => [r.y, r.y === ys.at(-1)?.y ? `${r.y}, to date` : `${r.y}, ${r.months} of 12 months`]))}", self.page)
        bars = src("site", "components", "look", "YearBars.tsx")
        self.assertIn("partialSays?: Record<string, string>;", bars)
        self.assertIn("const partialWords = (b: YearBar) => partialSays?.[b.year] ?? wordsOf(b);", bars)
        # the Fold's table under the chart writes a short year the same way
        self.assertIn("r.complete ? r.y : `${r.y}, ${r.months} of 12 months`", self.page)

    def test_la69_the_tip_says_what_a_sets(self):
        self.assertIn("Scenario A is the load under &quot;Your load&quot;, and it sets the power per GPU-hour above.", self.page)
        self.assertNotIn("and it sets the headline.", self.page)


class Start(unittest.TestCase):
    def test_la82_measure(self):
        page = src("site", "app", "start", "page.tsx")
        self.assertIn('<ol className="ml-5 max-w-[68ch] list-decimal text-sm">', page)
        # session 14000: the door's line is in the Fold's paragraph with its title, under the brand's measure
        self.assertIn('<ol className="ml-5 max-w-[68ch] list-decimal text-sm">{d.steps.map', page)


class GridPickers(unittest.TestCase):
    def test_la83_pickers_drawn_from_the_grids_a_reviewer_may_open(self):
        for parts in (("site", "app", "grid", "page.tsx"), ("site", "app", "grid", "RegionTool.tsx")):
            text = src(*parts)
            uses = [m.start() for m in re.finditer(r"GRID_CHOICES\.", text)]
            tabs = [i for i in uses if text.startswith("GRID_CHOICES.filter((g) => internal || !HELD_GRID.test(g.slug)).map(", i)]
            self.assertEqual(len(tabs), 1, parts)
            # no other list of the grids is mapped into the page
            self.assertEqual([text[i:i + 30] for i in uses if text.startswith("GRID_CHOICES.map", i)], [], parts)
            self.assertIn("const internal = await internalRequest();", text)

    def test_la83_gravity_table_hands_no_held_address(self):
        # session 13131: the check found the Lower 48's table on the Gravity tab linking each held grid's tool page,
        # which answers a reviewer "not found"; for a reviewer it is the grid's name in plain text, its figures kept
        view = src("site", "components", "grid", "ExchangeView.tsx")
        self.assertIn("const internal = await internalRequest();", view)
        self.assertIn('internal || !HELD_GRID.test(g.slug) ? <Link key="g" href={gridHref(g.slug, "gravity")}>{g.label}</Link> : <span key="g" data-held-grid={g.slug}>{g.label}</span>,', view)
        self.assertEqual(view.count('href={gridHref(g.slug, "gravity")}'), 1)


class ThesisSwitch(unittest.TestCase):
    def test_la90_migration_041_and_the_constant_move_together(self):
        readme = src("warehouse", "supabase", "README.md")
        rows = [l for l in readme.splitlines() if l.startswith("| `041_")]
        self.assertEqual(len(rows), 1, "migration 041 has one row in the record of migrations applied by hand")
        cells = [c.strip() for c in rows[0].strip().strip("|").split(" | ")]
        self.assertEqual(len(cells), 4, cells)
        applied = not cells[2].lower().startswith("not applied")
        start = src("site", "lib", "start.ts")
        m = re.search(r"^export const THESIS_REVIEW_CAP: number \| null = (.+);$", start, re.M)
        self.assertIsNotNone(m)
        null = m.group(1).strip() == "null"
        if applied:
            self.assertFalse(null, "migration 041 is recorded as applied: set THESIS_REVIEW_CAP in site/lib/start.ts to runCap(), "
                                   "so /start says what the Run box on /thesis now says")
        else:
            self.assertTrue(null, "THESIS_REVIEW_CAP is set while migration 041 is recorded as not applied: /start would promise "
                                  "a count over the review the server does not keep")


class Words(unittest.TestCase):
    def test_no_dashes(self):
        for parts in (("site", "app", "cost-of-power", "page.tsx"), ("site", "app", "cost-of-power", "LoadHeadline.tsx"),
                      ("site", "components", "look", "CostTable.tsx"), ("site", "components", "look", "YearBars.tsx"),
                      ("site", "app", "start", "page.tsx"), ("warehouse", "supabase", "README.md"),
                      ("site", "components", "grid", "ExchangeView.tsx"),
                      ("tests", "test_session13130_la.py")):
            text = src(*parts)
            self.assertNotIn(chr(0x2014), text, parts)
            self.assertNotIn(chr(0x2013), text, parts)


if __name__ == "__main__":
    unittest.main()
