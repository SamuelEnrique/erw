"""Chain 845 (session 16002), Thesis Builder's writer: what the first report written with the year's events showed.

Nuclear restarts and uprates, run 5e0157: Constellation Energy, the owner of two of the three restarts and the largest
loan commitment, had no row. The Nuclear Regulatory Commission's page for the Crane Clean Energy Center names it as the
operator in the sentence that says the plant "permanently ceased operations" in 2019, and the rule that leaves out a
company that has stopped operating (chain 825) read the plant's closing as the company's. And the companies' lead, with
that company's name taken out, read "and and an uprate technology developer".
"""
import importlib.util
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load(name, *parts):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *parts))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


T = _load("erw_test_session169_for_16002", "tests", "test_session169.py")
R = T.R

CRANE = ("Crane Clean Energy Center Crane Clean Energy Center Operator: Constellation Energy Generation, LLC Crane Clean Energy Center (CCEC), "
         "formerly Three Mile Island Nuclear Station, Unit 1 (TMI-1)1, permanently ceased operations on September 26, 2019, after more than "
         "40 years of commercial operation.")


class APlantThatClosedIsNotACompanyThatClosed(unittest.TestCase):
    def test_the_plants_closing_is_not_its_operators(self):
        self.assertFalse(R.gone_says("Constellation", CRANE))
        self.assertFalse(R.gone_says("Holtec", "Holtec's Palisades plant ceased operations in May 2022."))
        self.assertFalse(R.gone_says("NextEra", "NextEra Energy's Duane Arnold Energy Center ceased operations in 2020 after a derecho."))

    def test_a_company_that_closed_still_is(self):
        self.assertTrue(R.gone_says("Natron", "Natron Energy ceased operations in September 2025."))
        self.assertTrue(R.gone_says("Natron", "Sodium-ion battery maker Natron Energy has shut down, its investors said."))
        self.assertTrue(R.gone_says("Powin", "Powin filed for Chapter 11 in June 2025."))

    def test_the_rule_in_the_run(self):
        r = T.FakeR(None)
        r.source("https://www.nrc.gov/facilities-safety/facility-finder/reactors/ccec", "Christopher M. Crane Clean Energy Center", cited=CRANE)
        r.source("https://www.example.org/natron", "Natron", cited="Natron Energy ceased operations in September 2025.")
        players = [{"name": "Constellation Energy"}, {"name": "Natron Energy"}]
        rounds = [{"company": "Constellation Energy"}, {"company": "Natron Energy"}]
        log = []
        kept, rows = R.gone_companies(r, players, rounds, log.append)
        self.assertEqual([p["name"] for p in kept], ["Constellation Energy"])
        self.assertEqual([x["company"] for x in rows], ["Constellation Energy"])


class AHeldGridAsThePlace(unittest.TestCase):
    """The owner's bar of 6 December stands: no held grid's figure. A company's own agreement is not the grid's figure."""

    def test_the_writer_keeps_the_agreement_and_cuts_the_grids_figure(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("placed = ev.place_only(s)", src)
        self.assertLess(src.index("placed = ev.place_only(s)"), src.index("gives a figure of a grid held for a license ({HELD_GRID.search(s).group(1)}); cut"))
        ev = R.ev
        own = "Meta entered into 20-year power purchase agreements for more than 2,600 megawatts from three Vistra nuclear plants in PJM."
        self.assertFalse(R.HELD_GRID.search(ev.place_only(own)))
        for grids in ("PJM's capacity auction cleared at USD 329 per MW-day.", "Load in PJM reached 160 GW in July 2026.",
                      "PJM approved 11 GW of large load requests.", "The MISO queue held 300 GW of requests."):
            self.assertEqual(ev.place_only(grids), grids)
            self.assertTrue(R.HELD_GRID.search(grids) and R.MEASURED.search(grids))


class OneFactIsNotDrawnTwice(unittest.TestCase):
    def test_what_a_series_measures_without_how_it_is_counted(self):
        a = R.measure_key("erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative")
        b = R.measure_key("erw:nrc_license_actions|nrc_uprates:US|approved_mwt_cumulative")
        self.assertEqual(a, b)
        self.assertEqual(R.measure_key("erw:ercot_large_load_status|ercot:large_load|observed_simultaneous_peak_mw"),
                         R.measure_key("erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw"))
        self.assertNotEqual(R.measure_key("erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|capacity_factor"),
                            R.measure_key("erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|time_adjusted_capacity"))
        self.assertNotEqual(a, R.measure_key("erw:nuclear_fleet_status|nuclear_fleet:US|reactors"))

    def test_the_rule_is_in_the_report(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("its series counts what trend {first_['n']}'s series counts, another way; left out of the report", src)
        self.assertIn("if len([x for x in trends if x[\"series\"]]) - 1 >= 2:", src)      # never down to one trend


class OneEventOneState(unittest.TestCase):
    def test_both_structure_calls_are_told(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertEqual(src.count("+ ONE_STATE"), 2)
        self.assertIn("has one state", R.ONE_STATE)
        self.assertIn("do not repeat a sentence across places", R.ONE_STATE)

    def test_the_pages_two_readers_refused_are_not_read(self):
        for url in ("https://www.iposcoop.com/x", "https://plymouthcountyobserver.substack.com/p/x", "https://www.nukeworker.com/outages/"):
            self.assertTrue(R.tb.blocked_host(url), url)
        self.assertFalse(R.tb.blocked_host("https://acompany.substack.com/p/our-announcement"))      # a company's own letter stays


class TheYearsPolicyUnderPolicy(unittest.TestCase):
    def test_the_kinds_and_the_actor(self):
        ev = R.ev
        self.assertIn("loan, guarantee, award or programme", ev.POLICY_KINDS)
        self.assertIn("law, tax guidance or tariff", ev.POLICY_KINDS)
        self.assertNotIn("agreement with a buyer or a supplier", ev.POLICY_KINDS)
        self.assertEqual(ev.actor_of("The Department of Energy launched UPRISE with Constellation Energy present.", "Constellation Energy; Department of Energy"),
                         "Department of Energy")
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("y.get(\"kind\") in ev.POLICY_KINDS", src)
        self.assertIn("if len(policy[\"actions\"]) >= 10:", src)


class ACompanyAtItsPlant(unittest.TestCase):
    def test_the_name_up_to_at_has_the_row(self):
        fact = {"text": "The companies are restart owners (NextEra Energy at Duane Arnold, Holtec International at Palisades and Gone Power at Old Mill) "
                        "and an uprate developer (Alva Energy).", "sources": ["S1"]}
        players = [{"name": n} for n in ("NextEra Energy", "Holtec International", "Alva Energy")]
        got = R.named_have_rows(fact, players, lambda *_: None)["text"]
        self.assertIn("NextEra Energy at Duane Arnold", got)
        self.assertIn("Holtec International at Palisades", got)
        self.assertNotIn("Gone Power", got)


class ASubsidiaryWithANoteOfItsOwn(unittest.TestCase):
    def test_a_passage_that_says_who_owns_it(self):
        r = T.FakeR(None)
        r.source("https://www.ans.org/news/x", "Google, Georgia Power announce partnership", cited="Georgia Power, a subsidiary of Southern Company, will uprate Vogtle and Hatch.")
        r.source("https://www.energy.gov/y", "Loan", cited="The loans go to Southern Company subsidiaries Alabama Power and Mississippi Power.")
        self.assertTrue(R.owned_by("Georgia Power", r))
        self.assertTrue(R.owned_by("Mississippi Power", r))
        self.assertFalse(R.owned_by("Southern Company", r))
        self.assertFalse(R.owned_by("Duke Energy", r))
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("owned = owned_by(name, r)", src)

    def test_an_operating_utility_named_for_its_state(self):
        for name in ("Georgia Power", "Alabama Power", "Mississippi Power", "Duke Energy Carolinas", "Entergy Louisiana", "Florida Power & Light", "Idaho Power"):
            self.assertTrue(R.operating_utility(name), name)
        for name in ("Southern Company", "Duke Energy", "Public Service Enterprise Group", "Constellation Energy", "Vistra Corp", "NextEra Energy", "Texas Pacific Land Corp",
                     "Pacific Gas and Electric Co"):
            self.assertFalse(R.operating_utility(name), name)


class ARatioIsShownAsItsPublisherPrintsIt(unittest.TestCase):
    def test_a_capacity_factor_in_percent(self):
        pts, unit, note = R.sr.ratio_as_percent([["2024-01-01", 0.908], ["2025-01-01", 0.911]], "ratio", "ERW table")
        self.assertEqual(pts, [["2024-01-01", 90.8], ["2025-01-01", 91.1]])
        self.assertEqual(unit, "percent")
        self.assertIn("ratio shown as percent", note)

    def test_any_other_series_is_untouched(self):
        for pts, unit in (([["2024", 0.5], ["2025", 1.4]], "ratio"), ([["2024", 0.5], ["2025", 0.6]], "MW"), ([["2024", 0.5], ["2025", None]], "ratio"), ([], "ratio")):
            self.assertEqual(R.sr.ratio_as_percent(pts, unit, "n"), (pts, unit, "n"))


class APercentSeriesHasNoCountForATwin(unittest.TestCase):
    def test_a_count_of_reactors_is_not_a_second_capacity_factor(self):
        s = {"title": "US nuclear capacity factor", "unit": "percent", "points": [["2024-01-01", 90.8], ["2025-01-01", 91.1]]}
        text = "As of March 2026, the United States had 94 operating commercial nuclear reactors at 54 nuclear power plants in 28 states."
        self.assertEqual(R.no_second_figure(text, s, lambda *_: None, "trend 3", every=True), text)


class ARoundTheCompaniesTableHoldsIsACapitalRow(unittest.TestCase):
    def test_the_row_from_the_rounds_own_words(self):
        row = R.round_row("Alva Energy", "Series A, USD 33 million, February 2026, led by Playground Global", ["S148", "S179"])
        self.assertEqual((row["date"], row["company"], row["kind"], row["amount"], row["investors"], row["sources"]),
                         ("2026-02", "Alva Energy", "Series A", "33 million USD", "Playground Global", ["S148", "S179"]))
        self.assertIsNone(R.round_row("Holtec International", "Initial public offering postponed, September 2026", ["S1"]))
        self.assertIsNone(R.round_row("X", "Series B, USD 50 million", ["S1"]))
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("row = round_row(p[\"name\"], got, p[\"sources\"])", src)

    def test_the_lead_does_not_say_no_private_round_above_one(self):
        rounds = [{"date": "2026-10-27", "company": "Constellation Energy", "kind": "Conditional loan commitment", "amount": "up to 5 billion USD",
                   "investors": "U.S. Department of Energy", "sources": ["S3"]},
                  {"date": "2026-02", "company": "Alva Energy", "kind": "Series A", "amount": "33 million USD", "investors": "Playground Global", "sources": ["S148"]}]
        fact = {"text": "Among the public money found is a conditional loan commitment of up to USD 5 billion to Constellation Energy. The rows hold no private rounds.", "sources": ["S3"]}
        got = R.capital_lead(fact, rounds, lambda *_: None)
        self.assertNotIn("no private", got["text"])
        self.assertTrue(got["text"].endswith("One private round is among the rows: Alva Energy's Series A of USD 33 million (February 2026)."), got["text"])
        self.assertEqual(got["sources"], ["S148", "S3"])
        same = {"text": "The rows are loans and one venture round.", "sources": ["S3"]}
        self.assertEqual(R.capital_lead(same, rounds, lambda *_: None), same)


class AnOrderOfTheYearUnderPolicyOnce(unittest.TestCase):
    def test_the_body_a_sentence_opens_with(self):
        self.assertEqual(R.ev.opens_with("The Public Utility Commission of Texas approved rules for the state's grid operator."), "Public Utility Commission of Texas")
        self.assertEqual(R.ev.opens_with("ERCOT transmitted conditional classifications for each large load."), "ERCOT")
        self.assertEqual(R.ev.opens_with("The Federal Energy Regulatory Commission found that the rules appeared to be inadequate."), "Federal Energy Regulatory Commission")
        self.assertEqual(R.ev.opens_with("in June the rules changed"), "")
        self.assertEqual(R.ev.actor_of("ERCOT transmitted conditional classifications.", ""), "ERCOT")
        self.assertEqual(R.ev.actor_of("The NRC approved the request of Holtec.", "Holtec; NRC"), "NRC")

    def test_the_same_day_and_the_same_body_is_one_action(self):
        a = {"date": "2026-06-18", "agency": "PUCT", "title": "PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users"}
        self.assertTrue(R.same_action(a, "2026-06-18", "Public Utility Commission of Texas"))
        self.assertFalse(R.same_action(a, "2026-06-18", "Federal Energy Regulatory Commission"))
        self.assertFalse(R.same_action(a, "2026-06", "Public Utility Commission of Texas"))
        self.assertFalse(R.same_action(a, "2026-09-24", "Public Utility Commission of Texas"))
        b = {"date": "2026-12-03", "agency": "Nuclear Regulatory Commission", "title": "A final rule took effect."}
        self.assertTrue(R.same_action(b, "2026-12-03", "NRC"))


class ATitleSaysWhatItsSeriesShows(unittest.TestCase):
    CF = {"title": "US nuclear capacity factor", "unit": "percent", "freq": "P1Y",
          "points": [[f"{y}-01-01", v] for y, v in zip(range(2015, 2026), (92.3, 92.3, 92.3, 92.5, 93.4, 92.4, 92.8, 92.7, 93.0, 90.8, 91.1))]}
    COUNT = {"title": "power uprates the NRC has approved in total, United States", "unit": "count", "freq": "P1Y",
             "points": [[f"{y}-01-01", v] for y, v in zip(range(2018, 2026), (164, 166, 168, 172, 172, 172, 172, 172))]}

    def test_high_over_the_second_lowest_value(self):
        got = R.title_direction("The fleet capacity factor remains high", self.CF, lambda *_: None, "trend 3 title")
        # chain 930 (C91): a rank is said against the years it is drawn from, never "since" the first of them
        self.assertEqual(got, "US nuclear capacity factor rose in 2025, its second lowest of any year from 2015 to 2025")
        top = dict(self.CF, points=self.CF["points"][:5])
        self.assertEqual(R.title_direction("The fleet capacity factor remains high", top, lambda *_: None, "t"), "The fleet capacity factor remains high")

    def test_a_count_that_has_stood_still_for_years(self):
        got = R.title_direction("Power uprates the NRC has approved in total did not change in 2025", self.COUNT, lambda *_: None, "trend 1 title")
        self.assertEqual(got, "Power uprates the NRC has approved in total did not change from 2021 to 2025")
        got = R.title_direction("Approved uprates keep rising", self.COUNT, lambda *_: None, "trend 1 title")
        self.assertEqual(got, "Power uprates the NRC has approved in total did not change from 2021 to 2025")

    def test_a_comparison_with_a_place_the_series_does_not_name(self):
        s = {"title": "median months from interconnection request to operation, generation projects, ercot", "unit": "month", "freq": "P1Y",
             "points": [["2023-01-01", 40.0], ["2024-01-01", 43.5], ["2025-01-01", 48.1]]}
        got = R.title_direction("Texas power plants connect faster than the California ones", s, lambda *_: None, "trend 2 title")
        self.assertNotIn("California", got)
        self.assertTrue(got.endswith("rose in 2025"), got)
        kept = "Median wait in ERCOT is longer than a decade ago"
        self.assertEqual(R.title_direction(kept, s, lambda *_: None, "t"), kept)

    def test_a_highest_in_the_series_first_year(self):
        s = {"title": "reactors operating at the year's end", "unit": "count", "points": [["2007-01-01", 104], ["2015-01-01", 99], ["2025-01-01", 94]]}
        got = R.window_edge("The United States had 94 operating reactors at the end of 2025. The highest count was 104 in 2007.", s, lambda *_: None, "t")
        self.assertTrue(got.endswith("The highest count was 104 in 2007. The series begins in 2007."))
        kept = "The count was 94 at the end of 2025, against 99 in 2015."
        self.assertEqual(R.window_edge(kept, s, lambda *_: None, "t"), kept)
        said = "The count was highest in 2007, where the series begins in 2007."
        self.assertEqual(R.window_edge(said, s, lambda *_: None, "t"), said)


class TheEarlierValueAfterTheComparison(unittest.TestCase):
    def test_a_value_in_brackets_after_a_percent(self):
        self.assertEqual(R.base_after_percent("CAISO solar output curtailed in November 2026 was 192,592 MWh, 747% (22,747 MWh) more than in November 2025."),
                         "CAISO solar output curtailed in November 2026 was 192,592 MWh, 747% more than the 22,747 MWh of November 2025.")
        self.assertEqual(R.base_after_percent("It was 17,266 MW, 15% (15,039 MW) more than in October 2025."), "It was 17,266 MW, 15% more than the 15,039 MW of October 2025.")
        same = "It rose 15% (to 17,266 MW) from October 2025."
        self.assertEqual(R.base_after_percent(same), same)
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("weighty.add((iso, part))", src)
        self.assertIn("it takes the row's date", src)


class OneRoundOneRowAndAPlaceBeforeTheTotal(unittest.TestCase):
    """Both readers of storage try 5: Peak Energy's one Series B stood as two Capital rows; Texas was named in the scope
    and not measured, since the table's national total and California had taken its two charts."""

    def test_two_rows_of_one_round_are_one(self):
        rows = [{"date": "2026-11-25", "company": "Peak Energy", "kind": "Series B expanded to a total of 157 million: 132 million equity and a 25 million debt facility",
                 "amount": "157 million USD", "investors": "HSBC (arranged the debt facility)", "sources": ["S10"]},
                {"date": "2026-10", "company": "Peak Energy", "kind": "Series B, sodium-ion storage", "amount": "108 million USD",
                 "investors": "GM Ventures (lead), Eclipse", "sources": ["S6"]},
                {"date": "2026-07", "company": "Antora Energy", "kind": "Series C", "amount": "550 million USD", "investors": "G2 Venture Partners", "sources": ["S3"]},
                {"date": "2025-12", "company": "Peak Energy", "kind": "Series A", "amount": "55 million USD", "investors": "Xora Innovation", "sources": ["S9"]}]
        said = []
        got = R.one_row_a_round(rows, said.append)
        self.assertEqual([(x["company"], x["date"]) for x in got], [("Peak Energy", "2026-11-25"), ("Antora Energy", "2026-07"), ("Peak Energy", "2025-12")])
        self.assertEqual(got[0]["amount"], "157 million USD")
        self.assertEqual(got[0]["investors"], "GM Ventures (lead), Eclipse; HSBC (arranged the debt facility)")
        self.assertEqual(got[0]["sources"], ["S10", "S6"])
        self.assertEqual(len(said), 1)

    def test_a_place_takes_the_chart_of_the_national_total(self):
        ids = {n: f"erw:storage_buildout_monthly|{e}|battery_operating_mw" for n, e in ((1, "us:total"), (2, "iso:caiso"), (3, "iso:ercot"))}
        by_id = {i: {"id": i, "source": "ERW", "table": "storage_buildout_monthly", "entity": i.split("|")[1], "variable": "battery_operating_mw"} for i in ids.values()}
        said = []
        got = R.sr.one_chart_a_measure({n: {"id": i} for n, i in ids.items()}, by_id, said.append)
        self.assertEqual(sorted(got), [2, 3])
        self.assertIn("the place is drawn and the total is not", said[0])
        # three places of one table, no total among them: the third is refused as before
        ids = {n: f"erw:storage_buildout_monthly|iso:{e}|battery_operating_mw" for n, e in ((1, "caiso"), (2, "ercot"), (3, "spp"))}
        by_id = {i: {"id": i, "source": "ERW", "table": "storage_buildout_monthly", "entity": i.split("|")[1], "variable": "battery_operating_mw"} for i in ids.values()}
        self.assertEqual(sorted(R.sr.one_chart_a_measure({n: {"id": i} for n, i in ids.items()}, by_id, said.append)), [1, 2])


class WhatTheStageRankedFirstStays(unittest.TestCase):
    """Storage run a58af6: the scope check left out Form Energy's round and kept its row, left out Antora Energy, which
    the scope's own sub-segments named, and the Capital lead called a private equity firm's commitment public money."""

    class Run:
        year_events = [{"date": "2026-08", "what": "Form Energy raised USD 750 million in Series G funding.", "kind": "private round or project finance", "rank": 1, "ids": ["S12"]},
                       {"date": "2026-07", "what": "Antora Energy closed a USD 550 million Series C round.", "kind": "private round or project finance", "rank": 1, "ids": ["S5"]},
                       {"date": "2026-03-31", "what": "Georgia Power started construction of a battery.", "kind": "construction", "rank": 3, "ids": ["S2"]}]

    def test_an_event_of_a_company_the_check_kept(self):
        line = lambda d, t, s: {"date": d, "text": {"text": t, "sources": s}}      # noqa: E731
        changed = [line("2026-08", "Form Energy raised USD 750 million in Series G funding.", ["S12", "S67"]),
                   line("2026-08", "Base Power raised USD 1 billion in a Series D.", ["S75"])]
        players = [{"name": "Form Energy"}, {"name": "Base Power"}]
        said = []
        # the check kept Form Energy and placed Base Power outside: Form Energy's round stays, Base Power's goes with it
        got = R.stage_keeps(self.Run, changed, {1: "funding driven by data center demand", 2: "home batteries"}, said.append, players, {2: "home batteries"})
        self.assertEqual(got, {2: "home batteries"})
        self.assertIn("kept the company", said[0])

    def test_a_company_the_scope_names(self):
        sc = {"in_scope": [{"item": "Utility-scale battery storage"}], "sub_segments": [{"name": "Thermal storage", "what": "Thermal batteries such as Antora Energy's."}]}
        players = [{"name": "Antora Energy"}, {"name": "Sunrun"}]
        said = []
        got = R.stage_keeps_company(self.Run, sc, players, {1: "thermal storage is outside", 2: "home batteries"}, said.append)
        self.assertEqual(got, {2: "home batteries"})
        self.assertIn("the scope's own lines name it", said[0])

    def test_a_qualifier_marks_nothing_alone(self):
        # "Electric vehicles" in the out lines was read as "electric" and matched the Electric Reliability Council of Texas
        self.assertIn("electric", R._QUALIFIERS)
        self.assertNotIn("transmission", R._QUALIFIERS)
        code = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("outside = [two.get(w + \"s\", two.get(w, w)) if w in _QUALIFIERS else w for w in outside]", code)

    def test_public_money_is_not_private_equity(self):
        fact = {"text": "The largest public money in the rows is the Liminal Energy capital commitments of USD 200 million in January 2026, backed by private equity. "
                        "The largest private round is the Form Energy Series G of USD 750 million in August 2026.", "sources": ["S1"]}
        rows = [{"company": "Form Energy", "kind": "Series G", "amount": "750 million USD", "investors": "T. Rowe Price"}]
        got = R.largest_checked(fact, rows, [], [].append)
        self.assertEqual(got["text"], "The largest private round is the Form Energy Series G of USD 750 million in August 2026.")


class AFigureStandsOnAPageAReaderKnows(unittest.TestCase):
    """Both readers of storage try 5 and of datacenter try 5: a town count from vendors' blogs, a revenue figure from
    one unnamed report, a queue's size from an unsigned post."""

    SRC = {"S1": {"url": "https://carina.energy/bess-moratoriums/other-states/"}, "S2": {"url": "https://hs.getobedio.com/blog/battery-storage"},
           "S3": {"url": "https://www.irs.gov/pub/irs-drop/n-26-15.pdf"}, "S4": {"url": "https://slb-inc.com/the-ultimate-guide/"},
           "S5": {"url": "https://investor.vistracorp.com/2026-01-09-Vistra-and-Meta"}, "S6": {"url": "https://www.utilitydive.com/news/x/1/"}}

    def test_a_risk_and_a_question_with_a_figure(self):
        risks = [{"risk": "Local moratoriums", "how": "About one-fifth of the 101 towns have passed moratoriums.", "sources": ["S1", "S2"]},
                 {"risk": "Sourcing rules", "how": "At least 55% of component costs must come from other sources.", "sources": ["S3", "S4"]},
                 {"risk": "Local opposition", "how": "Towns may refuse a site.", "sources": ["S1"]},
                 {"risk": "A contract may end", "how": "Vistra may end the agreement after 20 years.", "sources": ["S5"]}]
        qs = [{"question": "How will developers manage?", "why": {"text": "One report puts revenue at USD 55 per kW.", "sources": ["S2"]}},
              {"question": "What will the rule require?", "why": {"text": "The notice of 12 February 2026 gives interim rules.", "sources": ["S6"]}}]
        trends = [{"n": 1, "title": "A queue remains large", "series": None, "fact": {"text": "About 2,060 GW wait.", "sources": ["S2"]}},
                  {"n": 2, "title": "Batteries rise", "series": {"id": "erw:x|y|z"}, "fact": {"text": "17,266 MW in October 2026.", "sources": ["S1", "E1"]}},
                  {"n": 3, "title": "A rule is near", "series": None, "fact": {"text": "The agency said 12 rules wait.", "sources": ["S3"]}}]
        said = []
        r_, q_, t_ = R.figure_floor(risks, qs, trends, self.SRC, said.append)
        self.assertEqual([x["risk"] for x in r_], ["Sourcing rules", "Local opposition", "A contract may end"])      # a vendor's page beside the agency's stays; no figure, no floor; the company's own host is primary
        self.assertEqual([x["question"] for x in q_], ["What will the rule require?"])
        self.assertEqual([(t["n"], t["title"]) for t in t_], [(1, "Batteries rise"), (2, "A rule is near")])
        self.assertEqual(len(said), 3)

    def test_a_page_paid_for_and_a_roundup_of_a_licensed_database(self):
        self.assertTrue(R.tb.blocked_host("https://www.powermag.com/partner-content/the-engineering-details/"))
        self.assertFalse(R.tb.blocked_host("https://www.powermag.com/a-fire-at-moss-landing/"))
        self.assertTrue(R.tb.blocked_host("https://castleplacement.com/top-10-infrastructure-capital-raises/"))
        self.assertFalse(R.tb.blocked_host("https://app.dealroom.co/companies/x"))      # the ruling of 8 October: a data vendor stays readable and labeled


class OneLineAnEventAndNoRemarks(unittest.TestCase):
    def test_two_lines_of_one_month_that_open_alike_are_one_event(self):
        line = lambda d, t, s: {"date": d, "text": {"text": t, "sources": s}}      # noqa: E731
        said = []
        got = R.one_line_an_event([
            line("2026-09-18", "Workers at the Moss Landing Power Plant in California spotted a flare-up on 18 September 2026.", ["S15", "S41"]),
            line("2026-09", "Workers at the Moss Landing Power Plant in California spotted a flare-up at about 6 a.m.", ["S15", "S2"]),
            line("2026-07", "Antora Energy closed a USD 550 million Series C round.", ["S5"]),
            line("2026-07", "Antora Energy closed a second site.", ["S6"])], said.append)
        self.assertEqual([x["date"] for x in got], ["2026-09-18", "2026-07", "2026-07"])
        self.assertEqual(got[0]["text"]["sources"], ["S15", "S41", "S2"])
        self.assertEqual(len(said), 1)

    def test_a_rule_the_stage_ranked_first_is_not_left_out_by_the_scope_check(self):
        class Run:
            year_events = [{"date": "2026-02-12", "rank": 1, "kind": "law, tax guidance or tariff", "ids": ["S19"]},
                           {"date": "2026-08", "rank": 1, "kind": "private round or project finance", "ids": ["S75"]}]
        line = lambda d, t, s: {"date": d, "text": {"text": t, "sources": s}}      # noqa: E731
        changed = [line("2026-02-12", "The Treasury and the Internal Revenue Service issued Notice 2026-15.", ["S19"]),
                   line("2026-08", "Base Power: Series D, USD 1 billion.", ["S75"])]
        said = []
        self.assertEqual(R.stage_keeps(Run(), changed, {1: "regulatory in nature", 2: "home batteries"}, said.append), {2: "home batteries"})
        self.assertEqual(len(said), 1)

    def test_a_line_takes_the_day_its_own_sentence_names_and_a_risk_finds_the_stages_sentence(self):
        line = lambda d, t, s: {"date": d, "text": {"text": t, "sources": s}}      # noqa: E731
        got = R.day_from_own_text([line("2026-10", "Oregon Governor Tina Kotek ordered regulators on 14 October 2026 to pause permits.", ["S63"]),
                                   line("2026-09", "A filing of 3 August 2026 was answered.", ["S1"])], lambda *_: None)
        self.assertEqual([x["date"] for x in got], ["2026-10-14", "2026-09"])
        events = [{"date": "2026-11", "what": "Five grid operators filed proposals responding to Federal Energy Regulatory Commission show cause orders.", "ids": ["S70"]},
                  {"date": "2026-11-17", "what": "Texas Commission on Environmental Quality resumed reviewing permits.", "ids": ["S70"]},
                  {"date": "2026-08", "what": "Texas Governor Greg Abbott announced a moratorium.", "ids": ["S59"]}]
        twin = R.stage_twin("Five grid operators filed responses to its show cause orders on 13 and 16 November 2026.", "2026-11-16", ["S186", "S70"], events)
        self.assertEqual(twin["date"], "2026-11")
        self.assertIsNone(R.stage_twin("Five grid operators filed responses.", "2026-11-16", ["S5"], events))       # no page in common
        self.assertEqual(R.stage_twin("Texas froze new grid approvals on 3 August 2026.", "2026-08-03", ["S59"], events)["date"], "2026-08")

    def test_a_title_that_compares_with_a_second_quantity_is_written_from_the_series(self):
        s = {"title": "ERCOT's approved large loads' own monthly peaks added together", "unit": "MW", "freq": "P1M",
             "points": [("2025-05-28", 3489.0), ("2025-11-19", 4185.0), ("2026-06-19", 3900.0)]}
        said = []
        got = R.title_direction("Approved large loads in ERCOT draw less than their approvals", s, said.append, "trend 1 title")
        self.assertNotIn("approvals", got)
        self.assertTrue(any("cannot show" in x for x in said))

    def test_a_held_grid_beside_another_grid_is_not_a_place(self):
        s = "Active projects in PJM and ERCOT wait 36 to 48 months in the zones where datacenters are growing."
        self.assertEqual(R.ev.place_only(s), s)      # stays whole, and the writer's check cuts it for the held grid's figure
        t = "Vistra signed an agreement for 2,176 MW from three nuclear plants in the PJM Interconnection."
        self.assertNotIn("PJM", R.ev.place_only(t))

    def test_a_remark_about_the_notes_is_no_investor(self):
        self.assertEqual(R.no_remark_parts("HSBC (arranged the debt facility); equity investors not named in this passage"), "HSBC (arranged the debt facility)")
        self.assertEqual(R.no_remark_parts("HSBC Bank USA; SMBC"), "HSBC Bank USA; SMBC")
        self.assertEqual(R.no_remark_parts({"missing": "not_disclosed"}), {"missing": "not_disclosed"})


class WhatACompanyWithoutAStatusIs(unittest.TestCase):
    SOURCES = {"u1": {"id": "S7", "url": "u1", "title": "Jupiter Power closes financing", "cited": ["Jupiter Power, a BlackRock portfolio company, closed a facility."]},
               "u2": {"id": "S8", "url": "u2", "title": "About us", "cited": ["Georgia Power is the largest subsidiary of Southern Company."]},
               "u3": {"id": "S9", "url": "u3", "title": "Vistra to expand", "cited": ["Vistra Corp. (NYSE: VST) said it will expand Moss Landing."]},
               "u4": {"id": "S10", "url": "u4", "title": "Arevon builds", "cited": ["Arevon started construction of a battery in California."]}}

    def test_a_status_is_kept_only_where_a_cited_passage_says_it(self):
        read = R.status_read
        self.assertEqual(read("Jupiter Power", {"status": "Private", "owner": "BlackRock", "sources": ["S7"]}, self.SOURCES),
                         {"status": "Private", "owner": "BlackRock", "ticker": "", "sources": ["S7"]})
        self.assertEqual(read("Georgia Power Company", {"status": "Subsidiary", "owner": "Southern Company", "sources": ["S8"]}, self.SOURCES)["owner"], "Southern Company")
        # a listing is never taken from the pass: the ticker goes on to the SEC list's check
        self.assertEqual(read("Vistra Energy", {"status": "Public", "ticker": "NYSE: VST", "sources": ["S9"]}, self.SOURCES),
                         {"status": "", "owner": "", "ticker": "VST", "sources": ["S9"]})
        # the passage names the company and says nothing of what it is: nothing is taken
        self.assertIsNone(read("Arevon", {"status": "Private", "owner": "", "sources": ["S10"]}, self.SOURCES))
        # the answer cites a page that does not name the company
        self.assertIsNone(read("Arevon", {"status": "Private", "sources": ["S7"]}, self.SOURCES))
        self.assertIsNone(read("Jupiter Power", {"status": "no page found", "sources": ["S7"]}, self.SOURCES))
        # an owner the passage does not name is not written
        self.assertEqual(read("Jupiter Power", {"status": "Private", "owner": "Macquarie", "sources": ["S7"]}, self.SOURCES)["owner"], "")

    def test_a_page_of_the_pass_the_answer_did_not_cite_may_say_it(self):
        src = {"a": {"id": "S20", "url": "a", "title": "BlackRock buys US battery storage developer Jupiter Power", "cited": []},
               "b": {"id": "S21", "url": "b", "title": "10-K", "cited": ["NextEra Energy also owns a competitive clean energy business, NextEra Energy Resources, LLC."]},
               "c": {"id": "S22", "url": "c", "title": "Prospectus", "cited": ["Vistra's common stock is listed on the New York Stock Exchange under the ticker symbol \"VST\"."]},
               "d": {"id": "S23", "url": "d", "title": "Arevon acquires a 200 MW project from a developer", "cited": []}}
        pool = ["S20", "S21", "S22", "S23"]
        self.assertEqual(R.status_read("Jupiter Power", {"status": "Private", "owner": "BlackRock", "sources": []}, src, pool),
                         {"status": "Private", "owner": "BlackRock", "ticker": "", "sources": ["S20"]})
        self.assertEqual(R.status_read("NextEra Energy Resources", {"status": "Subsidiary", "owner": "NextEra Energy", "sources": []}, src, pool)["sources"], ["S21"])
        self.assertEqual(R.status_read("Vistra Energy", {"status": "Public", "ticker": "VST", "sources": []}, src, pool)["ticker"], "VST")
        # the company bought something: that says nothing of who owns the company
        self.assertIsNone(R.status_read("Arevon", {"status": "Private", "sources": []}, src, pool))

    def test_the_companies_asked_about_are_those_with_no_status(self):
        m2 = {"incumbents": {"players": [{"name": "A Co", "status": "Not stated"}, {"name": "B Co", "status": "Public"}, {"name": "C Co", "status": ""}]}}
        self.assertEqual(R.no_status_names(m2), ["A Co", "C Co"])
        self.assertIn("Never guess and never answer from memory", " ".join(R.STATUS_SEARCH.split()))


class TheYearToDateOfAMonthlyFlow(unittest.TestCase):
    def test_the_sum_of_the_months_to_date_and_of_the_same_months_a_year_before(self):
        vals = [[f"2025-{m:02d}-01", 100.0] for m in range(1, 13)] + [[f"2026-{m:02d}-01", 150.0] for m in range(1, 12)]
        got = R.sr.year_to_date(vals, "MWh")
        self.assertEqual(len(got), 1)
        self.assertIn("sum of January to November 2026: 1650.0", got[0])
        self.assertIn("sum of January to November 2025: 1100.0", got[0])
        self.assertIn("50% (50.0%)", got[0])
        self.assertEqual(R.sr.year_to_date(vals, "MW"), [])                 # a level, not a flow
        self.assertEqual(R.sr.year_to_date(vals[3:], "MWh"), [])            # a month of the year before is not held
        s = {"title": "CAISO solar output curtailed in the month", "unit": "MWh", "source": "ERW", "freq": "P1M", "points": vals}
        self.assertIn("sum of January to November 2026", R.sr.describe(s))
        self.assertIn("sum of January to November 2026", R.sr.describe(s, for_writer=True))


class TheReferencesAreWhatTheReportCites(unittest.TestCase):
    def test_every_cited_id_and_no_other(self):
        report = {"sources": [{"id": "S99"}], "trends": [{"fact": {"text": "x", "sources": ["S1", "E1"]}, "sources": ["S2"]}],
                  "timing": {"changed": [{"date": "2026-09", "text": {"text": "y", "sources": ["S85"]}}]}, "capital": {"rounds": [{"sources": ["S3"], "investors": {"missing": "x"}}]}}
        self.assertEqual(R.cited_ids(report), {"S1", "S2", "S3", "S85", "E1"})

    def test_a_page_with_no_title_of_its_own(self):
        self.assertEqual(R.page_title("Nrc", "https://www.nrc.gov/sites/default/files/cdn/doc-collection-news/2026/26-061.pdf"), "nrc.gov: 26-061.pdf")
        self.assertEqual(R.page_title("January 2026", "https://www.nrc.gov/docs/ML2600/ML26009A086.pdf"), "nrc.gov: ML26009A086.pdf")
        self.assertEqual(R.page_title("This section of the FEDERAL REGISTER", "https://www.govinfo.gov/content/pkg/FR-2026-04-15/pdf/2026-07301.pdf"), "govinfo.gov: 2026-07301.pdf")
        self.assertEqual(R.page_title("Power uprate", "https://www.nrc.gov/x"), "Power uprate")


class TheListsOwnAnd(unittest.TestCase):
    def test_one_and(self):
        fact = {"text": "The companies are fleet owners planning uprates (Gone Power, Vistra and Southern Company), restart owners and operators "
                        "(NextEra Energy and Holtec International), and an uprate technology developer (Alva Energy).", "sources": ["S1"]}
        players = [{"name": n} for n in ("Vistra", "Southern Company", "NextEra Energy", "Holtec International", "Alva Energy")]
        got = R.named_have_rows(fact, players, lambda *_: None)["text"]
        self.assertNotIn("and and", got)
        self.assertNotIn("Gone Power", got)
        self.assertIn("(NextEra Energy and Holtec International) and an uprate technology developer (Alva Energy).", got)


if __name__ == "__main__":
    unittest.main()
