"""Session 28001 (chain 950, portable-laptop): mend 5 of docs/reviews/thesis-diagnosis-2026-12-17.md, the rule in code
for the money section of a Thesis Builder report (warehouse/thesis/money.py).

Energy Research Warehouse (ERW). No model call, no network: the rule is pure, and it is measured on the reports chain 930
stored with their readers' verdicts (docs/state/c930/reports/) and on chain 945's 95 coded faults of the money section
(docs/state/c950/money_faults_c945.json). Every row and sentence quoted from a report below stands in that report; the
rows of a company named Testco are written for the test.
"""

import datetime as dt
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


MN = _load("thesis_money_28001", "warehouse", "thesis", "money.py")
ST = _load("thesis_stored_28001", "warehouse", "thesis", "eval", "stored.py")
ON = _load("thesis_money_on_stored_28001", "warehouse", "thesis", "eval", "money_on_stored.py")
REPORTS = os.path.join(ROOT, "docs", "state", "c930", "reports")
TODAY = dt.date(2026, 12, 15)      # the day chain 930's reports were built


def stored(name):
    with open(os.path.join(REPORTS, name + ".md"), encoding="utf-8") as f:
        return ST.read(f.read())


def row(kind, amount="USD 10 million", date="2026-06", company="Testco", investors="", sources=("S1",)):
    return {"date": date, "company": company, "kind": kind, "amount": amount, "investors": investors, "sources": list(sources)}


def section(text, *rows):
    return {"fact": {"text": text, "sources": ["S1"]}, "rounds": list(rows)}


def ruled(name):
    return ON.one(os.path.join(REPORTS, name + ".md"))


class TheClassOfARow(unittest.TestCase):
    """Rule 1: every row is new money or not, read from the words of its own kind."""

    def test_the_kinds_of_new_money(self):
        for kind, cls in [("Series B", "equity round"), ("Seed, oversubscribed", "equity round"), ("strategic growth investment", "equity round"),
                          ("Initial public offering, 80,500,000 Class A shares at USD 27.00, gross proceeds", "public offering"),
                          ("at-the-market offerings of Class A common stock, 278,114 shares in the first half of 2026", "public offering"),
                          ("preferred equity investment", "investment"), ("investment, funding development and early construction", "investment"),
                          ("Senior Secured Term Loan, funding about half of the cost of SPL Expansion Phase 1", "debt"),
                          ("project financing: Construction Term Loan and Working Capital Facility", "debt"),
                          ("conditional commitment of a federal loan, Wyoming Intertie transmission line", "debt")]:
            self.assertEqual(MN.class_of(row(kind)), cls, kind)
            self.assertTrue(MN.is_new(cls))

    def test_the_kinds_that_are_not_new_money(self):
        for kind, cls in [("Senior secured notes; refinancing: the proceeds repaid about USD 3.5 billion of borrowings under the Phase 1 credit facilities", "refinancing"),
                          ("senior secured notes in four tranches due 2031 to 2041, to repay part of the borrowings under its existing credit agreements", "part refinancing"),
                          ("5.350% Senior Notes due 2036, part of the proceeds redeeming Sabine Pass Liquefaction's 5.00% Senior Secured Notes due 2027", "part refinancing"),
                          ("final investment decision (project cost)", "project cost"), ("Construction start (project cost), Cormorant Energy Storage Project", "project cost"),
                          ("sale of tax credits (Section 45Z production tax credits)", "sale of tax credits"),
                          ("Department of Energy selection: EGS at Dixie Valley, Nevada, and hydrothermal development at Cove Fort, Utah", "grant or award"),
                          ("NEVI round 1 award, proposed and proceeding to construction", "grant or award"), ("DOE task order to create HALEU enrichment capacity", "grant or award"),
                          ("Take private proposal, unsolicited and non-binding, for the Class A shares LS Power does not own", "change of owner"),
                          ("unsolicited, non-binding proposal to take private the Class A shares not owned by LS Power", "change of owner"),
                          ("Acquisition by Constellation Energy Corporation, completed", "change of owner"),
                          ("Sale of a 45% equity interest in Sempra Infrastructure Partners, which holds 50.2% of Cameron LNG", "change of owner"),
                          ("Loan guarantee for start-up debt, authorized by the CAISO Board of Governors", "guarantee")]:
            self.assertEqual(MN.class_of(row(kind)), cls, kind)
            self.assertFalse(MN.is_new(cls))

    def test_the_first_clause_says_what_the_row_is(self):
        # a series of notes is not a Series A; a round closed before a listing is a round; a joint venture is no venture round
        self.assertEqual(MN.class_of(row("Convertible senior notes due 2031 (USD 725 million Series A at 1.50%, USD 150 million Series B at 0.00%), estimated net proceeds")), "debt")
        self.assertEqual(MN.class_of(row("Series E, closed before its listing in May 2026")), "equity round")
        self.assertEqual(MN.class_of(row("equity contributions to its joint venture with a landfill gas-to-energy developer")), "investment")
        self.assertFalse(MN.is_venture(row("equity contributions to its joint venture with a landfill gas-to-energy developer")))
        # a financing package that holds a tax credit transfer among its parts is a financing, the sale alone a sale
        self.assertEqual(MN.class_of(row("Financing package for the 300 MW/1,200 MWh Nighthawk Energy Storage Project: a USD 482 million debt facility, "
                                         "a USD 169 million preferred equity investment and a USD 268 million tax credit transfer commitment")), "debt")
        self.assertEqual(MN.class_of(row("sale of tax credits (tax credit transfer commitment)")), "sale of tax credits")
        # a federal loan under a guarantee is a loan
        self.assertEqual(MN.class_of(row("DOE loan guarantee: senior secured loan facility")), "debt")

    def test_notes_that_may_repay_debt_are_not_called_a_refinancing(self):
        self.assertEqual(MN.class_of(row("5.800% Senior Notes due 2037, for general corporate purposes that may include repaying the 5.125% Senior Secured Notes due 2027")), "debt")

    def test_a_decision_with_a_cost_is_the_cost_and_one_with_only_its_investors_is_their_investment(self):
        self.assertEqual(MN.class_of(row("Final investment decision on its first floating LNG vessel, Delfin FLNG 1 (4.4 Mtpa); the investor group funds the first phase", "USD 5 billion")), "project cost")
        self.assertEqual(MN.class_of(row("Final Investment Decision (FID)", None, investors="a group of investors led by Global Infrastructure Partners")), "investment")
        self.assertEqual(MN.class_of(row("equity investment at the final investment decision on its first floating LNG vessel", None)), "investment")
        self.assertEqual(MN.class_of(row("project financing at the final investment decision", "9.75 billion USD")), "debt")

    def test_a_run_reads_the_rows_passages_for_a_refinancing_its_kind_does_not_name(self):
        r = row("New Senior Credit Facility, five years, 10.25% interest", "up to USD 200 million", company="Testco Renewables")
        self.assertEqual(MN.class_of(r), "debt")      # the row's own words do not say
        said = ["Testco Renewables entered a senior credit facility of up to USD 200 million. The proceeds of the USD 200 million facility repaid all outstanding debt under the prior credit agreement."]
        self.assertEqual(MN.class_of(r, said), "refinancing")
        part = ["About a third of the USD 200 million facility was used to repay a portion of the borrowings under the prior loan."]
        self.assertEqual(MN.class_of(r, part), "part refinancing")
        other = ["The company also repaid its notes in May. The USD 200 million facility funds two new plants."]
        self.assertEqual(MN.class_of(r, other), "debt")      # the sentence that repays does not hold the row's amount
        self.assertEqual(MN.class_of(row("New Senior Credit Facility", None), said), "debt")      # no amount: the passages are not read

    def test_every_stored_row_has_one_of_the_classes(self):
        seen = set()
        for name in sorted(os.listdir(REPORTS)):
            if name.endswith(".md") and "_try" in name and "verdict" not in name:
                for x in stored(name[:-3])["capital"]["rounds"]:
                    seen.add(MN.class_of(x))
        self.assertEqual(seen, set(MN.NEW) | set(MN.NOT_NEW))


class TheTwelveMonths(unittest.TestCase):
    def test_a_month_a_day_and_a_year_alone(self):
        self.assertTrue(MN.in_window(row("Series A", date="2025-12-10"), TODAY))
        self.assertFalse(MN.in_window(row("Series A", date="2025-11"), TODAY))
        self.assertFalse(MN.in_window(row("Series A", date="2025"), TODAY))       # a year alone is inside only when the whole year is
        self.assertTrue(MN.in_window(row("Series A", date="2026"), TODAY))
        self.assertTrue(MN.in_window(row("Series A", date="2026"), dt.date(2027, 1, 1)))
        self.assertFalse(MN.in_window(row("Series A", date="2026"), dt.date(2027, 2, 1)))
        self.assertTrue(MN.in_window(row("Series A", date=None), TODAY))          # no date a rule can read
        self.assertTrue(MN.in_window(row("Series A", date="2019"), None))         # no day to count from


class NewMoneyLeads(unittest.TestCase):
    """Rule 2: new money of the twelve months comes first in the table and opens the lead; nothing is taken out."""

    def test_the_table_new_money_first_in_the_order_it_stood(self):
        cap = section("", row("grant, state program", company="Testco A"), row("Series A", company="Testco B"), row("senior notes; refinancing: the proceeds repaid its term loan", company="Testco C"),
                      row("Seed", date="2024-01", company="Testco D"), row("term loan", company="Testco E"))
        out, done = MN.by_rule(cap, today=TODAY)
        self.assertEqual([x["company"] for x in out["rounds"]], ["Testco B", "Testco E", "Testco A", "Testco C", "Testco D"])
        self.assertEqual([d["what"] for d in done if d["what"] == "rows ordered"], ["rows ordered"])
        self.assertEqual([x["company"] for x in cap["rounds"]][0], "Testco A")      # the section given is not changed

    def test_the_leads_own_sentence_on_new_money_is_moved_not_rewritten(self):
        r = ruled("geo_try4")
        before, after = MN._sentences(r["before"]["fact"]["text"]), MN._sentences(r["after"]["fact"]["text"])
        self.assertTrue(before[0].startswith("The largest public money found is the Department of Energy's selection"))
        self.assertTrue(after[0].startswith("The largest rounds of private companies are Fervo Energy's USD 462 million Series E"))
        self.assertEqual(sorted(before), sorted(after))      # the same sentences, word for word
        self.assertEqual(MN.class_of(r["after"]["rounds"][0]), "public offering")
        self.assertEqual(len(r["after"]["rounds"]), 13)

    def test_a_sentence_that_leans_on_the_one_before_it_is_not_moved_and_one_is_written(self):
        r = ruled("geo_try2")      # "Money from investors was larger: ..." leans on the sentence on public money
        after = MN._sentences(r["after"]["fact"]["text"])
        self.assertEqual(after[0], "Among the new money found in the twelve months is Fervo Energy's initial public offering of about USD 2.174 billion (May 2026).")
        self.assertTrue(after[1].startswith("The largest public money of the year is two selections"))
        self.assertTrue(after[2].startswith("Money from investors was larger:"))
        r = ruled("curt_try1")     # "In the same month Arevon Energy closed ..."
        self.assertTrue(r["after"]["fact"]["text"].startswith("Among the new money found in the twelve months is Arevon Energy's financing package of USD 920 million (March 2026). Google completed"))

    def test_the_written_sentence_takes_the_largest_row_and_its_sources(self):
        cap = section("Testco A won a grant of USD 3 million. It also grew.", row("grant", "USD 3 million", company="Testco A", sources=("S2",)),
                      row("Series A", "USD 8 million", company="Testco B", sources=("S3",)), row("Series B", "USD 40 million", date="2026-09", company="Testco C", sources=("S4", "S5")))
        out, done = MN.by_rule(cap, today=TODAY)
        self.assertTrue(out["fact"]["text"].startswith("Among the new money found in the twelve months is Testco C's Series B of USD 40 million (September 2026). Testco A won"))
        self.assertEqual(out["fact"]["sources"], ["S1", "S4", "S5"])

    def test_no_new_money_of_the_twelve_months_is_said_first_and_of_the_money(self):
        for name, opens in [("ev_try2", "No money of the twelve months was found: every sum below is older."),
                            ("ev_try3", "No new money of the twelve months was found: the sums below are grants and awards, changes of owner and older money."),
                            ("rng_try5", "No wholly new money of the twelve months was found: the sums below are refinancings, part refinancings, sales of tax credits and older money.")]:
            text = ruled(name)["after"]["fact"]["text"]
            self.assertTrue(text.startswith(opens + " "), name)
            self.assertNotRegex(opens, r"\brows?\b")      # chain 905: a sentence on the rows reads as a machine's

    def test_a_lead_that_opens_with_new_money_is_left_alone(self):
        for name in ("lng_try5", "tc_try2", "tc_try3", "curt_try5"):
            r = ruled(name)
            self.assertEqual([d["what"] for d in r["done"] if d["what"] in ("lead reordered", "lead sentence written")], [], name)
            self.assertTrue(r["after"]["fact"]["text"].startswith(r["before"]["fact"]["text"][:200]), name)

    def test_on_every_stored_report_new_money_opens_the_table_and_the_lead(self):
        for name in sorted(os.listdir(REPORTS)):
            if not (name.endswith(".md") and "_try" in name and "verdict" not in name):
                continue
            r = ruled(name[:-3])
            rows = r["after"]["rounds"]
            if not rows:
                continue
            new = [MN.is_new(MN.class_of(x)) and MN.in_window(x, r["today"]) for x in rows]
            self.assertEqual(new, sorted(new, reverse=True), name)      # every row of new money stands above every other row
            first = MN._sentences(r["after"]["fact"]["text"])[0]
            named = MN.named_rows(first, rows)
            if any(new):
                self.assertTrue(not named or new[named[0]], f"{name}: {first[:90]}")
            else:
                self.assertRegex(first, r"^No (?:wholly )?(?:new )?money of the twelve months was found", name)

    def test_nothing_is_taken_out_and_a_second_pass_does_nothing(self):
        rows, _ = ON.measure()
        self.assertEqual(len(rows), 32)
        self.assertEqual(sum(len(r["classes"]) for r in rows), 189)
        self.assertEqual([r["name"] for r in rows if r["lost_rows"] or r["lost_sentences"]], [])
        self.assertEqual([r["name"] for r in rows if r["second_pass"]], [])
        for r in rows:
            self.assertEqual(len(r["after"]["rounds"]), len(r["before"]["rounds"]))


class LabelledAsSuch(unittest.TestCase):
    """Rule 3: a refinancing, a grant or a project's cost says so in its row and in the lead."""

    def test_a_row_whose_kind_does_not_say_the_word_gains_it(self):
        self.assertEqual(MN.label(row("senior secured notes, to repay the borrowings under its credit agreements"), "refinancing"),
                         "Refinancing: senior secured notes, to repay the borrowings under its credit agreements")
        self.assertEqual(MN.label(row("federal funding, second round of the program"), "grant or award"), "Grant or award: federal funding, second round of the program")
        self.assertEqual(MN.label(row("Final investment decision on its first vessel"), "project cost"), "Project cost: Final investment decision on its first vessel")

    def test_a_row_that_says_it_is_left_as_written(self):
        for kind, cls in [("Senior secured notes; refinancing: the proceeds repaid about USD 3.5 billion of borrowings", "refinancing"),
                          ("final investment decision (project cost)", "project cost"), ("Department of Energy selection: EGS at Dixie Valley", "grant or award"),
                          ("Series B", "equity round"), ("sale of tax credits", "sale of tax credits")]:
            self.assertEqual(MN.label(row(kind), cls), kind)

    def test_the_rows_labelled_on_the_stored_reports(self):
        rows, _ = ON.measure()
        labelled = {r["name"]: [d["text"].split(":")[1].strip() for d in r["done"] if d["what"] == "labelled"] for r in rows}
        self.assertEqual({k: v for k, v in labelled.items() if v},
                         {"geo_try4": ["Part refinancing"], "lng_try2": ["Project cost"], "lng_try3": ["Part refinancing", "Part refinancing"], "lng_try4": ["Part refinancing"],
                          "rng_try3": ["Part refinancing"], "rng_try5": ["Part refinancing"], "tc_try4": ["Grant or award"]})
        # the rows two readers praised for saying which money refinances (LNG try 5) are as they were
        r = ruled("lng_try5")
        self.assertEqual(sorted(x["kind"] for x in r["after"]["rounds"]), sorted(x["kind"] for x in r["before"]["rounds"]))

    def test_a_lead_that_names_a_projects_cost_without_the_word_gains_a_sentence(self):
        r = ruled("curt_try2")      # "... and began building its USD 600 million Cormorant plant in Daly City the same month."
        self.assertIn(" A project's cost, not money raised: Arevon Energy's construction start (USD 600 million, March 2026). ", r["after"]["fact"]["text"])
        self.assertEqual(MN.class_of(r["after"]["rounds"][-1]), "project cost")      # and its row stands under the money raised

    def test_a_lead_that_says_the_word_gains_none(self):
        for name in ("lng_try2", "lng_try4", "lng_try5", "geo_try3", "geo_try5", "rng_try3"):      # "repaid existing borrowings", "are refinancings, not new money", ...
            self.assertNotIn("not new money: ", ruled(name)["after"]["fact"]["text"].replace("and are refinancings, not new money", ""), name)
            self.assertNotIn("In part a refinancing: ", ruled(name)["after"]["fact"]["text"], name)

    def test_a_refinancing_named_without_the_word(self):
        cap = section("Testco B raised a Series A of USD 8 million. Testco A issued USD 300 million of notes in June 2026.",
                      row("senior notes; refinancing: the proceeds repaid its term loan", "USD 300 million", company="Testco A", sources=("S7",)), row("Series A", "USD 8 million", company="Testco B"))
        out, done = MN.by_rule(cap, today=TODAY)
        self.assertTrue(out["fact"]["text"].endswith(" A refinancing, not new money: Testco A's senior notes (USD 300 million, June 2026)."))
        self.assertIn("S7", out["fact"]["sources"])
        again, done2 = MN.by_rule(out, today=TODAY)
        self.assertEqual(done2, [])


class WhereNoRoundWasFound(unittest.TestCase):
    """Rule 4: with rows and no venture or growth round of the twelve months, the lead says so and where the tool looked."""

    SOURCES = [{"url": "https://www.testco.com/news/a"}, {"url": "https://www.sec.gov/Archives/edgar/data/1/a.htm"}, {"url": "https://www.sec.gov/Archives/edgar/data/1/b.htm"},
               {"url": "https://www.energy.gov/x"}, {"url": ""}]
    PLAYERS = [{"name": "Testco Energy, Inc.", "status": "Private"}, {"name": "Listed Testco", "status": "Public"}, {"name": "Absent Testco", "status": "Private"}]

    def test_where_it_looked_is_said_of_the_reports_own_sources(self):
        looked = MN.where_looked(self.SOURCES, self.PLAYERS)
        self.assertEqual(looked, "The 4 sources cited here include the own pages of Testco Energy, Inc. and 2 SEC filings; no venture database is among them.")
        self.assertEqual(MN.where_looked(self.SOURCES + [{"url": "https://www.crunchbase.com/organization/testco"}], self.PLAYERS),
                         "The 5 sources cited here include the own pages of Testco Energy, Inc. and 2 SEC filings; crunchbase.com is a venture database.")
        self.assertEqual(MN.where_looked([{"url": "https://www.energy.gov/x"}], []), "The 1 source cited here is the place looked; it is no venture database.")
        self.assertEqual(MN.where_looked(self.SOURCES[3:] + self.SOURCES[1:2], []), "The 2 sources cited here include 1 SEC filing; no venture database is among them.")
        self.assertEqual(MN.where_looked([], self.PLAYERS), "")
        self.assertNotRegex(looked, r"\bpages? (?:read|found|cited)\b")      # chain 930, C56: the report's sources, never the tool's own reading

    def test_no_round_of_the_twelve_months_is_said_with_where_it_looked(self):
        looked = MN.where_looked(self.SOURCES, self.PLAYERS)
        cap = section("Testco closed a term loan of USD 10 million in June 2026.", row("term loan"), row("Series A", date="2024-03", company="Old Testco"))
        out, done = MN.by_rule(cap, self.PLAYERS, looked, today=TODAY)
        self.assertTrue(out["fact"]["text"].endswith(" No venture or growth round of the twelve months was found. " + looked))
        self.assertEqual([d["what"] for d in done], ["none found written"])

    def test_a_lead_that_says_none_was_found_gains_only_where_it_looked(self):
        r = ruled("curt_try3")      # "No equity round from December 2025 on was found for a private company whose own release ties ..."
        self.assertEqual([d["what"] for d in r["done"]], ["where it looked written"])
        self.assertTrue(r["after"]["fact"]["text"].endswith("in California or the West. The 25 sources cited here include 3 SEC filings; no venture database is among them."))
        r = ruled("curt_try5")      # "... and the newsrooms of Rondo Energy and WeaveGrid announce none."
        self.assertEqual(r["done"], [])
        r = ruled("ev_try5")        # "... was found for 15 December 2025 to 15 December 2026 on the companies' own news pages (IONNA, ...)"
        self.assertEqual([d["what"] for d in r["done"]], ["lead sentence written"])

    def test_a_round_among_the_rows_or_told_in_the_lead_and_nothing_is_written(self):
        for name in ("tc_try2", "queue_try3", "geo_try5"):
            self.assertNotIn("No venture or growth round", ruled(name)["after"]["fact"]["text"], name)
        r = ruled("uranium_try3")      # "the one venture round found, FluxPoint Energy's seed round of November 2026" is in the lead and not in the rows
        self.assertNotIn("No venture or growth round", r["after"]["fact"]["text"])
        # an older round told in the lead is not a round of the twelve months (curtailment try 4: WeaveGrid's of December 2024)
        self.assertIn("No venture or growth round of the twelve months was found.", ruled("curt_try4")["after"]["fact"]["text"])

    def test_a_series_of_preferred_units_is_not_a_round_told(self):
        self.assertFalse(MN._round_told("About USD 100 million redeemed the Series A Preferred Units held by Mendocino Capital.", TODAY))
        self.assertTrue(MN._round_told("ThinkLabs AI closed a USD 28 million Series A in March 2026.", TODAY))
        self.assertFalse(MN._round_told("Paces closed a USD 11 million Series A in July 2024.", TODAY))
        self.assertFalse(MN._round_told("No venture round of 2026 was found.", TODAY))

    def test_a_section_with_no_row_is_left_as_the_writer_wrote_it(self):
        cap = section("A grant of 12 million.")      # the lead tests/test_session169.py holds to the writer's words
        out, done = MN.by_rule(cap, self.PLAYERS, MN.where_looked(self.SOURCES, self.PLAYERS), today=TODAY)
        self.assertEqual(out, cap)
        self.assertEqual(done, [])

    def test_the_counts_on_the_stored_reports(self):
        rows, _ = ON.measure()
        tot = {w: sum(ON.count(r, w) for r in rows) for w in ("labelled", "rows ordered", "lead reordered", "lead sentence written", "none found written", "where it looked written")}
        self.assertEqual(tot, {"labelled": 8, "rows ordered": 13, "lead reordered": 7, "lead sentence written": 10, "none found written": 17, "where it looked written": 2})
        self.assertEqual([r["name"] for r in rows if not r["done"]], ["curt_try5", "tc_try2", "tc_try3", "tc_try5"])
        # uranium try 3, the one report both readers passed: its rows as they stood, its lead's two sentences in the other order
        u = ruled("uranium_try3")
        self.assertEqual([d["what"] for d in u["done"]], ["lead reordered"])
        self.assertEqual([x["company"] for x in u["after"]["rounds"]], [x["company"] for x in u["before"]["rounds"]])


class AgainstTheReaders(unittest.TestCase):
    """The rule on chain 945's 95 coded faults of the money section, and on what the readers called strong."""

    def test_the_faults_are_chain_945s_count(self):
        _, faults = ON.measure()
        self.assertEqual(len(faults), 95)
        self.assertEqual(sum(1 for f in faults if f["held_down"]), 46)
        self.assertEqual(len({f["verdict"] for f in faults}), 57)                       # the diagnosis: named in 57 verdicts
        self.assertEqual(len({f["verdict"] for f in faults if f["held_down"]}), 29)     # and held the score down in 29

    def test_the_families_and_what_the_rule_does_for_each(self):
        _, faults = ON.measure()
        got = {fam: [sum(1 for f in faults if f["family"] == fam and f["answer"] == a) for a in ("answered", "said", "not seen", "not the rule's")]
               for fam in ("not new money", "no round", "missing", "other")}
        self.assertEqual(got, {"not new money": [25, 0, 4, 0], "no round": [0, 31, 0, 9], "missing": [0, 0, 0, 23], "other": [0, 0, 0, 3]})

    def test_the_rows_whose_own_words_do_not_say_are_named_not_guessed(self):
        _, faults = ON.measure()
        self.assertEqual(sorted((f["report"], f["about"].split()[0]) for f in faults if f["answer"] == "not seen"),
                         [("geo_try2", "Ormat's"), ("lng_try1", "NextDecade"), ("lng_try1", "NextDecade"), ("rng_try4", "Montauk's")])
        # RNG try 4: the row says only that the prior agreement ceased, so on the stored report the facility still leads
        r = ruled("rng_try4")
        montauk = next(x for x in r["before"]["rounds"] if x["company"] == "Montauk Renewables")
        self.assertEqual(MN.class_of(montauk), "debt")
        self.assertNotIn("refinanc", montauk["kind"].lower())

    def test_no_row_and_no_sentence_a_reader_praised_is_gone(self):
        praise = ON.praise()
        self.assertEqual(len(praise), 26)
        self.assertEqual(len({v for v, _ in praise}), 23)
        rows, _ = ON.measure()
        names = {v.split("_verdict_")[0] for v, _ in praise}
        self.assertTrue(names <= {r["name"] for r in rows})
        self.assertEqual(sum(len(r["lost_rows"]) + len(r["lost_sentences"]) for r in rows if r["name"] in names), 0)

    def test_the_measurement_file_is_the_scripts_own(self):
        with open(os.path.join(ROOT, "docs", "state", "c950", "money_on_stored.md"), encoding="utf-8") as f:
            text = f.read()
        rows, faults = ON.measure()
        self.assertIn(ON.table(rows, faults), text)


class InTheAssembly(unittest.TestCase):
    """The rule runs inside run.market_report, after the empty lines are out and before the references are read."""

    def test_the_assembly_calls_the_rule_before_the_references(self):
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            text = f.read()
        body = text[text.index("def market_report("):text.index("_GONE = re.compile")]
        self.assertIn('report["capital"], _ = mn.by_rule(report["capital"], players, mn.where_looked(', body)
        self.assertLess(body.index("el.take_out("), body.index("mn.by_rule("))
        self.assertLess(body.index("mn.by_rule("), body.index("cited_ = cited_ids(report)"))
        self.assertLess(body.index("mn.by_rule("), body.index("no_search_talk(report, log)"))

    def test_the_rules_own_sentences_pass_the_assemblys_word_checks(self):
        run = _load("thesis_run_28001", "warehouse", "thesis", "run.py")
        log = []
        for line in ["No venture or growth round of the twelve months was found.", "No money of the twelve months was found: every sum below is older.",
                     "The 4 sources cited here include the own pages of Testco Energy, Inc. and 2 SEC filings; no venture database is among them.",
                     "A refinancing, not new money: Testco A's senior notes (USD 300 million, June 2026)."]:
            self.assertEqual(run.no_search_talk(line, log.append), line)
            self.assertEqual(run.no_rows_talk({"text": line, "sources": ["S1"]}, log.append)["text"], line)
        self.assertEqual(log, [])

    def test_a_built_report_keeps_its_round_and_its_lead(self):
        t14500 = _load("test_session14500_for_28001", "tests", "test_session14500_thesis.py")
        report = t14500.Report("test_companies_status_and_round").build()
        self.assertEqual(report["capital"]["fact"]["text"], "A grant of 12 million.")      # it names no row, and a Series B of the year stands under it
        self.assertEqual([x["kind"] for x in report["capital"]["rounds"]], ["Series B"])
        self.assertEqual(set(report["capital"]), {"fact", "rounds"})      # the section gains no key


if __name__ == "__main__":
    unittest.main()
