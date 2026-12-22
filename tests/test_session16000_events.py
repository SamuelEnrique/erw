"""Session 16000 (chain 845, part B): Thesis Builder's stage before the writer, the year's events.

Energy Research Warehouse (ERW). No model call, no network: the researcher is a stand-in whose answers are written here.
  - a page is primary by its host: an agency's, a grid operator's, an SEC filing, a newswire, a company's own host
    (by a party's name), the established press; a law firm's note, a tracker and a fan site are not;
  - an event stands only on a primary page the run read, with its date written there and every figure in the passage;
  - a lead is not a fact: a fresh reader's lead that no page confirms adds nothing to the store;
  - the store keeps each event with its date, its address and the passage, and a second pass adds pages, not copies;
  - the writer's run reads the store: the events are the run's sources and head its notes;
  - the list of the last twelve months is cut by weight, not by recency.
"""

import datetime as dt
import importlib.util
import os
import sys
import tempfile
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
TODAY = dt.date(2026, 12, 10)


class Stand(EV.tb.Researcher):
    """A researcher with no client: its searches and its lists are the test's own."""

    def __init__(self, passes, lists):
        self.sources, self.erw, self.cost, self.calls, self.searches, self.model = {}, [], 0.0, 0, 0, "writer"
        self.passes, self.lists, self.asked = list(passes), list(lists), []
        self.log = lambda *_: None

    def research(self, what, system, prompt, max_searches, erw_tools=True, max_turns=24, model=None, domains=None):
        self.asked.append((what, prompt))
        self.domains = getattr(self, "domains", []) + [domains]
        notes, pages = self.passes.pop(0)
        for url, title, age, passage in pages:
            self.source(url, title, age, passage)
        return notes


def stand_json(answers):
    def ask(r, what, system, user, schema, model=None, max_tokens=8000):
        r.asked.append((what, user))
        return answers.pop(0)
    return ask


class Primary(unittest.TestCase):
    def test_hosts(self):
        k = EV.primary_kind
        self.assertEqual(k("https://www.sec.gov/Archives/edgar/data/1/rw.htm"), "SEC filing")
        self.assertEqual(k("https://www.energy.gov/articles/a-loan"), "agency or regulator")
        self.assertEqual(k("https://gov.texas.gov/news/post/x"), "agency or regulator")
        self.assertEqual(k("https://www.ercot.com/news/release/12052025-ercot-goes-live"), "grid operator")
        self.assertEqual(k("https://www.businesswire.com/news/home/2026/x"), "company release")
        self.assertEqual(k("https://www.constellationenergy.com/newsroom/2026/x.html", "Constellation; Amazon"), "company release")
        self.assertEqual(k("https://investor.vistracorp.com/2026-01-09-x", "Vistra Corp.; Meta"), "company release")
        self.assertEqual(k("https://holtecinternational.com/hh-41-19", "Holtec International"), "company release")
        self.assertEqual(k("https://www.gevernova.com/news/x", "GE Vernova"), "company release")
        self.assertEqual(k("https://www.ans.org/news/2026-10-06/article-8467/"), "trade or business press")
        self.assertEqual(k("https://www.energy-storage.news/x"), "trade or business press")

    def test_not_primary(self):
        k = EV.primary_kind
        self.assertEqual(k("https://www.foley.com/insights/texas-large-loads", "ERCOT; Governor Abbott"), "")
        self.assertEqual(k("https://www.teslarati.com/megapack-x", "Tesla"), "")
        self.assertEqual(k("https://www.constellationenergy.com/x", "Vistra"), "")           # another company's page is not this party's release
        self.assertEqual(k("https://pitchbook.com/profiles/company/1", "Peak Energy"), "")   # a blocked host is never primary
        self.assertEqual(k("https://storagenewsletter.com/2026/05/22/voltagrid", "VoltaGrid"), "")
        self.assertEqual(k("not an address"), "")

    def test_a_page_that_sums_up_other_pages_is_not_primary(self):
        self.assertEqual(EV.primary_kind("https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-power"), "")
        self.assertEqual(EV.primary_kind("https://www.world-nuclear-news.org/articles/crane-final-ea"), "trade or business press")
        self.assertEqual(EV.primary_kind("https://www.utilitydive.com/topic/nuclear/"), "")

    def test_the_first_search_is_limited_to_primary_hosts(self):
        hosts = EV.search_hosts(["constellationenergy.com"])
        self.assertIn("energy.gov", hosts)
        self.assertIn("ercot.com", hosts)
        self.assertIn("ans.org", hosts)
        self.assertIn("businesswire.com", hosts)
        self.assertIn("constellationenergy.com", hosts)
        self.assertNotIn("misoenergy.org", hosts)                       # a paused publisher is never searched
        self.assertFalse([h for h in hosts if EV.tb.blocked_host("https://" + h + "/")])
        self.assertEqual(len(hosts), len(set(hosts)))

    def test_a_companys_own_host_from_a_saved_run(self):
        state = {"m2": {"incumbents": {"players": [{"name": "Constellation Energy"}, {"name": "Vistra Corp."}]}},
                 "sources": {"a": {"url": "https://www.constellationenergy.com/newsroom/x.html"}, "b": {"url": "https://www.ans.org/news/x"},
                             "c": {"url": "https://investor.vistracorp.com/y"}, "d": {"url": "https://www.somelist.com/constellation"}}}
        self.assertEqual(EV.company_hosts(state), ["constellationenergy.com", "vistracorp.com"])

    def test_a_general_word_is_no_key(self):
        self.assertEqual(EV.party_keys("U.S. Department of Energy; Peak Energy; Texas"), ["peak"])
        self.assertEqual(EV.primary_kind("https://www.energycentral.com/x", "U.S. Department of Energy"), "")


class Checks(unittest.TestCase):
    def test_date_at_the_page_precision(self):
        self.assertEqual(EV.date_checked("2026-10-06", ["signed on October 6, 2026 a 20-year agreement"]), "2026-10-06")
        self.assertEqual(EV.date_checked("2026-10-06", ["a 20-year agreement"], ["October 6, 2026"]), "2026-10-06")
        self.assertEqual(EV.date_checked("2026-10-05", ["announced in October 2026"]), "2026-10")
        self.assertEqual(EV.date_checked("2026-10-05", ["a release of Oct. 6, 2026"]), "2026-10")       # the day differs: the month stands
        self.assertEqual(EV.date_checked("2026-10-06", ["a 20-year agreement"], ["2026-11-02"]), "")
        self.assertEqual(EV.date_checked("2026", ["in 2026"]), "")                                       # a year alone is no date
        self.assertEqual(EV.page_day("6 October 2026"), "2026-10-06")
        self.assertEqual(EV.page_day("three weeks ago"), "")
        self.assertEqual(EV.page_day("12 days ago", TODAY), "2026-11")           # an age counted back gives the month, never the day
        self.assertEqual(EV.date_checked("2026-11-28", ["an agreement"], ["12 days ago"], TODAY), "2026-11")

    def test_an_event_is_not_later_than_the_dateline_of_its_page(self):
        page = ("Form Energy raises $750m to expand West Virginia iron-air battery plant\nAugust 13, 2026\nBy A Writer\nForm Energy has raised $750 million in "
                "Series G funding.\nMore\nGuide to APAC data center expansion\n09 Dec 2026\nConfident but wrong\n08 Dec 2026")
        cited = ["Form Energy has raised $750 million in Series G funding"]
        self.assertEqual(EV.dateline(page), "2026-08-13")
        # a day inside a sentence is no dateline: a caption's day before the true dateline, a directive's day on a slide
        self.assertEqual(EV.dateline("A data center in San Jose, California, U.S., September 16, 2026. REUTERS/File Photo\nBy A Writer\nOctober 16, 2026 2 min read\nWASHINGTON"), "2026-10-16")
        self.assertEqual(EV.dateline("Batch Zero update\nto address Governor Abbott's August 3, 2026 directive related to the interconnection"), "")
        # the search called the page 8 days old and its side column holds December's dates: the dateline's month stands
        self.assertEqual(EV.date_checked("2026-12", cited + [page], ["8 days ago"], TODAY, [page], cited=cited), "2026-08")
        self.assertEqual(EV.date_checked("2026-12-02", cited + [page], ["8 days ago"], TODAY, [page], cited=cited), "2026-08")
        # a date a cited passage itself writes is not moved by the head of a page that lists many dated things
        listing = "Actions of the Commission\nJanuary 5, 2026\nOrder one\nJuly 1, 2026\nThe staff approved the request on July 1, 2026."
        self.assertEqual(EV.date_checked("2026-07-01", ["The staff approved the request on July 1, 2026.", listing], [], TODAY, [listing],
                                         cited=["The staff approved the request on July 1, 2026."]), "2026-07-01")
        # an event earlier than its page's dateline is checked as before
        self.assertEqual(EV.date_checked("2026-06", cited + [page], [], TODAY, [page], cited=cited), "")

    def test_a_stored_date_is_read_again_on_its_page(self):
        page = ("Form Energy raises $750m\nAugust 13, 2026\nBy A Writer\nForm Energy has raised $750 million in Series G funding.\nMore\n09 Dec 2026\nAnother story")
        store = {"events": [{"date": "2026-12", "what": "Form Energy raised USD 750 million in Series G funding.",
                             "sources": [{"url": "https://d.example/form", "title": "Form Energy raises $750m", "page_age": "8 days ago",
                                          "passages": ["Form Energy has raised $750 million in Series G funding"]}]},
                            {"date": "2026-07", "what": "Antora Energy closed a USD 550 million Series C round.",
                             "sources": [{"url": "https://e.example/antora", "title": "Antora closes", "page_age": "", "passages": ["closed in July 2026 a $550 million Series C"]}]}]}
        said = []
        self.assertEqual(EV.redate(store, {"pages": {"https://d.example/form": {"text": page}}}, said.append, TODAY), 1)
        self.assertEqual([e["date"] for e in store["events"]], ["2026-08", "2026-07"])

    def test_the_passage_of_a_fetched_page(self):
        page = ("Vistra and Meta Announce Agreements\nIRVING, Texas, Jan. 9, 2026\nVistra today announced 20-year power purchase agreements with Meta. "
                "The agreements cover 2,176 MW of operating generation and 433 MW of uprates. Our team is proud. Vistra serves 5 million customers.")
        got = EV.passage_from(page, "Vistra and Meta signed 20-year agreements for 2,176 MW and 433 MW of uprates.", "Vistra; Meta")
        self.assertIn("2,176 MW of operating generation and 433 MW", got)
        self.assertIn("20-year", got)
        self.assertNotIn("proud", got)
        self.assertEqual(EV.passage_from(page, "Vistra and Meta signed for 900 MW.", "Vistra; Meta"), "")

    def test_figures(self):
        p = ["a 20-year agreement for 890 MW of uprates at eleven reactors, an investment of more than $4.3 billion; curtailment of 1,460,005 MWh"]
        self.assertEqual(EV.figures_missing("Google signed a 20-year agreement for 890 MW at 11 reactors, USD 4.3 billion.", p), [])
        self.assertEqual(EV.figures_missing("Curtailment reached 1460005 MWh.", p), [])
        self.assertEqual(EV.figures_missing("Google signed for 900 MW.", p), ["900"])

    def test_span(self):
        self.assertTrue(EV.in_span("2025-12-05", TODAY))
        self.assertTrue(EV.in_span("2026-12", TODAY))
        self.assertFalse(EV.in_span("2025-11-18", TODAY))
        self.assertFalse(EV.in_span("2026-12-11", TODAY))


PAGES = [
    ("https://investor.vistracorp.com/2026-01-09-agreements", "Vistra and Meta Announce Agreements", "January 9, 2026",
     "20-year power purchase agreements for 2,176 MW and 433 MW of uprates at Perry, Davis-Besse and Beaver Valley"),
    ("https://www.foley.com/insights/texas", "Texas Large Loads", "December 2, 2026", "the Governor's directive of 3 August 2026 paused approvals"),
    ("https://www.energy.gov/articles/loan", "Energy Department Announces Loan", "October 27, 2026",
     "a conditional commitment of up to $5 billion to Constellation on October 27, 2026"),
]
ROWS = {"events": [
    {"date": "2026-01-09", "what": "Vistra and Meta signed 20-year power purchase agreements for 2,176 MW and 433 MW of uprates at Perry, Davis-Besse and Beaver Valley",
     "kind": EV.KINDS[0], "parties": "Vistra; Meta", "rank": 1, "sources": ["S1"], "lead": 0},
    {"date": "2026-08-03", "what": "Governor Abbott paused ERCOT approvals to energize large loads", "kind": EV.KINDS[5], "parties": "Governor Abbott; ERCOT",
     "rank": 1, "sources": ["S2"], "lead": 0},
    {"date": "2026-10-27", "what": "The Department of Energy announced a conditional commitment of up to USD 5 billion to Constellation for 1,100 MW",
     "kind": EV.KINDS[1], "parties": "Department of Energy; Constellation", "rank": 1, "sources": ["S3"], "lead": 0},
    {"date": "2026-11-30", "what": "A company nobody read about raised money in a round", "kind": EV.KINDS[2], "parties": "Nobody", "rank": 2, "sources": ["S9"], "lead": 0},
]}


class Stage(unittest.TestCase):
    def setUp(self):
        self._ask = EV.ask_json

    def tearDown(self):
        EV.ask_json = self._ask

    def test_only_what_a_primary_page_holds_is_stored(self):
        r = Stand([("notes [S1] [S2] [S3]", PAGES)], [])
        # the sentence with a figure no page holds is asked for once more; the answer still holds it, and the event falls
        EV.ask_json = stand_json([dict(ROWS), {"sentences": [{"n": 1, "what": ROWS["events"][2]["what"]}]}, {"leads": []}])
        store = EV.load_store(None, "nuclear restarts and uprates", "US")
        log = []
        got = EV.build(r, "nuclear restarts and uprates", "US", store, log.append, today=TODAY)
        self.assertEqual([e["date"] for e in store["events"]], ["2026-01-09"])
        self.assertEqual(got["new"], 1)
        e = store["events"][0]
        self.assertEqual(e["sources"][0]["url"], PAGES[0][0])
        self.assertEqual(e["sources"][0]["primary"], "company release")
        self.assertIn("433 MW", e["sources"][0]["passages"][0])
        why = {x["date"]: x["reason"] for x in store["left_out"]}
        self.assertIn("no primary page", why["2026-08-03"])               # a law firm's note
        self.assertIn("1100", why["2026-10-27"])                          # a figure the passage does not hold
        self.assertIn("no page the run read", why["2026-11-30"])          # a source the run never saw
        self.assertFalse(any("Nobody" in x["what"] for x in store["events"]))

    def test_a_sum_the_notes_made_does_not_lose_the_event(self):
        # the notes wrote 2,609 MW (2,176 and 433 added up); no page holds 2,609: the sentence is written again without it
        r = Stand([("notes [S1]", PAGES[:1])], [])
        row = dict(ROWS["events"][0], what="Vistra and Meta signed 20-year power purchase agreements totalling 2,609 MW, including 433 MW of uprates at Perry, Davis-Besse and Beaver Valley")
        EV.ask_json = stand_json([{"events": [row]},
                                  {"sentences": [{"n": 1, "what": "Vistra and Meta signed 20-year power purchase agreements, including 433 MW of uprates at Perry, Davis-Besse and Beaver Valley"}]},
                                  {"leads": []}])
        store = EV.load_store(None, "n", "US")
        EV.build(r, "n", "US", store, lambda *_: None, today=TODAY)
        self.assertEqual(len(store["events"]), 1)
        self.assertNotIn("2,609", store["events"][0]["what"])
        self.assertIn("433 MW", store["events"][0]["what"])
        again = next(u for w, u in r.asked if "written again" in w)
        self.assertIn("figures to take out: 2609", again)

    def test_one_commitment_told_by_two_pages_is_one_event(self):
        a = {"date": "2026-10-27", "what": "The Department of Energy announced a conditional commitment of up to USD 5 billion to Constellation Energy.", "kind": EV.KINDS[1],
             "rank": 1, "parties": "Department of Energy; Constellation Energy", "sources": [{"url": "https://www.energy.gov/a"}]}
        b = {"date": "2026-10", "what": "Constellation announced a conditional loan commitment of up to $5 billion from the Department of Energy.", "kind": EV.KINDS[1],
             "rank": 1, "parties": "Constellation; Department of Energy", "sources": [{"url": "https://investors.constellationenergy.com/b"}]}
        c = {"date": "2026-10-05", "what": "The Department of Energy announced a conditional commitment of up to USD 4.2 billion to Vistra Corp.", "kind": EV.KINDS[1],
             "rank": 1, "parties": "Department of Energy; Vistra Corp.", "sources": [{"url": "https://www.energy.gov/c"}]}
        self.assertTrue(EV.same_event(a, b))
        self.assertFalse(EV.same_event(a, c))
        store = {"events": [a]}
        self.assertFalse(EV.add_event(store, b))
        self.assertEqual((store["events"][0]["date"], len(store["events"][0]["sources"])), ("2026-10-27", 2))

    def test_a_broken_sentence_is_not_kept(self):
        self.assertFalse(EV.whole_sentence("The Nuclear Regulatory Commission published its Part 53 final rule, which took effect on 2026-."))
        self.assertFalse(EV.whole_sentence("Vistra and Meta signed agreements totalling ."))
        self.assertFalse(EV.whole_sentence("The Department closed a loan of up to"))
        self.assertTrue(EV.whole_sentence("Vistra and Meta signed 20-year agreements for 2,176 MW of operating generation and 433 MW of uprates."))
        self.assertTrue(EV.whole_sentence("Holtec International began loading fuel into the reactor at the Palisades nuclear power plant"))

    def test_a_held_store_is_read_by_todays_rule(self):
        import tempfile
        a = {"date": "2026-11-30", "what": "Holtec International announced Palisades entered cold shutdown after fuel loading.", "kind": EV.KINDS[0], "rank": 2,
             "parties": "Holtec International", "sources": [{"url": "https://world-nuclear-news.org/a"}]}
        b = dict(a, what="Holtec International completed fuel loading at Palisades, entering Mode 5.", sources=[{"url": "https://holtecinternational.com/b"}])
        c = dict(a, date="2026-03", what="The Commission published its final rule, which took effect on 2026-.", sources=[{"url": "https://www.nrc.gov/c"}])
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "events_x.json")
            EV.save_store(path, {"version": EV.VERSION, "niche": "n", "geography": "US", "events": [a, b, c], "leads": [], "left_out": [], "passes": []})
            st = EV.load_store(path)
        self.assertEqual(len(st["events"]), 1)
        self.assertEqual(len(st["events"][0]["sources"]), 2)

    def test_two_commitments_on_one_agencys_pages_are_two_events(self):
        a = {"date": "2026-10-27", "what": "The Department of Energy announced a conditional loan commitment of up to USD 5 billion for uprates across Constellation Energy's plants.",
             "kind": EV.KINDS[1], "rank": 1, "parties": "Department of Energy; Constellation Energy",
             "sources": [{"url": "https://www.energy.gov/a", "title": "Energy Department Announces $5 Billion Loan", "passages": ["up to $5 billion"]},
                         {"url": "https://www.powermag.com/roundup", "title": "DOE loans", "passages": ["Constellation up to $5 billion; Vistra $4.2 billion"]}]}
        b = {"date": "2026-10-05", "what": "The Department of Energy announced a conditional loan commitment of up to USD 4.2 billion for uprates across Vistra's fleet.",
             "kind": EV.KINDS[1], "rank": 1, "parties": "Department of Energy; Vistra",
             "sources": [{"url": "https://www.energy.gov/b", "title": "Energy Department Announces $4.2 Billion Investment", "passages": ["up to $4.2 billion"]},
                         {"url": "https://www.powermag.com/roundup", "title": "DOE loans", "passages": ["Constellation up to $5 billion; Vistra $4.2 billion"]}]}
        self.assertFalse(EV.same_event(a, b))
        store = {"events": [a]}
        self.assertTrue(EV.add_event(store, b))
        # a page that does not hold an event's amount is not offered as its source
        merged = dict(a, sources=a["sources"] + [b["sources"][0]])
        r = Stand([], [])
        got = EV.register(r, {"events": [merged]}, TODAY)
        self.assertEqual(sorted(s["url"] for s in r.sources.values()), ["https://www.energy.gov/a", "https://www.powermag.com/roundup"])
        self.assertEqual(len(got[0]["ids"]), 2)
        self.assertIn("4.2 billion", EV.money_forms(b["what"]))
        self.assertIn("4.2b", EV.money_forms(b["what"]))

    def test_an_event_its_own_pages_do_not_state_is_taken_out(self):
        letter = {"date": "2026-07-16", "what": "The Department of Energy issued a federal loan guarantee to Georgia Power Company for a battery project in Bartow County, Georgia.",
                  "kind": EV.KINDS[1], "rank": 2, "parties": "Department of Energy; Georgia Power",
                  "sources": [{"url": "https://www.energy.gov/x.pdf", "title": "Letter", "passages": ["DOE has completed its environmental review of the Bowen battery for possible inclusion in the guarantee."]}]}
        loan = {"date": "2026-09-08", "what": "The Department of Energy closed a USD 1.9 billion loan to NextEra Energy.", "kind": EV.KINDS[1], "rank": 1, "parties": "",
                "sources": [{"url": "https://www.energy.gov/y", "title": "Energy Department Closes $1.9 Billion Loan", "passages": ["closed a $1.9 billion loan"]}]}
        asked = {}

        def fake(r, what, system, user, schema, model=None, max_tokens=0):
            asked["user"], asked["system"] = user, system
            return {"verdicts": [{"n": 1, "passages_say": "an environmental review was completed", "verdict": "other_act"},
                                 {"n": 2, "passages_say": "closed a loan; the amount is in the title", "verdict": "detail"},
                                 {"n": 9, "passages_say": "no such line", "verdict": "other_act"}]}
        earlier = {"date": "2026-02-12", "what": "Treasury issued Notice 2026-15 on storage.", "why": "the passages of its own pages do not state it; they say: Treasury and IRS issued a notice on material assistance",
                   "sources": ["https://www.irs.gov/n"]}
        store, said, old = {"events": [letter, loan], "left_out": [earlier], "leads": [{"expect": "an older lead", "found": False}]}, [], EV.ask_json
        EV.ask_json = fake
        try:
            self.assertEqual(EV.told_by_page(None, store, said.append), 1)
        finally:
            EV.ask_json = old
        self.assertEqual([e["date"] for e in store["events"]], ["2026-09-08"])
        self.assertIn("an environmental review was completed", store["left_out"][-1]["why"])
        self.assertEqual(store["left_out"][-1]["event"]["date"], "2026-07-16")       # kept whole
        # what a recheck took out, now and earlier, is held as a lead ahead of the older leads; a lead is not a fact
        self.assertEqual([x["expect"][:30] for x in store["leads"]],
                         ["an environmental review was co", "Treasury and IRS issued a noti", "an older lead"])
        self.assertTrue(any("it stays" in line for line in said))
        self.assertEqual(EV.told_by_page(None, {"events": [], "left_out": [earlier], "leads": []}, said.append), 0)   # an earlier taking is a lead once
        self.assertIn("1. SENTENCE (2026-07-16)", asked["user"])
        self.assertIn("completed its environmental review", asked["user"])
        self.assertIn("Use nothing you know beyond the titles and passages", " ".join(asked["system"].split()))
        self.assertIn("in its own verb", " ".join(EV.LIST_TASK.split()))

    def test_an_event_on_the_press_alone_is_told_as_its_makers_page_tells_it(self):
        press = {"date": "2026-10-28", "what": "The Trump administration gave Constellation Energy USD 5 billion in loans to expand nuclear generating capacity at eight power plants.",
                 "kind": EV.KINDS[1], "rank": 1, "parties": "Department of Energy; Constellation Energy",
                 "sources": [{"url": "https://techcrunch.com/2026/10/28/x", "title": "Constellation gets $5B", "passages": ["$5 billion in loans"]}]}
        own = {"date": "2026-10-27", "what": "The Department of Energy announced a conditional loan commitment of up to USD 5 billion for uprates across Constellation Energy's plants.",
               "kind": EV.KINDS[1], "rank": 1, "parties": "Department of Energy; Constellation Energy",
               "sources": [{"url": "https://www.energy.gov/articles/a", "title": "Energy Department Announces $5 Billion Loan", "passages": ["conditional commitment of up to $5 billion"]}]}
        store, said = {"niche": "datacenter", "events": [dict(press)]}, []
        self.assertEqual(EV.told_by_its_maker(store, [{"niche": "nuclear", "events": [own]}], said.append), 1)
        e = store["events"][0]
        self.assertEqual((e["date"], e["what"]), (own["date"], own["what"]))
        self.assertEqual([s["url"] for s in e["sources"]], ["https://www.energy.gov/articles/a", "https://techcrunch.com/2026/10/28/x"])
        # an event already on its maker's page, and one no sibling holds, stay as they are
        kept = {"niche": "datacenter", "events": [dict(own)]}
        self.assertEqual(EV.told_by_its_maker(kept, [{"niche": "nuclear", "events": [dict(press)]}], said.append), 0)
        alone = {"niche": "datacenter", "events": [dict(press)]}
        self.assertEqual(EV.told_by_its_maker(alone, [{"niche": "storage", "events": []}], said.append), 0)

    def test_one_launch_told_by_the_agency_and_the_press(self):
        a = {"date": "2026-03-12", "what": "The Department of Energy launched the UPRISE Initiative, aiming for 2.5 GW by 2027 and 5 GW by 2029.", "kind": EV.KINDS[1],
             "rank": 1, "parties": "Department of Energy", "sources": [{"url": "https://www.energy.gov/a"}]}
        b = dict(a, what="The US Department of Energy unveiled the UPRISE initiative targeting 5 GW of new nuclear capacity by 2029.", parties="US Department of Energy",
                 sources=[{"url": "https://www.powermag.com/b"}])
        c = dict(a, what="The Department of Energy closed a loan of USD 1.9 billion to NextEra Energy.", parties="Department of Energy; NextEra Energy",
                 sources=[{"url": "https://www.energy.gov/c"}])
        self.assertTrue(EV.same_event(a, b))
        self.assertFalse(EV.same_event(a, c) and not (EV._numbers(a["what"]) & EV._numbers(c["what"])))

    def test_one_step_a_day_apart_is_one_event(self):
        a = {"date": "2026-12-01", "what": "Holtec International completed nuclear fuel loading and reassembled the reactor head at the Palisades nuclear plant in Michigan.",
             "kind": EV.KINDS[0], "rank": 1, "parties": "Holtec International", "sources": [{"url": "https://www.nucnet.org/a"}]}
        b = dict(a, date="2026-11-30", what="Holtec International announced the Palisades Nuclear Power Plant entered cold shutdown after fuel loading was completed and the reactor head reassembled.",
                 sources=[{"url": "https://holtecinternational.com/b"}])
        c = dict(a, date="2026-12-04", what="Holtec International filed for an initial public offering.", sources=[{"url": "https://www.sec.gov/c"}])
        self.assertTrue(EV.same_event(a, b))
        self.assertFalse(EV.same_event(a, c))

    def test_an_unanswered_lead_is_looked_up_once_more_and_only_once(self):
        store = EV.load_store(None, "n", "US")
        store["events"].append({"date": "2026-01-09", "what": "x", "kind": EV.KINDS[0], "rank": 1, "parties": "", "sources": []})
        store["leads"] = [{"expect": "the loan closed", "search": "loan closed", "found": False, "day": "2026-12-09"},
                          {"expect": "answered already", "search": "s", "found": True, "day": "2026-12-09"}]
        r = Stand([("notes [S1]", PAGES[:1])], [])
        row = dict(ROWS["events"][0], lead=1)
        EV.ask_json = stand_json([{"events": [row]}])
        got = EV.build(r, "n", "US", store, lambda *_: None, today=TODAY, search=False, again=True, hosts=["energy.gov"])
        self.assertEqual(got["leads"], 1)
        self.assertEqual([x["found"] for x in store["leads"]], [True, True])
        self.assertEqual(len(store["leads"]), 2)
        self.assertNotIn("a fresh reader", " ".join(w for w, _ in r.asked))
        r2 = Stand([], [])
        got2 = EV.build(r2, "n", "US", store, lambda *_: None, today=TODAY, search=False, again=True)
        self.assertEqual(got2["leads"], 0)

    def test_a_held_grid_named_only_as_the_place(self):
        meta = "Meta entered into 20-year power purchase agreements for more than 2,600 megawatts from three Vistra nuclear plants in the PJM Interconnection, including 433 MW of uprates."
        self.assertEqual(EV.place_only(meta, "Meta; Vistra"),
                         "Meta entered into 20-year power purchase agreements for more than 2,600 megawatts from three Vistra nuclear plants, including 433 MW of uprates.")
        google = "Google and Constellation Energy announced a 20-year agreement supporting USD 4.3 billion of upgrades at 11 nuclear units in PJM to add 890 MW of capacity."
        self.assertNotIn("PJM", EV.place_only(google, "Google; Constellation Energy"))
        # a list of parties that names the grid (the lister counts it among "the plants it names") changes nothing
        self.assertNotIn("PJM", EV.place_only(meta, "Meta; Vistra; PJM"))
        self.assertEqual(EV.place_only("A 20-year agreement with Google supports 890 MW of uprates at 11 PJM units."),
                         "A 20-year agreement with Google supports 890 MW of uprates at 11 units.")
        # the grid's own figure keeps the grid's name, and the writer's rule of 6 December then cuts it
        auction = "PJM Interconnection announced its 2028/2029 Base Residual Auction cleared 525 MW of uprates."
        self.assertEqual(EV.place_only(auction, "PJM Interconnection"), auction)
        price = "Constellation said capacity prices in PJM reached USD 329 per MW-day."
        self.assertEqual(EV.place_only(price, "Constellation"), price)
        load = "Dominion reported 47 GW of datacenter demand in PJM."
        self.assertEqual(EV.place_only(load, "Dominion"), load)
        r = Stand([], [])
        store = {"events": [{"date": "2026-01-09", "what": meta, "kind": EV.KINDS[0], "rank": 1, "parties": "Meta; Vistra",
                             "sources": [{"url": "https://www.prnewswire.com/news-releases/x.html", "title": "t", "passages": ["p"]}]}]}
        self.assertNotIn("PJM", EV.register(r, store, TODAY)[0]["what"])

    def test_a_held_grids_own_figure_is_not_offered_and_its_page_is_no_reference(self):
        r = Stand([], [])
        auction = {"date": "2026-07-14", "what": "PJM Interconnection announced its 2028/2029 Base Residual Auction cleared 525 MW of uprates.", "kind": EV.KINDS[0],
                   "rank": 2, "parties": "PJM Interconnection",
                   "sources": [{"url": "https://www.pjm.com/-/media/2026-releases/20260714-pjm-capacity-auction-procures-138318-mw.pdf", "title": "t", "passages": ["p"]}]}
        rule = {"date": "2026-04-16", "what": "PJM Interconnection filed its co-location rules with the Federal Energy Regulatory Commission.", "kind": EV.KINDS[0],
                "rank": 1, "parties": "PJM Interconnection",
                "sources": [{"url": "https://www.pjm.com/-/media/2026-releases/20260714-pjm-capacity-auction-procures-138318-mw.pdf", "title": "t", "passages": ["p"]},
                            {"url": "https://www.utilitydive.com/news/pjm-files/1/", "title": "PJM files co-location rules", "passages": ["p"]}]}
        got = EV.register(r, {"events": [auction, rule]}, TODAY)
        self.assertEqual([e["date"] for e in got], ["2026-04-16"])
        self.assertEqual([s["url"] for s in r.sources.values()], ["https://www.utilitydive.com/news/pjm-files/1/"])

    def test_what_a_cut_figure_leaves_is_mended_or_not_kept(self):
        broken = "Meta entered into agreements for more than 2,600 megawatts, including of operating output and 433 MW of uprates at Perry."
        self.assertFalse(EV.whole_sentence(broken))
        self.assertEqual(EV.tidy_cut(broken), "Meta entered into agreements for more than 2,600 megawatts, including 433 MW of uprates at Perry.")
        self.assertTrue(EV.whole_sentence(EV.tidy_cut(broken)))

    def test_the_day_under_a_long_menu(self):
        page = "Menu " * 2000 + "IRVING, Texas, Jan. 7, 2026. Constellation completed the acquisition."
        self.assertEqual(EV.date_checked("2026-01-07", ["Constellation completed the acquisition"], [""], TODAY, [page]), "2026-01-07")
        self.assertEqual(EV.date_checked("2026-01-08", ["Constellation completed the acquisition"], [""], TODAY, [page]), "")

    def test_a_figure_stands_on_the_page_the_run_fetched(self):
        # the search cited a passage without the figure; the page itself, fetched by the run, holds it
        r = Stand([("notes [S1]", [("https://www.energy.gov/articles/loan", "Energy Department Announces Loan", "44 days ago", "a conditional commitment to Constellation")])], [])
        row = dict(ROWS["events"][2])
        row["sources"] = ["S1"]
        asked = []

        def get(url, headers, timeout, max_bytes):
            asked.append((url, headers.get("User-Agent")))
            if url.endswith("/robots.txt"):
                return 200, {"content-type": "text/plain"}, b"User-agent: *\nDisallow: /private/\n", False
            return 200, {"content-type": "text/html; charset=utf-8"}, (
                b"<html><body><h1>Energy Department Announces Loan</h1><p>October 27, 2026</p><p>The Department announced a conditional commitment of up to "
                b"$5 billion to Constellation for about 1,100 MW of uprates.</p></body></html>"), False
        pages = {}
        EV.ask_json = stand_json([{"events": [row]}, {"leads": []}])
        store = EV.load_store(None, "n", "US")
        log = []
        EV.build(r, "n", "US", store, log.append, today=TODAY, hosts=["energy.gov"],
                 read=lambda rows: EV.read_pages(r, rows, pages, "events-test", TODAY.isoformat(), log.append, get=get))
        self.assertEqual([e["date"] for e in store["events"]], ["2026-10-27"])
        s = store["events"][0]["sources"][0]
        self.assertEqual(s["read"], "the page, fetched by the run")
        self.assertIn("1,100 MW", s["passages"][-1])
        self.assertEqual(asked[0][0], "https://www.energy.gov/robots.txt")          # robots.txt first
        self.assertTrue(all(ua == EV.pg.UA for _, ua in asked))                      # under the ERW's own name
        self.assertEqual(r.domains[0], ["energy.gov"])                               # the first search is limited to the hosts given
        # the same row with no fetch falls: the search's passage does not hold its figures
        r2 = Stand([("notes [S1]", [("https://www.energy.gov/articles/loan", "Energy Department Announces Loan", "44 days ago", "a conditional commitment to Constellation")])], [])
        EV.ask_json = stand_json([{"events": [row]}, {"sentences": []}])
        store2 = EV.load_store(None, "n", "US")
        EV.build(r2, "n", "US", store2, lambda *_: None, today=TODAY)
        self.assertEqual(store2["events"], [])

    def test_a_page_robots_refuses_is_not_read(self):
        r = Stand([("notes [S1]", [("https://www.ans.org/private/x", "t", "", "p")])], [])
        asked = []

        def get(url, headers, timeout, max_bytes):
            asked.append(url)
            return 200, {"content-type": "text/plain"}, b"User-agent: *\nDisallow: /private/\n", False
        r.research("w", "s", "p", 1)
        got = EV.read_pages(r, [{"sources": ["S1"], "parties": ""}], {}, "events-test", TODAY.isoformat(), lambda *_: None, get=get)
        self.assertEqual(got, {})
        self.assertEqual(asked, ["https://www.ans.org/robots.txt"])

    def test_a_lead_is_not_a_fact(self):
        lead_page = ("https://www.ans.org/news/2026-03-13/article-7841/", "DOE launches UPRISE", "March 13, 2026",
                     "On March 12, 2026 the Department of Energy launched UPRISE, with a goal of 5 GW from uprates and restarts by 2029")
        r = Stand([("notes [S1]", PAGES[:1]), ("Lead 1: found [S2]. Lead 2: not found.", [lead_page])], [])
        leads = {"leads": [{"expect": "The Department of Energy's uprate programme", "why": "it sets the target", "search": "DOE uprate program 2026"},
                           {"expect": "Holtec listed on Nasdaq in September 2026 at USD 17 a share", "why": "the only listing", "search": "Holtec IPO priced"}]}
        found = {"events": [{"date": "2026-03-12", "what": "The Department of Energy launched UPRISE, with a goal of 5 GW from uprates and restarts by 2029",
                             "kind": EV.KINDS[1], "parties": "Department of Energy", "rank": 1, "sources": ["S2"], "lead": 1}]}
        EV.ask_json = stand_json([{"events": ROWS["events"][:1]}, leads, found])
        store = EV.load_store(None, "n", "US")
        got = EV.build(r, "n", "US", store, lambda *_: None, today=TODAY)
        self.assertEqual(sorted(e["date"] for e in store["events"]), ["2026-01-09", "2026-03-12"])
        self.assertEqual((got["leads"], got["leads_found"]), (2, 1))
        self.assertEqual([x["found"] for x in store["leads"]], [True, False])
        self.assertFalse(any("Holtec" in e["what"] for e in store["events"]))       # the reader's memory of a listing is nowhere in the store
        reader = next(u for w, u in r.asked if "fresh reader" in w)
        self.assertIn("2026-01-09", reader)
        self.assertNotIn("notes [S1]", reader)                                       # the reader is given the niche and the list, nothing else
        search = r.asked[-2][1]
        self.assertIn("A lead is not a fact", search)

    def test_store_round_trip_and_a_second_pass(self):
        r = Stand([("notes [S1]", PAGES[:1])], [])
        EV.ask_json = stand_json([{"events": ROWS["events"][:1]}, {"leads": []}])
        with tempfile.TemporaryDirectory() as d:
            path = EV.store_path(d, "Nuclear restarts and uprates", "US")
            store = EV.load_store(path, "Nuclear restarts and uprates", "US")
            EV.build(r, "Nuclear restarts and uprates", "US", store, lambda *_: None, today=TODAY)
            EV.save_store(path, store)
            again = EV.load_store(path)
            self.assertEqual(again["events"][0]["date"], "2026-01-09")
            # the same event told by a second page adds the page, not a second line
            twin = dict(again["events"][0], sources=[{"url": "https://www.ans.org/news/2026-01-12/article-7666/", "title": "t", "page_age": "", "passages": ["p"],
                                                      "retrieved": "2026-12-10", "primary": "trade or business press"}], rank=2)
            self.assertFalse(EV.add_event(again, twin))
            self.assertEqual(len(again["events"]), 1)
            self.assertEqual(len(again["events"][0]["sources"]), 2)
            self.assertEqual(again["events"][0]["rank"], 1)
            # the writer's run: the events are sources of the run and head its notes
            w = Stand([], [])
            offered = EV.register(w, again, TODAY)
            self.assertEqual(offered[0]["ids"], ["S1", "S2"])
            self.assertIn("433 MW", " ".join(w.texts_of(["S1"])))
            block = EV.notes_block(offered, again)
            self.assertTrue(block.startswith("The year's events (1,"))
            self.assertIn("- 2026-01-09 | rank 1 |", block)
            self.assertIn("[S1, S2]", block)
            self.assertEqual(EV.register(w, again, dt.date(2028, 1, 1)), [])       # outside the twelve months a year on: not offered

    def test_empty_store_asks_no_reader(self):
        r = Stand([("nothing found", [])], [])
        EV.ask_json = stand_json([{"events": []}])
        store = EV.load_store(None, "n", "US")
        EV.build(r, "n", "US", store, lambda *_: None, today=TODAY)
        self.assertEqual(store["events"], [])
        self.assertFalse(any("fresh reader" in w for w, _ in r.asked))


class Weight(unittest.TestCase):
    def test_the_first_rank_before_the_newest(self):
        offered = [{"date": "2026-01-09", "what": "x", "kind": "k", "rank": 1, "ids": ["S1"]},
                   {"date": "2026-11-20", "what": "y", "kind": "k", "rank": 3, "ids": ["S7"]}]
        changed = [{"date": f"2026-{m:02d}", "text": {"text": f"event {m}", "sources": [f"S{m + 20}"]}} for m in range(2, 12)]
        changed.append({"date": "2026-01-09", "text": {"text": "the year's largest agreement", "sources": ["S1"]}})
        changed.append({"date": "2026-11-20", "text": {"text": "a county permit", "sources": ["S7"]}})
        kept = EV.keep_first_rank(changed, offered, 10)
        texts = [x["text"]["text"] for x in kept]
        self.assertIn("the year's largest agreement", texts)          # January's first rank stands
        self.assertNotIn("a county permit", texts)                    # the newest third rank is the one cut
        self.assertEqual(kept[0]["date"], "2026-11")                  # newest first
        self.assertEqual(kept[-1]["date"], "2026-01-09")
        self.assertEqual(len(kept), 10)


class Wired(unittest.TestCase):
    def test_the_run_takes_the_store(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('ap.add_argument("--events-from"', src)
        self.assertIn("r.year_events, OWNED_YEAR_MOST if owned else YEAR_MOST, rounds, weighty, must_ if owned else None, sy_.is_count if owned else None)", src)      # chain 875: 28 at most, was 14; chain 975: 16 of a checked store
        # a dated sentence of a Risk ranks with the Capital rows, ahead of the stage's second rank
        risk = [{"date": "2026-05", "text": {"text": "second rank", "sources": ["S2"]}}, {"date": "2026-08-03", "text": {"text": "The governor ordered an audit.", "sources": ["S7"]}}]
        got = EV.keep_first_rank(risk, [{"date": "2026-05", "rank": 2, "ids": ["S2"]}], 1, [], {("2026-08-03", "The governor ordered an audit.")})
        self.assertEqual([x["date"] for x in got], ["2026-08-03"])
        # a line that is a Capital row ranks just under the first rank, ahead of the second
        lines = [{"date": "2026-05", "text": {"text": "second rank", "sources": ["S2"]}}, {"date": "2026-02", "text": {"text": "the round", "sources": ["S9"]}}]
        got = EV.keep_first_rank(lines, [{"date": "2026-05", "rank": 2, "ids": ["S2"]}], 1, [{"date": "2026-02", "sources": ["S9"]}])
        self.assertEqual([x["text"]["text"] for x in got], ["the round"])
        self.assertIn("else changed[:10]", src)                       # a run with no store is cut as before
        self.assertIn("events_from=getattr(args, \"events_from\", None)", src)

    def test_no_licensed_host_is_asked(self):
        self.assertIn("pitchbook.com", EV.tb.SEARCH_BLOCKED)
        src = open(os.path.join(ROOT, "warehouse", "thesis", "events.py"), encoding="utf-8").read()
        self.assertNotIn(chr(0x2014), src)


if __name__ == "__main__":
    unittest.main()
