"""Chain 910 (session 23170): the share of a grid's available wind or solar output curtailed over a period (the fifteenth thirty's qd01, "What
share of CAISO's solar output was curtailed from March to May 2025?", taken by no answer).

On a MADE-UP iso_curtailment_monthly written here, 2019: CAISO's curtailed solar 300, 100 and 0 MWh in March, April and May, its solar output
2,700, 900 and 1,000 (no output held for June); so March to May curtailed 400 of 400 + 4,600 available, 8.0 percent (8.7 of the produced alone),
March the highest at 10.0 (April ties it, and the earliest of a tie is named). The Southwest Power Pool's share variables: 10 MWh curtailed and 90 produced in every month of the first half. No
warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage".split(",")
ROWS = ([("caiso:ISO", "curtailed_solar_mwh", m, v) for m, v in ((3, 300), (4, 100), (5, 0), (6, 50))]
        + [("caiso:ISO", "solar_generation_mwh", m, v) for m, v in ((3, 2700), (4, 900), (5, 1000))]
        + [("spp:SPP", var, m, v) for m in range(1, 7) for var, v in (("share_curtailed_mwh", 10), ("share_output_mwh", 90))])


def write(folder):
    with open(os.path.join(folder, "iso_curtailment_monthly.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23170): monthly curtailment, every value invented\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for ent, var, m, v in ROWS:
            r = dict.fromkeys(COLS, "")
            r.update({"entity": ent, "variable": var, "ts_utc": f"2019-{m:02d}-01T00:00:00Z", "value": str(float(v)), "unit": "MWh", "freq": "P1M",
                      "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")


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

    def test_qd01_wording(self):
        card = self.ask("What share of CAISO's solar output was curtailed from March to May 2019?")
        self.assertEqual(card.get("id"), "curtailment_share", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["months"], n["curtailed_mwh"], n["output_mwh"], n["share_pct"], n["top_month"], n["top_month_share_pct"]),
                         (3, 400.0, 4600.0, 8.0, "2019-03", 10.0))
        self.assertAlmostEqual(n["share_of_output_pct"], 400 / 4600 * 100, places=5)
        self.assertTrue(card["subtitle"].startswith("CAISO curtailed 8.0% of its available solar output over March to May 2019"), card["subtitle"])

    def test_spp_together_and_a_half(self):
        n = self.ask("What percent of SPP's wind and solar output was curtailed in the first half of 2019?")["numbers"]
        self.assertEqual((n["months"], n["share_pct"]), (6, 10.0))

    def test_what_is_refused_by_name(self):
        for q, said in (("What share of CAISO's solar output was curtailed from April to June 2019?", "not for June 2019"),
                        ("What share of SPP's wind output was curtailed in the first half of 2019?", "for wind and solar together"),
                        ("What share of ERCOT's solar output was curtailed in 2019?", "ERCOT's curtailment is not held")):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "research_refusal", q)
            self.assertIn(said, card["refusal"], q)


if __name__ == "__main__":
    unittest.main()
