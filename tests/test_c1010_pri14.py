"""Chain 1010, item PRI-14: the congestion cross-check sets SPP's limits beside the monitor's own average shadow prices.

Energy Research Warehouse (ERW). The method note said SPP's market monitor "names the most congested flowgates in
order: OSAWEBCLESOO, TMP128_29363, TMP563_26603, TMP266_27514", that they rank 1, 2, 7 and 12 here, and that "the
monitor ranks by congestion rent, which weighs the flow", so equal ranks were not expected. The monitor's Figure 5-5 is
"Congestion by shadow price, top 10 constraints", its third is TMP336_31246, and its text prints average day-ahead
shadow prices that this table reproduces: 63.24, 55 and 38 USD per MWh for OSAWEBCLESOO, TMP128_29363 and TMP311_30771
against 63.25, 55.40 and 38.25 here (the owner's list, chain 1010, PRI-14).

  1. the three figures here, worked out from the page file's 2025 sums over 8,760 hours;
  2. the cross-check file: SPP's ten rows in the monitor's order, the third TMP336_31246, the three printed averages
     beside this table's;
  3. the script's order list and the note's words, with the monitor's document; the wrong order and the wrong reason gone.

    python -m unittest tests.test_c1010_pri14 -v
"""

import csv
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EM = chr(0x2014)
ORDER = ["OSAWEBCLESOO", "TMP128_29363", "TMP336_31246", "EDWXFR87CRAI", "TMP311_30771", "TMP270_23432", "FORTIEHANWAH",
         "TMP743_31320", "TMP563_26603", "TMP266_27514"]
PAIRS = {"OSAWEBCLESOO": ("63.24", "63.25"), "TMP128_29363": ("55", "55.40"), "TMP311_30771": ("38", "38.25")}
URL = "https://www.spp.org/documents/76798/2025_annual_state_of_the_market_report.pdf"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFiguresHere(unittest.TestCase):
    def test_the_three_averages_from_the_page_file(self):
        O = json.loads(src("site", "data", "conditions", "congestion.json"))["constraints"]["spp"]
        self.assertEqual(O["days_held"]["2025"], 365)
        by = {}
        for k, c in O["constraints"].items():
            name = k.split(":", 1)[1].split("|")[0]
            if name in PAIRS and "2025" in c["by_year"]:
                by[name] = by.get(name, 0.0) + c["by_year"]["2025"]["cost"]
        for name, (_, here) in PAIRS.items():
            self.assertEqual(f"{by[name] / 8760:.2f}", here, name)


class TheCrossCheckFile(unittest.TestCase):
    def rows(self):
        with open(os.path.join(ROOT, "replication", "congestion", "crosscheck.csv"), encoding="utf-8", newline="") as f:
            return [r for r in csv.DictReader(f) if r["operator"] == "SPP"]

    def test_the_monitors_ten_in_its_order(self):
        rows = self.rows()
        self.assertEqual([r["constraint"] for r in rows], ORDER)
        self.assertEqual(rows[2]["constraint"], "TMP336_31246")
        for i, r in enumerate(rows):
            self.assertIn(f"rank {i + 1} of the top 10 constraints by shadow price", r["monitor_figure"])
            self.assertIn(URL, r["monitor_source"])
            self.assertIn("Figure 5-5", r["monitor_source"])

    def test_the_three_printed_averages_beside_this_tables(self):
        by = {r["constraint"]: r for r in self.rows()}
        for name, (monitor, here) in PAIRS.items():
            self.assertIn(f"average day-ahead shadow price {monitor} USD/MWh", by[name]["monitor_figure"], name)
            self.assertIn(f"average day-ahead shadow price {here} USD/MWh", by[name]["warehouse_figure"], name)
        for name in ORDER:                          # every row carries this table's own average, the monitor's only where printed
            self.assertRegex(by[name]["warehouse_figure"], r"average day-ahead shadow price \d+\.\d\d USD/MWh over 8,760 hours", name)
            if name not in PAIRS:
                self.assertNotIn("average day-ahead shadow price", by[name]["monitor_figure"], name)

    def test_caiso_rows_did_not_move(self):
        with open(os.path.join(ROOT, "replication", "congestion", "crosscheck.csv"), encoding="utf-8", newline="") as f:
            caiso = [r for r in csv.DictReader(f) if r["operator"] == "CAISO"]
        self.assertEqual(len(caiso), 25)
        self.assertEqual((caiso[0]["constraint"], caiso[0]["monitor_figure"], caiso[0]["warehouse_figure"]),
                         ("30750_MOSSLD_230_30797_LASAGUIL_230_BR_1_1", "23.8% of hours", "24.3% of hours (2132 hours)"))


class TheScriptAndTheNote(unittest.TestCase):
    def test_the_scripts_order_list(self):
        sys.path.insert(0, os.path.join(ROOT, "replication", "congestion"))
        import crosscheck as cc
        self.assertEqual(list(cc.SPP_ORDER), ORDER)
        self.assertEqual({k: v[0] for k, v in cc.SPP_MONITOR_AVERAGE.items()}, {k: v[0] for k, v in PAIRS.items()})
        s = src("replication", "congestion", "crosscheck.py")
        self.assertNotIn("the monitor ranks by", s)
        self.assertNotIn("congestion rent", s)

    def test_the_note(self):
        n = src("docs", "methods", "grid_congestion.md")
        self.assertIn("63.24, 55 and 38 USD per MWh for OSAWEBCLESOO, TMP128_29363 and TMP311_30771, against 63.25, 55.40 and 38.25 here", n)
        self.assertIn("OSAWEBCLESOO, TMP128_29363, TMP336_31246, EDWXFR87CRAI, TMP311_30771", n)
        self.assertIn(URL, n)
        self.assertNotIn("OSAWEBCLESOO, TMP128_29363, TMP563_26603, TMP266_27514", n)
        self.assertNotIn("The monitor ranks by congestion rent", n)

    def test_no_em_dash(self):
        for p in (("replication", "congestion", "crosscheck.py"), ("replication", "congestion", "crosscheck.csv"),
                  ("docs", "methods", "grid_congestion.md"), ("tests", "test_c1010_pri14.py")):
            self.assertNotIn(EM, src(*p), "/".join(p))


if __name__ == "__main__":
    unittest.main()
