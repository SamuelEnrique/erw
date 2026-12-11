"""Session 14500 (chain 805, 6 December 2026): Thesis Builder mended for the final run.

Samuel's word of 6 December: a report a venture investor would forward holds the companies with their true status and
latest round where a source gives it, what changed in the last twelve months and the open questions; every trend has a
real number and a chart from a real series; no filler. The tool is mended, never the report.

What these tests pin, each on the runner's own functions (warehouse/thesis/run.py, series.py):
  * a sentence or clause with a figure no cited source holds is cut, not tagged; a figure that stands in another source
    of the run brings that source into the row's sources; a name's own number ("Unit 1") is not a figure;
  * a date is written at the precision a cited passage gives it;
  * a listed company is Public and carries no round; a company whose line is not in a cited passage is left out;
  * with three trends drawn, a trend no series measures is left out;
  * the series' description gives the year-earlier change for a monthly series, never the month before.

No network, no model call, no database: every passage and row here is written for the test and says so.
"""
import datetime as dt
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


T = _load("erw_test_session169_for_14500", "tests", "test_session169.py")      # its stand-ins (FakeR, the fixtures); a module, so nothing of it is collected twice
R = T.R
SR = R.sr
_LEDGER = []


def setUpModule():
    _LEDGER.append(os.environ.get("ERW_LEDGER"))
    os.environ["ERW_LEDGER"] = "0"


def tearDownModule():
    old = _LEDGER.pop()
    if old is None:
        os.environ.pop("ERW_LEDGER", None)
    else:
        os.environ["ERW_LEDGER"] = old


def researcher(*pages):
    """A researcher holding the pages given: (url, title, cited passage), each written for the test."""
    r = T.FakeR(None)
    for url, title, cited in pages:
        r.source(url, title, cited=cited)
    return r


LOG = []
log = LOG.append


class Cutting(unittest.TestCase):
    def setUp(self):
        del LOG[:]

    def test_sentences_keep_an_abbreviation_whole(self):
        self.assertEqual(R.sentences("The U.S. Department of Test lent it money. Test Co. Inc. took it. Then nothing."),
                         ["The U.S. Department of Test lent it money.", "Test Co. Inc. took it.", "Then nothing."])

    def test_a_sentence_with_an_unsourced_figure_is_cut_not_tagged(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "The test plant holds 800 MW and restarts in 2027."))
        ids = ["S1"]
        text, cut = R.only_confirmed(r, "The test plant holds 800 MW. Its restart cost 1,234 million.", ids, log, "risk")
        self.assertEqual((text, cut), ("The test plant holds 800 MW.", 1))
        self.assertNotIn("not confirmed", text)
        self.assertEqual(ids, ["S1"])
        self.assertTrue(any("cut:" in line for line in LOG))

    def test_a_later_clause_is_cut_alone_and_a_first_clause_takes_its_sentence(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "The test plant holds 800 MW and restarts in 2027."))
        text, cut = R.only_confirmed(r, "The test plant holds 800 MW; its restart cost 1,234 million.", ["S1"], log, "risk")
        self.assertEqual((text, cut), ("The test plant holds 800 MW.", 1))
        text, cut = R.only_confirmed(r, "Its restart cost 1,234 million; it holds 800 MW.", ["S1"], log, "risk")
        self.assertEqual((text, cut), ("", 1))

    def test_a_figure_in_another_source_of_the_run_brings_that_source(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "The test plant restarts in 2027."),
                       ("https://test.invalid/b", "A second page written for the test", "The test reactor is rated 345 MW."))
        ids = ["S1"]
        text, cut = R.only_confirmed(r, "The test reactor of 345 MW restarts in 2027.", ids, log, "company Test")
        self.assertEqual((text, cut), ("The test reactor of 345 MW restarts in 2027.", 0))
        self.assertEqual(ids, ["S1", "S2"])
        self.assertTrue(any("added to its sources" in line for line in LOG))

    def test_a_short_figure_needs_a_source_that_names_the_clause(self):
        # a bare 20 is in many texts: only a source that also names two of the clause's own proper nouns may carry it
        r = researcher(("https://test.invalid/a", "A page written for the test", "Testco restarts the Testville plant."),
                       ("https://test.invalid/b", "An unrelated page written for the test", "A list of 20 things."),
                       ("https://test.invalid/c", "A third page written for the test", "Testco signed a 20-year contract for Testville with Buyerco."))
        ids = ["S1"]
        text, cut = R.only_confirmed(r, "Testco restarts Testville under a 20-year contract with Buyerco.", ids, log, "company Testco")
        self.assertEqual(cut, 0)
        self.assertEqual(ids, ["S1", "S3"])
        ids = ["S1"]
        r2 = researcher(("https://test.invalid/a", "A page written for the test", "Testco restarts the Testville plant."),
                        ("https://test.invalid/b", "An unrelated page written for the test", "A list of 20 things."))
        text, cut = R.only_confirmed(r2, "Testco restarts Testville under a 20-year contract with Buyerco.", ids, log, "company Testco")
        self.assertEqual((text, cut, ids), ("", 1, ["S1"]))

    def test_a_names_own_number_is_not_a_figure(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "Testco restarts the Testville plant."))
        text, cut = R.only_confirmed(r, "Testco restarts Testville Unit 1 and plans Hermes 2.", ["S1"], log, "company Testco")
        self.assertEqual((text, cut), ("Testco restarts Testville Unit 1 and plans Hermes 2.", 0))
        # a count is still a figure: a word that is no name, or a unit after the number
        for t in ("Testco added 12 reactors.", "Since 14 months the plant waits.", "Testco holds Testville 12 percent."):
            self.assertEqual(R.only_confirmed(r, t, ["S1"], log, "company Testco"), ("", 1), t)

    def test_an_iso_date_is_checked_as_a_source_writes_it(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "The test reactor reached criticality on June 4, 2026."))
        text, cut = R.only_confirmed(r, "The test reactor reached criticality on 2026-06-04.", ["S1"], log, "company Test")
        self.assertEqual(cut, 0)
        text, cut = R.only_confirmed(r, "The test reactor reached criticality on 2026-07-09.", ["S1"], log, "company Test")
        self.assertEqual((text, cut), ("", 1))


class Forbidden(unittest.TestCase):
    """What the owner's bar forbids outright: a held grid's figure, a market size or forecast, the tool's own words."""

    def setUp(self):
        del LOG[:]
        self.r = researcher(("https://test.invalid/a", "A page written for the test",
                             "PJM peak load was 152,177 MW. ERCOT peak load was 85,000 MW. The test market is USD 2.24 billion in 2025 and USD 3.95 billion by 2032. "
                             "FERC acted on PJM's filing on October 9, 2026. The test share was 19% in 2024."))

    def test_no_figure_of_a_held_grid(self):
        text, cut = R.only_confirmed(self.r, "PJM peak load was 152,177 MW. ERCOT peak load was 85,000 MW.", ["S1"], log, "trend 1 fact")
        self.assertEqual((text, cut), ("ERCOT peak load was 85,000 MW.", 1))
        self.assertTrue(any("held for a license (PJM)" in line for line in LOG))
        for grid in ("MISO", "NYISO", "ISO-NE", "ISO New England", "SPP", "Southwest Power Pool"):
            self.assertEqual(R.only_confirmed(self.r, f"{grid} peak load was 152,177 MW.", ["S1"], log, "x"), ("", 1), grid)
        # what is said of a held grid without a measured quantity stays
        kept, cut = R.only_confirmed(self.r, "FERC acted on PJM's filing on October 9, 2026.", ["S1"], log, "x")
        self.assertEqual((kept, cut), ("FERC acted on PJM's filing on October 9, 2026.", 0))

    def test_no_series_of_a_held_grid_is_offered(self):
        for entry in ("erw:eia411_capacity_margins_annual|eia411:pjm|summer_peak_load summer peak load, pjm", "erw:x|miso:hub|price", "erw:x|nyiso:zone_j|lmp", "erw:x|isone:hub|lmp", "erw:x|spp:north|lmp"):
            self.assertTrue(R.HELD_SERIES.search(entry), entry)
        for entry in ("erw:x|ercot:hb_north|lmp", "erw:x|caiso:np15|lmp", "erw:nuclear_fleet_status|nuclear_fleet:US|reactors", "erw:x|eia:us|dispatchable"):
            self.assertFalse(R.HELD_SERIES.search(entry), entry)

    def test_no_market_size_or_forecast(self):
        for t in ("Growth forecasts such as USD 2.24 billion in 2025 to USD 3.95 billion by 2032 come from market research firms.",
                  "The test market size was USD 2.24 billion in 2025.", "The market is projected to reach USD 3.95 billion by 2032.",
                  "The segment grows at a CAGR of 19%."):
            self.assertEqual(R.only_confirmed(self.r, t, ["S1"], log, "risk"), ("", 1), t)
        self.assertEqual(R.only_confirmed(self.r, "The test share was 19% in 2024.", ["S1"], log, "risk")[1], 0)

    def test_the_tools_own_words_are_not_written(self):
        text, cut = R.only_confirmed(self.r, "The test share was 19% in 2024. The passages report that the test share was 19% in 2024.", ["S1"], log, "trend 1 fact")
        self.assertEqual((text, cut), ("The test share was 19% in 2024. The test share was 19% in 2024.", 0))

    def test_a_date_in_a_sentence_is_in_words(self):
        self.assertEqual(R.iso_in_words("EPA published it on 2026-10-29; comments close 2026-12."), "EPA published it on 29 October 2026; comments close December 2026.")
        self.assertEqual(R.iso_in_words("Docket 2026-22082 and the span 2019-2024 stay."), "Docket 2026-22082 and the span 2019-2024 stay.")
        text, _ = R.only_confirmed(self.r, "FERC acted on PJM's filing on 2026-10-09.", ["S1"], log, "x")
        self.assertEqual(text, "FERC acted on PJM's filing on 9 October 2026.")

    def test_an_amount_in_one_form(self):
        for amount, currency, want in (("$1.52 billion", "USD", "1.52 billion USD"), ("$370M", "USD", "370 million USD"), ("$1B USD", "USD", "1 billion USD"),
                                       ("approximately $850 million", "USD", "approximately 850 million USD"), ("12", "USD million", "12 USD million"),
                                       ("40 million", "EUR", "40 million EUR"), ("not disclosed", "USD", ""), ("$5,261,685", "", "5,261,685 USD")):
            self.assertEqual(R.amount_words(amount, currency), want, amount)

    def test_a_series_that_ended_years_ago_is_not_drawn(self):
        s = {"points": [["2010", 1.0], ["2016", 2.0]]}
        self.assertEqual(R.STALE_YEARS, 3)
        self.assertEqual(R.ends_before(s, dt.date(2026, 12, 6)), 2016)
        self.assertEqual(R.ends_before({"points": [["2023-06-01", 2.0]]}, dt.date(2026, 12, 6)), 2023)
        self.assertIsNone(R.ends_before({"points": [["2024", 2.0], ["2025", None]]}, dt.date(2026, 12, 6)))

    def test_sellers_of_market_reports_are_never_a_source(self):
        B = R.tb.blocked_host
        for url in ("https://www.verishkainfo.com/reports/energy-power/enhanced-geothermal-systems", "https://www.cheddarflow.com/blog/x/",
                    "https://example-research.com/reports/methane-detection", "https://unknown-seller.io/industry-reports/gets-market-size-2032"):
            self.assertTrue(B(url), url)
        for url in ("https://www.nlr.gov/geothermal/2025-us-geothermal-market-report", "https://www.energy.gov/hgeo/geothermal/hidden-systems",
                    "https://www.canarymedia.com/articles/geothermal/geothermal-needs-better-tools-hephae", "https://emp.lbl.gov/reports/queued-up",
                    "https://fervoenergy.com/fervo-energy-announces-pricing-of-its-upsized-initial-public-offering/"):
            self.assertEqual(B(url), "", url)


class Dates(unittest.TestCase):
    def test_a_date_at_the_sources_precision(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "The loan closed in September 2024. A second closed on March 17, 2025."))
        self.assertEqual(R.date_as_sourced(r, "2024-09-01", ["S1"]), "2024-09")
        self.assertEqual(R.date_as_sourced(r, "2025-03-17", ["S1"]), "2025-03-17")
        self.assertEqual(R.date_as_sourced(r, "2025-11-02", ["S1"]), "2025")
        self.assertEqual(R.date_as_sourced(r, "2023-01", ["S1"]), "")
        self.assertEqual(R.date_as_sourced(r, "last spring", ["S1"]), "")

    def test_a_date_in_words_is_read(self):
        for said, want in (("2026-10-14", "2026-10-14"), ("14 October 2026", "2026-10-14"), ("October 14, 2026", "2026-10-14"), ("Oct. 2026", "2026-10"),
                           ("February 2026", "2026-02"), ("late 2026", "2026"), ("2026", "2026"), ("not disclosed", ""), ("", "")):
            self.assertEqual(R.iso_of(said), want, said)
        r = researcher(("https://test.invalid/a", "A page written for the test", "The loan closed in February 2026."))
        self.assertEqual(R.date_as_sourced(r, "February 2026", ["S1"]), "2026-02")
        self.assertTrue(R.in_last_year("February 2026", dt.date(2026, 12, 6)))

    def test_the_last_twelve_months(self):
        today = dt.date(2026, 12, 6)
        for date, want in (("2026-12-06", True), ("2025-12", True), ("2025-12-01", True), ("2025-11-30", False), ("2025", False), ("2026", True),
                           ("2026-12-07", False), ("2027-01", False), ("2026-13", False), ("soon", False), ("", False)):
            self.assertEqual(R.in_last_year(date, today), want, date)


class Describe(unittest.TestCase):
    BASE = {"title": "a test series", "unit": "MWh", "source": "written for the test"}

    def test_a_monthly_series_is_compared_with_a_year_earlier(self):
        pts = [[f"2025-{m:02d}", 100.0 + m] for m in range(1, 13)] + [[f"2026-{m:02d}", 110.0 + m] for m in range(1, 10)]
        text = SR.describe(dict(self.BASE, points=pts))
        self.assertIn("change from a year earlier, 2025-09 to 2026-09", text)
        self.assertNotIn("change from the period before", text)
        self.assertIn("highest value 119 in 2026-09; lowest value 101 in 2025-01", text)
        january = SR.describe(dict(self.BASE, points=pts[:13]))
        self.assertIn("change from a year earlier, 2025-01 to 2026-01", january)
        self.assertNotIn("change from the period before", january)

    def test_an_annual_series_is_compared_with_the_year_before_and_its_peak(self):
        text = SR.describe(dict(self.BASE, points=[["2021", 50.0], ["2022", 80.0], ["2023", 60.0], ["2024", 66.0]]))
        self.assertIn("change from the period before, 2023 to 2024: 10% (10.0%), a difference of 6", text)
        self.assertIn("change since the highest value, 2022 to 2024: -18% (-17.5%)", text)
        self.assertNotIn("change from a year earlier", text)      # for an annual series that is the period before, said once


class Writer(unittest.TestCase):
    """The writer's answer is whole or asked for again; what the writer is shown; what the code writes when it must."""

    ANNUAL = {"title": "a test count, United States", "unit": "MW", "source": "written for the test", "freq": "P1Y",
              "points": [[f"{y}-01-01", float(100 + (y - 2003) * 3 - (40 if y == 2025 else 0))] for y in range(2003, 2026)]}

    def test_an_answer_that_broke_off_is_not_whole(self):
        whole = {"trends": [{"n": 1, "fact": "A test count was 126 MW in 2025, down from 163 MW in 2024."}], "timing": "The market is being installed: a pilot ran."}
        self.assertEqual(R.write_missing(whole, [1]), "")
        self.assertEqual(R.write_missing({"trends": [{"n": 1, "fact": "A test count was 126 MW in 2025, up 1.2% from 98,018.8 MW..."}], "timing": ""}, [1, 2]),
                         "no Fact for trend 2; the Fact of trend 1 breaks off; no timing sentence")
        self.assertEqual(R.write_missing({"trends": [], "timing": "The market is being installed: a pilot ran."}, []), "")

    def test_a_warehouse_year_is_a_year(self):
        # a warehouse table writes 2025 as 2025-01-01: the changes over one, five and ten years are given all the same
        text = SR.describe(self.ANNUAL)
        self.assertIn("change from the period before, 2024-01-01 to 2025-01-01", text)
        self.assertIn("change over five years, 2020-01-01 to 2025-01-01", text)
        self.assertIn("change over ten years, 2015-01-01 to 2025-01-01", text)
        self.assertIn("change from 2003-01-01 to 2025-01-01", text)      # the check's text keeps the first year
        shown = SR.describe(self.ANNUAL, for_writer=True)
        self.assertNotIn("change from 2003-01-01 to 2025-01-01", shown)      # the writer is not shown a change from decades back
        self.assertNotIn("2003: 100", shown)
        # the writer reads a yearly value as the year's, never as its first day's (a Fact said "on 1 January 2026")
        self.assertNotIn("-01-01", shown)
        self.assertIn("2014: 133", shown)
        self.assertIn("change over five years, 2020 to 2025", shown)
        self.assertIn("highest value 163 in 2024", shown)

    def test_a_monthly_series_is_shown_against_a_year_earlier_only(self):
        monthly = {"title": "a test monthly sum", "unit": "MWh", "source": "written for the test", "freq": "P1M",
                   "points": [[f"{2023 + i // 12}-{i % 12 + 1:02d}-01", float(1000 + i * 7)] for i in range(36)]}
        shown = SR.describe(monthly, for_writer=True)
        self.assertIn("change from a year earlier, 2024-12-01 to 2025-12-01", shown)
        self.assertNotIn("change from 2023-01-01 to", shown)
        self.assertNotIn("change from the period before", shown)
        self.assertIn("2024-12-01: 1161", shown)      # thirteen values: the month a year earlier is among them
        self.assertNotIn("2024-11-01: 1154", shown)
        self.assertIn("change from 2023-01-01 to 2025-12-01", SR.describe(monthly))      # the check's own text keeps it

    def test_no_second_figure_for_the_series_own_measure(self):
        reactors = {"title": "reactors operating, United States", "unit": "count", "points": [["2025-01-01", 94.0], ["2026-01-01", 95.0]]}
        text = ("The US fleet counted 95 operating reactors in 2026, up 1 from a year earlier. As of March 2026 the United States had "
                "94 operating commercial reactors at 54 plants in 28 states.")
        self.assertEqual(R.no_second_figure(text, reactors, log, "trend 2 fact"), "The US fleet counted 95 operating reactors in 2026, up 1 from a year earlier.")
        months = {"title": "median months from queue entry to operation", "unit": "month", "points": [["2024-01-01", 61.4], ["2025-01-01", 65.3]]}
        kept = ("The median time from queue entry to operation was 65.3 months in 2025. The median project built in 2025 took 65 months "
                "from interconnection request to commercial operation, against 38 months in 2015.")
        self.assertEqual(R.no_second_figure(kept, months, log, "trend 1 fact"), kept)      # the same figure, rounded, and one far from it
        # the series' own value for an earlier year the sentence names is no second figure
        origin = {"title": "enrichment foreign origin, United States", "unit": "SWU", "points": [["2020-01-01", 10000000.0], ["2024-01-01", 12300000.0], ["2025-01-01", 9800000.0]]}
        own = ("US reactor owners bought 9,800,000 SWU of enrichment of foreign origin in 2025. Over five years the figure is down 2% from "
               "10,000,000 SWU in 2020.")
        self.assertEqual(R.no_second_figure(own, origin, log, "trend 1 fact"), own)
        swu = {"title": "enrichment price, United States", "unit": "USD/SWU", "points": [["2024-01-01", 97.66], ["2025-01-01", 108.7]]}
        other = "The enrichment price was USD 108.7 per SWU in 2025. DOE has awarded USD 2.7 billion in task orders, and 110 million came later."
        self.assertEqual(R.no_second_figure(other, swu, log, "trend 2 fact"), other)      # a figure of something else

    def test_a_capital_row_is_an_award_to_a_named_recipient(self):
        for gone in ("DOE HALEU Availability Program | Federal appropriation for U.S. domestic enrichment capacity",
                     "Applicants to DOE HALEU grant opportunity | Grant opportunities related to HALEU.",
                     "31 grid and transmission projects in 26 states (SPARK program recipients) | Federal funding for grid upgrades",
                     "Texas (100 grid infrastructure projects) | Federal loan for grid infrastructure projects",
                     "Westinghouse AP1000 project consortia (borrowers not named) | Conditional loans for long-lead supply chain",
                     "Single US conversion facility operator | DOE agreement to expand conversion capacity",
                     "Some Company | A funding opportunity for transport packages"):
            self.assertTrue(R.NOT_A_RECIPIENT.search(gone), gone)
        for kept in ("Georgia Power | Grant under the DOE Grid Resilience and Innovation Program, for grid-enhancing technologies",
                     "American Centrifuge Operating (Centrus) | DOE task order under the HALEU Availability Program",
                     "Holtec International (Palisades) | DOE Loan Programs Office loan for the Palisades restart",
                     "Radiant | Series D", "Applied Digital | Lease financing", "Georgia Power and Alabama Power | Loan package"):
            self.assertFalse(R.NOT_A_RECIPIENT.search(kept), kept)

    def test_the_picked_tables_series_come_first(self):
        cat = [{"id": f"erw:big|x:{g}|v{i}", "table": "big", "entity": f"x:{g}", "variable": f"v{i}", "title": f"v{i} {g}", "source": "ERW", "n": 10}
               for g in ("us", "tx", "ca") for i in range(6)]
        cat += [{"id": "erw:small|load:ercot|approved_mw", "table": "small", "entity": "load:ercot", "variable": "approved_mw", "title": "approved mw, large load", "source": "ERW", "n": 12}]
        got = R.from_tables(cat, ["small", "big", "absent"], "datacenter grid access", True, per=8)
        self.assertEqual(got[0]["id"], "erw:small|load:ercot|approved_mw")      # all of a small table, in the pick's order
        self.assertEqual(len(got), 9)
        self.assertEqual({e["entity"] for e in got[1:7]}, {"x:us"})      # then the big table's US-wide series first
        self.assertEqual(R.table_list(cat), [("big", ""), ("small", "")])

    def test_low_trust_hosts_are_not_read(self):
        import build as B
        for host in ("newmarketpitch.com", "fool.com", "dev.to", "noreva.ai"):
            self.assertTrue(any(host == h or host.endswith("." + h) for h in B.REPORT_MILLS), host)
        # data vendors stay readable and labeled (the ruling of 8 October 2026); a company announces on its own substack or
        # medium page, and the saved pages of session 147 cite those and wikipedia
        for host in ("cbinsights.com", "dealroom.co", "zanskargeothermal.substack.com", "medium.com", "en.wikipedia.org"):
            self.assertFalse(any(host == h or host.endswith("." + h) for h in B.REPORT_MILLS), host)

    def test_the_writers_talk_about_its_notes_is_cut(self):
        r = researcher(("https://test.invalid/a", "A page written for the test", "The responses were filed by 16 November 2026. About 30% may leave the queue."))
        text, _ = R.only_confirmed(r, "The responses were filed by 16 November 2026, and the notes record no FERC decision on them.", ["S1"], log, "open question")
        self.assertEqual(text, "The responses were filed by 16 November 2026.")
        text, _ = R.only_confirmed(r, "How much capacity will actually leave the queue; the notes' own figure of roughly 30% is from one source.", ["S1"], log, "risk")
        self.assertEqual(text, "How much capacity will actually leave the queue.")
        text, _ = R.only_confirmed(r, "The notes give no date. A pilot ran in 2026.", ["S1"], log, "risk")
        self.assertEqual(text, "A pilot ran in 2026.")

    def test_no_sentence_about_batteries_or_storage_and_no_line_about_the_niche(self):
        # chain 825 (Samuel's word of 10 December 2026: batteries are back for niches): with BATTERIES_SHOWN a sentence about
        # storage is kept; the rule of 6 December is kept behind the switch (NOT_SHOWN_RULES) and still tells the two apart
        r = researcher(("https://test.invalid/a", "A page written for the test", "A pilot ran in 2026."))
        text, _ = R.only_confirmed(r, "Money goes to datacenter builders. A debt facility went to solar and energy storage projects.", ["S1"], log, "capital summary")
        self.assertTrue(R.BATTERIES_SHOWN)
        self.assertEqual(text, "Money goes to datacenter builders. A debt facility went to solar and energy storage projects.")
        rule = R.NOT_SHOWN_RULES[1]
        for kept in ("Nuclear fuel supply and waste storage are out of scope.", "Dry cask storage of spent fuel continues."):
            self.assertFalse(rule.search(kept), kept)
        for gone in ("Behind-the-meter storage developer", "Energy storage supplier", "installs battery systems at datacenters", "a 200 MW BESS", "storage projects"):
            self.assertTrue(rule.search(gone), gone)
            self.assertFalse(R.NOT_SHOWN_TEXT.search(gone), gone)
        text, _ = R.only_confirmed(r, "The niche is a multi-year bottleneck. A pilot ran in 2026.", ["S1"], log, "timing evidence")
        self.assertEqual(text, "A pilot ran in 2026.")
        text, _ = R.only_confirmed(r, "The niche is the production of fuel.", ["S1"], log, "scope definition")
        self.assertEqual(text, "The niche is the production of fuel.")

    def test_the_sentence_written_in_code(self):
        self.assertEqual(R.series_sentence(self.ANNUAL), "A test count, United States: 126 MW in 2025, against 163 in 2024.")
        self.assertEqual(R.series_sentence(dict(self.ANNUAL, title="reactors operating, United States", unit="count")),
                         "Reactors operating, United States: 126 in 2025, against 163 in 2024.")
        self.assertTrue(R.states_latest("The test count was 126 MW in 2025.", self.ANNUAL))
        self.assertFalse(R.states_latest("The queue holds 2,000 GW of projects.", self.ANNUAL))

    def test_no_series_and_no_title_about_batteries_or_storage(self):
        # chain 825: the rule of 6 December, kept behind BATTERIES_SHOWN; with batteries back it matches nothing
        rule = R.NOT_SHOWN_RULES[0]
        for text in ("erw:desnz_uk_storage_annual|desnz_st:battery_grid_scale|power_capacity".replace("_", " "),
                     "Battery additions outpace gas", "Grid-scale storage fills the evening ramp", "BESS pipelines grow"):
            self.assertTrue(rule.search(text), text)
            self.assertFalse(R.NOT_SHOWN_SUBJECT.search(text), text)
        for text in ("Enrichment prices have recovered", "erw:nuclear fleet status|nuclear fleet:US|capacity mw"):
            self.assertFalse(rule.search(text), text)

    def test_the_writers_remarks_on_its_notes_are_not_written(self):
        self.assertEqual(R._REMARK.sub("", "Single US conversion facility operator (not named in the notes)"), "Single US conversion facility operator")
        self.assertEqual(R._REMARK.sub("", "Private financing (stage not independently confirmed)"), "Private financing")
        self.assertEqual(R._REMARK.sub("", "Holtec International (Palisades)"), "Holtec International (Palisades)")
        r = researcher(("https://test.invalid/a", "A page written for the test", "The test count was 126 MW in 2025."))
        text, _ = R.only_confirmed(r, "The test count was 126 MW in 2025. The series is the test count by year, and its latest value is also its lowest.", ["S1"], log, "trend 1 fact")
        self.assertEqual(text, "The test count was 126 MW in 2025.")


class TableAbout(unittest.TestCase):
    def test_the_tables_own_first_line(self):
        old = R.TABLE_DIR
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "test_table.csv"), "w", encoding="utf-8") as f:
                f.write("# Energy Research Warehouse (ERW): a test publisher, things bought by test owners, written for the test (session 904)\n# Shape: series\nentity,variable,ts_utc,value\n")
            with open(os.path.join(d, "bare.csv"), "w", encoding="utf-8") as f:
                f.write("entity,variable,ts_utc,value\n")
            R.TABLE_DIR = d
            try:
                self.assertEqual(R.table_about("test_table"), "a test publisher, things bought by test owners, written for the test")
                self.assertEqual(R.table_about("bare"), "")
                self.assertEqual(R.table_about("no_such_table"), "")
            finally:
                R.TABLE_DIR = old


class Report(unittest.TestCase):
    """market_report on stand-in answers: what a reviewer's report holds and what is left out."""

    PAGE = ("https://test.invalid/a", "A page written for the test",
            "2 kinds; 2025; 12 million; written for the test. Testco Private raised a Series B of USD 40 million in March 2026. "
            "Listed Testco trades on an exchange. The test rule was finalized in June 2026. The test pilot began in 2019.")

    def build(self, drawn=(1, 2, 3)):
        r = researcher(self.PAGE)
        m1 = T.json.loads(T.json.dumps(T.M1))
        m1["timing"]["changed"] = [{"date": "2026-06-15", "what": "The test rule was finalized.", "sources": ["S1"]},
                                   {"date": "2019-01", "what": "The test pilot began.", "sources": ["S1"]},
                                   {"date": "2026-08", "what": "A test plant of 9,999 MW opened.", "sources": ["S1"]}]
        m1["open_questions"] = [{"question": "Will the test rule hold?", "why_open": "The page written for the test does not say.", "sources": ["S1"]},
                                {"question": "", "why_open": "dropped", "sources": ["S1"]}]
        m2 = T.json.loads(T.json.dumps(T.M2))
        m2["incumbents"]["players"] = [
            {"name": "Listed Testco", "kind": "utility", "ticker": "", "status": "Public", "latest_round": "Series C of USD 77 million", "latest_round_sources": ["S1"],
             "metric": "Role in the niche", "value": "trades on an exchange, written for the test", "as_of": "", "sources": ["S1"]},
            {"name": "Testco Private", "kind": "developer", "ticker": "not a ticker", "status": "Private", "latest_round": "Series B of USD 40 million in March 2026",
             "latest_round_sources": ["S1"], "metric": "Role in the niche", "value": "written for the test", "as_of": "", "sources": ["S1"]},
            {"name": "Quiet Testco", "kind": "developer", "ticker": "", "status": "Private", "latest_round": "Series A of USD 555 million", "latest_round_sources": ["S1"],
             "metric": "Role in the niche", "value": "written for the test", "as_of": "", "sources": ["S1"]},
            {"name": "Unsourced Testco", "kind": "developer", "ticker": "", "status": "Private", "latest_round": "", "latest_round_sources": [],
             "metric": "Role in the niche", "value": "runs 4,321 wells", "as_of": "", "sources": ["S1"]}]
        series = {n: T.json.loads(T.json.dumps(T.SERIES)) for n in drawn}
        ids = {n: "eia:generation:GEO" for n in drawn}
        facts = {n: "US geothermal generation was 16,500 thousand MWh in 2023." for n in range(1, 6)}
        w = {"timing": "The market is being installed.", "capital": "A grant of 12 million.", "incumbents": "The companies are test companies."}
        import pandas as pd
        del LOG[:]
        report = R.market_report("Test niche", "", "US", r, m1, m2, series, ids, facts, w, {"fact": "", "actions": []}, pd.DataFrame(), log)
        return report

    def test_only_drawn_trends_when_three_are_drawn(self):
        report = self.build(drawn=(1, 3, 5))
        self.assertEqual(R.MIN_DRAWN, 2)      # chain 875: 2 (a trend with no chart fails the brief's line 2); 3 until then
        self.assertEqual(len(report["trends"]), 3)
        self.assertTrue(all(t.get("series") for t in report["trends"]))
        self.assertEqual([t["n"] for t in report["trends"]], [1, 2, 3])
        two = self.build(drawn=(1, 2))
        self.assertEqual(len(two["trends"]), 2)      # chain 875: two drawn are enough; the three undrawn are left out
        one = self.build(drawn=(4,))
        self.assertEqual(len(one["trends"]), 5)      # under two drawn, every trend stays (the page says which have no series)

    def test_companies_status_and_round(self):
        players = {p["name"]: p for p in self.build()["incumbents"]["players"]}
        self.assertEqual(sorted(players), ["Listed Testco", "Quiet Testco", "Testco Private"])      # the unsourced line is left out
        self.assertEqual(players["Testco Private"]["status"], "Private")
        self.assertEqual(players["Testco Private"]["ticker"], "")
        self.assertIn("Series B of USD 40 million", str(players["Testco Private"]["round"]))
        self.assertEqual(players["Quiet Testco"]["round"]["missing"], "not_confirmed")      # a round whose amount no passage holds is not written
        self.assertNotIn("555", T.json.dumps(players["Quiet Testco"]))

    def test_the_last_twelve_months_and_the_open_questions(self):
        report = self.build()
        changed = report["timing"]["changed"]
        # the day is not in the passage; 2019 is not the last twelve months; 9,999 is in no passage. Chain 845: the confirmed
        # round of Testco Private (March 2026) is a Capital row now, and a Capital row is a line of the twelve months
        self.assertEqual([c["date"] for c in changed], ["2026-06", "2026-03"])
        self.assertEqual([(x["company"], x["kind"], x["amount"]) for x in report["capital"]["rounds"] if x["company"] == "Testco Private"], [("Testco Private", "Series B", "40 million USD")])
        self.assertEqual(changed[0]["text"]["text"], "The test rule was finalized.")
        self.assertEqual([q["question"] for q in report["open_questions"]], ["Will the test rule hold?"])
        self.assertEqual(report["open_questions"][0]["why"]["sources"], ["S1"])
        self.assertNotIn("(not confirmed", T.json.dumps(report))


class Prompts(unittest.TestCase):
    def test_the_prompts_ask_for_what_the_bar_names(self):
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            text = f.read()
        for words in ("never with the period just before it", "never the word \\\"incumbents\\\"", "Pick at most ten", "never two notices of the same docket",
                      "No sentence of yours names a source", "Never guess a status or a round", "last twelve months"):
            self.assertIn(words, text, words)
        self.assertLessEqual(round(sum(R.MARKET_USD.values()), 2), R.RUN_USD)
        self.assertEqual(list(R.MARKET_USD), list(R.MARKET_STAGES))
        self.assertIn("market research companies", R.MARKET_STAGES)


class KeptResearch(unittest.TestCase):
    """The seventh round (after the second agents' verdicts on the final round): a report written from the research
    earlier runs of the niche kept (--research-from), and the checks those verdicts asked for. Every passage, address
    and figure below is written for the test."""

    def _state(self, folder, run_id, notes, sources):
        import json
        path = os.path.join(folder, f"{run_id}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"run_id": run_id, "notes": notes, "sources": sources, "cost": 0.5, "searches": 14}, f)
        return path

    def test_the_kept_research_of_several_runs_is_read_as_one_body_of_notes(self):
        class Fake(R.tb.Researcher):
            def __init__(self):
                self.sources, self.erw = {}, []
        said = []
        with tempfile.TemporaryDirectory() as d:
            old = self._state(d, "20261206T100000Z-aaaaaa", "Test Reactor Co raised 10 million. [S1] A blog says 99. [S2] Nothing cites this. [S3]", {
                "https://example.org/release": {"id": "S1", "url": "https://example.org/release", "title": "Release", "page_age": "", "cited": ["raised 10 million"], "retrieved": "2026-12-06"},
                "https://www.fool.com/investing/tips": {"id": "S2", "url": "https://www.fool.com/investing/tips", "title": "Tips", "page_age": "", "cited": ["99"], "retrieved": "2026-12-06"},
                "https://example.org/unused": {"id": "S9", "url": "https://example.org/unused", "title": "Unused", "page_age": "", "cited": [], "retrieved": "2026-12-06"}})
            new = self._state(d, "20261206T220000Z-bbbbbb", "Test Reactor Co listed on 1 May 2026. [S1, S2]", {
                "https://example.org/listing": {"id": "S1", "url": "https://example.org/listing", "title": "Listing", "page_age": "", "cited": ["listed on 1 May 2026"], "retrieved": "2026-12-05"},
                "https://example.org/release": {"id": "S2", "url": "https://example.org/release", "title": "Release", "page_age": "", "cited": ["listed"], "retrieved": "2026-12-06"}})
            r = Fake()
            notes, kept = R.pooled_research(r, [old, new], said.append)
            # the newest run first; its ids are this run's own; a source both runs cite is one source with both passages
            self.assertLess(notes.index("bbbbbb"), notes.index("aaaaaa"))
            self.assertIn("listed on 1 May 2026. [S1, S2]", notes)
            self.assertIn("raised 10 million. [S2]", notes)
            self.assertEqual(r.sources["https://example.org/release"]["cited"], ["listed", "raised 10 million"])
            self.assertEqual(r.sources["https://example.org/listing"]["retrieved"], "2026-12-05")      # the day it was read, not today
            # a blocked host is not carried and its id leaves the notes; a source no passage cites is not carried either
            self.assertNotIn("https://www.fool.com/investing/tips", r.sources)
            self.assertNotIn("https://example.org/unused", r.sources)
            self.assertIn("A blog says 99. Nothing cites this.", notes.replace("  ", " "))
            self.assertEqual([k["run_id"] for k in kept], ["20261206T220000Z-bbbbbb", "20261206T100000Z-aaaaaa"])
            self.assertEqual(kept[0], {"run_id": "20261206T220000Z-bbbbbb", "usd": 0.5, "searches": 14})
            self.assertIn("the one dated later stands", notes)
            # a run whose notes would pass the size is left out whole
            notes2, kept2 = R.pooled_research(Fake(), [old, new], said.append, max_chars=60)
            self.assertEqual([k["run_id"] for k in kept2], ["20261206T220000Z-bbbbbb"])
            self.assertNotIn("aaaaaa", notes2)

    def test_a_run_from_kept_research_has_its_own_ceilings(self):
        self.assertLessEqual(round(sum(R.POOLED_USD.values()), 2), 0.80)
        self.assertNotIn("market research", R.POOLED_USD)
        self.assertNotIn("market research companies", R.POOLED_USD)
        self.assertIn("market research gaps", R.POOLED_USD)
        r = R.Careful.__new__(R.Careful)
        r.cost, r.max_usd, r.on_stage, r.needs = 0.60, 0.80, None, R.POOLED_USD
        r.guard("market write")                                   # 0.60 and 0.06 fit under 0.80
        with self.assertRaises(R.tb.Budget):
            r.guard("market structure")                           # 0.60 and 0.27 do not
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            text = f.read()
        for words in ('ap.add_argument("--research-from", nargs="+"', "research_from=pooled", 'state["research_from"] = report["research_from"]',
                      "find only what they lack", "never the title's own words in the same order", "one the notes date by its year alone",
                      "At most eighteen companies"):
            self.assertIn(words, text, words)

    def test_a_drawn_series_figure_stands_in_every_trend(self):
        reactors = {"title": "reactors operating, United States", "unit": "count", "points": [["2025-01-01", 94.0], ["2026-01-01", 95.0]]}
        other = "Nuclear plants generated 780,000,000 MWh in 2025. The 94 licensed reactors at 54 sites generate about 20% of the nation's electricity."
        self.assertEqual(R.no_second_figure(other, reactors, log, "trend 3 fact beside trend 2's series", every=True),
                         "Nuclear plants generated 780,000,000 MWh in 2025.")
        # a first sentence is read too, and a value of the trend's own series is its own figure, never a second one
        self.assertEqual(R.no_second_figure("The 94 licensed reactors run at 54 sites.", reactors, log, "x", every=True), "")
        total = {"title": "enrichment purchased, total", "unit": "SWU", "points": [["2024-01-01", 15200000.0], ["2025-01-01", 12700000.0]]}
        foreign = {"title": "enrichment of foreign origin", "unit": "SWU", "points": [["2024-01-01", 12300000.0], ["2025-01-01", 9800000.0]]}
        mine = "US reactor owners bought 9,800,000 SWU of enrichment of foreign origin in 2025, down 20% from 12,300,000 SWU in 2024."
        self.assertEqual(R.no_second_figure(mine, total, log, "trend 1 fact beside trend 2's series", every=True, own=foreign), mine)

    def test_a_month_is_read_from_a_written_day_and_from_the_page_itself(self):
        self.assertTrue(R.month_written("August 14, 2026 at 02:00 AM", "2026", "08"))
        self.assertTrue(R.month_written("on 14 August 2026 the company said", "2026", "08"))
        self.assertTrue(R.month_written("In September 2026 the NRC issued", "2026", "09"))
        self.assertFalse(R.month_written("August 2025 and September 2026", "2026", "08"))

        class Fake(R.tb.Researcher):
            def __init__(self):
                self.sources, self.erw = {}, []
        r = Fake()
        r.sources = {
            "https://www.example-wire.com/news/home/20260727569769/en/Test-Raises": {"id": "S1", "url": "https://www.example-wire.com/news/home/20260727569769/en/Test-Raises",
                                                                                    "title": "Test Reactor Co raises 470 million", "page_age": "132 days ago", "cited": ["Test Reactor Co has raised $470 million."], "retrieved": "2026-12-06"},
            "https://example.org/profile": {"id": "S2", "url": "https://example.org/profile", "title": "Profile", "page_age": "", "retrieved": "2026-12-06",
                                            "cited": ["In September 2026 the agency closed a loan of up to $1.9 billion for the Test Plant restart in Iowa."]},
            "https://example.org/list": {"id": "S3", "url": "https://example.org/list", "title": "A list", "page_age": "40 days ago", "cited": ["A loan was offered."], "retrieved": "2026-12-06"}}
        self.assertEqual(R.page_dates(r, ["S1"]), {"2026-07-27"})      # the address and the page's age agree
        self.assertEqual(R.date_as_sourced(r, "2026-07-27", ["S1"]), "2026-07")      # the month from the page, never the day
        self.assertEqual(R.date_as_sourced(r, "2026-03", ["S1"]), "")                # another month is not confirmed by it
        # a row's month from another source that holds its figure; an event's from one that names it twice
        self.assertEqual(R.date_elsewhere(r, "2026-09", ["S3"], log, "capital Test Plant", figure="1.9"), ("2026-09", "S2"))
        self.assertEqual(R.date_elsewhere(r, "2026-09", ["S3"], log, "capital Test Plant", figure="2.9"), ("", ""))
        self.assertEqual(R.date_elsewhere(r, "2026-09", ["S3"], log, "last twelve months", text="The agency closed a loan for the Test Plant restart in Iowa."), ("2026-09", "S2"))
        self.assertEqual(R.date_elsewhere(r, "2026-09", ["S3"], log, "last twelve months", text="Another company opened an office."), ("", ""))
        self.assertEqual(R.date_elsewhere(r, "2026", ["S3"], log, "x", figure="1.9"), ("", ""))      # a year alone asks for no month

    def test_a_value_that_rounds_to_the_written_figure_is_the_series_own(self):
        cap = {"title": "nuclear capacity, United States", "unit": "MW", "points": [["2012-01-01", 104238.5], ["2025-01-01", 99219.8], ["2026-01-01", 100101.1]]}
        text = "Nuclear capacity was 100,101 MW in 2026. It is down 4.0% from its highest value of 104,239 MW in 2012."
        self.assertEqual(R.no_second_figure(text, cap, log, "trend 1 fact"), text)
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            run = f.read()
        for words in ("def assemble_again(path, log, repull=False):", 'ap.add_argument("--assemble-from"', 'report["assembled_from"] = st["run_id"]', "finish(conn, run_id, report, request, key, 0.0)",
                      "the amount offered ({asked_amount}) is in no cited passage; the row is left out", "its line is kept without a size no cited passage holds"):
            self.assertIn(words, run, words)

    def test_low_trust_hosts_of_the_final_round_are_blocked(self):
        for host in ("karmactive.com", "brownstoneresearch.com", "fusionbenchmark.com", "smrintel.com", "venturecapitaltracker.com", "valueaddvc.com"):
            self.assertTrue(R.tb.blocked_host(f"https://www.{host}/a-page"), host)
        for host in ("businesswire.com", "ans.org", "energy.gov", "bloomberg.com", "powermag.com", "world-nuclear-news.org"):
            self.assertFalse(R.tb.blocked_host(f"https://www.{host}/a-page"), host)


class NinthRound(unittest.TestCase):
    """The ninth round (after the second agent's verdict on run d29458, 6 of 10): a figure cited to an established page
    of the run when one states it, a financing's parts written as their sum, a sentence kept up to the figure no source
    holds, a "largest" sentence held to the report's own rows, a cited page's other figure quoted. Every passage,
    address and figure below is written for the test."""

    def _r(self):
        class Fake(R.tb.Researcher):
            def __init__(self):
                self.sources, self.erw = {}, []
        r = Fake()
        rows = [("S1", "https://unknown-blog.example/test-reactor", "Test Reactor Co funding profile", "", ["Test Reactor Co raised a $100 million Series B in August 2025."]),
                ("S2", "https://techcrunch.com/2025/08/19/test-reactor-co-raises-100m/", "Test Reactor Co raises $100M for its first plant", "", []),
                ("S3", "https://www.bloomberg.com/news/articles/2026-10-14/other-co", "Other Atomics Raises $643 Million for Its Project", "", ["October 14, 2026. Other Atomics, a startup, raised the money."]),
                ("S4", "https://www.example.org/articles/1/20260803/test-reactor", "A page about pumps", "", ["Nothing here."]),
                ("S5", "https://www.eia.gov/energyexplained/nuclear/", "Nuclear explained", "", ["# Summary\nAs of March 2026, the country had 94 operating commercial reactors at 54 plants.^1 The average age is high."])]
        r.sources = {u: {"id": i, "url": u, "title": title, "page_age": age, "cited": cited, "retrieved": "2026-12-06"} for i, u, title, age, cited in rows}
        return r

    def test_an_established_page_is_an_established_page(self):
        for u in ("https://www.bloomberg.com/news/x", "https://techcrunch.com/2025/08/19/x", "https://www.energy.gov/articles/x", "https://finance.yahoo.com/x"):
            self.assertTrue(R.tb.established(u), u)
        for u in ("https://unknown-blog.example/x", "https://quasa.io/media/x", "", "not an address"):
            self.assertFalse(R.tb.established(u), u)
        for host in ("quasa.io", "multiples.vc", "exoswan.com", "ventureatlas.org", "qai.io"):      # named by the verdict
            self.assertTrue(R.tb.blocked_host(f"https://{host}/a-page"), host)
        self.assertFalse(R.tb.blocked_host("https://neutronbytes.com/2026/11/18/a-page"))

    def test_a_figure_is_cited_to_the_established_page_of_the_run_that_states_it(self):
        r = self._r()
        # the row's own page is one a reader does not know, and an established page of the run names the company and holds the figure
        self.assertEqual(R.resourced(r, "Test Reactor Co", "100 million USD", ["S1"], "2025-08", log, "capital"), ["S2"])
        # a row left with no source (its page is not read today) takes that page as well
        self.assertEqual(R.resourced(r, "Test Reactor Co", "100 million USD", [], "2025-08", log, "capital"), ["S2"])
        # a page that does not hold the figure, or does not name the company, is no source for it
        self.assertEqual(R.resourced(r, "Test Reactor Co", "250 million USD", ["S1"], "2025-08", log, "capital"), ["S1"])
        self.assertEqual(R.resourced(r, "Unnamed Fission", "100 million USD", [], "2025-08", log, "capital"), [])
        # a row already on established pages, and a row with no figure, keep their sources
        self.assertEqual(R.resourced(r, "Other Atomics", "643 million USD", ["S3"], "2026-10", log, "capital"), ["S3"])
        self.assertEqual(R.resourced(r, "Test Reactor Co", "an undisclosed sum", ["S1"], "", log, "capital"), ["S1"])
        self.assertEqual(R.subject_of("The DOE said in March that Test Reactor Co had applied."), "Test")
        # a day written as eight digits between two slashes of an address is the page's own day
        self.assertEqual(R.page_dates(r, ["S4"]), {"2026-08-03"})

    def test_the_largest_sentence_is_held_to_the_reports_own_rows_and_events(self):
        rounds = [{"company": "Plant Owner", "kind": "Federal loan for the restart", "amount": "up to 1.9 billion USD", "investors": "U.S. Department of Energy"},
                  {"company": "Test Reactor Co", "kind": "Series B", "amount": "1 billion USD", "investors": "A Fund"}]
        changed = [{"date": "2026-06-23", "text": {"text": "DOE announced a conditional loan commitment of USD 17.5 billion for ten reactors.", "sources": []}},
                   {"date": "2026-08", "text": {"text": "Test Reactor Co disclosed a USD 1 billion Series B at a reported USD 6 billion valuation.", "sources": []}}]
        fact = {"text": "The largest public money is a federal loan of up to USD 1.9 billion. The largest private round is the USD 1 billion Series B at Test Reactor Co.", "sources": ["S1"]}
        got = R.largest_checked(fact, rounds, changed, log)
        # chain 825: "The largest X is Y" over a larger amount is written "Among the X is Y" (cutting it left "Next come ...");
        # a valuation is no round, so the private round's sentence stands
        self.assertEqual(got["text"], "Among the public money is a federal loan of up to USD 1.9 billion. The largest private round is the USD 1 billion Series B at Test Reactor Co.")
        self.assertNotIn("The largest public money", got["text"])
        self.assertEqual(got["sources"], ["S1"])
        self.assertEqual(R.largest_checked(fact, rounds, changed[1:], log)["text"], fact["text"])      # nothing larger: both stand
        self.assertEqual(R.usd_amounts("a USD 1 billion round at a reported USD 6 billion valuation; 470 million USD; $2.5 billion"), [1000.0, 470.0, 2500.0])

    def test_a_sentence_is_kept_up_to_the_figure_no_source_holds(self):
        r = self._r()
        said = R.lead_confirmed(r, "Other Atomics raised the money on October 14, 2026, which expires in 2032 unless extended.", ["S3"], log, "risk")
        self.assertNotIn("2032", said)
        self.assertTrue(said.startswith("Other Atomics raised the money"))
        self.assertEqual(R.lead_confirmed(r, "It costs 5 and 7.", ["S3"], log, "risk"), "")      # no beginning of five words

    def test_a_cited_page_that_writes_another_figure_is_quoted(self):
        r = self._r()
        fleet = {"title": "reactors, United States", "unit": "count", "points": [["2025-01-01", 94.0], ["2026-01-01", 95.0]]}
        got = R.other_figure(r, fleet, ["S5"], log, "trend 2 fact")
        self.assertEqual(got, 'A cited page (eia.gov) writes: "As of March 2026, the country had 94 operating commercial reactors at 54 plants."')
        same = {"title": "reactors, United States", "unit": "count", "points": [["2025-01-01", 93.0], ["2026-01-01", 94.0]]}
        self.assertEqual(R.other_figure(r, same, ["S5"], log, "trend 2 fact"), "")      # the page agrees with the series
        self.assertEqual(R.other_figure(r, fleet, ["S3"], log, "trend 2 fact"), "")

    def test_the_assembly_holds_the_ninth_rounds_rules(self):
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            src = f.read()
        for words in ("are written as one: their sum", "its latest round from its own Capital row", "the scope leaves", "are on the blocked list today and are not read",
                      "none of its pages is read today", "largest_checked(F(T(", "other_figure(r, s, ids, log"):
            self.assertIn(words, src, words)


if __name__ == "__main__":
    unittest.main()
