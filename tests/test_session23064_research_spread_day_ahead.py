"""Chain 910 (session 23064): the daily gap at ERCOT's hubs on the day-ahead price (the seventh thirty's ib03, "What was the spread between
the highest and the lowest day-ahead hour at ERCOT's West hub on an average day in 2025?", picked by no answer).

Pinned: the pick; "the highest and the lowest hour" read as one hour at each end; the market read, and the two refusals by name (both
markets named; a highest and a lowest price with no day); and a card on a MADE-UP table (invented day-ahead prices over 2024: each hub's
price is its multiplier times the hour of the Central day, North 1, Houston 2, South 3, West 4, so the daily gap between the dearest and the
cheapest hour is 23, 46, 69 and 92 USD per MWh).
"""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_battery_spread_hubs as spread  # noqa: E402
from research_common import NoData  # noqa: E402

COLUMNS = ["entity", "variable", "ts_utc", "value", "unit", "freq", "geo", "market", "node", "source", "source_url", "retrieved_at", "vintage", "year"]
MULT = {"HB_NORTH": 1, "HB_HOUSTON": 2, "HB_SOUTH": 3, "HB_WEST": 4}
S01 = "What was the spread between the highest and the lowest day-ahead hour at ERCOT's West hub on an average day in 2025?"


def pick(question):
    with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
        got = engine.pick(question)[0]
    return getattr(got, "NAME", None)


def write_table(folder):
    ct = ZoneInfo("America/Chicago")
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in ("Energy Research Warehouse (ERW): ercot_all_hub_prices_history (a made-up copy for a test)", "Shape: series (docs/datastandard.md v0). freq PT1H.",
                     "Retrieved: 20261215T040000Z (UTC) by a test", "Source: erw:ercot_all_hub_prices_history (made up)"):
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        t, end = dt.datetime(2024, 1, 1, 6, tzinfo=dt.timezone.utc), dt.datetime(2025, 1, 1, 6, tzinfo=dt.timezone.utc)
        while t < end:
            local = t.astimezone(ct)
            for node, m in MULT.items():
                r = dict.fromkeys(COLUMNS, "")
                r.update({"entity": f"ercot:{node}", "variable": "spp_dam", "ts_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "value": str(float(m * local.hour)),
                          "unit": "USD/MWh", "freq": "PT1H", "market": "ercot_dam", "node": node, "source": "made-up",
                          "retrieved_at": "2026-09-26T00:11:02Z", "year": str(local.year)})
                f.write(",".join(r[c] for c in COLUMNS) + "\n")
            t += dt.timedelta(hours=1)


class ThePick(unittest.TestCase):
    def test_the_day_ahead_daily_gap_is_this_answers(self):
        self.assertEqual(pick(S01), "battery_spread_hubs")
        self.assertEqual(pick("In 2025, which ERCOT hub had the widest average daily gap between its four dearest and four cheapest day-ahead hours?"),
                         "battery_spread_hubs")
        self.assertEqual(pick("What was the average day-ahead price at ERCOT's West hub in 2025?"), "ercot_hub_price")


class TheQuestion(unittest.TestCase):
    def test_hours_at_each_end(self):
        self.assertEqual(spread._n_hours(S01), (1, True))
        self.assertEqual(spread._n_hours("the four dearest and the four cheapest real-time hours"), (4, True))
        self.assertEqual(spread._n_hours("the dearest and the cheapest real-time hours"), (4, False))

    def test_the_market(self):
        self.assertEqual(spread._market(S01), "ercot_dam")
        self.assertEqual(spread._market("which hub had the widest daily gap between its dearest and cheapest real-time hours"), "ercot_rtm")
        for q in ("Which ERCOT hub had the widest daily gap between its two dearest and two cheapest hours in 2025, day-ahead against real-time?",
                  "What was the gap between the highest and lowest day-ahead price at ERCOT's North hub in 2025?"):
            with self.assertRaises(NoData):
                spread._market(q)


class OnAMadeUpTable(unittest.TestCase):
    def test_a_day_ahead_year(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_table(tmp)
            rows, meta = spread.compute(tmp, S01.replace("2025", "2024"))
        n = spread.numbers(rows)
        self.assertEqual({r["market"] for r in rows}, {"ercot_dam"})
        self.assertEqual((n["hours_each_end"], n["days"]), (1, 366))
        self.assertEqual((n["north_gap_usd_mwh"], n["houston_gap_usd_mwh"], n["south_gap_usd_mwh"], n["west_gap_usd_mwh"]), (23.0, 46.0, 69.0, 92.0))
        card = spread.card(rows, meta, n)
        self.assertIn("In 2024, the average daily gap between the dearest and the cheapest day-ahead hour was USD 92.00 per MWh at ERCOT's West hub",
                      card["subtitle"])
        self.assertIn("day-ahead settlement point price for the hour", card["why"])
        self.assertNotIn("15-minute", card["why"])


if __name__ == "__main__":
    unittest.main()
