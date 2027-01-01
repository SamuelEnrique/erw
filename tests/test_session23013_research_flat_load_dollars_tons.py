"""Chain 910 (session 23013): the Research answer flat_load_dollars_tons (warehouse/analysis/research/q_flat_load_dollars_tons.py).

A flat load of a stated size on each public grid: what it paid for day-ahead energy and the CO2 it carried at the grid's
average hourly rate, over the same hours. Pinned without the warehouse's tables: the pick (the thirty's b01 and b02 and
three more wordings go to it; the stored flat-load question stays with the earlier card), the refusals a careful reader
expects, and, on tables MADE UP here and written into a temporary folder (every price and rate is invented: a pattern,
not data), the numbers against arithmetic done in the test, the grid left out when it holds too few hours, and the
Python file reprinting every figure. No model is called: RESEARCH_GENERAL is set to off for each test and put back after.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_dollars_tons as q  # noqa: E402

YEAR = 2019          # a made-up year of made-up rows
HOURS = [dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i) for i in range(8760)]
TS = [h.strftime("%Y-%m-%dT%H:00:00Z") for h in HOURS]
READ = "2020-02-02T02:02:02Z"


def ercot_price(i):
    return 20 + i % 24


def write(folder, table, head, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910): {head}\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder, ciso_lacks=100, swpp_rate_hours=8000, erco_rate_hours=8760):
    """ERCOT's hub average 20 + the hour of the day; CAISO's SP15 30 and NP15 40; SPP's hubs 10 and 14. Rates: ERCO 400,
    CISO 200 (its first `ciso_lacks` hours missing), SWPP 500 for its first `swpp_rate_hours` hours only."""
    write(folder, "ercot_all_hub_prices_history", "ERCOT hub prices", ["ts_utc", "value", "market", "node", "year", "retrieved_at"],
          [(t, ercot_price(i), "ercot_dam", "HB_HUBAVG", YEAR, READ) for i, t in enumerate(TS)]
          + [(t, 999, "ercot_rtm", "HB_HUBAVG", YEAR, READ) for t in TS[:48]])      # real-time rows the answer must not read
    write(folder, "iso_hub_prices_history", "hub prices", ["ts_utc", "value", "market", "node", "retrieved_at"],
          [(t, 30, "caiso_dam", "TH_SP15_GEN-APND", READ) for t in TS] + [(t, 40, "caiso_dam", "TH_NP15_GEN-APND", READ) for t in TS]
          + [(t, 10, "spp_dam", "SPPNORTH_HUB", READ) for t in TS] + [(t, 14, "spp_dam", "SPPSOUTH_HUB", READ) for t in TS]
          + [(t, 77, "nyiso_dam", "A HELD HUB", READ) for t in TS[:24]])             # a held grid's rows, never read
    write(folder, "iso_dam_hub_prices", "daily hub prices", ["ts_utc", "value", "market", "node", "retrieved_at"],
          [(t, 555, "caiso_dam", "TH_SP15_GEN-APND", READ) for t in TS[:24]])        # the history holds these hours: not used
    write(folder, "carbon_intensity_hourly", "carbon intensity", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
          [("eia930:ERCO", "intensity_demand", t, 400, READ) for t in TS[:erco_rate_hours]]
          + [("eia930:ERCO", "intensity_generation", t, 999, READ) for t in TS[:48]]
          + [("eia930:CISO", "intensity_demand", t, 200, READ) for t in TS[ciso_lacks:]]
          + [("eia930:SWPP", "intensity_demand", t, 500, READ) for t in TS[:swpp_rate_hours]])


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old


class ThePick(General):
    def test_the_thirty_s_two_questions_and_three_wordings_go_to_it(self):
        for question in (
                "What would a flat 100 MW load have paid for energy at day-ahead prices over the last twelve months in ERCOT, against SPP and against CAISO?",
                "How many tons of CO2 would a flat 300 MW load have caused in 2025 at ERCOT's average hourly rate, against SPP's and CAISO's?",
                "What would a flat 100 MW load have paid for day-ahead energy, and how many tons of CO2 would it have carried, in ERCOT against CAISO over the last twelve months?",
                "For a round-the-clock load of 100 megawatts, what did day-ahead energy cost and how much CO2 came with it over the last twelve months, ERCOT against CAISO?",
                "A 100 MW baseload load in Texas or California: the day-ahead cost and the carbon over the last twelve months?"):
            mod, _ = engine.pick(question)
            self.assertIsNotNone(mod, question)
            self.assertEqual(mod.NAME, "flat_load_dollars_tons", question)

    def test_the_stored_flat_load_question_stays_with_the_earlier_card(self):
        mod, _ = engine.pick("For the same flat load, how far apart are the cheapest and the dearest public grid, in USD per MWh, this year?")
        self.assertEqual(mod.NAME, "flat_load_spread_grids")

    def test_what_it_must_not_answer_is_refused_before_any_table_is_read(self):
        for question, kind in (
                ("What would a flat 100 MW load have paid in New York over the last twelve months?", "held"),
                # session 49400 (chain 1015): a year to come by the clock (this named 2027, and failed from 1 January 2027)
                (f"What would a flat 100 MW load pay in ERCOT in {dt.datetime.now(dt.timezone.utc).year + 1}?", "none"),
                ("Should I put my flat 100 MW load in ERCOT or in SPP?", "none"),
                ("What would a flat 100 MW load have paid in Arizona over the last twelve months?", "place"),
                ("What would a flat 100 MW load have paid for delivered power under the utility tariff in Texas over the last twelve months?", "none")):
            mod, why = engine.pick(question)
            self.assertIsNone(mod, question)
            self.assertEqual(why[0], kind, question)


class TheNumbers(General):
    def test_two_grids_over_the_same_hours_against_arithmetic(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            card = engine.answer(f"What did a flat 100 MW load pay for day-ahead energy in ERCOT against CAISO in {YEAR}, and the CO2?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            n = card["numbers"]
            joint = range(100, 8760)                                        # CISO's rate lacks the first 100 hours
            self.assertEqual(n["hours"], len(joint))
            self.assertAlmostEqual(n["ercot_usd"], 100 * sum(ercot_price(i) for i in joint), places=2)
            self.assertAlmostEqual(n["caiso_usd"], 100 * 35 * len(joint), places=2)      # the plain mean of 30 and 40
            self.assertAlmostEqual(n["ercot_t"], 100 * 400 * len(joint) / 1000, places=3)
            self.assertAlmostEqual(n["caiso_t"], 100 * 200 * len(joint) / 1000, places=3)
            self.assertAlmostEqual(n["caiso_usd_mwh"], 35.0, places=4)
            self.assertAlmostEqual(n["ercot_kg_mwh"], 400.0, places=4)
            self.assertEqual((n["lowest_cost_grid"], n["lowest_co2_grid"]), ("ERCOT", "CAISO"))
            self.assertIn("The grid with the lowest cost is not the grid with the least CO2", card["why"])
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
            self.assertGreaterEqual(len(card["reproduced"]["python"]), 10)
            self.assertIn("not run here", card["reproduced"]["stata"])
            for word in ("should", "better", "best", "saving", "avoided"):      # neutral: it states and compares
                self.assertNotIn(word, (card["subtitle"] + " " + card["why"]).lower(), word)
            self.assertIn("not what adding the load would add", card["why"])
            reads = {x["table"]: x["read"] for x in card["table_lines"]}
            self.assertEqual(reads["carbon_intensity_hourly"], "2020-02-02")
            self.assertIn("ISO-NE, MISO, NYISO", [x for x in card["table_lines"] if x["table"] == "iso_hub_prices_history"][0]["license"])

    def test_a_grid_with_too_few_hours_is_named_and_left_out(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, swpp_rate_hours=8000)                                 # 8,000 of 8,760 hours: under 95 percent
            card = engine.answer(f"How many tons of CO2 would a flat 300 MW load have caused in {YEAR} at ERCOT's average hourly rate, against SPP's and CAISO's?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            self.assertNotIn("spp_usd", card["numbers"])
            self.assertNotIn("spp_t", card["numbers"])
            self.assertIn("SPP was named and is not in it", card["why"])
            self.assertIn("8,000", card["why"])
            self.assertIn("SPP was named and is left out", card["answers"])
            self.assertAlmostEqual(card["numbers"]["ercot_t"], 300 * 400 * 8660 / 1000, places=3)
            self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_only_the_dollars_when_only_dollars_are_asked_and_no_rate_is_needed(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, swpp_rate_hours=10, ciso_lacks=5000)                  # hardly any rate held: the dollars do not need one
            card = engine.answer(f"What would a flat 100 MW load have paid for energy at day-ahead prices in {YEAR} in ERCOT, against SPP and against CAISO?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["grids"], n["hours"]), (3, 8760))
            self.assertAlmostEqual(n["spp_usd"], 100 * 12 * 8760, places=2)
            self.assertFalse([k for k in n if k.endswith("_t") or k.endswith("_kg_mwh") or "co2" in k], n)
            self.assertNotIn("CO2", card["subtitle"])
            self.assertEqual([x["table"] for x in card["table_lines"] if x["table"] == "carbon_intensity_hourly"], [])
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_only_the_tons_when_only_tons_are_asked(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            card = engine.answer(f"How many tons of CO2 would a flat 300 MW load have caused in {YEAR} at ERCOT's average hourly rate, against CAISO's?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            n = card["numbers"]
            self.assertFalse([k for k in n if "usd" in k or "cost" in k], n)
            self.assertAlmostEqual(n["t_apart"], 300 * (400 - 200) * 8660 / 1000, places=3)
            self.assertEqual((n["lowest_co2_grid"], n["highest_co2_grid"]), ("CAISO", "ERCOT"))
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_three_grids_when_all_hold_enough(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, swpp_rate_hours=8760)
            card = engine.answer(f"What would a flat 50 MW load have paid in {YEAR} in ERCOT, against SPP and against CAISO, and the tons of CO2?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            n = card["numbers"]
            self.assertEqual(n["grids"], 3)
            self.assertAlmostEqual(n["spp_usd_mwh"], 12.0, places=4)        # the plain mean of 10 and 14
            self.assertAlmostEqual(n["spp_t"], 50 * 500 * 8660 / 1000, places=3)
            self.assertEqual((n["lowest_cost_grid"], n["highest_co2_grid"]), ("SPP", "SPP"))
            self.assertTrue(card["reproduced"]["python_all_matched"])

    def test_no_grid_with_enough_hours_is_a_refusal_that_gives_the_counts(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d, ciso_lacks=1000, erco_rate_hours=7000)
            # session 23101 (the eleventh thirty's mc01): with dollars and CO2 asked and every grid holding its price, the dollars are given
            # and the CO2 is named as not held with its counts; asked for the CO2 alone, the refusal gives the counts as before
            card = engine.answer(f"What did a flat 100 MW load pay in ERCOT against CAISO in {YEAR}, and the CO2?", in_dir=d, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons")
            self.assertIn("Its CO2 is not given: ERCOT's hourly CO2 rate is held in 7,000 of the period's 8,760 hours, CAISO's in 7,760, under the "
                          "95 percent", card["subtitle"])
            card = engine.answer(f"How many tons of CO2 did a flat 100 MW load carry in ERCOT against CAISO in {YEAR}?", in_dir=d, log=lambda *a: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("95 percent", card["refusal"])
            self.assertIn("7,000 of 8,760", card["refusal"])

    def test_two_years_named_is_a_refusal(self):
        with tempfile.TemporaryDirectory() as d:
            tables(d)
            card = engine.answer(f"What did a flat 100 MW load pay in ERCOT in {YEAR} and in {YEAR - 1}, and the CO2?", in_dir=d, log=lambda *a: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("more than one year", card["refusal"])

    def test_no_size_named_is_one_megawatt_and_said(self):
        self.assertEqual(q._mw("What did a flat load pay?"), (1.0, False))
        self.assertEqual(q._mw("a flat 1.5 GW load"), (1500.0, True))
        self.assertEqual(q._mw("a flat 2,000 MW load"), (2000.0, True))


if __name__ == "__main__":
    unittest.main()
