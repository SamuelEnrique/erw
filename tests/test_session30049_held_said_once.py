"""Session 30049 (chain 970, rows C990-21 and C990-50): the Datacenter tracker opens by grid with the gigawatt table first, and a hold that
covers a whole column or a whole row is said once."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, "site", *p), encoding="utf-8") as f:
        return f.read()


class TheTracker(unittest.TestCase):
    def test_it_opens_by_grid_and_the_gigawatt_first(self):
        p = src("app", "datacenters", "page.tsx")
        self.assertIn('one(await searchParams).view === "facilities" ? "facilities" : "grids"', p)
        self.assertLess(p.index("<UtilityFilings />"), p.index("<GridsView sites={queues}"))
        self.assertLess(p.index("<GridsView sites={queues}"), p.index("<FacilitiesVsGrid read={facs}"))
        self.assertLess(p.index("<LargeLoad read={res} />{isLicenseReason"), p.index("<FacilitiesHeld /> : null}"))

    def test_the_grids_public_figures_stand_alone_under_the_hold(self):
        f = src("app", "datacenters", "FacilitiesVsGrid.tsx")
        self.assertLess(f.index("if (held) return ("), f.index('<ToolSection title="The facilities against each grid"'))
        held = f[f.index("if (held) return ("):f.index('<ToolSection title="The facilities against each grid"')]
        for k in ("peak_mw", "capacity_mw", "reserve_margin"):
            self.assertIn(f'check={{gridKey("{k}", g)}}', held)
        self.assertNotIn('gridKey("facilities"', held)

    def test_both_views_are_read_by_the_checks(self):
        for s in ("check-values.mjs", "check-routes.mjs"):
            t = src("scripts", s)
            self.assertIn('"/datacenters?view=facilities"', t)
            self.assertIn('"/datacenters?view=grids"', t)


class TheCalculatorsTables(unittest.TestCase):
    def test_a_column_held_for_every_place_is_named_once(self):
        r = src("app", "cost-of-power", "RegionsSection.tsx")
        self.assertIn("const blank = c.cols.join() === defaultCols(table.columns).join() ? chosen.filter((col) => col.key !== c.sort && allHeld(col)) : []", r)
        self.assertIn("data-sr-cols-held=", r)


if __name__ == "__main__":
    unittest.main()
