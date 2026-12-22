"""Session 17200 (chain 875, lab-desktop window 2): the year a report on a niche was missing, and why.

Energy Research Warehouse (ERW). No model call, no network: the researcher is a stand-in whose answers are written here.
docs/state/c875/missing_year.md read every verdict of the 18 failed tries and found the year's events lost in five ways.
These tests hold the mends:
  - the pages the stage holds are read again for the events they state (--from-pages): no search, no request, and only
    a primary page fetched whole;
  - a fresh reader is shown the niche and the twelve months and no list (--blind-check); each of its leads is matched
    to the store, or searched on primary hosts, or written down as not found, and a lead is never a fact;
  - in the writer's run, an event that opens with the key word of a kept company and is about that company's own
    capital stays, a purchase of another business does not; a second-rank line dated by its month is listed when a
    passage writes that month; a change "than a decade earlier" stands only on the series' own values.
"""

import datetime as dt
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


EV = _load("erw_thesis_events", "warehouse", "thesis", "events.py")
TODAY = dt.date(2026, 12, 11)


class Stand(EV.tb.Researcher):
    """A researcher with no client: its searches are the test's own."""

    def __init__(self, passes):
        self.sources, self.erw, self.cost, self.calls, self.searches, self.model = {}, [], 0.0, 0, 0, "writer"
        self.passes, self.asked, self.researched = list(passes), [], []
        self.log = lambda *_: None

    def research(self, what, system, prompt, max_searches, erw_tools=True, max_turns=24, model=None, domains=None):
        self.researched.append((what, prompt, domains))
        notes, pages = self.passes.pop(0)
        for url, title, age, passage in pages:
            self.source(url, title, age, passage)
        return notes


def stand_json(answers):
    def ask(r, what, system, user, schema, model=None, max_tokens=8000):
        r.asked.append((what, system, user))
        return answers.pop(0)
    return ask


VISTRA = {"date": "2026-01-09", "what": "Vistra and Meta signed 20-year power purchase agreements for 2,176 MW and 433 MW of uprates at Perry, Davis-Besse and Beaver Valley",
          "kind": EV.KINDS[0], "rank": 1, "parties": "Vistra; Meta; Palisades",
          "sources": [{"url": "https://investor.vistracorp.com/2026-01-09-agreements", "title": "Vistra and Meta Announce Agreements", "page_age": "2026-01-09",
                       "passages": ["20-year power purchase agreements for 2,176 MW and 433 MW of uprates at Perry, Davis-Besse and Beaver Valley"],
                       "read": True, "retrieved": "2026-12-10", "primary": "company release"}],
          "found_by": "search", "lead": "", "day": "2026-12-10"}

NRC_PAGE = ("NRC News, August 21, 2026. No. 26-041. NRC Finds Chilled Work Environment at Palisades. "
            "The Nuclear Regulatory Commission found on August 21, 2026 that a chilled work environment existed at the Palisades plant in Michigan, "
            "where staff were reluctant to raise safety concerns during the work to restart the reactor. "
            "The agency asked the licensee to respond within 30 days. "
            "The NRC's mission is to protect public health and safety. Contact the Office of Public Affairs for more.")


class FromPages(unittest.TestCase):
    def setUp(self):
        self._ask = EV.ask_json

    def tearDown(self):
        EV.ask_json = self._ask

    def store(self):
        store = EV.load_store(None, "nuclear restarts and uprates", "US")
        EV.add_event(store, dict(VISTRA))
        return store

    def test_a_kept_primary_page_is_read_for_the_event_it_states(self):
        pages = {"pages": {
            "https://www.nrc.gov/reading-rm/doc-collections/news/2026/26-041.html": {"text": NRC_PAGE, "state": "fetched", "truncated": False},
            "https://www.foley.com/insights/palisades-restart": {"text": "Our note on Palisades: on August 21, 2026 the NRC acted at Palisades. " * 3,
                                                                 "state": "fetched", "truncated": False},
            "https://www.nrc.gov/cut-short.html": {"text": "Palisades restart: the page was cut short in 2026 and holds only part of it. " * 3,
                                                   "state": "fetched", "truncated": True},
        }}
        row = {"date": "2026-08-21", "what": "The Nuclear Regulatory Commission found a chilled work environment at the Palisades plant",
               "kind": EV.KINDS[5], "parties": "Nuclear Regulatory Commission; Palisades", "rank": 1, "sources": ["S1"], "lead": 0}
        EV.ask_json = stand_json([{"events": [row]}])
        r = Stand([])
        store = self.store()
        log = []
        got = EV.from_pages(r, "nuclear restarts and uprates", "US", store, pages, log.append, today=TODAY)
        self.assertEqual(got["pages"], 1)                                     # the law firm's note and the page cut short are not read
        self.assertEqual(got["new"], 1)
        self.assertEqual(r.researched, [])                                    # no search
        listed = r.asked[0][2]
        self.assertIn("chilled work environment", listed)
        self.assertNotIn("foley.com", listed)
        self.assertNotIn("cut-short", listed)
        e = next(e for e in store["events"] if e["date"] == "2026-08-21")
        self.assertEqual(e["found_by"], "page held")
        self.assertEqual(e["sources"][0]["url"], "https://www.nrc.gov/reading-rm/doc-collections/news/2026/26-041.html")
        self.assertEqual(store["passes"][-1]["search"], False)

    def test_an_event_the_page_does_not_date_is_not_stored(self):
        pages = {"pages": {"https://www.nrc.gov/reading-rm/doc-collections/news/2026/26-041.html": {"text": NRC_PAGE, "state": "fetched", "truncated": False}}}
        row = {"date": "2026-09-30", "what": "The licensee answered the Nuclear Regulatory Commission about the Palisades work environment",
               "kind": EV.KINDS[5], "parties": "Palisades", "rank": 2, "sources": ["S1"], "lead": 0}
        EV.ask_json = stand_json([{"events": [row]}])
        store = self.store()
        got = EV.from_pages(Stand([]), "nuclear restarts and uprates", "US", store, pages, lambda *_: None, today=TODAY)
        self.assertEqual(got["new"], 0)
        self.assertFalse(any(e["date"] == "2026-09-30" for e in store["events"]))
        self.assertTrue(any(x["date"] == "2026-09-30" for x in store["left_out"]))

    def test_the_passages_name_the_niche(self):
        text = ("The weather was fine all year. " * 5 + "Palisades loaded fuel on 30 August 2026. "
                + "Perry and Palisades were both named in 2019. " + "An unrelated sentence about lunch menus at the cafeteria. ")
        got = EV.page_passages(text, ["palisades", "perry"], TODAY)
        self.assertIn("Palisades loaded fuel on 30 August 2026.", got)
        self.assertIn("Perry and Palisades", got)
        self.assertNotIn("weather", got)
        self.assertNotIn("lunch", got)
        self.assertEqual(EV.page_passages(text, ["vogtle"], TODAY), "")
        short = EV.page_passages(text, ["palisades", "perry"], TODAY, most_chars=60)
        self.assertEqual(short, "Palisades loaded fuel on 30 August 2026.")      # the dated sentence first

    def test_a_day_written_without_its_year(self):
        texts = ["Fuel loading began at Palisades on 30 August, and the NRC has given the company the go-ahead."]
        self.assertTrue(EV.day_without_year("2026", "08", "30", texts, ["2026-09-17"]))
        self.assertFalse(EV.day_without_year("2026", "08", "30", texts, ["2027-09-17"]))           # the page is of another year
        self.assertFalse(EV.day_without_year("2026", "08", "30", texts, ["2026-08-29"]))           # the page is older than the day
        self.assertFalse(EV.day_without_year("2026", "08", "30", ["It began on 30 August 2025."], ["2026-09-17"]))
        self.assertEqual(EV.date_checked("2026-08-30", texts, [], TODAY, ["September 17, 2026\nHoltec postpones market launch\n" + texts[0]], cited=texts), "2026-08-30")

    def test_a_dateline_after_its_weekday(self):
        self.assertEqual(EV.dateline("About WNN\nHOME / CORPORATE\nHoltec postpones planned stock market launch\nThursday, 17 September 2026\nHoltec Nuclear"), "2026-09-17")
        self.assertEqual(EV.dateline("Headline\nThe governor's Thursday, 17 September 2026 directive paused approvals"), "")

    def test_the_day_a_passage_writes_wins(self):
        store = EV.load_store(None, "n", "US")
        held = {"date": "2026-09-01", "what": "Holtec International began loading fuel into the reactor at the Palisades nuclear power plant.",
                "kind": EV.KINDS[9], "rank": 2, "parties": "Holtec International; Palisades",
                "sources": [{"url": "https://www.world-nuclear-news.org/articles/fuel-loading-under-way", "title": "t", "page_age": "100 days ago",
                             "passages": ["Fuel loading under way for Palisades restart, Holtec announces"], "read": True, "retrieved": "2026-12-10",
                             "primary": "trade or business press"}], "found_by": "search", "lead": "", "day": "2026-12-10"}
        EV.add_event(store, held)
        again = dict(held, date="2026-08-30", what="Holtec International began fuel loading at the Palisades nuclear plant.",
                     sources=[{"url": "https://www.world-nuclear-news.org/articles/holtec-postpones-market-launch", "title": "t", "page_age": "2026-09-17",
                               "passages": ["Fuel loading began at Palisades on 30 August."], "read": True, "retrieved": "2026-12-11",
                               "primary": "trade or business press"}])
        self.assertFalse(EV.add_event(store, again))
        self.assertEqual(len(store["events"]), 1)
        self.assertEqual(store["events"][0]["date"], "2026-08-30")
        self.assertEqual(len(store["events"][0]["sources"]), 2)

    def test_lines_held_twice_are_tidied_into_one(self):
        src = lambda u, p: [{"url": u, "title": "t", "page_age": "", "passages": [p], "read": True, "retrieved": "2026-12-11", "primary": "trade or business press"}]  # noqa: E731
        a = {"date": "2026-09-01", "what": "Holtec International began loading fuel into the reactor at the Palisades nuclear power plant.",
             "kind": EV.KINDS[9], "rank": 2, "parties": "Holtec International", "sources": src("https://a.example/1", "Fuel loading under way"),
             "found_by": "search", "lead": "", "day": "2026-12-10"}
        b = {"date": "2026-08-30", "what": "Holtec International began loading fuel at the Palisades nuclear power plant in Michigan, set to be the first US commercial reactor to restart.",
             "kind": EV.KINDS[9], "rank": 1, "parties": "Holtec International; Palisades", "sources": src("https://b.example/2", "Fuel loading began on 30 August."),
             "found_by": "page held", "lead": "", "day": "2026-12-11"}
        c = {"date": "2026-10-16", "what": "The Nuclear Regulatory Commission approved Holtec's request to remove a tilted fuel assembly from the Palisades reactor.",
             "kind": EV.KINDS[5], "rank": 2, "parties": "Nuclear Regulatory Commission; Holtec", "sources": src("https://c.example/3", "approved on October 16, 2026"),
             "found_by": "search", "lead": "", "day": "2026-12-10"}
        d = {"date": "2026-11-30", "what": "Holtec International announced the Palisades Nuclear Power Plant entered cold shutdown after fuel loading was completed and the reactor head reassembled.",
             "kind": EV.KINDS[9], "rank": 1, "parties": "Holtec International; Palisades", "sources": src("https://d.example/4", "November 30, 2026"),
             "found_by": "search", "lead": "", "day": "2026-12-10"}
        e = {"date": "2026-12", "what": "Holtec International completed nuclear fuel loading of all 204 fuel assemblies and reassembled the reactor head at the Palisades nuclear plant in Michigan.",
             "kind": EV.KINDS[9], "rank": 1, "parties": "Holtec International; Palisades nuclear plant", "sources": src("https://e.example/5", "December 2026"),
             "found_by": "page held", "lead": "", "day": "2026-12-11"}
        store = {"events": [a, c, b, e, d]}
        self.assertEqual(EV.tidy(store), 2)
        self.assertEqual([x["date"] for x in store["events"]], ["2026-08-30", "2026-10-16", "2026-11-30"])
        self.assertEqual(len(store["events"][0]["sources"]), 2)
        self.assertEqual(store["events"][0]["rank"], 1)
        far = dict(e, date="2026-08")
        self.assertFalse(EV.same_event(d, far))

    def test_a_pages_name_from_its_address(self):
        self.assertEqual(EV.title_of("https://www.nrc.gov/reading-rm/doc-collections/news/2026/26-041.html"), "nrc.gov: 26 041")
        self.assertEqual(EV.title_of("https://www.energy.gov/"), "energy.gov")


class BlindCheck(unittest.TestCase):
    def setUp(self):
        self._ask = EV.ask_json

    def tearDown(self):
        EV.ask_json = self._ask

    def test_each_lead_is_held_found_or_not_found(self):
        lead_page = ("https://www.ans.org/news/2026-03-13/article-7841/", "DOE launches UPRISE", "March 13, 2026",
                     "On March 12, 2026 the Department of Energy launched UPRISE, with a goal of 5 GW from uprates and restarts by 2029")
        leads = {"leads": [{"expect": "Vistra's agreements with Meta for its nuclear plants", "why": "the year's largest offtake", "search": "Vistra Meta nuclear"},
                           {"expect": "The Department of Energy's programme for uprates", "why": "it sets the target", "search": "DOE uprate program 2026"},
                           {"expect": "Holtec listed on Nasdaq in September 2026 at USD 17 a share", "why": "the only listing", "search": "Holtec IPO priced"}]}
        match = {"matches": [{"lead": 1, "events": [1]}, {"lead": 2, "events": []}, {"lead": 3, "events": [7]}]}
        found = {"events": [{"date": "2026-03-12", "what": "The Department of Energy launched UPRISE, with a goal of 5 GW from uprates and restarts by 2029",
                             "kind": EV.KINDS[1], "parties": "Department of Energy", "rank": 1, "sources": ["S1"], "lead": 1}]}
        EV.ask_json = stand_json([leads, match, found])
        r = Stand([("Lead 1: found [S1]. Lead 2: not found.", [lead_page])])
        store = EV.load_store(None, "nuclear restarts and uprates", "US")
        EV.add_event(store, dict(VISTRA))
        log = []
        got = EV.blind_check(r, "nuclear restarts and uprates", "US", store, log.append, today=TODAY, hosts=["energy.gov"])
        # the reader saw the niche and the span, and no event of the store
        reader = r.asked[0]
        self.assertIn("blind reader", reader[0])
        self.assertNotIn("Vistra", reader[2])
        self.assertNotIn("2026-01-09", reader[2])
        self.assertIn("nuclear restarts and uprates", reader[2])
        # only the leads the store does not hold are searched, on the hosts given
        self.assertEqual(len(r.researched), 1)
        self.assertNotIn("Vistra", r.researched[0][1])
        self.assertIn("Holtec", r.researched[0][1])
        self.assertEqual(r.researched[0][2], ["energy.gov"])
        check = store["checks"][-1]
        self.assertEqual([x["state"] for x in check["leads"]], ["held", "found", "not found"])
        self.assertEqual(check["leads"][0]["events"][0]["url"], VISTRA["sources"][0]["url"])
        self.assertEqual((got["leads"], got["leads_found"], got["new"]), (3, 2, 1))
        # a lead is not a fact: the reader's listing is nowhere in the store
        self.assertFalse(any("Holtec" in e["what"] for e in store["events"]))
        self.assertTrue(any(e["date"] == "2026-03-12" for e in store["events"]))
        self.assertEqual([x["found"] for x in store["leads"] if x.get("blind")], [True, True, False])
        page = EV.check_markdown(store)
        self.assertIn("Leads: 3; held by the store 1; found now 1; not found 1.", page)
        self.assertIn("| 3 | Holtec listed on Nasdaq in September 2026 at USD 17 a share | not found |  |", page)
        self.assertNotIn(chr(0x2014), page)

    def test_a_store_that_holds_every_lead_searches_nothing(self):
        leads = {"leads": [{"expect": "Vistra's agreements with Meta", "why": "", "search": ""}]}
        EV.ask_json = stand_json([leads, {"matches": [{"lead": 1, "events": [1]}]}])
        r = Stand([])
        store = EV.load_store(None, "n", "US")
        EV.add_event(store, dict(VISTRA))
        EV.blind_check(r, "n", "US", store, lambda *_: None, today=TODAY)
        self.assertEqual(r.researched, [])
        self.assertEqual(store["checks"][-1]["leads"][0]["state"], "held")

    def test_no_check_no_page(self):
        self.assertEqual(EV.check_markdown(EV.load_store(None, "n", "US")), "")


T = _load("erw_test_session169_for_17200", "tests", "test_session169.py")
R = T.R


class TheWritersRun(unittest.TestCase):
    def test_a_kept_companys_own_capital_stays(self):
        self.assertTrue(R.opens_with_company("Holtec Nuclear Corporation postponed the initial public offering it had announced in July", "Holtec International"))
        self.assertTrue(R.opens_with_company("Holtec withdrew its initial public offering registration", "Holtec International"))
        self.assertTrue(R.opens_with_company("Holtec International began loading fuel into the reactor at Palisades", "Holtec International"))
        self.assertFalse(R.opens_with_company("Constellation closed the Calpine acquisition, creating the largest generator", "Constellation Energy"))
        self.assertFalse(R.opens_with_company("Holtec began loading fuel into the reactor at Palisades", "Holtec International"))
        self.assertFalse(R.opens_with_company("The Department of Energy closed a loan to Holtec", "Holtec International"))

    def test_a_month_written_in_its_passage(self):
        r = T.FakeR(None)
        r.source("https://www.example.org/dresden", "Walmart and Constellation", cited="In June 2026 Walmart agreed to buy power from Dresden.")
        r.source("https://www.example.org/later", "A later page", "December 1, 2026", cited="Walmart agreed to buy power from Dresden.")
        self.assertTrue(R.month_in_passages(r, {"date": "2026-06", "ids": ["S1"]}))
        self.assertFalse(R.month_in_passages(r, {"date": "2026-12", "ids": ["S2"]}))      # the page's own day does not count
        self.assertFalse(R.month_in_passages(r, {"date": "2026", "ids": ["S1"]}))

    def test_a_change_from_a_decade_earlier_holds_on_the_series(self):
        s = {"points": [("2007", 104.0), ("2012", 104.0), ("2015", 99.0), ("2020", 94.0), ("2024", 94.0), ("2025", 94.0)], "unit": "count"}
        log = []
        wrong = "The count was 99 at the end of 2015, 5 fewer than a decade earlier, and its highest value was 104 in 2007."
        self.assertEqual(R.relative_span(wrong, s, log.append, "trend 2 fact"),
                         "The count was 99 at the end of 2015, and its highest value was 104 in 2007.")
        self.assertTrue(any("cut" in x for x in log))
        right = "The US had 94 reactors at the end of 2025, 5 fewer than a decade earlier."
        self.assertEqual(R.relative_span(right, s), right)
        self.assertEqual(R.relative_span("The US had 94 reactors at the end of 2025, five fewer than a decade earlier.", s),
                         "The US had 94 reactors at the end of 2025, five fewer than a decade earlier.")
        self.assertEqual(R.relative_span("The US had 94 reactors at the end of 2025, 5 more than a decade earlier.", s),
                         "The US had 94 reactors at the end of 2025.")
        self.assertEqual(R.relative_span(right, None), right)

    def test_rows_named_by_size_are_not_put_in_an_order_of_time(self):
        log = []
        fact = {"text": "Among the public money found is a conditional loan commitment of up to USD 5 billion to Constellation Energy in October 2026, "
                        "followed by up to USD 4.2 billion to Vistra in October 2026.", "sources": ["S1"]}
        got = R.found_not_largest(fact, log.append)
        self.assertNotIn("followed by", got["text"])
        self.assertIn("Constellation Energy in October 2026, and up to USD 4.2 billion to Vistra", got["text"])

    def test_a_decision_on_one_companys_plant_is_not_policy(self):
        players = [{"name": "Holtec International"}, {"name": "Constellation Energy"}]
        order = EV.KINDS[5]
        self.assertTrue(R.plant_decision("Nuclear Regulatory Commission approved Holtec's emergency request to remove a tilted fuel assembly from the Palisades reactor vessel.", order, players))
        self.assertFalse(R.plant_decision("Nuclear Regulatory Commission final rule on streamlining contested adjudications took effect.", order, players))
        self.assertFalse(R.plant_decision("The Licensing Board denied a hearing on the Duane Arnold restart.", order, players))      # no company of the table
        self.assertFalse(R.plant_decision("The Department of Energy launched the UPRISE Initiative for uprates at Holtec and others.", EV.KINDS[1], players))

    def test_a_decision_naming_one_plant_is_not_policy(self):
        order = EV.KINDS[5]
        self.assertTrue(R.plant_decision("The Nuclear Regulatory Commission issued the final environmental assessment for the Crane Clean Energy Center.", order, []))
        self.assertFalse(R.plant_decision("Governor Abbott paused ERCOT approvals to energize large loads.", order, []))
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('not re.match(r"\\d|Federal Register,? Vol", named)', src)

    def test_a_page_under_a_capital_row_names_what_the_money_is(self):
        self.assertFalse(R.money_kind_held("Conditional loan commitment for nuclear uprates",
                                           "Constellation to Sell 4.4 GW of PJM Gas Power Assets to LS Power for $5B in Regulatory Divestiture"))
        self.assertTrue(R.money_kind_held("Conditional loan commitment for nuclear uprates", "DOE Offers Constellation Up to $5B Loan for 1.1 GW of Nuclear Uprates"))
        self.assertTrue(R.money_kind_held("", "anything"))

    def test_a_day_without_its_year_in_the_writers_check(self):
        r = T.FakeR(None)
        r.source("https://www.world-nuclear-news.org/articles/holtec-postpones-market-launch", "Holtec postpones", "2026-09-17",
                 cited="Fuel loading began at Palisades on 30 August, and the NRC has given the company the go-ahead.")
        self.assertEqual(R.date_as_sourced(r, "2026-08-30", ["S1"]), "2026-08-30")
        self.assertEqual(R.own_days(r, ["S1"]), ["2026-09-17"])
        r2 = T.FakeR(None)
        r2.source("https://www.example.org/x", "x", "2027-09-17", cited="Fuel loading began at Palisades on 30 August.")
        self.assertNotEqual(R.date_as_sourced(r2, "2026-08-30", ["S1"]), "2026-08-30")

    def test_the_year_lists_what_the_risks_lean_on(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("a stage line of\n        # any rank whose page a Risks row or an open question cites is added as well", src)

    def test_the_year_lists_twenty_eight_at_most(self):
        self.assertEqual(R.YEAR_MOST, 28)


def _event(date, what, parties, urls=("https://www.example.gov/a",), kind=None, passages=("",)):
    return {"date": date, "what": what, "kind": kind or EV.KINDS[0], "rank": 1, "parties": parties,
            "sources": [{"url": u, "passages": list(passages)} for u in urls]}


class TryEight(unittest.TestCase):
    """Chain 875, the mends from both readers of nuclear try 7."""

    def test_a_term_is_not_a_figure_of_the_event(self):
        self.assertEqual(EV.quantities("a 20-year agreement for 890 MW and a 15-year supply of 2,700 MW in 2026"), {"890", "2700"})
        google = _event("2026-10-06", "Google and Constellation Energy signed a 20-year power purchase agreement to support USD 4.3 billion of upgrades, adding 890 MW.",
                        "Google; Constellation Energy", urls=("https://www.powermag.com/google-deal",))
        amazon = _event("2026-09-30", "Constellation Energy and Amazon announced a 20-year power purchase agreement for Calvert Cliffs, with Amazon receiving 690 megawatts.",
                        "Constellation Energy; Amazon", urls=("https://www.constellationenergy.com/news/calvert",))
        self.assertFalse(EV.same_event(amazon, google))

    def test_a_letter_on_another_subject_is_not_an_uprate(self):
        letter = ("August 11, 2026 Mr. Ken J. Peters SUBJECT: COMANCHE PEAK NUCLEAR POWER PLANT, UNIT NOS. 1 AND 2 - ISSUANCE OF AMENDMENT "
                  "NOS.197 AND 197, RESPECTIVELY, RE: APPLICATION TO REVISE TECHNICAL SPECIFICATIONS TO ADOPT TSTF-547, CLARIFICATION OF ROD "
                  "POSITION REQUIREMENTS (EPID L-2025-LLA-0187) Dear Mr. Peters: ...")
        self.assertIn("TSTF-547", EV.letter_subject(letter))
        what = "The NRC authorized Vistra Operations Company to operate Comanche Peak at reactor core power levels up to 3,612 megawatts thermal."
        self.assertTrue(EV.other_subject(what, [letter]))
        uprate = letter.replace("APPLICATION TO REVISE TECHNICAL SPECIFICATIONS TO ADOPT TSTF-547, CLARIFICATION OF ROD POSITION REQUIREMENTS",
                                "MEASUREMENT UNCERTAINTY RECAPTURE POWER UPRATE")
        self.assertEqual(EV.other_subject(what, [uprate]), "")
        self.assertEqual(EV.other_subject("The NRC issued Amendment No. 307 to Crane Clean Energy Center.", [letter]), "")

    def test_a_page_holding_none_of_the_figures_is_not_cited(self):
        e = _event("2026-09-30", "Amazon receives 690 megawatts at Calvert Cliffs.", "Amazon",
                   urls=("https://a.example/calvert", "https://b.example/loan", "https://c.example/notext"))
        gone = EV.fitting_sources(e, texts={"https://a.example/calvert": "Amazon gets 690 megawatts.", "https://b.example/loan": "A loan of $5 billion."})
        self.assertEqual(gone, ["https://b.example/loan"])
        self.assertEqual([s["url"] for s in e["sources"]], ["https://a.example/calvert", "https://c.example/notext"])

    def test_a_clause_telling_another_lines_event_is_cut(self):
        e = _event("2026-08", "An NRC inspection report revealed two low-level violations at Palisades; a fuel-loading incident involving a partially "
                   "used fuel assembly delayed the restart indefinitely.", "Nuclear Regulatory Commission; Palisades")
        other = _event("2026-09-28", "Holtec International delayed the Palisades restart indefinitely after a fuel-loading incident left a used fuel "
                       "assembly stuck in the reactor vessel.", "Holtec International; Palisades")
        self.assertTrue(EV.one_event(e, [other]))
        self.assertEqual(e["what"], "An NRC inspection report revealed two low-level violations at Palisades.")

    def test_a_dateline_after_a_byline_on_one_line(self):
        text = "Google Deal Backs 890 MW Sonal C. Patel Wednesday, October 7, 2026 SHARE: Hyperscaler Google and Constellation"
        self.assertEqual(EV.dateline(text), "2026-10-07")
        self.assertEqual(EV.dateline("the governor's August 3, 2026 directive"), "")

    def test_a_headline_figure_no_line_holds(self):
        url = "https://www.powermag.com/google-deal-backs-890-mw-of-constellation-nuclear-uprates-at-11-pjm-reactors/"
        self.assertEqual(EV.headline_figures(url, ""), {"890"})
        text = "Menu. Google and Constellation signed a PPA that is slated to add 890 MW of capacity by 2032. Other news of the day."
        self.assertIn("890 MW", EV.headline_passage(text, {"890"}, ["constellation"], TODAY))

    def test_a_series_of_the_whole_fleet(self):
        self.assertTrue(R.whole_fleet("erw:nuclear_fleet_status|nuclear_fleet:US|reactors"))
        self.assertTrue(R.whole_fleet("erw:eia_capacity_factors_annual|eia_epa_cf:nuclear:all|capacity_factor"))
        self.assertFalse(R.whole_fleet("erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative"))
        self.assertRegex("nuclear restarts and uprates", R.PART_OF_FLEET)
        self.assertNotRegex("datacenter time to power", R.PART_OF_FLEET)

    def test_a_market_done_many_times_is_deploying(self):
        count = {"title": "NRC approvals of uprates", "series": {"id": "erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative"},
                 "table": {"rows": [["2024-01-01", "172"], ["2025-01-01", "172"]]}}
        fleet = {"title": "reactors", "series": {"id": "erw:nuclear_fleet_status|nuclear_fleet:US|reactors_count"}, "table": {"rows": [["2025-01-01", "94"]]}}
        self.assertTrue(R.many_done([count]))
        self.assertEqual(R.many_done([fleet]), "")

    def test_the_policy_paragraph_already_tells_it(self):
        fact = ("In March 2026 the Department of Energy launched the UPRISE Initiative, which aims for 5 GW of additional nuclear "
                "capacity by 2029 through uprates, restarts and license renewals.")
        self.assertTrue(R.fact_tells(fact, "The Department of Energy launched the UPRISE Initiative for 5 GW of additional nuclear capacity through uprates and restarts."))
        self.assertFalse(R.fact_tells(fact, "The Nuclear Regulatory Commission's final rule on contested adjudications took effect."))


class TryNine(unittest.TestCase):
    """Nuclear try 8 (5 and 5) and datacenter try 6, read before their readers: a private company's round from the stage's
    line, a page's dateline carried as a passage, a status list read as it stands, a lead naming no row's company."""

    YEAR = [{"date": "2026-02-12", "kind": EV.KINDS[2], "ids": ["S9"], "actor": "Alva Energy",
             "what": "Alva Energy launched with USD 33 million in a Series A round led by Playground Global."},
            {"date": "2026-09-10", "kind": EV.KINDS[2], "ids": ["S1"], "actor": "TAR",
             "what": "TAR, which builds off-grid power systems, announced a USD 120 million Series A led by Spark Capital."}]

    def test_a_private_round_from_the_stages_line(self):
        self.assertEqual(R.stage_round("Alva Technologies", self.YEAR), ("Series A, USD 33 million, February 2026", ["S9"], "Alva Energy"))
        self.assertEqual(R.stage_round("TAR", self.YEAR)[0], "Series A, USD 120 million, September 2026")
        self.assertIsNone(R.stage_round("Holtec International", self.YEAR))
        # an exit or a loan is no round
        self.assertIsNone(R.stage_round("Alva Energy", [dict(self.YEAR[0], kind=EV.KINDS[0])]))

    def test_a_dateline_is_carried_as_a_passage(self):
        text = ("The Investment & Markets Channel\nVoltaGrid raises $1bn from Blackstone and Halliburton\nAcquires manufacturing partner Propell\n"
                "May 12, 2026\nBy Zachary Skidmore\nBehind-the-meter power generation company VoltaGrid has raised $1 billion")
        got = EV.dateline_passage(text, "2026-05-12")
        self.assertIn("May 12, 2026", got)
        self.assertIn("VoltaGrid raises $1bn", got)
        self.assertEqual(EV.dateline_passage(text, "2026-06"), "")
        self.assertEqual(EV.dateline_passage("", "2026-05"), "")

    def test_a_status_list_is_read_as_it_stands(self):
        page = ("Skip to main content\nExpected Applications for Power Uprates\nOn this page:\nExpected Applications for Power Uprates (by unit)\n"
                "Calendar Year\nTotal Power Uprates Expected\n2026\n0\n2027\n19")
        old = R.pg.fetch_run

        def fetched(store, addresses, *a, **k):
            store["pages"].update({u: {"state": "fetched", "text": page} for u in addresses if "expected" in u})
            store["pages"].update({u: {"state": "failed", "text": ""} for u in addresses if "expected" not in u})
            return {}
        R.pg.fetch_run = fetched
        try:
            got = R.status_lists([("https://www.nrc.gov/a/expected-applications", "Expected Applications for Power Uprates"),
                                  ("https://www.nrc.gov/a/pending", "Pending Applications for Power Uprates"),
                                  ("https://www.nrc.gov/a/glossary", "Power uprate"),
                                  ("https://www.example.com/expected", "Expected Applications for Power Uprates")], lambda s: None)
        finally:
            R.pg.fetch_run = old
        self.assertEqual(set(got), {"https://www.nrc.gov/a/expected-applications", "https://www.nrc.gov/a/pending"})
        self.assertTrue(got["https://www.nrc.gov/a/expected-applications"].startswith("Expected Applications for Power Uprates (by unit) | Calendar Year"))
        self.assertIn("2026 | 0 | 2027 | 19", got["https://www.nrc.gov/a/expected-applications"])
        self.assertEqual(got["https://www.nrc.gov/a/pending"], "")

    def test_the_capital_lead_names_no_company_whose_row_went(self):
        fact = {"text": "Among the private rounds found are VoltaGrid's USD 1 billion investment in May 2026 and Giga Energy's USD 465 million equity round. "
                        "Public money includes a USD 5 billion loan to Constellation Energy.", "sources": ["S1"]}
        R._ROWS_GONE[:] = ["VoltaGrid"]
        R._SCOPE_GONE[:] = []
        try:
            got = R.gone_named(fact, lambda s: None, rounds=[{"company": "Giga Energy"}, {"company": "Constellation Energy"}])
            kept = R.gone_named(fact, lambda s: None, rounds=[{"company": "VoltaGrid"}])
        finally:
            R._ROWS_GONE[:] = []
        self.assertNotIn("VoltaGrid", got["text"])
        self.assertIn("Constellation Energy", got["text"])
        self.assertIn("VoltaGrid", kept["text"])

    def test_a_month_from_another_page_needs_one_of_the_events_names(self):
        class Run:
            sources = {"u1": {"id": "S1", "cited": ["VoltaGrid raised $1 billion"]},
                       "u2": {"id": "S2", "cited": ["ERCOT Monthly: May 2026 look back, 1 new record, peak 78,399 MW; Technology update"]},
                       "u3": {"id": "S3", "cited": ["In May 2026 VoltaGrid closed 1 raise"]}}
        got = R.date_elsewhere(Run(), "2026-05-12", ["S1"], lambda s: None, "x", figure="1",
                               text="VoltaGrid raised USD 1 billion and signed a deal to acquire Propell Energy Technology.")
        self.assertEqual(got, ("2026-05", "S3"))
        del Run.sources["u3"]
        self.assertEqual(R.date_elsewhere(Run(), "2026-05-12", ["S1"], lambda s: None, "x", figure="1", text="VoltaGrid raised USD 1 billion"), ("", ""))

    def test_an_expectation_for_a_period_now_past_is_not_written_from_an_old_page(self):
        class Run:
            sources = {"u": {"id": "S71", "page_age": "43 days ago", "cited": ["Its first extended uprate application is expected in the fourth quarter of 2026."]}}
        day = dt.date(2026, 12, 11)
        t = "When the first application is filed; Constellation's first extended uprate application is expected in the fourth quarter of 2026."
        self.assertEqual(R.past_expectations(t, ["S71"], Run(), lambda s: None, "x", today=day), "When the first application is filed.")
        for kept in ("Google's agreement is slated to add 890 MW by the end of 2032.", "A final decision is expected in 2027.",
                     "The restart is targeted for the second half of 2027."):
            self.assertEqual(R.past_expectations(kept, ["S71"], Run(), lambda s: None, "x", today=day), kept)
        Run.sources["u"]["page_age"] = "9 days ago"      # a page of the last weeks may still say it
        self.assertEqual(R.past_expectations(t, ["S71"], Run(), lambda s: None, "x", today=day), t)
        self.assertEqual(R.expectation_end(R._EXPECT.search("expected in Q1 2027")), dt.date(2027, 3, 31))
        self.assertEqual(R.expectation_end(R._EXPECT.search("due by December 2026")), dt.date(2026, 12, 31))

    def test_a_page_the_stage_read_dates_its_row(self):
        class Run:
            sources = {"https://www.datacenterdynamics.com/en/news/voltagrid-raises-1bn/": {
                "id": "S102", "url": "https://www.datacenterdynamics.com/en/news/voltagrid-raises-1bn/", "page_age": "", "retrieved": "2026-12-11",
                "cited": ["VoltaGrid has raised $1 billion in investment from Blackstone Tactical Opportunities and Halliburton"]}}
        R._STAGE_PAGES.clear()
        self.assertEqual(R.page_dates(Run(), ["S102"]), set())
        R._STAGE_PAGES["https://www.datacenterdynamics.com/en/news/voltagrid-raises-1bn/"] = (
            "VoltaGrid raises $1bn from Blackstone and Halliburton\nAcquires manufacturing partner Propell\nMay 12, 2026\nBy Zachary Skidmore\n")
        try:
            self.assertEqual(R.page_dates(Run(), ["S102"]), {"2026-05-12"})
        finally:
            R._STAGE_PAGES.clear()

    def test_a_fuels_whole_generation_is_the_whole_fleet(self):
        self.assertTrue(R.whole_fleet("eia:generation:NUC"))
        self.assertFalse(R.whole_fleet("erw:ercot_large_load_status|ercot:large_load|observed_nonsimultaneous_peak_mw"))
        self.assertFalse(R.whole_fleet("erw:interconnection_durations_summary|lbnl_durations:us|median_months"))

    def test_a_stage_two_parts_apart_is_not_clear(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        # chain 930 (C90): the stage's word is now that its parts stand at different stages
        self.assertIn("stage_ = STAGE_APART", src)
        self.assertIn('STAGE_APART = "its parts stand at different stages"', src)
        self.assertIn("the stage is that its parts stand at different stages, and the timing sentence says where each part stands", src)


class TrySeven(unittest.TestCase):
    """Chain 875, datacenter try 7: the mends of try 6's two verdicts (4 and 4)."""

    def test_a_recent_second_rank_event_weighs_as_the_first(self):
        today = dt.date(2026, 12, 11)
        self.assertEqual(EV.effective_rank({"date": "2026-11-04", "rank": 2}, today), 1)
        self.assertEqual(EV.effective_rank({"date": "2026-12", "rank": 2}, today), 1)
        self.assertEqual(EV.effective_rank({"date": "2026-08-03", "rank": 2}, today), 2)
        self.assertEqual(EV.effective_rank({"date": "2026-12-10", "rank": 3}, today), 3)
        self.assertEqual(EV.effective_rank({"date": "2026-03", "rank": 1}, today), 1)

    def test_twin_lines_of_one_event_are_one_line(self):
        logged = []
        line = lambda d, t: {"date": d, "text": {"text": t, "sources": [d]}}      # noqa: E731
        out = R.one_line_an_event([
            line("2026-11", "Major grid operators filed proposals for interconnecting large loads to the grid at the Commission."),
            line("2026-11", "Five grid operators filed proposals on November 13 and 16 responding to the show cause orders."),
            line("2026-09", "Texas Governor Greg Abbott ordered the state's environmental regulator to halt all permits."),
            line("2026-09-21", "Texas Governor Greg Abbott ordered the Texas Commission on Environmental Quality to stop permits."),
            line("2026-09-30", "Texas Governor Greg Abbott ordered the Public Utility Commission to report on load."),
            line("2026-06", "Meta signed a power purchase agreement with Entergy for new gas plants."),
            line("2026-06", "Google signed a power purchase agreement with NextEra for new wind."),
        ], logged.append)
        texts = [x["text"]["text"] for x in out]
        self.assertEqual(len(out), 5, texts)
        self.assertTrue(any(t.startswith("Five grid operators") for t in texts))
        self.assertFalse(any(t.startswith("Major grid operators") for t in texts))
        self.assertFalse(any(t.startswith("Texas Governor Greg Abbott ordered the state's") for t in texts))
        kept = next(x for x in out if x["date"] == "2026-09-21")
        self.assertEqual(kept["text"]["sources"], ["2026-09-21", "2026-09"])
        # two days of one month, each with its day, are two events even with the same six opening words
        self.assertTrue(any(x["date"] == "2026-09-30" for x in out))

    def test_a_policy_title_made_of_a_host_is_no_title(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('not re.match(r"[\\w-]+(?:\\.[\\w-]+)+: ", named)', src)
        self.assertTrue(R.re.match(r"[\w-]+(?:\.[\w-]+)+: ", "interchange.puc.texas.gov: 59142 52 1675838"))
        self.assertFalse(R.re.match(r"[\w-]+(?:\.[\w-]+)+: ", "Order Directing Large Load Interconnection Reforms"))

    def test_a_recent_deal_or_plant_step_is_not_promoted(self):
        today = dt.date(2026, 12, 11)
        self.assertEqual(EV.effective_rank({"date": "2026-12-01", "rank": 2, "kind": EV.KINDS[9]}, today), 2)
        self.assertEqual(EV.effective_rank({"date": "2026-11-12", "rank": 2, "kind": EV.KINDS[0]}, today), 2)
        self.assertEqual(EV.effective_rank({"date": "2026-11-04", "rank": 2, "kind": EV.KINDS[12]}, today), 1)
        self.assertEqual(EV.effective_rank({"date": "2026-12-10", "rank": 2, "kind": EV.KINDS[11]}, today), 1)

    def test_a_loan_to_one_company_is_not_policy(self):
        self.assertTrue(R.loan_to_company("The Department of Energy's Office of Energy Dominance Financing announced a conditional loan "
                                          "commitment of up to USD 5 billion for nuclear uprates and modernization across Constellation Energy's plants."))
        self.assertTrue(R.loan_to_company("DOE closed loan guarantees totaling USD 26.5 billion to Georgia Power and Alabama Power."))
        self.assertFalse(R.loan_to_company("Energy Department Announces Speed to Power Investments Across 26 States."))
        self.assertFalse(R.loan_to_company("Congress created a loan programme for transmission lines in every state."))

    def test_two_lines_on_one_page_sharing_four_words_are_one(self):
        logged = []
        line = lambda d, t, s: {"date": d, "text": {"text": t, "sources": s}}      # noqa: E731
        out = R.one_line_an_event([
            line("2026-11-16", "Most major US grid operators filed proposals on 13 and 16 November 2026.", ["S122", "S123"]),
            line("2026-11", "Five grid operators filed proposals on November 13 and 16 responding to the orders.", ["S122", "S151"]),
            line("2026-11-04", "Gina Hinojosa won the governor's race and called for a moratorium.", ["S145"]),
            line("2026-11-17", "The commission resumed reviewing permits after the grid operators filed proposals.", ["S86"]),
        ], logged.append)
        self.assertEqual(len(out), 3, [x["text"]["text"] for x in out])
        self.assertEqual(out[0]["date"], "2026-11-16")
        self.assertEqual(out[0]["text"]["sources"], ["S122", "S123", "S151"])

    def test_a_filing_stamp_is_no_title(self):
        pattern = r"[~<>{}|^]|\bFiling Receipt\b|\b\d\d:\d\d:\d\d\b"
        self.assertTrue(R.re.search(pattern, "~* TEX>~ PUBL~ 4 Filing Receipt Filed Date - 2026-09-22 09:48:04 AM"))
        self.assertFalse(R.re.search(pattern, "PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers"))
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn(pattern, src)

    def test_a_duration_beside_a_series_of_months_is_a_second_figure(self):
        logged = []
        s = {"title": "median months from interconnection request to operation, generation projects", "unit": "month",
             "points": [("2008-01-01", 21.76), ("2024-01-01", 62.71), ("2025-01-01", 60.8)]}
        text = ("The median time from interconnection request to operation was 60.8 months in 2025. "
                "In 2024 the average time from request to commercial operation had risen to nearly five years, against under two years in 2008. "
                "Projects took 62.7 months from request to operation in 2024.")
        out = R.unit_figure_off_series(text, s, logged.append, "trend 2 fact")
        self.assertNotIn("nearly five years", out)
        self.assertIn("60.8 months in 2025", out)
        self.assertIn("62.7 months", out)

    def test_a_subsidiary_raises_no_round(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('row["round"] = "not applicable (a subsidiary)"', src)

    def test_a_neighbours_series_gives_way_to_the_niches_own(self):
        logged = []
        near = [{"id": "erw:lbnl|us|median", "title": "median months from interconnection request to operation, generation projects (power plants, not loads)", "n": 22},
                {"id": "erw:lbnl|ercot|median", "title": "median months to operation, generation projects (power plants, not loads), ercot", "n": 14},
                {"id": "erw:ercot_large_load_status|ercot:large_load|new_submissions_mw", "title": "large-load requests newly submitted to ERCOT, MW", "n": 1},
                {"id": "erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw", "title": "large loads with ERCOT's approval to energize", "n": 17}]
        m1 = {"scope": {"definition": "Time to power for a new large load.", "in_scope": [{"item": "Utility load studies and queues for new large loads"}]},
              "trends": [{"title": "Power plants wait longer", "measure": "m", "claim": "c", "series": "W1"},
                         {"title": "ERCOT plants wait longer", "measure": "m", "claim": "c", "series": "W2"}]}
        named = {1: {"id": near[0]["id"], "why": ""}, 2: {"id": near[1]["id"], "why": ""}}
        R.own_subject(m1, near, named, logged.append)
        self.assertEqual(named[1]["id"], "erw:ercot_large_load_status|ercot:large_load|approved_to_energize_mw")
        self.assertEqual(m1["trends"][0]["title"], "Large loads with ERCOT's approval to energize")
        self.assertEqual(m1["trends"][0]["claim"], "")
        # no listed series of loads is left with five values or more: the second neighbour stays
        self.assertEqual(named[2]["id"], "erw:lbnl|ercot|median")
        # a scope about power plants keeps its series
        named2 = {1: {"id": near[0]["id"], "why": ""}}
        m1b = {"scope": {"definition": "Interconnection of power plants.", "in_scope": [{"item": "Generator queues"}]}, "trends": [dict(m1["trends"][1])]}
        R.own_subject(m1b, near, named2, logged.append)
        self.assertEqual(named2[1]["id"], near[0]["id"])

    def test_a_month_line_by_the_same_maker_is_that_days_event(self):
        logged = []
        line = lambda d, t, s: {"date": d, "text": {"text": t, "sources": s}}      # noqa: E731
        out = R.one_line_an_event([
            line("2026-08-03", "Texas Governor Greg Abbott announced a moratorium on approval of data centers until regulatory agencies audit proposed data centers.", ["S84"]),
            line("2026-08", "Governor Greg Abbott directed the Public Utility Commission of Texas and ERCOT to complete a verification and audit of all data centers.", ["S80"]),
            line("2026-06-18", "The Federal Energy Regulatory Commission issued show cause orders directing grid operators to reform rules for connecting large loads.", ["S63"]),
            line("2026-06", "The Federal Energy Regulatory Commission found that major grid operators' rules for large load interconnections appeared inadequate.", ["S61"]),
            line("2026-01", "Vistra Corp. entered into 20-year power purchase agreements with Meta Platforms, Inc. to supply power.", ["S8"]),
            line("2026-01", "Meta unveiled nuclear power deals with Vistra, TerraPower and Oklo.", ["S9"]),
            line("2026-06", "ERCOT Board of Directors adopted NPRR1325, the Batch Zero process for large loads.", ["S55"]),
        ], logged.append)
        dates = [x["date"] for x in out]
        self.assertEqual(len(out), 4, [x["text"]["text"][:40] for x in out])
        self.assertIn("2026-08-03", dates)
        self.assertIn("2026-06-18", dates)
        self.assertEqual(sum(d == "2026-01" for d in dates), 1)
        self.assertTrue(any(x["text"]["text"].startswith("ERCOT Board") for x in out))
        self.assertEqual(R._maker("Texas Governor Greg Abbott announced"), ("Greg", "Abbott"))
        self.assertEqual(R._maker("Vistra Corp. entered into"), ("Vistra",))

    def test_a_plan_is_not_what_changed(self):
        self.assertTrue(R.is_plan("Public Utility Commission of Texas Staff will present a recommended adoption order at an open meeting in December 2026."))
        self.assertFalse(R.is_plan("Google announced it will acquire Intersect Power for USD 4.75 billion."))
        self.assertFalse(R.is_plan("ERCOT's Batch Zero Verification concluded that 234 Large Loads are qualified."))
        self.assertFalse(R.is_plan("The law requires that the Commission propose a rule within 90 days, and the rule will apply to new loads."))

    def test_the_stages_words_on_its_reading_are_not_the_events(self):
        self.assertEqual(R._CITED.sub("", "The queue reached 474 GW by the end of July, according to the cited passage."),
                         "The queue reached 474 GW by the end of July.")
        self.assertEqual(R._CITED.sub("", "Prices rose, according to the EIA."), "Prices rose, according to the EIA.")

    def test_the_companies_lead_keeps_its_opening_when_its_first_group_goes(self):
        fact = {"text": "The companies are nuclear and other power producers (Constellation Energy, Vistra Corp.), a utility group "
                        "(Southern Company), onsite power suppliers (Bloom Energy, VoltaGrid, TAR) and grid software startups "
                        "(GridCARE, Emerald AI, ThinkLabs AI).", "sources": ["S1"]}
        players = [{"name": n} for n in ("Southern Company", "Bloom Energy", "VoltaGrid", "TAR", "GridCARE", "ThinkLabs AI")]
        got = R.named_have_rows(fact, players, lambda *_: None)["text"]
        self.assertTrue(got.startswith("The companies are a utility group (Southern Company), onsite power suppliers"), got)
        self.assertNotIn("Constellation", got)
        self.assertNotIn("Emerald", got)
        self.assertIn("(GridCARE and ThinkLabs AI)", got)

    def test_an_untitled_action_is_not_repeated_under_policy(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        # chain 975: a titled act says under Policy where it stands now, the year's list what happened
        self.assertIn('"title": named, "why": stands', src)
        self.assertIn("has no document's name on its page; it stays in the year's list only", src)

    def test_the_stage_lines_are_cut_by_weight_after_the_checks(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('if y["rank"] > 2 or len(have_) >= 80:', src)
        self.assertIn("left out by weight:", src)


if __name__ == "__main__":
    unittest.main()
