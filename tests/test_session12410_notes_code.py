"""Session 12410 (chain 805): three method notes said what the code no longer does; each now says what it does.

  ThesisSeries        docs/methods/thesis.md named FRED as a source of a trend's series; the code set FRED aside
                      under the license verdict (warehouse/thesis/series.py, FRED_SET_ASIDE, not in OUTSIDE)
  ScarceHours         docs/methods/datacenter_cost.md, "Will the power be there", stated the 95 percent tight hours as
                      the page's count; the page counts the hours at or above USD 1,000 per MWh over its last twelve
                      months (site/lib/datacenter/answers.ts SCARCITY_USD, scarcity), with California's notices beside
  CostOfPowerLead     docs/methods/cost_of_power.md described the flat load against the cheapest 80 percent of hours as
                      the page; it now opens by naming datacenter_cost as the page's current method

    python -m pytest -q tests/test_session12410_notes_code.py
"""
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DASH = chr(0x2014)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def flat(text):
    return " ".join(text.split())


def section(note, heading):
    """The text of a note from its heading to the next heading of the same level."""
    start = note.index(heading)
    nxt = note.find("\n## ", start + len(heading))
    return note[start:] if nxt < 0 else note[start:nxt]


class ThesisSeries(unittest.TestCase):
    def test_the_note_says_fred_is_set_aside_and_the_code_offers_no_fred_series(self):
        note = flat(src("docs", "methods", "thesis.md"))
        # the wrong rule, as it stood, is no longer stated as current
        self.assertNotIn("| Yes, since session 175 (10 October 2026) |", note)
        self.assertNotIn("A run asks the EIA and FRED for at most five series together", note)
        # what the code does: the ERW's own tables or the EIA's API, FRED set aside pending its written permission
        self.assertIn("**FRED is set aside.**", note)
        self.assertIn("A trend's series now comes from the ERW's own tables or from the EIA's API, and from nothing else", note)
        self.assertIn("set aside pending the Bank's written permission", note)
        self.assertIn("license_verdicts.csv", note)
        self.assertNotIn(DASH, note)
        # the code still holds what the note says: no FRED entry is offered, the eighteen wait aside
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
        import series as SR  # noqa: E402
        self.assertFalse([e for e in SR.OUTSIDE if e["source"] == "FRED"])
        self.assertEqual({e["source"] for e in SR.OUTSIDE}, {"EIA"})
        self.assertEqual(len(SR.FRED_SET_ASIDE), 18)
        self.assertIn("eighteen FRED entries", note)


class ScarceHours(unittest.TestCase):
    def test_the_note_counts_the_hours_at_usd_1000_as_the_code_does(self):
        note = src("docs", "methods", "datacenter_cost.md")
        there = flat(section(note, "## Will the power be there"))
        # the 95 percent rule is no longer stated, in bold, as the page's count
        self.assertNotIn("**An hour is counted tight when the grid's demand was at or above 95 percent of that year's highest hour.**", there)
        self.assertIn("In the download, not on the page (session 12410): an hour is counted tight", there)
        # what the page counts: the last twelve months, USD 1,000 per MWh, California's notices beside
        self.assertIn("**What the page counts** (session 12410).", there)
        self.assertIn("counts the hours of the page's last twelve months", there)
        self.assertIn("whose price at the region was at or above USD 1,000 per MWh", there)
        self.assertIn("California's emergency notices (`caiso_grid_emergencies`", there)
        self.assertIn("ERCOT's reserve adder at or above USD 100 per MWh", there)
        self.assertNotIn(DASH, note)
        # the code still holds the threshold and the window the note describes: the test fails if either changes
        ans = src("site", "lib", "datacenter", "answers.ts")
        self.assertIn("export const SCARCITY_USD = 1000;", ans)
        self.assertIn("export const ADDER_USD = 100;", ans)
        self.assertIn("months: string[], level = SCARCITY_USD): Scarcity {", ans)
        self.assertIn("if (v === null || v === undefined || v < level) continue;", ans)
        self.assertIn("const sc = scarcity(ruled.flat.prices, waysWeights, l12);", ans)
        self.assertIn('table_name: "eq.caiso_grid_emergencies"', ans)
        model = src("site", "app", "cost-of-power", "model.ts")
        self.assertIn("let l12 = lastTwelve(ms);", model)
        dc = src("site", "lib", "datacenter.ts")
        self.assertIn("export const NEAR = 0.95;", dc)
        self.assertIn("r.complete = r.held >= NEAR * r.due;", dc)
        # the 95 percent tight hours the note now places in the download: still the builder's rule and a download row
        self.assertRegex(src("warehouse", "derived", "datacenter_page.py"), r"(?m)^TIGHT = 0\.95\b")
        self.assertIn("hours_tight_${lastTight.y}", src("site", "app", "cost-of-power", "tables.csv", "route.ts"))
        self.assertNotIn("lastTight", src("site", "app", "cost-of-power", "page.tsx"))


class CostOfPowerLead(unittest.TestCase):
    def test_the_note_names_the_current_method_before_the_earlier_form(self):
        note = src("docs", "methods", "cost_of_power.md")
        top = flat(note[:note.index("## The hubs and the demand")])
        self.assertIn("**The page's current method is another note** (session 12410).", top)
        self.assertIn("[datacenter_cost](/data/methods/datacenter_cost)", top)
        for t in ("cost_of_power_monthly", "cost_of_power_hourly_profile", "cost_of_power_carbon"):
            self.assertIn(f"`{t}`", top)
        self.assertIn("an earlier form of the page", top)
        calc = flat(section(note, "## The calculator on `/cost-of-power`"))
        self.assertIn("The earlier form of the page (session 12410): this calculator is the page's view \"Grid by grid\"", calc)
        self.assertNotIn(DASH, note)
        # the Tables line stands as it was
        self.assertTrue(re.search(r"(?m)^Tables: `cost_of_power_hourly_profile`, `cost_of_power_carbon` Also: `cost_of_power_monthly`", note))
        # the code still holds what the lead says: the page opens on "Your load"; the 80 percent calculator is Grid by grid
        dc = src("site", "lib", "datacenter.ts")
        self.assertIn('view: q.view === "grids" ? "grids" : q.view === "allgrids" ? "allgrids" : "load"', dc)
        grids = src("site", "app", "cost-of-power", "GridsView.tsx")
        self.assertIn("Cheapest 80 percent of hours", grids)
        self.assertIn('x.view === "grids" ? <GridsView />', src("site", "app", "cost-of-power", "page.tsx"))


class CostOfPowerKeys(unittest.TestCase):
    """The note names the check keys the page and check-values.mjs use, not the older cop|flat and cop|cheap80."""

    def test_the_note_names_the_keys_the_code_uses(self):
        note = src("docs", "methods", "cost_of_power.md")
        script = src("site", "scripts", "check-values.mjs")
        grids = src("site", "app", "cost-of-power", "GridsView.tsx")
        for k in ("energy", "flat_price", "flat_cost", "cheap_price", "cheap_cost"):
            self.assertIn(f"`cop|{k}|...`", note, k)
            self.assertIn(f"cop|{k}|", grids, k)
        for k in ("flat_price", "flat_cost", "cheap_price", "cheap_cost", "energy"):
            self.assertIn(f'what === "{k}"', script, k)
        self.assertNotIn("(keys `cop|flat|...`", note)


if __name__ == "__main__":
    unittest.main()
