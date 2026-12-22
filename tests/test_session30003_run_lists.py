"""Session 30003 (chain 970): the niche's two lists in a run (warehouse/thesis/run_lists.py): the list is found by the
niche's own words, its lines head the notes the writer reads with each page a source of the run, a page's words are a
passage only where they are the page's, and the finished report is held against the lists in the run's log. The run here
is session 169's stand-in: no model, no network, nothing written."""

import copy
import importlib.util
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load(name, *parts):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *parts))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


T = _load("session169_for_30003", "tests", "test_session169.py")
R, RL = T.R, T.R.rl


class Sources:
    """The run's own source function, on a run that asks nothing."""

    def __init__(self):
        self.sources = {}

    source = R.tb.Researcher.source


class TheList(unittest.TestCase):
    def test_every_list_is_found_by_its_niche_and_no_other_is(self):
        keys = [f[:-5] for f in os.listdir(RL.cl.LISTS) if f.endswith(".json") and "companies" in RL.cl.load(f[:-5])]      # the folder also holds a hand-written file
        self.assertGreaterEqual(len(keys), 9)
        for k in keys:
            niche = RL.cl.load(k)["niche"]
            self.assertEqual(RL.list_for(niche)["key"], k)
            self.assertEqual(RL.list_for(niche.upper() + " ")["key"], k)
        self.assertIsNone(RL.list_for("Geothermal mapping and sensing"))
        self.assertIsNone(RL.list_for(""))

    def test_a_list_named_or_refused(self):
        self.assertEqual(RL.list_for("any words", "lng")["key"], "lng")
        self.assertIsNone(RL.list_for(RL.cl.load("lng")["niche"], "none"))
        with self.assertRaises(ValueError):
            RL.list_for("any words", "nosuchkey")


class TheBlock(unittest.TestCase):
    def test_each_page_is_a_source_and_a_reports_words_are_no_passage(self):
        r, lst = Sources(), RL.cl.load("lng")
        block = RL.companies_block(r, lst)
        self.assertNotIn("http", block)
        self.assertTrue(r.sources)
        firsthand = {u for c in lst["companies"] + lst["plants"] for k in RL.CELLS for cell in [c.get(k)] if RL.cl.filled(cell) and cell.get("checked") for u in cell["pages"]}
        for u, s in r.sources.items():
            self.assertEqual(bool(s["cited"]), u in firsthand, u)
        for c in lst["companies"]:
            self.assertIn(f"- {c['name']} | ", block)

    def test_a_first_hand_cells_words_are_its_pages_passage(self):
        r, lst = Sources(), copy.deepcopy(RL.cl.load("queue"))
        cell = lst["companies"][0]["status"]
        page = "https://example.org/own-page"
        cell.update(pages=[page], said="The page's own words.", read="2026-12-21", publisher="Test", checked={"by": "reader", "day": "2026-12-21"})
        block = RL.companies_block(r, lst)
        self.assertEqual(r.sources[page]["cited"], ["The page's own words."])
        self.assertIn(f"{r.sources[page]['id']}", block)

    def test_no_list_no_block(self):
        self.assertEqual(RL.companies_block(Sources(), None), "")


class TheRun(unittest.TestCase):
    def run_it(self, **kw):
        case = T.MarketRun("test_a_trend_is_drawn_only_with_a_real_series")
        case.setUp()
        notes, lines = [], []
        try:
            r = T.FakeR(case.client)
            asked = r.structure
            r.structure = lambda what, system, text, schema, model=None: (notes.append((what, str(system) + str(text))), asked(what, system, text, schema, model))[1]
            report = R.execute_market(r, "20261221T220000Z-test01", "Geothermal mapping and sensing", "", "US", lines.append, **kw)[0]
        finally:
            case.tearDown()
        return notes, lines, report

    def test_a_named_list_heads_the_notes_and_a_run_without_one_is_as_before(self):
        notes, lines, _ = self.run_it(companies_from="queue")
        first = RL.cl.load("queue")["companies"][0]["name"]
        self.assertTrue(any(f"- {first} | " in text for _, text in notes))
        self.assertTrue(any("the niche's companies" in x for x in lines))
        notes, lines, _ = self.run_it()
        self.assertFalse(any(f"- {first} | " in text for _, text in notes))
        self.assertFalse(any("the niche's companies" in x for x in lines))

    def test_the_finished_report_is_held_against_the_lists_in_the_log(self):
        report, lines = self.run_it()[2], []
        RL.after(report, "Geothermal mapping and sensing", "a/state.json", lines.append)
        self.assertEqual(lines, [])                                                  # a niche with no list
        RL.after(report, "US LNG export terminals", "a/state.json", lines.append)
        text = "\n".join(lines)
        self.assertIn("absent: ", text)
        self.assertIn("The year: the list holds", text)
        RL.after(report, "x", "a/state.json", lines.append, named="nosuchkey")       # told, and the paid run goes on
        self.assertIn("was not held against", lines[-1])


if __name__ == "__main__":
    unittest.main()
