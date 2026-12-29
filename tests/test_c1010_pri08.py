"""Chain 1010, Part 2, item PRI-08: the gas card says what its share is on the gas Texas plants bought, and with
California's carbon allowance.

Energy Research Warehouse (ERW). The card "GAS SETS THE PRICE LESS OFTEN?" (warehouse/analysis/findings/
gas_sets_price.py) counts the hours in which a hub's price sat below a gas plant's fuel cost, with Henry Hub as the
price of gas on every grid. Texas plants paid less than Henry Hub in 2025, and a California plant also buys a carbon
allowance. The card's paragraph now ends with one more sentence, worked out by the builder each time it runs:

    "On the gas Texas plants bought, ERCOT's 2025 share is about 32, and with the carbon allowance California's is 48."

ERCOT's figure sets each hour against the heat rate times EIA's cost of gas delivered to Texas power plants in that
month (eia_power_plant_fuel_costs); California's adds to the heat rate times Henry Hub the allowance of the newest
current auction at the hour's day (carb_auction_allowance_prices) times 0.05306 tonnes of CO2 per MMBtu times the heat
rate. The list gives "about 31" for ERCOT; the tables of 28 December 2026 give 31.9, so the builder writes 32.

The builder is not run by this item: the stored card and its pictures follow at its next run ("needs rebuild"). The
arithmetic and the words are tested here on made-up hours, and on the tables themselves when ERW_TABLES_DIR names a
folder that holds them.

    python -m unittest tests.test_c1010_pri08 -v
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FINDINGS = os.path.join(ROOT, "warehouse", "analysis", "findings")
EM = chr(0x2014)


def module():
    if FINDINGS not in sys.path:
        sys.path.insert(0, FINDINGS)
    import gas_sets_price
    return gas_sets_price


def frame(hours):
    """hours: [(local time text, price, Henry Hub of the month)] -> the builder's own frame of local hours."""
    import pandas as pd
    t = pd.to_datetime([h[0] for h in hours]).tz_localize("America/Chicago")
    return pd.DataFrame({"hour": t, "value": [h[1] for h in hours], "month": t.strftime("%Y-%m"), "year": t.year, "hh": [h[2] for h in hours]})


class TheArithmetic(unittest.TestCase):
    def test_ercot_is_set_against_the_month_s_cost_of_gas_to_texas_plants(self):
        g = module()
        e = frame([("2025-01-10 05:00", 20.0, 4.0), ("2025-01-10 06:00", 13.0, 4.0), ("2025-02-10 05:00", 20.0, 4.0), ("2025-02-10 06:00", 22.0, 4.0)])
        # on Henry Hub (7 x 4 = 28) all four hours are below; on Texas's cost (January 7 x 2 = 14, February 7 x 3 = 21) two are
        o = g.own_cost(e, None, 2025, {"2025-01": 2.0, "2025-02": 3.0}, [], 7.0)
        self.assertEqual(o["year"], 2025)
        self.assertAlmostEqual(o["ercot_texas_gas"], 50.0)
        self.assertNotIn("caiso_with_allowance", o)

    def test_a_year_with_a_month_of_texas_cost_missing_has_no_figure(self):
        g = module()
        e = frame([("2025-01-10 05:00", 20.0, 4.0), ("2025-02-10 05:00", 20.0, 4.0)])
        self.assertNotIn("ercot_texas_gas", g.own_cost(e, None, 2025, {"2025-01": 2.0}, [], 7.0))

    def test_california_adds_the_allowance_of_the_newest_auction_at_the_hour_s_day(self):
        g = module()
        c = frame([("2025-02-10 05:00", 30.0, 4.0), ("2025-02-10 06:00", 40.0, 4.0), ("2025-06-10 05:00", 30.0, 4.0), ("2025-06-10 06:00", 41.0, 4.0)])
        # 7 x 4 = 28. February: the auction of November 2024 at USD 30 a tonne adds 30 x 0.05306 x 7 = 11.14, cost 39.14:
        # one hour below. June: the auction of May 2025 at USD 40 adds 14.86, cost 42.86: both below
        o = g.own_cost(None, c, 2025, {}, [("2024-11-20", 30.0), ("2025-05-21", 40.0), ("2025-08-20", 99.0)], 7.0)
        self.assertAlmostEqual(o["caiso_with_allowance"], 75.0)
        self.assertNotIn("ercot_texas_gas", o)
        # an hour before the first auction held has no allowance: no figure, never a part of a year
        self.assertNotIn("caiso_with_allowance", g.own_cost(None, c, 2025, {}, [("2025-05-21", 40.0)], 7.0))

    def test_the_tonnes_of_co2_are_the_board_s(self):
        g = module()
        self.assertEqual(g.CO2_PER_MMBTU, 0.05306)
        with open(os.path.join(ROOT, "warehouse", "derived", "board_page.py"), encoding="utf-8") as f:
            self.assertIn("CO2_PER_MMBTU = 0.05306", f.read())


class TheWords(unittest.TestCase):
    def test_the_sentence(self):
        g = module()
        self.assertEqual(g.own_cost_words({"year": 2025, "ercot_texas_gas": 31.89, "caiso_with_allowance": 48.32}),
                         "On the gas Texas plants bought, ERCOT's 2025 share is about 32, and with the carbon allowance California's is 48.")
        self.assertEqual(g.own_cost_words({"year": 2025, "ercot_texas_gas": 31.2}), "On the gas Texas plants bought, ERCOT's 2025 share is about 31.")
        self.assertEqual(g.own_cost_words({"year": 2025, "caiso_with_allowance": 48.32}), "With the carbon allowance California's 2025 share is 48.")
        self.assertEqual(g.own_cost_words({"year": 2025}), "")
        self.assertEqual(g.own_cost_words(None), "")

    def rows(self):
        out = []
        for grid in ("ercot", "caiso", "spp"):
            for y, v in ((2019, 38.8), (2020, 33.4), (2021, 52.0), (2022, 51.3), (2023, 33.2), (2024, 32.7), (2025, 40.9), (2026, 5.0)):
                out.append({"grid": grid, "year": y, "n_hours": 8760, "first_hour": f"{y}-01-01", "last_hour": f"{y}-12-31",
                            "share_below_hr6p5": v - 3, "share_below_hr7": v, "share_below_hr8": v + 6})
        return out

    def test_the_card_s_paragraph_ends_with_it_when_the_builder_worked_it_out(self):
        g = module()
        span = {"first_hour": "2019-01-01 00:00", "last_hour": "2026-12-27 23:00", "n_hours": 70000, "how": "the hub", "tz": "America/Chicago"}
        meta = {"first_year": 2019, "spans": {"ercot": span, "caiso": span, "spp": span}, "missing": []}
        plain = g.card(self.rows(), {}, dict(meta))
        self.assertNotIn("On the gas Texas plants bought", plain["why"])
        self.assertNotIn("ercot_last_texas_gas", plain["numbers"])
        with_it = g.card(self.rows(), {}, dict(meta, own_cost={"year": 2025, "heat_rate": 7.0, "ercot_texas_gas": 31.89, "caiso_with_allowance": 48.32}))
        self.assertTrue(with_it["why"].endswith("On the gas Texas plants bought, ERCOT's 2025 share is about 32, and with the carbon allowance California's is 48."), with_it["why"][-260:])
        self.assertTrue(with_it["why"].startswith(plain["why"]), "the paragraph keeps what it said")
        self.assertAlmostEqual(with_it["numbers"]["ercot_last_texas_gas"], 31.89)
        self.assertAlmostEqual(with_it["numbers"]["caiso_last_with_allowance"], 48.32)
        self.assertIn("eia_power_plant_fuel_costs", with_it["footnote"])
        self.assertIn("carb_auction_allowance_prices", with_it["footnote"])
        self.assertNotIn("eia_power_plant_fuel_costs", plain["footnote"])
        # another heat rate than the one it was worked out at: not said
        other = g.card(self.rows(), {"heat_rate": 8.0}, dict(meta, own_cost={"year": 2025, "heat_rate": 7.0, "ercot_texas_gas": 31.89, "caiso_with_allowance": 48.32}))
        self.assertNotIn("On the gas Texas plants bought", other["why"])

    def test_the_published_copy_of_the_builder_is_the_builder_and_no_em_dash(self):
        with open(os.path.join(FINDINGS, "gas_sets_price.py"), encoding="utf-8") as f:
            a = f.read()
        with open(os.path.join(ROOT, "site", "public", "findings", "gas_sets_price.py"), encoding="utf-8") as f:
            b = f.read()
        self.assertEqual(a, b)
        self.assertNotIn(EM, a)
        self.assertIn("def own_cost(", a)


class OnTheTables(unittest.TestCase):
    def test_2025_from_the_tables(self):
        d = os.environ.get("ERW_TABLES_DIR")
        need = ("ercot_all_hub_prices_history.csv", "iso_hub_prices_history.csv", "iso_rtm_hub_prices.csv", "eia_fuel_spot_prices.csv",
                "eia_power_plant_fuel_costs.csv", "carb_auction_allowance_prices.csv")
        if not d or not all(os.path.exists(os.path.join(d, n)) for n in need):
            raise unittest.SkipTest("ERW_TABLES_DIR does not name a folder with the six tables")
        g = module()
        _, meta = g.compute({}, d)
        o = meta["own_cost"]
        self.assertEqual(o["year"], 2025)
        self.assertAlmostEqual(o["ercot_texas_gas"], 31.9, delta=0.3)
        self.assertAlmostEqual(o["caiso_with_allowance"], 48.3, delta=0.3)
        self.assertEqual(g.own_cost_words(o), "On the gas Texas plants bought, ERCOT's 2025 share is about 32, and with the carbon allowance California's is 48.")


if __name__ == "__main__":
    unittest.main()
