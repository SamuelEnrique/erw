"""Session 2834: SEPS, Slovakia's gross electricity production, consumption and balance a year, 1983 to 2019.

Energy Research Warehouse (ERW). Tests warehouse/connectors/seps_slovakia.py on a workbook built here (made up for the test, not
SEPS's): GWh written as MWh, the balance compared with consumption less production and a year off counted; a title or header not
the workbook's, a year not a year, a value not a number and a year given twice stopping the run; the sector rule and the holds.
No network.

    python -m unittest tests.test_session2834 -v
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
import seps_slovakia as A  # noqa: E402
import build_coverage as B  # noqa: E402
import release_v1 as R  # noqa: E402


def book(rows=None, title="Brutto  Elekctricity  Production  and  Consumption  of  Slovakia  /GWh/",
         head=("Year", "Production", "Consumption", "Export (-) Import (+)")):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["BRUTTO  VYROBA  A  SPOTREBA  ELEKTRINY  SLOVENSKA  /GWh/"])
    ws.append([title])
    ws.append(["Rok", "Vyroba", "Spotreba", "Saldo (Balance)"])
    ws.append(list(head))
    for r in rows if rows is not None else [(1983, 19594, 24706, 5112), (1999, 27893, 27850, -43)]:
        ws.append(list(r))
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


class Parse(unittest.TestCase):
    def test_rows(self):
        out = A.parse(book())
        self.assertEqual(out[1999], [27893.0, 27850.0, -43.0])
        t = A.frame(out, "r", "v")
        self.assertEqual(len(t), 6)
        x = t[(t.variable == "net_imports") & (t.ts_utc == "1999-01-01T00:00:00Z")]
        self.assertEqual((x.value.iloc[0], x.unit.iloc[0]), (-43000.0, "MWh"))
        self.assertEqual(A.checks(out), [])

    def test_counted(self):
        self.assertEqual(A.checks(A.parse(book([(1983, 19594, 24706, 5000)]))), [(1983, 112.0)])

    def test_stops(self):
        for content in (book(title="Something else"), book(head=("Year", "Output", "Use", "Net")), book([("1983a", 1, 2, 1)]),
                        book([(1983, "n.a.", 2, 1)]), book([(1983, 1, 2, 1), (1983, 1, 2, 1)])):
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
