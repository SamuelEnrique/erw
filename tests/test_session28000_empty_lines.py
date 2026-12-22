"""Session 28000 (chain 950, portable-laptop): mend 2 of docs/reviews/thesis-diagnosis-2026-12-17.md, the check in code
that takes the empty lines out of a finished Thesis Builder report (warehouse/thesis/empty_lines.py).

Energy Research Warehouse (ERW). No model call, no network: the check is pure, and it is measured on the reports chain 930
stored with their readers' verdicts (docs/state/c930/reports/). Every sentence quoted below stands in one of those
reports or verdicts.
"""

import importlib.util
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")


def _load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


EL = _load("thesis_empty_lines_28000", "warehouse", "thesis", "empty_lines.py")
ST = _load("thesis_stored_28000", "warehouse", "thesis", "eval", "stored.py")
ON = _load("thesis_empty_on_stored_28000", "warehouse", "thesis", "eval", "empty_on_stored.py")
REPORTS = os.path.join(ROOT, "docs", "state", "c930", "reports")


def stored(name):
    with open(os.path.join(REPORTS, name + ".md"), encoding="utf-8") as f:
        return ST.read(f.read())


class CountsItsTable(unittest.TestCase):
    """Rule 1: a lead sentence whose subject is its own table, or that points at the list under it."""

    def test_the_rows_sorted_by_kind_is_the_table_again(self):
        # LNG try 3, both readers: "Companies lead only counts the table's rows"
        s = ("The companies are six listed owners and developers of terminals, four jointly owned terminals and partnerships, Kinder Morgan's "
             "Elba Island subsidiary, the company behind the Freeport terminal, three private developers of new onshore and floating terminals, "
             "and two investors owned by larger groups.")
        self.assertIn("rows", EL.counts_its_table(s))
        # RNG try 4, both readers: "Companies opening sentence is filler"
        self.assertTrue(EL.counts_its_table("The companies make RNG from landfill gas or farm manure, sell it as vehicle fuel, or hold stakes in plants that do."))
        # time to connect try 5, reader a: "The Companies lead restates its table"
        self.assertTrue(EL.counts_its_table("The companies are of three kinds: five makers of software that automates interconnection intake and studies."))

    def test_a_lead_that_says_what_happened_stays(self):
        # curtailment try 4 and EV try 5: neither reader named these leads
        for s in ("Two buyers, Pacific Gas and Electric Company and Clean Power Alliance, signed the year's long contracts for new solar paired with "
                  "storage in California, and five utilities outside CAISO joined or committed to its two Western markets in 2026.",
                  "Tesla runs the Supercharger network, vehicle makers run three more, and investment firms control two."):
            self.assertEqual(EL.counts_its_table(s), "")

    def test_a_sentence_with_money_a_share_or_a_quantity_says_something(self):
        self.assertEqual(EL.counts_its_table("The companies are five listed producers that raised USD 1.2 billion in the year."), "")
        self.assertEqual(EL.counts_its_table("The companies own 86% of the capacity the list below counts."), "")
        self.assertEqual(EL.counts_its_table("The companies run 2,683.9 MW of plants."), "")
        # a count of rows and a year are no such figure
        self.assertTrue(EL.counts_its_table("The companies are 12 developers that joined the market in 2026."))

    def test_the_table_as_subject_and_a_pointer_to_the_list(self):
        self.assertIn("table itself", EL.counts_its_table("The table lists sixteen companies in four kinds."))
        self.assertIn("points", EL.counts_its_table("The orders that changed exports are listed below."))

    def test_a_pointing_last_clause_is_cut_and_the_rest_kept(self):
        # LNG try 5, reader a: "one sentence that only points at the list below (the Policy lead)"
        lead = stored("lng_try5")["policy"]["fact"]
        kept, gone = EL.lead_kept(lead)
        self.assertEqual(len(gone), 1)
        self.assertTrue(gone[0][0].startswith("and the list below holds the year's orders"))
        self.assertTrue(kept.startswith("Under section 3(c) of the Natural Gas Act"))
        self.assertTrue(kept.endswith("pass as a matter of course."))
        self.assertNotIn("list below", kept)

    def test_a_short_sentence_that_only_points_goes_whole(self):
        kept, gone = EL.lead_kept("FERC sets the rules for interconnection. The list below holds the year's orders.")
        self.assertEqual(kept, "FERC sets the rules for interconnection.")
        self.assertEqual(len(gone), 1)


def _geo():
    return {"niche": "Geothermal power in the US",
            "scope": {"sub_segments": [{"name": "Hydrothermal"}, {"name": "Enhanced geothermal systems (EGS)"}], "definitions": [{"term": "Capacity factor"}]},
            "incumbents": {"fact": {"text": "", "sources": []}, "players": [{"name": "Ormat Technologies, Inc."}, {"name": "Fervo Energy"}]},
            "policy": {"fact": "", "actions": []}, "timing": {"changed": []}, "sources": []}


class NoLinkToTheNiche(unittest.TestCase):
    """Rule 2: a Policy line that names no word of the niche, of a sub-segment, of a term or of a company."""

    UTAH = {"date": "2025-05-07", "agency": "Utah Legislature", "title": "S.B. 132 Electric Utility Amendments (2025 General Session)",
            "why": "Sets service rules for large-scale electrical loads, and a framework for closed private generation systems", "url": "https://le.utah.gov/x.pdf"}
    BLM = {"date": "2026-04-28", "agency": "Department of the Interior", "title": "National Environmental Policy Act Implementing Procedures for the Bureau of Land Management",
           "why": "Adds a categorical exclusion for geothermal exploration operations", "url": "https://www.federalregister.gov/d/x"}
    NEVADA = {"date": "2024-05-21", "agency": "Public Utilities Commission of Nevada", "title": "Applications of Nevada Power Company to implement Clean Transition Tariff",
              "why": "Tariff letting eligible customers take service from new clean resources; Ormat's Google agreement uses it", "url": "https://pucweb1.state.nv.us/x"}

    def test_a_line_that_never_names_the_niche_goes(self):
        # geothermal try 5, reader a: the Utah S.B. 132 line "never says how the bill bears on geothermal"
        rep = _geo()
        rep["policy"]["actions"] = [dict(self.UTAH), dict(self.BLM), dict(self.NEVADA)]
        after, taken, _ = EL.take_out(rep)
        self.assertEqual([a["agency"] for a in after["policy"]["actions"]], ["Department of the Interior", "Public Utilities Commission of Nevada"])
        self.assertEqual([(t["rule"], t["section"]) for t in taken], [("no_link_to_the_niche", "Policy")])
        self.assertIn("S.B. 132", taken[0]["text"])

    def test_a_company_of_the_table_is_a_link(self):
        own, firms = EL.niche_words(_geo())
        self.assertIn("geothermal", own)
        self.assertIn("ormat", firms)
        self.assertTrue(EL.linked(self.NEVADA, own, firms))      # by Ormat alone
        self.assertFalse(EL.linked(self.UTAH, own, firms))

    def test_a_longer_word_may_hold_the_niche_s_word(self):
        rep = {"niche": "Time to connect new power plants to the grid", "scope": {}, "incumbents": {"players": []}}
        own, firms = EL.niche_words(rep)
        self.assertTrue(EL.linked({"title": "Order approving PJM's expedited interconnection track", "why": ""}, own, firms))
        self.assertFalse(EL.linked({"title": "Order on a wholesale rate schedule", "why": "sets a return on equity"}, own, firms))

    def test_words_every_niche_shares_link_nothing(self):
        rep = {"niche": "Geothermal power in the US", "scope": {}, "incumbents": {"players": []}}
        own, _ = EL.niche_words(rep)
        self.assertEqual(own, {"geothermal"})      # "power", "in", "the" and "US" are every niche's words

    def test_a_why_that_is_its_title_again_is_taken_off_its_line(self):
        # LNG try 1, both readers: "Policy why lines only repeat the docket titles"
        rep = stored("lng_try1")
        after, taken, _ = EL.take_out(rep)
        hit = [t for t in taken if t["rule"] == "why_is_its_title"]
        self.assertEqual(len(hit), 1)
        self.assertIn("Notice of Scoping Period", hit[0]["text"])
        line = next(a for a in after["policy"]["actions"] if "Notice of Scoping Period" in a["title"])
        self.assertEqual(line["why"], "")      # the line stays, without the why
        self.assertEqual(len(after["policy"]["actions"]), len(rep["policy"]["actions"]))      # no line of this report goes for its why

    def test_a_report_with_no_niche_words_loses_no_policy_line(self):
        rep = _geo()
        rep["niche"], rep["scope"], rep["incumbents"]["players"] = "", {}, []
        rep["policy"]["actions"] = [dict(self.UTAH)]
        after, taken, _ = EL.take_out(rep)
        self.assertEqual(len(after["policy"]["actions"]), 1)
        self.assertEqual(taken, [])


def _year(policy, changed, sources=()):
    rep = _geo()
    rep["policy"]["actions"] = policy
    rep["timing"]["changed"] = changed
    rep["sources"] = [{"id": i, "url": u} for i, u in sources]
    return rep


class SecondTelling(unittest.TestCase):
    """Rule 3: the second telling of one act goes when it adds no word of its own. The twelve months keep every event."""

    EVENT = {"date": "2026-04-28", "text": {"text": "The Interior Department added a categorical exclusion for geothermal exploration operations on federal land.", "sources": ["S3"]}}

    def test_a_title_alone_for_an_act_the_twelve_months_tell_goes(self):
        # the tool's own design since chain 875: an event of the year listed again under Policy by its page's title
        act = {"date": "2026-04-28", "agency": "Department of the Interior", "title": "Geothermal Exploration Categorical Exclusion", "why": "", "url": "https://doi.gov/ce"}
        after, taken, left = EL.take_out(_year([act], [dict(self.EVENT)], [("S3", "https://doi.gov/ce")]))
        self.assertEqual(after["policy"]["actions"], [])
        self.assertEqual([t["rule"] for t in taken], ["second_telling"])
        self.assertIn("adds no word of its own", taken[0]["because"])
        self.assertEqual(len(after["timing"]["changed"]), 1)      # the twelve months keep the event
        self.assertEqual(left, [])

    def test_a_why_the_twelve_months_already_say_goes(self):
        act = {"date": "2026-04-28", "agency": "Department of the Interior", "title": "Geothermal Exploration Categorical Exclusion",
               "why": "adds a categorical exclusion for geothermal exploration operations", "url": "https://doi.gov/ce"}
        after, taken, _ = EL.take_out(_year([act], [dict(self.EVENT)], [("S3", "https://doi.gov/ce")]))
        self.assertEqual(after["policy"]["actions"], [])
        self.assertIn("in the words of its why line", taken[0]["because"])

    def test_a_why_in_words_of_its_own_stays_and_is_counted_for_a_ruling(self):
        act = {"date": "2026-04-28", "agency": "Department of the Interior", "title": "Geothermal Exploration Categorical Exclusion",
               "why": "lets a developer drill temperature gradient wells without a separate environmental assessment", "url": "https://doi.gov/ce"}
        after, taken, left = EL.take_out(_year([act], [dict(self.EVENT)], [("S3", "https://doi.gov/ce")]))
        self.assertEqual(len(after["policy"]["actions"]), 1)
        self.assertEqual(taken, [])
        self.assertEqual(len(left), 1)
        self.assertIn("temperature gradient", left[0]["policy"])

    def test_one_act_by_its_document_s_number_or_by_its_page_never_by_its_month_alone(self):
        a = {"date": "2026-05-06", "title": "Order Granting Long-Term Authorization to Export Liquefied Natural Gas, DOE/HGEO Order No. 5418", "url": ""}
        e = {"date": "2026-05-06", "text": {"text": "The Department of Energy issued Order No. 5418, authorizing Plaquemines Expansion to export LNG.", "sources": ["S6"]}}
        self.assertTrue(EL.one_act(a, e, {}))
        other = {"date": "2026-05-26", "text": {"text": "The Department of Energy issued Order No. 4374-B for Freeport LNG Train 4.", "sources": ["S9"]}}
        self.assertFalse(EL.one_act(a, other, {}))
        self.assertFalse(EL.one_act(a, {"date": "2026-06-06", "text": {"text": "Order No. 5418 was published.", "sources": []}}, {}))      # another month
        self.assertEqual(EL.designators("H.R. 2347 of 2026 and Decision 26-02-057, Docket No. EL25-49-000, in 2025"), {"HR2347", "26-02-057", "EL25-49-000"})

    def test_the_second_policy_line_for_one_document_goes(self):
        a = {"date": "2026-01-23", "agency": "U.S. District Court", "title": "Judgment in a Civil Case, State of Washington v. U.S. Department of Transportation",
             "why": "bars withholding NEVI funds for geothermal", "url": "https://court.example/judgment"}
        after, taken, _ = EL.take_out(_year([dict(a), dict(a)], []))
        self.assertEqual(len(after["policy"]["actions"]), 1)
        self.assertIn("already lists this document", taken[0]["because"])

    def test_the_shorter_of_two_lines_of_one_day_and_page_goes(self):
        long_ = {"date": "2026-08-19", "text": {"text": "Utah's geothermal lease sale took USD 24,706,280 in total receipts, the second largest lease sale in the bureau's history.", "sources": ["S5"]}}
        short = {"date": "2026-08-19", "text": {"text": "Utah's geothermal lease sale took USD 24,706,280 in total receipts.", "sources": ["S5"]}}
        other = {"date": "2026-08-19", "text": {"text": "Ormat closed a tax equity financing for its Nevada plants.", "sources": ["S5"]}}
        after, taken, _ = EL.take_out(_year([], [dict(long_), dict(short), dict(other)]))
        self.assertEqual([e["text"]["text"] for e in after["timing"]["changed"]], [long_["text"]["text"], other["text"]["text"]])
        self.assertEqual([t["section"] for t in taken], ["The last twelve months"])

    def test_the_report_given_is_not_changed(self):
        rep = stored("tc_try4")
        before = repr(rep)
        EL.take_out(rep)
        self.assertEqual(repr(rep), before)


class OnTheStoredReports(unittest.TestCase):
    """The check measured on chain 930's 38 stored reports, 32 of them read by two readers each (64 verdicts)."""

    @classmethod
    def setUpClass(cls):
        cls.rows = ON.measure()

    def by_rule(self, rule):
        return sum(1 for r in self.rows for t in r["taken"] if t["rule"] == rule)

    def test_every_stored_report_is_read_whole(self):
        self.assertEqual(len(self.rows), 38)
        self.assertEqual(sum(r["read"] for r in self.rows), 64)
        self.assertEqual([r["name"] for r in self.rows if r["unread"]], [])      # no line of a stored report the parser could not place

    def test_the_counts_of_what_is_taken_out(self):
        self.assertEqual(sum(len(r["taken"]) for r in self.rows), 59)
        self.assertEqual({k: self.by_rule(k) for k in EL.RULES},
                         {"counts_its_table": 31, "no_link_to_the_niche": 10, "why_is_its_title": 2, "second_telling": 16})
        self.assertEqual(sum(r["lines"] for r in self.rows), 517)
        self.assertEqual(sum(len(r["left"]) for r in self.rows), 24)      # acts still under Policy and in the twelve months, for a ruling

    def test_every_report_a_reader_judged_loses_at_least_one_line(self):
        # filler was named in 62 of the 64 verdicts; the two that named none are uranium try 3's
        none = [r["name"] for r in self.rows if r["read"] and not r["taken"]]
        self.assertEqual(none, [])

    def test_no_line_taken_out_was_called_useful_by_a_reader(self):
        named = [(r["name"], t) for r in self.rows for t in r["taken"] if t["praised"]]
        # two lines are named in a reader's praise; each was read in its verdict, and neither is called useful there
        self.assertEqual(sorted(n for n, _ in named), ["curt_try3", "tc_try5"])
        for name, t in named:
            self.assertTrue(ON.read_as(name, t), f"{name}: a line named in a reader's praise that no one has read: {t['text'][:80]}")
        self.assertEqual(len(ON.READ), len(named))      # no reading left over for a line no longer taken out

    def test_the_companies_leads_readers_called_filler_are_taken_out(self):
        # the verdicts that name the Companies lead as restating its table (docs/state/c945/fault_codes.json, code FILLER)
        for name in ("curt_try3", "curt_try5", "ev_try3", "ev_try4", "geo_try2", "geo_try3", "geo_try5", "lng_try2", "lng_try3", "lng_try4", "lng_try5",
                     "pellets_try2", "queue_try2", "rng_try2", "rng_try3", "rng_try4", "rng_try5", "tc_try1", "tc_try3", "tc_try4", "tc_try5", "uranium_try2"):
            row = next(r for r in self.rows if r["name"] == name)
            self.assertTrue(any(t["section"] == "Companies lead" for t in row["taken"]), name)

    def test_the_twelve_months_lose_no_event_to_policy(self):
        for r in self.rows:
            for t in r["taken"]:
                if t["section"] == "The last twelve months":
                    self.assertIn("a longer line of the same day", t["because"])
        self.assertEqual(sum(1 for r in self.rows for t in r["taken"] if t["section"] == "The last twelve months"), 0)

    def test_the_orders_a_reader_called_useful_stay(self):
        # LNG try 2, reader b: "The useful items are 5527 ..., 3846-C ..."
        after, _, _ = EL.take_out(stored("lng_try2"))
        titles = " ".join(a["title"] for a in after["policy"]["actions"])
        self.assertIn("5527", titles)
        self.assertIn("3846-C", titles)

    def test_the_measurement_file_is_the_script_s_own_output(self):
        with open(os.path.join(ROOT, "docs", "state", "c950", "empty_lines_on_stored.md"), encoding="utf-8") as f:
            kept = f.read()
        self.assertTrue(kept.startswith(ON.table(self.rows)))
        self.assertNotIn("NOT YET READ", kept)
        self.assertNotIn("\u2014", kept)


class InTheAssembly(unittest.TestCase):
    """The check runs inside run.market_report, before the references are read off the report."""

    def test_the_assembly_calls_the_check_before_the_references(self):
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            text = f.read()
        body = text[text.index("def market_report("):text.index("_GONE = re.compile")]
        self.assertIn("el.take_out(report, {s[\"id\"]: s[\"url\"] for s in r.sources.values()}, log)", body)
        self.assertLess(body.index("el.take_out("), body.index("cited_ = cited_ids(report)"))
        self.assertLess(body.index("el.take_out("), body.index("no_search_talk(report, log)"))

    def test_a_built_report_loses_its_lead_that_only_counts_its_table(self):
        t14500 = _load("test_session14500_for_28000", "tests", "test_session14500_thesis.py")
        report = t14500.Report("test_companies_status_and_round").build()
        # the stand-in writer's lead: "The companies are test companies."
        self.assertEqual(report["incumbents"]["fact"]["text"], "")
        self.assertEqual(len(report["incumbents"]["players"]), 3)      # the table is whole
        self.assertTrue(any("empty lines (counts its table): Companies lead" in line for line in t14500.LOG))
        self.assertNotIn("empty_lines", report)      # the report gains no key


if __name__ == "__main__":
    unittest.main()
