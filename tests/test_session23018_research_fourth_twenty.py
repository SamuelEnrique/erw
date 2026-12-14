"""Chain 910 (session 23018): what the fourth twenty of near neighbours taught the older answers.

The fourth twenty (warehouse/analysis/research/twenty_d_c910.json) were written and committed before the engine was run
on any of them, and aimed at the answers older than this chain. Thirteen were answered: four the question asked, eight
with a condition of the question dropped, one with the two fuels asked added into one figure. Pinned here:

  the engine's list of conditions (engine.CONDITION) now holds hours of the day, a season, a count of days, a size of
  customer or project and a stage of the queue (p01, p03, p14, p15, p16): a card that does not read one is not picked
  the answers that do read one say so (CONDITIONS_READ) and keep their questions
  p12  generation_mix gives each fuel named, then their sum
  p17  datacenter_construction_growth does not take "in each of the last three years"
  p18  large_loads_texas_peak_share does not take "how much ... is data centers"
  p20  premium_years reads the hub named, as the count answer does

The table of the last is MADE UP in a temporary folder. RESEARCH_GENERAL is set to off for each test and put back after.
"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_generation_mix as mix  # noqa: E402
import q_premium_years as prem  # noqa: E402


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old

    def name(self, question):
        m, why = engine.pick(question)
        return (m.NAME if m is not None else None), why


class AConditionNoCardReads(General):
    def test_the_five_kinds_are_not_given_the_whole_period_or_population(self):
        for q, word in (("What was the average day-ahead price at CAISO's SP15 hub in 2025 during the solar hours?", "solar hours"),
                        # session 23046: the ERCOT hub answer reads the summer of a year since then (as the CAISO hub answer since 23039), so
                        # the season no card reads is pinned on the Southwest Power Pool's hub, whose answer reads whole years only
                        ("What was the average day-ahead price at the Southwest Power Pool's North hub in the summer of 2025?", "summer"),
                        ("On how many days of 2025 was the day-ahead price at the Southwest Power Pool's North hub above 100 dollars per MWh in any hour?", "how many days"),
                        ("What did the largest industrial customers pay per kWh for electricity in Texas in 2025?", "largest industrial customers"),
                        ("How many MW of gas projects active in ERCOT's interconnection queue have posted financial security?", "financial security")):
            name, why = self.name(q)
            self.assertIsNone(name, q)
            self.assertEqual(why[0], "measure", (q, why))
            self.assertIn(f"a condition the answer does not apply ({word})", why[1][1], q)

    def test_the_same_questions_without_the_condition_are_still_picked(self):
        for q, want in (("What was the average day-ahead price at CAISO's SP15 hub in 2025?", "hub_price_year"),
                        ("What was the average day-ahead price at ERCOT's West hub in 2025?", "ercot_hub_price"),
                        ("What did industrial customers pay per kWh for electricity in Texas in 2025?", "retail_power"),
                        ("How many MW of gas projects are active in ERCOT's interconnection queue?", "queue_mw")):
            self.assertEqual(self.name(q)[0], want, q)


class AConditionACardDoesRead(General):
    def test_the_answers_that_read_one_keep_their_questions(self):
        for q, want in (("What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report give for the winter?", "ercot_reserve_margin"),
                        ("How many days did CAISO have a grid emergency notice in 2021?", "grid_notices"),
                        ("What did Henry Hub average in each of the last five winters?", "spot_price_years")):      # picked, then refused by name
            self.assertEqual(self.name(q)[0], want, q)

    def test_every_answer_s_own_example_is_still_its_own(self):
        for name in engine.MODULES:
            m = engine.load(name)
            if getattr(m, "EXAMPLE", None):
                self.assertEqual(self.name(m.EXAMPLE)[0], m.NAME, m.EXAMPLE)


class EachFuelNamed(General):
    def rows(self):
        # MADE UP: one month; wind 30, solar 10, natural gas 60: total 100 MWh
        return [{"place": "TX", "month": "2031-01", "group": g, "mwh": v, "table": mix.TABLES[0], "read": "2032-01-05T00:00:00Z"}
                for g, v in (("wind", 30e6), ("solar", 10e6), ("natural_gas", 60e6))]

    def sentence(self, question, fuels):
        rows = self.rows()
        meta = {"fuels": fuels, "where": "Texas", "label": "January 2031", "kind": "the month named", "place": "TX", "each": mix.each_asked(question, fuels)}
        return mix.card(rows, meta, mix.numbers(rows))["subtitle"]

    def test_two_fuels_named_are_given_each_and_then_together(self):
        s = self.sentence("How much electricity did Texas generate from solar in 2025, against wind?", ["wind", "solar"])
        self.assertIn("wind 30.0 TWh (30.0%) and utility-scale solar 10.0 TWh (10.0%), together 40.0 TWh, 40.0% of it", s)

    def test_one_fuel_and_renewable_are_as_before(self):
        self.assertIn("; wind 30.0 TWh, 30.0% of it", self.sentence("How much electricity did Texas generate from wind?", ["wind"]))
        self.assertFalse(mix.each_asked("How much renewable electricity did Texas generate?", ["hydro", "wind", "solar", "other_renewables"]))
        self.assertTrue(mix.each_asked("How much electricity did Texas generate from solar against wind?", ["wind", "solar"]))


class NotTaken(General):
    def test_each_year_and_a_kind_of_large_load(self):
        self.assertNotEqual(self.name("How fast did US private spending on data center construction grow in each of the last three years?")[0],
                            "datacenter_construction_growth")
        self.assertNotEqual(self.name("How much of the large load ERCOT has approved to energize is data centers?")[0], "large_loads_texas_peak_share")

    def test_their_own_questions_are_still_theirs(self):
        self.assertEqual(self.name("How fast is US private spending on data center construction growing?")[0], "datacenter_construction_growth")
        self.assertEqual(self.name("How much of the large load ERCOT has approved to energize was drawing power at its joint peak?")[0],
                         "large_loads_texas_peak_share")


class ThePremiumAtAHub(General):
    # MADE UP premiums, USD per MWh: the bus average 2.0 then 6.0; the West hub 5.0 then 20.0
    def table(self, folder):
        with open(os.path.join(folder, "ercot_peak_premium_annual.csv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# MADE UP for a test (chain 910)\n# Retrieved: 20260105T000000Z (UTC) by a test\nentity,variable,ts_utc,value,retrieved_at\n")
            for hub, vals in (("HB_BUSAVG", {2021: 2.0, 2025: 6.0}), ("HB_WEST", {2021: 5.0, 2025: 20.0})):
                for y, v in vals.items():
                    f.write(f"ercot:{hub},peak_minus_midday_median,{y}-01-01T06:00:00Z,{v},2026-01-05T00:00:00Z\n")
                    f.write(f"ercot:{hub},n_intervals,{y}-01-01T06:00:00Z,{365 * 96},2026-01-05T00:00:00Z\n")

    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            self.table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_hub_named_is_read(self):
        card = self.ask("How far did the evening price premium at ERCOT's West hub move from 2021 to 2025?")
        self.assertEqual(card["id"], "premium_years", card.get("refusal"))
        self.assertEqual((card["numbers"]["premium_a"], card["numbers"]["premium_b"], card["numbers"]["change_usd"]), (5, 20, 15))
        self.assertTrue(card["subtitle"].startswith("The Texas evening premium at ERCOT's West hub rose from USD 5.00 per MWh in 2021 to USD 20.00 in 2025"),
                        card["subtitle"])
        self.assertIn("at ERCOT's West hub (HB_WEST)", card["why"])
        self.assertIn("at ERCOT's West hub", card["answers"])
        self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_hub_named_is_the_bus_average_in_the_words_it_had(self):
        card = self.ask("How far did the Texas evening price premium move from 2021 to 2025?")
        self.assertEqual((card["numbers"]["premium_a"], card["numbers"]["premium_b"]), (2, 6))
        self.assertTrue(card["subtitle"].startswith("The Texas evening premium rose from USD 2.00 per MWh in 2021 to USD 6.00 in 2025"), card["subtitle"])
        self.assertIn("The ERW's ERCOT peak premium at the bus average (HB_BUSAVG): the median real-time price", card["why"])
        self.assertEqual(card["answers"], "How far did the Texas evening price premium move from 2021 to 2025?")

    def test_a_node_is_refused_by_name(self):
        card = self.ask("How far did the Texas evening price premium at a node near Midland move from 2021 to 2025?")
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("four trading hubs", card["refusal"])


if __name__ == "__main__":
    unittest.main()
