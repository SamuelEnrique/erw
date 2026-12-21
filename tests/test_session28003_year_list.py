"""Session 28003 (chain 950, portable-laptop): mend 3 of docs/reviews/thesis-diagnosis-2026-12-17.md, the year's events
and laws of each niche in the store: the schema and validator (warehouse/thesis/year_list.py), the builder from the
held documents (warehouse/thesis/eval/year_lists.py) and the nine lists (warehouse/thesis/lists/events/).

Energy Research Warehouse (ERW). No model call, no network: a list is filled from chain 930's stored reports and the
final packets of its three events stores and from nowhere else, and the validator opens each document to see that an
event's words stand in it. The events of Testco are written for the test.
"""

import copy
import datetime as dt
import glob
import importlib.util
import json
import os
import re
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
os.environ.setdefault("RESEARCH_GENERAL", "off")


def _load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


YL = _load("thesis_year_list_28003", "warehouse", "thesis", "year_list.py")
BL = _load("thesis_year_lists_28003", "warehouse", "thesis", "eval", "year_lists.py")
EV = BL.ev

DOC = "docs/state/c930/reports/testco.md"
PAGE = "https://www.energy.gov/testco-order"
LATER = "https://www.energy.gov/testco-final"
SIX = ("queue", "ev", "rng", "geo", "pellets", "uranium")


def event(**more):
    e = {"date": "2026-03-04", "what": "The Department of Energy proposed a rule on Testco's export terminal in Louisiana.", "kind": YL.KINDS[6], "rank": 2,
         "parties": "Department of Energy; Testco",
         "sources": [{"url": PAGE, "title": "Order", "page_age": "", "passages": [], "read": f"cited by {DOC}; its passage is not held here", "retrieved": "", "primary": "agency or regulator"}],
         "found_by": "the test", "lead": "", "day": "2026-12-18", "law": True, "from": DOC,
         "said": "2026-03-04: The Department of Energy proposed a rule on Testco's export terminal in Louisiana.", "told_in": [DOC],
         "state": {"is": "open", "by": "proposed"}}
    e.update(more)
    return e


def a_list(*events, gaps=None):
    events = list(events) or [event()]
    return {"version": 1, "key": "testco", "niche": "Testco's trade", "geography": "United States", "built": "2026-12-18", "built_from": [DOC], "events": events,
            "leads": [], "left_out": [], "passes": [], "gaps": [g for g in (YL.gap_of(e) for e in events) if g] if gaps is None else gaps}


def held(path):
    if path != DOC:
        raise OSError(path)
    return ("- 2026-03-04: The Department of Energy proposed a rule on Testco's export terminal in Louisiana. [S1]\n"
            "- 2026-09-01: The Department of Energy issued its final rule on Testco's export terminal. [S2]\n", {PAGE, LATER})


FOLLOWED = {"is": "followed", "date": "2026-09-01", "what": "The Department of Energy issued its final rule on Testco's export terminal.", "from": DOC,
            "said": "2026-09-01: The Department of Energy issued its final rule on Testco's export terminal.", "told_in": [DOC], "pages": [LATER]}


class TheSchema(unittest.TestCase):
    def wrong(self, lst, words, held=None):
        errors = YL.validate(lst, held)
        self.assertTrue(any(words in e for e in errors), (words, errors))

    def test_a_sound_list_has_no_error(self):
        self.assertEqual(YL.validate(a_list()), [])
        self.assertEqual(YL.validate(a_list(), held), [])
        self.assertEqual(YL.validate(a_list(event(state=copy.deepcopy(FOLLOWED))), held), [])

    def test_the_form_is_the_events_stores(self):
        self.assertEqual(YL.VERSION, EV.VERSION)
        self.assertEqual(tuple(YL.KINDS), tuple(EV.KINDS))
        self.assertEqual(YL.GAP_STATES, ("open", "not known"))

    def test_the_lists_own_fields(self):
        self.assertEqual(YL.validate([]), ["the list is not an object"])
        self.wrong(dict(a_list(), version=2), "version is 2")
        self.wrong(dict(a_list(), niche=""), "no niche")
        self.wrong(dict(a_list(), left_out=None), "left_out is not a list")

    def test_a_date_is_a_day_or_a_month(self):
        self.assertEqual(YL.validate(a_list(event(date="2026-03"))), [])
        for bad in ("2026", "March 2026", "2026-13-01", "2026-3-4", ""):
            self.wrong(a_list(event(date=bad)), "neither YYYY-MM-DD nor YYYY-MM")

    def test_an_event_is_a_sentence_of_a_kind_with_a_rank(self):
        self.wrong(a_list(event(what="Testco rule.")), "not a sentence")
        self.wrong(a_list(event(what="The Department of Energy proposed a rule on Testco")), "not a sentence")
        self.wrong(a_list(event(kind="a rule")), "not one of the stage's")
        self.wrong(a_list(event(rank=4)), "rank is not 1, 2 or 3")
        self.wrong(a_list(event(law="yes")), "whether it is a law")

    def test_an_event_is_listed_once(self):
        self.wrong(a_list(event(), event()), "listed twice")

    def test_an_event_rests_on_a_page(self):
        self.wrong(a_list(event(sources=[])), "rests on no page")
        self.wrong(a_list(event(sources=[dict(event()["sources"][0], url="energy.gov")])), "is not a page's address")
        self.wrong(a_list(event(sources=[dict(event()["sources"][0], url="https://pitchbook.com/profiles/company/1")])), "a source the tool does not read")
        self.wrong(a_list(event(sources=[dict(event()["sources"][0], primary="")])), "its kind of primary page")
        self.wrong(a_list(event(sources=[{"url": PAGE, "primary": "agency or regulator", "read": "x"}])), "its passages")
        for bad in ("15 December 2026", "2026-12-19"):      # not a day, or a day after the list was built
            self.wrong(a_list(event(sources=[dict(event()["sources"][0], retrieved=bad)])), "the day a page was read")
        self.assertEqual(YL.validate(a_list(event(sources=[dict(event()["sources"][0], retrieved="2026-12-15")]))), [])

    def test_an_event_names_the_document_it_was_read_in(self):
        self.wrong(a_list(event(said="")), "the held document it was read in")
        self.wrong(a_list(event(told_in=["docs/other.md"])), "every document that tells it")

    def test_a_state_is_one_of_four(self):
        self.assertEqual(YL.STATES, ("final", "followed", "open", "not known"))
        self.wrong(a_list(event(state={"is": "done"})), "its present state is not one of")
        self.wrong(a_list(event(state=None)), "its present state is not one of")
        self.assertEqual(YL.validate(a_list(event(state={"is": "not known"}))), [])

    def test_a_state_read_off_the_sentence_names_a_word_of_it(self):
        self.wrong(a_list(event(state={"is": "final"})), "names the word")
        self.wrong(a_list(event(state={"is": "final", "by": "issued"})), "is not in its sentence")
        self.assertEqual(YL.validate(a_list(event(state={"is": "final", "by": "Proposed"}))), [])

    def test_a_later_line_is_whole_and_not_earlier(self):
        for k in ("date", "what", "from", "said", "told_in", "pages"):
            st = copy.deepcopy(FOLLOWED)
            st[k] = "" if isinstance(st[k], str) else []
            self.wrong(a_list(event(state=st)), f"a later line needs its {k}")
        self.wrong(a_list(event(state=dict(FOLLOWED, date="2026-01-15"))), "is earlier than it")
        self.wrong(a_list(event(state=dict(FOLLOWED, date="2026-02"))), "is earlier than it")
        self.assertEqual(YL.validate(a_list(event(state=dict(FOLLOWED, date="2026-03")))), [])
        self.wrong(a_list(event(state=dict(FOLLOWED, pages=["pitchbook.com"]))), "the later line")

    def test_every_event_with_no_present_state_is_a_gap_of_the_list(self):
        self.wrong(a_list(gaps=[]), "is not in the list's gaps")
        self.wrong(a_list(event(state={"is": "not known"}), gaps=[]), "is not in the list's gaps")
        self.wrong(a_list(event(state=copy.deepcopy(FOLLOWED)), gaps=["2026-01-01 Something else: told once, and no later held line says where it stands"]), "belongs to no event")
        self.assertEqual(YL.validate(a_list(gaps=[YL.gap_of(event()), YL.LEAD + "Testco's final rule is missing (testco_try1 a)"])), [])

    def test_a_gaps_line_says_which_kind(self):
        self.assertIn("left open by its own words (proposed)", YL.gap_of(event()))
        self.assertIn("told once", YL.gap_of(event(state={"is": "not known"})))
        self.assertIsNone(YL.gap_of(event(state={"is": "final", "by": "proposed"})))
        self.assertIsNone(YL.gap_of(event(state=copy.deepcopy(FOLLOWED))))
        self.assertTrue(YL.gap_of(event()).startswith("2026-03-04 The Department of Energy proposed"))


class AgainstTheHeldDocument(unittest.TestCase):
    def wrong(self, lst, words):
        errors = YL.validate(lst, held)
        self.assertTrue(any(words in e for e in errors), (words, errors))

    def test_the_words_stand_in_the_document(self):
        self.wrong(a_list(event(said="2026-03-04: The Department of Energy made a rule on Testco.")), "its words do not stand in")
        self.assertEqual(YL.validate(a_list(event(said="The Department of Energy  proposed a rule on\nTestco's export terminal in Louisiana.")), held), [])

    def test_the_document_is_held(self):
        e = event(told_in=["docs/state/c930/reports/nowhere.md"])
        e["from"] = "docs/state/c930/reports/nowhere.md"
        self.wrong(a_list(e), "is not held")

    def test_a_page_is_one_a_document_that_tells_the_event_cites(self):
        e = event()
        e["sources"].append(dict(e["sources"][0], url="https://www.energy.gov/another"))
        self.wrong(a_list(e), "is not a page a document that tells it cites")

    def test_the_later_line_stands_too(self):
        self.wrong(a_list(event(state=dict(FOLLOWED, said="2026-09-01: The rule was withdrawn."))), "the later line: its words do not stand in")
        self.wrong(a_list(event(state=dict(FOLLOWED, pages=["https://www.energy.gov/another"]))), "the later line: https://www.energy.gov/another is not a page")

    def test_a_held_document_is_a_path_inside_the_repository(self):
        for bad in ("../outside.md", os.path.abspath(__file__)):
            with self.assertRaises(ValueError):
                YL.held_in_repo(bad)
        text, urls = YL.held_in_repo("docs/state/c930/packets/final/lng.md")
        self.assertIn("rank", text)
        self.assertTrue(any(u.startswith("https://www.energy.gov/") for u in urls))


class ReadingALine(unittest.TestCase):
    """The builder's rules. Each sentence below is written for the test unless it says where it stands."""

    def test_a_state_off_an_events_own_words(self):
        self.assertEqual(BL.own_state("Golden Pass LNG shipped its first cargo from Train 1."), ("final", "shipped its first cargo"))
        self.assertEqual(BL.own_state("Testco said it will acquire the plant.")[0], "open")
        self.assertEqual(BL.own_state("Testco declared force majeure at its terminal.")[0], "open")
        self.assertIsNone(BL.own_state("Testco at the terminal in Louisiana."))

    def test_a_law_is_open_only_where_it_is_proposed_or_applied_for(self):
        self.assertEqual(BL.own_state("The Commission voted to propose a blanket authorization program.", law=True), ("open", "to propose"))
        self.assertEqual(BL.own_state("Testco LNG, LLC; Application for Long-Term Authorization To Export.", law=True), ("open", "Application"))
        # an order on a proposed project, or one that moves a deadline, is itself made
        self.assertEqual(BL.own_state("The Department of Energy authorized Testco to export from its proposed terminal.", law=True)[0], "final")
        self.assertEqual(BL.own_state("The Department of Energy granted Testco an extension of its export commencement deadline.", law=True)[0], "final")
        self.assertEqual(BL.own_state("The NRC staff's draft environmental impact statement was issued.", law=True)[0], "open")
        self.assertEqual(BL.own_state("Proposed regulations for the credit were published.", law=True), ("open", "Proposed regulations"))

    def test_a_company_is_named_by_a_word_of_its_own(self):
        self.assertTrue(BL.named("Cameron LNG shipped a cargo.", "Cameron LNG, LLC"))
        self.assertFalse(BL.named("A terminal in Cameron Parish, Louisiana, took its decision.", "Cameron LNG, LLC"))
        self.assertFalse(BL.named("A project in Louisiana took its decision.", "Louisiana LNG Infrastructure LLC", shared={"louisiana"}))

    def test_one_matter_needs_a_number_or_two_names(self):
        n = lambda t, who=("Testco", "Otherco"): BL.names_in(t, who)
        self.assertTrue(BL.same_matter(n("DOE issued Order No. 5418 to Testco."), n("A court upheld Order No. 5418.")))
        self.assertTrue(BL.same_matter(n("Testco took a decision on its Bayou terminal."), n("Testco's Bayou terminal began operation.")))
        # one company in common, and no more, is not one matter
        self.assertFalse(BL.same_matter(n("Testco signed an agreement with Petrobras."), n("Testco took a decision on its Bayou terminal.")))
        # the words every export order shares are no names
        self.assertFalse(BL.same_matter(n("Order Granting Long-Term Authorization to Export Liquefied Natural Gas to Non-Free Trade Agreement Nations to Testco."),
                                        n("Order Granting Long-Term Authorization to Export Liquefied Natural Gas to Non-Free Trade Agreement Nations to Otherco.")))

    def test_a_later_line_is_of_a_fitting_kind(self):
        K = YL.KINDS
        self.assertTrue(BL.can_follow(K[2], K[9]))
        self.assertTrue(BL.can_follow(K[6], K[7]))
        self.assertFalse(BL.can_follow(K[0], K[9]))
        self.assertTrue(all(BL.can_follow(k, k) for k in K))
        self.assertTrue(BL.later("2026-08-25", "2026-08-03"))
        self.assertFalse(BL.later("2026-08-03", "2026-08-03"))

    def test_a_held_grids_figure_is_not_written_down(self):
        self.assertTrue(BL.held_figure("PJM's capacity auction cleared at 329 dollars."))
        self.assertFalse(BL.held_figure("PJM changed its rules."))
        self.assertFalse(BL.held_figure("ERCOT's price reached 9,000 dollars."))

    def test_two_tellings_of_one_order_are_one_event(self):
        a = event(what="The Department of Energy issued Order No. 5418 authorizing Testco's exports.", said="x")
        b = event(what="Order Granting Long-Term Authorization to Export (DOE Order No. 5418).", said="y", sources=[dict(event()["sources"][0], url=LATER)])
        self.assertTrue(BL.one_telling(a, b))
        self.assertFalse(BL.one_telling(a, dict(b, date="2026-04-04")))

    def test_one_event_told_in_two_places_is_one_and_two_projects_stay_two(self):
        page = lambda u: [dict(event()["sources"][0], url=u)]
        a = event(law=False, parties="", what="New Mexico's lease sale took its total receipts from the winning bids on federal parcels.", sources=page(PAGE))
        b = event(law=True, parties="Bureau of Land Management", what="Lease Sale in New Mexico (Bureau of Land Management): accepted winning bids on federal parcels.", sources=page(LATER))
        self.assertTrue(BL.one_telling(a, b))
        self.assertFalse(BL.one_telling(a, dict(b, date="2026-03")))
        # a name of its own on each side: two projects
        c = event(law=False, parties="", what="A judge ruled that Revolution Wind can resume construction of its project off the coast.", sources=page(PAGE))
        d = event(law=False, parties="", what="A judge granted Empire Wind an injunction allowing construction of its project to resume off the coast.", sources=page(LATER))
        self.assertFalse(BL.one_telling(c, d))
        # an agency's own name is no word in common
        f = event(parties="Federal Energy Regulatory Commission", what="The Federal Energy Regulatory Commission upheld its fast-track decisions.", sources=page(PAGE))
        g = event(parties="Federal Energy Regulatory Commission", what="The Federal Energy Regulatory Commission approved a large load initiative.", sources=page(LATER))
        self.assertFalse(BL.one_telling(f, g))
        self.assertTrue(BL.same_party("EPA", "Environmental Protection Agency; Testco"))
        self.assertFalse(BL.same_party("EPA", "Department of Energy"))


class TheNineLists(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lists = {k: YL.load(k) for k in BL.KEYS}
        cls.built = BL.build_all()

    def all_events(self):
        return [(k, e) for k, lst in self.lists.items() for e in lst["events"]]

    def test_the_six_niches_with_no_events_store_have_a_list_and_the_three_others_too(self):
        self.assertEqual(BL.KEYS[0], "lng")
        self.assertEqual(tuple(BL.KEYS[1:7]), SIX)
        self.assertEqual(set(BL.NO_STORE), set(SIX))
        for k in BL.KEYS:
            self.assertTrue(os.path.exists(YL.path_of(k)), k)
            self.assertGreater(len(self.lists[k]["events"]), 0, k)

    def test_every_list_is_sound_against_the_held_documents(self):
        for k, lst in self.lists.items():
            self.assertEqual(YL.validate(lst, YL.held_in_repo), [], k)

    def test_the_lists_on_disk_are_what_the_builder_makes(self):
        for k in BL.KEYS:
            self.assertEqual(self.lists[k], json.loads(json.dumps(self.built[k])), k)

    def test_the_counts(self):
        want = {"lng": (40, 20, 27, 1, 12, 0), "queue": (9, 4, 7, 0, 2, 0), "ev": (19, 7, 13, 0, 5, 1), "rng": (18, 6, 15, 0, 3, 0), "geo": (22, 8, 22, 0, 0, 0),
                "pellets": (4, 0, 3, 0, 1, 0), "uranium": (18, 10, 12, 1, 4, 1), "tc": (25, 14, 20, 1, 4, 0), "curt": (32, 13, 26, 0, 6, 0)}
        got = {}
        for k, lst in self.lists.items():
            c = YL.counts(lst)
            got[k] = (c["events"], c["laws"], c["final"], c["followed"], c["open"], c["not_known"])
        self.assertEqual(got, want)
        self.assertEqual(sum(v[0] for v in got.values()), 187)
        self.assertEqual(sum(v[4] + v[5] for v in got.values()), 39)
        self.assertEqual(sum(got[k][0] for k in SIX), 90)

    def test_the_stage_reads_each_list_and_keeps_every_event(self):
        for k, lst in self.lists.items():
            st = EV.load_store(YL.path_of(k))
            self.assertEqual([e["what"] for e in st["events"]], [e["what"] for e in lst["events"]], k)
            self.assertEqual(st["niche"], lst["niche"])

    def test_every_event_is_inside_the_twelve_months_and_has_a_primary_page(self):
        for k, e in self.all_events():
            self.assertTrue(EV.in_span(e["date"], BL.TODAY), (k, e["date"]))
            self.assertTrue(any(s["primary"] for s in e["sources"]), (k, e["what"][:60]))
            for s in e["sources"]:
                self.assertEqual(s["primary"], EV.primary_kind(s["url"], e["parties"]), (k, s["url"]))

    def test_a_passage_comes_only_from_a_stores_packet(self):
        """A report's sentence is never put down as a page's passage: only the three final packets hold passages."""
        for k, e in self.all_events():
            for s in e["sources"]:
                if s["passages"]:
                    self.assertIn(k, ("lng", "tc", "curt"), (k, s["url"]))
                    packet = open(os.path.join(ROOT, "docs", "state", "c930", "packets", "final", f"{k}.md"), encoding="utf-8").read()
                    self.assertIn("packets/final", s["read"])
                    for p in s["passages"]:
                        self.assertIn(p, packet, (k, p[:60]))
                else:
                    self.assertIn("is not held here", s["read"], (k, s["url"]))
        for k in SIX:
            self.assertEqual(YL.counts(self.lists[k])["with_passages"], 0, k)

    def test_no_held_grids_figure_is_in_a_list_a_leads_file_or_the_gaps_page(self):
        def walk(x):
            if isinstance(x, dict):
                for v in x.values():
                    yield from walk(v)
            elif isinstance(x, list):
                for v in x:
                    yield from walk(v)
            elif isinstance(x, str):
                yield x
        # the frame this session puts around a held sentence is no figure: the name of the try a line came from, an event's
        # date as YYYY-MM-DD (a held sentence writes its days in words), and the year a lead searches
        tag = re.compile(r"\s*\([a-z]+_try\d(?: [ab])?\)$|\b\d{4}-\d{2}(?:-\d{2})?\b|\b\d{4} latest$")
        for k, lst in self.lists.items():
            for text in walk(lst):
                self.assertFalse(BL.held_figure(tag.sub("", text)), (k, text[:40]))
        for path in glob.glob(os.path.join(YL.LISTS, "*_leads.txt")):
            for line in open(path, encoding="utf-8"):
                self.assertFalse(BL.held_figure(tag.sub("", line.rstrip())), (os.path.basename(path), line[:40]))
        for line in open(os.path.join(ROOT, "docs", "state", "c950", "year_gaps.md"), encoding="utf-8"):
            self.assertFalse(BL.held_figure(tag.sub("", line.rstrip())), line[:40])

    def test_a_line_left_out_says_why_and_is_listed_once(self):
        reasons = ("no primary page", "it cites no page", "a held grid's figure", "outside the twelve months", "its date", "its sentence")
        for k, lst in self.lists.items():
            heads = [(x["date"], x["what"]) for x in lst["left_out"] if not x["what"].startswith("(not written down")]
            self.assertEqual(len(heads), len(set(heads)), k)
            for x in lst["left_out"]:
                self.assertTrue(x["reason"], k)
                self.assertTrue(x["from"].startswith("docs/state/c930/"), k)

    def test_a_followed_event_has_a_later_line_of_another_event_of_the_list(self):
        for k, lst in self.lists.items():
            whats = {e["what"]: e for e in lst["events"]}
            for e in lst["events"]:
                if e["state"]["is"] == "followed":
                    later = whats.get(e["state"]["what"])
                    self.assertIsNotNone(later, (k, e["what"][:60]))
                    self.assertEqual(later["date"], e["state"]["date"])
                    self.assertTrue(BL.later(later["date"], e["date"]))
                    self.assertTrue(BL.can_follow(e["kind"], later["kind"]))

    def test_a_readers_pass_by_hand_is_named_entry_by_entry(self):
        hand = json.load(open(BL.HAND, encoding="utf-8"))
        self.assertEqual((len(hand["same"]), len(hand["not_one_matter"])), (7, 5))
        for x in hand["same"] + hand["not_one_matter"]:
            self.assertIn(x["key"], BL.KEYS)
            self.assertGreater(len(x["why"].split()), 6)
        for k, lst in self.lists.items():
            same, apart = BL.by_hand(k)
            self.assertEqual(len(lst["by_hand"]), len(same) + len(apart), k)
            whats = [(e["date"], e["what"]) for e in lst["events"]]
            for x in same:      # the sentence kept is in the list once, the sentence joined is gone, and its documents stand with the kept one
                self.assertEqual(sum(1 for d, w in whats if d == x["keep"][0] and w.startswith(x["keep"][1])), 1, x["keep"])
                self.assertEqual(sum(1 for d, w in whats if d == x["join"][0] and w.startswith(x["join"][1])), 0, x["join"])
            for x in apart:     # the pair is undone: the event's state is not that later line
                e = BL.the_one(lst["events"], x["event"], "test")
                self.assertFalse(e["state"]["is"] == "followed" and e["state"]["what"].startswith(x["later"][1]), x["event"])
                self.assertIn(e["state"]["is"], ("open", "final", "not known", "followed"))
        self.assertEqual(sum(len(lst["by_hand"]) for lst in self.lists.values()), 12)

    def test_a_hand_entry_that_names_no_event_stops_the_build(self):
        faults = json.load(open(os.path.join(ROOT, "docs", "state", "c950", "event_faults_c945.json"), encoding="utf-8"))
        with self.assertRaises(ValueError):
            BL.build("pellets", faults, hand=([{"key": "pellets", "keep": ["2026-01-01", "No such event"], "join": ["2026-01-02", "Nor this"], "why": "x"}], []))
        with self.assertRaises(ValueError):
            BL.the_one(self.lists["pellets"]["events"], ["2026", "Drax"], "test")
        # without the pass, the rule's own list: three more events in renewable gas, and the rule's pairs
        plain = BL.build("rng", faults, hand=([], []))
        self.assertEqual(len(plain["events"]), 21)
        self.assertEqual(plain["by_hand"], [])

    def test_the_day_a_page_was_read_is_one_a_held_document_gives(self):
        self.assertEqual(BL.read_days("- S101 (web, read 15 December 2026): A title https://www.epa.gov/a\n- E1 (erw): a table\n- S2 (web, read 3 May 2026): B https://b.example/x\n"),
                         {"https://www.epa.gov/a": "2026-12-15", "https://b.example/x": "2026-05-03"})
        texts, n, none = {}, 0, 0
        for k, e in self.all_events():
            for s in e["sources"]:
                if not s["retrieved"]:
                    none += 1
                    continue
                n += 1
                self.assertNotEqual(s["retrieved"], self.lists[k]["built"])
                given = set()
                for path in e["told_in"]:
                    text = texts.setdefault(path, open(os.path.join(ROOT, path), encoding="utf-8").read())
                    if "/packets/" in path:
                        given |= set(re.findall(r"found by the events stage on (\d{4}-\d\d-\d\d)", text))
                    else:
                        given.add(BL.read_days(text).get(s["url"]))
                self.assertIn(s["retrieved"], given, (k, s["url"]))
        self.assertEqual((n, none), (self.pages_with_a_day(), self.pages_without()))
        self.assertGreater(n, 8 * none)

    def pages_with_a_day(self):
        return sum(1 for _, e in self.all_events() for s in e["sources"] if s["retrieved"])

    def pages_without(self):
        return sum(1 for _, e in self.all_events() for s in e["sources"] if not s["retrieved"])

    def test_lng_first(self):
        lng = self.lists["lng"]
        c = YL.counts(lng)
        self.assertEqual(c["with_passages"], 28)
        self.assertEqual(lng["built_from"][0], "docs/state/c930/packets/final/lng.md")
        by = {e["what"]: e for e in lng["events"]}
        hormuz = next(e for w, e in by.items() if w.startswith("QatarEnergy declared force majeure"))
        self.assertEqual(hormuz["state"], {"is": "open", "by": "force majeure"})
        self.assertIn(YL.gap_of(hormuz), lng["gaps"])
        golden = next(e for w, e in by.items() if "shipped its first cargo" in w)
        self.assertEqual(golden["state"]["is"], "final")
        # one event told by the packet and by a report is one event, on the packet's sentence
        self.assertEqual(sum(1 for w in by if "force majeure" in w and w.startswith("QatarEnergy")), 1)
        self.assertGreater(len(hormuz["told_in"]), 1)
        # the EU's rule on Russian gas is told from pages the stage does not count as primary: left out, and said so
        self.assertTrue(any("Russian" in x["what"] and x["reason"].startswith("no primary page") for x in lng["left_out"]))

    def test_the_readers_leads_are_the_last_judged_trys(self):
        faults = json.load(open(os.path.join(ROOT, "docs", "state", "c950", "event_faults_c945.json"), encoding="utf-8"))
        rows = faults["faults"] if isinstance(faults, dict) else faults
        self.assertTrue(all(r["code"] in ("EVENT", "LAW", "STALE") for r in rows))
        self.assertFalse(any(BL.held_figure(r["about"]) for r in rows))
        for k, lst in self.lists.items():
            leads = [g for g in lst["gaps"] if g.startswith(YL.LEAD)]
            self.assertEqual(len(leads), YL.counts(lst)["leads"])
            tries = {m.group(1) for g in leads for m in [re.search(r"\(([a-z]+_try\d) [ab]\)$", g)] if m}
            self.assertLessEqual(len(tries), 1, (k, tries))


class ForTheRun(unittest.TestCase):
    def test_a_lists_gaps_are_a_leads_file_the_stage_reads(self):
        for k in BL.KEYS:
            lst = YL.load(k)
            path = os.path.join(YL.LISTS, f"{k}_leads.txt")
            lines = open(path, encoding="utf-8").read().splitlines()
            self.assertEqual(lines, YL.leads_lines(lst), k)
            leads = EV.leads_of_file(path)
            c = YL.counts(lst)
            primary = sum(1 for x in lst["left_out"] if x["reason"].startswith("no primary page"))
            self.assertEqual(len(leads), c["open"] + c["not_known"] + primary + c["leads"], k)

    def test_a_lead_is_not_a_fact(self):
        lines = YL.leads_lines(a_list())
        self.assertTrue(lines[0].startswith("#") and lines[1].startswith("#"))
        self.assertIn("A lead is not a fact", lines[1])
        self.assertTrue(lines[2].startswith("What became, by today, of this event of 2026-03-04:"))
        self.assertIn(" | Department of Energy; Testco 2026 latest", lines[2])
        self.assertEqual(len(YL.leads_lines(a_list(event(state={"is": "final", "by": "proposed"})))), 2)

    def test_the_stage_offers_a_writer_the_lists_events_with_no_model_call(self):
        class Stand(EV.tb.Researcher):
            def __init__(self):
                self.sources, self.erw, self.cost, self.calls, self.searches, self.model = {}, [], 0.0, 0, 0, "writer"
                self.log = lambda *_: None

        for k, least in (("lng", 35), ("rng", 17), ("uranium", 16)):
            r = Stand()
            st = EV.load_store(YL.path_of(k))
            got = EV.register(r, st, dt.date(2027, 1, 1))
            self.assertGreaterEqual(len(got), least, k)
            self.assertEqual((r.cost, r.calls, r.searches), (0.0, 0, 0))
            self.assertTrue(all(e["ids"] for e in got), k)
            # a page the list gives a read day keeps that day: the run's own day is not put on a page it did not fetch
            days = {s["url"]: s["retrieved"] for e in st["events"] for s in e["sources"] if s["retrieved"]}
            for url, src in r.sources.items():
                if url in days:
                    self.assertEqual(src["retrieved"], days[url], (k, url))

    def test_save_and_load_keep_a_list(self):
        with tempfile.TemporaryDirectory() as d:
            path = YL.save(a_list(), d)
            self.assertEqual(os.path.basename(path), "testco.json")
            self.assertEqual(YL.load("testco", d), a_list())
            self.assertEqual(YL.load(path), a_list())

    def test_no_long_dash_in_what_this_session_wrote(self):
        paths = [YL.__file__, BL.__file__, __file__, os.path.join(ROOT, "docs", "state", "c950", "year_gaps.md"),
                 os.path.join(ROOT, "docs", "state", "c950", "event_faults_c945.json")] + glob.glob(os.path.join(YL.LISTS, "*"))
        self.assertEqual(len(paths), 5 + 19)
        for p in paths:
            self.assertNotIn(chr(0x2014), open(p, encoding="utf-8").read(), p)


if __name__ == "__main__":
    unittest.main()
