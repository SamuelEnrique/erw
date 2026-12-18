"""Chain 940 (sessions 26002 to 26005): the mends to runs/c925/large_load_rows.py and runs/c925/build_table.py that the
eye read of Part A asked for (runs/c940/eye/: 60 kept rows, 60 dropped sentences). Each case is a real sentence of an
SEC filing, kept in runs/c925/extract/ (fetched on the data machine, C925-1), found there by a few of its words; the
row the reader must make of it was read by hand against the sentence. No request, no model, nothing written."""
import csv
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_c940", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()


def find(slug, needle, filed=None):
    """The first kept sentence of a parent that holds the words (and, when given, was filed that day); a deck restated
    in a later deck can hold the same words twice."""
    hits = []
    for ln in open(os.path.join(C925, "extract", slug + ".jsonl"), encoding="utf-8"):
        rec = json.loads(ln)
        if needle in rec["sentence"] and (filed is None or rec["filed"] == filed) and rec["sentence"] not in [h["sentence"] for h in hits]:
            hits.append(rec)
    assert hits, f"{slug}: no sentence holds {needle!r}"
    return hits[0]


def read(rec=None, slug=None, sentence=None, context=""):
    if rec is None:
        rec = dict(slug=slug, form="10-Q", accession="t", filed="2026-11-06", period="", doc_url="t", sentence=sentence, context=context)
    out, skipped = R.rows_of(rec, OPS, UL, PAR)
    rows = {}
    for r in out:
        rows.setdefault(r["x_value_as_written"], r)
    return rows, {s["figure"]: s["why"] for s in skipped}


class TestStages(unittest.TestCase):
    def test_piketon_campus_is_proposed_not_under_agreement(self):
        # Samuel's ruling on AEP's 10-Q of 28 October 2026: the signed agreements are for transmission lines, not service
        r, _ = read(find("aep", "proposed 10.4 GW data center campus in Piketon"))
        self.assertEqual((r["10.4"]["status"], r["10.4"]["x_stage_words"]), ("asked", "proposed"))
        r, _ = read(find("aep", "The initial 800 MWs of load is expected to be served"))
        self.assertEqual((r["800"]["status"], r["800"]["x_stage_words"], r["800"]["x_stage_basis"]),
                         ("asked", "proposed", "the sentence before"))

    def test_began_to_provide_power_is_in_service(self):  # MDU's 10-Q (eye read K30)
        r, _ = read(slug="mdu", sentence="At full capacity, the data center requires 180 MW of electricity, which is the equivalent of about 21 "
                    "percent of the Company's generation portfolio.",
                    context="In March 2023, the Company began to provide power for Applied Digital's data center near Ellendale, North Dakota.")
        self.assertEqual(r["180"]["status"], "in service")

    def test_approved_contract_is_under_agreement(self):  # DTE's slides of 28 July 2026 (K51)
        r, _ = read(slug="dte", sentence="Data center opportunities continue to progress; 1.4 GW Oracle data center approved and moving forward; "
                    "executed 1 GW agreement with Google")
        self.assertEqual((r["1.4"]["status"], r["1.4"]["x_stage_words"]), ("under agreement", "approved and moving forward"))

    def test_non_binding_agreements_are_asked(self):  # DTE's slides of 1 May 2025 (K46)
        r, _ = read(slug="dte", sentence="- Executed multiple non-binding agreements to serve significant data center load of ~2,100 MW - Ongoing")
        self.assertEqual((r["2,100"]["status"], r["2,100"]["x_stage_words"]), ("asked", "non-binding agreements"))

    def test_agreement_request_that_was_approved(self):  # MDU's 10-K of 20 February 2025 (K2)
        r, _ = read(slug="mdu", sentence="On October 2, 2023, the Company filed with the NDPSC an electric service agreement request to serve an "
                    "additional 225 megawatt data center load with Applied Digital in its service territory, which was approved on May 23, 2024.")
        # session 26023 (mend 19): "agreement request" no longer reads as a request, so the agreement's own words may
        # decide the stage in place of "approved"; the stage is the same
        self.assertEqual(r["225"]["status"], "under agreement")
        self.assertIn(r["225"]["x_stage_words"], ("approved", "electric service agreement"))

    def test_retail_supply_agreement_is_load_under_agreement(self):  # AES's 10-Q of 1 August 2024 (dropped D18)
        r, _ = read(slug="aes", sentence="A 310 MW retail supply agreement to support data centers throughout Ohio, which is not included in the "
                    "Company's PPA backlog.")
        self.assertEqual(r["310"]["status"], "under agreement")

    def test_stage_words_far_from_the_figure_are_not_its_own(self):  # CenterPoint's footnotes of 23 April 2026 (K55)
        rec = find("centerpoint", "connecting 10 gigawatts of new industrial load to the existing ERCOT system")
        r, _ = read(rec)
        # session 26023 (mend 24): the figure is now left out as a sensitivity; the far words still give it no stage
        self.assertNotEqual(r.get("10", {}).get("status"), "in study")


class TestNotLoad(unittest.TestCase):
    def test_thresholds(self):
        _, s = read(find("firstenergy", "42 large load studies >500MW in 2024"))  # K37
        self.assertEqual(s["500MW"], "a threshold, not load")
        _, s = read(slug="northwestern", sentence="For customers with loads between 5 and 49 megawatts, the tariff's standardized process "
                    "and mandatory protections apply, but individual agreements do not require case-specific MPSC approval filings.")  # K42
        self.assertEqual(s["49 megawatts"], "a threshold, not load")
        _, s = read(find("exelon", "Bill(7) requiring large load customers (30+ GW)"))  # a bill's threshold in brackets
        self.assertEqual(s["30+ GW"], "a threshold, not load")

    def test_demand_response_is_a_resource(self):  # Avista's slides (K7)
        _, s = read(slug="avista", sentence="Four resources selected from 2025 RFP, including self-build upgrades of existing gas turbines for 14 MW "
                    "with no increase to emissions, a PPA for 200 MW of wind generation, and 40 MW demand response")
        self.assertIn("40 MW", s)

    def test_a_figure_subtracted(self):  # NextEra's slides of 18 May 2026 (K28)
        _, s = read(find("nextera", "less ~6 GW coin"))
        self.assertEqual(s["6 GW"], "a figure the filing subtracts")

    def test_what_generation_can_serve(self):  # PPL's release of 6 November 2026 (K16)
        _, s = read(find("ppl", "capable of supporting about 2.4 GW of this demand"))
        self.assertEqual(s["2.4 GW"], "what generation can serve, not load")

    def test_a_sensitivity(self):  # CMS's slides of 28 July 2026 (K4)
        _, s = read(find("cms", "+1 GW of new load reduces the average customer", filed="2026-07-28"))
        self.assertTrue(s["1 GW"].startswith("a sensitivity"))

    def test_a_regions_peak(self):  # Sempra's slides of 3 March 2025 (K31)
        _, s = read(find("sempra", "ERCOT forecasts Permian Basin peak load to reach 26.4 GW by 2038"))
        self.assertEqual(s["26.4 GW"], "a peak, not large load")

    def test_earlier_values(self):
        _, s = read(find("brighthorizon", "Increased data center pipeline to 3 GW+ of load requests from 1 GW+"))  # K19
        self.assertEqual(s["1 GW"], "an earlier value the filing compares with")
        _, s = read(find("firstenergy", "increased 10% since Nov. 2025 (11.7 GW)"))  # K27
        self.assertEqual(s["11.7 GW"], "an earlier value the filing compares with")
        r, s = read(slug="pseg", sentence="These inquiries grew to over 9,400 megawatts as of June 30, 2025, up from 6,400 MW reported at the end of "
                    "March, driven largely by existing and prospective data center customers.")  # D39: inquiries are load
        self.assertEqual((r["9,400"]["status"], "6,400 MW" in s), ("asked", True))

    def test_a_change_since(self):  # FirstEnergy's slides of 1 June 2026 (K20)
        _, s = read(find("firstenergy", "+500 MW since 1Q26"))
        self.assertEqual(s["500 MW"], "a change from an earlier figure")

    def test_deck_noise(self):  # Exelon's and FirstEnergy's decks (session 26004)
        _, s = read(find("exelon", "of projected Mid-Atlantic offshore generation goals by 2040", filed="2024-02-21"))
        self.assertIn("19.5 GW", s)
        _, s = read(find("firstenergy", "Issued initial RFP for additional 3 GW of CCGTs"))
        self.assertIn("3 GW", s)
        _, s = read(find("firstenergy", "upgrades for each 1 GW", filed="2026-07-28"))
        self.assertEqual(s["1 GW"], "a rate per quantity of load, not load stated")
        _, s = read(find("firstenergy", "(contracted + pipeline) increased to 4.3 GW"))
        self.assertEqual(s["4.3 GW"], "a total of two stages (the filing's)")


class TestTakenNow(unittest.TestCase):
    def test_load_growth_by_a_date(self):  # Ameren's 10-Q of 6 November 2026 (dropped D37)
        r, _ = read(find("ameren", "estimated total load growth of 2.9 gigawatts by 2030", filed="2026-11-06"))
        self.assertEqual(set(r), {"2.9", "5", "6"})
        self.assertEqual((r["2.9"]["x_service_year"], r["6"]["x_service_year"]), ("2030", "2045"))

    def test_potential_to_add(self):  # WEC's 10-K of 20 February 2026 (dropped D34)
        r, s = read(find("wec", "This site has the potential to add an incremental 2.2 GWs", filed="2026-02-20"))
        self.assertEqual(r["2.2"]["status"], "asked")
        self.assertEqual(s["3.5 GWs"], "a total (the filing's own, of what it lists)")  # "for a total of up to 3.5 GWs"

    def test_oil_and_gas_is_not_data_centers(self):  # Sempra's slides of 5 November 2026 (K34)
        r, _ = read(find("sempra", "Oil + Gas 5 GW Potential increase"))
        self.assertTrue(r["5"]["x_load_kind"].startswith("not data centers"))

    def test_a_range(self):  # DTE's slides of 6 November 2026 (K18)
        r, _ = read(find("dte", "Strong pipeline continues to advance 5-6 GW of additional opportunities", filed="2026-11-06"))
        self.assertIn("range from 5", r["6"]["x_qualifier"])

    def test_date_of_a_change_is_not_a_service_date(self):  # CenterPoint's slides of 23 October 2025 (K14)
        r, _ = read(find("centerpoint", "Interconnection requests of nearly 60GWs and increased by ~50% in 2025 alone"))
        self.assertEqual((r["60"]["status"], r["60"]["x_service_date_words"]), ("asked", ""))


class TestRepeats(unittest.TestCase):
    def test_a_figure_repeated_in_one_document_is_one_row(self):
        spec2 = importlib.util.spec_from_file_location("c925_build_table_c940", os.path.join(C925, "build_table.py"))
        B = importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(B)
        tmp = tempfile.mkdtemp()
        try:
            ext = os.path.join(tmp, "extract")
            os.makedirs(ext)
            url = "https://example.invalid/dte-slides.htm"
            man = dict(slug="dte", form="8-K", kind="earnings", accession="0000000000-99-000009", filed="2099-02-01", period="2099-02-01",
                       doc_url=url, status="200", bytes="1", sha256="x", fetched_utc="", n_named="2", n_with_figure="2")
            with open(os.path.join(ext, "manifest.csv"), "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(man), lineterminator="\n")
                w.writeheader()
                w.writerow(man)
            with open(os.path.join(ext, "dte.jsonl"), "w", encoding="utf-8") as f:
                for s in ("~3 GW data center opportunities provide upside to plan", "Additional data center opportunities: ~3 GW could drive growth"):
                    f.write(json.dumps(dict(slug="dte", form="8-K", accession=man["accession"], filed=man["filed"], period=man["period"],
                                            doc_url=url, context="", sentence=s)) + "\n")
            out = os.path.join(tmp, "out")
            argv = sys.argv
            sys.argv = ["build_table.py", "--dir", ext, "--out", out, "--pge", os.path.join(tmp, "absent.csv")]
            try:
                B.main()
            finally:
                sys.argv = argv
            rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(out, "large_load_utility_filings.csv"), encoding="utf-8")
                                              if not ln.startswith("#")) if r["source_url"] == url]
            self.assertEqual([r["mw"] for r in rows], ["3000"])
            nt = list(csv.DictReader(open(os.path.join(out, "not_taken.csv"), encoding="utf-8")))
            self.assertIn("a repeat of the same figure in the same document", {r["why"] for r in nt if r["doc_url"] == url})
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
