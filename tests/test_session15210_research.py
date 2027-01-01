"""Chain 825 (session 15210): research by typed question (warehouse/analysis/research, docs/methods/research_typed_questions.md).

What is pinned without the warehouse's tables: the pick of a module by a question's words, the refusal of a question
naming a held grid or one no module knows, the license guard on a mixed table, the stored answers on the internal page
(their numbers reprinted by their Python files, each with its tables' publishers and read days), and the page's place:
internal only, the frozen components imported and not changed."""
import datetime as dt
import json
import os
import re
import sys
import unittest

# Session 49400 (chain 1015): the nuclear card's span is the clock's year (q_nuclear_outages.YEARS), so its question is
# asked of that year. The test named 2026 and failed on a clean copy of main from 00:00 UTC on 1 January 2027, in every
# gate and in the data machine's push guard.
THIS_YEAR = dt.datetime.now(dt.timezone.utc).year

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import research_common as common  # noqa: E402
import engine  # noqa: E402

ANSWERS = os.path.join(ROOT, "site", "data", "research", "answers.json")
PAGE = os.path.join(ROOT, "site", "app", "internal", "research")


class ThePick(unittest.TestCase):
    def test_each_of_the_five_questions_goes_to_its_module_in_three_wordings(self):
        want = {
            "premium_batteries_texas": ["How far has the evening price premium in Texas fallen as batteries were added, year by year?",
                                        "Year by year, what happened to ERCOT's evening peak spread as battery storage grew?",
                                        "Did the Texas evening premium shrink while batteries were built?"],
            "battery_half_revenue_texas": ["In which hours of the year does a 2 hour battery in Texas earn half of its revenue?",
                                           "How many hours give a two-hour ERCOT battery half its yearly revenue?"],
            "curtailment_rise_grids": ["Where did curtailment of wind and solar rise fastest in the last two years, among the grids held?",
                                       "Where has curtailment increased fastest since two years ago?"],
            "large_loads_texas_peak_share": ["How much of the large load ERCOT has approved to energize was drawing power at its joint peak?"],
            "flat_load_spread_grids": ["For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?",
                                       "What does a flat 24/7 load cost on the cheapest grid against the most expensive one this year?"],
        }
        for name, qs in want.items():
            for q in qs:
                mod, _ = engine.pick(q)
                self.assertIsNotNone(mod, q)
                self.assertEqual(mod.NAME, name, q)

    def test_a_held_grid_is_refused_by_name(self):
        card = engine.answer("How long did large loads in New York wait to connect, against the time the rules state?", None, None, log=lambda *_: None)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("NYISO", card["refusal"])
        self.assertEqual(card["chart"]["kind"], "none")

    def test_the_laptops_questions_get_a_refusal_not_a_near_card(self):
        # chain 825 (rows FV7 and FV8): another place, another measure, a held grid's short name, PJM's place
        for q, kind in (("How long do data centers wait to connect in Virginia?", "place"),
                        ("How much does a data center pay for power in Texas?", "measure"),
                        ("Does storage in Texas raise or lower emissions at peak?", "measure"),
                        ("Is peak load in ERCOT rising because of storage?", "measure"),
                        ("What did a 4-hour battery in ERCOT earn last year?", "measure"),
                        ("Where did curtailment rise fastest in Hawaii?", "place"),
                        ("How long do data centers wait to connect in NY?", "held"),
                        ("What is the average price of power in Boston, by market?", "held"),
                        ("How long do data centers wait to connect in Chicago?", "none"),
                        ("What is the average price in the PJM market?", "none")):
            mod, why = engine.pick(q)
            self.assertIsNone(mod, q)
            self.assertEqual(why[0], kind, q)
        self.assertIsNone(engine.pick("Is there any gas left?")[0])      # "any" holds "ny" but is not the word

    def test_the_part_d_questions_go_to_their_modules(self):
        for q, name in (("Is there more or less natural gas in storage than usual for this week?", "gas_storage_week"),
                        ("In which state did oil output grow the most over twelve months?", "crude_states_growth"),
                        (f"How much nuclear capacity was offline on average in {THIS_YEAR}?", "nuclear_outage_year"),
                        ("How has the CARB auction price changed in a year?", "carb_allowance_price"),
                        ("How much is being spent building data centers in the US?", "datacenter_construction_growth")):
            mod, _ = engine.pick(q)
            self.assertIsNotNone(mod, q)
            self.assertEqual(mod.NAME, name, q)

    def test_a_question_no_module_knows_is_refused_with_what_is_held(self):
        card = engine.answer("What will hydrogen cost in Europe in 2030?", None, None, log=lambda *_: None)
        self.assertEqual(card["id"], "research_refusal")
        self.assertRegex(card["refusal"], r"(?i)not held")


class TheLicenseGuard(unittest.TestCase):
    def test_a_mixed_table_is_read_only_for_publishers_that_are_not_held(self):
        held = common.held_publishers("iso_hub_prices_history")
        if not held:
            self.skipTest("the table is not marked license needed on this machine")
        ok, _ = common.may_read("iso_hub_prices_history", ["CAISO", "SPP"])
        self.assertTrue(ok)
        ok, why = common.may_read("iso_hub_prices_history", [sorted(held)[0]])
        self.assertFalse(ok, why)
        ok, _ = common.may_read("iso_hub_prices_history", [])
        self.assertFalse(ok)


class TheStoredAnswers(unittest.TestCase):
    def setUp(self):
        self.d = json.load(open(ANSWERS, encoding="utf-8"))

    def test_each_card_says_what_it_answers_and_names_only_the_publishers_read(self):
        # chain 825 (rows FV7, FV9 and FV11)
        cards = {c["id"]: c for c in self.d["cards"] if not c.get("refusal")}
        for c in cards.values():
            self.assertTrue(c.get("answers"), c["id"])
        flat = {t["table"]: t for t in cards["flat_load_spread_grids"]["table_lines"]}
        self.assertEqual(flat["iso_hub_prices_history"]["publisher"], "CAISO; SPP")
        self.assertIn("not read here", flat["iso_hub_prices_history"]["license"])
        self.assertNotIn("ERCOT", {t["table"]: t for t in cards["curtailment_rise_grids"]["table_lines"]}["iso_curtailment_monthly"]["publisher"])
        for k in ("premium_batteries_texas", "battery_half_revenue_texas"):
            self.assertNotIn("hub average,", cards[k]["why"], k)
            self.assertIn("bus average", cards[k]["why"] + cards[k]["footnote"], k)

    def test_ten_answers_and_two_refusals(self):
        cards = self.d["cards"]
        self.assertEqual(len([c for c in cards if not c.get("refusal")]), 10)
        self.assertEqual(len([c for c in cards if c.get("refusal")]), 2)

    def test_the_five_of_part_d_read_no_table_the_first_five_read(self):
        answers = [c for c in self.d["cards"] if not c.get("refusal")]
        first = {t for c in answers[:5] for t in c["tables"]}
        later = [t for c in answers[5:] for t in c["tables"]]
        self.assertFalse(first & set(later), first & set(later))
        self.assertEqual(len(later), len(set(later)))      # nor one another's

    def test_each_answer_was_reprinted_by_its_python_file_and_names_its_tables(self):
        for c in self.d["cards"]:
            if c.get("refusal"):
                continue
            self.assertTrue(c["reproduced"]["python_all_matched"], c["id"])
            self.assertTrue(all(x["matched"] for x in c["reproduced"]["python"]), c["id"])
            self.assertIn("not run here", c["reproduced"]["stata"])
            self.assertTrue(c["table_lines"], c["id"])
            for t in c["table_lines"]:
                self.assertTrue(t["publisher"] and t["license"], (c["id"], t))
                self.assertRegex(t["read"], r"^\d{4}-\d{2}-\d{2}", (c["id"], t))
            self.assertTrue(c["csv_text"].startswith("# "), c["id"])
            self.assertIn("import pandas", c["python_file"], c["id"])
            self.assertIn("import delimited", c["do_file"], c["id"])
            self.assertNotIn("///", c["do_file"], c["id"])      # the owner's rule: no line continuation

    def test_no_held_grid_figure_is_shown(self):
        for c in self.d["cards"]:
            if c.get("refusal"):
                continue
            data = json.dumps({k: c.get(k) for k in ("chart", "callouts", "rows")})
            self.assertNotRegex(data, r"\b(?:NYISO|ISO-NE|MISO)\b", c["id"])
            # in the words, a held grid is named only in a sentence that says it is held
            for sent in re.split(r"(?<=[.;])\s+", f"{c['subtitle']} {c['why']}"):
                if re.search(r"\b(?:NYISO|ISO-NE|MISO)\b", sent):
                    self.assertIn("held under a license", sent, (c["id"], sent))

    def test_no_dash_of_the_forbidden_kind(self):
        self.assertNotIn(chr(0x2014), open(ANSWERS, encoding="utf-8").read())


class ThePage(unittest.TestCase):
    def test_the_page_is_internal_and_imports_the_frozen_card_unchanged(self):
        page = open(os.path.join(PAGE, "page.tsx"), encoding="utf-8").read()
        self.assertIn("internalOk", page)
        self.assertIn("notFound()", page)
        self.assertIn("robots: { index: false, follow: false }", page)
        answer = open(os.path.join(PAGE, "ResearchAnswer.tsx"), encoding="utf-8").read()
        self.assertIn('import { FindingCard } from "@/components/analysis/FindingCard"', answer)

    def test_the_ask_route_is_guarded(self):
        t = open(os.path.join(PAGE, "ask", "route.ts"), encoding="utf-8").read()
        self.assertIn("sameOrigin(req)", t)
        self.assertIn("internalOk(", t)
        self.assertRegex(t, r"raw\.length > \d+")
        self.assertIn('"research_question"', t)

    def test_the_worker_knows_the_finding(self):
        w = open(os.path.join(ROOT, "warehouse", "analysis", "findings", "worker.py"), encoding="utf-8").read()
        self.assertIn('RESEARCH_QUESTION = "research_question"', w)
        self.assertTrue(re.search(r"if row\[\"finding\"\] == RESEARCH_QUESTION:", w))


if __name__ == "__main__":
    unittest.main()
