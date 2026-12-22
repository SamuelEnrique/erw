"""Chain 975 (session 31003): what a second reader checked stands through the assembly's own checks. No network, no model."""
import os
import re
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
import build as TB  # noqa: E402
import events as EV  # noqa: E402
import run as R  # noqa: E402
import store_run as ST  # noqa: E402

U = "https://www.example.com/news/one"
OK = {"by": "a second reader", "day": "2026-12-21"}


class Sources:
    """The run's own book of sources, without a run."""
    source, texts_of, source_list = TB.Researcher.source, TB.Researcher.texts_of, TB.Researcher.source_list

    def __init__(self):
        self.sources, self.erw = {}, []


class Claims(unittest.TestCase):
    def offered(self, **more):
        r = Sources()
        e = dict({"date": "2026-09-28", "what": "General Matter said it had filed its first licence application.", "kind": EV.KINDS[5], "rank": 1, "parties": "General Matter",
                  "sources": [{"url": U, "title": "News", "page_age": "", "passages": ["it has filed its first licence application"], "checked": OK, "retrieved": "2026-12-21"}]}, **more)
        import datetime as dt
        return r, EV.register(r, {"events": [e]}, today=dt.date(2026, 12, 21))

    def test_the_checked_date_of_an_event_is_found_though_its_passage_writes_none(self):
        r, got = self.offered()
        self.assertEqual(R.date_as_sourced(r, "2026-09-28", got[0]["ids"]), "2026-09-28")

    def test_an_unchecked_events_date_is_not(self):
        r = Sources()
        i = r.source(U, "News", "", "it has filed its first licence application")
        self.assertEqual(R.date_as_sourced(r, "2026-09-28", [i]), "")

    def test_a_month_alone_stays_a_month(self):
        r, got = self.offered(date="2026-07")
        self.assertEqual(R.date_as_sourced(r, "2026-07-14", got[0]["ids"]), "2026-07")

    def test_the_figure_of_a_checked_cell_stands(self):
        r = Sources()
        ST._register(r, {"pages": [U], "said": "a plant", "read": "2026-12-21"}, "t", "Alpha: runs a plant of 480 MW")
        i = r.sources[U]["id"]
        self.assertEqual(R.only_confirmed(r, "Alpha runs a plant of 480 MW.", [i], lambda *_: None, "t")[0], "Alpha runs a plant of 480 MW.")
        self.assertNotIn("490", R.only_confirmed(r, "Alpha runs a plant of 490 MW.", [i], lambda *_: None, "t")[0])

    def test_a_checked_page_may_hold_a_risks_figure_and_an_unknown_one_may_not(self):
        risk = [{"risk": "Demand", "how": "It fell to 5 million tonnes.", "sources": ["S1"]}]
        for checked, left in ((OK, 1), (None, 0)):
            got = R.figure_floor(risk, [], [], {"S1": {"url": "https://an-unknown-page.example/x", "checked": checked}}, lambda *_: None)[0]
            self.assertEqual(len(got), left)


class Lines(unittest.TestCase):
    def test_a_state_the_line_tells_already_is_not_told_twice(self):
        line = "DOE gave Fervo a conditional commitment of up to USD 4.8 billion; the loan is not closed and Fervo must meet conditions."
        self.assertTrue(R.says_it(line, "The loan is not closed: Fervo must meet conditions."))
        self.assertFalse(R.says_it(line, "On 3 February 2027 the court refused the appeal of the tribes."))

    def test_the_share_of_a_whole_is_computed_for_the_years_both_hold(self):
        got = R.shares_of({"points": [["2024-01-01", 46], ["2025-01-01", 93]]}, {"points": [["2024-01-01", 50], ["2025-01-01", 100]]})
        self.assertIn("2025-01-01: 93% (93.0%)", got)
        self.assertIn("2024-01-01: 92% (92.0%)", got)

    def test_a_ticker_of_another_countrys_exchange_is_kept(self):
        got = TB.incumbents_checked([{"name": "Peninsula Energy", "ticker": "ASX: PEN", "kind": "Uranium developer"}], lambda *_: None, sec={}, tickers={"PEN": "Penumbra Inc"})
        self.assertEqual(got[0]["ticker"], "ASX: PEN")
        got = TB.incumbents_checked([{"name": "Peninsula Energy", "ticker": "PEN", "kind": "Uranium developer"}], lambda *_: None, sec={}, tickers={"PEN": "Penumbra Inc"})
        self.assertEqual(got[0]["ticker"], "")

    def test_a_store_row_takes_its_kind_from_its_role(self):
        for role, kind in (("Runs California's grid and the Western markets", "Grid operator"), ("Nevada utility that buys geothermal power", "Utility"),
                           ("Holds 24.1% of Caturus, the builder of Commonwealth LNG", "Part owner"), ("Develops superhot geothermal power", "Developer"),
                           ("Mines uranium by in situ recovery in Wyoming", "Producer"), ("Sells power system simulation software", "Software maker"),
                           ("Reactor developer that has signed contracts", "Developer"), ("Something else", "Other company")):
            self.assertEqual(ST.kind_of(role), kind, role)

    def test_who_took_notes_a_loan_or_an_offering_is_said_and_a_private_round_is_not_guessed(self):
        gone = {"missing": "not_disclosed", "note": "n"}
        self.assertEqual(R.buyers_words({"kind": "Senior notes due 2036", "investors": gone})["investors"], "buyers of the notes, none named")
        self.assertEqual(R.buyers_words({"kind": "underwritten public offering of stock", "investors": "not disclosed"})["investors"], "buyers in a public offering")
        self.assertEqual(R.buyers_words({"kind": "share offering, estimated net proceeds", "investors": gone, "sources": ["S1"]})["investors"], "buyers in a public offering")
        self.assertEqual(R.buyers_words({"kind": "private share offering", "investors": gone, "sources": ["S1"]})["investors"], "not named")
        self.assertEqual(R.buyers_words({"kind": "Series A", "investors": gone})["investors"], gone)
        self.assertEqual(R.buyers_words({"kind": "Series A", "investors": gone, "sources": ["S1"]})["investors"], "not named")
        self.assertEqual(R.buyers_words({"kind": "sale of tax credits", "investors": gone, "sources": ["S1"]})["investors"], "buyers of the credits, none named")
        self.assertEqual(R.buyers_words({"kind": "term loan", "investors": "Alpha Bank"})["investors"], "Alpha Bank")

    def test_a_generation_series_keeps_its_measure_in_a_title_written_again(self):
        s = {"title": "geothermal (US net generation, geothermal, all sectors)", "freq": "P1Y", "unit": "x", "points": [["2023", 12.0], ["2024", 10.0], ["2025", 11.0]]}
        self.assertEqual(R.title_direction("Geothermal fell in 2025", s), "US net generation from geothermal rose in 2025")
        self.assertEqual(R.title_direction("Geothermal rose but stayed below its recent high", s), "Geothermal rose but stayed below its recent high")

    def test_the_capital_lead_is_written_from_the_rows(self):
        rows = [{"date": "2026-12-14", "company": "Alpha", "kind": "Private placement, first part closed, the rest commitments", "amount": "more than 150 million USD", "investors": "Fund A", "sources": ["S1"]},
                {"date": "2026-05", "company": "Beta", "kind": "Series A", "amount": "7 million USD", "investors": "Fund B", "sources": ["S2"]},
                {"date": "2026-03-17", "company": "Gamma", "kind": "letters of interest, no loan signed", "amount": "up to 4.2 billion USD", "investors": "Export-Import Bank", "sources": ["S3"]},
                {"date": "2026-01-05", "company": "Delta", "kind": "federal award", "amount": "900 million USD", "investors": "Department of Energy", "sources": ["S4"]}]
        got = R.lead_of_rows(rows, lambda *_: None)
        self.assertIn("The largest private round below is Alpha's: private placement, more than USD 150 million in December 2026, from Fund A.", got["text"])
        self.assertIn("The largest public award or loan below is Delta's: federal award, USD 900 million in January 2026", got["text"])
        self.assertNotIn("Gamma", got["text"])
        self.assertEqual(got["sources"], ["S1", "S4"])
        self.assertIsNone(R.lead_of_rows([], lambda *_: None))

    def test_a_line_takes_the_checked_day_of_the_event_it_tells(self):
        r = Sources()
        i = r.source(U, "t", "", "x")
        r.sources[U]["checked"] = True
        r.year_events = [{"date": "2026-03-24", "ids": [i], "what": "Arevon began construction of the Cormorant battery in Daly City."}]
        self.assertEqual(R.store_event(r, "Arevon began construction of its Cormorant battery.", "2026-03", [i]), "2026-03-24")
        self.assertEqual(R.store_event(r, "Another company sold a wind farm in Texas.", "2026-03", [i]), "")
        r.sources[U]["checked"] = False
        self.assertEqual(R.store_event(r, "Arevon began construction of its Cormorant battery.", "2026-03", [i]), "")

    def test_a_span_drawn_is_no_far_comparison(self):
        s = {"title": "x", "unit": "MWh", "freq": "P1M", "points": [["2025-11-01", 10.0], ["2026-11-01", 20.0]]}
        said = "Output was 20 MWh in November 2026, 100% more than a year before and the highest of any month from June 2014 to November 2026."
        self.assertEqual(R.long_span_lead(said, s, lambda *_: None, "t"), said)

    def test_a_passage_is_cut_at_a_word(self):
        r = Sources()
        r.source(U, "t", "", "word " * 200 + "agreement")
        line = r.source_list()
        self.assertTrue(line.endswith("word ..."), line[-20:])


if __name__ == "__main__":
    unittest.main()
