"""Chain 910 (session 23192): the months of a period ranked by a CAISO hub's mean real-time price (the seventeenth thirty's sd03, "During
2025, what was SP15's cheapest month for real-time power on average?", given the year's mean).

Pinned on a MADE-UP copy of iso_hub_prices_history written here: NP15 from 2019-03-01 to 2019-06-01 on California standard time (UTC-8),
real-time each quarter hour at 30 in March, 10 in April and 20 in May, day-ahead each hour at 25. So April is the cheapest month (USD 10, its
2,880 quarter hours), March the dearest (USD 30). No warehouse table, no network and no model.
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
LEVEL = {3: 30.0, 4: 10.0, 5: 20.0}


def write(folder):
    def out(f, var, t, v):
        r = dict.fromkeys(COLS, "")
        r.update({"entity": "caiso:TH_NP15_GEN-APND", "variable": var, "ts_utc": t.strftime("%Y-%m-%dT%H:%M:%SZ"), "value": str(v), "source": "made-up",
                  "retrieved_at": "2026-12-16T02:30:00Z"})
        f.write(",".join(r[c] for c in COLS) + "\n")
    with open(os.path.join(folder, "iso_hub_prices_history.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23192): CAISO hub prices, every value invented\n" + ",".join(COLS) + "\n")
        t = dt.datetime(2019, 3, 1, 8)
        while t < dt.datetime(2019, 6, 1, 8):
            local = t - dt.timedelta(hours=8)
            out(f, "lmp_rtm_15m_mean", t, LEVEL[local.month])
            if t.minute == 0:
                out(f, "lmp_dam", t, 25.0)
            t += dt.timedelta(minutes=15)


class Months(unittest.TestCase):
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

    def test_the_cheapest_month(self):
        card = self.ask("Over March to May 2019, which month was cheapest in real time at NP15?")
        self.assertEqual(card.get("id"), "caiso_hub_rt", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["months"], n["month_low"], n["month_low_usd"], n["month_low_intervals"], n["month_high"], n["month_high_usd"]),
                         (3, "2019-04", 10.0, 2880, "2019-03", 30.0))
        self.assertTrue(card["subtitle"].startswith("Over March to May 2019, the real-time price at CAISO's NP15 hub averaged lowest in April 2019, "
                                                    "USD 10.00 per MWh (the mean of its 2,880 15-minute intervals), and highest in March 2019, USD 30.00"),
                        card["subtitle"])

    def test_the_dearest_leads_when_asked(self):
        sub = self.ask("Over March to May 2019, which month had the highest average real-time price at CAISO's NP15 hub?")["subtitle"]
        self.assertTrue(sub.startswith("Over March to May 2019, the real-time price at CAISO's NP15 hub averaged highest in March 2019, USD 30.00"), sub)

    def test_one_month_is_not_ranked(self):
        self.assertIn("names one month", self.ask("Which month was cheapest in real time at NP15 in April 2019?").get("refusal") or "")

    def test_a_mean_keeps_its_sentence(self):
        sub = self.ask("What did NP15's real-time price average in April 2019, against its day-ahead average that month?")["subtitle"]
        self.assertTrue(sub.startswith("Over April 2019, the real-time price at CAISO's NP15 hub averaged USD 10.00 per MWh, against USD 25.00"), sub)


if __name__ == "__main__":
    unittest.main()
