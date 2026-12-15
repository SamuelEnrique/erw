"""Chain 910 (session 23143): the grid's average CO2 rate beside an ERCOT hub's price, over the same day-ahead hours (the fourteenth
thirty's pa03, "From 6 p.m. to 9 p.m. Central in September 2025, what did real-time power average at ERCOT's South hub, and how many tons
of CO2 per MWh did the grid emit on average in those hours?", given the price without the CO2).

Pinned on MADE-UP tables written here. ercot_all_hub_prices_history: ERCOT's South hub from 1 July to 2 September 2019 (Central prevailing
time), day-ahead 30 in every hour and real-time 31 in every interval. carbon_intensity_hourly, eia930:ERCO intensity_demand: 100 kg per MWh
in the hour starting 6 p.m. Central and 401 in every other hour of July; August held only in its first 20 days (480 of 744 hours, under
the 95 percent floor). No warehouse table, no network, no model.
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
END = dt.datetime(2019, 9, 3, 5, tzinfo=dt.timezone.utc)


def write(folder):
    with open(os.path.join(folder, "ercot_all_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23143): ERCOT hub prices, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(variable, ts, v):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": "ercot:HB_SOUTH", "variable": variable, "ts_utc": ts.strftime(Z), "value": str(v), "unit": "USD/MWh",
                      "freq": "PT1H" if variable == "spp_dam" else "PT15M", "market": "ercot", "node": "HB_SOUTH", "source": "made-up",
                      "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")
        t = START
        while t < END:
            row("spp_dam", t, 30.0)
            for k in range(4):
                row("spp_rtm", t + dt.timedelta(minutes=15 * k), 31.0)
            t += dt.timedelta(hours=1)
    with open(os.path.join(folder, "carbon_intensity_hourly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23143): CO2 rates, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write("entity,variable,ts_utc,value,unit,freq,geo,retrieved_at\n")
        t = START
        while t < END:
            lt = t.astimezone(TZ)
            if lt.month == 7 or (lt.month == 8 and lt.day <= 20):
                v = 100.0 if lt.hour == 18 else 401.0
                f.write(f"eia930:ERCO,intensity_demand,{t.strftime(Z)},{v},kgCO2/MWh,PT1H,US-TX,2026-12-15T12:00:00Z\n")
            t += dt.timedelta(hours=1)


class HubCo2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_pa03_wording_in_a_window(self):
        card = self.ask("From 6 p.m. to 9 p.m. Central in July 2019, what did real-time power average at ERCOT's South hub, and how many tons "
                        "of CO2 per MWh did the grid emit on average in those hours?")
        self.assertEqual(card.get("id"), "ercot_hub_price", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["co2_hours"], n["co2_hours_held"]), (93, 93))
        self.assertAlmostEqual(n["co2_kg_mwh_mean"], (100 + 401 + 401) / 3, places=4)
        self.assertTrue(card["subtitle"].endswith(". In those hours ERCOT's grid emitted 0.30 tonnes of CO2 per MWh on average (301 kg, the plain "
                                                  "mean of the 93 hours whose rate is held, of 93)"), card["subtitle"])
        self.assertIn("not the marginal plant's", card["why"])

    def test_emissions_over_a_month_and_under_the_floor(self):
        n = self.ask("What did the day-ahead price at ERCOT's South hub average in July 2019, and what were the grid's CO2 emissions per MWh in "
                     "those hours?")["numbers"]
        self.assertEqual(n["co2_hours"], 744)
        self.assertAlmostEqual(n["co2_kg_mwh_mean"], (31 * 100 + 713 * 401) / 744, places=4)
        card = self.ask("What did the day-ahead price at ERCOT's South hub average in August 2019, and what were the grid's CO2 emissions per "
                        "MWh in those hours?")
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertNotIn("co2_kg_mwh_mean", card["numbers"])
        self.assertTrue(card["subtitle"].endswith(". The CO2 rate is not given: ERCOT's hourly rate is held in 480 of the 744 hours read, under the "
                                                  "95 percent this answer needs, and no missing hour is filled"), card["subtitle"])

    def test_no_co2_asked_is_as_before(self):
        card = self.ask("From 6 p.m. to 9 p.m. Central in July 2019, what did the real-time price average at ERCOT's South hub?")
        self.assertNotIn("co2_hours", card["numbers"])
        self.assertNotIn("CO2", card["subtitle"])


if __name__ == "__main__":
    unittest.main()
