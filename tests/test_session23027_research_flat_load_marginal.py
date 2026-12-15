"""Chain 910 (session 23027): the flat-load answer at the marginal rate (warehouse/analysis/research/q_flat_load_dollars_tons.py with
research_marginal.py), the fourth thirty's fc01 and fc02.

When the question asks for the marginal rate, a flat load's hours are also given at EPA AVERT's marginal rate for the hour's month and
local standard hour, for ERCOT and CAISO; the average rate stays beside it only when the question asks for the average or for both
rates. Pinned on tables MADE UP here and written into a temporary folder (every price and rate is invented: a pattern, not data): the
tons at each rate against arithmetic done in the test, the grid with no marginal rate held left out by name in the first sentence, the
refusal that names the table on a machine without it, and the Python file reprinting every figure. No model is called:
RESEARCH_GENERAL is set to off for each test and put back after. No real table is read.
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
import research_marginal as rm  # noqa: E402

YEAR = 2019          # a made-up year of made-up rows
TS = [(dt.datetime(YEAR, 1, 1) + dt.timedelta(hours=i)).strftime("%Y-%m-%dT%H:00:00Z") for i in range(8760)]
READ = "2020-02-02T02:02:02Z"
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def write(folder, table, head, cols, rows):
    with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# MADE UP for a test (chain 910): {head}\n# Retrieved: 20200202T020202Z (UTC) by a test\n")
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(str(x) for x in r) + "\n")


def tables(folder, marginal=True, ciso_lacks=0):
    """Day-ahead: ERCOT's hub average 25, CAISO's SP15 30 and NP15 40, SPP's hubs 10 and 14. Average rates: ERCO 400, CISO 200 (its
    first `ciso_lacks` hours missing), SWPP 500. Marginal rates of 2023's hours: Texas 600 plus the local standard hour of the day,
    California 350 plus the local standard month."""
    write(folder, "ercot_all_hub_prices_history", "ERCOT hub prices", ["ts_utc", "value", "market", "node", "year", "retrieved_at"],
          [(t, 25, "ercot_dam", "HB_HUBAVG", YEAR, READ) for t in TS])
    write(folder, "iso_hub_prices_history", "hub prices", ["ts_utc", "value", "market", "node", "retrieved_at"],
          [(t, 30, "caiso_dam", "TH_SP15_GEN-APND", READ) for t in TS] + [(t, 40, "caiso_dam", "TH_NP15_GEN-APND", READ) for t in TS]
          + [(t, 10, "spp_dam", "SPPNORTH_HUB", READ) for t in TS] + [(t, 14, "spp_dam", "SPPSOUTH_HUB", READ) for t in TS])
    write(folder, "iso_dam_hub_prices", "daily hub prices", ["ts_utc", "value", "market", "node", "retrieved_at"], [])
    write(folder, "carbon_intensity_hourly", "carbon intensity", ["entity", "variable", "ts_utc", "value", "retrieved_at"],
          [("eia930:ERCO", "intensity_demand", t, 400, READ) for t in TS]
          + [("eia930:CISO", "intensity_demand", t, 200, READ) for t in TS[ciso_lacks:]]
          + [("eia930:SWPP", "intensity_demand", t, 500, READ) for t in TS])
    if marginal:
        rows = []
        for entity, off in (("avert:texas", 6), ("avert:california", 8)):
            t = dt.datetime(2023, 1, 1)
            while t.year == 2023:
                v = 600 + t.hour if entity == "avert:texas" else 350 + t.month
                rows.append((entity, rm.VARIABLE, (t + dt.timedelta(hours=off)).strftime("%Y-%m-%dT%H:00:00Z"), v, READ))
                t += dt.timedelta(hours=1)
        write(folder, rm.TABLE, "hourly marginal rates", ["entity", "variable", "ts_utc", "value", "retrieved_at"], rows)


# a UTC year is 8,760 hours in a row: every local hour of the day 365 times, and every local month its own days (the hours a UTC year
# takes from the local December before it are the hours it leaves of its own)
TX_SUM = 8760 * 600 + 365 * sum(range(24))                                    # kg per MWh summed over the year's hours
CA_SUM = 8760 * 350 + 24 * sum(d * (m + 1) for m, d in enumerate(DAYS))


class General(unittest.TestCase):
    def setUp(self):
        self.old = os.environ.get("RESEARCH_GENERAL")
        os.environ["RESEARCH_GENERAL"] = "off"
        rm._cache.clear()

    def tearDown(self):
        if self.old is None:
            os.environ.pop("RESEARCH_GENERAL", None)
        else:
            os.environ["RESEARCH_GENERAL"] = self.old


class ThePick(General):
    def test_the_fourth_thirty_s_two_questions_go_to_it(self):
        for question in (
                "What would a flat 250 MW data center load have paid for day-ahead energy in ERCOT against CAISO in 2025, and how many tons of CO2 "
                "would it have carried at the average rate and at the marginal rate?",
                "How many tons of CO2 would a flat 100 MW load have carried in 2025 in ERCOT, CAISO and SPP at the marginal rate?"):
            self.assertEqual(engine.pick(question)[0].NAME, "flat_load_dollars_tons", question)

    def test_what_is_asked_is_read_from_the_question(self):
        self.assertEqual(q._asked("How many tons of CO2 at the marginal rate?"), ["co2m"])
        self.assertEqual(q._asked("What did it pay, and how many tons of CO2 at the average rate and at the marginal rate?"), ["price", "co2", "co2m"])
        self.assertEqual(q._asked("How many tons of CO2 at both rates?"), ["co2", "co2m"])
        self.assertEqual(q._asked("What did it pay, and how many tons at the marginal rate?"), ["price", "co2m"])
        self.assertEqual(q._asked("How many tons of CO2 did it carry?"), ["co2"])
        self.assertEqual(q._asked("What did a flat load pay?"), ["price"])


class TheNumbers(General):
    def test_dollars_and_tons_at_both_rates_grid_against_grid(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            card = engine.answer(f"What would a flat 100 MW load have paid for day-ahead energy in ERCOT against CAISO in {YEAR}, and how many tons of "
                                 "CO2 would it have carried at the average rate and at the marginal rate?", in_dir=d, out_dir=out, checks=True,
                                 log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual(n["hours"], 8760)
            self.assertAlmostEqual(n["ercot_usd"], 100 * 25 * 8760, places=2)
            self.assertAlmostEqual(n["caiso_usd"], 100 * 35 * 8760, places=2)
            self.assertAlmostEqual(n["ercot_t"], 100 * 400 * 8760 / 1000, places=3)
            self.assertAlmostEqual(n["caiso_t"], 100 * 200 * 8760 / 1000, places=3)
            self.assertAlmostEqual(n["ercot_t_marginal"], 100 * TX_SUM / 1000, places=3)
            self.assertAlmostEqual(n["caiso_t_marginal"], 100 * CA_SUM / 1000, places=3)
            self.assertAlmostEqual(n["ercot_kg_mwh_marginal"], round(TX_SUM / 8760, 4), places=4)
            self.assertAlmostEqual(n["ercot_marginal_over_average"], round(TX_SUM / (400 * 8760), 4), places=4)
            self.assertAlmostEqual(n["caiso_marginal_over_average"], round(CA_SUM / (200 * 8760), 4), places=4)
            self.assertAlmostEqual(n["t_apart_marginal"], 100 * (TX_SUM - CA_SUM) / 1000, places=3)
            self.assertEqual((n["lowest_co2_marginal_grid"], n["highest_co2_marginal_grid"]), ("CAISO", "ERCOT"))
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])
            self.assertIn("at the average rate", card["subtitle"])
            self.assertIn("at the marginal rate", card["subtitle"])
            self.assertIn("2023 fossil fleet", card["why"])
            self.assertIn("is not a small change", card["why"])
            self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])
            self.assertIn(rm.TABLE, [t["table"] for t in card["tables"]] if isinstance(card["tables"][0], dict) else card["tables"])

    def test_the_marginal_rate_alone_counts_every_hour_and_leaves_spp_out_by_name(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, ciso_lacks=900)      # the average series lacks 900 of CAISO's hours: the marginal rate asked alone does not need it
            card = engine.answer(f"How many tons of CO2 would a flat 100 MW load have carried in {YEAR} in ERCOT, CAISO and SPP at the marginal rate?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual(n["hours"], 8760)
            self.assertEqual(n["grids"], 2)
            self.assertAlmostEqual(n["ercot_t_marginal"], 100 * TX_SUM / 1000, places=3)
            self.assertAlmostEqual(n["caiso_t_marginal"], 100 * CA_SUM / 1000, places=3)
            for key in ("ercot_t", "caiso_t", "spp_t", "spp_t_marginal", "ercot_usd"):
                self.assertNotIn(key, n)
            self.assertIn("SPP was named and is left out: no marginal rate is held for it", card["subtitle"])
            self.assertIn("Texas (ERCOT) and California (CAISO) only", card["why"])
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_average_rate_asked_alone_is_as_before(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, marginal=False)      # no marginal table in the folder: a question that does not ask for it never opens it
            card = engine.answer(f"How many tons of CO2 would a flat 100 MW load have carried in {YEAR} in ERCOT against CAISO at the grid's average rate?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "flat_load_dollars_tons", card.get("refusal"))
            self.assertAlmostEqual(card["numbers"]["ercot_t"], 100 * 400 * 8760 / 1000, places=3)
            self.assertNotIn("ercot_t_marginal", card["numbers"])
            self.assertNotIn("marginal rate of an hour", card["why"])


class TheRefusals(General):
    def test_a_month_asked_for_is_refused_by_name_not_given_the_year(self):
        # session 23034, the fifth thirty's gc02: "which month of 2025 cost a flat 100 MW load the most" was given the year's total
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, marginal=False)
            for question, said in ((f"Which month of {YEAR} cost a flat 100 MW load the most at day-ahead prices in ERCOT?", "which month"),
                                   (f"What did a flat 100 MW load pay for day-ahead energy in ERCOT in its dearest month of {YEAR}?", "dearest month"),
                                   (f"What did a flat 100 MW load pay for day-ahead energy in ERCOT in {YEAR}, month by month?", "month by month")):
                card = engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
                # session 23040: the months are now read (q.BY_MONTH), so these three are answered by month, and still not given the year's
                # total as the answer: the first sentence names the month. Before, each was refused by name ("a span this answer does not
                # read"), which is what this test pinned in session 23034; tests/test_session23040_research_flat_load_months_window.py
                # pins the ranking. The made-up price is 25 in every hour, so the seven months of 31 days are level and the earlier is named
                self.assertEqual(card["id"], "flat_load_dollars_tons", question)
                self.assertIsNotNone(q.BY_MONTH.search(q._words(said)), said)
                self.assertEqual((card["numbers"]["ercot_usd_top_month"], card["numbers"]["ercot_usd_low_month"]), (f"{YEAR}-01", f"{YEAR}-02"), question)
                self.assertIn(f", by month: on ERCOT it cost the most in January {YEAR}", card["subtitle"], question)

    def test_a_grid_with_no_marginal_rate_asked_alone_is_refused_by_name(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d)
            card = engine.answer(f"How many tons of CO2 would a flat 100 MW load have carried in SPP in {YEAR} at the marginal rate?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn("no marginal CO2 rate is held for SPP", card["refusal"])

    def test_a_machine_without_the_table_refuses_and_names_it(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            tables(d, marginal=False)
            card = engine.answer(f"How many tons of CO2 would a flat 100 MW load have carried in ERCOT in {YEAR} at the marginal rate?",
                                 in_dir=d, out_dir=out, checks=True, log=lambda *a: None)
            self.assertEqual(card["id"], "research_refusal")
            self.assertIn(rm.TABLE, card["refusal"])
            self.assertIn("not on this machine", card["refusal"])


if __name__ == "__main__":
    unittest.main()
