"""Session 15201 (chain 825, part A3): Thesis Builder's checks mended after the verdicts of 6 December 2026.

Energy Research Warehouse (ERW). No model call, no network: each check is run on text and series written for the test.
  - a count's change is written as a number of things, never a percent, from the series' own values;
  - a measure's percent change from a year the series holds is the series' own change;
  - a drawn trend's title that says a rise over a series that did not rise is written again from the series;
  - a count is told by what it counts ("95 operating reactors in 2026" over a series of 94 is set to 94);
  - a round's lead investors are read from the cited sentence that names the company and holds its amount;
  - a corrected copy of a table (THESIS_TABLE_OVER) is read in place of the warehouse's own;
  - batteries are back (Samuel's word of 10 December): the battery fleet is offered as a series.
"""

import importlib.util
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load(name, *parts):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *parts))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


T = _load("erw_test_session169_for_15201", "tests", "test_session169.py")
R = T.R
SR = R.sr
LOG = []
log = LOG.append

REACTORS = {"unit": "count", "title": "reactors operating at the year's end, United States", "freq": "P1Y",
            "points": [("2021-01-01", 93.0), ("2024-01-01", 94.0), ("2025-01-01", 94.0), ("2026-01-01", 94.0)]}
CAPACITY = {"unit": "MW", "title": "nuclear capacity, United States", "freq": "P1Y",
            "points": [("2024-01-01", 99132.8), ("2025-01-01", 99219.8), ("2026-01-01", 99285.5)]}


def researcher(*pages):
    r = T.FakeR(None)
    for url, title, cited in pages:
        r.source(url, title, cited=cited)
    return r


class Counts(unittest.TestCase):
    def setUp(self):
        del LOG[:]

    def test_a_count_changes_by_a_number_from_the_series_own_values(self):
        t = "The fleet counted 94 operating reactors in 2026, up 1% (1.1%) from 94 in 2025 and up 1.1% from 94 in 2021."
        t = R.re.sub(r"(?<![\d.])\d+% \((\d+(?:\.\d+)?%)\)", r"\1", t)
        out = R.count_changes(t, REACTORS, log, "trend 2 fact")
        self.assertEqual(out, "The fleet counted 94 operating reactors in 2026, the same as the 94 of 2025 and one more than the 93 of 2021.")

    def test_a_percent_change_is_the_series_own(self):
        out = R.count_changes("Nuclear capacity was 99,286 MW in 2026, up 0.9% from 99,220 MW in 2025.", CAPACITY, log, "trend 1 fact")
        self.assertEqual(out, "Nuclear capacity was 99,286 MW in 2026, up 0.1% from 99,220 MW in 2025.")

    def test_a_count_is_told_by_what_it_counts(self):
        out = R.series_checked("The U.S. reactor fleet counted 95 operating reactors in 2026.", REACTORS, log, "trend 2 fact")
        self.assertEqual(out, "The U.S. reactor fleet counted 94 operating reactors in 2026.")


class Titles(unittest.TestCase):
    def test_a_rise_over_a_level_series_is_written_again(self):
        self.assertEqual(R.title_direction("Count of operating U.S. reactors ticks up from its low", REACTORS, log, "trend 2 title"),
                         "Reactors operating at the year's end did not change in 2026")      # chain 845: was "held level in 2026"

    def test_a_title_that_agrees_with_its_series_stays(self):
        self.assertEqual(R.title_direction("Nuclear capacity edges up", CAPACITY, log, "t"), "Nuclear capacity edges up")
        self.assertEqual(R.title_direction("The fleet in numbers", REACTORS, log, "t"), "The fleet in numbers")


class Investors(unittest.TestCase):
    def test_the_lead_is_read_from_the_sentence_that_names_the_company_and_its_amount(self):
        r = researcher(("https://test.invalid/aalo", "A release written for the test",
                        "Aalo Atomics today announced a $100 million Series B financing led by Valor Equity Partners, with participation from others."))
        self.assertEqual(R.lead_from_page(r, "Aalo Atomics", "100", ["S1"]), ("Valor Equity Partners", "S1"))

    def test_no_lead_without_the_amount_in_the_sentence(self):
        r = researcher(("https://test.invalid/x", "A page written for the test", "Aalo Atomics is led by its founder Matt Loszak."))
        self.assertEqual(R.lead_from_page(r, "Aalo Atomics", "100", ["S1"]), ("", ""))


class Cuts(unittest.TestCase):
    def test_a_sentence_that_leans_on_a_cut_one_goes_with_it(self):
        r = researcher(("https://test.invalid/n", "A page written for the test", "Reviews are set by the Commission."))
        text, n = R.only_confirmed(r, "Staff expect over 30 applications against targets of 6 and 9 months. Reviews that run past those targets would push capacity later.",
                                   ["S1"], log, "risk")
        self.assertEqual((text, n), ("", 2))

    def test_a_sentence_after_a_kept_one_stays(self):
        r = researcher(("https://test.invalid/n", "A page written for the test", "Staff expect over 30 applications."))
        text, _ = R.only_confirmed(r, "Staff expect over 30 applications. Reviews that run past those targets would push capacity later.", ["S1"], log, "risk")
        self.assertEqual(text, "Staff expect over 30 applications. Reviews that run past those targets would push capacity later.")

    def test_a_closing_size_no_source_holds_is_cut_and_the_event_stays(self):
        r = researcher(("https://test.invalid/v", "A page written for the test", "DOE announced a conditional commitment of up to $4.2 billion to Vistra."))
        text, n = R.only_confirmed(r, "DOE announced a conditional commitment of up to USD 4.2 billion to Vistra for uprates at three plants that would add 433 MW.",
                                   ["S1"], log, "last twelve months")
        self.assertEqual((text, n), ("DOE announced a conditional commitment of up to USD 4.2 billion to Vistra for uprates at three plants.", 0))
        text, _ = R.only_confirmed(r, "The program aims high, which aims for 2.5 GW by 2027.", ["S1"], log, "t")
        self.assertEqual(text, "")      # what is left is too short to stand: the sentence is cut

    def test_the_largest_over_a_larger_amount_is_written_among(self):
        fact = {"text": "The largest public money is a federal loan of up to USD 5 billion. Next come two loans.", "sources": ["S1"]}
        changed = [{"date": "2026-02", "text": {"text": "DOE closed a USD 26.5 billion federal loan package.", "sources": []}}]
        got = R.largest_checked(fact, [], changed, log)
        self.assertEqual(got["text"], "Among the public money is a federal loan of up to USD 5 billion. Next come two loans.")


class Tables(unittest.TestCase):
    def test_a_corrected_copy_is_read_in_place_of_the_warehouse_table(self):
        with tempfile.TemporaryDirectory() as main, tempfile.TemporaryDirectory() as over:
            head = "# a table written for the test\nentity,variable,ts_utc,value,unit\n"
            with open(os.path.join(main, "t_test.csv"), "w", encoding="utf-8") as f:
                f.write(head + "".join(f"e:us,v,{y}-01-01T00:00:00Z,95,count\n" for y in range(2018, 2027)))
            with open(os.path.join(over, "t_test.csv"), "w", encoding="utf-8") as f:
                f.write(head + "".join(f"e:us,v,{y}-01-01T00:00:00Z,94,count\n" for y in range(2018, 2027)))
            entry = {"id": "erw:t_test|e:us|v", "source": "ERW", "table": "t_test", "entity": "e:us", "variable": "v", "unit": "count",
                     "freq": "P1Y", "title": "a test count"}
            old = os.environ.get("THESIS_TABLE_OVER")
            try:
                os.environ["THESIS_TABLE_OVER"] = over
                s = SR.pull(entry, SR.Count(None), main, log)
                self.assertEqual(s["points"][-1][1], 94.0)
                os.environ["THESIS_TABLE_OVER"] = ""
                s = SR.pull(entry, SR.Count(None), main, log)
                self.assertEqual(s["points"][-1][1], 95.0)
            finally:
                if old is None:
                    os.environ.pop("THESIS_TABLE_OVER", None)
                else:
                    os.environ["THESIS_TABLE_OVER"] = old

    def test_the_nrc_uprates_are_drawn_in_total_by_each_years_end(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = ["event_id,event_date,event_type,status,x_uprate_mwt",
                    "nrc:uprate:1,2018-05-01,power_uprate,approved,100", "nrc:uprate:2,2018-09-01,power_uprate,approved,50",
                    "nrc:uprate:3,2020-03-01,power_uprate,approved,25", "nrc:renewal:x,2021-01-01,license_renewal,issued,",
                    "nrc:uprate:4,2021-06-01,power_uprate,withdrawn,999"]
            with open(os.path.join(tmp, "nrc_license_actions.csv"), "w", encoding="utf-8") as f:
                f.write("# a table written for the test\n# Retrieved: 20261023T205539Z (UTC)\n" + "\n".join(rows) + "\n")
            old = os.environ.pop("THESIS_TABLE_OVER", None)
            try:
                mwt = SR.pull(SR.EVENT_SERIES[0], SR.Count(None), tmp, log)
                n = SR.pull(SR.EVENT_SERIES[1], SR.Count(None), tmp, log)
            finally:
                if old is not None:
                    os.environ["THESIS_TABLE_OVER"] = old
        self.assertEqual(mwt["points"][:3], [["2018-01-01", 150.0], ["2019-01-01", 150.0], ["2020-01-01", 175.0]])
        self.assertEqual(mwt["points"][-1][1], 175.0)      # a withdrawn application and a renewal add nothing
        self.assertEqual(n["points"][2], ["2020-01-01", 3.0])
        self.assertEqual(mwt["retrieved"], "2026-10-23")
        self.assertLess(int(mwt["points"][-1][0][:4]), int(SR.dt.datetime.now(SR.dt.timezone.utc).strftime("%Y")))      # an ended year

    def test_batteries_are_back_and_the_battery_fleet_is_offered(self):
        self.assertTrue(R.BATTERIES_SHOWN)
        self.assertIn("battery_operating_mw", SR.DERIVED_OK["storage_buildout_monthly"])
        self.assertNotIn("battery_planned_mw", SR.DERIVED_OK["storage_buildout_monthly"])      # a developer's dates are not observations
        self.assertNotIn("on_median_years_to_operation", SR.DERIVED_OK["interconnection_queue_summary"])      # row 58, until it lands


class LongSpanLead(unittest.TestCase):
    """Chain 825, the laptop's row FV2: a 28-year percent change is not a report's lead; the five-year change is."""
    QUEUE = {"unit": "MW", "title": "requests entering the US interconnection queue, all technologies", "freq": "P1Y",
             "points": [("1997-01-01", 8749.0), ("2020-01-01", 300000.0), ("2025-01-01", 549988.0)]}

    def test_a_percent_over_28_years_gives_way_to_five(self):
        out = R.long_span_lead("Requests entering the US interconnection queue, all technologies, were 549,988 MW in 2025, up from 8,749 MW in 1997, "
                               "a rise of 6,186%. Most were solar.", self.QUEUE, log, "test")
        self.assertEqual(out, "Requests entering the US interconnection queue, all technologies: 549,988 MW in 2025, 83% more than the 300,000 MW of 2020. Most were solar.")

    def test_a_short_span_and_a_missing_point(self):
        same = "Capacity was 99,286 MW in 2026, up 0.1% from 2025."
        self.assertEqual(R.long_span_lead(same, CAPACITY, log, "test"), same)
        self.assertEqual(R.long_span_lead("Reactors numbered 94 in 2026, up 3% from 2001. They run.", REACTORS, log, "test"),
                         "Reactors operating at the year's end, United States: 94 in 2026, 1% more than the 93 of 2021. They run.")
        self.assertEqual(R.long_span_lead("Capacity was 99,286 MW in 2026, up 9% from 1990. It holds.", CAPACITY, log, "test"), "It holds.")


if __name__ == "__main__":
    unittest.main()
