"""Session 23050 (chain 910): a side-by-side question that asks for the difference is given it in the first sentence.

Until this session the first sentence of a side-by-side card gave each side's figure and only the paragraph their difference. Asked "how
much cheaper was A than B" or "by how much did it change from 2024 to 2025" (the fifth thirty's ga01, the sixth's hb02), the reader of
the first sentence had to subtract. The difference added is sides_apart, the figure the card's own Python file prints; a question that
only sets one side against another keeps the sentence it had.

A small made-up curtailment table in a temporary folder; no table of the warehouse, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLUMNS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
# made-up MWh a month, the same every month of 2024: (solar, wind). CAISO 1,320 MWh over the year, SPP 2,412 MWh; 1,092 apart
MADE_UP = {"caiso:ISO": (100.0, 10.0), "spp:SPP": (1.0, 200.0)}
PLAIN = "How many MWh of wind and solar did CAISO curtail in 2024, against SPP?"
MORE = "How much more wind and solar did SPP curtail than CAISO in 2024?"


def write_table(folder):
    with open(os.path.join(folder, "iso_curtailment_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in ("Energy Research Warehouse (ERW): Wind and solar curtailment by ISO, monthly, MWh (a made-up copy for a test)",
                     "Shape: series (docs/datastandard.md v0). freq P1M: ts_utc is the first of the month, 00:00:00Z.",
                     "Retrieved: 20261213T152541Z (UTC) by a test", "Source: erw:iso_curtailment_monthly (made up)"):
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        for entity, (solar, wind) in MADE_UP.items():
            for month in range(1, 13):
                for fuel, value in (("solar", solar), ("wind", wind)):
                    r = dict.fromkeys(COLUMNS, "")
                    r.update({"entity": entity, "variable": f"curtailed_{fuel}_mwh", "ts_utc": f"2024-{month:02d}-01T00:00:00Z", "value": str(value),
                              "unit": "MWh", "freq": "P1M", "source": "made-up", "retrieved_at": "2026-09-29T01:09:38Z"})
                    f.write(",".join(r[c] for c in COLUMNS) + "\n")


class TheWords(unittest.TestCase):
    def test_words_that_ask_for_the_difference(self):
        for q in ("How much cheaper was day-ahead power at ERCOT's West hub than at its North hub in 2025?",
                  "How many more MWh did SPP curtail than CAISO in 2025?", "By how much do they differ?",
                  "How far apart were the two hubs in 2025?", "What was the difference in price?", "the gap between the two grids"):
            self.assertIsNotNone(engine.DIFFERENCE.search(q.lower()), q)

    def test_words_that_only_set_one_side_against_another(self):
        for q in (PLAIN, "How much wind and solar did California curtail in 2024, in MWh, compared with the Southwest Power Pool?",
                  "What was the average day-ahead price at SPP's South hub in 2025, against its North hub?",
                  "How many hours had a price below zero at the West hub, against the North hub?"):
            self.assertIsNone(engine.DIFFERENCE.search(q.lower()), q)
            self.assertIsNone(engine.CHANGE.search(q.lower()), q)


class TheCard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write_table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question, name):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            return engine.answer(question, in_dir=self.tmp.name, out_dir=os.path.join(self.tmp.name, name), checks=True, log=lambda *_: None)

    def test_a_plain_comparison_keeps_its_sentence(self):
        card = self.ask(PLAIN, "plain")
        self.assertEqual(card["sides"], ["CAISO", "SPP"])
        self.assertEqual(card["numbers"]["sides_apart"], 1092.0)
        self.assertNotIn("less the", card["subtitle"])
        self.assertIn("the largest, SPP (2,412 MWh), less the smallest, CAISO (1,320 MWh), is 1,092 MWh", card["why"])      # as before, in the paragraph

    def test_asked_how_much_more_the_first_sentence_gives_the_difference(self):
        card = self.ask(MORE, "more")
        self.assertEqual(card["sides"], ["SPP", "CAISO"])
        self.assertEqual(card["numbers"]["sides_apart"], 1092.0)
        self.assertTrue(card["subtitle"].endswith("the larger less the smaller: 1,092 MWh (SPP the larger)"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])      # sides_apart is printed by the card's Python file
        self.assertNotIn(chr(0x2014), card["subtitle"])

    def test_the_short_sentence_names_the_figure_once(self):
        with mock.patch.object(engine, "SUBTITLE_MAX", 60):
            card = self.ask(MORE, "short")
        self.assertEqual(card["subtitle"], "Solar and wind curtailed in 2024: SPP 2,412 MWh; CAISO 1,320 MWh. The larger less the smaller: 1,092 MWh (SPP the larger)")


if __name__ == "__main__":
    unittest.main()
