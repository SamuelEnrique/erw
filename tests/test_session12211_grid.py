"""Session 12211 (chain 800, hostile read G6 to G15): the Grid tool's words made true for a first-time reviewer.

Energy Research Warehouse (ERW). Samuel's word of 4 December 2026: the faults of the hostile read of the pages a
Stanford reviewer reaches (docs/reviews/scv-2026-12-04/hostile-read.md, section 6) are mended, each with a test. One
test per fault id, G6 to G15. Each reads source files; G9's also runs the holiday rule under node when node can strip
TypeScript types, and is skipped otherwise. No network, no model, no build, no data written.

    python -m unittest tests.test_session12211_grid -v
"""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DASHES = (chr(0x2014), chr(0x2013))
CHANGED = (
    ("site", "components", "grid", "NowView.tsx"),
    ("site", "components", "grid", "YourGrid.tsx"),
    ("site", "components", "grid", "Emissions.tsx"),
    ("site", "components", "grid", "NetworkView.tsx"),
    ("site", "components", "grid", "MapPrice.tsx"),
    ("site", "app", "grid", "page.tsx"),
    ("site", "app", "grid", "RegionTool.tsx"),
    ("site", "app", "network", "Network.tsx"),
    ("site", "app", "network", "NetworkGravity.tsx"),
    ("site", "lib", "holidays.ts"),
    ("docs", "grids", "spp.md"),
)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def grid(*parts):
    return src("site", "components", "grid", *parts)


class G6CaisoCleanCite(unittest.TestCase):
    def test_californias_cite_names_caisos_own_supply(self):
        y = grid("YourGrid.tsx")
        self.assertIn('note={g.entity === "eia930:CISO" && Date.parse(last.ts_utc) - 24 * H >= Date.parse(CAISO_JOIN)', y)
        self.assertIn("EIA's hourly CO2 estimates over CAISO's own supply (every source but imports, batteries net) for the power made here", y)
        # every other grid keeps EIA's own denominator
        self.assertIn(': "EIA\'s hourly CO2 estimates over EIA\'s net generation and demand, the latest 24 hours"} />', y)
        # the join's date is read from the site's one copy of it (tests/test_session78.py), never typed
        e = grid("Emissions.tsx")
        self.assertIn('import { CAISO_JOIN, caisoJoinDay, caisoRebuiltWords } from "@/lib/caisoJoin";', e)
        self.assertIn("California's intensity of generation from ${caisoJoinDay()} over CAISO's own supply, imports excluded", e)
        self.assertIn("California's intensity of generation from ${joinFirstMonth} over CAISO's own supply, imports excluded", e)
        self.assertIn("from {caisoJoinDay()} California&apos;s is over CAISO&apos;s own supply, imports excluded.", e)
        # the join the words describe: CAISO's own supply over every source but imports
        self.assertIn("every source of its supply but imports", src("warehouse", "derived", "caiso_join.py"))


class G7NewestHourHeld(unittest.TestCase):
    def test_the_hour_is_the_newest_the_read_holds_not_the_latest_eia_published(self):
        n = grid("NowView.tsx")
        self.assertNotIn("the latest EIA has published, {grid.slug", n)
        self.assertIn('<span data-demand-from="table">the newest hour of demand the daily table holds</span>', n)
        self.assertIn('<span data-demand-from="snapshot">the newest hour of demand in the hourly snapshot of EIA-930, as the Network tab reads it</span>', n)


class G8LatestWeekHeld(unittest.TestCase):
    def test_the_network_week_is_not_called_live(self):
        c = src("site", "app", "network", "Network.tsx")
        self.assertNotIn(">Live now</button>", c)
        self.assertIn('aria-pressed={view.key === "live"}>Latest week held</button>', c)
        self.assertIn('title: "The latest week held"', c)
        self.assertNotIn('title: "The live week"', c)
        v = grid("NetworkView.tsx")
        self.assertIn("The latest week held: refreshed {utc(snap.built)}.", v)
        self.assertNotIn("The live week: refreshed", v)
        g = src("site", "app", "network", "NetworkGravity.tsx")
        self.assertIn("Choose &quot;Latest week held&quot;", g)
        self.assertNotIn("Choose &quot;Live now&quot;", g)
        # the week's age stays computed from the snapshot under the chart
        self.assertIn("check={`net|lag|${shownHour}|${snap.built}`}", v)


class G9HolidayNamed(unittest.TestCase):
    def test_the_comparison_names_a_holiday(self):
        n = grid("NowView.tsx")
        self.assertIn('import { holidayOf } from "@/lib/holidays";', n)
        self.assertIn("const weekHoliday = dWeek ? holidayWords(dWeek.ts_utc, tz) : \"\";", n)
        self.assertIn("<span data-week-holiday={weekHoliday}>, which fell on {weekHoliday}</span>", n)
        self.assertIn('const h = holidayOf(ts, tz ?? "America/New_York");', n)
        y = grid("YourGrid.tsx")
        self.assertIn("The same hour a week earlier{sameHour && holidayOf(sameHour.ts_utc, g.tz) ?", y)
        h = src("site", "lib", "holidays.ts")
        for name in ("New Year's Day", "Memorial Day", "Independence Day", "Labor Day", "Thanksgiving Day", "the day after Thanksgiving", "Christmas Day"):
            self.assertIn(f'"{name}"', h)

    def test_the_rule_names_the_days_of_the_walk(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not on this machine")
        path = os.path.join(ROOT, "site", "lib", "holidays.ts").replace("\\", "/")
        script = (
            f"import('file:///{path.lstrip('/')}').then((m) => console.log(JSON.stringify(["
            "m.holidayOf('2026-11-26T23:00:00Z', 'America/New_York'),"
            "m.holidayOf('2026-11-27T23:00:00Z', 'America/Chicago'),"
            "m.holidayOf('2026-12-03T23:00:00Z', 'America/New_York'),"
            "m.holidayOf('2022-12-26T15:00:00Z', 'America/New_York'),"
            "m.holidayOf('2026-05-25T15:00:00Z', 'America/Los_Angeles')])))"
        )
        r = subprocess.run([node, "--experimental-strip-types", "--no-warnings", "-e", script], capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            self.skipTest(f"node cannot run TypeScript here: {r.stderr.strip()[:200]}")
        self.assertEqual(r.stdout.strip(), '["Thanksgiving Day","the day after Thanksgiving",null,"Christmas Day (observed)","Memorial Day"]')


class G10NeighboursAbroad(unittest.TestCase):
    def test_the_network_says_not_every_node_reports(self):
        v = grid("NetworkView.tsx")
        self.assertNotIn("balancing authorities that report to EIA-930", v)
        self.assertIn("The {snap.nodes.length} balancing authorities of EIA-930&apos;s network, the US ones that file the form and the operators in Canada and Mexico they trade with", v)
        p = src("site", "app", "grid", "page.tsx")
        self.assertNotIn("that report to EIA-930", p)
        self.assertIn("The balancing authorities in EIA-930, with their neighbours in Canada and Mexico, and the power they exchange, with this grid in view.", p)
        self.assertNotIn("that report to EIA-930", src("site", "app", "grid", "RegionTool.tsx"))


class G11InternalNotesHidden(unittest.TestCase):
    def test_decisions_blocks_are_not_drawn_for_a_reviewer(self):
        p = src("site", "app", "grid", "page.tsx")
        # session 12213: decided on the server (components/grid/InternalOnly.tsx), so the blocks are not in a reviewer's payload either
        self.assertIn('import { InternalOnly } from "@/components/grid/InternalOnly";', p)
        self.assertIn("<InternalOnly><Decisions /></InternalOnly>", p)
        r = src("site", "app", "grid", "RegionTool.tsx")
        self.assertIn("<InternalOnly><RegionDecisions region={region} /></InternalOnly>", r)
        m = grid("MapPrice.tsx")
        self.assertIn('import { NotForReviewer } from "./ReviewerSafe";', m)
        self.assertLess(m.index("<NotForReviewer>"), m.index('data-decisions="map-price"'))
        self.assertNotIn("(session 266: nothing stands in for it)", grid("NowView.tsx"))
        self.assertNotIn("percent (session 299; a straight line until then)", src("site", "app", "network", "NetworkGravity.tsx"))


class G12MixHourNamed(unittest.TestCase):
    def test_the_mix_heading_names_its_own_hour(self):
        n = grid("NowView.tsx")
        self.assertNotIn('title="The mix in that hour"', n)
        self.assertIn('title={total ? `The mix in the hour starting ${hourOf(total.ts_utc, tz)}` : "The mix in the latest hour held"}', n)


class G13NoDeadPointers(unittest.TestCase):
    def test_links_to_closed_pages_are_not_drawn_for_a_reviewer(self):
        self.assertNotIn("the curtailment tracker on this site", src("docs", "grids", "spp.md"))
        y = grid("YourGrid.tsx")
        self.assertIn('<InternalOnly><Link href="/datacenters" className="underline">All datacenters</Link>.</InternalOnly>', y)
        self.assertIn("<InternalOnly> <Link href=\"/digest\">The Energy Digest</Link> has every day&apos;s news.</InternalOnly>", y)
        self.assertIn('<InternalOnly><Related href="/grid" /></InternalOnly>', src("site", "app", "grid", "page.tsx"))
        self.assertIn('<InternalOnly><Related href="/grid" /></InternalOnly>', src("site", "app", "grid", "RegionTool.tsx"))
        # the three pages are closed to a reviewer, which is why the pointers go
        rv = src("site", "lib", "reviewer.ts")
        for closed in ('"/datacenters"', '"/digest"', '"/curtailment"'):
            self.assertNotIn(f"path: {closed}", rv)


class G14TotalApart(unittest.TestCase):
    def test_the_page_says_the_fuel_rows_need_not_add_to_the_total(self):
        n = grid("NowView.tsx")
        self.assertNotIn("MW generated in the hour starting", n)
        self.assertIn("MW of net generation EIA reports in all for the hour starting", n)
        self.assertIn("EIA reports each fuel apart from that total, so the fuel rows below can add to a little more or less than it.", n)
        self.assertIn('data-mix-total-apart="1"', n)


class G15CleanLead(unittest.TestCase):
    def test_the_clean_lead_does_not_say_now(self):
        p = src("site", "app", "grid", "page.tsx")
        self.assertNotIn("now and since 2018", p)
        self.assertIn('clean: "How much CO2 the power carries, in the latest hour EIA has estimated and since 2018, and how clean each hour is.",', p)


class NoDashes(unittest.TestCase):
    def test_no_em_or_en_dash_in_a_changed_file(self):
        for parts in CHANGED + (("tests", "test_session12211_grid.py"),):
            s = src(*parts)
            for d in DASHES:
                self.assertNotIn(d, s, os.path.join(*parts))


if __name__ == "__main__":
    unittest.main()
