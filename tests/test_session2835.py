"""Session 2835: AST, Latvia's electricity production by type and balance a month.

Energy Research Warehouse (ERW). Tests warehouse/connectors/ast_latvia.py on a workbook built here (made up for the test, not
AST's): the grid columns' leading dash dropped, a blank given no row, the covered-share column not written, a month given twice
keeping the later row and counted; the four balances, a case off counted; no sheet, a header not the sheet's, a month name not
English and a value not a number stopping the run; the sector rule and the holds. No network.

    python -m unittest tests.test_session2835 -v
"""

import io
import os
import sys
import unittest

import openpyxl

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "metadata"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "redivis"))
import ast_latvia as A  # noqa: E402
import build_coverage as B  # noqa: E402
import release_v1 as R  # noqa: E402

DASH = chr(0x2013)
HEAD = (["Year", "Month"] + list(A.TYPES) + ["Total production, including:", DASH + " In transmission grid", DASH + " In distribution grid"]
        + ["Electricity received into the Latvian transmission network", "Electricity transferred from the Latvian transmission grid",
           "Net exchange", "Electricity consumption in Latvia", A.SKIPPED])


def row(year, month, hydro=100.0, total=180.0, net=20.0, cons=200.0, battery=None):
    # hydro, gas, wind, biomass, biogas, solar, battery; total; transmission, distribution; received, transferred; net; consumption; share
    return [year, month, hydro, 50.0, 20.0, 5.0, 3.0, 2.0, battery, total, 150.0, 30.0, 60.0, 40.0, net, cons, 0.9]


def book(rows=None, sheet=A.SHEET, head=HEAD):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet
    ws.append(["Electricity production and consumption balance in Latvia, MWh"])
    ws.append(list(head))
    for r in rows if rows is not None else [row(2025, "August", hydro=90.0, total=170.0, cons=190.0), row(2025, "September"),
                                            row(2025, "August")]:
        ws.append(r)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


class Parse(unittest.TestCase):
    def test_rows(self):
        out, repeats = A.parse(book())
        self.assertEqual(repeats, [("2025-08", ["Electricity consumption in Latvia", "Hydro", "Total production, including:"])])
        self.assertEqual(out[(2025, 8)]["Hydro"], 100.0)                    # the later row kept
        t = A.frame(out, "r", "v")
        self.assertEqual(len(t), 2 * 13)                                     # 6 types (no battery), 7 others, two months
        v = t.set_index(["entity", "variable", "ts_utc"]).value
        self.assertEqual(v[("ast:lv", "generation_transmission_grid", "2025-09-01T00:00:00Z")], 150.0)
        self.assertNotIn("battery", set(t.entity.str.split(":").str[-1]))
        self.assertEqual(A.checks(out), (8, []))

    def test_counted(self):
        out, _ = A.parse(book([row(2026, "March", net=-178.0)]))           # net exchange off from received less transferred
        n, off = A.checks(out)
        self.assertEqual([x[1] for x in off], ["received less transferred against the net exchange",
                                               "production and net exchange against consumption"])

    def test_stops(self):
        for content in (book(sheet="Other"), book(head=HEAD[:-2] + ["Net", "Use", "Share"]), book([row(2025, "Augusts")]),
                        book([row(2025, "August", hydro="n.a.")])):
            with self.assertRaises(RuntimeError):
                A.parse(content)


class Registered(unittest.TestCase):
    def test_sector_and_holds(self):
        self.assertEqual(B.sector_of(A.NAME), "power")
        self.assertIn(A.NAME, R.STORAGE_HELD)
        with open(os.path.join(ROOT, "warehouse", "supabase", "live_set.yaml"), encoding="utf-8") as f:
            self.assertIn(f"  - {A.NAME}" + chr(10), f.read().replace(chr(13) + chr(10), chr(10)))


if __name__ == "__main__":
    unittest.main()
