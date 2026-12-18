"""Chain 940 (session 26007): the fourth round of mends to runs/c925/large_load_rows.py, from the second eye read of
Part A (runs/c940/eye2/, seed 9402). Each case is a real sentence of an SEC filing in runs/c925/extract/, found by a few
of its words; the row the reader must make of it was read by hand. No request, no model, nothing written."""
import importlib.util
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_c940b", os.path.join(C925, "large_load_rows.py"))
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


class TestPeaks(unittest.TestCase):
    def test_a_slide_row_of_peaks(self):  # CenterPoint's slides of 23 October 2025 (eye2 K31)
        r, s = read(find("centerpoint", "~21GW ~31GW ~42GW Current Peak Load", filed="2025-10-23"))
        self.assertEqual({s[f] for f in ("21GW", "31GW", "42GW")}, {"a peak, not large load"})
        self.assertEqual(r["60"]["status"], "asked")  # the interconnection requests beside them stay

    def test_peak_load_then_forecast_year(self):  # CenterPoint's slides of 20 February 2025 (eye2 K22)
        _, s = read(find("centerpoint", "Current Peak Load ~21GW 2024 2031E ~31GW", filed="2025-02-20"))
        self.assertEqual((s["21GW"], s["31GW"]), ("a peak, not large load", "a peak, not large load"))

    def test_peak_system_demand_of(self):  # CenterPoint's release of 28 July 2026 (eye2 K58)
        r, s = read(find("centerpoint", "from our current Houston Electric peak system demand of 21 gigawatts", filed="2026-07-28"))
        self.assertEqual(s["21 gigawatts"], "a peak, not large load")
        self.assertIn("14", r)

    def test_peak_demand_is(self):  # Sempra's slides of 3 March 2025 (eye2 K25)
        _, s = read(find("sempra", "Oncor's current peak demand is 31 GW", filed="2025-03-03"))
        self.assertEqual(s["31 GW"], "a peak, not large load")


class TestNotLoad(unittest.TestCase):
    def test_resources_and_ownership(self):
        _, s = read(find("aes", "we added an incremental 3.7 GW to our backlog of contracted projects"))  # eye2 K44
        self.assertIn("3.7 GW", s)
        _, s = read(find("dte", "42 MW combined heat and power project"))  # eye2 K10
        self.assertIn("42 MW", s)
        _, s = read(find("centerpoint", "to 32 MW temporary emergency electric energy facilities", filed="2026-07-28"))  # eye2 K39
        self.assertIn("32 MW", s)
        _, s = read(find("coned", "20 MW of fast-charging capacity"))  # eye2 K1
        self.assertIn("20 MW", s)
        _, s = read(find("northwestern", "Avista and Puget's 592 MW of additional Colstrip capacity"))  # eye2 K34
        self.assertIn("592 MW", s)
        _, s = read(find("brighthorizon", "Battery storage for Colorado emission reduction requirements (50 MW in 2027)"))  # eye2 K55
        self.assertIn("50 MW", s)

    def test_extra_large_projects_threshold(self):  # APS's 10-Q of 2 May 2024 (eye2 K30)
        _, s = read(find("pinnacle", "future extra-large projects of over 25 MW", filed="2024-05-02"))
        self.assertEqual(s["25 MW"], "a threshold, not load")


class TestStagesAndDates(unittest.TestCase):
    def test_negotiations_are_asked(self):  # DTE's slides of 5 December 2025 (eye2 K20)
        r, _ = read(find("dte", "Executed 1.4 GW data center agreement with an additional ~3 GW in late- stage negotiations", filed="2025-12-05"))
        self.assertEqual((r["1.4"]["status"], r["3"]["status"]), ("under agreement", "asked"))

    def test_energized_by_a_later_year_is_not_in_service(self):  # CenterPoint's slides of 23 April 2026 (eye2 K52)
        r, _ = read(find("centerpoint", "~4.2GWs Energized in 2029+", filed="2026-04-23"))
        self.assertNotEqual(r["4.2"]["status"], "in service")

    def test_dates_of_other_things(self):
        r, _ = read(find("dte", "Targeting to close first large data center deal by year-end 2025"))  # eye2 K24
        self.assertEqual(r["3"]["x_service_date_words"], "")
        r, _ = read(find("wec", "Not currently included in 2025-2029 capital plan", filed="2025-06-25"))  # eye2 K47
        self.assertEqual(r["3.5"]["x_service_date_words"], "")
        r, _ = read(find("dominion", "over 8,500MW (not shown) of requests for detailed engineering"))  # eye2 K13
        self.assertEqual(r["8,500"]["x_service_date_words"], "")


if __name__ == "__main__":
    unittest.main()
