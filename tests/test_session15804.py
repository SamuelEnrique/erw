"""Chain 840, sessions 15803 and 15804 (part B): Research's general path and its sixty test questions.

No model call and no network. The planner's half is not run here; one recorded planner answer (tests/fixtures/
c840_planner_wti.json, the sixty's d12) is built into a card from the warehouse's own copy when that table is on the
machine, and skipped otherwise.
"""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RES = os.path.join(ROOT, "warehouse", "analysis", "research")
sys.path.insert(0, RES)
SITE = os.path.join(ROOT, "site")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class Words(unittest.TestCase):
    def test_off_topic_needs_no_model(self):
        import general
        for q in ("What is the capital of Texas?", "What is the best restaurant near the Austin convention center?", "Write me a poem"):
            self.assertFalse(general.about_energy(q), q)
            card = general.answer(q, planned={"asked": True, "status": "answered"}, log=lambda *_: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertEqual(card["refusal"], general.OFF_TOPIC)
        for q in ("What was the WTI crude oil spot price on 1 December 2026?", "How many policy actions does the warehouse record?",
                  "How many MW are in SPP's interconnection queue?", "What was ERCOT's peak demand in 2025?"):
            self.assertTrue(general.about_energy(q), q)

    def test_reads_and_compare_halves(self):
        import general
        trace = [{"tool": "list_tables", "input": {}, "out": {}, "is_error": False},
                 {"tool": "query", "input": {"table": "t", "aggregation": "mean", "entity": "e"}, "out": {}, "is_error": False},
                 {"tool": "query", "input": {"table": "t", "aggregation": "mean", "entity": "e"}, "out": {}, "is_error": False},
                 {"tool": "query", "input": {"table": "bad", "aggregation": "mean"}, "out": {}, "is_error": True},
                 {"tool": "compare", "input": {"a": {"table": "t", "aggregation": "max"}, "b": {"table": "u", "aggregation": "max"}}, "out": {}, "is_error": False}]
        self.assertEqual(general.reads_of(trace), [{"table": "t", "aggregation": "mean", "entity": "e"}, {"table": "t", "aggregation": "max"},
                                                   {"table": "u", "aggregation": "max"}])

    def test_files_are_valid(self):
        import general
        py = general.PY % {"reads": repr([(1, "mean", None), (2, "percentile", 90)]), "csv": "erw_2026_research_x.csv"}
        compile(py, "x.py", "exec")
        do = general.stata_file([(1, "mean", None), (2, "latest", None), (3, "percentile", 90)], 7, "erw_2026_research_x.csv")
        self.assertNotIn("///", do)
        self.assertIn("varnames(8) rowrange(9)", do)
        self.assertIn("collapse (p90) value, by(grp)", do)

    def test_a_held_read_keeps_no_row(self):
        import general

        class T:
            class hold:
                miso_own = staticmethod(lambda x: False)

            @staticmethod
            def query(**a):
                return {"held": True, "grid": "NYISO"}

            @staticmethod
            def _table(name):
                raise AssertionError("a held read must not reach the table's rows")
        with self.assertRaises(general.Held):
            general.rows_of(T, {"table": "iso_trader_daily", "aggregation": "mean", "entity": "nyiso:N.Y.C."})


class Pick(unittest.TestCase):
    def test_written_answers_keep_their_own_questions(self):
        import engine
        d = json.loads(read(os.path.join(SITE, "data", "research", "answers.json")))
        for c in d["cards"]:
            if c["id"] != "research_refusal":
                m, why = engine.pick(c["question"])
                self.assertIsNotNone(m, c["question"])
                self.assertEqual(m.NAME, c["id"])

    def test_a_named_period_or_another_figure_goes_to_the_planner(self):
        import engine
        for q in ("What did a 2-hour battery earn per MW in ERCOT in 2025?", "How much nuclear capacity was on outage in the United States on 1 October 2026?",
                  "What was the price of a California carbon allowance at the November 2025 auction?"):
            m, why = engine.pick(q)
            self.assertIsNone(m, q)
            self.assertEqual(why[0], "period", q)
        m, why = engine.pick("What did a 2-hour battery earn in ERCOT over the year?")
        self.assertIsNone(m)
        self.assertEqual(why[0], "measure")
        self.assertIsNotNone(engine.pick("What was the settlement price of California's latest carbon allowance auction?")[0])

    def test_the_day_limit(self):
        import engine
        saved = engine.SPEND
        with tempfile.TemporaryDirectory() as d:
            engine.SPEND = os.path.join(d, "spend.csv")
            try:
                os.environ["RESEARCH_GENERAL_DAILY_USD"] = "1.00"
                self.assertEqual(engine.general_left("2026-12-10"), 1.0)
                engine.spend_line({"general": {"cost_usd": 0.25, "question_id": "q", "kind": "answered"}})
                today = read(engine.SPEND)[:10]
                self.assertEqual(engine.general_left(today), 0.75)
            finally:
                engine.SPEND = saved
                os.environ.pop("RESEARCH_GENERAL_DAILY_USD", None)


class Sixty(unittest.TestCase):
    def test_the_questions(self):
        qs = json.loads(read(os.path.join(RES, "sixty_c840.json")))["questions"]
        self.assertEqual(len(qs), 60)
        for p in ("developer", "investor", "commission staff", "student"):
            self.assertEqual(sum(1 for q in qs if q["persona"] == p), 15, p)
        self.assertEqual(sum(1 for q in qs if q["expect"] == "refuse"), 10)
        self.assertEqual(len({q["id"] for q in qs}), 60)

    def test_the_outcomes(self):
        d = json.loads(read(os.path.join(SITE, "data", "research", "sixty_c840.json")))
        s = d["summary"]
        self.assertEqual(s["unanswerable_refused"], s["unanswerable"])
        self.assertEqual(s["answered_wrong_number"], 0)
        checks = json.loads(read(os.path.join(RES, "sixty_c840_checks.json")))["checks"]
        for r in d["rows"]:
            if r["outcome"] == "answered":
                self.assertIn(r["id"], checks, r["id"])
            if r["expect"] == "refuse":
                self.assertNotEqual(r["outcome"], "answered", r["id"])
        self.assertNotIn(chr(0x2014), read(os.path.join(SITE, "data", "research", "sixty_c840.json")))

    def test_the_page_is_internal(self):
        page = read(os.path.join(SITE, "app", "internal", "research", "page.tsx"))
        self.assertIn("notFound()", page)
        self.assertIn("<Sixty doc={sixty} />", page)
        self.assertIn('stored ? "Asked as: " : "You asked: "', read(os.path.join(SITE, "app", "internal", "research", "ResearchAnswer.tsx")))


class Recorded(unittest.TestCase):
    def test_a_recorded_answer_is_reproduced(self):
        import general
        out = os.environ.get("ERW_DATA_DIR") or os.path.join(ROOT, "warehouse", "output")
        if not os.path.exists(os.path.join(out, "eia_fuel_spot_prices.csv")):
            self.skipTest("eia_fuel_spot_prices is not on this machine")
        p = json.loads(read(os.path.join(ROOT, "tests", "fixtures", "c840_planner_wti.json")))
        with tempfile.TemporaryDirectory() as d:
            card = general.answer(p["question"], out, d, planned=p, log=lambda *_: None)
            self.assertNotEqual(card["id"], "research_refusal", card.get("refusal"))
            self.assertEqual(card["headline"]["as_written"], "86.72")
            self.assertTrue(card["reproduced"]["python_all_matched"])
            self.assertIn("Table eia_fuel_spot_prices: publisher", "\n".join(card["csv_header"]))
            self.assertTrue(os.path.exists(os.path.join(d, card["csv_name"])))


if __name__ == "__main__":
    unittest.main()
