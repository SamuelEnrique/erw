"""Session 12210 (chain 800, hostile read G1 to G5): the Grid tool shows a reviewer no battery section, prose or table.

Energy Research Warehouse (ERW). Samuel's word of 4 December 2026: batteries are out of the review, and no battery tool,
section or prose is shown to a reviewer. The Grid tool's views are drawn on the server and cached alike for everyone,
so what a reviewer must not see is wrapped in site/components/grid/ReviewerSafe.tsx, a client component that reads
useReviewer (components/Reviewer.tsx). The written layer (docs/grids/*.md) is rendered on the server for everyone, so
its battery sentences are rewritten for every reader. The stored Ask answers leave out any about batteries or storage.
No network, no model, no build: each test reads source files.

    python -m unittest tests.test_session12210_grid -v
"""

import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DASHES = (chr(0x2014), chr(0x2013))
BATTERY = re.compile(r"batter|storage", re.I)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def grid(*parts):
    return src("site", "components", "grid", *parts)


class TheWrapper(unittest.TestCase):
    def test_it_is_a_client_component_that_reads_the_reviewer_hook(self):
        s = grid("ReviewerSafe.tsx")
        self.assertTrue(s.startswith('"use client";'))
        self.assertIn('import { useReviewer } from "@/components/Reviewer";', s)
        self.assertIn("return useReviewer() && !internal;", s)
        self.assertIn("export function ReviewerSwitch(", s)
        self.assertIn("export function NotForReviewer(", s)


class G1BatteriesSection(unittest.TestCase):
    def test_the_batteries_section_is_not_drawn_for_a_reviewer(self):
        s = grid("YourGrid.tsx")
        # session 12213: the server components wrap in InternalOnly (decided on the server, absent from the payload), not ReviewerSafe
        self.assertIn('<InternalOnly><Section title="Batteries"', s)
        self.assertIn('import { InternalOnly } from "./InternalOnly";', s)
        self.assertNotIn("batteries take power in", s)

    def test_the_reliability_tables_have_no_battery_column_for_a_reviewer(self):
        s = grid("Reliability.tsx")
        self.assertIn('<InternalOnly><th className="py-1 pr-3 text-right">Batteries at the evening peak</th></InternalOnly>', s)
        self.assertIn("<InternalOnly><td ", s)
        # every visible battery word sits inside a wrapper: outside them, the file's markup names no battery
        outside = re.sub(r"<InternalOnly>.*?</InternalOnly>", "", s, flags=re.S)
        outside = re.sub(r"<InternalOnly otherwise=.*?</InternalOnly>", "", outside, flags=re.S)
        # and what a ReviewerSwitch draws for a reviewer names none
        self.assertIn('<InternalOnly otherwise={<> and the evening ramp (the rise from the 12:00 to 15:00 mean to the 17:00 to 21:00 peak).</>}>', s)
        self.assertIn('<InternalOnly otherwise=".">', s)
        self.assertIn("<InternalOnly otherwise={<Cite tables={[EMERGENCIES, DAILY]} note={`California ISO, Grid Emergencies History Report (${GEHR}); EIA-930`} />}>", s)
        markup = "\n".join(l for l in outside.splitlines() if not l.lstrip().startswith(("//", "{/*")) and "dailyVar(" not in l)
        self.assertIsNone(re.search(r"[Bb]atter", markup), re.search(r".{60}[Bb]atter.{40}", markup))

    def test_the_region_views_hide_their_battery_words(self):
        r = src("site", "app", "grid", "RegionTool.tsx")
        self.assertIn('<InternalOnly><li data-decision="storage">', r)
        self.assertNotIn("batteries charging", r)
        v = grid("RegionViews.tsx")
        self.assertIn("<InternalOnly otherwise={label(key)}><span title={battery}", v)


class G2WrittenLayer(unittest.TestCase):
    def test_the_grids_written_layer_names_no_battery(self):
        for slug in ("caiso", "ercot", "pjm", "spp", "miso", "nyiso", "isone"):
            md = src("docs", "grids", f"{slug}.md")
            self.assertIsNone(re.search(r"batter", md, re.I), slug)
            for d in DASHES:
                self.assertNotIn(d, md, slug)

    def test_the_rewritten_sentences_keep_their_paragraphs(self):
        caiso = src("docs", "grids", "caiso.md")
        self.assertIn("other sources must ramp up quickly. This evening ramp is when California's grid is usually tightest: the Reliability section on this page sets it beside each day's peak demand.", caiso)
        self.assertIn("Sunshine. California produces more solar electricity than any other state", caiso)
        ercot = src("docs", "grids", "ercot.md")
        self.assertIn("and is adding large amounts of solar, so the mix on this page changes a lot between a windy night and a sunny afternoon.", ercot)
        self.assertIn("the waiting list of new power plants and other projects asking to connect to the grid.", ercot)


class G3AskExamples(unittest.TestCase):
    def test_no_stored_answer_names_a_battery_or_storage(self):
        d = json.loads(src("site", "data", "grid_ask_examples.json"))
        for slug, g in d["grids"].items():
            for e in g["examples"]:
                self.assertIsNone(BATTERY.search(e["question"] + " " + e["answer"]), (slug, e["id"]))

    def test_caiso_keeps_five_and_the_battery_question_gave_way(self):
        d = json.loads(src("site", "data", "grid_ask_examples.json"))
        ids = [e["id"] for e in d["grids"]["caiso"]["examples"]]
        self.assertEqual(len(ids), 5)
        self.assertNotIn("s302:q14", ids)
        self.assertIn("s267:q13", ids)   # "How much solar did CAISO curtail in total in 2024, in MWh?"

    def test_the_builder_holds_the_rule(self):
        b = src("site", "scripts", "build-grid-ask-examples.mjs")
        self.assertIn("export const NOT_SHOWN = { question: /batter|storage/i, answer: /batter|storage/i };", b)
        self.assertIn("if (namesBatteries(q))", b)


class G4LicenseLine(unittest.TestCase):
    def test_the_reviewers_line_names_no_battery_or_storage_table(self):
        p = src("site", "app", "grid", "page.tsx")
        self.assertIn("const NOT_FOR_REVIEWER_TABLE = /batter|storage/;", p)
        # chain 800 (the Grid's look B, session 13041): the line moved into a Fold at the foot; the reviewer's list is still forReviewer's
        self.assertIn("<InternalOnly otherwise={<Fold label=\"Tables and licenses\" value={`${new Set(forReviewer(GRID_VIEW_TABLES[view])).size} tables`}><TableLicenses tables={forReviewer(GRID_VIEW_TABLES[view])} /></Fold>}>", p)
        r = src("site", "app", "grid", "RegionTool.tsx")
        self.assertIn('<TableLicenses tables={tables.filter((t) => !/batter|storage/.test(t))} /></Fold>}>', r)

    def test_the_filter_leaves_every_view_some_tables_and_none_of_batteries(self):
        t = src("site", "lib", "gridtables.ts")
        names = set(re.findall(r'"([a-z0-9_]+)"', t))
        battery = {n for n in names if re.search(r"batter|storage", n)}
        self.assertTrue({"caiso_battery_storage", "storage_capacity", "storage_daily_cycle", "eia930_all_storage"} <= battery)
        self.assertTrue(names - battery)

    def test_the_network_source_line_leaves_out_the_battery_tables_for_a_reviewer(self):
        n = grid("NetworkView.tsx")
        self.assertIn('<InternalOnly otherwise={sourceLine(NET_TABLES.filter((t) => t !== "eia930_all_storage" && t !== "caiso_battery_storage"))}>{sourceLine(NET_TABLES)}</InternalOnly>', n)
        self.assertEqual(n.count("<SourceLine "), 1)


class G5NetworkNotes(unittest.TestCase):
    def test_the_story_notes_keep_their_battery_words_apart(self):
        s = src("site", "app", "network", "Network.tsx")
        self.assertIn("batteryNote: `Batteries reported for this period:", s)
        self.assertIn('batteryNote: "Batteries are not held by day.",', s)
        self.assertIn("{view.batteryNote && !reviewer ? <> {view.batteryNote}</> : null}", s)
        self.assertIn("batteryNote: passed", s)
        self.assertNotIn("Demand and batteries are not held by day", s)
        # no note: line of a view names a battery
        for line in s.splitlines():
            if re.match(r"\s*note: ", line):
                self.assertIsNone(re.search(r"[Bb]atter", line), line[:120])

    def test_the_maps_decisions_leave_out_the_batteries_day_for_a_reviewer(self):
        m = src("site", "app", "network", "MapDecisions.tsx")
        self.assertIn("const shown = useReviewerView() ? forReviewer(MAP_DECISIONS) : MAP_DECISIONS;", m)


class NoDashes(unittest.TestCase):
    def test_none_in_what_the_session_wrote(self):
        for parts in (("site", "components", "grid", "ReviewerSafe.tsx"), ("site", "components", "grid", "YourGrid.tsx"),
                      ("site", "components", "grid", "Reliability.tsx"), ("site", "components", "grid", "NetworkView.tsx"),
                      ("site", "components", "grid", "RegionViews.tsx"), ("site", "app", "grid", "page.tsx"), ("site", "app", "grid", "RegionTool.tsx"),
                      ("site", "app", "network", "Network.tsx"), ("site", "app", "network", "MapDecisions.tsx"),
                      ("site", "scripts", "build-grid-ask-examples.mjs"), ("site", "data", "grid_ask_examples.json"), ("tests", "test_session12210_grid.py")):
            s = src(*parts)
            for d in DASHES:
                self.assertNotIn(d, s, "/".join(parts))


if __name__ == "__main__":
    unittest.main()
