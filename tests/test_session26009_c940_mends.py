"""Chain 940 (session 26009): the sixth round of mends to runs/c925/large_load_rows.py, from the third eye read of
Part A (runs/c940/eye4/, seed 9404). Each case is a real sentence of an SEC filing in runs/c925/extract/, found by a few
of its words; the row the reader must make of it was read by hand. No request, no model, nothing written."""
import importlib.util
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_c940d", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()


def find(slug, needle, filed=None):
    for ln in open(os.path.join(C925, "extract", slug + ".jsonl"), encoding="utf-8"):
        rec = json.loads(ln)
        if needle in rec["sentence"] and (filed is None or rec["filed"] == filed):
            return rec
    raise AssertionError(f"{slug}: no sentence holds {needle!r}")


def read(rec):
    out, skipped = R.rows_of(rec, OPS, UL, PAR)
    rows = {}
    for r in out:
        rows.setdefault(r["x_value_as_written"], r)
    return rows, {s["figure"]: s["why"] for s in skipped}


class TestStages(unittest.TestCase):
    def test_under_agreement_words(self):
        r, _ = read(find("firstenergy", "Over 7GWs of projected data center demand through 2033, with over 2GWs", filed="2024-11-08"))  # eye4 K16
        self.assertEqual(r["2"]["status"], "under agreement")
        self.assertTrue(r["7"]["x_measure_words"].startswith("(a total; the parts given beside it are rows of their own)"))
        r, _ = read(find("aep", "With 15 gigawatts (GW) of new load commitments signed", filed="2026-10-28"))  # eye4 K27
        self.assertEqual(r["15"]["status"], "under agreement")
        r, _ = read(find("tep", "we reached an agreement to serve a data center campus", filed="2025-08-01"))  # eye4 K52
        self.assertEqual(r["300"]["status"], "under agreement")

    def test_next_bullet_with_a_figure_is_another_item(self):  # FirstEnergy's slides of 8 November 2024 (eye4 K22)
        r, _ = read(find("firstenergy", "2024 Data Center Peak load 160MW+", filed="2024-11-08"))
        self.assertNotEqual(r["160"]["status"], "in study")


class TestNotLoad(unittest.TestCase):
    def test_slide_axis_peaks(self):  # CenterPoint's investor update of 29 September 2025 (eye4 K15)
        _, s = read(find("centerpoint", "~21GW ~31GW ~42GW - 10 20 30 40 50 60 Current Peak Load", filed="2025-09-29"))
        self.assertEqual({s[f] for f in ("~21GW", "~31GW", "~42GW") if f in s} | {s.get("21GW"), s.get("31GW"), s.get("42GW")} - {None},
                         {"a peak, not large load"})

    def test_system_peak_of(self):  # Sempra's 10-Q of 5 November 2026 (eye4 K32)
        _, s = read(find("sempra", "an increase from Oncor's prior system peak of 31.4 GW", filed="2026-11-05"))
        self.assertEqual(s["31.4 GW"], "a peak, not large load")

    def test_customers_of_less_than(self):  # IDACORP's 10-K of 15 February 2024 (eye4 K45)
        _, s = read(find("idacorp", "speculative high-density load customers of less than 20 MW", filed="2024-02-15"))
        self.assertEqual(s["20 MW"], "a threshold, not load")

    def test_reduced_by_is_a_change(self):  # Portland's slides of 26 July 2024 (eye4 K21)
        _, s = read(find("portland", "reduced electricity demand by ~109 MW", filed="2024-07-26"))
        self.assertEqual(s["109 MW"], "a change from an earlier figure")

    def test_first_of_a_range_shares_the_reason(self):  # CenterPoint's release of 23 April 2026 (eye4 K9)
        _, s = read(find("centerpoint", "large 27 megawatt", filed="2026-04-23"))
        self.assertTrue(s["27 megawatt"].startswith("not load"))


class TestKindAndWhose(unittest.TestCase):
    def test_data_centers_and_other_large_load(self):  # Southern's 10-Q of 30 July 2026 (eye4 K23)
        r, _ = read(find("southern", "have contracts with new data centers and other large load customers covering approximately 11", filed="2026-07-30"))
        self.assertTrue(r["11"]["x_load_kind"].startswith("data centers and other load"))

    def test_slide_words_are_not_another_body(self):  # Sempra's slides of 5 November 2026 (eye4 K31)
        r, _ = read(find("sempra", "Base Load Base Load Expected Batch Zero Interconnection", filed="2026-11-05"))
        self.assertEqual({x["x_whose"] for x in r.values()}, {"the company's"})

    def test_merger_slide_footer_is_another_body(self):  # Dominion's 8-K of 18 May 2026 (eye4 K25): "whose" is read from
        # the sentence, and the merger slide's footer names the combined company, so Dominion VA's own parts are marked too
        r, _ = read(find("dominion", "29.5 GW under Substation Engineering Letter of Authorization", filed="2026-05-18"))
        # session 26023 (mend 45): "whose" is now read from the figure's own clause, so Dominion VA's own 29.5 GW is its own
        self.assertEqual(r["29.5"]["x_whose"], "the company's")


if __name__ == "__main__":
    unittest.main()
