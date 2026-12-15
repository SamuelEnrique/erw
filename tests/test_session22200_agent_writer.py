"""Session 22200 (chain 930, lab-desktop window 2): what the session's agent writer did that Thesis Builder's writer does
not, as changes of the writer's instructions and the assembly (docs/state/c930/part_c.md).

Energy Research Warehouse (ERW). No model call, no network: run.py is loaded by its path and only its functions that
need no model are called, or its source is read.
"""

import importlib.util
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")


def _run():
    spec = importlib.util.spec_from_file_location("thesis_run_22200", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)      # by its path: `import run` in one process with the whole suite returns another run.py
    return mod


R = _run()


class SourceLine(unittest.TestCase):
    def test_a_series_of_one_grid_names_that_grid(self):
        """C1, queue try 1: "CAISO, ERCOT and SPP" stood under requests withdrawn from CAISO's queue."""
        line = R.series_line({"source": "ERW", "url": "erw:iso_queue_snapshot_summary", "retrieved": "2026-11-06",
                              "id": "erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count"})
        self.assertEqual(line, "Source: CAISO, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.")
        line = R.series_line({"source": "ERW", "url": "erw:iso_queue_snapshot_summary", "retrieved": "2026-11-06",
                              "id": "erw:iso_queue_snapshot_summary|iso_queue:ercot|completed_count"})
        self.assertEqual(line, "Source: ERCOT, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.")

    def test_a_series_of_no_one_publisher_keeps_the_table_s_publishers(self):
        line = R.series_line({"source": "ERW", "url": "erw:interconnection_durations_summary", "retrieved": "2026-12-04"})
        self.assertEqual(line, "Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 4 December 2026.")


def _events():
    import sys
    spec = importlib.util.spec_from_file_location("thesis_events_22200", os.path.join(ROOT, "warehouse", "thesis", "events.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["thesis_events_22200"] = mod
    spec.loader.exec_module(mod)
    return mod


EV = _events()

LENDERS = ("Commonwealth LNG successfully secured sufficient commitments for project finance-style debt.\n"
           "The lending group includes: Abu Dhabi Commercial Bank PJSC; Banco Santander, S.A., New York Branch; Bank of America, N.A.; "
           "Barclays Bank PLC; and Wells Fargo Bank, N.A.\nKirkland & Ellis LLP served as legal counsel to Caturus.")


class Stand:
    """The part of the researcher register() writes to: its numbered sources."""

    def __init__(self):
        self.sources = {}

    def source(self, url, title="", page_age="", cited=None):
        s = self.sources.setdefault(url, {"id": f"S{len(self.sources) + 1}", "url": url, "title": title, "cited": [], "retrieved": ""})
        if cited and cited not in s["cited"]:
            s["cited"].append(cited)
        return s["id"]


class WhoPays(unittest.TestCase):
    """C7, LNG tries 9 and 10 (and curtailment, storage): investors and lenders "not disclosed" where the event's pages
    name them; the page of Commonwealth LNG's twenty banks was dropped as a source for not repeating the amount."""

    def test_the_line_that_names_who_pays(self):
        self.assertTrue(EV.payer_passage(LENDERS).startswith("The lending group includes: Abu Dhabi Commercial Bank PJSC;"))
        got = EV.payer_passage("Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, "
                               "Vitol and **Diameter Capital Partners agreed to invest")
        self.assertIn("led by BlackRock's Global Infrastructure Partners", got)
        self.assertNotIn("**", got)
        self.assertEqual(EV.payer_passage("The project reached a final investment decision. Lenders were pleased."), "")
        self.assertEqual(EV.payer_passage(""), "")

    def test_money_events_only(self):
        self.assertTrue(EV.money_event({"kind": "private round or project finance", "what": "x"}))
        self.assertTrue(EV.money_event({"kind": "other", "what": "It closed USD 9.75 billion in project financing."}))
        self.assertFalse(EV.money_event({"kind": "construction, first operation or restart step", "what": "Golden Pass shipped its first cargo."}))

    def test_a_page_that_names_the_lenders_is_a_source_and_its_words_reach_the_notes(self):
        release = "https://www.prnewswire.com/news-releases/caturus-announces-final-investment-decision-302773264.html"
        banks = "https://www.prnewswire.com/news-releases/commonwealth-lng-syndicate-of-leading-banks-302795906.html"
        store = {"events": [{"date": "2026-05-15", "rank": 1, "kind": "private round or project finance", "parties": "Caturus",
                             "what": "Caturus announced a final investment decision for Commonwealth LNG with closing of USD 9.75 billion in project financing.",
                             "sources": [{"url": release, "title": "Caturus announces FID", "passages": ["closing of $9.75 billion in project financing"]},
                                         {"url": banks, "title": "Commonwealth LNG attracts global syndicate of leading banks", "passages": []}]}]}
        r = Stand()
        import datetime as dt
        offered = EV.register(r, store, dt.date(2026, 12, 15), pages={banks: LENDERS})
        self.assertEqual(len(offered), 1)
        self.assertIn(banks, r.sources)      # kept for the names of who pays, though it does not repeat the amount
        self.assertTrue(r.sources[banks]["cited"][0].startswith("The lending group includes:"))
        self.assertTrue(offered[0]["payers"].startswith("The lending group includes:"))
        block = EV.notes_block(offered, store)
        self.assertIn("Who pays, in its page's words: \"The lending group includes: Abu Dhabi Commercial Bank PJSC;", block)

    def test_an_event_not_of_money_carries_no_payers(self):
        store = {"events": [{"date": "2026-04-22", "rank": 1, "kind": "construction, first operation or restart step", "parties": "Golden Pass",
                             "what": "Golden Pass LNG shipped its first cargo.",
                             "sources": [{"url": "https://www.eia.gov/todayinenergy/detail.php?id=67564", "title": "Golden Pass ships first cargo",
                                          "passages": ["Golden Pass, led by QatarEnergy, with ExxonMobil, shipped its first cargo"]}]}]}
        import datetime as dt
        offered = EV.register(Stand(), store, dt.date(2026, 12, 15))
        self.assertEqual(offered[0]["payers"], "")
        self.assertNotIn("Who pays", EV.notes_block(offered, store))


if __name__ == "__main__":
    unittest.main()
