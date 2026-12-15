"""Chain 910 (session 23061): the cheapest and the dearest public grid over a whole year named (the seventh thirty's id06, "Which grid had
the lowest average day-ahead price in 2025: ERCOT, CAISO or SPP?", given CAISO's hub answer and refused for the other two grids).

q_flat_load_spread reads a year named in the question (this year to the latest hour every hub holds, as before, if none), takes the words of
a mean day-ahead price, and refuses a past year that the five hubs together hold in under 95 percent of its hours. The three one-grid hub
answers keep off "which grid". Pinned: the pick, the year read, and a card and a refusal on a MADE-UP table (invented prices: every ERCOT
hour USD 30, CAISO's hubs 40 and 50, SPP's 20 and 24, over 2024; SPP North missing half the year for the refusal).
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_flat_load_spread as spread  # noqa: E402
from research_common import NoData  # noqa: E402

COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url", "retrieved_at", "vintage", "year"]
PRICES = {"ercot:HB_HUBAVG": ("ercot_dam", "HB_HUBAVG", 30.0), "caiso:TH_SP15_GEN-APND": ("caiso_dam", "TH_SP15_GEN-APND", 40.0),
          "caiso:TH_NP15_GEN-APND": ("caiso_dam", "TH_NP15_GEN-APND", 50.0), "spp:SPPNORTH_HUB": ("spp_dam", "SPPNORTH_HUB", 20.0),
          "spp:SPPSOUTH_HUB": ("spp_dam", "SPPSOUTH_HUB", 24.0)}


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)[0]
    return getattr(got, "NAME", None)


def hours(year):
    t = dt.datetime(year, 1, 1)
    while t.year == year:
        yield t
        t += dt.timedelta(hours=1)


def write_tables(folder, north_half=False):
    for table in ("ercot_all_hub_prices_history", "iso_hub_prices_history", "iso_dam_hub_prices"):
        with open(os.path.join(folder, table + ".csv"), "w", encoding="utf-8", newline="\n") as f:
            for line in (f"Energy Research Warehouse (ERW): {table} (a made-up copy for a test)", "Shape: series (docs/datastandard.md v0). freq PT1H.",
                         "Retrieved: 20261215T030000Z (UTC) by a test", f"Source: erw:{table} (made up)"):
                f.write("# " + line + "\n")
            f.write(",".join(COLUMNS) + "\n")
            if table == "iso_dam_hub_prices":
                continue
            for entity, (market, node, value) in PRICES.items():
                if (table == "ercot_all_hub_prices_history") != entity.startswith("ercot"):
                    continue
                for t in hours(2024):
                    if north_half and node == "SPPNORTH_HUB" and t.month > 6:
                        continue
                    r = dict.fromkeys(COLUMNS, "")
                    r.update({"entity": entity, "variable": "lmp_dam", "ts_utc": t.strftime("%Y-%m-%dT%H:00:00Z"), "value": str(value), "unit": "USD/MWh",
                              "freq": "PT1H", "market": market, "node": node, "source": "made-up", "retrieved_at": "2026-11-05T23:18:25Z",
                              "year": str(t.year)})
                    f.write(",".join(r[c] for c in COLUMNS) + "\n")


class ThePick(unittest.TestCase):
    def test_which_grid_goes_to_the_grids_answer(self):
        for q in ("Which grid had the lowest average day-ahead price in 2025: ERCOT, CAISO or SPP?",
                  "Which grid had the highest mean day-ahead price in 2024: ERCOT, CAISO or SPP?",
                  "For the same flat load, how far apart were the cheapest and the dearest grid in 2025?",
                  "For the same flat load, how far apart are the cheapest and the dearest grid this year?"):
            self.assertEqual(pick(q), "flat_load_spread_grids", q)

    def test_one_hub_stays_with_its_grid(self):
        self.assertEqual(pick("What was the average day-ahead price at CAISO's SP15 hub in 2025?"), "hub_price_year")
        self.assertEqual(pick("What was the average day-ahead price at ERCOT's North hub in 2025?"), "ercot_hub_price")


class TheYear(unittest.TestCase):
    def test_the_year_read(self):
        now = dt.datetime.now(dt.timezone.utc).year
        self.assertEqual(spread._year("how far apart are the grids this year?"), (now, True))
        self.assertEqual(spread._year("in 2025"), (2025, now == 2025))
        with self.assertRaises(NoData):
            spread._year("in 2024 and 2025")
        with self.assertRaises(NoData):
            spread._year(f"in {now + 1}")


class OnAMadeUpTable(unittest.TestCase):
    def test_a_whole_past_year(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_tables(tmp)
            rows, meta = spread.compute(tmp, "Which grid had the lowest average day-ahead price in 2024: ERCOT, CAISO or SPP?")
            n = spread.numbers(rows)
            card = spread.card(rows, meta, n)
        self.assertEqual((n["hours"], meta["year_hours"]), (8784, 8784))
        self.assertEqual((n["cheapest_grid"], n["cheapest_grid_usd_mwh"]), ("SPP", 22.0))
        self.assertEqual((n["dearest_grid"], n["dearest_grid_usd_mwh"]), ("CAISO", 45.0))
        self.assertEqual(n["ercot_usd_mwh"], 30.0)
        self.assertIn("bought day-ahead in 2024, CAISO cost USD 45.00 per MWh and SPP USD 22.00, USD 23.00 apart, over the same 8,784 hours "
                      "(of the year's 8,784)", card["subtitle"])

    def test_a_past_year_held_in_part_is_refused_by_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_tables(tmp, north_half=True)
            with self.assertRaises(NoData) as e:
                spread.compute(tmp, "Which grid had the lowest average day-ahead price in 2024?")
        self.assertIn("4,368 of the 8,784 hours of 2024", str(e.exception))
        self.assertIn("SPP North hub", str(e.exception))


if __name__ == "__main__":
    unittest.main()
