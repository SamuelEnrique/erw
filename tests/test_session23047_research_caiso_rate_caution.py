"""Session 23047 (chain 910, find C910-F9): a card that gives a CAISO figure at the average CO2 rate says the caution on that rate.

Found on 14 December 2026: in carbon_intensity_hourly, CAISO's hourly rate changes on 16 December 2025 and which side is right is not
settled. Until the table's maker rules, the four answers that read the rate say so in the paragraph, name the side of that day their own
hours lie on, and point to it in the first sentence when it gives a CO2 figure. No figure changes.

The helper is tested alone; the four answers are tested through their card functions with the meta and numbers their own tests make
(the made-up tables of sessions 23031 and 23041 for the CO2 rate answer), and by reading their source for the one call each must make.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "warehouse", "analysis", "research"))
import ci_caution as cc  # noqa: E402
import engine  # noqa: E402
import q_grid_co2_rate as q  # noqa: E402

RESEARCH = os.path.join(HERE, "..", "warehouse", "analysis", "research")
HEAD = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage"


def write(folder, table, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# made-up table of a test (session 23047): no figure of it is a real one\n")
        f.write(HEAD + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def rate_table(folder, year):
    """Every hour of a year for the three balancing authorities: a made-up rate that differs by grid and by hour of the day."""
    rows = []
    t, end = dt.datetime(year, 1, 1), dt.datetime(year + 1, 1, 1)
    while t < end:
        ts = t.strftime("%Y-%m-%dT%H:%M:%SZ")
        for ba, base in (("ERCO", 400.0), ("CISO", 200.0), ("SWPP", 500.0)):
            rows.append((f"eia930:{ba}", "intensity_demand", ts, base + t.hour, "kgCO2/MWh", "hourly", "", "", "", "erw:carbon_intensity", "", "2026-01-05T00:00:00Z", ""))
        t += dt.timedelta(hours=1)
    write(folder, "carbon_intensity_hourly", rows)


class TheSide(unittest.TestCase):
    def test_hours_before_within_after_and_across_the_days_rebuilt(self):
        self.assertEqual(cc.side("2021-01-01T00:00:00Z", "2023-12-11T23:00:00Z"), "before")
        self.assertEqual(cc.side("2025-01-01T00:00:00Z", "2025-12-15T23:00:00Z"), "within")
        self.assertEqual(cc.side("2025-12-17T00:00:00Z", "2026-11-30T23:00:00Z"), "after")
        self.assertEqual(cc.side("2025-01-01T00:00:00Z", "2025-12-31T23:00:00Z"), "across")
        self.assertEqual(cc.side("2023-01-01T00:00:00Z", "2023-12-31T23:00:00Z"), "across")
        self.assertEqual(cc.side("2025-12-16T00:00:00Z", "2025-12-16T23:00:00Z"), "across")      # the day itself: eight of its hours are before the join
        self.assertEqual(cc.side("2023-12-12T00:00:00Z", "2023-12-12T23:00:00Z"), "across")

    def test_a_month_is_its_first_and_its_last_day(self):
        self.assertEqual(cc.side("2025-01", "2025-11"), "within")
        self.assertEqual(cc.side("2025-12", "2026-11"), "across")
        self.assertEqual(cc.side("2026-01", "2026-11"), "after")

    def test_a_date_object_and_a_timestamp_are_read_by_their_day(self):
        self.assertEqual(cc.side(dt.datetime(2024, 3, 1, 5), dt.datetime(2024, 9, 1)), "within")
        self.assertEqual(cc.side(dt.date(2026, 1, 1), dt.date(2026, 6, 30)), "after")

    def test_no_day_given_is_said_not_guessed(self):
        self.assertEqual(cc.side(None, None), "unknown")
        self.assertEqual(cc.side("the year", "2025-12-31"), "unknown")
        self.assertIn("is not said by this card", cc.caution(None, None))

    def test_the_words_name_the_days_the_cause_and_the_side_and_hold_no_dash(self):
        # session 30078: the cause is known and the rows are rebuilt, so the words say how the rate is made
        for first, last, words in (("2021-01-01", "2021-06-30", "all lie before those days"), ("2025-01-01", "2025-06-30", "all lie in those days"),
                                   ("2026-01-01", "2026-06-30", "all lie after those days"), ("2025-01-01", "2026-06-30", "lie partly in those days")):
            c = cc.caution(first, last)
            self.assertIn("from 12 December 2023 to 15 December 2025 it is ERW's own computation, not a figure EIA printed", c)
            self.assertIn("geothermal and biomass plants and the charging of batteries as natural gas", c)
            self.assertIn(words, c)
            self.assertNotIn("not known", c)
            self.assertTrue(c.endswith(". "), c)
            self.assertNotIn(chr(0x2014), c)

    def test_only_caiso_is_under_it(self):
        self.assertTrue(cc.applies(["ERCOT", "CAISO"]))
        self.assertFalse(cc.applies(["ERCOT", "SPP"]))
        self.assertFalse(cc.applies([]))


class TheCo2RateAnswer(unittest.TestCase):
    """The answer asked through the engine on a made-up table of 2021: a year wholly before the day."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        rate_table(cls.tmp.name, 2021)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            mod, why = engine.pick(question)
            self.assertIs(mod, q, (question, why))
            rows, meta = q.compute(self.tmp.name, question)
            return q.card(rows, meta, q.numbers(rows)), q.numbers(rows)

    def test_caiso_against_ercot_says_it_in_the_first_sentence_and_the_paragraph(self):
        card, n = self.ask("How much CO2 did a MWh carry on CAISO and on ERCOT in 2021?")
        self.assertTrue(card["subtitle"].endswith(cc.SHORT), card["subtitle"])
        self.assertIn("How CAISO's rate is made", card["why"])
        self.assertIn("all lie before those days", card["why"])
        self.assertAlmostEqual(n["caiso_kg_mwh"], 211.5, places=6)      # the figure is the table's own: 200 plus the mean hour of the day

    def test_ercot_alone_and_ercot_against_spp_say_nothing_of_it(self):
        for question in ("How much CO2 did a MWh carry on ERCOT in 2021?", "How much CO2 did a MWh carry on ERCOT and on SPP in 2021?"):
            card, _n = self.ask(question)
            self.assertNotIn(cc.SHORT, card["subtitle"], question)
            self.assertNotIn("How CAISO's rate is made", card["why"], question)

    def test_the_hours_of_the_day_say_it_for_caiso(self):
        card, _n = self.ask("On an average day in CAISO in 2021, how many kilograms of CO2 per MWh separated the cleanest hour of the day from the dirtiest?")
        self.assertIn("BY HOUR OF THE DAY", card["title"])
        self.assertTrue(card["subtitle"].endswith(cc.SHORT), card["subtitle"])
        self.assertEqual(card["why"].count("How CAISO's rate is made"), 1)


class EveryAnswerThatReadsTheRate(unittest.TestCase):
    def test_each_of_the_four_calls_the_caution_and_no_other_answer_reads_the_rate_without_it(self):
        reads, calls = set(), set()
        for name in sorted(os.listdir(RESEARCH)):
            if not (name.startswith("q_") and name.endswith(".py")):
                continue
            with open(os.path.join(RESEARCH, name), encoding="utf-8") as f:
                text = f.read()
            # an answer reads the average rate when it names the variable or takes the table's name from the flat-load answer
            if "intensity_demand" in text or "CI_TABLE" in text:
                reads.add(name)
            if "cc.caution(" in text:
                calls.add(name)
        self.assertEqual(calls, {"q_battery_dollars_tons.py", "q_curtailment_hours_price_co2.py", "q_flat_load_dollars_tons.py", "q_grid_co2_rate.py"})
        # session 23143: the ERCOT hub answer reads ERCOT's rate alone (CAISO's caution is of CAISO's hours), and reads no other grid's
        ercot_only = {"q_ercot_hub_price.py"}
        with open(os.path.join(RESEARCH, "q_ercot_hub_price.py"), encoding="utf-8") as f:
            hub = f.read()
        self.assertGreater(hub.count('_rate_rows_143("ERCOT"'), 0)
        self.assertEqual(hub.count("_rate_rows_143("), hub.count('_rate_rows_143("ERCOT"'))      # every read of the rate is ERCOT's
        # session 23162: the ERCOT hour-of-day answer takes the rate only through the ERCOT hub answer's compute (it names CI_TABLE for its
        # table line and intensity_demand in its reasoning), and reads no rate of its own
        ercot_only |= {"q_ercot_hub_hour.py"}
        with open(os.path.join(RESEARCH, "q_ercot_hub_hour.py"), encoding="utf-8") as f:
            hour = f.read()
        self.assertNotIn("_rate_rows", hour)
        self.assertNotIn("_rates(", hour)
        self.assertIn("hp.compute(", hour)
        self.assertEqual(reads - calls - ercot_only, set(), "an answer reads the average CO2 rate and does not say the caution on CAISO's")


if __name__ == "__main__":
    unittest.main()
