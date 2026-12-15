"""Chain 910 (session 23020): the generator card (capacity_by_technology) reads the generators that began operating in a
year, as the battery card does, and its technologies can be set side by side. Written for the second thirty's d02, which
no answer took: "How many MW of solar began operating in Texas in 2025, against wind?"

The table is MADE UP in a temporary folder (invented generators):
  Texas solar: S1 100 MW began 2025, S2 50 MW began 2025, S3 400 MW began 2019
  Texas wind:  W1 80 MW began 2025, W2 300 MW began 2012
  California solar: C1 70 MW began 2025
so in Texas 150 MW of solar (2 generators) and 80 MW of wind (1) began operating in 2025; 550 MW of solar operate in all.

RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_capacity_by_technology as cap  # noqa: E402
from research_common import NoData  # noqa: E402

ROWS = [("S1", "TX", "Solar Photovoltaic", 100, 2025), ("S2", "TX", "Solar Photovoltaic", 50, 2025), ("S3", "TX", "Solar Photovoltaic", 400, 2019),
        ("W1", "TX", "Onshore Wind Turbine", 80, 2025), ("W2", "TX", "Onshore Wind Turbine", 300, 2012), ("C1", "CA", "Solar Photovoltaic", 70, 2025)]


def table(folder):
    with open(os.path.join(folder, "eia860m_operating_generators.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20261205T000000Z (UTC) by a test\n"
                "entity_id,name,state,technology,nameplate_mw,net_summer_mw,operating_year,vintage,retrieved_at\n")
        for name, state, tech, mw, year in ROWS:
            f.write(f"eia860m:{name},{name},{state},{tech},{mw},{mw},{year},2026-10,2026-12-05T00:00:00Z\n")


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def ask(self, question, checks=True):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=checks, log=lambda *a: None)


class BeganOperatingInAYear(General):
    def test_one_technology(self):
        card = self.ask("How many MW of solar began operating in Texas in 2025?")
        self.assertEqual(card["id"], "capacity_by_technology", card.get("refusal"))
        self.assertEqual((card["numbers"]["generators"], card["numbers"]["nameplate_mw"]), (2, 150))
        self.assertTrue(card["subtitle"].startswith("150 MW of solar generating capacity (nameplate) in Texas began operating in 2025 and was still operating in "
                                                    "October 2026, 2 generators EIA-860M lists"), card["subtitle"])
        self.assertIn("a generator that began operating that year and has retired since is not in this month's list", card["why"])
        self.assertIn("that began operating in 2025", card["answers"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_the_thirty_s_question_side_by_side_in_three_wordings(self):
        for q in ("How many MW of solar began operating in Texas in 2025, against wind?",
                  "How many MW of solar came online in Texas in 2025, versus wind?",
                  "In Texas, how many megawatts of solar generators were commissioned in 2025, compared with wind?"):
            card = self.ask(q)
            self.assertEqual(card["id"], "capacity_by_technology", (q, card.get("refusal")))
            n = card["numbers"]
            self.assertEqual((n["solar_nameplate_mw"], n["wind_nameplate_mw"], n["sides_apart"]), (150, 80, 70), q)
            self.assertTrue(card["reproduced"]["python_all_matched"], q)

    def test_the_latest_month_card_is_as_before(self):
        card = self.ask("How many MW of solar generators were operating in Texas in the latest month EIA-860M lists?")
        self.assertEqual(card["numbers"]["nameplate_mw"], 550)
        self.assertTrue(card["subtitle"].startswith("In October 2026, 550 MW of solar generating capacity (nameplate) was operating in Texas"), card["subtitle"])
        self.assertNotIn("began operating", card["subtitle"] + card["why"])


class WhatIsRefused(General):
    def test_a_past_year_s_fleet_and_two_years_are_refused_by_name(self):
        with tempfile.TemporaryDirectory() as d:
            table(d)
            for q, words in (("How many MW of solar generators were operating in Texas in 2020?", "what was operating in a past year is not held"),
                             ("How many MW of solar began operating in Texas in 2024 and 2025?", "more than one year")):
                with self.assertRaises(NoData) as e:
                    cap.compute(d, question=q)
                self.assertIn(words, str(e.exception), q)

    def test_a_year_with_none_is_said(self):
        with tempfile.TemporaryDirectory() as d:
            table(d)
            with self.assertRaises(NoData) as e:
                cap.compute(d, question="How many MW of wind began operating in California in 2025?")
            self.assertIn("no operating wind generators are listed for California", str(e.exception))
            with self.assertRaises(NoData) as e:
                cap.compute(d, question="How many MW of wind began operating in Texas in 2020?")
            self.assertIn("no operating wind generator that began operating in 2020 is listed for Texas", str(e.exception))

    def test_states_are_not_this_answer_s_sides(self):
        card = self.ask("How many MW of solar began operating in Texas in 2025, against California?", checks=False)
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("more than one state", card["refusal"])


class TheHighestPriceAtAnErcotHub(General):
    """The second thirty's n02, taken by no answer: the ERCOT hub price answer held the period's highest real-time interval in
    its second paragraph and was kept from every question with "highest" in it. MADE UP: June 2025 at the North hub, every
    day-ahead hour USD 20 and every real-time interval USD 25, but for one day-ahead hour at USD 500 (10 June, 17:00 Central)
    and one real-time interval at USD 900 (21 June, 18:15 Central). June is on daylight time: Central is UTC less five hours."""

    @classmethod
    def setUpClass(cls):
        import datetime as dt
        cls.dir = tempfile.TemporaryDirectory()
        start = dt.datetime(2025, 6, 1, 5)      # 1 June 2025, 00:00 Central
        with open(os.path.join(cls.dir.name, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20250705T000000Z (UTC) by a test\nentity,variable,ts_utc,value,retrieved_at\n")
            for h in range(31 * 24):      # a day of July follows, so that June is over in the table
                t = start + dt.timedelta(hours=h)
                v = 500 if t == dt.datetime(2025, 6, 10, 22) else 20
                f.write(f"ercot:HB_NORTH,spp_dam,{t:%Y-%m-%dT%H:%M:%SZ},{v},2025-07-05T00:00:00Z\n")
            for q in range(31 * 96):
                t = start + dt.timedelta(minutes=15 * q)
                v = 900 if t == dt.datetime(2025, 6, 21, 23, 15) else 25
                f.write(f"ercot:HB_NORTH,spp_rtm,{t:%Y-%m-%dT%H:%M:%SZ},{v},2025-07-05T00:00:00Z\n")

    @classmethod
    def tearDownClass(cls):
        cls.dir.cleanup()

    def ask_here(self, question):
        with tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.dir.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_highest_real_time_price_and_its_day(self):
        card = self.ask_here("What was the highest real-time price at ERCOT's North hub in June 2025, and on what day?")
        self.assertEqual(card["id"], "ercot_hub_price", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual((n["rtm_max_usd"], n["rtm_max_interval_utc"], n["dam_max_usd"], n["dam_max_hour_utc"]),
                         (900, "2025-06-21T23:15:00Z", 500, "2025-06-10T22:00:00Z"))
        self.assertTrue(card["subtitle"].startswith("In June 2025, the highest real-time price at ERCOT's North hub was USD 900.00 per MWh, in the 15-minute "
                                                    "interval beginning 21 June 2025, 18:15 Central; the highest day-ahead price was USD 500.00 per MWh, in the "
                                                    "hour beginning 10 June 2025, 17:00 Central"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertIn("dam_max_usd", {x["key"] for x in card["reproduced"]["python"]})

    def test_day_ahead_alone_leads_with_the_day_ahead_hour(self):
        card = self.ask_here("What was the highest day-ahead price at ERCOT's North hub in June 2025?")
        self.assertTrue(card["subtitle"].startswith("In June 2025, the highest day-ahead price at ERCOT's North hub was USD 500.00 per MWh"), card["subtitle"])

    def test_the_means_are_as_before_and_the_lowest_is_taken_since_23087(self):
        card = self.ask_here("What was the mean day-ahead and real-time price at ERCOT's North hub over June 2025, and the gap between them?")
        self.assertTrue(card["subtitle"].startswith("Over June 2025, the day-ahead price at ERCOT's North hub averaged USD"), card["subtitle"])
        # chain 910 (session 23087, the tenth thirty's la05): the lowest price and its time are read now, as the highest are; this test pinned
        # them as not taken until then (tests/test_session23087_research_hub_lowest_price.py holds the card)
        for q in ("What was the lowest real-time price at ERCOT's North hub in June 2025?",
                  "On which day of June 2025 was the real-time price at ERCOT's North hub lowest?"):
            m, _ = engine.pick(q)
            self.assertEqual(getattr(m, "NAME", None), "ercot_hub_price", q)

    def test_a_day_asked_without_the_highest_is_refused_by_name(self):
        import q_ercot_hub_price as hubp
        with self.assertRaises(NoData) as e:
            hubp.compute(self.dir.name, question="On what day of June 2025 did the real-time price at ERCOT's North hub settle?")
        self.assertIn("finds no other day", str(e.exception))


if __name__ == "__main__":
    unittest.main()
