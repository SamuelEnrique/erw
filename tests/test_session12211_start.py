"""Session 12211 (chain 800, the hostile read of 4 December 2026, docs/reviews/scv-2026-12-04/hostile-read.md): the
start page's doors name what a reviewer actually sees and can press (S11, S12, S16 and the other steps checked against
their pages), and one line under the doors says when the reviewer link stops working and the Ask and Thesis Builder
caps, read from site/lib/reviewer.ts, never typed (P10). Read from the source files. Energy Research Warehouse (ERW).
No request, no model call."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def steps_of(door_id):
    """The three steps of one door in site/lib/start.ts, as written."""
    lib = src("site", "lib", "start.ts")
    m = re.search(r'id: "' + door_id + r'".*?steps: \[(.*?)\],', lib, flags=re.S)
    return re.findall(r'"([^"]+)"', m.group(1))


class Research(unittest.TestCase):
    def test_s11_the_steps_name_what_research_shows(self):
        steps = steps_of("research")
        self.assertEqual(steps, ["Under Findings library, choose a card in the Card index.", "Read its chart and the figures under it.",
                                 "Under Downloads, take its data (CSV), Python or Stata do-file; a file not held says so."])
        self.assertNotIn("newest finding", " ".join(steps))
        page = src("site", "app", "research", "page.tsx")
        self.assertIn('<ToolSection title="Findings library" id="library">', page)
        # the library is drawn outside the internal view; This week's chart is inside it, so no step names it
        self.assertLess(page.index('title="Findings library"'), page.index("<InternalOnly>"))
        self.assertGreater(page.index("This week&apos;s chart"), page.index("<InternalOnly>"))
        lib = src("site", "components", "research", "Library.tsx")
        self.assertIn("Card index, {shown.length} of {items.length}", lib)
        card = src("site", "components", "analysis", "FindingCard.tsx")
        for words in ("Downloads:", ">data (CSV)</a>", ">Python</a>", ">Stata do-file</a>", "data (CSV): not held", "Python: not held", "Stata do-file: not held"):
            self.assertIn(words, card)


class Datacenters(unittest.TestCase):
    def test_s12_sorting_acts_after_show(self):
        steps = steps_of("datacenters")
        self.assertEqual(steps[2], "Open All grids, then Sort and filter; choose Sort by and press Show.")
        self.assertNotIn("sort by a column", " ".join(steps))
        form = src("site", "app", "cost-of-power", "AllGridsForm.tsx")
        self.assertIn(">Sort and filter</summary>", form)
        self.assertIn('<span className="text-sm">Sort by</span>', form)
        self.assertIn('data-allgrids-show="1">Show</button>', form)
        # the sort is read from the form only when it is sent (onSubmit), not when the select changes
        sort_select = re.search(r'<select name="sort"[^>]*>', form).group(0)
        self.assertNotIn("onChange", sort_select)
        page = src("site", "app", "cost-of-power", "page.tsx")
        # chain 800, session 13000 (look B, Samuel's choice of 5 December 2026): the views are ViewTabs (components/look)
        self.assertIn('{ key: "allgrids", label: "All grids", href: hrefOf(x, { view: "allgrids" }) },', page)
        load = src("site", "app", "cost-of-power", "LoadForm.tsx")
        self.assertIn(">How it runs</legend>", load)
        self.assertIn(">Show</button>", load)
        # chain 1010, SIT-04: the flexible choices say what the load does ("may turn off in ..., chosen the day before")
        self.assertIn('"Flexible: may turn off in', src("site", "lib", "datacenter.ts"))


class About(unittest.TestCase):
    def test_s16_the_link_is_named_as_it_reads(self):
        steps = steps_of("about")
        self.assertEqual(steps[1], "Under How data gets in, open Every table and source.")
        self.assertNotIn("Data and methods", " ".join(steps))
        about = src("site", "app", "about", "page.tsx")
        self.assertIn('<Link href="/data">Every table and source</Link>', about)
        self.assertIn(">How data gets in</h2>", about)
        # the step after it is on /data: the Tables section and its Source report column
        self.assertEqual(steps[2], "Under Tables, pick a table and read its source report.")
        data = src("site", "app", "data", "page.tsx")
        self.assertIn('<Section title="Tables" id="coverage"', data)
        self.assertIn(">Source report</th>", data)


class Limits(unittest.TestCase):
    def test_p10_the_end_and_the_caps_are_read_never_typed(self):
        lib = src("site", "lib", "start.ts")
        line = re.search(r"export const REVIEW_LIMITS = `(.*?)`;", lib).group(1)
        # session 13070 (laptop audit LA5): Thesis Builder's cap is read through thesisRuns (lib/thesis/runwords.ts), the
        # Run box's own words, from the same constant; no longer the constant alone with "runs a day" typed after it
        # session 14000 (review page question 13): Ask's count is askReviewDay(), the smaller of the address's daily count
        # the server reads (lib/chat/limits.ts) and the link's (ASK_QUESTIONS_PER_TOKEN_DAY); tests.test_session14000_ask_limit
        # session 14100 (Samuel's ruling B1 of 6 December 2026): a reviewer cannot start a Thesis run, so the line names
        # no Thesis runs
        for name in ("${new Date(EXPIRES)", "${askReviewDay()}"):
            self.assertIn(name, line)
        self.assertNotIn("Thesis", line)
        self.assertNotIn("import { thesisRuns }", lib)
        self.assertIn('import { ASK_QUESTIONS_PER_TOKEN_DAY, EXPIRES } from "@/lib/reviewer";', lib)
        # no figure typed into the line: the only digits are none
        words = re.sub(r"\$\{.*?\}", "", line.replace('"numeric"', ""))
        self.assertIsNone(re.search(r"\d", words), words)
        self.assertIn('timeZone: "UTC"', line)
        self.assertIn("(UTC)", line)
        # the constants the line reads, as lib/reviewer.ts holds them and lib/reviewercap.ts counts them a day
        rv = src("site", "lib", "reviewer.ts")
        self.assertRegex(rv, r'export const EXPIRES = "\d{4}-\d{2}-\d{2}T23:59:59Z";')
        cap = src("site", "lib", "reviewercap.ts")
        self.assertIn("WINDOW_S: Record<Kind, number> = { ask: 86_400, thesis: 86_400 }", cap)
        self.assertIn("a day", line)
        page = src("site", "app", "start", "page.tsx")
        self.assertIn('data-start-limits="1">{REVIEW_LIMITS}</p>', page)
        # drawn under the doors, after the four counts
        # session 13030 (look B, Samuel's choice of 5 December 2026): the doors are drawn as two wide ones and a ruled
        # list of the rest (wide.map, rest.map, both filtered from DOORS), no longer by one DOORS.map; the line follows the last
        # session 14000 (the mockup "Start"): the line closes the page, after the tools' table and the doors' steps
        # session 14100 (ruling B1): the doors are drawn by doorsFor, whose Thesis steps follow the reviewer's showcase
        self.assertGreater(page.index("{REVIEW_LIMITS}</p>"), page.index("doorsFor(showcaseFor(true).length).map"))
        self.assertGreater(page.index("doorsFor(showcaseFor(true).length).map"), page.index('data-start-tools="1"'))


class OtherDoors(unittest.TestCase):
    def test_ask_names_its_box_its_button_and_its_table_column(self):
        steps = steps_of("ask")
        self.assertEqual(steps[0], "Under Your question, type a question about US power or gas and press Ask.")
        self.assertEqual(steps[2], "Under Table, open a table it cites.")
        w = src("site", "app", "ask", "AskWarehouse.tsx")
        self.assertIn('className="block font-serif text-xl font-semibold text-ink">Your question</label>', w)   # session 14000 (look B): the panel's name, in the serif
        self.assertIn('"Ask"}', w)
        self.assertIn('font-normal">Table</th>', w)

    def test_thesis_names_its_references_tab(self):
        steps = steps_of("thesis")
        # session 14100 (Samuel's ruling B1 of 6 December 2026): a reviewer reads the finished reports; Run is off
        self.assertEqual(steps[0], "Open one of the finished reports.")
        self.assertEqual(steps[1], "Read it tab by tab, with its charts and References.")
        self.assertNotIn("Press Run", " ".join(steps))
        # with no finished report in a reviewer's showcase, no step sends the reader to one (lib/start.ts doorsFor)
        lib = src("site", "lib", "start.ts")
        self.assertIn('return DOORS.map((d) => (d.id === "thesis" && reports === 0 ? { ...d, steps: THESIS_STEPS_NONE } : d));', lib)
        none = re.search(r"export const THESIS_STEPS_NONE: \[string, string, string\] = \[(.*?)\];", lib).group(1)
        self.assertNotIn("report", none.split(",")[0].replace("builds a report", ""))
        self.assertNotIn("finished", none)
        self.assertIn('{ id: "references", label: "References" }', src("site", "lib", "thesis", "view.ts"))
        self.assertIn('export const NICHE_LABEL = "Niche:', src("site", "lib", "thesis", "niche.ts"))
        self.assertIn('{busy ? "Sending" : "Run"}', src("site", "components", "thesis", "RunForm.tsx"))

    def test_grid_steps_match_the_tool(self):
        steps = steps_of("grid")
        self.assertEqual(steps, ["Under Grid, choose ERCOT.", "Open the Network tab, pick a day since 2019 and press Play.", "Click a grid on the network to see who supplies it."])
        self.assertIn('["network", "Network"]', src("site", "lib", "gridtool.ts"))
        net = src("site", "app", "network", "Network.tsx")
        self.assertIn("A day since {v3.index.first.slice(0, 4)}:", net)
        self.assertIn('{playing ? "Pause" : "Play"}', net)
        self.assertIn('"first": "2019-', src("site", "public", "network", "daily_index.json"))

    def test_no_dash_in_the_files_written(self):
        for parts in (("site", "lib", "start.ts"), ("site", "app", "start", "page.tsx"), ("tests", "test_session12211_start.py")):
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


if __name__ == "__main__":
    unittest.main()
