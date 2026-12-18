"""Chain 940 (session 26020): mend 13 of runs/c925/large_load_rows.py, from the sixth eye read of Part A (runs/c940/eye6/,
seed 9406). Each case is a real sentence of an SEC filing in runs/c925/extract/, found by a few of its words; the row the
reader must make of it was read by hand. No request, no model, nothing written."""
import csv
import importlib.util
import json
import re
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
C925 = os.path.join(ROOT, "runs", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("c925_rows_c940m13", os.path.join(C925, "large_load_rows.py"))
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


class TestMendThirteen(unittest.TestCase):
    def test_load_commitments_are_under_agreement(self):  # AEP's slides of 5 May 2026 (eye6 K24)
        r, _ = read(find("aep", "Growth in AEP Texas accounts for 41 GW of new load commitments", filed="2026-05-05"))
        self.assertEqual(r["41"]["status"], "under agreement")

    def test_potential_to_adversely_impact_is_no_stage(self):  # FirstEnergy's 10-K of 18 February 2026 (eye6 K40)
        r, _ = read(find("firstenergy", "which could be up to 16,985 MWs through 2035", filed="2026-02-18"))
        self.assertEqual(r["16,985"]["status"], "not stated")

    def test_contracted_peak_demand_is_load(self):  # Alliant's 10-Q of 1 May 2026 (eye6 D22)
        r, _ = read(find("alliant", "includes contracted peak demand of approximately 370 MW", filed="2026-05-01"))
        self.assertEqual(r["370"]["status"], "under agreement")

    def test_a_pipeline_exceeding_a_figure_is_a_pipeline(self):  # Black Hills's release of 5 February 2025 (eye6 D43)
        r, _ = read(find("brighthorizon", "pipeline of data center demand exceeding one gigawatt", filed="2025-02-05"))
        self.assertEqual(r["one"]["status"], "asked")
        self.assertEqual(r["one"]["mw"], "1000")

    def test_load_driven_by_data_centers(self):  # Black Hills's release of 5 August 2026 (eye6 D46)
        r, _ = read(find("brighthorizon", "Our current financial plan includes 600 MW by 2030", filed="2026-08-05"))
        self.assertIn("600", r)
        self.assertEqual(r["600"]["x_service_date_words"], "by 2030")

    def test_equipment_acquisitions_and_backlogs_are_not_load(self):
        _, s = read(find("entergy", "power island equipment by an additional 4.5 gigawatts", filed="2025-10-29"))  # eye6 K52
        self.assertEqual(s["4.5 gigawatts"], "not load: equipment")
        _, s = read(find("northwestern", "acquisition of 592 MW of additional Colstrip capacity supports", filed="2025-09-03"))  # eye6 K39
        self.assertEqual(s["592 MW"], "not load: an acquisition of a resource")
        _, s = read(find("aes", "backlog of signed Power Purchase Agreements, including 4 GW with hyperscaler", filed="2025-11-04"))  # eye6 K51
        self.assertEqual(s["4 GW"], "not load: part of a generation backlog")

    def test_a_margin_over_capability_is_not_load(self):  # Con Edison's slides of 2 November 2023 (eye6 K37)
        _, s = read(find("coned", "exceed current capabilities by over 50 MW by 2032", filed="2023-11-02"))
        self.assertEqual(s["50 MW"], "a margin over a capability, not load")

    def test_a_date_past_a_bullet_is_the_next_bullets(self):  # FirstEnergy's EEI slides of 8 November 2024 (eye6 K7)
        r, _ = read(find("firstenergy", "22 large load studies >500MW in 2024 estimated at +17,500MW", filed="2024-11-08"))
        self.assertEqual(r["17,500"]["status"], "in study")
        self.assertEqual(r["17,500"]["x_service_date_words"], "")


class TestMendFourteen(unittest.TestCase):  # session 26021: the 2022 and 2023 filings Part D added, read by eye
    def test_generation_for_a_data_center_is_not_load(self):  # PNM's 10-Qs and 10-Ks (TXNM)
        _, s = read(find("txnm", "1.9 MW to supply energy to Columbus Electric Cooperative"))
        self.assertEqual(s["1.9 MW"], "not load: supply energy")
        _, s = read(find("txnm", "renewable resources totaling 1,440 MW to serve retail customers and a data center"))
        self.assertTrue(s["1,440 MW"].startswith("not load: "))
        _, s = read(find("txnm", "aggregated to 658 MW, 230 MW, and 11 MW"))
        self.assertTrue(s["658 MW"].startswith("not load: "))
        r, s = read(find("txnm", "The first 50 MW of these facilities began commercial operations"))
        self.assertEqual(r, {})

    def test_storage_and_demand_side_resources_are_not_load(self):  # CMS's slides of 2 February 2023
        r, s = read(find("cms", "230 MW of incremental load", filed="2023-02-02"))
        self.assertEqual(s["550 MW"], "not load: storage")
        self.assertTrue(s["2.5 GW"].startswith("not load: demand"))
        self.assertEqual(r["230"]["status"], "not stated")

    def test_size_rules_are_thresholds(self):
        _, s = read(find("idacorp", "large load service requirements in excess of 20 MW"))  # Idaho Power's 10-K of 17 February 2022
        self.assertEqual(s["20 MW"], "a threshold, not load")
        _, s = read(find("idacorp", "cryptocurrency mining operations smaller than 20 MW"))
        self.assertEqual(s["20 MW"], "a threshold, not load")
        _, s = read(find("pinnacle", "future extra-large projects (over 25 MW)"))  # APS's 10-Q of 4 May 2023
        self.assertEqual(s["25 MW"], "a threshold, not load")


class TestMendFifteen(unittest.TestCase):  # session 26023, from eye read 7 of the table as written (runs/c940/eye7/)
    def test_progress_toward_agreements_is_no_agreement(self):
        r, _ = read(find("brighthorizon", "Progressing toward completion of multiple definitive agreements", filed="2026-08-05"))  # eye7 K41
        self.assertNotEqual(r["1.8"]["status"], "under agreement")
        r, _ = read(find("dte", "moving toward definitive agreements for data center complex with Switch", filed="2024-12-16"))
        self.assertNotEqual(r["1.4"]["status"], "under agreement")

    def test_capacity_requests_over_a_size_are_a_threshold(self):  # Portland's 10-K of 14 February 2025 (eye7 K53)
        _, s = read(find("portland", "managing capacity requests over one MW", filed="2025-02-14"))
        self.assertEqual(s["one MW"], "a threshold, not load")

    def test_new_power_agreements_including_are_not_load(self):  # AES's release of 1 August 2024 (eye7 K2)
        r, s = read(find("aes", "Signed 2.5 GW of new agreements, including 2.2 GW directly", filed="2024-08-01"))
        self.assertEqual(s["2.2 GW"], "not load: part of a generation backlog")
        self.assertEqual(r, {})


class TestMendSixteen(unittest.TestCase):  # session 26023, eye read 7 K30
    def test_commitments_from_customers_are_under_agreement(self):  # AEP's release of 30 July 2024
        r, _ = read(find("aep", "commitments from customers for more than 15 gigawatts", filed="2024-07-30"))
        self.assertEqual(r["15"]["status"], "under agreement")


class TestMendSeventeen(unittest.TestCase):  # session 26023, from eye read 8 (runs/c940/eye8/)
    def test_the_figures_own_bullet_names_its_stage(self):  # FirstEnergy's slides of 27 October 2026 (eye8 K45)
        r, _ = read(find("firstenergy", "Contracted data center demand nearly doubled at ~8 GW", filed="2026-10-27"))
        self.assertEqual(r["8"]["status"], "under agreement")
        self.assertEqual(r["19"]["status"], "asked")  # the next bullet keeps its own stage

    def test_an_option_to_halve_capacity_is_not_load(self):  # NiSource's 10-Q of 29 October 2025 (eye8 K9)
        _, s = read(find("nisource", "to halve the committed capacity under the Data Center Contract to 1,200 MW", filed="2025-10-29"))
        self.assertEqual(s["1,200 MW"], "not load: an option to reduce a contract's capacity")


class TestMendEighteen(unittest.TestCase):  # session 26023, the scan of left-out figures (runs/c940/noloadword_scan.py)
    def test_an_economic_development_pipeline_is_load(self):  # PPL's release of 7 August 2026
        r, _ = read(find("ppl", "service territories grew to 13.7 GW in the second quarter", filed="2026-08-07"))
        self.assertEqual(r["13.7"]["status"], "asked")
        self.assertEqual(r["13.7"]["parties"], "PPL Corp")  # mend 40 (session 26023): LG&E and KU named together, so the parent


class TestMendNineteen(unittest.TestCase):  # session 26023, the rows whose stage came from the sentence before
    def test_an_agreement_request_is_no_request(self):  # MDU's 10-K of 22 February 2024 (inherit_read I25)
        r, _ = read(find("mdu", "the data center requires 180 megawatts", filed="2024-02-22"))
        self.assertEqual(r["180"]["status"], "under agreement")

    def test_a_peak_demand_record_is_no_load(self):  # Sempra, 7 May 2024 (I44)
        r, _ = read(find("sempra", "All-time peak demand record of 85 GW", filed="2024-05-07"))
        self.assertNotIn("85", r)

    def test_what_transmission_can_carry_is_no_load(self):  # Sempra, 7 May 2026 (I49)
        r, _ = read(find("sempra", "to enable approximately 4 gigawatts of new load", filed="2026-05-07"))
        self.assertNotIn("4", r)

    def test_temporary_emergency_units_are_no_load(self):  # CenterPoint, 27 October 2026 (I14 to I17)
        r, _ = read(find("centerpoint", "temporary emergency electric energy", filed="2026-10-27"))
        self.assertNotIn("27", r)
        self.assertNotIn("32", r)


class TestMendTwenty(unittest.TestCase):  # session 26023, the rows whose stage came from the figure before it
    def test_requests_over_a_size_is_a_threshold(self):  # Sempra's slides of 3 March 2025 (inherit_fig I85)
        r, sk = read(find("sempra", "Other Large Loads refers to requests over 100MW", filed="2025-03-03"))
        self.assertNotIn("100", r)

    def test_a_bound_in_brackets_is_a_threshold(self):  # CenterPoint's slides of 27 October 2026 (I18)
        r, _ = read(find("centerpoint", "lower (<75MW) transmission demand growth", filed="2026-10-27"))
        self.assertNotIn("75", r)


class TestMendTwentyOne(unittest.TestCase):  # session 26023, the not-stated rows with a stage word near them
    def test_customer_agreements_are_under_agreement(self):  # AEP's release of 30 July 2025 (notstated_scan N1)
        r, _ = read(find("aep", "firm financial commitments to add 24 gigawatts", filed="2025-07-30"))
        self.assertEqual(r["24"]["status"], "under agreement")

    def test_a_named_contract_is_under_agreement(self):  # NiSource's 10-Q of 28 October 2026 (N18)
        r, _ = read(find("nisource", "increases to 788 MW", filed="2026-10-28"))
        self.assertEqual(r["788"]["status"], "under agreement")

    def test_a_growth_pair_shares_its_stage(self):  # NorthWestern's slides of 13 February 2025 (N19)
        r, _ = read(find("northwestern", "Load: 50 MW expected to grow to 250 MW", filed="2025-02-13"))
        # session 26023 (mend 26): the entry's own "Agreement Status: Letter of Intent" now gives the stage first; the
        # growth-pair rule of mend 21 reaches no row of table26
        self.assertEqual(r["50"]["status"], "asked")
        self.assertIn(r["50"]["x_stage_basis"], ("the figure after it", "the sentence"))
        self.assertEqual(r["250"]["status"], "asked")


class TestMendTwentyTwo(unittest.TestCase):  # session 26023, generation taken as load (runs/c940/gen_rows.out)
    def test_a_backlog_including_over_a_figure(self):  # NextEra's release of 23 July 2025 (G25)
        r, _ = read(find("nextera", "including over 1 GW serving hyperscalers", filed="2025-07-23"))
        self.assertNotIn("1", r)

    def test_a_figure_continuing_renewables(self):  # AES, 4 November 2025 (G21)
        r, _ = read(find("aes", "PPAs for 2.2 GW of renewables, including 1.6 GW with data centers", filed="2025-11-04"))
        self.assertNotIn("1.6", r)

    def test_new_capacity_and_construction_are_generation(self):  # AES, 26 February and 31 October 2024 (G2, G13)
        r, _ = read(find("aes", "add 3.6 GW of new capacity to our operating portfolio", filed="2024-02-26"))
        self.assertNotIn("3.6", r)
        r, _ = read(find("aes", "completed the construction of 1.2 GW of new projects", filed="2024-10-31"))
        self.assertNotIn("1.2", r)

    def test_an_assumed_project_is_a_hypothetical(self):  # NextEra's merger slides of 18 May 2026 (G30)
        r, _ = read(find("nextera", "Assumes 5,000 MW project", filed="2026-05-18"))
        self.assertNotIn("5,000", r)


class TestMendTwentyThree(unittest.TestCase):  # session 26023, eye read 9 (runs/c940/eye9)
    def test_generation_additions_are_not_load(self):  # DTE's slides of 30 October 2025 (K15)
        r, _ = read(find("dte", "2026 - 2032 generation additions", filed="2025-10-30"))
        self.assertNotIn("12", r)

    def test_reached_agreement_is_under_agreement(self):  # CMS's slides of 31 July 2025 (K32)
        r, _ = read(find("cms", "Reached agreement with large data center", filed="2025-07-31"))
        self.assertEqual(r["1"]["status"], "under agreement")

    def test_the_stage_of_the_figures_own_bullet(self):  # DTE's slides of 23 March 2026 (K19)
        r, _ = read(find("dte", "1.4 GW Oracle data center (in plan) approved and construction started", filed="2026-03-23"))
        self.assertEqual(r["1.4"]["status"], "under agreement")

    def test_the_approved_agreement_beside_a_figure(self):  # DTE's slides of 23 March 2026
        r, _ = read(find("dte", "(above the approved 1.4 GW Oracle agreement)", filed="2026-03-23"))
        self.assertEqual(r["1.4"]["status"], "under agreement")
        self.assertEqual(r["3"]["status"], "asked")  # the "~3 GW" after it keeps its own stage


class TestMendTwentyFour(unittest.TestCase):  # session 26023, slide rows in study or in service (runs/c940/slide_stage.out)
    def test_a_benefit_of_connecting_load_is_a_sensitivity(self):  # CenterPoint's slides of 23 April 2026 (S1)
        r, sk = read(find("centerpoint", "associated with connecting 10 gigawatts of new industrial load", filed="2026-04-23"))
        self.assertNotIn("10", r)
        self.assertTrue(sk["10 gigawatts"].startswith("a sensitivity"))


class TestMendTwentyFive(unittest.TestCase):  # session 26023, rows marked another body's (runs/c940/whose_read.out)
    def test_a_record_is_a_peak(self):  # Sempra's 10-K of 25 February 2025 (W22)
        r, _ = read(find("sempra", "compared to the current record of 85,508 MW", filed="2025-02-25"))
        self.assertNotIn("85,508", r)

    def test_a_peak_load_to_quadruple_to_is_a_peak(self):  # Sempra's slides of 6 November 2024 (W21)
        r, _ = read(find("sempra", "Permian Basin peak load to quadruple to 26.4 GW", filed="2024-11-06"))
        self.assertNotIn("26.4", r)

    def test_a_slide_of_ercots_forecast_holds_no_company_load(self):  # Sempra's slides of 7 May 2024 (W13 to W17)
        r, sk = read(find("sempra", "Update to ERCOT Load Forecast", filed="2024-05-07"))
        self.assertEqual(r, {})
        self.assertIn("another body's forecast, not the company's load", sk.values())


class TestMendTwentySix(unittest.TestCase):  # session 26023, the figure each parent shows per stage (runs/c940/top_read.csv)
    def test_a_headings_opportunities_is_not_the_stage(self):  # Duke, 5 May 2026 (T32); Ameren, 6 November 2026 (T6)
        r, _ = read(find("duke", "secured under Electric Service Agreements", filed="2026-05-05"))
        self.assertEqual(r["7.6"]["status"], "under agreement")
        r, _ = read(find("ameren", "based on the 2.8 gigawatts of demand", filed="2026-11-06"))
        self.assertEqual(r["2.8"]["status"], "under agreement")

    def test_online_just_after_a_figure(self):  # CMS's slides of 27 October 2026 (T18)
        r, _ = read(find("cms", "450 MW Onlineb", filed="2026-10-27"))
        self.assertEqual(r["450"]["status"], "in service")

    def test_an_entrys_agreement_status_is_its_stage(self):  # NorthWestern's slides of 6 November 2026 (T53)
        r, _ = read(find("northwestern", "Study Load: 75 MW ramping to 150 MW", filed="2026-11-06"))
        self.assertEqual((r["75"]["status"], r["75"]["x_stage_words"]), ("under agreement", "Development Agreement"))

    def test_a_load_growth_forecast_has_no_stage(self):  # CenterPoint's slides of 27 October 2026 (T19)
        r, _ = read(find("centerpoint", "2030E load growth remains at 14 GWs", filed="2026-10-27"))
        self.assertEqual(r["14"]["status"], "not stated")

    def test_a_peak_a_threshold_and_a_capacity_auction(self):  # Con Edison (T25), Evergy (T35), PSEG (T70)
        r, _ = read(find("coned", "CECONY 12,610 MW", filed="2025-02-20"))
        self.assertNotIn("12,610", r)
        r, _ = read(find("evergy", "adding load in excess of 75 MWs", filed="2026-02-19"))
        self.assertNotIn("75", r)
        r, _ = read(find("pseg", "$270/MW-Day 3,500 MW", filed="2026-11-06"))
        self.assertNotIn("3,500", r)


class TestMendTwentySeven(unittest.TestCase):  # session 26023, the tenth eye read (runs/c940/eye10/, seed 94010)
    def test_new_and_expanding_load_is_load(self):  # CMS's slides of 27 October 2022 (eye10 D41)
        r, _ = read(find("cms", "New & Expanding Load YTD", filed="2022-10-27"))
        self.assertEqual(r["200"]["status"], "not stated")

    def test_an_added_peak_is_load(self):  # PPL's release of 6 November 2026 (eye10 D38)
        r, sk = read(find("ppl", "probability of success of 50%", filed="2026-11-06"))
        self.assertEqual(r["4"]["status"], "not stated")
        self.assertNotIn("2.4", r)

    def test_a_forecast_takes_no_stage_from_the_figure_before(self):  # CenterPoint, 23 April 2026 (eye10 K7)
        r, _ = read(find("centerpoint", "now expecting to energize 8 gigawatts", filed="2026-04-23"))
        self.assertEqual(r["8"]["status"], "not stated")
        self.assertEqual(r["12"]["status"], "under agreement")


class TestMendTwentyEight(unittest.TestCase):  # session 26023, every "in study" row read (runs/c940/stage_read_in_study.csv)
    def test_base_load_or_studied_load_is_a_class(self):  # CenterPoint, 28 July 2026 (S1) and 27 October 2026 (S3)
        r, _ = read(find("centerpoint", "of which approximately 14 gigawatts are expected", filed="2026-07-28"))
        self.assertEqual(r["14"]["status"], "asked")
        r, _ = read(find("centerpoint", "these approximately 14 gigawatts", filed="2026-07-28"))
        self.assertEqual(r["14"]["status"], "asked")
        r, _ = read(find("centerpoint", "comprised of 12 GWs", filed="2026-10-27"))
        self.assertEqual(r["12"]["status"], "asked")

    def test_a_studied_load_figure_stays_in_study(self):  # Oncor, 6 August 2026 (S39)
        r, _ = read(find("sempra", "approximately 17 gigawatts of studied load", filed="2026-08-06"))
        self.assertEqual(r["17"]["status"], "in study")


class TestMendTwentyNine(unittest.TestCase):  # session 26023, the weak "asked" rows read (runs/c940/stage_read_asked_weak.out)
    def test_commitments_with_customer_protections(self):  # Exelon's slides of 12 February 2026 (S30)
        r, _ = read(find("exelon", "18 GW Commitments with Customer Protections", filed="2026-02-12"))
        self.assertEqual(r["18"]["status"], "under agreement")

    def test_the_load_in_the_current_plan_is_not_an_opportunity(self):  # Black Hills's slides (S5, S6)
        r, _ = read(find("brighthorizon", "Current plan includes: Data center load of 600 MW", filed="2026-02-04"))
        self.assertEqual(r["600"]["status"], "not stated")
        r, _ = read(find("brighthorizon", "Current Plan Includes: Data center load of 500 MW", filed="2025-11-05"))
        self.assertEqual(r["500"]["status"], "not stated")


class TestMendThirty(unittest.TestCase):  # session 26023, every "not stated" row read (runs/c940/stage_read_not_stated.out)
    def test_a_national_figure_is_not_the_companys_load(self):  # AES's 10-K of 11 March 2025 (S9)
        r, sk = read(find("aes", "demand growth from data centers in the U.S.", filed="2025-03-11"))
        self.assertNotIn("90", r)
        self.assertEqual(sk.get("90 GW"), "a national figure, not the company's load")

    def test_a_slide_of_the_systems_peak(self):  # CenterPoint's slides of 29 September 2025 (S48 to S50)
        r, _ = read(find("centerpoint", "AI Ecosystem ~21GW", filed="2025-09-29"))
        self.assertEqual(r, {})


class TestMendThirtyOne(unittest.TestCase):  # session 26023, the strong "asked" rows read (runs/c940/stage_read_asked_strong.out)
    def test_generation_that_could_support_load(self):  # DTE's slides of 7 November 2025 (S40)
        r, sk = read(find("dte", "could support up to ~2.8 GW", filed="2025-11-07"))
        self.assertNotIn("2.8", r)

    def test_contracts_submitted_to_the_commission(self):  # DTE, 30 April 2026 (S45)
        r, _ = read(find("dte", "submitted energy contracts", filed="2026-04-30"))
        self.assertEqual(r["1"]["status"], "under agreement")

    def test_detailed_engineering_underway(self):  # Dominion, 1 March 2024 (S52)
        r, _ = read(find("dominion", "of requests for detailed engineering", filed="2024-03-01"))
        self.assertEqual(r["8,500"]["status"], "in study")

    def test_firstenergy_state_slides_of_2024(self):  # FirstEnergy, 8 November 2024 (S60 to S62; mend 18's 2,700 MW)
        r, _ = read(find("firstenergy", "estimated at +8,800MW", filed="2024-11-08"))
        self.assertEqual((r["160"]["status"], r["8,800"]["status"]), ("in service", "in study"))
        r, _ = read(find("firstenergy", "Peak load 30MW", filed="2024-11-08"))
        self.assertEqual((r["30"]["status"], r["2,700"]["status"]), ("in service", "in study"))


class TestMendThirtyTwo(unittest.TestCase):  # session 26023, the "asked" pipeline rows read (runs/c940/stage_read_asked_pipeline.out)
    def test_online_after_a_footnote_letter(self):  # CMS's slides of 30 October 2025 (S18): "Corning Inc. ~450 MW a Online"
        r, _ = read(find("cms", "Corning Inc. ~450 MW a Online", filed="2025-10-30"))
        self.assertEqual(r["450"]["status"], "in service")

    def test_upside_to_plan_is_not_the_next_labels_pipeline(self):  # DTE, 23 March 2026 (S32)
        r, _ = read(find("dte", "Google 1.0 GW (upside to plan)", filed="2026-03-23"))
        self.assertEqual(r["1.0"]["status"], "not stated")

    def test_the_pipelines_own_range_keeps_its_stage(self):  # guard: "Additional Pipeline 5-6 GW (upside to plan)" (S41)
        r, _ = read(find("dte", "Additional Pipeline 5-6 GW (upside to plan)", filed="2026-09-28"))
        self.assertEqual(r["6"]["status"], "asked")

    def test_contracts_submitted_after_the_figure(self):  # DTE, 23 March 2026
        r, _ = read(find("dte", "Executed agreement with Google to serve 1 GW", filed="2026-03-23"))
        self.assertEqual(r["1"]["status"], "under agreement")


class TestMendThirtyThree(unittest.TestCase):  # session 26023, every "under agreement" row read (runs/c940/stage_read_under_agreement.out)
    def test_stage_words_do_not_cross_a_dated_headline(self):  # Exelon, 30 July 2026 (S131): "IL: Tract plans for 1GW Data Center"
        r, _ = read(find("exelon", "Rapid, large scale load growth creates", filed="2026-07-30"))
        self.assertEqual(r["1"]["status"], "not stated")

    def test_a_states_demand_up_to_is_not_stated(self):  # FirstEnergy, 28 July 2026 (S198)
        r, _ = read(find("firstenergy", "West Virginia demand up 137% to 4.3 GW", filed="2026-07-28"))
        self.assertEqual((r["6.4"]["status"], r["4.3"]["status"]), ("under agreement", "not stated"))

    def test_average_capacity_is_not_load(self):  # Portland General, 12 May 2026 (S345)
        r, s = read(find("portland", "~130 MW average capacity", filed="2026-05-12"))
        self.assertEqual((s["130 MW"], r["430"]["status"]), ("an average size, not load", "under agreement"))


class TestMendThirtyFour(unittest.TestCase):  # session 26023 (stage_read_under_agreement S4)
    def test_new_agreements_with_hyperscalers_beside_a_ppa_backlog(self):  # AES's release of 1 August 2024
        r, s = read(find("aes", "we signed 2.2 GW of new agreements with data center hyperscalers", filed="2024-08-01"))
        self.assertEqual((s["2.2 GW"], "2.2" in r), ("a power sale, not load", False))


class TestMendThirtyFive(unittest.TestCase):  # session 26023, the Part D sheet's first figures read again
    def test_term_sheet_in_the_parent_bullet(self):  # DTE's slides of 16 December 2024
        r, _ = read(find("dte", "Anticipated load ramping up to 1.4 GW", filed="2024-12-16"))
        self.assertEqual((r["1.4"]["status"], r["110"]["status"]), ("asked", "under agreement"))

    def test_a_customers_load_growing_to_a_figure(self):  # Con Edison's release of 5 November 2026
        r, _ = read(find("coned", "Port Authority Bus Terminal, growing from 5 to 47 MW", filed="2026-11-05"))
        self.assertEqual(r["47"]["status"], "not stated")


class TestMendThirtySix(unittest.TestCase):  # session 26023, Part F's figures read (runs/c940/partf/figures_read.csv)
    def test_a_ten_year_load_growth_forecast(self):  # Edison International's slides of 25 July 2024 (F106)
        r, skipped = read(find("edison", "2024 Distribution System Plan +4.2 GW +5.6 GW", filed="2024-07-25"))
        self.assertNotIn("5.6", r)  # mend 36 made it not stated; mend 65 (eye read 22 K51) leaves it out: a system forecast
        self.assertNotIn("request", skipped.get("5.6 GW", ""))  # what mend 36 mended: never a request

    def test_storage_on_a_plan_slide_is_not_load(self):  # Exelon's slides of 30 October 2026 (F14, F52)
        _, s = read(find("exelon", "Forecast ~$1B 500 MW Not included in plan", filed="2026-10-30"))
        self.assertEqual(s["3.5 GW"], "storage capacity, not load")


class TestMendThirtySeven(unittest.TestCase):  # session 26023, two Known limits
    def test_power_sold_under_innovative_structures(self):  # AES's 10-K of 28 February 2022
        _, s = read(find("aes", "2 GW of other innovative structures", filed="2022-02-28"))
        self.assertEqual(s["2 GW"], "power sold, not load")

    def test_a_slide_label_of_wind_output(self):  # Portland General Electric's slides of 26 April 2024
        r, s = read(find("portland", "Extended Day-Ahead Market", filed="2024-04-26"))
        self.assertEqual(s["1 GW"], "a label of generation output, not load")
        self.assertNotIn("1", r)


class TestMendThirtyEight(unittest.TestCase):  # session 26023, eye read 11 (seed 94011)
    def test_a_solar_energy_center_is_not_load(self):  # Sempra's slides of 2 April 2024 (Oncor)
        _, s = read(find("sempra", "Home to the 1,310 MW Samson", filed="2024-04-02"))
        self.assertEqual(s["1,310 MW"], "a generation project, not load")


def _serving(rec):  # session 26023 (mend 82): what substations accommodate is no longer load; the rules of mends 39
    rec = dict(rec)       # and 53 are tested on the same sentence with "serving" in its place
    rec["sentence"] = rec["sentence"].replace("substations accommodating 100 MWs", "substations serving 100 MWs")
    return rec


class TestMendThirtyNine(unittest.TestCase):  # session 26023, eye read 11 (K17)
    def test_a_panels_state_overrides_a_company_named_elsewhere(self):  # Exelon's slides of 1 August 2024
        r, _ = read(_serving(find("exelon", "Three 115/13kV substations accommodating 100 MWs", filed="2024-08-01")))
        self.assertEqual((r["100"]["parties"], r["100"]["x_utility_basis"]), ("Exelon Corp", "the parent"))


class TestMendForty(unittest.TestCase):  # session 26023, the utility of every row named by a company read whole
    def test_two_companies_named_together(self):  # Alliant's 10-Q of 9 May 2025
        r, _ = read(find("alliant", "IPL's and WPL's currently executed electric service agreements", filed="2025-05-09"))
        self.assertEqual(r["2.1"]["parties"], "Alliant Energy Corp")

    def test_lge_and_ku_together(self):  # PPL's release of 7 August 2026
        r, _ = read(find("ppl", "service territories grew to 13.7 GW", filed="2026-08-07"))
        self.assertEqual(r["13.7"]["parties"], "PPL Corp")

    def test_southerns_operating_companies_together(self):  # Southern Company's 10-K of 19 February 2026
        r, _ = read(find("southern", "the traditional electric operating companies have contracted with new data centers", filed="2026-02-19"))
        self.assertEqual(r["nine"]["parties"], "Southern Co")


class TestMendFortyOne(unittest.TestCase):  # session 26023, the state field
    def test_primarily_in_a_state_is_not_the_figures_state(self):  # AEP's release of 30 July 2026
        r, _ = read(find("aep", "primarily in Texas, bringing total contracted load growth", filed="2026-07-30"))
        self.assertEqual((r["69"]["x_state"], r["69"]["x_state_basis"]), ("", "not stated"))


class TestMendFortyTwo(unittest.TestCase):  # session 26023, eye read 12 (K47)
    def test_a_states_demand_clause_keeps_its_state(self):  # FirstEnergy's release of 28 July 2026
        r, _ = read(find("firstenergy", "with contracted demand at 6.4 GW; West Virginia demand up 137%", filed="2026-07-28"))
        self.assertEqual((r["6.4"]["x_state"], r["4.3"]["x_state"]), ("", "WV"))


class TestMendFortyThree(unittest.TestCase):  # session 26023, the service dates read whole
    def test_a_date_before_to_and_the_next_figure(self):  # AEP's release of 30 July 2026
        r, _ = read(find("aep", "six GW of signed load agreements during the second quarter", filed="2026-07-30"))
        self.assertEqual(r["six"]["x_service_date_words"], "")

    def test_a_date_of_its_peak_demand(self):  # Sempra's slides of 5 November 2025 (Oncor)
        r, _ = read(find("sempra", "606 active requests totaling 226 GW", filed="2025-11-05"))
        self.assertEqual(r["226"]["x_service_date_words"], "")

    def test_a_peak_demand_figure_keeps_its_date(self):  # PPL's release of 6 November 2026 (a guard)
        r, _ = read(find("ppl", "approximately 4 GW of additional peak demand through 2032", filed="2026-11-06"))
        self.assertEqual(r["4"]["x_service_date_words"], "through 2032")


class TestMendFortyFour(unittest.TestCase):  # session 26023, the load kind read whole
    def test_data_centers_named_nearest_before_the_figure(self):  # Pinnacle West's slides of 12 January 2022
        r, _ = read(find("pinnacle", "manufacturing facility in Casa Grande Data centers are projected", filed="2022-01-12"))
        self.assertTrue(r["640"]["x_load_kind"].startswith("data centers (the words before it"))

    def test_other_load_an_exclusion_leaves_out(self):
        import large_load_rows as R
        self.assertTrue(R.load_kind("", " committed data center pipeline, as of Q4 2025 (excludes other large load)", "", "").startswith("data centers (the words after it)"))


class TestMendFortyFive(unittest.TestCase):  # session 26023, the "whose" field read whole
    def test_another_bodys_words_a_bullet_away(self):  # Sempra's slides of 6 August 2024 (Oncor)
        r, _ = read(find("sempra", "Upstream system expansion supports growing 15 GW 25 GW", filed="2024-08-06"))
        self.assertEqual(r["25"]["x_whose"], "the company's")

    def test_a_sub_item_of_another_bodys_forecast(self):  # the same slide: "Includes 24 GW demand in the Permian Basin"
        r, _ = read(find("sempra", "Upstream system expansion supports growing 15 GW 25 GW", filed="2024-08-06"))
        self.assertTrue(r["24"]["x_whose"].startswith("another body's"))

    def test_another_bodys_words_in_the_next_clause(self):
        self.assertEqual(R.whose_of("FPL: Internal forecast, includes 8 GW of large load at FPL through 2032; Dominion Energy VA/NC: PJM Load forecast DOM zone", 34, 38), "the company's")


class TestMendFortySix(unittest.TestCase):  # session 26023, Part F's new figures after mend 45
    def test_an_iso_named_in_another_clause(self):  # NextEra's slides of 18 May 2026
        r, _ = read(find("nextera", "includes 8 GW of large load at FPL through 2032; Dominion Energy VA/NC: PJM Load forecast", filed="2026-05-18"))
        self.assertEqual((r["8"]["parties"], r["8"]["x_grid"]), ("Florida Power & Light Co", "FPL"))


class TestMendFortyEight(unittest.TestCase):  # session 26023, the "not stated" rows read whole (mend 47 was not kept)
    def test_a_new_load_the_regulator_approved(self):  # Otter Tail's earnings release (8-K) of 15 February 2022
        r, _ = read(find("ottertail", "Demand from this new customer is expected to be 100 MW", filed="2022-02-15"))
        self.assertEqual(r["100"]["status"], "under agreement")


class TestMendFortyNine(unittest.TestCase):  # session 26023, Part F's figures after mend 45
    def test_a_figure_at_another_parents_company(self):  # Dominion's slides of 18 May 2026
        r, _ = read(find("dominion", "includes 8 GW of large load at FPL through 2032", filed="2026-05-18"))
        x = r["8"]
        self.assertEqual((x["parties"], x["x_state"], x["x_grid"]), ("Dominion Energy Inc", "FL", "FPL"))
        self.assertTrue(x["x_whose"].startswith("another company's"))

    def test_the_same_words_in_the_owners_filing(self):  # NextEra's own slides: FPL is its own company (a guard)
        r, _ = read(find("nextera", "includes 8 GW of large load at FPL through 2032; Dominion Energy VA/NC: PJM Load forecast", filed="2026-05-18"))
        self.assertEqual((r["8"]["parties"], r["8"]["x_whose"]), ("Florida Power & Light Co", "the company's"))


class TestMendFifty(unittest.TestCase):  # session 26023, eye read 13 (K51)
    def test_the_same_figure_in_the_sentence_before(self):  # Portland General's slides of 17 February 2026
        r, _ = read(find("portland", "1.7 GW of additional incremental large load requests through 2028 and 2032 430 MW", filed="2026-02-17"))
        self.assertEqual((r["430"]["status"], r["1.7"]["status"]), ("under agreement", "asked"))


class TestMendFiftyOne(unittest.TestCase):  # session 26023, the asked rows over 10 GW read whole
    def test_forecast_data_submitted_to_a_planner(self):  # Oncor's earnings release (8-K) of 7 May 2026
        r, _ = read(find("sempra", "Oncor submitted 122 gigawatts of large load forecast data", filed="2026-05-07"))
        self.assertEqual((r["122"]["status"], r["5.2"]["status"]), ("not stated", "not stated"))


class TestMendFiftyTwo(unittest.TestCase):  # session 26023, the under-agreement rows over 5 GW read whole
    def test_expected_figure_takes_no_stage_from_the_figure_before(self):  # CenterPoint's release of 23 April 2026
        r, _ = read(find("centerpoint", "expecting 8 gigawatts of data center load to be energized", filed="2026-04-23"))
        self.assertEqual((r["12.2"]["status"], r["8"]["status"]), ("under agreement", "not stated"))

    def test_figure_after_a_legend_of_two_stage_labels(self):  # FirstEnergy's deck of 30 July 2025
        r, _ = read(find("firstenergy", "Pipeline Contracted 5,650 14,365 MW", filed="2025-07-30"))
        self.assertEqual(r["14,365"]["status"], "not stated")


class TestMendFiftyThree(unittest.TestCase):  # session 26023, eye read 14
    def test_sentence_naming_other_states_sets_the_parents_state_aside(self):  # K25, NextEra of 21 October 2026
        r, _ = read(find("nextera", "three federal hub projects with two in Texas and one in Pennsylvania", filed="2026-10-21"))
        self.assertEqual((r["16.5"]["x_state"], r["16.5"]["x_grid"]), ("", ""))

    def test_several_states_of_one_balancing_authority_keep_it(self):  # guard: Exelon of 1 August 2024, all in PJM
        r, _ = read(_serving(find("exelon", "accommodating 100 MWs of new and existing customer load", filed="2024-08-01")))
        self.assertEqual(r["100"]["x_grid"], "PJM")

    def test_progress_toward_definitive_agreements_is_asked(self):  # K46, Black Hills of 5 August 2026
        r, _ = read(find("brighthorizon", "Progressing toward completion of multiple definitive agreements", filed="2026-08-05"))
        self.assertEqual(r["1.8"]["status"], "asked")


class TestMendFiftyFive(unittest.TestCase):  # session 26023, the rows marked another body's read again
    def test_chart_title_footnote_mark_and_unit_is_no_figure(self):  # NextEra's merger slides of 18 May 2026
        r, skipped = read(find("nextera", "Dominion VA FPL Large Load Pipeline 1 GW", filed="2026-05-18"))
        self.assertNotIn("1", r)
        self.assertIn("a chart title's footnote mark and unit, not a figure", skipped.values())


class TestMendFiftySix(unittest.TestCase):  # session 26023, the rows marked another body's read again
    def test_another_bodys_figure_takes_no_state_from_eia861(self):  # NextEra's merger release of 18 May 2026
        r, _ = read(find("nextera", "more than 130 GW of large-load opportunities in its pipeline, the combined company", filed="2026-05-18"))
        self.assertTrue(r["130"]["x_whose"].startswith("another body's"))
        self.assertEqual((r["130"]["x_state"], r["130"]["x_grid"]), ("", ""))


class TestMendFiftySeven(unittest.TestCase):  # session 26023, eye read 15 K7
    def test_list_items_by_state_label(self):  # Exelon's slides of 12 February 2026: "IL: Tract plans for 1GW Data Center"
        r, _ = read(find("exelon", "IL: Tract plans for 1GW Data Center", filed="2026-02-12"))
        self.assertEqual((r["1"]["parties"], r["1"]["x_state"]), ("Exelon Corp", "IL"))

    def test_last_long_item_gives_no_state(self):  # guard: "IL: Digital Realty New Substation 17+ GW large load pipeline ..."
        r, _ = read(find("exelon", "IL: Digital Realty New Substation 17+ GW large load pipeline", filed="2025-07-31"))
        self.assertEqual(r["17"]["x_state"], "")


class TestMendFiftyEight(unittest.TestCase):  # session 26023, the Known limits read whole (Colstrip)
    def test_ownership_share_beside_the_figure(self):  # NorthWestern's slides of 3 September 2025
        r, skipped = read(find("northwestern", "760 MW Existing Ownership Montana Average Load 222 MW", filed="2025-09-03"))
        self.assertNotIn("222", r)
        self.assertNotIn("370", r)

    def test_shares_named_to_the_sellers_after_an_ownership_change(self):  # NorthWestern's slides of 5 June 2025
        r, skipped = read(find("northwestern", "222 MW 222 MW 370 MW Avista & Puget Sound Energy", filed="2025-06-05"))
        self.assertNotIn("222", r)
        self.assertNotIn("370", r)


class TestMendFiftyNine(unittest.TestCase):  # session 26023, eye read 18: chain 900's FirstEnergy statements
    def test_beyond_a_forecast_year_names_no_year(self):  # FirstEnergy's deck of 30 July 2025
        import importlib.util
        root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        spec = importlib.util.spec_from_file_location("c925_build_table_m59", os.path.join(root, "runs", "c925", "build_table.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        rows, _ = m.fe_rows({})
        got = {(r["mw"], r["x_service_year"], r["x_service_date_words"]) for r in rows if r["event_date"] == "2025-07-30"}
        self.assertIn(("11130", "", "beyond 2029F"), got)
        # the 6,115 MW of February 2025 that this deck compares with is no row since mend 133 (C940-304)
        self.assertIn(("2695", "2029", "2029F"), got)


class TestMendSixty(unittest.TestCase):  # session 26023, eye read 19: chain 900's Exelon statements
    def test_phase_1_additions_are_in_study(self):  # Exelon's decks of 1 May and 31 July 2025
        import importlib.util
        root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        spec = importlib.util.spec_from_file_location("c925_build_table_m60", os.path.join(root, "runs", "c925", "build_table.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        rows, _ = m.exelon_rows({})
        got = {(r["event_date"], r["mw"]): r["status"] for r in rows}
        self.assertEqual(got[("2025-05-01", "4000")], "in study")
        self.assertEqual(got[("2025-07-31", "5000")], "in study")
        self.assertEqual(got[("2026-07-30", "11000")], "not stated")  # high probability load stays not stated (the default)


class TestMendSixtyFour(unittest.TestCase):  # session 26023, the read of figures not taken for want of a load word
    def test_agreements_and_letters_of_authorization_are_load(self):  # Dominion's slides of 18 May 2026
        r, skipped = read(find("dominion", "Dominion VA includes 10.4 GW under Electric Service Agreements", filed="2026-05-18"))
        self.assertEqual(r["10.4"]["status"], "under agreement")
        self.assertEqual(r["11.1"]["status"], "under agreement")
        self.assertEqual(r["10.4"]["parties"], "Virginia Electric & Power Co")

    def test_another_parents_company_named_before_the_figure(self):  # NextEra's copy of the same slide
        r, skipped = read(find("nextera", "Dominion VA includes 10.4 GW under Electric Service Agreements", filed="2026-05-18"))
        self.assertEqual(r["10.4"]["x_state"], "")  # not FPL's Florida
        self.assertTrue(r["10.4"]["x_whose"].startswith("another company's, by the words before it"))

    def test_an_agreement_figure_carries_no_figure_500_characters_on(self):  # "60 GW 51 GW 21 GW" on the same slide
        r, skipped = read(find("nextera", "Dominion VA includes 10.4 GW under Electric Service Agreements", filed="2026-05-18"))
        self.assertNotIn("60", r)
        self.assertNotIn("21", r)

    def test_storage_agreements_stay_out(self):  # TXNM's 10-K of 28 February 2025: "three ESAs of 100 MW, 100 MW, and 50 MW"
        r, skipped = read(find("txnm", "three ESAs of 100 MW", filed="2025-02-28"))
        self.assertNotIn("50", r)


class TestMendSixtyFive(unittest.TestCase):  # session 26023, eye read 22 K51
    def test_a_system_load_forecast_by_its_ev_legend(self):  # Edison's slides of 28 February 2025
        r, skipped = read(find("edison", "+4.2 GW +5.6 GW EV Load Non-EV Load", filed="2025-02-28"))
        self.assertNotIn("5.6", r)
        self.assertEqual(skipped.get("5.6 GW"), "not load: a system load forecast (EV and non-EV load)")


class TestMendSixtySix(unittest.TestCase):  # session 26023, eye read 22 D34
    def test_advanced_discussions_on_a_figure(self):  # NextEra's release of 24 July 2026
        r, skipped = read(find("nextera", "Of that, FPL is in advanced discussions on 12 GW", filed="2026-07-24"))
        self.assertEqual(r["12"]["status"], "asked")


class TestMendSixtySeven(unittest.TestCase):  # session 26023, eye read 24 K16
    def test_a_label_of_other_load_right_before_the_figure(self):  # Sempra's deck of 5 November 2026
        rec = find("sempra", "Potential increase to current 2 57% Oncor system peak load Utility + Government 4 GW", filed="2026-11-05")
        out, _ = R.rows_of(rec, OPS, UL, PAR)
        ug = [r for r in out if r["mw"] == "4000" and "Utility Government" in r["x_measure_words"]]
        self.assertTrue(ug)
        self.assertTrue(all(r["x_load_kind"].startswith("not data centers (the label right before it: Utility + Government") for r in ug))

    def test_not_from_the_words_after(self):  # Oil + Gas's 4 GW in the deck of 5 November 2025 keeps its own label
        k = R.load_kind("Data Cen ter / IT 356 210 GW Oil + Gas 101 ", " GW Utility + Government 93 3 GW", "", "")
        self.assertTrue(k.startswith("not data centers"))
        self.assertNotIn("Utility", k)


class TestMendSixtyNine(unittest.TestCase):  # session 26023, eye read 25 K18 (mend 68 not kept)
    def test_a_data_center_cell_of_a_queue_table(self):  # Sempra's deck of 5 November 2025
        r, _ = read(find("sempra", "Active Requests Load Data Cen ter / IT 356 210 GW Oil + Gas", filed="2025-11-05"))
        self.assertTrue(r["210"]["x_load_kind"].startswith("data centers (the label right before it"))
        self.assertTrue(r["4"]["x_load_kind"].startswith("not data centers"))  # Oil + Gas's own cell

    def test_not_a_non_data_center_label(self):
        self.assertFalse(R.load_kind("Non-Data Center 120 ", " GW", "", "").startswith("data centers"))


class TestMendSeventy(unittest.TestCase):  # session 26023, eye read 26 K13
    def test_a_date_right_before_the_figure(self):  # FirstEnergy's Ohio slide of 8 November 2024
        r, _ = read(find("firstenergy", "Projected data center growth through 2033 of +4,000MW", filed="2024-11-08"))
        self.assertEqual(r["4,000"]["x_service_date_words"], "through 2033")
        self.assertEqual(r["4,000"]["x_service_year"], "2033")


class TestMendSeventyOne(unittest.TestCase):  # session 26023, eye read 26 K39
    def test_an_increase_is_not_load(self):  # FirstEnergy's slide of 28 July 2026
        r, skipped = read(find("firstenergy", "WV Data Center demand(1) increased 137%, or 2.5 GW", filed="2026-07-28"))
        self.assertNotIn("2.5", r)
        self.assertTrue(skipped.get("2.5 GW", "").startswith("not load: a change"))


class TestMendSeventyTwo(unittest.TestCase):  # session 26023, eye read 27 K31
    def test_industrial_load_holding_data_centers(self):  # CenterPoint's release of 23 April 2026
        r, _ = read(find("centerpoint", "Announces 12.2 gigawatts of firmly committed industrial load at Houston Electric", filed="2026-04-23"))
        self.assertFalse(r["12.2"]["x_load_kind"].startswith("not data centers"))

    def test_both_named_and_data_centers_nearest(self):
        self.assertTrue(R.load_kind("", " of firmly committed industrial load and increased its data center load forecast", "", "").startswith("data centers and other load"))
        self.assertTrue(R.load_kind("12 gigawatts of firmly committed industrial load, now expecting data center load of ", " to be energized", "", "").startswith("data centers (the words before it, nearest)"))
        self.assertTrue(R.load_kind("", " of load from other industrial sectors", "", "").startswith("not data centers"))


class TestMendSeventyThree(unittest.TestCase):  # session 26023, eye read 30 K16
    def test_a_label_with_a_count_of_requests(self):  # Oncor's slide of 3 March 2025
        r, _ = read(find("sempra", "Government: 4 requests totaling to 14MW", filed="2025-03-03"))
        self.assertTrue(r["14"]["x_load_kind"].startswith("not data centers (the label right before it: Government)"))

    def test_data_center_requests_untouched(self):
        self.assertFalse(R.load_kind("Data Center/IT: 228 requests totaling ", " of load", "", "").startswith("not data centers"))


class TestMendSeventyFour(unittest.TestCase):  # session 26023, eye reads 28 K24, 31 K35, 33 K31
    def test_a_chart_whose_labels_follow_its_values(self):  # Oncor's Batch Zero chart, 5 November 2026
        r, _ = read(find("sempra", "Studied Load Energized Studied Load Energized", filed="2026-11-05"))
        # session 26023 (mend 104): 17 and 8 GW, the Q2-2026 column, are left out as the quarter before; Q3's keep the labels
        self.assertEqual([r[k]["status"] for k in ("21", "10")], ["in study", "in service"])
        self.assertNotIn(r.get("44", {}).get("status"), ("in study", "in service"))  # the chart's total takes no label of the values before it

    def test_unequal_runs_untouched(self):
        s = "Q2 17 GW 8 GW 21 GW Studied Load Energized of requests"
        self.assertNotEqual(R.stage_of("Q2 ", " ", s, "", 3)[2], "the chart's label in its place")


class TestMendSeventySix(unittest.TestCase):  # session 26023, the re-read of rows whose reading was never read right
    def test_rows_of_an_active_requests_table(self):  # Oncor, 26 February 2026: "Oil + Gas 114 4 GW"
        r, _ = read(find("sempra", "Oncor LC&I queue nearly doubled year-over-year to 273 GW", filed="2026-02-26"))
        self.assertEqual(r["4"]["status"], "asked")
        self.assertTrue(r["4"]["x_load_kind"].startswith("not data centers (the label right before it: Oil + Gas)"))

    def test_the_count_does_not_hide_the_label(self):  # Oncor, 5 November 2025: "Utility + Government 93 3 GW Manufacturing"
        r, _ = read(find("sempra", "Active Requests Load Data Cen", filed="2025-11-05"))
        self.assertTrue(r["3"]["x_load_kind"].startswith("not data centers (the label right before it: Utility + Government)"))
        s = "Active Requests Load Manufacturing 2025 6 GW"  # a year is not a count
        self.assertFalse(R.load_kind("Active Requests Load Manufacturing 2025 ", " GW", s, "").startswith("not data centers (the label right before"))


class TestMendSeventySeven(unittest.TestCase):  # session 26023, eye read 40 N11
    def test_every_item_of_a_list_whose_last_item_is_load(self):  # Oncor, 6 August 2026
        r, skipped = read(find("sempra", "~9 GW with technical studies validated by ERCOT", filed="2026-08-06"))
        self.assertEqual(r["9"]["status"], "in study")
        self.assertEqual(r["8"]["status"], "in service")
        self.assertNotIn("9 GW", skipped)

    def test_no_list_head_no_change(self):  # without "Includes:" the first item stays out
        rec = dict(find("sempra", "~9 GW with technical studies validated by ERCOT", filed="2026-08-06"))
        rec["sentence"] = "We see ~9 GW with technical studies validated by ERCOT, and ~10 GW with technical studies that will become studied load."
        r, skipped = read(rec)
        self.assertNotIn("9", r)
        self.assertEqual([w for f, w in skipped.items() if f.startswith("9")], ["no load word beside the figure"])


class TestMendSeventyEight(unittest.TestCase):  # session 26023, the "no load word" figures of sentences with rows (S22)
    def test_additional_load_names_the_figure_before_it_load(self):  # FirstEnergy's 10-Q of 28 October 2026
        r, _ = read(find("firstenergy", "has contracted approximately 8 GWs of capacity", filed="2026-10-28"))
        self.assertEqual(r["8"]["status"], "under agreement")
        self.assertEqual(r["4"]["status"], "asked")

    def test_not_across_a_clause_break(self):  # a semicolon between them: the first stays out
        rec = dict(find("firstenergy", "has contracted approximately 8 GWs of capacity", filed="2026-10-28"))
        rec["sentence"] = "FirstEnergy has contracted approximately 8 GWs of capacity; it was in active negotiations concerning approximately 4 GWs of additional load."
        r, skipped = read(rec)
        self.assertNotIn("8", r)


class TestMendSeventyNine(unittest.TestCase):  # session 26023, the "no load word" figures of sentences with rows (S20)
    def test_tsas_of_a_figure_are_load_under_agreement(self):  # Exelon's deck of 12 February 2026, a dated headline
        r, _ = read(find("exelon", "ComEd Announces New TSAs of 6.5+ GW", filed="2026-02-12"))
        self.assertEqual(r["6.5"]["status"], "under agreement")
        self.assertEqual(r["6.5"]["x_state"], "IL")

    def test_without_tsas_the_next_headline_still_counts(self):  # the same headline with no agreement named stays out
        rec = dict(find("exelon", "ComEd Announces New TSAs of 6.5+ GW", filed="2026-02-12"))
        rec["sentence"] = "January 6, 2026 IL: ComEd Announces New Projects of 6.5+ GW July 31, 2025 IL: Prologis Community Solar Launch"
        r, _ = read(rec)
        self.assertNotIn("6.5", r)


class TestMendEighty(unittest.TestCase):  # session 26023, the "not load" figures of sentences with rows (S11)
    def test_contracted_after_the_figure_is_load(self):  # CMS's deck of 31 July 2025
        r, _ = read(find("cms", "Switch ~230 MW contracted", filed="2025-07-31"))
        self.assertEqual(r["230"]["status"], "under agreement")

    def test_a_resource_word_right_before_still_decides(self):
        rec = dict(find("cms", "Switch ~230 MW contracted", filed="2025-07-31"))
        rec["sentence"] = "Heartland wind farm ~230 MW contracted"
        r, skipped = read(rec)
        self.assertNotIn("230", r)


class TestMendEightyOne(unittest.TestCase):  # session 26023, the thresholds of sentences with rows (S1)
    def test_additional_load_requests_of_a_figure_plus(self):  # Black Hills's deck of 5 November 2025
        r, _ = read(find("brighthorizon", "additional load requests of 2.5 GW+", filed="2025-11-05"))
        self.assertEqual(r["2.5"]["status"], "asked")

    def test_a_threshold_in_parentheses_stays(self):  # Exelon's deck of 12 February 2026: Delaware's bill
        _, skipped = read(find("exelon", "requiring large load customers (30+ GW)", filed="2026-02-12"))
        self.assertEqual(skipped.get("30+ GW"), "a threshold, not load")


class TestMendEightyTwo(unittest.TestCase):  # session 26023, eye read 42 K29
    def test_what_substations_accommodate_is_not_load(self):  # Exelon's slides of 1 August 2024
        r, skipped = read(find("exelon", "substations accommodating 100 MWs", filed="2024-08-01"))
        self.assertNotIn("100", r)
        self.assertEqual(skipped.get("100 MWs"), "what transmission can carry, not load")

    def test_a_contract_to_accommodate_stays(self):  # the same sentence, "substations" not named
        rec = dict(find("exelon", "substations accommodating 100 MWs", filed="2024-08-01"))
        rec["sentence"] = rec["sentence"].replace("Three 115/13kV substations accommodating", "An agreement accommodating")
        r, skipped = read(rec)
        self.assertNotEqual(skipped.get("100 MWs"), "what transmission can carry, not load")


class TestMendEightyThree(unittest.TestCase):  # session 26023, the readings new since reread74
    def test_the_next_table_rows_label_is_not_the_figures_kind(self):  # Oncor's deck of 26 February 2026
        r, _ = read(find("sempra", "At least 38 GW of large load currently expected", filed="2026-02-26"))
        self.assertEqual(r["38"]["x_load_kind"], "large load; the sentence names data centers")
        self.assertEqual(r["273"]["x_load_kind"], "large load; the sentence names data centers")

    def test_a_label_without_its_count_still_decides(self):  # guard: the same words with the row's count taken away
        rec = dict(find("sempra", "At least 38 GW of large load currently expected", filed="2026-02-26"))
        rec["sentence"] = rec["sentence"].replace("included in Oil + Gas 114 4 GW", "included in Oil + Gas; 4 GW")
        r, _ = read(rec)
        self.assertTrue(r["38"]["x_load_kind"].startswith("not data centers"))


class TestMendEightyFour(unittest.TestCase):  # session 26023, stages carried across an item boundary (I3)
    def test_executed_a_figure_agreement_is_its_own_stage(self):  # DTE's deck of 30 April 2026
        r, _ = read(find("dte", "executed 1 GW agreement with Google", filed="2026-04-30"))
        self.assertEqual((r["1"]["status"], r["1"]["x_stage_words"], r["1"]["x_stage_basis"]),
                         ("under agreement", "executed 1 GW agreement", "the sentence"))

    def test_executed_without_an_agreement_after_does_not_decide(self):  # guard: "executed 1 GW of new load"
        rec = dict(find("dte", "executed 1 GW agreement with Google", filed="2026-04-30"))
        rec["sentence"] = rec["sentence"].replace("executed 1 GW agreement with Google", "executed 1 GW of new load with Google")
        r, _ = read(rec)
        self.assertNotEqual(r.get("1", {}).get("x_stage_words"), "executed 1 GW of new load")


class TestMendEightyFive(unittest.TestCase):  # session 26023, rows with no state whose sentence names one (S11 to S13)
    def test_a_commission_named_in_full_gives_its_state(self):  # MDU's release of 8 August 2024
        r, _ = read(find("mdu", "filed with the North Dakota Public Service Commission an electric service agreement", filed="2024-08-08"))
        self.assertEqual((r["225"]["x_state"], r["225"]["x_state_basis"]), ("ND", "the state commission the sentence names"))

    def test_a_place_with_its_postal_code_gives_its_state(self):  # DTE's deck of 17 February 2026
        r, _ = read(find("dte", "Oracle's new data center in Saline Township, MI", filed="2026-02-17"))
        self.assertEqual((r["1.4"]["x_state"], r["1.4"]["x_state_basis"]), ("MI", "the place the sentence names, with its state"))

    def test_a_companys_name_still_gives_no_state(self):  # guard: "North Dakota Public" alone is a name, not a commission
        rec = dict(find("mdu", "filed with the North Dakota Public Service Commission an electric service agreement", filed="2024-08-08"))
        rec["sentence"] = rec["sentence"].replace("North Dakota Public Service Commission", "North Dakota Public Finance Authority")
        r, _ = read(rec)
        self.assertEqual(r["225"]["x_state"], "")


class TestMendEightySix(unittest.TestCase):  # session 26023, one grid under two labels
    def test_an_iso_named_takes_eia_861s_code(self):  # Evergy's release of 5 November 2026 ("the Southwest Power Pool")
        r, _ = read(find("evergy", "expected to drive ~250 megawatts of incremental load", filed="2026-11-05"))
        self.assertEqual((r["250"]["x_grid"], r["250"]["x_grid_basis"]), ("SWPP", "named in the text read before it"))  # mend 137: the release's quote before it names the Southwest Power Pool

    def test_pjm_keeps_its_name(self):  # guard: PJM's name is its code (Exelon's slides of 1 August 2024, read with "serving")
        r, _ = read(_serving(find("exelon", "accommodating 100 MWs of new and existing customer load", filed="2024-08-01")))
        self.assertEqual(r["100"]["x_grid"], "PJM")


class TestMendEightySeven(unittest.TestCase):  # session 26023, eye read 45 (K58)
    def test_a_count_of_one_states_customers_gives_the_state(self):  # FirstEnergy's NJ slide of 8 November 2024
        r, _ = read(find("firstenergy", "4 large load studies >500MW in 2024 estimated at +2,700MW", filed="2024-11-08"))
        self.assertEqual((r["2,700"]["x_state"], r["2,700"]["x_state_basis"]), ("NJ", "the state whose customers the sentence counts"))

    def test_two_states_customers_give_none(self):  # guard: the WV and MD slide counts both states' customers
        r, _ = read(find("firstenergy", "22 large load studies >500MW in 2024 estimated at +17,500MW", filed="2024-11-08"))
        self.assertEqual(r["17,500"]["x_state"], "")


class TestMendEightyEight(unittest.TestCase):  # session 26023, the consistency read of table87
    def test_black_hills_wyoming_electric_is_its_cheyenne_utility(self):  # Black Hills's 10-Q of 6 August 2026
        r, _ = read(find("brighthorizon", "a 1.8 GW data center under Wyoming Electric's LPCS Tariff", filed="2026-08-06"))
        self.assertEqual((r["1.8"]["parties"], r["1.8"]["x_state"]), ("Cheyenne Light Fuel & Power", "WY"))

    def test_a_company_named_far_after_the_figure_in_a_sentence_of_several_states(self):  # guard: slides of 4 February 2026
        r, _ = read(find("brighthorizon", "Increased data center pipeline to 3 GW+ of load requests", filed="2026-02-04"))
        self.assertNotEqual(r["3"]["parties"], "Cheyenne Light Fuel & Power")
        self.assertEqual(r["3"]["x_state"], "")


class TestMendEightyNine(unittest.TestCase):  # session 26023, the consistency read of table88
    def test_the_label_says_the_text_before_names_data_centers(self):  # Ameren's 10-Q of 8 May 2026
        r, _ = read(find("ameren", "Construction agreements have been signed with developers representing 3.4 gigawatts", filed="2026-05-08"))
        self.assertEqual(r["3.4"]["x_load_kind"], "large load; the text read before it names data centers")

    def test_a_sentence_naming_data_centers_keeps_its_label(self):  # guard: Alliant's release of 1 May 2026
        r, _ = read(find("alliant", "approximately 370 megawatts of contracted demand", filed="2026-05-01"))
        self.assertEqual(r["370"]["x_load_kind"], "large load; the sentence names data centers")


class TestMendNinety(unittest.TestCase):  # session 26023, rows with no service date whose figure a year follows
    def test_an_items_start_date_dates_its_first_load(self):  # NorthWestern's slides of 13 February 2025
        r, _ = read(find("northwestern", "Company: Confidential Data Center Developer", filed="2025-02-13"))
        self.assertEqual((r["50"]["x_service_date_words"], r["50"]["x_service_year"]), ("Start Date: Mid-2027", "2027"))

    def test_the_load_it_grows_to_takes_no_start_date(self):  # guard: the same item's 250 MW
        r, _ = read(find("northwestern", "Company: Confidential Data Center Developer", filed="2025-02-13"))
        self.assertEqual(r["250"]["x_service_date_words"], "")


class TestMendNinetyOne(unittest.TestCase):  # session 26023, rows with no service date whose figure a year follows
    def test_a_forecast_year_before_the_measure_dates_the_figure(self):  # FirstEnergy's FactBook of 28 April 2026
        r, _ = read(find("firstenergy", "2035F Contracted demand of 4.3 GW", filed="2026-04-28"))
        self.assertEqual((r["4.3"]["x_service_date_words"], r["4.3"]["x_service_year"]), ("2035F", "2035"))

    def test_between_now_and_a_year_dates_the_figure(self):  # PPL's 10-K of 28 February 2025
        r, _ = read(find("ppl", "increases by 2,000 megawatts between now and 2032", filed="2025-02-28"))
        self.assertEqual((r["2,000"]["x_service_date_words"], r["2,000"]["x_service_year"]), ("between now and 2032", "2032"))


class TestMendNinetyTwo(unittest.TestCase):  # session 26023, eye read 46 (K2, K6)
    def test_the_text_before_names_the_one_state(self):  # MDU's 10-Q of 3 August 2023 (Applied Digital, Ellendale)
        r, _ = read(find("mdu", "At full capacity, the data center requires 180 megawatts", filed="2023-08-03"))
        self.assertEqual((r["180"]["x_state"], r["180"]["x_state_basis"]), ("ND", "the text read before it names the state"))

    def test_not_when_the_sentence_names_the_companies(self):  # guard: Alliant's IPL and WPL (Iowa and Wisconsin)
        r, _ = read(find("alliant", "IPL's and WPL's currently executed electric service agreements", filed="2025-05-09"))
        self.assertEqual(r["2.1"]["x_state"], "")

    def test_not_when_the_sentence_speaks_of_several_companies(self):  # guard: Southern's operating companies
        r, _ = read(find("southern", "covering approximately nine GWs of electric load", filed="2026-02-19"))
        self.assertEqual(r["nine"]["x_state"], "")


class TestMendNinetyThree(unittest.TestCase):  # session 26023, eye read 46 (K49)
    def test_a_total_takes_no_state_named_beside_another_figure(self):  # Alliant's release of 1 May 2026
        r, _ = read(find("alliant", "total contracted data center demand is now approximately 3.4 GW", filed="2026-05-01"))
        self.assertEqual((r["3.4"]["x_state"], r["3.4"]["x_state_basis"]), ("", "not stated (the state named is another figure's)"))

    def test_the_figure_beside_the_state_keeps_it(self):  # guard: the same sentence's 370 MW in Iowa
        r, _ = read(find("alliant", "total contracted data center demand is now approximately 3.4 GW", filed="2026-05-01"))
        self.assertEqual(r["370"]["x_state"], "IA")


class TestMendNinetyFour(unittest.TestCase):  # session 26023, eye read 46 (K41)
    def test_the_lists_heading_names_the_state(self):  # NorthWestern's slides of 18 May 2026
        r, _ = read(find("northwestern", "Company: Atlas Power ▪ Study Load: 75 MW ramping to 150 MW", filed="2026-05-18"))
        self.assertEqual((r["75"]["x_state"], r["75"]["x_state_basis"]), ("MT", "the list's heading names the state"))

    def test_a_heading_naming_no_state_gives_none(self):  # guard: the slides of 5 June 2025 ("Large Load Customers")
        r, _ = read(find("northwestern", "Company: Sabey Data Centers ▪ Load: 50 MW expected to grow to 250 MW", filed="2025-06-05"))
        self.assertEqual(r["50"]["x_state"], "")


class TestMendNinetyFive(unittest.TestCase):  # session 26023, eye read 47 (K43)
    def test_washington_the_state_in_the_text_before(self):  # Avista's 8-K of 2 June 2026
        r, _ = read(find("avista", "The Customer is seeking an initial load demand of 125 megawatts", filed="2026-06-02"))
        self.assertEqual((r["125"]["x_state"], r["125"]["x_state_basis"]), ("WA", "the text read before it names the state"))

    def test_port_washington_is_not_the_state(self):  # guard: WEC's slides of 6 February 2026, Vantage in Port Washington
        r, _ = read(find("wec", "1.3 GW of Demand Forecasted through 2030 Vantage Data Centers", filed="2026-02-06"))
        self.assertEqual(r["1.3"]["x_state"], "")

    def test_other_washingtons_are_not_the_state(self):  # guard: Entergy's Washington Parish; the capital
        for t in ("in Washington Parish.", "in Washington, D.C.", "in Port Washington", "George Washington"):
            self.assertIsNone(R.WA_NAME.search(t), t)
        self.assertIsNotNone(R.WA_NAME.search("in our Washington service territory."))


class TestMendNinetySix(unittest.TestCase):  # session 26023, the grid against the state (runs/c940/grid_vs_state.out)
    def test_the_states_one_company_gives_its_balancing_authority(self):  # NorthWestern's slides of 18 May 2026
        r, _ = read(find("northwestern", "Company: Atlas Power ▪ Study Load: 75 MW ramping to 150 MW", filed="2026-05-18"))
        self.assertEqual((r["75"]["x_grid"], r["75"]["x_grid_basis"]),
                         ("NWMT", "the parent's companies in the state, their one balancing authority in EIA-861"))

    def test_a_company_with_several_gives_none(self):  # guard: Montana-Dakota Utilities is in MISO, SWPP and WACM
        r, _ = read(find("mdu", "At full capacity, the data center requires 180 MW", filed="2026-02-20"))
        self.assertEqual((r["180"]["x_state"], r["180"]["x_grid"]), ("ND", ""))

    def test_another_bodys_figure_gives_none(self):  # guard: the merged NextEra and Dominion pipeline, named Virginia
        r, _ = read(find("dominion", "World-class supply chain with unmatched buying power paragraph text 130+ GW large load", filed="2026-05-18"))
        self.assertEqual(r["130"]["x_grid"], "")


class TestMendNinetySeven(unittest.TestCase):  # session 26023, the peaks read (runs/c940/peaks_read.out)
    def test_a_table_rows_figure_is_load_whatever_follows(self):  # Oncor's "Other 26 5 GW", 26 February 2026
        r, _ = read(find("sempra", "Other 26 5 GW represents ~60% increase", filed="2026-02-26"))
        self.assertEqual((r["5"]["status"], r["5"]["x_state"]), ("asked", "TX"))

    def test_the_peak_beside_it_stays_out(self):  # guard: "Oncor's current peak demand of 31 GW" in the same sentence
        _, sk = read(find("sempra", "Other 26 5 GW represents ~60% increase", filed="2026-02-26"))
        self.assertEqual(sk["31 GW"], "a peak, not large load")


def drop_repeats():
    spec_b = importlib.util.spec_from_file_location("c925_build_c940m98", os.path.join(C925, "build_table.py"))
    B = importlib.util.module_from_spec(spec_b)
    spec_b.loader.exec_module(B)
    return B.drop_repeats


class TestMendNinetyEight(unittest.TestCase):  # session 26023, after mend 97
    NEEDLE = "Manufacturing 29 5 GW Other 27 4 GW"

    def test_other_is_the_tables_label(self):  # Oncor's "Active Requests Load" table, 5 November 2025
        out, _ = R.rows_of(find("sempra", self.NEEDLE, filed="2025-11-05"), OPS, UL, PAR)
        kinds = sorted(x["x_load_kind"] for x in out if x["x_value_as_written"] == "4")
        self.assertIn("not data centers (the label right before it: Other)", kinds)

    def test_two_labels_are_two_rows(self):  # "Oil + Gas 101 4 GW" and "Other 27 4 GW"
        out, _ = R.rows_of(find("sempra", self.NEEDLE, filed="2025-11-05"), OPS, UL, PAR)
        kept = drop_repeats()(out, [])
        self.assertEqual(sum(1 for x in kept if x["mw"] == "4000"), 2)

    def test_a_restated_figure_is_one_row(self):  # guard: "Utility: 73 Requests totaling 3 GW" and the chart's "Utility / Government 3 GW"
        out, _ = R.rows_of(find("sempra", "Utility: 73 Requests totaling 3 GW", filed="2025-03-03"), OPS, UL, PAR)
        kept = drop_repeats()(out, [])
        self.assertEqual(sum(1 for x in kept if x["mw"] == "3000"), 1)


class TestMendNinetyNine(unittest.TestCase):  # session 26023, eye read 50 (K28)
    def test_two_companies_named_together_give_their_shared_state(self):  # PPL, LG&E and KU, 7 August 2026
        r, _ = read(find("ppl", "of which 11.6 GW are tied to data center opportunities", filed="2026-08-07"))
        self.assertEqual((r["11.6"]["x_state"], r["11.6"]["x_grid"]), ("KY", "LGEE"))
        self.assertEqual(r["11.6"]["x_state_basis"], "the companies named together, their one shared state in EIA-861")

    def test_companies_with_no_shared_state_give_none(self):  # guard: Alliant's IPL and WPL, Iowa and Wisconsin
        r, _ = read(find("alliant", "the recently executed electric service agreemen", filed="2025-11-07"))
        self.assertEqual(r["900"]["x_state"], "")


class TestMendHundred(unittest.TestCase):  # session 26023, the read of rows with no state
    def test_the_grid_named_gives_its_one_state(self):  # CenterPoint, 28 July 2026: ERCOT is only Houston Electric's
        r, _ = read(find("centerpoint", "submitted over 17 gigawatts of large load projects through ERCOT's Batch Zero", filed="2026-07-28"))
        self.assertEqual((r["17"]["x_state"], r["17"]["x_grid"]), ("TX", "ERCOT"))
        self.assertEqual(r["17"]["x_state_basis"], "the parent's companies in the grid named, their one state in EIA-861")

    def test_a_grid_of_several_states_gives_none(self):  # guard: Ameren in MISO (Illinois and Missouri)
        rec = find("centerpoint", "submitted over 17 gigawatts of large load projects through ERCOT's Batch Zero", filed="2026-07-28")
        out, _ = R.rows_of(dict(rec, slug="ameren", sentence=rec["sentence"].replace("ERCOT", "MISO")), OPS, UL, PAR)
        self.assertEqual({x["x_state"] for x in out if x["x_value_as_written"] == "17"}, {""})


class TestMendHundredOne(unittest.TestCase):  # session 26023, FirstEnergy's deck of 28 July 2026
    NEEDLE = "Contracted data center demand of 6.4 GW, ~50% increase since 1Q26"

    def test_a_state_in_the_next_top_bullet_is_not_the_figures(self):
        r, _ = read(find("firstenergy", self.NEEDLE, filed="2026-07-28"))
        self.assertEqual((r["6.4"]["x_state"], r["1.5"]["x_state"]), ("", ""))

    def test_the_bullet_that_names_it_keeps_it(self):  # guard: the same text with the state moved into the figure's bullet
        rec = find("firstenergy", self.NEEDLE, filed="2026-07-28")
        s = rec["sentence"].replace("Contracted data center demand of 6.4 GW", "Contracted data center demand in West Virginia of 6.4 GW")
        out, _ = R.rows_of(dict(rec, sentence=s), OPS, UL, PAR)
        self.assertEqual({x["x_state"] for x in out if x["x_value_as_written"] == "6.4"}, {"WV"})


def _row(**kw):
    x = dict(source_url="u", mw="14000", status="not stated", x_state="", x_service_date_words="", x_period="", x_reader="r",
             x_load_kind="large load", x_slug="centerpoint", event_date="2026-10-27", x_value_as_written="14", x_unit_as_written="GWs")
    x.update(kw)
    return x


class TestMendHundredTwo(unittest.TestCase):  # session 26023: CenterPoint's "14 GWs" of 2030E load growth, twice
    def test_the_copy_with_no_state_is_a_repeat(self):
        kept = drop_repeats()([_row(), _row(x_state="TX")], [])
        self.assertEqual([x["x_state"] for x in kept], ["TX"])

    def test_two_states_keep_the_copy_with_none(self):  # guard: which of two states it is, is not known
        kept = drop_repeats()([_row(), _row(x_state="TX"), _row(x_state="IN")], [])
        self.assertEqual(sorted(x["x_state"] for x in kept), ["", "IN", "TX"])


GEN = "runs/c925/large_load_rows.py"


class TestMendHundredThree(unittest.TestCase):  # session 26023: AEP's 69 GW of 30 July 2026, with and without its stage
    def test_the_copy_with_no_stage_is_a_repeat(self):
        rows = [_row(mw="69000", x_reader=GEN, x_service_date_words="through 2030"), _row(mw="69000", x_reader=GEN, status="under agreement")]
        sk = []
        kept = drop_repeats()(rows, sk)
        self.assertEqual([x["status"] for x in kept], ["under agreement"])
        self.assertEqual(sk[0]["why"], "a repeat of the same figure in the same document (another copy gives its stage)")

    def test_another_readers_two_figures_stay(self):  # guard: Exelon's "future pipeline" and "high probability load", 9 GW each
        rd = "runs/c900/sec_pipe/exelon_pipeline.py (chain 900)"
        kept = drop_repeats()([_row(mw="9000", x_reader=rd), _row(mw="9000", x_reader=rd, status="asked")], [])
        self.assertEqual(len(kept), 2)

    def test_two_states_are_two_figures(self):  # guard: MDU's 50 MW online in North Dakota and 50 MW near Leola
        kept = drop_repeats()([_row(mw="50", x_reader=GEN, x_state="SD"), _row(mw="50", x_reader=GEN, x_state="ND", status="in service")], [])
        self.assertEqual(len(kept), 2)


class TestMendHundredFour(unittest.TestCase):  # session 26023, the "in service" rows read: Oncor's deck of 5 November 2026
    NEEDLE = "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW"
    WHY = "an earlier value the filing compares with (the chart's earlier quarter)"

    def test_the_earlier_quarter_is_left_out(self):
        r, sk = read(find("sempra", self.NEEDLE, filed="2026-11-05"))
        self.assertNotIn("17", r)
        self.assertNotIn("8", r)
        self.assertEqual((sk["17 GW"], sk["8 GW"], sk["44 GW"]), (self.WHY, self.WHY, self.WHY))

    def test_the_quarter_itself_stands(self):
        r, _ = read(find("sempra", self.NEEDLE, filed="2026-11-05"))
        self.assertEqual((r["21"]["status"], r["10"]["status"]), ("in study", "in service"))

    def test_the_next_chart_is_not_a_column(self):  # guard: "Eligible Load Conditional Load 19 GW 14 GW"
        r, sk = read(find("sempra", self.NEEDLE, filed="2026-11-05"))
        self.assertIn("19", r)
        self.assertNotEqual(sk.get("19 GW"), self.WHY)


class TestMendHundredFive(unittest.TestCase):  # session 26023, eye read 52 K32
    def test_a_state_in_another_sub_bullet_is_not_the_figures(self):  # FirstEnergy, 1 June 2026: "Ohio: ... filed" beside it
        r, _ = read(find("firstenergy", "Data Centers: 32% increase in contracted demand; Up to 5.6 GW", filed="2026-06-01"))
        self.assertEqual(r["5.6"]["x_state"], "")

    def test_the_figures_own_sub_bullet_keeps_it(self):  # guard: the state written into the figure's own sub-bullet
        rec = find("firstenergy", "Data Centers: 32% increase in contracted demand; Up to 5.6 GW", filed="2026-06-01")
        s = rec["sentence"].replace("Data Centers: 32% increase", "Ohio Data Centers: 32% increase")
        out, _ = R.rows_of(dict(rec, sentence=s), OPS, UL, PAR)
        self.assertEqual({x["x_state"] for x in out if x["x_value_as_written"] == "5.6"}, {"OH"})


class TestMendHundredSix(unittest.TestCase):  # session 26023, eye read 53 K55: CenterPoint's slides of 23 April 2026
    NEEDLE = "8GWs of data center load expected to be energized by 2029"

    def test_an_expected_figure_takes_no_stage_from_the_one_before(self):
        r, _ = read(find("centerpoint", self.NEEDLE, filed="2026-04-23"))
        self.assertEqual(r["8"]["status"], "not stated")

    def test_the_committed_figure_before_it_keeps_its_stage(self):  # guard: "~12.2GWs" of firmly committed load
        r, _ = read(find("centerpoint", self.NEEDLE, filed="2026-04-23"))
        self.assertEqual(r["12.2"]["status"], "under agreement")


class TestMendHundredSeven(unittest.TestCase):  # session 26023, eye read 54 K17: Black Hills's 600 MW of 4 February 2026
    def test_a_copy_with_no_state_or_date_is_a_repeat(self):
        rows = [_row(mw="600", status="asked"), _row(mw="600", status="asked", x_state="WY", x_service_date_words="by 2030")]
        kept = drop_repeats()(rows, [])
        self.assertEqual([(x["x_state"], x["x_service_date_words"]) for x in kept], [("WY", "by 2030")])

    def test_two_dates_are_two_figures(self):  # guard: "by 2032" and "by 2030" are not one figure
        rows = [_row(mw="600", x_service_date_words="by 2032"), _row(mw="600", x_state="WY", x_service_date_words="by 2030")]
        self.assertEqual(len(drop_repeats()(rows, [])), 2)


class TestMendHundredEight(unittest.TestCase):  # session 26023, C940-163: data-center words of the next item
    def test_large_load_requests_before_another_items_data_center_words(self):  # PGE, 12 May 2026
        r, _ = read(find("portland", "1.7 GW of additional incremental large load requests", filed="2026-05-12"))
        self.assertTrue(r["1.7"]["x_load_kind"].startswith("large load"), r["1.7"]["x_load_kind"])

    def test_large_load_hubs_before_ai_words(self):  # NextEra and Dominion's deck, 18 May 2026
        r, _ = read(find("nextera", "15 GW of large load hubs by 2035", filed="2026-05-18"))
        self.assertTrue(r["15"]["x_load_kind"].startswith("large load"), r["15"]["x_load_kind"])

    def test_large_load_requests_from_data_centers_stay_data_centers(self):  # guard: the data centers are the figure's own
        self.assertTrue(R.load_kind("", " of large load requests from data centers", "", "").startswith("data centers (the words after it)"))


class TestMendHundredNine(unittest.TestCase):  # session 26023, C940-165: CMS's slide of 27 October 2026
    def test_a_footnote_letter_on_the_unit(self):
        r, _ = read(find("cms", "~195 MWb signed YTD", filed="2026-10-27"))
        self.assertEqual((r["195"]["status"], r["100"]["status"]), ("under agreement", "under agreement"))

    def test_energy_and_ac_units_are_not_figures(self):  # guard
        self.assertEqual([m.group(0) for m in R.FIG.finditer("450 MWh of energy, 100 MWac solar, 75 MWb signed")], ["75 MW"])


class TestMendHundredTen(unittest.TestCase):  # session 26023, C940-166: DTE's deck of 13 February 2025
    def test_a_footnote_digit_on_the_unit(self):
        r, _ = read(find("dte", "potential data center load to ~2,100 MW2", filed="2025-02-13"))
        self.assertEqual(r["2,100"]["status"], "asked")

    def test_a_year_on_the_unit_is_not_a_footnote(self):  # guard
        self.assertEqual([m.group(0) for m in R.FIG.finditer("40 MW2025 plan and 60 MW3 signed")], ["60 MW"])

    def test_average_megawatts_are_not_a_footnote(self):  # guard: PGE's 10-K, "capped at 119 MWa in total"
        self.assertEqual(list(R.FIG.finditer("Direct Access program, which is capped at 119 MWa in total")), [])


class TestMendHundredEleven(unittest.TestCase):  # session 26023, C940-173: Ameren's 10-Q of 6 November 2026
    def test_agreements_the_sentence_says_are_lacking_are_not_its_stage(self):
        r, _ = read(find("ameren", "has not been secured through electric service agreements", filed="2026-11-06"))
        self.assertEqual((r["1.2"]["status"], r["1.2"]["x_stage_words"]), ("under agreement", "Construction agreements"))

    def test_agreements_secured_are_still_a_stage(self):  # guard
        r, _ = read(find("ameren", "representing 3.4 gigawatts of demand, which includes the executed", filed="2026-08-03"))
        self.assertEqual(r["3.4"]["status"], "under agreement")


class TestMendHundredTwelve(unittest.TestCase):  # session 26023, C940-175: IDACORP's 10-K for 2021
    def test_other_load_named_before_the_sentence(self):
        r, _ = read(find("idacorp", "approximately 2,000 MW of potential customer interest", filed="2022-02-17"))
        self.assertEqual(r["2,000"]["x_load_kind"], "not data centers (the text read before it: cryptocurrency)")

    def test_data_centers_named_before_still_come_first(self):  # guard: Otter Tail's "data centers ... Bitcoin mining"
        self.assertEqual(R.load_kind("", " of load", "Demand from this new customer", "operator of data centers which support Bitcoin mining"),
                         "large load; the text read before it names data centers")


class TestMendHundredThirteen(unittest.TestCase):  # session 26023, C940-175: the "none named" rows' kind
    def fill_kind(self):
        spec_b = importlib.util.spec_from_file_location("c925_build_c940m113", os.path.join(C925, "build_table.py"))
        B = importlib.util.module_from_spec(spec_b)
        spec_b.loader.exec_module(B)
        return B.fill_kind

    def test_a_row_with_no_figure_has_no_kind(self):
        x = {"status": "none named", "x_load_kind": "", "x_measure_words": "no MW or GW figure of data-center or large load in 209 documents"}
        self.fill_kind()(x)
        self.assertEqual(x["x_load_kind"], "")

    def test_a_chain_900_row_still_takes_its_measures_kind(self):  # guard
        x = {"status": "asked", "x_load_kind": "", "x_measure_words": "data center pipeline"}
        self.fill_kind()(x)
        self.assertEqual(x["x_load_kind"], "data centers (the words after it), the reader's measure")


class TestMendHundredFourteen(unittest.TestCase):  # session 26023, C940-191: Black Hills's crypto customer, 2022
    def setUp(self):
        self.r, _ = read(find("brighthorizon", "crypto mining customer in Cheyenne", filed="2022-08-03"))

    def test_the_option_to_expand_takes_the_kind_it_continues(self):
        self.assertEqual(self.r["75"]["x_load_kind"], "not data centers (the figure it continues)")

    def test_the_first_figure_keeps_its_own_words(self):  # guard
        self.assertEqual(self.r["45"]["x_load_kind"], "not data centers (the words before it: crypto)")


class TestMendHundredFifteen(unittest.TestCase):  # session 26023, C940-193: Ameren's IRP ranges
    def test_ranges_written_with_to(self):
        r, _ = read(find("ameren", "ranging from approximately 2.9 to 3.9 gigawatts", filed="2026-09-28"))
        self.assertEqual(r["3.9"]["x_qualifier"], "range from 2.9 (the upper figure taken)")
        self.assertEqual(r["6"]["x_qualifier"], "range from 5 (the upper figure taken)")

    def test_growing_from_is_a_change_not_a_range(self):  # guard: Con Edison's bus terminal
        r, _ = read(find("coned", "Port Authority Bus Terminal, growing from 5 to 47 MW", filed="2026-11-05"))
        self.assertEqual(r["47"]["x_qualifier"], "")


class TestMendHundredSixteen(unittest.TestCase):  # session 26023, C940-205: the merger slide in Dominion's copy
    def setUp(self):
        self.r, _ = read(find("dominion", "Keep bold and remove bullet to make a 132 GW", filed="2026-05-18"))

    def test_the_combined_total_is_another_bodys(self):
        self.assertTrue(self.r["132"]["x_whose"].startswith("another body's, by the sentence: a chart of the combined companies"))
        self.assertTrue(self.r["21"]["x_whose"].startswith("another body's"))

    def test_dominion_vas_own_figure_stays_its_own(self):  # guard
        self.assertEqual(self.r["51"]["x_whose"], "the company's")


class TestMendHundredSeventeen(unittest.TestCase):  # session 26023, C940-207: AES's 10-K of 11 March 2025, a sub-bullet's lead-in
    # build() reads a folder: the two records are written to a temporary folder, removed after
    def build_of(self, *recs):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "aes.jsonl"), "w", encoding="utf-8") as f:
                for rec in recs:
                    f.write(json.dumps(rec) + "\n")
            rows, _, _ = R.build(d)
        return {r["x_value_as_written"]: r for r in rows}

    def test_a_sub_bullet_takes_its_lead_in_as_the_text_before(self):
        lead = find("aes", "We were awarded or signed 6.8 GW of new contracts", filed="2025-03-11")
        sub = find("aes", "2.1 GW of data center growth at AES Ohio; and", filed="2025-03-11")
        r = self.build_of(lead, sub)
        self.assertEqual(r["2.1"]["status"], "under agreement")
        self.assertEqual(r["2.1"]["x_stage_basis"], "the sentence before")

    def test_a_sub_bullet_after_no_lead_in_is_unchanged(self):  # guard: the 10-Q of 1 August 2024, whose lead-in is not kept
        sub = find("aes", "1.2 GW of new data center load at U.S. utilities", filed="2024-08-01")
        self.assertEqual(self.build_of(sub)["1.2"]["status"], "not stated")


class TestMendHundredEighteen(unittest.TestCase):  # session 26023, eye read 64: PG&E's slides, "of power or more"
    def test_of_power_or_more_is_a_threshold(self):
        r, skipped = read(find("pge", "requesting 20 megawatts of power or more", filed="2026-07-23"))
        self.assertNotIn("20", r)
        self.assertEqual(skipped["20 megawatts"], "a threshold, not load")

    def test_of_power_for_a_campus_is_still_load(self):  # guard: the same record with no "or more"
        rec = dict(find("pge", "requesting 20 megawatts of power or more", filed="2026-07-23"))
        rec["sentence"] = "PG&E received applications to serve new data center load requesting 20 megawatts of power for a campus."
        r, _ = read(rec)
        self.assertIn("20", r)


class TestMendHundredNineteen(unittest.TestCase):  # session 26023, eye read 64: PG&E's deck figures chain 900's table does not give
    def setUp(self):
        spec_b = importlib.util.spec_from_file_location("c925_build_c940m119", os.path.join(C925, "build_table.py"))
        self.B = importlib.util.module_from_spec(spec_b)
        spec_b.loader.exec_module(self.B)
        self.rec = find("pge", "Energized first 40 MW data center", filed="2026-02-12")
        self.r, _ = read(self.rec)
        # the deck's values in chain 900's table (September and December 2025 columns), as its slide prints them
        self.t900 = {self.rec["doc_url"]: {9600.0, 7250.0, 7950.0, 3600.0, 1600.0, 3550.0, 50.0, 100.0}}

    def test_a_figure_the_table_does_not_give_is_kept(self):
        x = self.r["40"]
        self.assertEqual(x["status"], "in service")
        self.assertTrue(self.B.pge_generic_kept(x, self.t900))

    def test_a_figure_the_table_gives_or_a_deck_it_does_not_read_is_not(self):  # guard
        x = dict(self.r["40"], mw="3550")
        self.assertFalse(self.B.pge_generic_kept(x, self.t900))
        self.assertFalse(self.B.pge_generic_kept(self.r["40"], {}))


class TestMendHundredTwenty(unittest.TestCase):  # session 26023, C940-222: a chain 900 row read not stated, a staged generic copy
    def setUp(self):
        spec_b = importlib.util.spec_from_file_location("c925_build_c940m120", os.path.join(C925, "build_table.py"))
        self.B = importlib.util.module_from_spec(spec_b)
        spec_b.loader.exec_module(self.B)

    def test_the_pipeline_in_its_own_words_gives_the_stage(self):  # Exelon's deck of 12 February 2025
        rec = find("exelon", "Grew large load pipeline by over 2.5x", filed="2025-02-12")
        g, _ = read(rec)
        self.assertEqual(self.B.staged_copy(g["17"]), ("asked", "pipeline"))
        x = {"status": "not stated", "mw": "17000", "source_url": rec["doc_url"], "x_stage_words": "", "x_stage_basis": "the reader's measure"}
        self.assertTrue(self.B.take_staged_copy(x, {(rec["doc_url"], 17000.0): {self.B.staged_copy(g["17"])}}))
        self.assertEqual((x["status"], x["x_stage_words"]), ("asked", "pipeline"))

    def test_a_continuing_copy_or_another_slides_words_give_none(self):  # guard: Exelon's high probability load, 30 July 2026
        g, _ = read(find("exelon", "High Probability Load", filed="2026-07-30"))
        self.assertIsNone(self.B.staged_copy(g["2"]))   # "(continues the figure before it) with TSAs"
        self.assertIsNone(self.B.staged_copy(g["11"]))  # "TSAs" is not in "High Probability Load ComEd"
        x = {"status": "not stated", "mw": "2000", "source_url": "u", "x_stage_words": "", "x_stage_basis": "the reader's measure"}
        self.assertFalse(self.B.take_staged_copy(x, {("u", 2000.0): {("asked", "pipeline"), ("in study", "cluster")}}))  # two stages
        self.assertEqual(x["status"], "not stated")


class TestMendHundredTwentyOne(unittest.TestCase):  # session 26023, C940-240: the accession of a row chain 900's readers give
    def setUp(self):
        spec_b = importlib.util.spec_from_file_location("c925_build_c940m121", os.path.join(C925, "build_table.py"))
        self.B = importlib.util.module_from_spec(spec_b)
        spec_b.loader.exec_module(self.B)

    def test_the_accession_comes_from_the_address(self):  # NorthWestern's release of 13 February 2025, as the extract records it
        rec = find("northwestern", "The combined energy service requirement is expected to be 75 megawatts", filed="2025-02-13")
        self.assertEqual(self.B.accession_of(rec["doc_url"]), rec["accession"])
        url = "https://www.sec.gov/Archives/edgar/data/1993004/000199300425000023/ex991pressreleaseq42024.htm"  # the release's row
        self.assertEqual(self.B.accession_of(url), "0001993004-25-000023")

    def test_an_address_with_no_accession_folder_gives_none(self):  # guard
        self.assertEqual(self.B.accession_of("https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany"), "")
        self.assertEqual(self.B.accession_of(""), "")


class TestMendHundredTwentyTwo(unittest.TestCase):  # session 26023, C940-243: the company of an Exelon deck's column
    def setUp(self):
        spec_b = importlib.util.spec_from_file_location("c925_build_c940m122", os.path.join(C925, "build_table.py"))
        self.B = importlib.util.module_from_spec(spec_b)
        spec_b.loader.exec_module(self.B)

    def test_the_parent_and_a_segment_are_written_as_the_parent(self):  # the decks of 30 July and 30 October 2026
        self.assertEqual(self.B.exelon_party("Exelon"), ("Exelon Corp", "the parent"))
        self.assertEqual(self.B.exelon_party("Mid-Atlantic"), ("Exelon Corp (Mid-Atlantic)", "the parent (the deck's Mid-Atlantic column)"))

    def test_comed_stays_named(self):  # guard
        self.assertEqual(self.B.exelon_party("ComEd"), ("Commonwealth Edison Co", "named"))
        self.assertEqual(self.B.exelon_party(""), ("Exelon Corp", "the parent"))


class TestMendHundredTwentyThree(unittest.TestCase):  # session 26023, C940-245 (eye read 74, K57): companies named together before
    def test_two_companies_named_together_in_the_sentence_before_give_the_parent(self):  # PPL's release of 6 November 2026
        r, _ = read(find("ppl", "2.3 GW of this load is now under signed reimbursement agreements", filed="2026-11-06"))
        self.assertEqual((r["2.3"]["parties"], r["2.3"]["x_state"], r["2.3"]["x_grid"]), ("PPL Corp", "KY", "LGEE"))

    def test_one_company_named_before_stays_named(self):  # guard: Alliant's 10-Q of 1 May 2026, "in IPL's service territory"
        r, _ = read(find("alliant", "includes contracted peak demand of approximately 370 MW", filed="2026-05-01"))
        self.assertEqual(r["370"]["parties"], "Interstate Power and Light Co")


if __name__ == "__main__":
    unittest.main()


class TestMendHundredTwentyFour(unittest.TestCase):  # session 26023, C940-256: the header says when the documents were fetched
    def setUp(self):
        spec_b = importlib.util.spec_from_file_location("c925_build_c940m124", os.path.join(C925, "build_table.py"))
        self.B = importlib.util.module_from_spec(spec_b)
        spec_b.loader.exec_module(self.B)
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        t = self.tmp.name
        with open(os.path.join(t, "manifest.csv"), "w", encoding="utf-8", newline="") as f:
            f.write("slug,doc_url,status,fetched_utc\n"
                    "aep,https://www.sec.gov/a.htm,200,2026-12-16T09:00:00Z\n"
                    "aep,https://www.sec.gov/b.htm,502,2026-12-14T01:00:00Z\n"
                    "dte,https://www.sec.gov/c.htm,200,2026-12-15T20:46:29Z\n")
        with open(os.path.join(t, "exelon_pipeline.csv"), "w", encoding="utf-8") as f:
            f.write("# Retrieved: 2026-12-15T06:17:08Z (UTC) by exelon_pipeline.py from the 12 decks (fetched 2026-12-15 06:15 UTC)\nmw\n1\n")
        with open(os.path.join(t, "pge.csv"), "w", encoding="utf-8") as f:
            f.write("# Retrieved: 2026-12-14T13:04:53Z (UTC) by runs/c900/pge_slides.py\nmw\n1\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_the_fetch_times_not_the_build_time(self):
        line = self.B.retrieved_line(self.tmp.name, os.path.join(self.tmp.name, "pge.csv"), c900=self.tmp.name)
        self.assertTrue(line.startswith("# Retrieved: the 2 SEC documents read were fetched 2026-12-15T20:46:29Z to 2026-12-16T09:00:00Z"))
        self.assertIn("Exelon's decks fetched 2026-12-15 06:15 UTC", line)
        self.assertIn("PG&E's table retrieved 2026-12-14T13:04:53Z", line)

    def test_a_failed_fetch_is_not_in_the_range(self):  # guard: the 502's time is outside
        line = self.B.retrieved_line(self.tmp.name, os.path.join(self.tmp.name, "none.csv"), c900=self.tmp.name)
        self.assertNotIn("2026-12-14T01:00:00Z", line)
        self.assertNotIn("PG&E", line)


class TestMendHundredTwentyFive(unittest.TestCase):  # session 26023, C940-274: the extract keeps "MW of new customer demand"
    def setUp(self):
        spec_t = importlib.util.spec_from_file_location("c925_textutil_c940m125", os.path.join(C925, "textutil.py"))
        self.T = importlib.util.module_from_spec(spec_t)
        spec_t.loader.exec_module(self.T)

    def test_new_customer_demand_with_a_figure_is_kept(self):  # WEC's deck of 6 February 2026, slide 12 (its text as saved)
        text = ("12 Demand Update Based on Microsoft's new update in January 2026: \u25aa Adding 500 MW of new customer demand, "
                "bringing forecasted demand in I-94 corridor to 2.6 GW through 2030 \u25aa Estimated $1 billion of incremental "
                "investment, bringing 5-year capital plan total to $37.5 billion Wisconsin Segment")
        figs, named = self.T.large_load_sentences(text)
        self.assertEqual(len(figs), 1)
        self.assertIn("Adding 500 MW of new customer demand", figs[0]["sentence"])
        self.assertEqual(named, 1)

    def test_a_heading_or_metric_is_not_named(self):  # guard: NiSource's slide of 7 November 2022, Sempra's 10-K pay metric
        for text in ("INVESTING $15B FROM 2023-2027 TO DRIVE SAFETY, RELIABILITY AND SUSTAINABILITY Regulatory Programs and New "
                     "Customer Demand Support Timely Recovery $3.0- $3.1- $3.3B",
                     "Promotes enhanced service to our customers by focusing on the improvement of our facilities by timely "
                     "expanding service to meet new customer demand and adequately maintaining and upgrading existing infrastructure."):
            figs, named = self.T.large_load_sentences(text)
            self.assertEqual((figs, named), ([], 0))


class TestMendHundredTwentySix(unittest.TestCase):  # session 26023, C940-276: more of a figure's own words name the load
    def setUp(self):
        spec_t = importlib.util.spec_from_file_location("c925_textutil_c940m126", os.path.join(C925, "textutil.py"))
        self.T = importlib.util.module_from_spec(spec_t)
        spec_t.loader.exec_module(self.T)

    def test_the_new_words_keep_their_sentences(self):
        for text in ("MISO market \u2022 105 MW of new or expanding load - estimated to create ~4,000 jobs and bring >$1B of investment to Michigan",
                     "In addition, AEP continues to see further interest from almost 600 new and existing customers representing nearly "
                     "180 gigawatts of energy demand looking to connect to AEP's transmission system.",
                     "representing 137 gigawatts of potential load active in its interconnection queue, representing an approximate 250% increase from 2023.",
                     "More than 20 gigawatts of new power demand is expected across AEP's footprint by the end of the decade.",
                     "11 1,800 MW of Additional Demand through 2029 \"The most important thing for people in Wisconsin to know is that we're fully on "
                     "track with construction on our datacenter in Mt."):
            figs, named = self.T.large_load_sentences(text)
            self.assertEqual((len(figs), named), (1, 1), text[:60])

    def test_the_words_without_a_figure_name_nothing(self):  # guard
        figs, named = self.T.large_load_sentences("Customers with potential load may ask for service, and new or expanding load is welcome.")
        self.assertEqual((figs, named), ([], 0))


class TestMendHundredTwentySeven(unittest.TestCase):  # session 26023, C940-276: a financial interest is no stage
    def test_minority_interest_is_no_stage(self):  # AEP's release of 6 May 2025
        r, _ = read(find("aep", "meeting the over 20 gigawatts of new power demand", filed="2025-05-06"))
        self.assertEqual(r["20"]["status"], "not stated")

    def test_interest_from_customers_is_asked(self):  # guard: AEP's release of 9 June 2025
        r, _ = read(find("aep", "representing nearly 180 gigawatts of energy demand", filed="2025-06-09"))
        self.assertEqual(r["180"]["status"], "asked")


class TestMendHundredTwentyEight(unittest.TestCase):  # session 26023, C940-276: what transmission projects support is not load
    def test_transmission_supporting_is_not_load(self):  # Sempra's release of 6 August 2026
        r, sk = read(find("sempra", "supporting approximately 16 GW of new electric demand", filed="2026-08-06"))
        self.assertNotIn("16", r)
        self.assertEqual(sk.get("16 GW"), "what transmission can carry, not load")

    def test_a_queue_is_still_load(self):  # guard: Sempra's release of 25 February 2025
        r, _ = read(find("sempra", "137 gigawatts of potential load active", filed="2025-02-25"))
        self.assertEqual(r["137"]["status"], "asked")


class TestMendHundredTwentyNine(unittest.TestCase):  # session 26023, C940-277: not the stage words of a bullet two on
    def test_words_two_bullets_on_are_not_the_figures(self):  # Oncor's slide in Sempra's deck of 2 April 2024
        r, _ = read(find("sempra", "Electrification effort projected", filed="2024-04-02"))
        self.assertEqual(r["26"]["status"], "not stated")

    def test_a_cards_field_and_the_next_bullet_still_are(self):  # guards: NorthWestern's card; DTE's detail bullet
        r, _ = read(find("northwestern", "Company: Atlas Power", filed="2025-02-13"))
        self.assertEqual((r["150"]["status"], r["150"]["x_stage_words"]), ("asked", "Letter of Intent"))
        r, _ = read(find("dte", "~1.4 GW of data center demand ramping up", filed="2025-10-30"))
        self.assertEqual(r["1.4"]["status"], "under agreement")


class TestMendHundredThirty(unittest.TestCase):  # session 26023, C940-280: demand at distribution level is not large load
    def test_distribution_level_demand_is_left_out(self):  # CenterPoint's deck of 27 October 2026, the footnote
        r, sk = read(find("centerpoint", "plus 2 GWs of distribution-level and lower", filed="2026-10-27"))
        self.assertNotIn("2", r)
        self.assertEqual(sk.get("2 GWs"), "not large load: demand at distribution level")

    def test_the_slides_studied_load_is_a_row(self):  # guard: the same deck's "Eligible as Studied Load(3) ~2 GWs"
        r, _ = read(find("centerpoint", "Eligible as Studied Load(3) ~2 GWs Incremental Demand(4) ~5 GWs +2 GWs Distribution", filed="2026-10-27"))
        self.assertEqual((r["2"]["status"], r["2"]["x_stage_words"]), ("asked", "Eligible"))


class TestMendHundredThirtyOne(unittest.TestCase):  # session 26023, C940-285: the words after a figure end at the next bullet
    def test_a_resource_in_the_next_bullet_is_not_the_figures(self):  # FirstEnergy's deck of 27 October 2026
        r, _ = read(find("firstenergy", "WV Pipeline demand increased ~6x to ~6 GW", filed="2026-10-27"))
        self.assertEqual(r["6"]["status"], "asked")

    def test_a_resource_before_the_bullet_still_is(self):  # guard: Xcel's 10-K of 25 February 2026
        r, sk = read(find("xcel", "1,900 MW of proposed renewable generation to support the data center", filed="2026-02-25"))
        self.assertNotIn("1,900", r)
        self.assertEqual(sk.get("1,900 MW"), "not load: renewable")


class TestMendHundredThirtyTwo(unittest.TestCase):  # session 26023, C940-298: a bullet led by one state's postal code
    def test_a_bullet_led_by_a_postal_code_gives_its_state(self):  # FirstEnergy's deck of 27 October 2026
        r, _ = read(find("firstenergy", "WV Pipeline demand increased ~6x to ~6 GW", filed="2026-10-27"))
        self.assertEqual((r["6"]["x_state"], r["6"]["status"]), ("WV", "asked"))

    def test_codes_not_leading_the_bullet_give_none(self):  # guard: the same deck's company-wide contracted demand
        r, _ = read(find("firstenergy", "Load Studies (1) 117 GW OH PA MD WV NJ", filed="2026-10-27"))
        self.assertEqual(r["7.9"]["x_state"], "")


class TestMendHundredThirtyThree(unittest.TestCase):  # session 26023, C940-304: chain 900's FirstEnergy reader's earlier values
    def test_an_earlier_value_a_deck_compares_with_is_not_taken(self):  # FirstEnergy's decks of 23 April and 30 July 2025
        import importlib.util
        spec = importlib.util.spec_from_file_location("c925_build_table_m133", os.path.join(C925, "build_table.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        rows, skipped = m.fe_rows({})
        got = {(r["event_date"], r["mw"]) for r in rows}
        for gone in (("2025-07-30", "6115"), ("2025-07-30", "2190"), ("2025-04-23", "70000")):
            self.assertNotIn(gone, got)
        why = {(s["filed"], s["figure"]): s["why"] for s in skipped}
        self.assertEqual(why.get(("2025-07-30", "6115 MW")), "an earlier value the filing compares with (chain 900's reader)")
        self.assertEqual(why.get(("2025-04-23", "70 GW")), "an earlier value the filing compares with (chain 900's reader)")
        for kept in (("2025-07-30", "11130"), ("2025-07-30", "2695"), ("2025-04-23", "80000"), ("2025-04-23", "2600")):  # guard: the decks' own values
            self.assertIn(kept, got)


class TestMendHundredThirtyFive(unittest.TestCase):  # session 26023 (C940-314): the coverage sheet's notes against its columns
    def test_notes_agree_with_columns(self):
        p = os.path.join(ROOT, "docs", "state", "c940", "coverage_large_load_utility_filings.csv")
        cov = [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]
        for r in cov:
            m = re.search(r"(\d+) documents read", r["note"])
            if m:  # the count a note gives is the sheet's own (Part B's notes kept 2024's counts after Part D read 2022 and 2023)
                self.assertEqual(m.group(1), r["documents_read"], r["slug"])
            if r["state"] == "none named":  # each parent with no rows says what was read
                self.assertTrue(m, r["slug"])
            if r["state"] == "rows":  # a parent with rows carries no "none with a figure" note
                self.assertNotIn("none with a MW or GW figure", r["note"], r["slug"])
        self.assertNotIn("its three are read", " ".join(r["note"] for r in cov))


class TestMendHundredThirtySix(unittest.TestCase):  # session 26023 (C940-331): a qualifier set apart by "another"
    def test_up_to_another(self):  # AES's release of 1 August 2024: the 3 GW is "up to"
        r, _ = read(find("aes", "in advanced negotiations for up to another 3 GW", filed="2024-08-01"))
        self.assertEqual(r["3"]["x_qualifier"], "up to")
        self.assertEqual(r["1.2"]["x_qualifier"], "")  # "Signed agreements to support 1.2 GW": none

    def test_an_additional_with_no_qualifier_takes_none(self):  # MDU: "with an additional 50 MW expected"
        rec = find("mdu", "Approximately 50 MW of the incremental data center load is currently online")
        out, _ = R.rows_of(rec, OPS, UL, PAR)
        self.assertEqual(sorted(x["x_qualifier"] for x in out if x["x_value_as_written"] == "50"), ["", "Approximately"])  # the case as written


class TestMendHundredThirtySeven(unittest.TestCase):  # session 26023 (C940-333): where the ISO is named
    def test_iso_named_only_before(self):  # MDU's 10-Q of 7 May 2026: "Applied Digital's load is purchased from the MISO market" before it
        r, _ = read(find("mdu", "An electric service agreement to serve an additional 350 MW data center load with Applied Digital", filed="2026-05-07"))
        self.assertEqual((r["350"]["x_grid"], r["350"]["x_grid_basis"]), ("MISO", "named in the text read before it"))

    def test_iso_named_in_the_sentence(self):  # guard: CenterPoint's "ERCOT's Batch Zero process" in the sentence itself
        r, _ = read(find("centerpoint", "submitted over 17 gigawatts of large load projects through ERCOT's Batch Zero process"))
        self.assertEqual((r["14"]["x_grid"], r["14"]["x_grid_basis"]), ("ERCOT", "named in the sentence"))


class TestMendHundredThirtyEight(unittest.TestCase):  # session 26023 (C940-340): a chart value between two values
    def test_value_between_values_takes_its_label(self):  # Oncor's "Q2-2026 Q3-2026 17 GW 8 GW 21 GW 10 GW Studied Load Energized ..."
        r, _ = read(find("sempra", "Batch Zero Update Oncor's Batch Zero submissions represent potential incremental load of 45 GW", filed="2026-11-05"))
        self.assertEqual(r["21"]["x_measure_words"], "(the chart's label in its place) Studied Load")

    def test_value_with_words_keeps_them(self):  # guard: the 10 GW, with labels after it, keeps its own words
        r, _ = read(find("sempra", "Batch Zero Update Oncor's Batch Zero submissions represent potential incremental load of 45 GW", filed="2026-11-05"))
        self.assertTrue(r["10"]["x_measure_words"].startswith("Studied Load Energized"))
