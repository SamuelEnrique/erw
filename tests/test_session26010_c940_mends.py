"""Chain 940 (session 26010): the seventh round of mends to runs/c925/large_load_rows.py, from the third eye read of
Part A (runs/c940/eye5/, seed 9405). Each case is a real sentence of an SEC filing in runs/c925/extract/, found by a few
of its words; the row the reader must make of it was read by hand. No request, no model, nothing written."""
import importlib.util
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_c940e", os.path.join(C925, "large_load_rows.py"))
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


class TestRoundSeven(unittest.TestCase):
    def test_thresholds(self):
        _, s = read(find("alliant", "applicable to all customers with demand requirements of 100 MW or greater", filed="2026-07-31"))  # eye5 K17
        self.assertEqual(s["100 MW"], "a threshold, not load")
        _, s = read(find("sempra", "Large load customers, each seeking 100 megawatts or more", filed="2024-11-06"))  # eye5 K37
        self.assertEqual(s["100 megawatts"], "a threshold, not load")
        _, s = read(find("oge", "pursuant to the one megawatt exception", filed="2024-08-07"))  # eye5 K40
        self.assertEqual(s["one megawatt"], "a threshold, not load")

    def test_projected_total_exceeding_is_load(self):  # Black Hills' release of 5 February 2025 (eye5 D55)
        r, _ = read(find("brighthorizon", "Projecting total data center load exceeding one gigawatt", filed="2025-02-05"))
        self.assertIn("one", r)

    def test_expected_to_be_fully_online_is_not_in_service(self):  # MDU's 10-Q of 7 May 2026 (eye5 K12)
        rows, _ = R.rows_of(find("mdu", "with an additional 50 MW expected to be fully online", filed="2026-05-07"), OPS, UL, PAR)
        self.assertEqual(rows[0]["status"], "in service")
        self.assertNotEqual(rows[1]["status"], "in service")  # the sentence before's agreement, the approved ESA

    def test_existing_capacity_is_not_load(self):  # DTE's slides of 16 May 2025 (eye5 K49)
        _, s = read(find("dte", "Data center load ramp supported by up to ~1 GW of existing capacity", filed="2025-05-16"))
        self.assertEqual(s["1 GW"], "not load: existing capacity")

    def test_entered_into_an_agreement_with(self):  # NiSource's 10-Q of 28 October 2026 (eye5 K41): the words are stage
        # words now, but that sentence's figure is more than 250 characters from them. Session 26023 (mend 21): the
        # figure's own words, (the "Microsoft Contract"), now give the stage, so the row is under agreement
        self.assertTrue(R.STAGES[1][1].search("In October 2026, NIPSCO entered into an agreement with Microsoft"))
        r, _ = read(find("nisource", "NIPSCO entered into an agreement with Microsoft", filed="2026-10-28"))
        self.assertEqual(r["788"]["status"], "under agreement")


class TestPartBMends(unittest.TestCase):  # sessions 26011 and 26012
    def test_a_states_initiative_is_not_load(self):  # FirstEnergy's slides of 28 July 2026
        _, s = read(find("firstenergy", "by 2050 initiative to support the next generation of the WV economy", filed="2026-07-28"))
        self.assertTrue(s["50 GW"].startswith("not load"))

    def test_stage_words_not_claimed_across_a_figure_bullet(self):  # FirstEnergy's EEI slides of 8 November 2024
        r, _ = read(find("firstenergy", "42 large load studies >500MW in 2024 estimated at +30,000MW", filed="2024-11-08"))
        self.assertEqual((r["30,000"]["status"], r["30,000"]["x_stage_words"]), ("in study", "studies"))
        self.assertEqual(r["4,000"]["status"], "not stated")  # the next bullet's projection does not inherit it (26015)

    def test_agreements_a_sentence_makes_a_condition(self):  # Avista's 8-K of 2 June 2026 (26015)
        r, _ = read(find("avista", "subject to further evaluation, regulatory review and the execution of definitive agreements", filed="2026-06-02"))
        self.assertEqual((r["125"]["status"], r["500"]["status"]), ("asked", "asked"))

    def test_data_centers_over_a_size_is_a_threshold(self):  # Duke's slides of 17 November 2026 (26015)
        _, s = read(find("duke", "contract terms for data centers >100 MW", filed="2026-11-17"))
        self.assertEqual(s["100 MW"], "a threshold, not load")

    def test_a_summer_peak_is_a_peak(self):  # PPL Electric's testimony, PA PUC, 23 April 2025 (26017); made-up record, the sentence as filed
        rec = dict(slug="ppl", form="commission filing", accession="x", filed="2025-04-23", period="", doc_url="https://www.puc.pa.gov/pcdocs/1875751.pdf",
                   sentence="To put this into perspective, PPL Electric's current summer peak is 7.5 GW, and the new data center requests are poised to more than double PPL Electric's system peak within the next 5-6 years.",
                   context="")
        out, sk = R.rows_of(rec, OPS, UL, PAR)
        self.assertEqual((out, sk[0]["why"]), ([], "a peak, not large load"))

    def test_fortis_figure_is_central_hudsons_only_when_named(self):
        rec = dict(slug="cenhud", form="6-K", accession="x", filed="2026-11-03", period="2026-09-30",
                   doc_url="https://www.sec.gov/Archives/edgar/data/1666175/x/ex.htm",
                   sentence="TEP signed an energy supply agreement for 286 MW of data center load.", context="")
        out, sk = R.rows_of(rec, OPS, UL, PAR)
        self.assertEqual((out, sk[0]["why"]), ([], "Fortis's filing: another Fortis company's (Central Hudson not named)"))


if __name__ == "__main__":
    unittest.main()
