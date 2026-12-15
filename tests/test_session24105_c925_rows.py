"""Chain 925 (session 24105): runs/c925/large_load_rows.py read against real filing sentences chain 900 printed
(runs/c925/dev/, built by runs/c925/dev_fixture.py from runs/c900/sec_pipe/*.out). Each case is a sentence of an SEC
filing and the row the reader must make of it, checked by hand against the sentence. No request."""
import importlib.util
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
OPS, UL, PAR = R.companies()


def rows(slug, sentence, context=""):
    rec = dict(slug=slug, form="8-K", accession="t", filed="2026-11-06", period="", doc_url="t", sentence=sentence, context=context)
    out, skipped = R.rows_of(rec, OPS, UL, PAR)
    return {r["x_value_as_written"]: r for r in out}, {s["figure"]: s["why"] for s in skipped}


class TestRows(unittest.TestCase):
    def test_ppl_three_stages_in_one_sentence(self):
        r, _ = rows("ppl", "Pennsylvania In Pennsylvania, PPL Electric Utilities' data center pipeline grew for the 11 th consecutive quarter to "
                           "approximately 35.3 GW in advanced stages of planning, including 11.4 GW under signed electric service agreements "
                           "and 8.5 GW under construction.")
        self.assertEqual((r["35.3"]["mw"], r["35.3"]["status"], r["35.3"]["x_qualifier"]), ("35300", "asked", "approximately"))
        self.assertEqual((r["11.4"]["status"], r["11.4"]["x_stage_words"]), ("under agreement", "signed electric service agreements"))
        self.assertEqual((r["8.5"]["status"], r["8.5"]["x_stage_words"]), ("under agreement", "under construction"))
        self.assertEqual({x["x_state"] for x in r.values()}, {"PA"})
        self.assertEqual({x["x_grid"] for x in r.values()}, {"PJM"})
        self.assertTrue(all(x["x_found_again"] == "yes" for x in r.values()))

    def test_avista_context_and_dates(self):
        r, _ = rows("avista", "The developer is seeking an initial load demand of 125 MW starting in 2029, with a pathway to expand to 500 MW by 2032.",
                    "In May 2026, we entered into a non-binding memorandum of understanding (MOU) with a data center developer seeking "
                    "interconnection and energy supply in our Washington service territory.")
        self.assertEqual((r["125"]["status"], r["125"]["x_service_date_words"], r["125"]["x_service_year"]), ("asked", "starting in 2029", "2029"))
        self.assertEqual((r["500"]["mw"], r["500"]["x_service_year"]), ("500", "2032"))

    def test_thresholds_and_changes_are_not_rows(self):
        r, s = rows("aep", "The process applies primarily to large electric loads of 75 MW or greater and serves as the precursor to ERCOT's "
                           "future recurring batch interconnection framework.")
        self.assertEqual(r, {})
        self.assertIn("threshold", s["75 MW"])
        r, s = rows("ppl", "Approximately 2.3 GW of this load is now under signed reimbursement agreements, an increase of 1 GW from the prior quarter.")
        self.assertEqual(list(r), ["2.3"])
        self.assertIn("change", s["1 GW"])
        r, s = rows("idacorp", "Large contract customer - Industrial customers demanding over 20 MW of load, served under individual, "
                               "commission-approved energy service agreements")
        self.assertEqual(r, {})

    def test_generation_is_not_load(self):
        r, s = rows("ppl", "The joint venture has secured land sites capable of supporting 8 GW to 14 GW of new generation capacity.")
        self.assertEqual(r, {})

    def test_slide_labels_after_the_figure(self):
        r, _ = rows("pinnacle", "Committed Load Growth by Segment ~0.9 GW Currently Served ~4.9GW Not Yet Served")
        self.assertEqual(r["0.9"]["status"], "in service")
        self.assertEqual(r["4.9"]["status"], "under agreement")
        self.assertEqual(r["0.9"]["x_qualifier"], "~")

    def test_uncommitted_is_not_committed(self):
        r, _ = rows("pinnacle", "System Peak ~20GW Uncommitted Load Opportunity")
        self.assertEqual(r["20"]["status"], "asked")

    def test_texas_wires_utility_named(self):
        r, _ = rows("centerpoint", "Houston Electric estimates that approximately 14 gigawatts of its potential large-load customers are eligible to "
                                   "be considered part of ERCOT's Batch Zero process.")
        self.assertEqual((r["14"]["parties"], r["14"]["x_state"], r["14"]["x_grid"], r["14"]["mw"]),
                         ("CenterPoint Houston Electric", "TX", "ERCOT", "14000"))

    def test_northwestern_as_chain_900_read_it(self):
        r, _ = rows("northwestern", "The combined energy service requirement associated with our remaining development agreements is currently "
                                    "expected to be 75 megawatts beginning in late 2027, with growth of up to approximately 1,250 megawatts or "
                                    "more by 2030.")
        self.assertEqual((r["75"]["x_service_date_words"], r["1,250"]["mw"], r["1,250"]["x_service_year"]), ("beginning in late 2027", "1250", "2030"))
        self.assertEqual(r["75"]["status"], "under agreement")

    def test_denied_stage_words_and_load_kind(self):
        # Oncor's release of 20 February 2025 and of 5 November 2026 (chain 900's read, runs/c900/oncor_read.out)
        r, _ = rows("sempra", "Oncor's large commercial and industrial (LC&I) load growth in particular has continued to accelerate, and its "
                    "LC&I interconnection queue of customer requests, including requests without signed agreements, exceeded 137 "
                    "gigawatts (GW) as of December 31, 2024, an approximately 250% increase over the amount of potential load in queue at the end of 2023.")
        self.assertEqual(r["137"]["status"], "asked")
        self.assertEqual(r["137"]["x_service_date_words"], "")
        self.assertEqual((r["137"]["x_state"], r["137"]["x_grid"]), ("TX", "ERCOT"))
        r, _ = rows("sempra", "Those requests included approximately 293 gigawatts from data centers and approximately 19 gigawatts of load "
                    "from various other industrial sectors including 4 gigawatts of crypto-mining facilities.", context="In addition, Oncor's "
                    "active transmission LC&I interconnection queue included 795 requests at the end of the third quarter of 2026.")
        self.assertTrue(r["293"]["x_load_kind"].startswith("data centers"))
        self.assertTrue(r["19"]["x_load_kind"].startswith("not data centers"))
        self.assertTrue(r["4"]["x_load_kind"].startswith("not data centers"))
        r, _ = rows("ppl", "with non-data center customers representing 18 GW of that LC&I interconnection queue.")
        self.assertTrue(r["18"]["x_load_kind"].startswith("not data centers"))

    def test_research_quotes_of_ten_qs(self):
        # passages docs/research/large_load/utilities_2026-11-26.csv quotes from 10-Qs and releases (session 24113)
        r, sk = rows("sempra", "approximately 24 GW of large load has been classified as base load including 10 GW of already energized load, "
                     "and 21 GW has been classified as studied load where Oncor is the transmission service provider.")
        self.assertEqual([r[k]["status"] for k in ("24", "10", "21")], ["not stated", "in service", "in study"])
        r, sk = rows("dominion", "Represents customers in Virginia, including certain data centers, with actual or anticipated forecast demand of "
                     "25 MW or higher and annual load factor of 75% or higher.")
        self.assertEqual((r, sk.get("25 MW")), ({}, "a threshold, not load"))
        r, _ = rows("evergy", "In 2026, the Evergy Companies signed electric service agreements (ESAs) with multiple large load customers to "
                    "serve data centers with a projected peak steady state load of approximately 2,600 MWs.")
        self.assertEqual((r["2,600"]["mw"], r["2,600"]["status"]), ("2600", "under agreement"))
        r, _ = rows("mdu", "A total of 280 MW of Applied Digital's data center load is currently online.")
        self.assertEqual(r["280"]["status"], "in service")
        r, _ = rows("mdu", "The electric service agreement supports 430 MWs of HPC load and is currently scheduled to come online in the third "
                    "quarter of 2027, pending various approvals, including NDPSC approval of the electric service agreement.")
        self.assertEqual((r["430"]["status"], r["430"]["x_service_year"], r["430"]["x_state"]), ("under agreement", "2027", "ND"))
        r, _ = rows("dte", "In March 2026, DTE Electric entered into a 1.0 gigawatt data center agreement.")
        self.assertEqual((r["1.0"]["mw"], r["1.0"]["status"]), ("1000", "under agreement"))
        r, sk = rows("aep", "The confidence in the 28 gigawatts (GW) of load additions by 2030, up 4 GW since July 2025, is backed by Electric "
                     "Service Agreements or Letters of Agreement and is supported by an additional 190 GW of load requests at various stages of development.")
        self.assertEqual((r["28"]["status"], r["190"]["status"], sk.get("4 GW")), ("under agreement", "asked", "a change from an earlier figure"))
        r, sk = rows("centerpoint", "Houston Electric estimates that 10 gigawatts of its previously submitted base load demand and approximately "
                     "two gigawatts of its previously submitted studied load demand remain as part of ERCOT's Batch Zero process.")
        self.assertEqual((r["two"]["mw"], r["two"]["x_state"], r["two"]["x_grid"]), ("2000", "TX", "ERCOT"))
        r, sk = rows("firstenergy", "Total (pipeline + contracted) data center demand of 24.8 GW, ~30% increase since 1Q26")
        self.assertEqual((r, sk.get("24.8 GW")), ({}, "a total of two stages (the filing's)"))

    def test_totals_earlier_values_and_event_dates(self):
        # FirstEnergy's decks and AEP's release (chain 900's reads), session 24114
        r, sk = rows("firstenergy", "Potential Additions (Not in Pipeline) Load Studies (1) 101 GW OH PA MD WV NJ Total Demand 24.8 GW +30% vs. "
                     "1Q26 Contracted Demand 6.4 GW +50% vs. 1Q26")
        self.assertEqual((r["101"]["status"], sk.get("24.8 GW"), r["6.4"]["status"]), ("in study", "a total (the filing's own, of what it lists)", "under agreement"))
        r, sk = rows("firstenergy", "FE's long-term Contracted demand of 3.8 GWs has increased over 30% since February 2025 (2.9 GW)")
        self.assertEqual((r["3.8"]["status"], sk.get("2.9 GW")), ("under agreement", "an earlier value the filing compares with"))
        r, sk = rows("firstenergy", "Long-term pipeline demand (beyond 2029F) increased by 80%+ since February 2025 (11,130 MW vs. 6,115 MW)")
        self.assertEqual((r["11,130"]["status"], sk.get("6,115 MW")), ("asked", "an earlier value the filing compares with"))
        r, _ = rows("aep", "AEP Texas has executed Letters of Agreement for approximately 45 gigawatts of incremental load by 2030, including "
                    "approximately 40 gigawatts of prospective load seeking consideration under ERCOT's Batch Zero process, a one-time "
                    "transitional interconnection process established by ERCOT and approved by the PUCT in 2026.")
        self.assertEqual((r["45"]["status"], r["45"]["x_service_date_words"], r["45"]["x_state"]), ("under agreement", "by 2030", "TX"))
        self.assertEqual((r["40"]["status"], r["40"]["x_service_date_words"]), ("asked", ""))
        r, _ = rows("mdu", "A total of 280 MW of Applied Digital's data center load is currently online.")
        self.assertEqual(r["280"]["status"], "in service")
        r, _ = rows("aep", "In October 2026, KPCo entered into an amended agreement with TeraWulf Inc., for 1 GW of contracted demand.")
        self.assertEqual((r["1"]["status"], r["1"]["x_state"], r["1"]["parties"]), ("under agreement", "KY", "Kentucky Power Co"))

    def test_a_company_counts_inside_its_own_bullet(self):
        # FirstEnergy's slide of April 2025 (chain 900's read): the company named in the bullet before is not the figure's
        r, _ = rows("firstenergy", "- our Toledo Edison territory (included in our base investment plan) - Over 100 large load studies since "
                    "January 2024; representing 80+ GW at 3/31/25 vs. 70+ GW at 12/31/24")
        self.assertEqual((r["80"]["parties"], r["80"]["x_state"], r["80"]["status"]), ("FirstEnergy Corp", "", "in study"))

    def test_the_filer_when_no_company_is_named(self):
        # Oncor's own release of 5 November 2026 (CIK 1193311 files apart from Sempra): the sentence names no company
        rec = dict(slug="sempra", form="8-K", accession="t", filed="2026-11-05", period="", context="",
                   doc_url="https://www.sec.gov/Archives/edgar/data/1193311/000119312526448721/d159004dex991.htm",
                   sentence="Those requests included approximately 293 gigawatts from data centers and approximately 19 gigawatts of load "
                            "from various other industrial sectors including 4 gigawatts of crypto-mining facilities.")
        out, _ = R.rows_of(rec, OPS, UL, PAR)
        self.assertEqual({(r["parties"], r["x_state"], r["x_grid"]) for r in out}, {("Oncor Electric Delivery", "TX", "ERCOT")})
        self.assertTrue(all(r["x_utility_basis"].startswith("the filer") for r in out))

    def test_another_bodys_figure_is_flagged(self):
        r, _ = rows("exelon", "PJM forecasts 32 GW of new data center load across its region by 2030.")
        self.assertTrue(r["32"]["x_whose"].startswith("another body's"))
        r, _ = rows("ppl", "Approximately 2.3 GW of this load is now under signed reimbursement agreements.")
        self.assertEqual(r["2.3"]["x_whose"], "the company's")

    def test_nothing_is_summed(self):
        src = open(os.path.join(C925, "large_load_rows.py"), encoding="utf-8").read()
        self.assertNotIn(".sum(", src)
        self.assertNotIn("sum(float", src)


if __name__ == "__main__":
    unittest.main()
