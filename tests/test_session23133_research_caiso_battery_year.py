"""Chain 910 (session 23133): CAISO's battery fleet over a year (the thirteenth thirty's oc01, "What was the most MW CAISO's batteries
discharged at one time in 2025, and on what day?", given no answer).

Pinned on MADE-UP caiso_fuel_supply_history and caiso_fuel_supply tables written into a temporary folder (every value invented), hours in
Pacific standard time (UTC-8): 2021, every hour 100 MW discharging from 17:00 to 20:59 and 50 MW charging otherwise, but 900 MW at
18:00 on 3 March and again at 18:00 on 9 May (a tie: the earlier hour), and charging 700 MW at 10:00 on 4 April; 2021 from 1 June is in
the newer table, which also holds 31 May 2021 at 0 MW everywhere and so replaces the older table's day. 2020: its first 5 days lacking
(under 99 percent). No warehouse table, no network and no model.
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

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
READ = "2022-01-05T00:00:00Z"


def mw(local):
    if (local.month, local.day, local.hour) in ((3, 3, 18), (5, 9, 18)):
        return 900.0
    if (local.month, local.day, local.hour) == (4, 4, 10):
        return -700.0
    return 100.0 if 17 <= local.hour <= 20 else -50.0


def write(folder):
    files = {}
    for name in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        f = open(os.path.join(folder, name + ".csv"), "w", encoding="utf-8", newline="\n")
        f.write("# MADE UP for a test (chain 910): CAISO supply by fuel, every value invented\n# Retrieved: 20220105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        files[name] = f

    def row(name, local, v):
        r = dict.fromkeys(COLS, "")
        r.update({"entity": "caiso:ISO", "variable": "batteries_mw", "ts_utc": (local + dt.timedelta(hours=8)).strftime("%Y-%m-%dT%H:00:00Z"),
                  "value": str(v), "unit": "MW", "freq": "PT1H", "source": "made-up", "retrieved_at": READ})
        files[name].write(",".join(r[c] for c in COLS) + "\n")
    t = dt.datetime(2020, 1, 6)
    while t < dt.datetime(2022, 1, 1):
        if t < dt.datetime(2021, 6, 1):
            row("caiso_fuel_supply_history", t, mw(t))
        if t >= dt.datetime(2021, 6, 1):
            row("caiso_fuel_supply", t, mw(t))
        elif t >= dt.datetime(2021, 5, 31):
            row("caiso_fuel_supply", t, 0.0)
        t += dt.timedelta(hours=1)
    for f in files.values():
        f.close()


class Fleet(unittest.TestCase):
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

    def test_oc01_wording(self):
        card = self.ask("What was the most MW CAISO's batteries discharged at one time in 2021, and on what day?")
        self.assertEqual(card.get("id"), "caiso_battery_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["hours"], n["max_discharge_mw"], n["max_discharge_hour_utc"], n["max_charge_mw"], n["max_charge_hour_utc"]),
                         (8760, 900.0, "2021-03-04T02:00:00Z", 700.0, "2021-04-04T18:00:00Z"))
        # 364 ordinary days: 4 hours at 100 and 20 at -50, two of the 100s raised to 900; 31 May at 0 (the newer table's day)
        self.assertAlmostEqual(n["discharged_mwh"], 364 * 400 + 2 * 800)
        self.assertAlmostEqual(n["charged_mwh"], 364 * 20 * 50 + 650)
        self.assertTrue(card["subtitle"].startswith("In 2021, CAISO's batteries discharged most in the hour beginning 6 p.m. on 3 March 2021, "
                                                    "900 MW on average over the hour; they charged most in the hour beginning 10 a.m. on 4 April "
                                                    "2021, 700 MW"), card["subtitle"])

    def test_energy_and_charge_lead_when_asked(self):
        self.assertTrue(self.ask("How many MWh did CAISO's battery fleet discharge in 2021?")["subtitle"].startswith(
            "In 2021, CAISO's batteries discharged 0.15 million MWh and charged 0.36 million MWh over all 8,760 hours; they discharged most"))
        self.assertTrue(self.ask("When did California's batteries charge hardest in 2021?")["subtitle"].startswith(
            "In 2021, CAISO's batteries charged most in the hour beginning 10 a.m. on 4 April 2021"))

    def test_a_year_under_99_percent_is_refused_with_the_count(self):
        self.assertIn("the tables hold 8,664 of the 8,784 hours of 2020 of CAISO's battery output, under 99 percent",
                      self.ask("What was the highest output of CAISO's batteries in 2020?").get("refusal") or "")

    def test_ercot_stays_with_its_answer(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            got, _ = engine.pick("What was the highest hourly discharge of ERCOT's batteries in August 2025?")
        self.assertEqual(got.NAME, "ercot_battery_month")


if __name__ == "__main__":
    unittest.main()
