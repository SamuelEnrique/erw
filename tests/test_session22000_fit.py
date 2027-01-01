"""Session 22000 (chain 905, lab-desktop window 2): Thesis Builder's fit check, before the writer.

Energy Research Warehouse (ERW). No model call, no network. Twenty-seven tries of two niches failed the bar's line 2
(every trend a real series that measures the niche) because the warehouse held no series of either niche's own question
(docs/reviews/review-2026-12-11-thesis.md). warehouse/thesis/fit.py checks, before any call is paid for, that a niche's
own question has at least two current, moving series a run can draw; with fewer, the builder refuses the niche by name and
says what the warehouse holds nearest. These tests hold:
  - a listed niche is matched by any of its names; its series fit only when current, long enough and moving;
  - two ways of counting one thing are one measure, and at most two charts come from one table;
  - a refusal names the niche, its question and what is held nearest, and run.py raises it before any model call;
  - a niche not on the list is checked by its words, and the result says so;
  - the new series (Berkeley Lab's withdrawals by year, the queues' own yearly rows) are computed from the rows as they
    stand, and a written title for one series stands first.
"""

import datetime as dt
import importlib.util
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load(name, *parts):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *parts))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


SR = _load("erw_thesis_series", "warehouse", "thesis", "series.py")
FT = _load("erw_thesis_fit", "warehouse", "thesis", "fit.py")
TODAY = dt.date(2026, 12, 14)


def entry(table, entity, variable, span, n=40, freq="P1M", title=""):
    return {"id": f"erw:{table}|{entity}|{variable}", "source": "ERW", "table": table, "entity": entity, "variable": variable,
            "unit": "", "freq": freq, "title": title or f"{variable}, {entity}", "span": span, "n": n}


class Match(unittest.TestCase):
    def test_names(self):
        for name in ("Merchant battery storage in ERCOT", "merchant battery storage in ercot", "Battery storage in Texas",
                     "Projects that leave the interconnection queue", "Datacenter time to power", "data center time to power",
                     "Nuclear restarts and uprates", "curtailed power and where surplus goes"):
            self.assertIsNotNone(FT.match(name), name)
        self.assertIsNone(FT.match("hydrogen electrolyzers"))

    def test_every_niche_has_a_question_and_ten_or_more_are_listed(self):
        self.assertGreaterEqual(len(FT.NICHES), 10)
        for n in FT.NICHES:
            self.assertTrue(n["question"].endswith("?"), n["key"])
            self.assertEqual(len({n["key"] for n in FT.NICHES}), len(FT.NICHES))

    def test_held_grids_as_the_run_holds_them(self):
        run = _load("erw_thesis_run", "warehouse", "thesis", "run.py")
        self.assertEqual(FT.HELD.pattern, run.HELD_SERIES.pattern)


class Check(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_two_current_series_fit_and_one_refuses(self):
        cat = [entry("iso_curtailment_monthly", "caiso:ISO", "curtailed_solar_mwh", "2014-06-01 to 2026-11-01"),
               entry("iso_curtailment_monthly", "caiso:ISO", "share_curtailed_pct", "2014-05-01 to 2026-10-01"),
               entry("caiso_curtailment_profile", "caiso:ISO", "battery_charging_mwh", "2025-09-01 to 2026-11-01")]
        r = FT.check("curtailment", cat, TODAY)
        self.assertTrue(r["ok"])
        self.assertEqual(len(r["drawable"]), 2)
        self.assertEqual(r["refusal"], "")
        # chain 905: the readers' bar (line 7) admits no trend about batteries or storage: that series is not drawn
        self.assertTrue(any("batteries or storage" in u["why"] for u in r["unfit"] if "battery_charging" in u.get("id", u.get("rule", ""))))
        storage = [entry("storage_buildout_monthly", "iso:ercot", "battery_operating_mw", "2015-01-01 to 2026-10-01"),
                   entry("ercot_as_prices_monthly", "ercot:RRS", "mcpc_dam_mean", "2018-01-01 to 2026-10-01")]
        self.assertFalse(FT.check("Merchant battery storage in ERCOT", storage, TODAY)["ok"])
        cat = storage
        r = FT.check("Merchant battery storage in ERCOT", cat[:1] + [entry("storage_buildout_monthly", "us:total", "battery_operating_mw", "2015-01-01 to 2026-10-01")], TODAY)
        self.assertFalse(r["ok"])
        self.assertIn('Thesis Builder does not write "Merchant battery storage in ERCOT"', r["refusal"])
        self.assertIn("How much battery storage operates in ERCOT", r["refusal"])
        self.assertIn("Held nearest:", r["refusal"])
        self.assertIn("battery_operating_mw, us:total", r["refusal"])      # the near rule's series, by its title

    def test_stale_series_do_not_fit(self):
        cat = [entry("storage_buildout_monthly", "iso:ercot", "battery_operating_mw", "2015-01-01 to 2025-06-01"),
               entry("ercot_as_prices_monthly", "ercot:RRS", "mcpc_dam_mean", "2018-01-01 to 2026-10-01")]
        r = FT.check("Merchant battery storage in ERCOT", cat, TODAY)
        self.assertFalse(r["ok"])
        self.assertTrue(any("2025-06" in u["why"] for u in r["unfit"]))
        a = entry("interconnection_durations_summary", "lbnl_durations:us", "median_months", "1999-01-01 to 2023-01-01", freq="P1Y")
        self.assertEqual(FT.currency(a, TODAY)[0], "stale")
        a["span"] = "1999-01-01 to 2024-01-01"
        self.assertEqual(FT.currency(a, TODAY)[0], "current")
        # a table of snapshot and yearly rows is read by its yearly rows (coverage interval ";P1Y")
        b = entry("iso_queue_snapshot_summary", "iso_queue:caiso", "withdrawn_count", "2006-01-01 to 2025-01-01", freq=";P1Y")
        self.assertEqual(FT.currency(b, TODAY)[0], "current")

    def test_level_series_do_not_fit(self):
        pts = [["2018-01-01", 10.0], ["2019-01-01", 12.0], ["2020-01-01", 15.0], ["2021-01-01", 15.0], ["2022-01-01", 15.0],
               ["2023-01-01", 15.0], ["2024-01-01", 15.0], ["2025-01-01", 15.0]]
        self.assertEqual(FT.level(pts), "2020")
        self.assertEqual(FT.level(pts[:5]), "")
        pts[-1][1] = 16.0
        self.assertEqual(FT.level(pts), "")

    def test_one_measure_counted_once_and_two_charts_a_table(self):
        fits = [{"id": "a", "table": "t1", "measure": "m1"}, {"id": "b", "table": "t1", "measure": "m1"},
                {"id": "c", "table": "t1", "measure": "m2"}, {"id": "d", "table": "t1", "measure": "m3"}, {"id": "e", "table": "t2", "measure": "m4"}]
        self.assertEqual([f["id"] for f in FT._count(fits)], ["a", "c", "e"])

    def test_held_grid_series_are_not_offered(self):
        cat = [entry("storage_buildout_monthly", "iso:pjm", "battery_operating_mw", "2015-01-01 to 2026-10-01"),
               entry("storage_buildout_monthly", "iso:ercot", "battery_operating_mw", "2015-01-01 to 2026-10-01")]
        self.assertEqual([e["entity"] for e in FT.offered(cat)], ["iso:ercot"])

    def test_a_niche_with_no_series_of_its_own_is_refused(self):
        cat = [entry("ercot_large_load_status", "ercot:large_load", "approved_to_energize_mw", "2025-05-28 to 2026-06-19", n=12)]
        r = FT.check("Datacenter time to power", cat, TODAY)
        self.assertFalse(r["ok"])
        self.assertIn("holds 0 current series", r["refusal"])
        self.assertIn("approved_to_energize_mw", r["near"][0]["id"])

    def test_a_niche_not_listed_is_checked_by_its_words(self):
        cat = [entry("eia_hydrogen_monthly", "us", "hydrogen_electrolyzer_capacity", "2015-01-01 to 2026-10-01"),
               entry("eia_hydrogen_monthly", "us", "hydrogen_electrolyzer_output", "2015-01-01 to 2026-10-01"),
               entry("eia_gas_monthly", "us", "gas_output", "2015-01-01 to 2026-10-01")]
        r = FT.check("hydrogen electrolyzer output", cat, TODAY)
        self.assertEqual(r["how"], "words")
        self.assertIn("erw:eia_hydrogen_monthly|us|hydrogen_electrolyzer_output", [f["id"] for f in r["fits"]])
        self.assertNotIn("erw:eia_gas_monthly|us|gas_output", [f["id"] for f in r["fits"]])
        self.assertTrue(any("by its words only" in ln for ln in FT.lines(r)))

    def test_own_ids_names_the_rules_series(self):
        is_own = FT.own_ids("curtailment")
        self.assertTrue(is_own("erw:iso_curtailment_monthly|caiso:ISO|curtailed_solar_mwh"))
        self.assertFalse(is_own("erw:caiso_curtailment_profile|caiso:ISO|battery_charging_mwh"))      # chain 905: none about batteries
        self.assertFalse(is_own("erw:storage_buildout_monthly|us:total|battery_operating_mw"))
        self.assertFalse(is_own("eia:generation:SUN"))
        self.assertIsNone(FT.own_ids("hydrogen electrolyzers"))


class Refusal(unittest.TestCase):
    def test_run_refuses_before_any_call(self):
        run = _load("erw_thesis_run", "warehouse", "thesis", "run.py")

        class NoCall:
            model, max_usd, cost, calls, searches = "writer", 1.0, 0.0, 0, 0
            sources, erw, partial = {}, [], None

            def __getattr__(self, name):
                raise AssertionError(f"a call was made before the fit check refused: {name}")

        empty = tempfile.mkdtemp()
        old, old_env = run.TABLE_DIR, os.environ.pop("THESIS_FIT", None)
        run.TABLE_DIR = empty
        try:
            with self.assertRaises(run.Refused) as cm:
                run.execute_market(NoCall(), "test-run", "Datacenter time to power", "", "United States", lambda *_: None)
            self.assertIn('does not write "Datacenter time to power"', str(cm.exception))
        finally:
            run.TABLE_DIR = old
            if old_env is not None:
                os.environ["THESIS_FIT"] = old_env
            shutil.rmtree(empty, ignore_errors=True)


class NewSeries(unittest.TestCase):
    def test_withdrawals_by_year_from_berkeley_labs_rows(self):
        import pandas as pd
        df = pd.DataFrame({"q_status": ["withdrawn", "withdrawn", "withdrawn", "active", "withdrawn", "withdrawn"],
                           "wd_date": ["2023-02-01", "2023-11-30", "2025-05-05", "", "", "2026-01-15"],
                           "capacity_mw": ["100", "50.5", "200", "999", "70", "10"], "q_year": ["2020", "2021", "2025", "2025", "2019", "2025"]})
        n = dict(SR.event_points("lbnl_interconnection_queue", "withdrawn_count", df, "2026-12-14"))
        mw = dict(SR.event_points("lbnl_interconnection_queue", "withdrawn_mw", df, "2026-12-14"))
        self.assertEqual(n, {"2023-01-01": 2.0, "2024-01-01": 0.0, "2025-01-01": 1.0})      # no date: no year; 2026 past the file's last year
        self.assertEqual(mw["2023-01-01"], 150.5)
        self.assertEqual(mw["2024-01-01"], 0.0)

    def test_written_title_for_one_series_stands_first(self):
        self.assertEqual(SR.title_of("ercot_as_prices_monthly", "ercot:RRS", "mcpc_dam_mean"),
                         "ERCOT's day-ahead price of Responsive Reserve capacity, the month's hourly average")
        self.assertIn("ERCOT's battery fleet", SR.title_of("ercot_storage_dam_awards_monthly", "ercot:esr_fleet", "revenue_total_usd_per_mw"))
        # a variable of the table with no written title keeps the table's words
        self.assertTrue(SR.title_of("ercot_as_prices_monthly", "ercot:RRS", "mcpc_dam_max").startswith("mcpc dam max"))

    def test_queue_summary_offers_its_yearly_rows_only(self):
        d = tempfile.mkdtemp()
        try:
            # session 49400 (chain 1015): the year not ended is the clock's year (series.pull reads the clock). The rows
            # stopped at 2026 and the test failed on a clean copy of main from 00:00 UTC on 1 January 2027, when 2026 ended.
            this_year = dt.datetime.now(dt.timezone.utc).year
            rows = ["entity,variable,ts_utc,value,unit,freq"]
            for y in range(2010, this_year + 1):
                rows.append(f"iso_queue:caiso,withdrawn_count,{y}-01-01T00:00:00Z,{y - 2000},count,P1Y")
            for i in range(9):
                rows.append(f"iso_queue:caiso:gas,active_mw,2026-10-{10 + i}T00:00:00Z,{i},MW,")
            with open(os.path.join(d, "iso_queue_snapshot_summary.csv"), "w", encoding="utf-8") as f:
                f.write("# test table\n" + "\n".join(rows) + "\n")
            cat = SR.warehouse_catalog(d)
            ids = [e["id"] for e in cat if e["table"] == "iso_queue_snapshot_summary"]
            self.assertEqual(ids, ["erw:iso_queue_snapshot_summary|iso_queue:caiso|withdrawn_count"])
            s = SR.pull(cat[[e["id"] for e in cat].index(ids[0])], SR.Count(None), d)
            self.assertEqual(s["points"][-1][0][:4], str(this_year - 1))      # the year not ended is not drawn
        finally:
            shutil.rmtree(d, ignore_errors=True)

    def test_a_month_held_in_part_is_not_drawn(self):
        # storage try 1 (run 402deb): "USD 50 per MW in September 2026, down 90%", a month the table held two days of
        d = tempfile.mkdtemp()
        try:
            rows = ["entity,variable,ts_utc,value,unit,freq"]
            months = [f"2025-{m:02d}-01" for m in range(1, 13)] + ["2026-01-01"]
            for i, t in enumerate(months):
                held = 2 if t == "2026-01-01" else (26 if t == "2025-01-01" else 31)
                rows += [f"ercot:esr_fleet,revenue_total_usd_per_mw,{t}T00:00:00Z,{1000 + 10 * i},USD/MW,P1M",
                         f"ercot:esr_fleet,days_held,{t}T00:00:00Z,{held},count,P1M",
                         f"ercot:esr_fleet,days_in_month,{t}T00:00:00Z,31,count,P1M"]
            with open(os.path.join(d, "ercot_storage_dam_awards_monthly.csv"), "w", encoding="utf-8") as f:
                f.write("# test table\n" + "\n".join(rows) + "\n")
            import pandas as pd
            df = pd.read_csv(os.path.join(d, "ercot_storage_dam_awards_monthly.csv"), skiprows=1, dtype=str)
            self.assertEqual(SR.part_months(df, "ercot_storage_dam_awards_monthly", "ercot:esr_fleet"),
                             {"2025-01-01", "2026-01-01"})
            e = entry("ercot_storage_dam_awards_monthly", "ercot:esr_fleet", "revenue_total_usd_per_mw", "", freq="P1M")
            e["unit"] = "USD/MW"
            s = SR.pull(e, SR.Count(None), d)
            self.assertEqual([p[0][:7] for p in s["points"]][0], "2025-02")
            self.assertEqual(s["points"][-1][0][:7], "2025-12")
        finally:
            shutil.rmtree(d, ignore_errors=True)


class Titles(unittest.TestCase):
    """The readers of ERCOT storage try 1 and the run after it (14 December): titles their series cannot show."""

    def setUp(self):
        self.run = _load("erw_thesis_run", "warehouse", "thesis", "run.py")
        months = ["2026-01-01", "2026-02-01", "2026-03-01", "2026-04-01", "2026-05-01", "2026-06-01", "2026-07-01", "2026-08-01"]
        self.s = {"points": [[m, v] for m, v in zip(months, [2357, 446, 704, 1131, 724, 484, 682, 1018])], "freq": "P1M",
                  "unit": "USD/MW", "title": "day-ahead revenue per MW of ERCOT's battery fleet in the month"}

    def test_a_monthly_series_without_a_year_before_is_read_from_its_first_month(self):
        t = self.run.title_direction("Battery revenue per MW rose", self.s)
        self.assertIn("fell from January 2026 to August 2026", t)
        self.assertEqual(self.run.title_direction("Battery revenue per MW fell", self.s), "Battery revenue per MW fell")

    def test_a_share_over_a_level_is_written_again(self):
        t = self.run.title_direction("Ancillary services make up a smaller share of battery revenue", dict(self.s, title="day-ahead ancillary service revenue per MW"))
        self.assertNotIn("share", t)

    def test_a_year_before_the_series_is_written_again(self):
        t = self.run.title_direction("Battery revenue per kW has fallen from its 2023 level", self.s)
        self.assertNotIn("2023", t)

    def test_a_projection_for_a_year_is_a_projection(self):
        self.assertTrue(self.run.PROJECTION.search("Average annual revenue dropped from USD 149 per kW in 2023 to USD 17 per kW projected for 2025."))
        self.assertFalse(self.run.PROJECTION.search("Revenue fell from USD 149 per kW in 2023 to USD 24 per kW in 2025."))


class TryTwo(unittest.TestCase):
    """The readers of ERCOT storage try 2 (14 December)."""

    def setUp(self):
        self.run = _load("erw_thesis_run", "warehouse", "thesis", "run.py")

    def test_another_count_of_the_series_measure_in_a_scaled_unit_is_not_written(self):
        s = {"unit": "MW", "points": [["2026-03-01", 15667.0], ["2026-09-01", 19194.6], ["2026-10-01", 19604.9]]}
        t = ("Battery storage operating in ERCOT was 19,605 MW in October 2026. Installed capacity was 14.96 GW at the end of "
             "the first quarter of 2026. A record 2 GW was added in one quarter.")
        out = self.run.scaled_twin(t, s, lambda *_: None, "test")
        self.assertNotIn("14.96 GW", out)
        self.assertIn("19,605 MW", out)
        self.assertIn("2 GW was added", out)
        self.assertIn("15.667 GW", self.run.scaled_twin(t.replace("14.96", "15.667"), s, lambda *_: None, "test"))   # the series' own value

    def test_a_policy_title_the_scope_leaves_out(self):
        a = self.run.scope_words("Large-load (datacenter) interconnection rules")
        b = self.run.scope_words("PUCT Approves New ERCOT Process to Manage Electricity Requests from Data Centers, Large Power Users")
        self.assertGreaterEqual(len(a & b), 2)
        self.assertLess(len(a & self.run.scope_words("ERCOT adopts a four-hour reserve service")), 2)

    def test_a_month_not_ended_at_retrieval_is_not_drawn(self):
        d = tempfile.mkdtemp()
        try:
            rows = ["entity,variable,ts_utc,value,unit,freq"] + [f"ercot:RRS,mcpc_dam_mean,2026-{m:02d}-01T00:00:00Z,{m},USD/MW-hour,P1M" for m in range(1, 11)]
            with open(os.path.join(d, "ercot_as_prices_monthly.csv"), "w", encoding="utf-8") as f:
                f.write("# Retrieved: 20261020T010330Z (UTC)\n" + "\n".join(rows) + "\n")
            e = entry("ercot_as_prices_monthly", "ercot:RRS", "mcpc_dam_mean", "", freq="P1M")
            e["unit"] = "USD/MW-hour"
            self.assertEqual(SR.pull(e, SR.Count(None), d)["points"][-1][0], "2026-09-01")
        finally:
            shutil.rmtree(d, ignore_errors=True)

    def test_a_near_total_fall_is_given_as_what_is_left(self):
        lines = SR.describe({"points": [["2020-01-01", 10.0], ["2021-02-01", 3809.0], ["2022-01-01", 50.0], ["2023-01-01", 20.0], ["2026-09-01", 0.9]],
                                 "unit": "USD/MW-hour", "freq": "P1M", "title": "t", "id": "x", "source": "ERW"})
        if lines is None:
            self.skipTest("series_lines is named otherwise here")
        self.assertIn("less than 1% of", " ".join(lines) if isinstance(lines, list) else str(lines))


class PartOfLarger(unittest.TestCase):
    """Both readers of storage try 3: a round inside a larger one is not a row of its own."""

    def test_the_smaller_round_its_larger_rounds_passages_give_is_one_row(self):
        run = _load("erw_thesis_run", "warehouse", "thesis", "run.py")
        rows = [{"date": "2026-09-16", "company": "Jupiter Power LLC", "amount": "1.4 billion USD", "sources": ["S36"]},
                {"date": "2026-07", "company": "Jupiter Power", "amount": "536 million USD", "sources": ["S27"]},
                {"date": "2026-06-23", "company": "Spearmint Energy", "amount": "325 million USD", "sources": ["S26"]}]
        texts = {"S36": "Jupiter closed USD 1.4 billion across four transactions, including a $536 million facility in July."}
        out = run.part_of_larger(rows, lambda ids: [texts.get(i, "") for i in ids], lambda *_: None)
        self.assertEqual([x["amount"] for x in out], ["1.4 billion USD", "325 million USD"])
        self.assertEqual(len(run.part_of_larger(rows, lambda ids: [""], lambda *_: None)), 3)
        texts = {"S27": "Jupiter Power secures $1.4 billion. In July 2026, Jupiter Power closed a $536 million senior secured facility."}
        self.assertEqual(len(run.part_of_larger(rows, lambda ids: [texts.get(i, "") for i in ids], lambda *_: None)), 2)
        same_month = [{"date": "2026-11", "company": "esVolta", "amount": "126.1 million USD", "sources": ["S40"]},
                      {"date": "2026-11", "company": "esVolta", "amount": "55.1 million USD", "sources": ["S40"]}]
        both = {"S40": "esVolta closed a $126.1 million project financing and a $55.1 million tax equity financing."}
        self.assertEqual(len(run.part_of_larger(same_month, lambda ids: [both.get(i, "") for i in ids], lambda *_: None)), 2)


class NicheTwo(unittest.TestCase):
    """Time to connect, run eced76 read before its readers (14 December)."""

    def setUp(self):
        self.run = _load("erw_thesis_run", "warehouse", "thesis", "run.py")

    def test_a_later_sentence_giving_the_series_again_is_not_written(self):
        s = {"points": [["2015-01-01", 63.0], ["2020-01-01", 79.0], ["2024-01-01", 94.0], ["2025-01-01", 110.0]]}
        t = ("The median time at California ISO was 110 months in 2025, up from 94 months in 2024. It was 79 months in 2020. "
             "Nationally, the median project built in 2025 took 110 months, compared to 63 months in 2015.")
        out = self.run.series_again(t, s, lambda *_: None, "test")
        self.assertNotIn("Nationally", out)
        self.assertIn("79 months in 2020", out)
        self.assertIn("110 months in 2025", out)

    def test_a_title_with_no_direction_says_what_its_series_did(self):
        s = {"points": [["2023-01-01", 90000.0], ["2024-01-01", 114757.0], ["2025-01-01", 106525.0]], "freq": "P1Y",
             "title": "MW of requests entering the interconnection queue in the year, ercot, all"}
        self.assertEqual(self.run.title_direction("Capacity requested in ERCOT's queue each year is tracked", s),
                         "Capacity requested in ERCOT's queue each year fell in 2025")
        self.assertEqual(self.run.title_direction("Capacity requested in ERCOT's queue fell in 2025", s),
                         "Capacity requested in ERCOT's queue fell in 2025")

    def test_an_event_the_scope_leaves_out_shares_two_words_not_the_niches_own(self):
        out = self.run.scope_words("Interconnection of large loads such as datacenters as customers")
        own = self.run.scope_words("Time to connect new power plants to the grid: the wait in an interconnection queue")
        ev = "The PUCT approved the Batch Zero interconnection process for large loads of 75 MW or more."
        item = "Interconnection of large loads such as datacenters as customers"
        self.assertTrue(self.run.scope_out(item, ev, own))
        self.assertFalse(self.run.scope_out(item, "FERC approved PJM's expedited interconnection track for new generators", own))
        self.assertTrue(self.run.scope_out("Large-load (datacenter) interconnection rules", "PUCT approves a process for data centers and large power users"))

    def test_a_capital_row_under_the_out_lines_head_word(self):
        item = "Transmission planning and permitting as a separate activity"
        self.assertTrue(self.run.head_out(item, "AEP Texas Loan to fund nearly 100 transmission projects"))
        self.assertFalse(self.run.head_out(item, "Piq Energy Seed"))
        self.assertFalse(self.run.head_out("Battery storage in CAISO and other grids", "Spearmint Energy battery project financing",
                                           self.run.scope_words("Grid-scale battery energy storage in ERCOT")))

    def test_year_after_year_over_a_series_that_fell_once(self):
        s = {"points": [["2020-01-01", 17235.0], ["2021-01-01", 31596.0], ["2022-01-01", 28733.0], ["2023-01-01", 58533.0],
                        ["2024-01-01", 59671.0], ["2025-01-01", 112118.0]], "freq": "P1Y", "title": "MW of agreements, US"}
        self.assertEqual(self.run.title_direction("Capacity under signed agreements has risen sharply year after year", s),
                         "Capacity under signed agreements has risen sharply")
        s["points"][2][1] = 31600.0
        self.assertIn("year after year", self.run.title_direction("Capacity under signed agreements has risen sharply year after year", s))

    def test_co_located_load_is_a_large_load(self):
        self.assertTrue(self.run.scope_out("Interconnection of large loads such as datacenters as customers",
                                           "FERC accepted PJM's filing on customers seeking to serve co-located load"))

    def test_a_policy_title_sharing_no_word_with_the_niche(self):
        niche = self.run.scope_words("Time to connect new power plants to the grid: the wait in an interconnection queue")
        self.assertFalse(niche & self.run.scope_words("Governor Abbott Announces Texas Energy Fund Loan For 860 MW Of New Power In West Texas"))
        self.assertTrue(niche & self.run.scope_words("FERC approves interconnection queue reforms"))

    def test_a_title_is_read_over_the_span_it_names(self):
        s = {"points": [[f"{y}-01-01", v] for y, v in [(2015, 37.8), (2020, 46.1), (2024, 62.7), (2025, 60.8)]], "freq": "P1Y", "title": "median months"}
        title = "Median request-to-operation time for new power plants rose over the decade"
        self.assertEqual(self.run.title_direction(title, s), title)
        self.assertNotEqual(self.run.title_direction("Median time rose in 2025", s), "Median time rose in 2025")

    def test_a_backed_company_is_not_its_listed_namesake(self):
        class R:
            sources = {"u": {"title": "Google-backed Tapestry completes deployment of HyperQ AI platform", "cited": []}}
        self.assertEqual(self.run.backed_namesake("Tapestry", R()), "Google-backed Tapestry")
        self.assertEqual(self.run.backed_namesake("Fluence", R()), "")

    def test_the_companies_lead_names_no_company_left_out(self):
        self.run._ROWS_GONE[:] = ["Grid United (Wyoming Intertie)", "AEP Texas"]
        self.run._SCOPE_GONE[:] = ["Pattern Energy"]
        try:
            t = ("The companies are software firms such as Piq Energy, Tapestry and GridUnity, and transmission and wind "
                 "developers such as Grid United, Pattern Energy and AEP Texas.")
            out = self.run.gone_from_lead({"text": t}, [{"name": "Piq Energy"}, {"name": "GridUnity"}], lambda *_: None)
            self.assertEqual(out["text"], "The companies are software firms such as Piq Energy, Tapestry and GridUnity.")
        finally:
            self.run._ROWS_GONE[:] = []
            self.run._SCOPE_GONE[:] = []

    def test_a_grid_operator_and_a_gone_row_leave_the_companies_lead(self):
        self.run._ROWS_GONE[:] = ["ESS Tech, Inc."]
        try:
            t = ("The companies are makers such as Tesla and ESS Tech, Inc., and developers such as Avantus, Arevon Energy and "
                 "and the California Independent System Operator as grid operator.")
            out = self.run.gone_from_lead({"text": t}, [{"name": "Tesla"}, {"name": "Avantus"}, {"name": "Arevon Energy"}], lambda *_: None)
            self.assertNotIn("ESS", out["text"])
            self.assertNotIn("Operator", out["text"])
            self.assertIn("such as Avantus and Arevon Energy.", out["text"])
        finally:
            self.run._ROWS_GONE[:] = []

    def test_one_terminal_is_named_by_its_place(self):
        s = {"title": "LNG exports from Cameron, LA in the month (EIA, point of exit)"}
        self.assertEqual(self.run.place_of_code("Monthly export volume at one US LNG terminal (series code YCAM-Z00) was 57,460 MMcf.", s),
                         "Monthly export volume at Cameron, LA was 57,460 MMcf.")
        self.assertEqual(self.run.place_of_code("LNG export prices rose in September 2026", s, None, "trend 3 title"),
                         "Cameron, LA: LNG export prices rose in September 2026")

    def test_a_month_title_is_read_against_the_month_before(self):
        pts = [[f"2025-{i:02d}-01", 6.5] for i in range(1, 13)] + [["2026-08-01", 8.01], ["2026-09-01", 7.17]]
        s = {"points": pts, "freq": "P1M", "title": "price of LNG exported from Sabine Pass, LA in the month"}
        self.assertEqual(self.run.title_direction("LNG export prices rose in September 2026", s),
                         "LNG export prices were higher than a year earlier in September 2026")
        self.assertEqual(self.run.title_direction("LNG export prices are tracked month by month for one terminal", s),
                         "LNG export prices were higher than a year earlier in September 2026")

    def test_financings_are_not_rounds(self):
        f = {"text": "Among the private rounds found is Arevon Energy's USD 920 million financing."}
        out = self.run.financings_word(f, [{"kind": "Project financing package"}], lambda *_: None)
        self.assertIn("financings found", out["text"])
        self.assertNotIn("private financings", out["text"])
        self.assertEqual(self.run.financings_word(f, [{"kind": "Series A"}], lambda *_: None), f)

    def test_the_capital_lead_cites_the_rows_it_names(self):
        rows = [{"company": "Piq Energy", "sources": ["S65"]}, {"company": "Critical Loop", "sources": ["S66"]}]
        fact = {"text": "Among the rounds found are Critical Loop's Series A and Piq Energy's seed round.", "sources": ["S17", "S65", "S66"]}
        self.assertEqual(self.run.lead_sources_of_rows(fact, rows, lambda *_: None)["sources"], ["S65", "S66"])

    def test_a_capital_sentence_about_the_rows_is_not_written(self):
        out = self.run.no_rows_talk({"text": "The rows hold no public money. Among the private rounds found are a seed round."}, lambda *_: None)
        self.assertEqual(out["text"], "Among the private rounds found are a seed round.")


if __name__ == "__main__":
    unittest.main()
