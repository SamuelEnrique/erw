"""Chain 940 (session 26008): the fifth round of mends to runs/c925/large_load_rows.py, from the third eye read of
Part A (runs/c940/eye3/, seed 9403). Each case is a real sentence of an SEC filing in runs/c925/extract/, found by a few
of its words; the row the reader must make of it was read by hand. No request, no model, nothing written."""
import importlib.util
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_c940c", os.path.join(C925, "large_load_rows.py"))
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


class TestUnderAgreement(unittest.TestCase):
    def test_agreements_signed(self):  # AEP's release of 5 May 2026 (eye3 K6)
        r, _ = read(find("aep", "Following 7 gigawatts (GW) of new load agreements signed during the first quarter", filed="2026-05-05"))
        self.assertEqual(r["7"]["status"], "under agreement")

    def test_large_load_contracts(self):  # Southern's 10-Q of 30 July 2026 (eye3 K33)
        r, _ = read(find("southern", "Large Load Contracts totaling approximately 13 gigawatts", filed="2026-07-30"))
        self.assertEqual(r["13"]["status"], "under agreement")

    def test_backed_by_customer_agreements(self):  # AEP's slides of 29 October 2025 (eye3 K40)
        r, _ = read(find("aep", "supported by 28 GW of new load backed by customer agreements", filed="2025-10-29"))
        self.assertEqual(r["28"]["status"], "under agreement")

    def test_contract_submitted_for_approval(self):  # DTE's slides of 28 September 2026 (eye3 K11)
        r, _ = read(find("dte", "1 GW Google data center contract submitted to MPSC for approval", filed="2026-09-28"))
        self.assertEqual(r["1"]["status"], "under agreement")

    def test_expected_to_be_contracted_is_not(self):  # FirstEnergy's slides of 28 July 2026 (eye3 K53)
        r, _ = read(find("firstenergy", "expect 1.5 GW to be contracted in the next two weeks", filed="2026-07-28"))
        self.assertEqual(r["1.5"]["status"], "asked")


class TestThresholds(unittest.TestCase):
    def test_customers_using_or_more(self):  # WEC's 10-Q of 1 August 2025 (eye3 K3)
        _, s = read(find("wec", "VLCs (new customers using 500 MWs or more", filed="2025-08-01"))
        self.assertEqual(s["500 MWs"], "a threshold, not load")

    def test_requests_of_plus(self):  # FirstEnergy's slides of 8 November 2024 (eye3 K24)
        _, s = read(find("firstenergy", "Load study requests of 500MW+", filed="2024-11-08"))
        self.assertEqual(s["500MW"], "a threshold, not load")


class TestNotLoadAndLoad(unittest.TestCase):
    def test_generation_developer(self):
        _, s = read(find("nextera", "will have over 10.5 GW serving technology and data center customers"))  # eye3 K44
        self.assertIn("10.5 GW", s)
        _, s = read(find("nextera", "more than 1,600 MW of new projects placed into service", filed="2024-07-24"))  # eye3 K1
        self.assertIn("1,600 MW", s)
        _, s = read(find("portland", "for the remaining 103 MW", filed="2024-06-17"))  # eye3 K17
        self.assertIn("103 MW", s)

    def test_contracted_peak_data_center_demand_is_load(self):  # Alliant's release of 9 May 2025 (eye3 D30)
        r, _ = read(find("alliant", "2.1 gigawatts of contracted peak data center demand"))
        self.assertEqual(r["2.1"]["status"], "under agreement")

    def test_service_provided_from_to(self):  # MDU's slides of 7 November 2024 (eye3 D15)
        r, s = read(find("mdu", "increasing the service provided from 225 MW to 350 MW", filed="2024-11-07"))
        self.assertIn("350", r)
        self.assertEqual(s["225 MW"], "an earlier value the filing compares with")

    def test_combined_company_is_another_body(self):  # Dominion's 8-K of 18 May 2026 (eye3 K16)
        r, _ = read(find("dominion", "more than 130 GW of large-load opportunities in its pipeline", filed="2026-05-18"))
        self.assertTrue(r["130"]["x_whose"].startswith("another body's"))

class TestFromTheChangedRows(unittest.TestCase):  # runs/c940/diff6_7.out
    def test_forecast_with_its_own_subject_inherits_no_stage(self):  # AEP's release of 5 May 2026
        r, _ = read(find("aep", "AEP's incremental load is expected to grow to 63 GW by 2030", filed="2026-05-05"))
        self.assertEqual((r["7"]["status"], r["63"]["status"]), ("under agreement", "not stated"))

    def test_agreement_in_approval_process(self):  # DTE's slides of 28 July 2026
        r, _ = read(find("dte", "1 GW Google agreement in MPSC approval process", filed="2026-07-28"))
        self.assertEqual(r["1"]["status"], "under agreement")

    def test_have_contracts_with(self):  # Southern's 10-Q of 5 November 2026
        r, _ = read(find("southern", "have contracts with new data centers and other large load customers covering", filed="2026-11-05"))
        self.assertEqual(r["16"]["status"], "under agreement")

    def test_owns_a_share_of_a_project(self):  # Portland's slides of 17 June 2024
        _, s = read(find("portland", "PGE owns 208 MW of the project", filed="2024-06-17"))
        self.assertEqual(s["208 MW"], "not load: ownership of a resource")


if __name__ == "__main__":
    unittest.main()
