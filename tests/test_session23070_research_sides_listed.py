"""Chain 910 (session 23070): the eighth thirty's ja03, "How many MW of solar and how many MW of storage are active in CAISO's
interconnection queue?", was refused as naming more than one fuel. A question that asks again for a second side, its words repeated after
"and", is now split into two questions, one a side (engine._sides_listed), and given one card. Pinned on the split alone and on a MADE-UP
queue table (a pattern, not data). No model is called.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_queue_mw  # noqa: E402

READ = "2020-02-02T02:02:02Z"


class TheSplit(unittest.TestCase):
    def test_a_side_asked_again_in_the_same_words(self):
        self.assertEqual(engine.sides("How many MW of solar and how many MW of storage are active in CAISO's interconnection queue?", q_queue_mw),
                         ["How many MW of solar are active in CAISO's interconnection queue?",
                          "How many MW of storage are active in CAISO's interconnection queue?"])
        self.assertEqual(engine.sides("How many solar projects and how many wind projects are active in ERCOT's interconnection queue?", q_queue_mw),
                         ["How many solar projects are active in ERCOT's interconnection queue?",
                          "How many wind projects are active in ERCOT's interconnection queue?"])

    def test_not_split(self):
        for q in ("How many MW of solar and storage are active in CAISO's interconnection queue?",      # may be hybrids
                  "How many MW of solar and how many projects of storage are active in CAISO's interconnection queue?",      # not the same words
                  "How many solar projects and how many wind are active in ERCOT's interconnection queue?",      # "projects" not after the second
                  "How many MW of solar and how many MW of storage and wind are active in CAISO's interconnection queue?"):      # three sides
            self.assertIsNone(engine.sides(q, q_queue_mw), q)


class TheCard(unittest.TestCase):
    def test_each_side_as_asked_alone(self):
        rows = [("caiso:Q1", "Solar", 1000, "active"), ("caiso:Q2", "Solar", 500, "active"), ("caiso:Q3", "Battery Storage", 700, "active"),
                ("caiso:Q4", "Wind Turbine", 300, "active")]
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            with open(os.path.join(d, "caiso_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
                f.write("# MADE UP for a test (chain 910, session 23070): CAISO queue\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
                f.write("entity_id,entity_type,name,capacity_mw,status,retrieved_at,vintage,queue_id,fuel_technology,queue_date\n")
                for e, fuel, mw, st in rows:
                    f.write(f"{e},project,{e},{mw},{st},{READ},2020-02-01,{e[7:]},{fuel},2019-01-01\n")
            card = engine.answer("How many MW of solar and how many MW of storage are active in CAISO's interconnection queue?", in_dir=d,
                                 out_dir=out, checks=True, log=lambda *a: None)
        self.assertEqual(card["id"], "queue_mw", card.get("refusal"))
        self.assertIn("2 solar projects, 1.5 GW in all, were active in CAISO's interconnection queue", card["subtitle"])
        self.assertIn("1 battery project, 0.7 GW in all, was active in CAISO's interconnection queue", card["subtitle"])

    def test_the_refusal_says_how_to_ask(self):
        with self.assertRaises(q_queue_mw.NoData) as e:
            q_queue_mw.read_question("How many MW of solar and storage are active in CAISO's interconnection queue?")
        self.assertIn("how many MW of solar and how many MW of storage", str(e.exception))


if __name__ == "__main__":
    unittest.main()
