"""Session 23076 (chain 910): "how many months did they spend in the queue" spends time, not money.

The ninth thirty's ka01, "For battery projects that came online in ERCOT in 2024, how many months did they spend in the queue, at the
median?", met no answer: the engine read "spend" as money, a measure the wait answer (q_interconnection_time) does not give. "Spend",
"spent" or "spending" followed within three words by a queue or a unit of time is now time (engine.SPEND_TIME); "how much did they spend"
with no time named is still money. The wait answer's refusal for fewer than five projects now says how many it found and which years of
operation hold five or more.

A small made-up table in a temporary folder; no table of the warehouse, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

KA01 = "For battery projects that came online in ERCOT in 2024, how many months did they spend in the queue, at the median?"
# made up: ERCOT batteries, 2 that reached operation in 2018 and 6 in 2020 (months 10 to 60); ERCOT solar, 5 in 2020
PROJECTS = ([("ERCOT", "Battery", 2018, m) for m in (7, 9)] + [("ERCOT", "Battery", 2020, m) for m in (10, 20, 30, 40, 50, 60)]
            + [("ERCOT", "Solar", 2020, m) for m in (11, 12, 13, 14, 15)])


def table(folder):
    with open(os.path.join(folder, "interconnection_durations.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23076): interconnection durations\n# Retrieved: 20261215T000000Z (UTC) by a test\n")
        f.write("entity_id,name,grid,fuel,capacity_mw,request_date,operation_date,operation_year,months_to_operation,retrieved_at\n")
        for i, (grid, fuel, year, months) in enumerate(PROJECTS):
            f.write(f"made_up:{i},Made up project {i},{grid},{fuel},100,2012-01-01,{year}-06-01,{year},{months},2026-12-15T00:00:00Z\n")


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)
    return getattr(got[0], "NAME", None), got[1]


class SpendAsTime(unittest.TestCase):
    def test_the_words(self):
        for w in (" how many months did they spend in the queue ", " how much time did they spend waiting ", " spent 40 months in the queue ",
                  " spending three years in an interconnection queue "):
            self.assertIsNotNone(engine.SPEND_TIME.search(w), w)
        for w in (" how much did developers spend on interconnection ", " spend on data center construction ", " what did they spend "):
            self.assertIsNone(engine.SPEND_TIME.search(w), w)

    def test_the_pick(self):
        self.assertEqual(pick(KA01)[0], "interconnection_time")
        self.assertEqual(pick("How much time did wind projects in the Southwest Power Pool spend in the queue, at the median?")[0],
                         "interconnection_time")
        # money is still money: not the wait answer
        name, why = pick("How much did developers spend on interconnection in ERCOT?")
        self.assertNotEqual(name, "interconnection_time", why)


class TheRefusalSaysWhatIsHeld(unittest.TestCase):
    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_fewer_than_five_names_the_count_and_the_years_with_five(self):
        card = self.ask(KA01.replace("2024", "2018"))
        self.assertIn("fewer than five battery projects in ERCOT reached operation in 2018 (2 in the file); the years of operation with five or more: "
                      "2020 (6)", card["refusal"])
        self.assertNotIn(chr(0x2014), card["refusal"])

    def test_a_year_with_five_is_answered(self):
        card = self.ask(KA01.replace("2024", "2020"))
        self.assertEqual(card["id"], "interconnection_time")
        self.assertEqual(card["numbers"]["median_months"], 35.0)
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])


if __name__ == "__main__":
    unittest.main()
