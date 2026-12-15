"""Chain 910 (session 23156): CAISO's batteries as a share of its load in one clock hour (the fourteenth thirty's pd01, "In the summer of
2025, what share of CAISO's load did batteries supply in the hour beginning 7 p.m., on average?", given no answer).

Pinned on MADE-UP caiso_fuel_supply_history, caiso_fuel_supply and caiso_area_load_hourly tables written into a temporary folder (every value
invented) for June to August 2021: in the hour beginning 7 p.m. Pacific daylight time (02:00 UTC the next day), the batteries give 2,000 MW
and the load is 40,000 MW (5%) on every day but 10 July, when they give 4,000 MW of a 20,000 MW load (20%), and 20 August, when they charge
1,000 MW (a share of -2.5%); every other hour gives 0 MW of a 10,000 MW load, so an hour read on the standard clock (6 p.m., 01:00 UTC)
would give 0%. The mean of the 92 daily shares is (90 x 5 + 20 - 2.5) / 92; the ratio is the summed MW over the summed load. No warehouse
table, no network and no model.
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


def figures(utc):
    local = utc - dt.timedelta(hours=7)      # daylight time all summer
    if local.hour != 19:
        return 0.0, 10000.0
    if (local.month, local.day) == (7, 10):
        return 4000.0, 20000.0
    if (local.month, local.day) == (8, 20):
        return -1000.0, 40000.0
    return 2000.0, 40000.0


def write(folder):
    head = "# MADE UP for a test (chain 910, session 23156), every value invented\n# Retrieved: 20220105T000000Z (UTC) by a test\n"
    out = {n: open(os.path.join(folder, n + ".csv"), "w", encoding="utf-8", newline="\n")
           for n in ("caiso_fuel_supply_history", "caiso_fuel_supply", "caiso_area_load_hourly")}
    for f in out.values():
        f.write(head + ",".join(COLS) + "\n")

    def row(name, entity, variable, ts, v):
        r = dict.fromkeys(COLS, "")
        r.update({"entity": entity, "variable": variable, "ts_utc": ts, "value": str(v), "unit": "MW", "freq": "PT1H", "source": "made-up",
                  "retrieved_at": READ})
        out[name].write(",".join(r[c] for c in COLS) + "\n")
    t = dt.datetime(2021, 5, 31, 12)
    while t < dt.datetime(2021, 9, 2):
        b, ld = figures(t)
        ts = t.strftime("%Y-%m-%dT%H:00:00Z")
        row("caiso_fuel_supply", "caiso:ISO", "batteries_mw", ts, b)
        row("caiso_area_load_hourly", "caiso:system", "load", ts, ld)
        row("caiso_area_load_hourly", "caiso:PGE-TAC", "load", ts, ld / 2)
        t += dt.timedelta(hours=1)
    for f in out.values():
        f.close()


class Share(unittest.TestCase):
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

    def test_pd01_wording_on_the_wall_clock(self):
        card = self.ask("In the summer of 2021, what share of CAISO's load did batteries supply in the hour beginning 7 p.m., on average?")
        self.assertEqual(card.get("id"), "caiso_battery_year", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual(n["days"], 92)
        self.assertAlmostEqual(n["mean_share_pct"], (90 * 5 + 20 - 2.5) / 92, places=5)
        self.assertAlmostEqual(n["ratio_share_pct"], (90 * 2000 + 4000 - 1000) / (91 * 40000 + 20000) * 100, places=5)
        self.assertEqual((n["high_day"], n["high_share_pct"], n["low_day"], n["low_share_pct"]), ("2021-07-10", 20.0, "2021-08-20", -2.5))
        self.assertEqual(n["charging_days"], 1)
        self.assertNotIn("max_discharge_mw", n)
        self.assertIn("supplied on average 5.", card["subtitle"])
        self.assertIn("on 1 days the fleet was charging", card["subtitle"])
        self.assertIn("different CAISO sources", card["why"])

    def test_the_hour_ending_is_the_hour_before(self):
        a = self.ask("In the summer of 2021, what share of CAISO's load did batteries supply in the hour ending 8 p.m., on average?")["numbers"]
        self.assertEqual(a["days"], 92)
        self.assertAlmostEqual(a["mean_share_pct"], (90 * 5 + 20 - 2.5) / 92, places=5)

    def test_what_is_refused(self):
        for q, said in (("In the summer of 2021, what share of CAISO's load did batteries supply between 6 p.m. and 9 p.m.?", "more than one clock hour"),
                        ("In the summer of 2021, what share of CAISO's load did batteries supply, on average?", "no clock hour"),
                        ("In the summer of 2020, what share of CAISO's load did batteries supply at 7 p.m.?", "under 99 percent"),
                        ("How much load did CAISO's batteries supply at 7 p.m. in 2021?", "asks for CAISO's load")):
            self.assertIn(said, self.ask(q).get("refusal") or "", q)


if __name__ == "__main__":
    unittest.main()
