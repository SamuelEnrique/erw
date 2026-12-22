"""Session 30005 (chain 970; the owner's ruling of 21 December 2026, number 3 of docs/reviews/rulings-2026-12-17.md): the
megawatts of a request on Alberta's list are the sum of its phases where a copy gives them side by side. The workbook here
is made for the test."""

import datetime as dt
import importlib.util
import os
import tempfile
import unittest

import openpyxl

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
spec = importlib.util.spec_from_file_location("llw_30005", os.path.join(ROOT, "warehouse", "connectors", "large_load_waits.py"))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
HEAD = ["Status", "Project Name", "Planning Area", "MW Type", "Stage", "Applied On", "EN1 DTS MW", "EN1 ISD", "EN2 DTS MW", "EN2 ISD", "EN3 DTS MW"]


class Phases(unittest.TestCase):
    def test_the_sum_and_what_is_never_made_up(self):
        self.assertEqual(W.phases_sum([75, 150, 175]), "400")
        self.assertEqual(W.phases_sum([75, None, None]), "75")
        self.assertEqual(W.phases_sum([0.1, 0.2, ""]), "0.3")
        self.assertEqual(W.phases_sum([-30, 10, None]), "-20")
        self.assertEqual(W.phases_sum(["TBD", 150, None]), "TBD")
        self.assertEqual(W.phases_sum([None, 150, None]), "")

    def test_a_copy_with_phases_and_one_without(self):
        def read(head, row):
            wb = openpyxl.Workbook()
            wb.active.append(head)
            wb.active.append(row)
            with tempfile.TemporaryDirectory() as d:
                path = os.path.join(d, "list.xlsx")
                wb.save(path)
                wb.close()
                return W.read_aeso(path)[0]
        row = ["Active", "P1234 Test Load", "1", "Data Load", 3, dt.datetime(2025, 5, 1), 75, None, 150, None, 175]
        self.assertEqual([r["mw"] for r in read(HEAD, row)], ["400"])
        self.assertEqual([r["mw"] for r in read(HEAD[:8], row[:8])], ["75"])


if __name__ == "__main__":
    unittest.main()
