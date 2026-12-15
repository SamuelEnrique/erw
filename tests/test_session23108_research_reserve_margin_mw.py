"""Chain 910 (session 23108): the MW ERCOT's capacity report counts against its firm peak load (the twelfth thirty's nf04, "How many MW of
firm resources did ERCOT's latest capacity report count against its summer 2026 peak forecast?", refused as a forecast).

The word "forecast" alone is the same reason as a year to come, and is lifted the same way: when the answer the question takes reads a
report that published the figure (PUBLISHED_AHEAD, the reserve margin answer). "Next summer", "will" and "predict" stay refused, and a forecast
asked of an answer that reads no report (a hub's price) stays refused (a year to come is read by chain 840's older rule, "predict" or not). Pinned on a MADE-UP copy of ercot_cdr_reserve_margins written here:
a report posted 1 December 2028 with summers 2029 (110,000 MW against 100,000, 10.0%) and 2030 (120,000 against 100,000, 20.0%), and an
older report posted 1 June 2028 that must not be read. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage,x_hour,x_report".split(",")


def write(folder):
    with open(os.path.join(folder, "ercot_cdr_reserve_margins.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23108): ERCOT CDR\n# Retrieved: 20261215T120000Z (UTC) by a test\n")
        f.write(",".join(COLS) + "\n")
        for vintage, report, years in (("2028-12-01", "made-up-december.xlsx", ((2029, 110000.0, 100000.0), (2030, 120000.0, 100000.0))),
                                       ("2028-06-01", "made-up-june.xlsx", ((2029, 90000.0, 100000.0),))):
            for year, cap, load in years:
                for hour, h in (("peak_load", 17), ("peak_net_load", 21)):
                    for var, v in (("total_capacity", cap), ("firm_peak_load", load), ("reserve_margin", (cap - load) / load * 100)):
                        r = dict.fromkeys(COLS, "")
                        r.update({"entity": f"ercot_cdr:summer:{hour}", "variable": var, "ts_utc": f"{year}-06-01T00:00:00Z", "value": str(v),
                                  "unit": "MW" if var != "reserve_margin" else "pct", "node": f'"Summer {year}, {hour.replace("_", " ")} hour {h}"',
                                  "source": "made-up", "retrieved_at": "2026-12-15T12:00:00Z", "vintage": vintage + "T00:00:00Z", "x_hour": str(h),
                                  "x_report": report})
                        f.write(",".join(r[c] for c in COLS) + "\n")


class TheReport(unittest.TestCase):
    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_nf04_the_mw_counted_against_the_peak_forecast(self):
        card = self.ask("How many MW of firm resources did ERCOT's latest capacity report count against its summer 2029 peak forecast?")
        self.assertEqual(card.get("id"), "ercot_reserve_margin", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "ERCOT's Capacity, Demand and Reserves report posted 1 December 2028, the latest the warehouse holds, counts "
                                           "110,000 MW of capacity for summer 2029 at the peak load hour against a firm peak load of 100,000 MW, a "
                                           "planning reserve margin of 10.0%; the report counts no firm resources apart: its total holds wind, solar "
                                           "and storage at the MW it credits them at that hour")

    def test_the_margin_asked_reads_as_before(self):
        card = self.ask("What planning reserve margin does ERCOT's latest Capacity, Demand and Reserves report give for summer 2030?")
        self.assertTrue(card["subtitle"].startswith("ERCOT's Capacity, Demand and Reserves report posted 1 December 2028, the latest the warehouse "
                                                    "holds, gives a planning reserve margin of 20.0% for summer 2030"), card["subtitle"])

    def test_a_forecast_still_refused_where_no_report_published_it(self):
        for q in ("What is ERCOT's load forecast for next summer?", "Can you predict ERCOT's reserve margin forecast for summer 2026?",
                  "What is the forecast day-ahead price at ERCOT's North hub for 2026?"):
            card = self.ask(q)
            self.assertIn("not forecasts", card.get("refusal") or "", q)


if __name__ == "__main__":
    unittest.main()
