"""Session 11410 (the grid views' second audit, finding 1): the downloads line of /congestion and /conditions.

Neither page's tables are in the site's live catalogue (warehouse/supabase/live_set.yaml: the four congestion tables,
generation_outages_hourly, grid_all_alerts and eia930_ba_demand_hourly under catalogue_hold; ercot_rtm_price_adders under
review_hold), so components/tool/TableDownloads.tsx printed "this page's tables are not in the site's live set; every
table is on Redivis (version 1 pending release)". Six of the seven are not in Redivis version 1 either
(warehouse/redivis/release_v1.py, STORAGE_HELD), so a reader sent there finds nothing, and no figure of either page can be
had from a download. The page files, in the public repository, are where the figures are.

The first class shows the facts (passes on main). The second holds the words of the fix (fails on main).
"""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CONGESTION_TABLES = ["constraints_binding_hourly", "price_congestion_hourly", "constraints_binding_monthly", "price_congestion_monthly"]
CONDITIONS_HELD = ["eia930_ba_demand_hourly", "generation_outages_hourly", "constraints_binding_hourly", "grid_all_alerts"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def section(text, key):
    """The lines of a top-level list of live_set.yaml, from `key:` to the next top-level key."""
    m = re.search(rf"^{key}:\n(.*?)(?=^\S)", text, re.S | re.M)
    return m.group(1) if m else ""


class TheTablesAreNotOnRedivis(unittest.TestCase):
    def test_held_out_of_the_live_catalogue(self):
        hold = section(src("warehouse", "supabase", "live_set.yaml"), "catalogue_hold")
        for t in set(CONGESTION_TABLES + CONDITIONS_HELD):
            self.assertRegex(hold, rf"(?m)^\s+- {t}\s*$", t)
        review = section(src("warehouse", "supabase", "live_set.yaml"), "review_hold")
        self.assertIn("ercot_rtm_price_adders", review)

    def test_held_out_of_redivis_version_1(self):
        rel = src("warehouse", "redivis", "release_v1.py")
        block = rel[rel.index("# Session 9000 (chain 601, parts C to F)"):]
        block = block[:block.index("UNSETTLED_WHY")]
        for t in CONGESTION_TABLES + ["generation_outages_hourly", "grid_all_alerts"]:
            self.assertIn(f'"{t}"', block)
        self.assertIn("not on Redivis", block)
        self.assertIn('"eia930_ba_demand_hourly"', rel[rel.index('for _t in ("eia930_region_hourly"'):][:400])

    def test_the_shared_line_still_sends_other_pages_to_redivis(self):
        c = src("site", "components", "tool", "TableDownloads.tsx")
        self.assertIn("every table is on <a href={site.redivis.url}>Redivis</a> (version 1 pending release)", c)


class TheLineSaysWhereTheFiguresAre(unittest.TestCase):
    def test_the_component_takes_a_page_s_own_words_first(self):
        c = src("site", "components", "tool", "TableDownloads.tsx")
        self.assertIn("missing?: ReactNode", c)
        self.assertIn("const own = Boolean(missing) && !shown.length;", c)
        self.assertLess(c.index("{own ? ("), c.index("{!cat.ok ? ("))
        self.assertIn('<span data-not-held="nowhere">{missing}</span>', c)

    def test_congestion(self):
        p = src("site", "app", "congestion", "page.tsx")
        self.assertIn("<TableDownloads tables={F.tables} missing={DOWNLOAD_WORDS} />", p)
        self.assertIn("are in neither the site&apos;s live set nor Redivis", p)
        self.assertIn("https://github.com/SamuelEnrique/erw/blob/main/site/data/conditions/congestion.json", p)
        self.assertIn("so each list can be ranked again from the file", p)

    def test_conditions(self):
        p = src("site", "app", "conditions", "page.tsx")
        self.assertIn("<TableDownloads tables={TABLES} missing={DOWNLOAD_WORDS} />", p)
        self.assertIn("Four of this page&apos;s five tables", p)
        self.assertIn("is in Redivis version 1, not yet released", p)
        self.assertIn("https://github.com/SamuelEnrique/erw/tree/main/site/data/conditions", p)


if __name__ == "__main__":
    unittest.main()
