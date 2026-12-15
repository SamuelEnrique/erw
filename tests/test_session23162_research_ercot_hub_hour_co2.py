"""Chain 910 (session 23162): ERCOT's average CO2 rate in the hour of the day the hour-of-day answer names (the fifteenth thirty's qa04,
"Across 2025, at which hour of the day was the West hub's day-ahead price lowest on average, and what was ERCOT's grid CO2 rate in tons per
MWh in that hour?", given the hour without the rate).

Pinned on MADE-UP tables written here for July 2019 and 1 August (Central prevailing time). ercot_all_hub_prices_history, ERCOT's South hub: day-ahead
20 plus the Central hour in each hour (lowest 20 at 00:00, highest 43 at 23:00), real-time the same in each interval. carbon_intensity_hourly,
eia930:ERCO intensity_demand: 300 kg per MWh at 00:00 (missing on 31 July: 30 of 31 days held), 500 at 23:00, 400 in every other hour;
a second table holds 00:00 on only 29 days (under the 95 percent floor). No warehouse table, no network, no model.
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

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
Z = "%Y-%m-%dT%H:%M:%SZ"
TZ = ZoneInfo("America/Chicago")
START = dt.datetime(2019, 7, 1, 5, tzinfo=dt.timezone.utc)      # midnight Central daylight time
END = dt.datetime(2019, 8, 2, 5, tzinfo=dt.timezone.utc)      # a day past the month, so that July is over in the table


def write(folder, missing_days):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23162): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(variable, ts, v):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_SOUTH", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_SOUTH", "source": "made-up",
                      "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        t = START
        while t < END:
            v = 20.0 + t.astimezone(TZ).hour
            row("spp_dam", t, v)
            for k in range(4):
                row("spp_rtm", t + dt.timedelta(minutes=15 * k), v)
            t += dt.timedelta(hours=1)
    with open(os.path.join(folder, "carbon_intensity_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23162): CO2 rates, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,unit,freq,geo,retrieved_at\n")
        t = START
        while t < END:
            lt = t.astimezone(TZ)
            if not (lt.hour == 0 and lt.day in missing_days):
                v = 300.0 if lt.hour == 0 else 500.0 if lt.hour == 23 else 400.0
                f.write(f"eia930:ERCO,intensity_demand,{t.strftime(Z)},{v},kgCO2/MWh,PT1H,US-TX,2026-12-15T12:00:00Z\n")
            t += dt.timedelta(hours=1)


class HourCo2(unittest.TestCase):
    def ask(self, question, missing_days):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            write(tmp, missing_days)
            return engine.answer(question, in_dir=tmp, out_dir=out, checks=True, log=lambda *a: None)

    def test_qa04_wording(self):
        card = self.ask("Across July 2019, at which hour of the day was the South hub's day-ahead price lowest on average, and what was ERCOT's "
                        "grid CO2 rate in tons per MWh in that hour?", {31})
        self.assertEqual(card.get("id"), "ercot_hub_hour", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["dam_low_hour"], n["dam_low_co2_kg_mwh"], n["dam_low_co2_days_held"], n["dam_low_co2_days"]), (0, 300.0, 30, 31))
        self.assertEqual((n["dam_high_hour"], n["dam_high_co2_kg_mwh"]), (23, 500.0))
        self.assertIn("In that hour ERCOT's grid emitted on average 0.300 tonnes of CO2 per MWh (300.0 kg), the plain mean over the 30 days whose "
                      "rate is held, of 31", card["subtitle"])
        self.assertIn("in the hour beginning 23:00 it was 500.0 kg per MWh", card["why"])

    def test_under_the_floor_no_rate(self):
        card = self.ask("Across July 2019, at which hour of the day was the South hub's day-ahead price lowest on average, and how much CO2 did "
                        "ERCOT's grid emit per MWh in that hour?", {1, 31})
        self.assertNotIn("dam_low_co2_kg_mwh", card["numbers"])
        self.assertIn("ERCOT's CO2 rate in that hour is not given: EIA-930 holds it on 29 of the 31 days", card["subtitle"])

    def test_no_co2_asked_is_as_before(self):
        n = self.ask("Across July 2019, at which hour of the day was the South hub's day-ahead price lowest on average?", {31})["numbers"]
        self.assertNotIn("dam_low_co2_days", n)


if __name__ == "__main__":
    unittest.main()
