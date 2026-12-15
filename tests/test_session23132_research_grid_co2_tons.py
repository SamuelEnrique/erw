"""Chain 910 (session 23132): the metric tons of CO2 a grid's power plants emitted over a year (the thirteenth thirty's od03, "How many
million tons of CO2 did the power plants on ERCOT's grid emit in all during 2025?", given no answer).

Pinned on a MADE-UP eia930_all_emissions written into a temporary folder (every value invented): ERCOT 2021 every hour, generated
1,000 t an hour (gas 600, coal 400), consumed 1,010; ERCOT 2020 with its first 20 days lacking (under 95 percent); CAISO 2024 every
hour but the 24 of 2 March, generated 300 (gas 290, other 10), oil in only 100 hours; SPP not held. No warehouse table, no network and
no model.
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

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage,ba".split(",")
READ = "2020-01-05T00:00:00Z"


def hours(year, skip_days=(), first_days_lacking=0):
    t, end = dt.datetime(year, 1, 1), dt.datetime(year + 1, 1, 1)
    out = []
    while t < end:
        if t.strftime("%Y-%m-%d") not in skip_days and (t - dt.datetime(year, 1, 1)).days >= first_days_lacking:
            out.append(t.strftime("%Y-%m-%dT%H:00:00Z"))
        t += dt.timedelta(hours=1)
    return out


def write(folder):
    with open(os.path.join(folder, "eia930_all_emissions.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): EIA-930 CO2, every value invented\n# Retrieved: 20200105T000000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")

        def row(ent, var, ts, v):
            r = dict.fromkeys(COLS, "")
            r.update({"entity": ent, "variable": var, "ts_utc": ts, "value": str(v), "unit": "tCO2", "freq": "PT1H", "source": "made-up",
                      "retrieved_at": READ})
            f.write(",".join(r[c] for c in COLS) + "\n")
        for ts in hours(2021) + hours(2020, first_days_lacking=20):
            for var, v in (("co2_emissions_generated", 1000), ("co2_emissions_consumed", 1010), ("co2_emissions_natural_gas", 600),
                           ("co2_emissions_coal", 400)):
                row("eia930:ERCO", var, ts, v)
        for i, ts in enumerate(hours(2024, skip_days=("2024-03-02",))):
            for var, v in (("co2_emissions_generated", 300), ("co2_emissions_consumed", 400), ("co2_emissions_natural_gas", 290),
                           ("co2_emissions_other", 10)):
                row("eia930:CISO", var, ts, v)
            if i < 100:
                row("eia930:CISO", "co2_emissions_oil", ts, 1)


class Tons(unittest.TestCase):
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

    def test_od03_wording(self):
        card = self.ask("How many million tons of CO2 did the power plants on ERCOT's grid emit in all during 2021?")
        self.assertEqual(card.get("id"), "grid_co2_tons", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["ERCOT_hours"], n["ERCOT_generated_t"], n["ERCOT_natural_gas_t"], n["ERCOT_coal_t"], n["ERCOT_consumed_t"]),
                         (8760, 8760000, 5256000, 3504000, 8847600))
        self.assertTrue(card["subtitle"].startswith("In 2021, ERCOT's power plants emitted an estimated 8.8 million metric tons of CO2 over all "
                                                    "8,760 hours: natural gas 5.3 million, coal 3.5 million"), card["subtitle"])
        self.assertNotIn("caution", card["subtitle"])

    def test_a_day_lacking_is_named_and_not_filled_and_a_fuel_in_fewer_hours_is_said(self):
        card = self.ask("How many metric tons of CO2 did California's power plants emit in total in 2024?")
        n = card["numbers"]
        self.assertEqual((n["CAISO_hours"], n["CAISO_generated_t"]), (8760, 8760 * 300))      # 2024 is a leap year: 8,784 less 24
        self.assertIn("CAISO lacks 24 hours, on 2 March; they are not filled", card["why"])
        self.assertIn("Not split out for CAISO, as EIA gives them in fewer hours than the total: oil (100 hours).", card["why"])
        self.assertNotIn("CAISO_oil_t", n)
        self.assertIn("CAISO's CO2 for its gas plants carries a caution, given below", card["subtitle"])
        self.assertIn("8,760 of the CAISO hours read here lie in that stretch", card["why"])

    def test_a_year_under_95_percent_and_two_years_are_refused_by_name(self):
        self.assertIn("ERCOT holds 8,304 of the 8,784 hours of 2020, under 95 percent",
                      self.ask("How many tons of CO2 did ERCOT's power plants emit in 2020?").get("refusal") or "")
        self.assertIn("this answer reads one calendar year",
                      self.ask("How many tons of CO2 did ERCOT's power plants emit in 2021 against 2020?").get("refusal") or "")

    def test_no_year_reads_the_latest_past_year_held(self):
        n = self.ask("How many million tons of CO2 did ERCOT's power plants emit in all?")["numbers"]
        self.assertEqual(n["ERCOT_hours"], 8760)

    def test_the_rate_stays_with_the_rate_answer(self):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}):
            got, _ = engine.pick("How many kilograms of CO2 per MWh did ERCOT's grid emit on average in 2025, against CAISO's?")
        self.assertEqual(got.NAME, "grid_co2_rate")


if __name__ == "__main__":
    unittest.main()
