"""Session 22200 (chain 930, lab-desktop window 2): what the session's agent writer did that Thesis Builder's writer does
not, as changes of the writer's instructions and the assembly (docs/state/c930/part_c.md).

Energy Research Warehouse (ERW). No model call, no network: run.py is loaded by its path and only its functions that
need no model are called, or its source is read.
"""

import importlib.util
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")


def _run():
    spec = importlib.util.spec_from_file_location("thesis_run_22200", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)      # by its path: `import run` in one process with the whole suite returns another run.py
    return mod


R = _run()


class SourceLine(unittest.TestCase):
    def test_a_series_of_one_grid_names_that_grid(self):
        """C1, queue try 1: "CAISO, ERCOT and SPP" stood under requests withdrawn from CAISO's queue."""
        line = R.series_line({"source": "ERW", "url": "erw:iso_queue_snapshot_summary", "retrieved": "2026-11-06",
                              "id": "erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count"})
        self.assertEqual(line, "Source: CAISO, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.")
        line = R.series_line({"source": "ERW", "url": "erw:iso_queue_snapshot_summary", "retrieved": "2026-11-06",
                              "id": "erw:iso_queue_snapshot_summary|iso_queue:ercot|completed_count"})
        self.assertEqual(line, "Source: ERCOT, via ERW table iso_queue_snapshot_summary, retrieved 6 November 2026.")

    def test_a_series_of_no_one_publisher_keeps_the_table_s_publishers(self):
        line = R.series_line({"source": "ERW", "url": "erw:interconnection_durations_summary", "retrieved": "2026-12-04"})
        self.assertEqual(line, "Source: Berkeley Lab, via ERW table interconnection_durations_summary, retrieved 4 December 2026.")


def _events():
    import sys
    spec = importlib.util.spec_from_file_location("thesis_events_22200", os.path.join(ROOT, "warehouse", "thesis", "events.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["thesis_events_22200"] = mod
    spec.loader.exec_module(mod)
    return mod


EV = _events()

LENDERS = ("Commonwealth LNG successfully secured sufficient commitments for project finance-style debt.\n"
           "The lending group includes: Abu Dhabi Commercial Bank PJSC; Banco Santander, S.A., New York Branch; Bank of America, N.A.; "
           "Barclays Bank PLC; and Wells Fargo Bank, N.A.\nKirkland & Ellis LLP served as legal counsel to Caturus.")


class Stand:
    """The part of the researcher register() writes to: its numbered sources."""

    def __init__(self):
        self.sources = {}

    def source(self, url, title="", page_age="", cited=None):
        s = self.sources.setdefault(url, {"id": f"S{len(self.sources) + 1}", "url": url, "title": title, "cited": [], "retrieved": ""})
        if cited and cited not in s["cited"]:
            s["cited"].append(cited)
        return s["id"]


class WhoPays(unittest.TestCase):
    """C7, LNG tries 9 and 10 (and curtailment, storage): investors and lenders "not disclosed" where the event's pages
    name them; the page of Commonwealth LNG's twenty banks was dropped as a source for not repeating the amount."""

    def test_the_line_that_names_who_pays(self):
        self.assertTrue(EV.payer_passage(LENDERS).startswith("The lending group includes: Abu Dhabi Commercial Bank PJSC;"))
        got = EV.payer_passage("Delfin said a group of investors led by BlackRock's Global Infrastructure Partners, which includes Mitsui, "
                               "Vitol and **Diameter Capital Partners agreed to invest")
        self.assertIn("led by BlackRock's Global Infrastructure Partners", got)
        self.assertNotIn("**", got)
        self.assertEqual(EV.payer_passage("The project reached a final investment decision. Lenders were pleased."), "")
        # the curtailment packet of chain 930: a research group led by a professor is no one who pays
        self.assertEqual(EV.payer_passage("The research group led by Professor Martin Green has published Version 69 of the solar cell efficiency tables"), "")
        self.assertTrue(EV.payer_passage("The Series B round was led by Breakthrough Energy Ventures with participation from others"))
        self.assertEqual(EV.payer_passage(""), "")

    def test_money_events_only(self):
        self.assertTrue(EV.money_event({"kind": "private round or project finance", "what": "x"}))
        self.assertTrue(EV.money_event({"kind": "other", "what": "It closed USD 9.75 billion in project financing."}))
        self.assertFalse(EV.money_event({"kind": "construction, first operation or restart step", "what": "Golden Pass shipped its first cargo."}))

    def test_a_page_that_names_the_lenders_is_a_source_and_its_words_reach_the_notes(self):
        release = "https://www.prnewswire.com/news-releases/caturus-announces-final-investment-decision-302773264.html"
        banks = "https://www.prnewswire.com/news-releases/commonwealth-lng-syndicate-of-leading-banks-302795906.html"
        store = {"events": [{"date": "2026-05-15", "rank": 1, "kind": "private round or project finance", "parties": "Caturus",
                             "what": "Caturus announced a final investment decision for Commonwealth LNG with closing of USD 9.75 billion in project financing.",
                             "sources": [{"url": release, "title": "Caturus announces FID", "passages": ["closing of $9.75 billion in project financing"]},
                                         {"url": banks, "title": "Commonwealth LNG attracts global syndicate of leading banks", "passages": []}]}]}
        r = Stand()
        import datetime as dt
        offered = EV.register(r, store, dt.date(2026, 12, 15), pages={banks: LENDERS})
        self.assertEqual(len(offered), 1)
        self.assertIn(banks, r.sources)      # kept for the names of who pays, though it does not repeat the amount
        self.assertTrue(r.sources[banks]["cited"][0].startswith("The lending group includes:"))
        self.assertTrue(offered[0]["payers"].startswith("The lending group includes:"))
        block = EV.notes_block(offered, store)
        self.assertIn("Who pays, in its page's words: \"The lending group includes: Abu Dhabi Commercial Bank PJSC;", block)

    def test_an_event_not_of_money_carries_no_payers(self):
        store = {"events": [{"date": "2026-04-22", "rank": 1, "kind": "construction, first operation or restart step", "parties": "Golden Pass",
                             "what": "Golden Pass LNG shipped its first cargo.",
                             "sources": [{"url": "https://www.eia.gov/todayinenergy/detail.php?id=67564", "title": "Golden Pass ships first cargo",
                                          "passages": ["Golden Pass, led by QatarEnergy, with ExxonMobil, shipped its first cargo"]}]}]}
        import datetime as dt
        offered = EV.register(Stand(), store, dt.date(2026, 12, 15))
        self.assertEqual(offered[0]["payers"], "")
        self.assertNotIn("Who pays", EV.notes_block(offered, store))



class PeakEvents(unittest.TestCase):
    """C3, LNG try 9 (review of 14 December): the Strait of Hormuz closure set the March 2026 export peak the first trend
    draws and the report never named it; the year's events of the peak month or the month before now reach its block."""

    EVENTS = [{"date": "2026-03-04", "rank": 1, "what": "QatarEnergy declared force majeure", "ids": ["S31"]},
              {"date": "2026-02-27", "rank": 2, "what": "A sales and purchase agreement", "ids": ["S19"]},
              {"date": "2026-03-20", "rank": 3, "what": "A notice of a scoping period", "ids": ["S8"]},
              {"date": "2026-06-03", "rank": 1, "what": "A final investment decision", "ids": ["S1"]}]

    def test_a_monthly_series_names_the_events_of_its_highest_month_and_the_month_before(self):
        s = {"freq": "monthly", "points": [("2025-12-01", 569267.0), ("2026-02-01", 500000.0), ("2026-03-01", 573089.0),
                                           ("2026-09-01", 532547.0)]}
        got = R.peak_events(s, self.EVENTS)
        self.assertEqual([e["ids"] for e in got], [["S31"], ["S19"]])      # rank 1 first; rank 3 and June left out

    def test_a_yearly_series_names_none(self):
        s = {"freq": "annual", "points": [("2025-01-01", 429419.0), ("2026-01-01", 100.0)]}
        self.assertEqual(R.peak_events(s, [{"date": "2026-01-10", "rank": 1, "what": "x", "ids": ["S1"]}]), [])
        s = {"points": [("2024-01-01", 1.0), ("2025-01-01", 3.0)]}      # no freq: points on 1 January are years
        self.assertEqual(R.peak_events(s, [{"date": "2025-01-10", "rank": 1, "what": "x", "ids": ["S1"]}]), [])

    def test_january_s_month_before_is_december(self):
        s = {"freq": "monthly", "points": [("2025-06-01", 1.0), ("2026-01-01", 9.0)]}
        got = R.peak_events(s, [{"date": "2025-12-30", "rank": 1, "what": "x", "ids": ["S2"]}])
        self.assertEqual([e["ids"] for e in got], [["S2"]])

    def test_no_events_or_no_values_name_none(self):
        self.assertEqual(R.peak_events({"freq": "monthly", "points": [("2026-03-01", 1.0)]}, []), [])
        self.assertEqual(R.peak_events({"freq": "monthly", "points": []}, self.EVENTS), [])


class MarketQuestions(unittest.TestCase):
    """C4, LNG try 10: the open questions were a FERC rule's final form and one arbitration's damages."""

    def test_a_procedure_or_one_dispute_is_not_a_question_of_the_market(self):
        for q in ("What form will FERC's LNG blanket authorization program take when it is final?",
                  "What damages will the arbitration award Galp?",
                  "When will the comment period on the proposed rule close?"):
            self.assertTrue(R.procedural_question(q), q)

    def test_questions_of_the_market_stand(self):
        for q in ("How long will the closure of the Strait of Hormuz last, and what will the price of LNG exported from US terminals do when it ends?",
                  "Which buyers will take the export capacity decided in 2026?",
                  "Will monthly US LNG exports pass their March 2026 high before the trains decided in 2026 start?",
                  "Does the final rule change how many requests withdraw from the queue?"):
            self.assertFalse(R.procedural_question(q), q)


class WriterWords(unittest.TestCase):
    def test_the_instructions_carry_the_agent_writer_s_rules(self):
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            text = f.read()
        for words in ("keeps the decimals its series gives",      # C2: LNG try 1 of chain 930 wrote USD 7.0 for 6.95
                      "The year's events of the month of its highest value or the month before",      # C3
                      "never a regulator's next procedural step"):      # C4
            self.assertIn(words, text, words)


class SizedRisks(unittest.TestCase):
    """C5, LNG try 10: a Galp arbitration risk whose Not known was "The size of damages" while the 8-K caps them."""

    def test_one_dispute_with_no_size_is_left_out(self):
        row = {"risk": "Arbitration awards against Venture Global over late declaration of commercial operations.",
               "how": "On 7 October 2026 the ICC International Court of Arbitration issued a partial final award finding Venture Global "
                      "Calcasieu Pass breached its obligation to declare commercial operations date in a timely manner.",
               "not_known": "The size of damages, to be set at a hearing anticipated in 2027 or 2028."}
        self.assertTrue(R.unsized_dispute(row))

    def test_a_sized_dispute_or_a_risk_of_the_market_stands(self):
        sized = {"risk": "Arbitration over late commercial operations", "how": "Damages are capped at USD 170 million under the agreement.",
                 "not_known": "The size of damages within the cap."}
        self.assertFalse(R.unsized_dispute(sized))
        court = {"risk": "Court challenges to federal approvals", "how": "Environmental groups challenged FERC's authorization of CP2.",
                 "not_known": "The outcome of the appeal that Delfin's progress report records"}
        self.assertFalse(R.unsized_dispute(court))


def _fit():
    spec = importlib.util.spec_from_file_location("thesis_fit_22200", os.path.join(ROOT, "warehouse", "thesis", "fit.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FIT = _fit()


class FitPicks(unittest.TestCase):
    """C6 and C8: the series a niche's run draws."""

    def test_the_terminal_that_grew_most_comes_first(self):
        """C6, LNG try 1 of chain 930: Sabine Pass twice, flat, while Plaquemines grew."""
        months = [f"{2025 + (m // 12)}-{m % 12 + 1:02d}-01" for m in range(21)]
        flat = {"id": "sabine", "pts": [[d, 120000.0] for d in months]}
        rose = {"id": "plaquemines", "pts": [[d, 70000.0 + 2000 * i] for i, d in enumerate(months)]}
        short = {"id": "golden", "pts": [[d, 5000.0] for d in months[-5:]]}
        got = FIT.grew_most([flat, short, rose], lambda e: e["pts"])
        self.assertEqual([e["id"] for e in got], ["plaquemines", "sabine", "golden"])

    def test_lng_draws_no_two_trends_on_one_terminal(self):
        entry = FIT.match("US LNG export terminals")
        rules = entry["own"]
        # chain 975 (session 31016): what the plants can make stands second, before the terminals
        self.assertEqual(rules[1]["table"], "us_lng_capacity_annual")
        self.assertEqual(rules[2].get("order"), "grew_most")
        self.assertTrue(FIT.rule_matches(rules[2], {"source": "ERW", "table": "eia_lng_exports_monthly", "entity": "eia:NGM_EPG0_ENG_YPLAQ-Z00_MMCF", "variable": "export_volume"}))

    def test_the_queue_draws_the_nation_s_flows_not_caiso_s_counts(self):
        """C8, queue try 2 of chain 930 (all four readers): CAISO's withdrawn count fell while its screening cut requests."""
        entry = FIT.match("Projects that leave the interconnection queue")
        tables = [r["table"] for r in entry["own"]]
        self.assertNotIn("iso_queue_snapshot_summary", tables)
        # C32 (queue try 3 of chain 930) took the dated withdrawal sums and the sample's size out of the niche's own series
        # chain 975 (session 31002): the table C32 waited for, what became of the requests by the year they entered, leads
        self.assertEqual([r["measure"] for r in entry["own"]], ["share withdrawn", "share reaching operation", "US MW entering"])

    def test_geothermal_draws_the_yearly_capacity_when_the_monthly_stands_level(self):
        """C12, geothermal try 1 of chain 930 (the agent writer): two trends, the capacity in operation listed with no values."""
        cat = [{"id": "erw:eia_capacity_factors_monthly|eia_epa_cf:geothermal:all|time_adjusted_capacity", "source": "ERW",
                "table": "eia_capacity_factors_monthly", "entity": "eia_epa_cf:geothermal:all", "variable": "time_adjusted_capacity", "freq": "P1M"},
               {"id": "erw:eia_capacity_factors_annual|eia_epa_cf:geothermal:all|time_adjusted_capacity", "source": "ERW",
                "table": "eia_capacity_factors_annual", "entity": "eia_epa_cf:geothermal:all", "variable": "time_adjusted_capacity", "freq": "P1Y"}]
        months = [f"{2024 + (m // 12)}-{m % 12 + 1:02d}-01" for m in range(24)]
        pts = {"eia_capacity_factors_monthly": [[d, 2695.5 if i < 16 else 2683.9] for i, d in enumerate(months)],
               "eia_capacity_factors_annual": [[f"{y}-01-01", v] for y, v in zip(range(2015, 2026),
                                               [2523.0, 2516.6, 2460.4, 2391.5, 2535.2, 2561.5, 2588.5, 2616.0, 2670.6, 2690.2, 2681.2])]}
        import datetime as dt
        from unittest import mock
        with mock.patch.object(FIT, "_points", lambda e, table_dir: pts[e["table"]]):
            got = FIT.check("Geothermal power in the US", cat, dt.date(2026, 12, 15), "tables")
        self.assertEqual([d["table"] for d in got["drawable"]], ["eia_capacity_factors_annual"])
        self.assertIn("level since", [u for u in got["unfit"] if u.get("table") == "eia_capacity_factors_monthly"][0]["why"])

    def test_ev_draws_no_count_of_every_charging_location(self):
        """C13, EV try 2 of chain 930 (both readers): trend 2 counted every public location, mostly Level 2."""
        entry = FIT.match("Public EV fast charging in the US")
        self.assertNotIn("ev_locations", [r["variable"] for r in entry["own"]])
        self.assertIn("ev_locations", [r["variable"] for r in entry["near"]])

    def test_pellets_draw_the_plants_before_the_domestic_price(self):
        """C20, wood pellets try 1 of chain 930 (the agent writer): the plants operating not drawn."""
        entry = FIT.match("US wood pellet production for export")
        # C38 (both readers of wood pellets try 2): the plants and the price at home are near; the export price alone was drawn,
        # until chain 975 (session 31002) built the export tonnage C38 asked for, and the output of the grade power plants burn
        self.assertEqual([r["variable"] for r in entry["own"]], ["export_quantity", "export_quantity", "production", "export_price"])
        # chain 975 (session 31014): the customs record, whole and to the United Kingdom, leads; EIA's export sales are near
        self.assertEqual([r["table"] for r in entry["own"]][:2], ["census_wood_pellet_exports_monthly"] * 2)
        self.assertEqual([r["variable"] for r in entry["near"]], ["export_quantity", "export_quantity", "facilities", "domestic_price"])

    def test_the_queue_does_not_lead_with_a_dated_sum(self):
        """C32, both readers of queue try 3 of chain 930: 429,419 MW by withdrawal date against Berkeley Lab's >750 GW."""
        e = FIT.match("Projects that leave the interconnection queue")
        own_vars = [r["variable"] for r in e["own"]]
        near_vars = [r["variable"] for r in e["near"]]
        self.assertNotIn("withdrawn_mw", own_vars)
        self.assertNotIn("withdrawn_count", own_vars)
        self.assertIn("withdrawn_mw", near_vars)
        self.assertEqual(own_vars, ["cohort_withdrawn_mw_pct", "cohort_operating_mw_pct", "mw_entered"])

    def test_time_to_connect_draws_ercot_s_wait_named_as_ercot_s(self):
        """C36 and C37, both readers of time to connect try 1 of chain 930: the wait in ERCOT against the nation's."""
        e = FIT.match("Time to connect new power plants to the grid")
        self.assertIn(("interconnection_durations_summary", "lbnl_durations:ercot", "median_months"),
                      [(r["table"], r["entity"], r["variable"]) for r in e["own"]])
        S = R.sr
        t = S.title_of("interconnection_durations_summary", "lbnl_durations:ercot", "median_months")
        self.assertTrue(t.endswith(", ERCOT"), t)
        self.assertTrue(S.title_of("interconnection_queue_summary", "queue:ercot:all", "mw_entered").endswith("ERCOT, all"))

    def test_uranium_draws_three_charts_from_its_one_table(self):
        """C21, uranium try 1 of chain 930 (the agent writer): enrichment never drawn, two charts a table."""
        # chain 975: four, so that the price of enrichment, the niche's own question, is drawn too (it stood fourth and was dropped)
        self.assertEqual(FIT.match("Uranium and enrichment for US reactors").get("per_table"), 4)
        fits = [{"id": f"u{i}", "table": "eia_uranium_marketing_annual", "measure": m} for i, m in enumerate(["a", "b", "c", "d"])]
        self.assertEqual([f["id"] for f in FIT._count(fits, 3)], ["u0", "u1", "u2"])
        self.assertEqual([f["id"] for f in FIT._count(fits)], ["u0", "u1"])

    def test_a_month_still_being_reported_is_not_drawn(self):
        """C25, RNG try 2 of chain 930: D3 RINs of September 2026, 16.4 million against 135.9 million in August."""
        sr = FIT.sr
        head = "# The file runs through 2026-09; the latest year is partial, and EPA's figures change when reports are corrected."
        e = {"id": "erw:epa_rfs_rins_monthly|epa_rfs:d3|rins_generated", "freq": "P1M"}
        pts = [("2026-06-01", 130226112.0), ("2026-07-01", 133743623.0), ("2026-08-01", 135891289.0), ("2026-09-01", 16423338.0)]
        seen = []
        self.assertEqual(sr.still_reported(e, pts, head, seen.append)[-1][0], "2026-08-01")
        self.assertIn("not drawn", seen[0])
        self.assertEqual(sr.still_reported(e, pts, "# A table that says nothing of revisions.", None), pts)      # only when the table says so
        d6 = pts[:3] + [("2026-09-01", 119270730.0)]
        self.assertEqual(sr.still_reported(e, d6, head, None), d6)      # a fall within the bound is drawn
        self.assertEqual(sr.still_reported(dict(e, freq="P1Y"), pts, head, None), pts)

    def test_the_assembly_keeps_a_niche_s_cap(self):
        sr = FIT.sr
        by_id = {f"u{i}": {"id": f"u{i}", "source": "ERW", "table": "eia_uranium_marketing_annual", "entity": "eia_uranium:us", "variable": v}
                 for i, v in enumerate(["purchased_foreign_origin", "price_purchased_total", "enrichment_foreign_origin"])}
        picks = {n + 1: {"id": f"u{n}"} for n in range(3)}
        self.assertEqual(sorted(sr.one_chart_a_measure(picks, by_id, None, per_table=3)), [1, 2, 3])
        self.assertEqual(sorted(sr.one_chart_a_measure(picks, by_id, None)), [1, 2])


class PolicyPick(unittest.TestCase):
    """C9, LNG try 1 of chain 930 (both readers): titles cut mid-word; applications and notices listed, decisions left out."""

    def test_a_title_is_cut_at_a_word(self):
        title = ("Venture Global CP2 LNG, LLC, Venture Global CP Express, LLC; Notice of Scoping Period Requesting Comments on "
                 "Environmental Issues for the Proposed CP2 LNG Expansion Project, and Notice of Public Scoping Sessions")
        got = R.cut_words(title, 200)
        self.assertTrue(got.endswith("and Notice of Public ..."), got)
        self.assertLessEqual(len(got), 204)
        self.assertEqual(R.cut_words("A short title", 200), "A short title")

    def test_the_pick_puts_decisions_before_notices(self):
        with open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn("is picked before an application, a notice", text)


class WhoOwns(unittest.TestCase):
    """C10, LNG try 1 of chain 930 (both readers, 4 and 4): ten company rows "Not stated" while the store's pages named
    the owners (Golden Pass's joint venture, Southern LNG's parent, XRG's)."""

    def test_the_line_that_names_who_owns_a_party(self):
        text = ("Golden Pass LNG shipped its first cargo in April. Golden Pass LNG was developed by a joint venture of QatarEnergy "
                "(70% ownership) and ExxonMobil (30% ownership), bearing the same name")
        got = EV.owner_passage(text, ["Golden Pass LNG"])
        self.assertTrue(got.startswith("Golden Pass LNG was developed by a joint venture of QatarEnergy"), got)
        slng = "SLNG states that it is a wholly owned indirect subsidiary of Kinder Morgan, Inc. Southern LNG Company filed in 2025."
        self.assertIn("Kinder Morgan", EV.owner_passage(slng + " Southern LNG is the applicant, a subsidiary of Kinder Morgan, Inc.", ["Southern LNG Company"]))

    def test_a_line_about_another_company_or_no_owner_is_none(self):
        self.assertEqual(EV.owner_passage("Cheniere Partners is a subsidiary of Cheniere Energy, Inc. and runs Sabine Pass.", ["Golden Pass LNG"]), "")
        self.assertEqual(EV.owner_passage("Golden Pass LNG shipped its first cargo on 22 April 2026 from Sabine Pass, Texas.", ["Golden Pass LNG"]), "")

    def test_register_carries_the_owners_to_the_notes(self):
        url = "https://www.eia.gov/todayinenergy/detail.php?id=67564"
        store = {"events": [{"date": "2026-04-22", "rank": 1, "kind": "construction, first operation or restart step", "parties": "Golden Pass LNG",
                             "what": "Golden Pass LNG shipped its first cargo.",
                             "sources": [{"url": url, "title": "Golden Pass ships first cargo", "passages": ["Golden Pass LNG shipped its first cargo"]}]}]}
        page = "Golden Pass LNG was developed by a joint venture of QatarEnergy (70% ownership) and ExxonMobil (30% ownership), bearing the same name"
        import datetime as dt
        r = Stand()
        offered = EV.register(r, store, dt.date(2026, 12, 15), pages={url: page})
        self.assertTrue(offered[0]["owners"].startswith("Golden Pass LNG was developed by a joint venture"))
        self.assertEqual(r.sources[url]["cited"][0], offered[0]["owners"])      # read first: a source shows three passages
        self.assertIn("Who owns, in its page's words: \"Golden Pass LNG was developed by a joint venture of QatarEnergy", EV.notes_block(offered, store))


class JointVentures(unittest.TestCase):
    """C28, both readers of LNG try 2 of chain 930: Cameron LNG and Golden Pass, joint ventures, written Subsidiary."""

    def stand(self, passage):
        r = Stand()
        r.source("https://www.eia.gov/x", cited=passage)
        return r

    def test_a_company_a_passage_calls_a_joint_venture(self):
        r = self.stand("Golden Pass LNG was developed by a joint venture of QatarEnergy and ExxonMobil, which own 70% and 30%.")
        self.assertTrue(R.joint_venture("Golden Pass LNG", r))
        r = self.stand("Cameron LNG, a joint venture of Sempra Infrastructure, TotalEnergies, Mitsui and Japan LNG Investment, operates three trains.")
        self.assertTrue(R.joint_venture("Cameron LNG", r))

    def test_a_company_that_formed_one_is_not(self):
        r = self.stand("Sempra Infrastructure formed a joint venture with TotalEnergies for the expansion.")
        self.assertEqual(R.joint_venture("Sempra Infrastructure", r), "")
        r = self.stand("Kinder Morgan is a joint venture partner in Elba Liquefaction.")
        self.assertEqual(R.joint_venture("Kinder Morgan", r), "")

    def test_the_assembly_reads_it(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('jv = joint_venture(name, r) if status == "Subsidiary" else ""', src)


class WhatAnOrderDecides(unittest.TestCase):
    """C11, LNG try 1 of chain 930 (both readers): "Trains 4 and 5, authorized at 515 Bcf/yr" for DOE's order of 30 April
    2026, which vacated Train 5 and cut the volume to 350 Bcf/yr; the passages shown were the order's opening."""

    ORDER = ("ORDER ........................................ 17 I. INTRODUCTION AND BACKGROUND On May 29, 2025, Cameron LNG filed a request. "
             "Cameron LNG asks DOE to amend Order No. 3846 as follows: (1) To extend Cameron LNG's existing deadline to commence non-FTA "
             "exports from May 5, 2026, to March 16, 2033; (2) To vacate 165 Bcf/yr of the 515 Bcf/yr authorized export volume, so that "
             "Cameron LNG is authorized to export LNG in a volume equivalent to 350 Bcf/yr of natural gas. Previously the Expansion "
             "Project was authorized for Trains 4 and 5 at 515 Bcf/yr.")

    def test_the_order_s_parts_are_read(self):
        got = EV.decision_passage(self.ORDER)
        self.assertIn("as follows: (1) To extend Cameron LNG's existing deadline", got)
        self.assertNotIn("ORDER ....", got)      # the table of contents is not read
        self.assertIn("(2) To vacate 165 Bcf/yr", got)

    def test_an_agency_s_grant_is_read_and_a_page_with_none_gives_none(self):
        self.assertIn("DOE grants the requested FTA authorization",
                      EV.decision_passage("Plaquemines Expansion seeks the FTA authorization for 20 years. The FTA portion falls within "
                                          "section 3(c), and therefore, DOE grants the requested FTA authorization without modification or delay."))
        self.assertEqual(EV.decision_passage("Golden Pass LNG shipped its first cargo on 22 April 2026, the ninth US terminal to do so."), "")

    def test_register_reads_the_decision_first(self):
        url = "https://www.energy.gov/sites/default/files/2026-04/ord3846-C.pdf"
        store = {"events": [{"date": "2026-04-30", "rank": 2, "kind": "order or decision of a regulator, a commission, a governor or a court",
                             "parties": "Cameron LNG", "what": "The Department of Energy granted Cameron LNG an extension of its export commencement deadline.",
                             "sources": [{"url": url, "title": "Order 3846-C", "passages": ["Previously the Expansion Project was authorized for Trains 4 and 5."]}]}]}
        import datetime as dt
        r = Stand()
        EV.register(r, store, dt.date(2026, 12, 15), pages={url: self.ORDER})
        self.assertIn("(2) To vacate 165 Bcf/yr", r.sources[url]["cited"][0])



class CallBDeals(unittest.TestCase):
    """C14 and C15, EV try 2 of chain 930 (both readers, 5 and 5): no deal of the year in Capital; IONNA, a joint venture,
    written "Subsidiary"; lenders a release names written "not named". C16: three titles "rose every year"."""

    SRC = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()

    def test_a_sale_is_its_whole_price_and_a_decision_is_no_round(self):
        """C27, both readers of LNG try 2 of chain 930: Sempra's cash at closing alone; Delfin's project cost as a round."""
        self.assertIn("A sale's or a merger's amount is its whole price as the cited filing gives it", self.SRC)
        self.assertIn("decision (project cost)", self.SRC)

    def test_every_operating_asset_s_owner_is_a_company(self):
        """C29, both readers of LNG try 2 of chain 930: Freeport LNG and Cove Point had no row."""
        self.assertIn("the owner of every operating asset of the niche the notes or the series name", self.SRC)

    def test_no_event_joined_to_a_value_by_time_words(self):
        """C26, both readers of LNG try 2 of chain 930: the March export high "came after" the Strait of Hormuz closed."""
        self.assertIn("A series' value is never joined to an event by words of time", self.SRC)

    def test_the_second_pass_reads_filings_and_what_ended(self):
        """C34, RNG try 2 (Montauk's facility in its 10-Q) and EV try 3 (the 30C credit's end): the second research pass."""
        text = R.MARKET_RESEARCH_2.format(today="15 December 2026", since="15 December 2025", notes="(notes)")
        self.assertIn("read its own filings of the twelve months", text)
        self.assertIn("that ended, expired or was repealed from 15 December 2025 to today", text)

    def test_a_sale_of_tax_credits_is_not_a_round(self):
        """C33, RNG try 2 (Aemetis's 45Z sale as a round) and EV try 3 (two small grants to Tesla as capital rows)."""
        self.assertIn("kind \\\"sale of tax credits\\\", never a round", self.SRC)
        self.assertIn("a grant program's award to a listed company is a fact of the last twelve months or of ", self.SRC)

    def test_a_law_is_given_by_every_section_that_bears_on_the_niche(self):
        """C40 and C41, both readers of time to connect try 2 of chain 930: one section of four; six orders as PJM's."""
        self.assertIn("event names each of them in a clause, not the first alone", self.SRC)
        self.assertIn("the event says so and names how many, never one party's order alone", self.SRC)

    def test_a_seasonal_series_is_titled_against_the_same_month(self):
        """C42, C43 and C44, both readers of curtailment try 2 of chain 930: a spring peak as a trend; a start of
        construction as a round; two of the parties to Markets+ named."""
        self.assertIn("never by a fall from or a rise to the same year's seasonal peak", self.SRC)
        self.assertIn("start of construction (project cost)", self.SRC)
        self.assertIn("gives how many there are and names them as the passage does", self.SRC)

    def test_a_merger_in_the_year_and_the_pace_so_far(self):
        """C46 and C47, both readers of EV try 4 of chain 930: Revel's merger into Voltera missed; 2026's ports added so far
        not set against 2025's."""
        self.assertIn("a company merged or bought is written as part of its new owner from that date", self.SRC)
        self.assertIn("year's gain so far against the whole gain of the year before", self.SRC)
        self.assertIn("a company merged or bought", R.MARKET_RESEARCH_2)

    def test_a_part_of_a_whole_is_titled_by_its_share(self):
        """C48 and C49, both readers of uranium try 2 of chain 930: a part that fell as the whole fell titled a fall,
        Russia's rising share hidden; the year's last releases missing."""
        self.assertIn("a part that fell only as the whole fell is never titled as a fall", self.SRC)
        self.assertIn("whose share moved the other way, the Fact says so with both shares", self.SRC)
        self.assertIn("news releases of the last sixty days", R.MARKET_RESEARCH_2)

    def test_the_first_value_drawn_is_no_high_and_a_condition_is_whole(self):
        """C50 and C51, both readers of RNG try 3 of chain 930: the window's first week as its high; one part of a
        two-part covenant."""
        self.assertIn("is the first value drawn, the Fact never names it as a high or a", self.SRC)
        self.assertIn("gives every part, never one alone", self.SRC)

    def test_the_latest_round_is_equity_and_a_form_d_is_private(self):
        """C54, both readers of geothermal try 3 of chain 930: Zanskar's credit facility as its latest round; Sage "Not
        stated" beside its Form D filings."""
        self.assertIn("credit facility, a loan or a grant is a capital row, never the latest round", self.SRC)
        self.assertIn("is Private unless the notes say it is listed or owned by another", self.SRC)

    def test_an_outlier_base_month_is_not_the_title_s_comparison(self):
        """C58, both readers of curtailment try 3 of chain 930: 747% from the lowest November since 2017."""
        self.assertIn("is the lowest of that month in five years or more, the Fact also gives the change", self.SRC)

    def test_a_company_s_figure_is_the_part_in_scope_in_the_niche_s_unit(self):
        """C60, reader b of EV try 5 of chain 930: EVgo's 5,530 stalls held partner and robotaxi stalls; six units."""
        self.assertIn("value gives the part inside the scope and names what it counts", self.SRC)
        self.assertIn("that count first, in that unit, beside any count of the company's own", self.SRC)

    def test_a_figure_given_two_ways_is_given_both_ways(self):
        """C61, reader a of EV try 5 of chain 930: EVgo's use per stall fell, and rose 7% without automakers' programs."""
        self.assertIn("the sentence gives both, never only the one that falls or only the one that rises", self.SRC)

    def test_an_expected_default_is_told_by_the_cause_its_filing_names(self):
        """C63, reader b of RNG try 4 of chain 930: a covenant the report's own D3 price showed was not met."""
        self.assertIn("the sentence gives the covenant or the cause the filing ", self.SRC)
        self.assertIn("a condition the material's own figures show is not met is never written as the cause", self.SRC)

    def test_every_financing_is_a_row_and_no_question_its_figures_answer(self):
        """C65 and C66, reader a of RNG try 4 of chain 930."""
        self.assertIn("a company's larger raise is never left out while a smaller one stands", self.SRC)
        self.assertIn("Nor does an open question ask what the material's own figures answer", self.SRC)

    def test_a_title_draws_first_a_figure_under_review_and_a_shared_owner(self):
        """C48 amended, C67 and C68, the readers of uranium try 3 of chain 930 (7 and 7)."""
        self.assertIn("Such a title names what the chart draws first and its share after it", self.SRC)
        self.assertIn("is under review, preliminary and to be revised, or inconsistent", self.SRC)
        self.assertIn("(Urenco) is Private, its owners and their shares in value", self.SRC)
        self.assertNotIn("Urenco's state shareholders", self.SRC)

    def test_geothermal_try_4_policy_outlier_questions_events_offerings(self):
        # C73 to C77: both readers of geothermal try 4 (6 and 6)
        self.assertIn('"deadline); never the agency\'s own account of why it acted (that it follows an order or meets the nation\'s needs). "', self.SRC)
        self.assertIn('"A change is never measured from a year or a month that stands apart from those beside it (the series\' high with "', self.SRC)
        self.assertIn('"An open question\'s evidence bears on what it asks: a question on who else buys gives the buyers the notes name "', self.SRC)
        self.assertIn('"Several acts of one kind by one agency in the span (its lease sales, its auctions) are one event with their "', self.SRC)
        self.assertIn('"when the rows hold a listing or a listed company\'s offering of shares or notes, a third sentence on the largest of "', self.SRC)

    def test_curtailment_and_time_to_connect_try_4(self):
        # C78 to C81: both readers of curtailment try 4 (5 and 5) and of time to connect try 4 (6 and 6)
        self.assertIn('"Read them too for a merger, a new name or a new ticker that took effect in the year, with its date: the company is "', self.SRC)
        self.assertIn('"Read also the closing paragraph of the company\'s own latest release (its \\"About\\" paragraph), which names its owner "', self.SRC)
        self.assertIn('"A Fact never sets beside its figure another figure of nearly the same size that counts a different thing: that "', self.SRC)
        self.assertIn('"A bill signed into law is named a law, with the day it was signed; its provisions are told from its own text as "', self.SRC)

    def test_rng_try_5_requirement_and_executives(self):
        # C84 and C85: both readers of RNG try 5 (5 and 6)
        self.assertIn('"When a cited requirement, mandate or target for the year stands beside a series of the same unit, the Fact sets "', self.SRC)
        self.assertIn('"Changes of executives take one line together, at most, with their names and dates. "', self.SRC)

    def test_lng_try_5_high_prices_running_events_and_owners(self):
        # C86 to C89: both readers of LNG try 5 (6 and 6)
        self.assertIn('"When the series\' highest value falls inside the twelve months, the Fact names it as the highest, with its month, "', self.SRC)
        self.assertIn('"Two prices are compared only in one unit and at one point of sale: a price at the plant or the terminal and a "', self.SRC)
        self.assertIn('"An event that runs on (a closure, a force majeure, an outage, a suspension) is told to its latest state a dated "', self.SRC)
        self.assertIn('"so has the owner of every asset a cited passage names as under construction or decided on in the twelve months; "', self.SRC)

    def test_a_rank_is_said_against_its_span(self):
        # C91: both readers of time to connect try 5 ("the highest since 2004", the first year drawn)
        self.assertIn('"A high or a low is named against the span it is drawn from (\\"the highest of any year from 2004 to 2025\\"), "', self.SRC)
        self.assertIn("of any year from {str(pts[0][0])[:4]} to {year}", self.SRC)

    def test_time_to_connect_and_lng_try_5_risks_amounts_scope(self):
        # C92 to C97: the readers of time to connect try 5 and LNG try 5 (6, 6, 6, 6)
        self.assertIn('"A risk never says a practice or a technology does not yet do what a company row of these notes says it does: it "', self.SRC)
        self.assertIn('"What is out of scope never takes out a step that a trend\'s measure counts (a wait from request to operation counts "', self.SRC)
        self.assertIn('"A risk never sets a stock (a queue, a total in place) against one period\'s flow (a quarter\'s new plants) as if one "', self.SRC)
        self.assertIn('"An amount is \\"not disclosed\\" only when no cited page gives it, the page\'s title included. "', self.SRC)
        self.assertIn('"A page that suspends, lifts or keeps measures by their dates (those announced since a day) covers only the measures "', self.SRC)
        self.assertIn('"The timing sentence never says that a thing happened in every year a series runs: it says what stands now and "', self.SRC)

    def test_curtailment_and_geothermal_try_5(self):
        # C98 to C107: the readers of curtailment try 5 (4 and 4) and geothermal try 5 (4 and 4)
        for line in (
                '"For each sub-segment of the niche, search by the sub-segment\'s own words for the rounds of the twelve months of "',
                '"a sentence that no round was found names the companies whose pages were read, never a whole kind of company; ")',
                '"Read each private company\'s own news page, the newest first, for every financing it announced, with its date: its "',
                '"latest round of equity of any year (a seed, a Series, a bridge of shares or convertible notes), and its credit "',
                '"A company\'s planned construction start is never read as a law\'s test (beginning of construction, placed in "',
                '"A Fact on a monthly series always gives the change from the same month a year earlier; when that month stands "',
                '"For a company that listed its shares in the twelve months, find its share price of today against its offering "',
                '"every federal or state law signed from {since} to today, read in its enacted text for its sections on the niche, "',
                '"Search too for an incident at one of the niche\'s plants, wells or sites in the twelve months (a blowout, a fire, "',
                '"A buyer through a utility\'s tariff or contract for a named customer is that customer, and is written so. "',
                '"A figure is written for the area its page gives it for: a total that counts neighbouring states is never one "',
                '"the total is stated once, never with the sum\'s working. "'):
            self.assertIn(line, self.SRC)
        # the second research pass still formats with its three fields alone
        R.MARKET_RESEARCH_2.format(today="15 December 2026", since="December 2025", notes="n")

    def test_a_fund_s_portfolio_company_is_private(self):
        # C71: BerQ RNG, a portfolio company of Lotus Infrastructure Partners, stood "Not stated" (RNG try 4)
        self.assertIn('"a company that investment funds own (a portfolio company of a private equity or infrastructure firm, a company "', self.SRC)
        self.assertIn('"backed by its funds) is Private, and value names the firm as the notes give it; "', self.SRC)

    def test_a_start_up_is_no_trend_and_an_agent_no_investor(self):
        """C69 and C70, the readers of LNG try 4 of chain 930."""
        self.assertIn("from a year before measures the start-up: the Fact says so", self.SRC)
        self.assertIn("An agent, a trustee or an arranger of a loan is named as such, never as its investor or lender", self.SRC)

    def test_a_change_under_one_percent_is_little_changed(self):
        """C39, both readers of geothermal try 2 of chain 930: 9.0 MW (0.3%) written as a fall after years of rises."""
        self.assertIn("written as little changed, never as a ", self.SRC)
        s = {"points": [["2024-01-01", 2695.5], ["2025-01-01", 2686.5]], "freq": "P1Y", "title": "geothermal capacity, United States"}
        self.assertEqual(R.title_direction("Geothermal capacity in operation was little changed in 2025", s),
                         "Geothermal capacity in operation was little changed in 2025")

    def test_a_later_month_on_a_cited_page_sets_the_direction(self):
        """C35, reader b of wood pellets try 2 of chain 930: May 2026 up on the year, September 2026 on EIA's page down."""
        # amended by both readers of geothermal try 3 of chain 930: a title of a month past the chart's end
        self.assertIn("The title is of the chart's own values; when the later value runs the other way", self.SRC)
        self.assertNotIn("the title's direction is the one the later value shows", self.SRC)

    def test_no_longer_change_across_a_counting_rule(self):
        """C31, reader b of RNG try 2 of chain 930: August 2021 against August 2026 across EPA's 2025 counting rule."""
        self.assertIn("its longer change is taken from that ", self.SRC)

    def test_not_known_is_never_what_a_passage_answers(self):
        """C30, reader b of curtailment try 1 of chain 930: the plan's drivers and EDAM's next members asked as unknown."""
        self.assertIn("never ask what a cited passage answers", self.SRC)

    def test_the_year_s_offers_and_mergers_are_capital_rows(self):
        self.assertIn("An offer to buy a company that works in the niche or to take it private, and a merger of two such companies", self.SRC)
        self.assertIn("The capital rows of that span come before older ones.", self.SRC)
        self.assertIn('never \\"not named\\" when a passage names them', self.SRC)

    def test_a_joint_venture_is_private_with_its_owners(self):
        self.assertIn("a joint venture that several companies own \"\n        \"together is Private, never Subsidiary", self.SRC)

    def test_a_month_s_total_is_set_against_a_month_of_its_length(self):
        """C17, LNG try 1 of chain 930 (reader a): a 30-day September set 7.1% below a 31-day March."""
        self.assertIn("is set against the same month of another year or a month \"\n        \"of the same number of days", self.SRC)

    def test_refinancing_is_not_new_money(self):
        """C18, LNG try 1 of chain 930 (both readers): notes that repaid bank debt read as money for new capacity."""
        self.assertIn("A bond or a loan whose cited passage says it repays, refinances or redeems earlier debt says so in kind", self.SRC)
        self.assertIn("a row whose kind says it refinances earlier debt is named as a refinancing and not counted as new money", self.SRC)

    def test_titles_do_not_repeat_and_a_yearly_series_hears_of_this_year(self):
        self.assertIn("No two titles say the same thing in the same words", self.SRC)
        self.assertIn("A yearly series whose last value is for a year before this one says", self.SRC)



class PageTitles(unittest.TestCase):
    """C19, LNG try 2 of chain 930: references titled "UNITED STATES OF AMERICA DEPARTMENT OF ENERGY", "RECEIVED" and
    "555 Eleventh Street, N.W., Suite 1000"."""

    def test_an_order_is_titled_by_its_number(self):
        text = "UNITED STATES OF AMERICA DEPARTMENT OF ENERGY OFFICE OF FOSSIL ENERGY CAMERON LNG, LLC ORDER NO. 3846-C APRIL 30, 2026"
        self.assertEqual(EV.page_title("UNITED STATES OF AMERICA DEPARTMENT OF ENERGY", text, "x"), "Department of Energy, Order No. 3846-C")

    def test_a_stamp_or_an_address_gives_the_event(self):
        self.assertEqual(EV.page_title("RECEIVED", "RECEIVED By DOE/FECM ... under Order No. 3147", "Golden Pass LNG began commissioning."),
                         "Golden Pass LNG began commissioning.")
        self.assertTrue(EV.page_title("555 Eleventh Street, N.W., Suite 1000 Washington, D.C. 20004-1304", "", "Delfin's pipeline ruptured "
                                      "about 650 feet north of the shoreline during testing, causing a fire and a release of gas.").endswith(" ..."))

    def test_a_long_title_is_cut_at_a_word(self):
        """C22, LNG try 2 of chain 930: "... U.S. Energy Information Administrat" in the writer's source list."""
        import importlib.util as iu
        spec = iu.spec_from_file_location("c930_build", os.path.join(ROOT, "warehouse", "thesis", "build.py"))
        src = open(spec.origin, encoding="utf-8").read()
        self.assertIn("{title_cut(s['title'], 120)}", src)
        ns = {}
        exec(src[src.index("def title_cut("):src.index("def blocked_host(")], ns)
        t = "The 9th U.S. liquefied natural gas export terminal, Golden Pass, ships first cargo - U.S. Energy Information Administration (EIA)"
        self.assertEqual(ns["title_cut"](t, 120), "The 9th U.S. liquefied natural gas export terminal, Golden Pass, ships first cargo - U.S. Energy Information ...")
        self.assertEqual(ns["title_cut"]("Short", 120), "Short")

    def test_a_state_suffix_is_not_part_of_the_name(self):
        """C23, curtailment try 1 of chain 930: Portland General Electric (POR on NYSE) stood as Not stated."""
        src = open(os.path.join(ROOT, "warehouse", "thesis", "build.py"), encoding="utf-8").read()
        ns = {"re": __import__("re")}
        exec(src[src.index("CORP_WORDS = "):src.index("_SEC = {}")], ns)
        exec(src[src.index("def corp_keys("):src.index("def sec_dir(")], ns)
        self.assertEqual(ns["corp_keys"]("PORTLAND GENERAL ELECTRIC CO /OR/"), ns["corp_keys"]("Portland General Electric"))
        self.assertEqual(ns["corp_keys"]("VALERO ENERGY CORP/TX"), {"valero energy"})
        self.assertEqual(ns["corp_keys"]("COSTCO WHOLESALE CORP /NEW"), {"costco wholesale"})
        self.assertEqual(ns["corp_keys"]("Solar/PV Partners"), {"solar pv partners"})      # inside a name, kept

    def test_an_issuer_listed_only_by_preferred_shares_is_not_listed(self):
        """C24, geothermal try 2 of chain 930: Southern California Edison is on the SEC list only as SCE-PG and others."""
        import json
        import tempfile
        tb = R.tb
        with tempfile.TemporaryDirectory() as d:
            data = {"fields": ["cik", "name", "ticker", "exchange"],
                    "data": [[827052, "SOUTHERN CALIFORNIA EDISON Co", "SCE-PG", "NYSE"], [827052, "SOUTHERN CALIFORNIA EDISON Co", "SCE-PL", "NYSE"],
                             [1004980, "PG&E Corp", "PCG", "NYSE"], [1004980, "PG&E Corp", "PCG-PX", "NYSE"],
                             [784977, "PORTLAND GENERAL ELECTRIC CO /OR/", "POR", "NYSE"]]}
            with open(os.path.join(d, "company_tickers_exchange_20261214.json"), "w", encoding="utf-8") as f:
                json.dump(data, f)
            old_dir, old_cache = tb.sec_dir, dict(tb._SEC)
            try:
                tb.sec_dir = lambda: d
                tb._SEC.clear()
                sec = tb.sec_listed()
            finally:
                tb.sec_dir = old_dir
                tb._SEC.clear()
                tb._SEC.update(old_cache)
        self.assertNotIn("southern california edison", sec)
        self.assertTrue(sec["pg and e"].startswith("PCG on NYSE"))
        self.assertTrue(sec["portland general electric"].startswith("POR on NYSE"))

    def test_a_title_of_its_own_is_kept(self):
        self.assertEqual(EV.page_title("CATURUS ANNOUNCES FINAL INVESTMENT DECISION", "", "x"), "CATURUS ANNOUNCES FINAL INVESTMENT DECISION")

class RowAlreadyListed(unittest.TestCase):
    """C72: a Capital row is listed among the twelve months unless one line already tells it."""

    def setUp(self):
        self.R = R

    def ev(self, date, text):
        return {"date": date, "text": {"text": text, "sources": ["S1"]}}

    def test_a_line_naming_the_company_for_another_act_does_not_hold_its_offering(self):
        row = {"date": "2026-05-14", "company": "Fervo Energy", "kind": "initial public offering", "amount": "2.174 billion USD"}
        changed = [self.ev("2026-11-17", "Fervo Energy and Google agreed a framework for up to 3 GW of geothermal power.")]
        self.assertFalse(self.R.row_already_listed(row, changed))

    def test_a_line_telling_the_offering_holds_it(self):
        row = {"date": "2026-05-14", "company": "Fervo Energy", "kind": "initial public offering", "amount": "2.174 billion USD"}
        changed = [self.ev("2026-05-13", "Fervo Energy priced its initial public offering at USD 27 a share on the Nasdaq.")]
        self.assertTrue(self.R.row_already_listed(row, changed))

    def test_what_the_row_is_for_or_its_amount_in_its_month_holds_it(self):
        row = {"date": "2026-01-20", "company": "NextEra Energy", "kind": "federal loan for the Duane Arnold restart", "amount": "1,200 million USD"}
        self.assertTrue(self.R.row_already_listed(row, [self.ev("2026-01-20", "The Duane Arnold Energy Center won a loan for its restart.")]))
        self.assertTrue(self.R.row_already_listed(row, [self.ev("2026-01", "A loan of USD 1,200 million closed for an Iowa plant.")]))
        self.assertFalse(self.R.row_already_listed(row, [self.ev("2026-03", "A loan of USD 1,200 million closed for an Iowa plant.")]))


class YearToDateOfFlows(unittest.TestCase):
    """C82: a monthly flow of any unit is summed for the year to date; a price, share or level is not."""

    def vals(self):
        return [(f"{y}-{m:02d}-01", 10.0 * m + (y - 2024)) for y in (2024, 2025) for m in range(1, 13)] + [(f"2026-{m:02d}-01", 12.0 * m) for m in range(1, 9)]

    def test_a_count_generated_in_the_month_is_summed(self):
        got = R.sr.year_to_date(self.vals(), "count", str, "cellulosic biofuel (D3) RINs generated in the month, imports included (EPA)")
        self.assertEqual(len(got), 1)
        self.assertIn("sum of January to August 2026: 432.0", got[0])
        self.assertIn("sum of January to August 2025: 368.0", got[0])

    def test_a_volume_is_summed(self):
        self.assertEqual(len(R.sr.year_to_date(self.vals(), "MMcf")), 1)

    def test_a_price_a_share_a_level_and_a_running_count_are_not(self):
        for unit, title in (("USD/MMBtu", "price in the month"), ("pct", "share curtailed in the month"), ("MW", ""), ("count", "public DC fast ports open")):
            self.assertEqual(R.sr.year_to_date(self.vals(), unit, str, title), [], unit)


class CapitalOfTheYear(unittest.TestCase):
    """C83: the Capital table holds the twelve months' rows; an older row becomes its company's latest round."""

    def test_an_older_row_leaves_the_table_for_the_company_s_cell(self):
        import datetime as dt
        rounds = [{"date": "2025-01-27", "company": "BerQ RNG", "kind": "revenue bonds", "amount": "110 million", "currency": "USD", "sources": ["S1"]},
                  {"date": "2026-03-09", "company": "OPAL Fuels", "kind": "preferred stock facility", "amount": "180 million", "currency": "USD", "sources": ["S2"]},
                  {"date": "2024-10-18", "company": "GridUnity", "kind": "federal grant", "amount": "49.5 million", "currency": "USD", "sources": ["S3"]}]
        players = [{"name": "BerQ RNG", "status": "Private", "latest_round": ""},
                   {"name": "GridUnity", "status": "Private", "latest_round": "Series A, USD 10 million, 2023"}]
        got = R.capital_of_the_year(rounds, players, dt.date(2026, 12, 15), lambda *_: None)
        self.assertEqual([x["company"] for x in got], ["OPAL Fuels"])
        self.assertIn("revenue bonds, 110 million USD", players[0]["latest_round"])
        self.assertEqual(players[0]["latest_round_sources"], ["S1"])
        self.assertEqual(players[1]["latest_round"], "Series A, USD 10 million, 2023")      # its own round stands

    def test_a_row_of_the_year_and_an_unread_date_stay(self):
        import datetime as dt
        rounds = [{"date": "2025-12-20", "company": "A", "kind": "Series B", "amount": "50 million", "currency": "USD", "sources": []},
                  {"date": "not stated", "company": "B", "kind": "loan", "amount": "5 million", "currency": "USD", "sources": []},
                  {"date": "2025", "company": "C", "kind": "grant", "amount": "12 million", "currency": "USD", "sources": []}]
        self.assertEqual(len(R.capital_of_the_year(rounds, [], dt.date(2026, 12, 15), lambda *_: None)), 3)      # a year alone may fall in the span


if __name__ == "__main__":
    unittest.main()


class ProjectCostsApart(unittest.TestCase):
    """C45, both readers of LNG try 3 of chain 930: project costs among the money raised in the Capital table."""

    def _rows(self):
        return [
            {"date": "2026-10-14", "company": "Woodside Louisiana LNG", "kind": "final investment decision (project cost)",
             "amount": "USD 13 billion", "investors": "Williams", "sources": ["S5"]},
            {"date": "2026-09-30", "company": "Cheniere Energy Partners", "kind": "term loan", "amount": "USD 3.25 billion",
             "investors": "MUFG Bank (agent)", "sources": ["S9"]},
            {"date": "2026-07-02", "company": "Commonwealth LNG", "kind": "final investment decision (project cost)",
             "amount": "USD 21.25 billion", "investors": "not disclosed", "sources": ["S3"]},
            {"date": "2026-05-12", "company": "Arevon", "kind": "start of construction (project cost)",
             "amount": "USD 600 million", "investors": "", "sources": ["S7"]},
        ]

    def test_a_project_cost_leaves_the_capital_table(self):
        events = [{"date": "2026-07-02", "text": {"text": "Commonwealth LNG took its final investment decision on its Cameron Parish terminal.", "sources": ["S3"]}}]
        lines = []
        rows, out = R.project_costs_apart(self._rows(), events, lines.append)
        self.assertEqual([x["company"] for x in rows], ["Cheniere Energy Partners"])
        # Commonwealth's decision was already an event of its month: not told twice
        self.assertEqual(sum("Commonwealth" in e["text"]["text"] for e in out), 1)
        woodside = [e for e in out if e["text"]["text"].startswith("Woodside")]
        self.assertEqual(woodside[0]["text"]["text"],
                         "Woodside Louisiana LNG took its final investment decision, at a project cost of USD 13 billion; investors: Williams.")
        self.assertEqual(woodside[0]["text"]["sources"], ["S5"])
        arevon = [e for e in out if e["text"]["text"].startswith("Arevon")]
        self.assertEqual(arevon[0]["text"]["text"], "Arevon started construction, at a project cost of USD 600 million.")
        self.assertEqual([e["date"] for e in out], sorted([e["date"] for e in out], reverse=True))
        self.assertTrue(any("not money raised" in x for x in lines))

    def test_the_event_of_its_month_takes_the_cost(self):
        """The writer of curtailment try 3 of chain 930: Cormorant's USD 600 million was lost when the row left the table."""
        events = [{"date": "2026-05-12", "text": {"text": "Arevon began construction of its Cormorant project in Daly City, California.", "sources": ["S9"]}}]
        rows, out = R.project_costs_apart([self._rows()[3]], events, lambda _: None)
        self.assertEqual(rows, [])
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["text"]["text"], "Arevon began construction of its Cormorant project in Daly City, California, at a project cost of USD 600 million.")
        self.assertEqual(out[0]["text"]["sources"], ["S9", "S7"])

    def test_money_raised_stays(self):
        rows, out = R.project_costs_apart([self._rows()[1]], [], lambda _: None)
        self.assertEqual(len(rows), 1)
        self.assertEqual(out, [])

    def test_the_assembly_calls_it_and_the_writer_is_told(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("rounds[:], changed[:] = project_costs_apart(rounds, changed, log)", src)
        self.assertIn("the capital lead never names a project's cost as money raised", src)


class RowsTalk(unittest.TestCase):
    """C52: capital leads that speak of the table's rows, mended by hand in RNG try 3 and geothermal try 3 of chain 930."""

    def test_no_row_holds_public_money_goes_on_of_the_money(self):
        lines = []
        out = R.no_rows_talk({"text": "No row holds public money: the largest sums are private, Montauk's facility of up to USD 200.0 million. OPAL raised USD 180 million.",
                              "sources": ["S1"]}, lines.append)
        self.assertTrue(out["text"].startswith("No public money was found; the largest sums are private, Montauk's facility"))
        self.assertIn("OPAL raised USD 180 million.", out["text"])
        self.assertEqual(out["sources"], ["S1"])
        self.assertTrue(any("written of the money" in x for x in lines))

    def test_the_largest_in_these_rows_is_written_as_found(self):
        out = R.found_not_largest({"text": "The largest public money in these rows is the Department of Energy's selection of up to USD 25 million.",
                                   "sources": ["S2"]}, lambda _: None)
        self.assertNotIn("rows", out["text"])
        self.assertTrue(out["text"].startswith("Among the public money found"))

    def test_a_sentence_on_rows_alone_is_still_not_written(self):
        out = R.no_rows_talk({"text": "The rows hold no public money. Fervo listed in May.", "sources": ["S3"]}, lambda _: None)
        self.assertEqual(out["text"], "Fervo listed in May.")


class PublicOfferingNotPrivate(unittest.TestCase):
    """C53: reader b of uranium try 2 and reader b of geothermal try 3 of chain 930."""

    ROUNDS = [{"company": "Fervo Energy", "kind": "Initial public offering, 80,500,000 shares of Class A common stock at USD 27.00"},
              {"company": "Ormat Technologies", "kind": "Upsized public offering of common stock, 7,117,438 shares"},
              {"company": "Zanskar", "kind": "Series C"}]

    def test_a_listing_is_not_money_from_private_investors(self):
        lines = []
        out = R.public_offering_not_private({"text": "The largest financings from private investors were Fervo Energy's listing of USD 2.174 billion and Ormat's offering. Zanskar raised a private round of USD 115 million.",
                                             "sources": ["S1"]}, self.ROUNDS, lines.append)
        self.assertEqual(out["text"], "The largest financings were Fervo Energy's listing of USD 2.174 billion and Ormat's offering. Zanskar raised a private round of USD 115 million.")
        self.assertTrue(any("not private money" in x for x in lines))

    def test_a_public_offering_is_not_the_largest_private_financing(self):
        out = R.public_offering_not_private({"text": "The largest private financing was Centrus Energy's USD 500 million offering.", "sources": []},
                                            [{"company": "Centrus Energy", "kind": "underwritten public offering of Class A common stock and warrants"}], lambda _: None)
        self.assertEqual(out["text"], "The largest financing was Centrus Energy's USD 500 million offering.")

    def test_the_assembly_calls_it(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        # chain 975: with a checked store the lead is written from the table's own rows; without one, as before
        self.assertIn('or public_offering_not_private(financings_word(', src)


class HeldFigureOutOfTitle(unittest.TestCase):
    """C55, reader a of time to connect try 3 of chain 930: PJM's counts in two reference titles."""

    def test_a_held_grid_s_count_leaves_the_title(self):
        lines = []
        t = R.held_figure_out_of_title("Over 800 New Generation Projects Seek to Connect Under PJM's Reformed Process",
                                       "https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/2026-releases/20260429-over-800.pdf", lines.append)
        self.assertEqual(t, "New Generation Projects Seek to Connect Under PJM's Reformed Process")
        self.assertTrue(lines)

    def test_on_a_held_host_without_the_grid_s_name(self):
        t = R.held_figure_out_of_title("Over 700 New Generation Projects Accepted into First Cycle of Reformed Interconnection Process",
                                       "https://www.pjm.com/x.pdf", lambda _: None)
        self.assertEqual(t, "New Generation Projects Accepted into First Cycle of Reformed Interconnection Process")

    def test_a_number_that_names_a_thing_stays(self):
        t = R.held_figure_out_of_title("PJM Cycle 1 under Order No. 2023: the 2026 window", "https://www.pjm.com/a", lambda _: None)
        self.assertEqual(t, "PJM Cycle 1 under Order No. 2023: the 2026 window")

    def test_other_grids_and_hosts_are_untouched(self):
        t = R.held_figure_out_of_title("ERCOT says 226 GW of large loads seek to connect", "https://www.ercot.com/a", lambda _: None)
        self.assertEqual(t, "ERCOT says 226 GW of large loads seek to connect")
        t = R.held_figure_out_of_title("FERC orders 6 grid operators to act", "https://www.ferc.gov/a", lambda _: None)
        self.assertEqual(t, "FERC orders 6 grid operators to act")

    def test_a_sentence_with_a_held_grid_s_count_is_measured(self):
        self.assertTrue(R.HELD_GRID.search("PJM accepted over 700 new generation projects in August") and
                        R.MEASURED.search("PJM accepted over 700 new generation projects in August"))

    def test_the_assembly_calls_it(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn('held_figure_out_of_title(page_title(clean(s["title"])[:200], s["url"]), s["url"], log)', src)
        self.assertIn('a_["title"] = held_figure_out_of_title(a_["title"], a_.get("url") or "", log)', src)


class NoSearchTalk(unittest.TestCase):
    """C56: both readers of time to connect try 3 of chain 930, "no page read" five times."""

    def test_the_report_speaks_of_its_sources(self):
        lines = []
        rep = {"open_questions": [{"text": "Does it shorten the wait? No page read measures either against the time to operation.", "sources": ["S1"]}],
               "landscape": {"companies": [{"value": "Superchargers worldwide; the pages read give no US count", "url": "https://x/pages read"}]},
               "capital": {"fact": {"text": "No round was found on the companies' own news pages read (IONNA, Voltera).", "sources": []}},
               "sources": [{"id": "S1", "title": "A page read today", "url": "u"}]}
        out = R.no_search_talk(rep, lines.append)
        self.assertEqual(out["open_questions"][0]["text"], "Does it shorten the wait? No source cited measures either against the time to operation.")
        self.assertEqual(out["landscape"]["companies"][0]["value"], "Superchargers worldwide; the sources cited give no US count")
        self.assertEqual(out["landscape"]["companies"][0]["url"], "https://x/pages read")
        self.assertEqual(out["capital"]["fact"]["text"], "No round was found on the companies' own news pages (IONNA, Voltera).")
        self.assertEqual(out["open_questions"][0]["sources"], ["S1"])
        self.assertTrue(lines)

    def test_other_words_are_untouched(self):
        rep = {"text": "The reader read the page; 1,054 MW are contracted.", "n": 3}
        self.assertEqual(R.no_search_talk(rep, lambda _: None), rep)

    def test_the_assembly_calls_it(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("report = no_search_talk(report, log)", src)


class WholeOfAPart(unittest.TestCase):
    """C59: the writer of uranium try 3 of chain 930 fetched EIA's totals the ERW table holds."""

    BY_ID = {f"erw:eia_uranium_marketing_annual|eia_uranium:us|{v}": {} for v in
             ("purchased_foreign_origin", "purchased_total", "enrichment_foreign_origin", "enrichment_total",
              "purchased_from_foreign_suppliers", "price_purchased_total")}

    def test_a_part_finds_its_whole(self):
        h = "erw:eia_uranium_marketing_annual|eia_uranium:us|"
        self.assertEqual(R.whole_of(h + "purchased_foreign_origin", self.BY_ID), h + "purchased_total")
        self.assertEqual(R.whole_of(h + "enrichment_foreign_origin", self.BY_ID), h + "enrichment_total")
        self.assertEqual(R.whole_of(h + "purchased_from_foreign_suppliers", self.BY_ID), h + "purchased_total")

    def test_a_whole_or_an_unlisted_whole_finds_none(self):
        h = "erw:eia_uranium_marketing_annual|eia_uranium:us|"
        self.assertIsNone(R.whole_of(h + "purchased_total", self.BY_ID))
        self.assertIsNone(R.whole_of(h + "price_purchased_total", self.BY_ID))
        self.assertIsNone(R.whole_of("erw:other|x:y|imports_foreign_origin", self.BY_ID))
        self.assertIsNone(R.whole_of("", self.BY_ID))

    def test_the_writer_is_given_the_whole(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("The whole the series is a part of, from the same table", src)
        self.assertIn("wid = whole_of(picks[n][\"id\"], by_id)", src)


class AmongFound(unittest.TestCase):
    """C62: "Among the sum of the last twelve months found are", "Among the public money found are"."""

    def go(self, t):
        return R.found_not_largest({"text": t, "sources": []}, lambda _: None)["text"]

    def test_the_verb_agrees_and_the_noun_is_plural(self):
        self.assertEqual(self.go("The largest sum of the last twelve months is Montauk's facility of up to USD 200 million."),
                         "Among the sums found in the last twelve months is Montauk's facility of up to USD 200 million.")
        self.assertEqual(self.go("The largest public money was DOE's USD 2.7 billion of task orders."),
                         "Among the public money found is DOE's USD 2.7 billion of task orders.")
        self.assertEqual(self.go("The largest private financing is EVgo's USD 225 million facility."),
                         "Among the private financings found is EVgo's USD 225 million facility.")
        self.assertEqual(self.go("The largest financings of the year were the USD 9.75 billion financing of Commonwealth LNG and the USD 8.6 billion of CP2."),
                         "Among the financings found in the year are the USD 9.75 billion financing of Commonwealth LNG and the USD 8.6 billion of CP2.")

    def test_among_the_rows_goes_too(self):
        """Geothermal try 4 of chain 930: "The largest public money among the rows is"."""
        self.assertEqual(self.go("The largest public money among the rows is the Department of Energy's USD 99 million."),
                         "Among the public money found is the Department of Energy's USD 99 million.")

    def test_rows_talk_still_goes(self):
        self.assertEqual(self.go("The largest public money in these rows is the Department of Energy's selection of up to USD 25 million."),
                         "Among the public money found is the Department of Energy's selection of up to USD 25 million.")


class AmountsInMillions(unittest.TestCase):
    """C64: "USD 9,381 thousand" in a Capital row."""

    def test_thousands_become_millions_with_their_digits(self):
        rows = [{"company": "OPAL Fuels", "amount": "9,381 thousand USD"}, {"company": "X", "amount": "450 thousand USD"},
                {"company": "Y", "amount": "12,500 thousand USD"}, {"company": "Z", "amount": "up to 200 million USD"},
                {"company": "W", "amount": "1,234.5 thousand USD"}]
        out = R.amounts_in_millions(rows, lambda _: None)
        self.assertEqual([x["amount"] for x in out], ["9.381 million USD", "450 thousand USD", "12.5 million USD",
                                                       "up to 200 million USD", "1.2345 million USD"])

    def test_the_assembly_calls_it(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("rounds[:] = amounts_in_millions(rounds, log)", src)


class SinceFirstYear(unittest.TestCase):
    """Chain 930 (C91): a rank said "since" the first year of a series drawn whole is said against its span."""
    S = {"freq": "P1Y", "cut": False, "points": [[f"{y}-01-01", v] for y, v in zip(range(2004, 2026), range(22))]}

    def test_the_first_year_is_said_as_a_span(self):
        got = R.since_first_year("It was 21 months in 2025, the highest since 2004.", self.S, lambda *_: None, "t")
        self.assertEqual(got, "It was 21 months in 2025, the highest of any year from 2004 to 2025.")

    def test_a_month_name_keeps_its_month(self):
        s = dict(self.S, freq="P1M", points=[[f"{y}-11-01", v] for y, v in zip(range(2017, 2026), range(9))])
        got = R.since_first_year("November 2025 was the lowest November since 2017.", s, lambda *_: None, "t")
        self.assertEqual(got, "November 2025 was the lowest November from 2017 to 2025.")

    def test_a_later_year_or_a_cut_series_stays(self):
        text = "It was the highest since 2010."
        self.assertEqual(R.since_first_year(text, self.S, lambda *_: None, "t"), text)
        self.assertEqual(R.since_first_year("the highest since 2004", dict(self.S, cut=True), lambda *_: None, "t"), "the highest since 2004")


class AmountFromTitle(unittest.TestCase):
    """Chain 930 (C95): a Capital row with no amount takes the one USD amount a cited page's title gives for its company."""

    class Run:
        def __init__(self, sources):
            self.sources = {s["id"]: s for s in sources}

    def test_the_title_s_amount_is_taken(self):
        r = self.Run([{"id": "S103", "title": "Delfin Announces $5 Billion Final Investment Decision on Delfin FLNG 1"}])
        got = R.amount_from_title(r, {"company": "Delfin Midstream", "amount": "not disclosed", "currency": "", "sources": ["S103"]}, lambda *_: None)
        self.assertEqual((got["amount"], got["currency"]), ("5 billion", "USD"))

    def test_two_amounts_or_another_company_leave_it(self):
        r = self.Run([{"id": "S1", "title": "Delfin raises $300 million and signs $5 billion agreement"},
                      {"id": "S2", "title": "Glenfarne closes $500 million"}])
        x = {"company": "Delfin Midstream", "amount": "not disclosed", "currency": "", "sources": ["S1"]}
        self.assertEqual(R.amount_from_title(r, x, lambda *_: None), x)
        y = {"company": "Delfin Midstream", "amount": "not disclosed", "currency": "", "sources": ["S2"]}
        self.assertEqual(R.amount_from_title(r, y, lambda *_: None), y)
        z = {"company": "Delfin Midstream", "amount": "200 million", "currency": "USD", "sources": ["S1"]}
        self.assertEqual(R.amount_from_title(r, z, lambda *_: None), z)


class HighInsideYear(unittest.TestCase):
    """Chain 930 (C110): a monthly series' highest month in its last twelve is named when the Fact leaves it out."""
    VALS = [400000.0 + i for i in range(7)] + [573089.0] + [500000.0 + i for i in range(7)] + [540000.0]      # August 2025 to November 2026, March 2026 the high
    S = {"freq": "P1M", "unit": "MMcf", "cut": True,
         "points": [[f"{2025 + (i + 7) // 12}-{(i + 7) % 12 + 1:02d}-01", v] for i, v in enumerate(VALS)]}

    def test_the_high_is_named_against_the_span(self):
        got = R.high_inside_year("Exports were 540,000 MMcf in November 2026.", self.S, lambda *_: None, "t")
        self.assertTrue(got.endswith("March 2026, at 573,089 MMcf, was the highest of any month from August 2025 to November 2026."), got)

    def test_a_fact_that_names_the_month_or_an_older_high_stays(self):
        text = "Exports peaked in March 2026."
        self.assertEqual(R.high_inside_year(text, self.S, lambda *_: None, "t"), text)
        old = dict(self.S, points=[[p[0], 900000.0 if i == 0 else p[1]] for i, p in enumerate(self.S["points"])])
        self.assertEqual(R.high_inside_year("x.", old, lambda *_: None, "t"), "x.")
        self.assertEqual(R.high_inside_year("x.", dict(self.S, freq="P1Y"), lambda *_: None, "t"), "x.")

    def test_the_span_needs_no_second_word_on_where_it_begins(self):
        got = R.high_inside_year("Exports were 540,000 MMcf in November 2026.", self.S, lambda *_: None, "t")
        self.assertEqual(R.window_edge(got, self.S, lambda *_: None, "t"), got)

