"""Chain 820, session 15005 (part D): the portable laptop's Friday walk rows FW8 to FW16, mended.

Rows in docs/state/landing_request_window1.md. FW16 (the charge stored at a day's end) is tested in
tests/test_session15001.py, DayEnd; the rest here, from the files.
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class FW8DailyStep(unittest.TestCase):
    def test_data_machine_runs_and_commits_it(self):
        s = read("warehouse", "run_data_machine.sh")
        self.assertIn("soft_step dm_battery_carbon \"$PYTHON\" warehouse/derived/battery_carbon.py --keep-same --hours-csv site/public/battery/erw_2026_battery_carbon.csv", s)
        self.assertIn('group dm_test_battery_carbon "dm_battery_carbon" "tests.test_session15001" -- site/data/battery_carbon.json site/public/battery/erw_2026_battery_carbon.csv', s)
        self.assertIn("PAGE_PATHS+=(site/data/battery_carbon.json site/public/battery/erw_2026_battery_carbon.csv)", s)
        # after the stack, whose months it follows
        self.assertLess(s.index("soft_step dm_battery_stack "), s.index("soft_step dm_battery_carbon "))
        self.assertIn('"--keep-same"', read("warehouse", "derived", "battery_carbon.py"))


class FW9And14TheRow(unittest.TestCase):
    def test_row_for_a_battery_with_no_case_and_one_dispatch(self):
        s = read("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertIn("not built for this battery: the CO2 file holds ERCOT and CAISO", s)
        self.assertIn("the same dispatch as A, so the same CO2", s)
        self.assertIn("tSame: cols.a.y.rte === cols.b.y.rte && cols.a.y.cycles === cols.b.y.cycles", s)


class FW10SameHours(unittest.TestCase):
    def setUp(self):
        self.w = json.loads(read("site", "data", "decisions", "worked.json"))

    def test_battery_tons_over_days_held_at_both(self):
        a, b = self.w["records"][0]["options"]
        self.assertEqual(a["days_carbon"], b["days_carbon"])
        self.assertEqual(a["days_out_list"], b["days_out_list"])
        for o in (a, b):
            self.assertIn("mwh_left_per_mw", o)
            self.assertNotIn("by_day", o)
            self.assertAlmostEqual(o["t_avoided_per_mw"], o["t_discharged_per_mw"] - o["t_charged_per_mw"], delta=0.001)

    def test_load_months_carry_the_hours_held_at_both(self):
        months = self.w["records"][1]["intensity"]["months"]
        for g in ("ercot", "caiso"):
            for m, v in months[g].items():
                self.assertEqual(len(v), 6, (g, m))
                self.assertLessEqual(v[5], v[1], (g, m))
        self.assertIn("kg += v[4] ?? 0; held += v[5] ?? 0;", read("site", "lib", "decisionworked.ts"))


class HubAverageCarbon(unittest.TestCase):
    """The laptop's question under FW16: record 1's builder checks its hub-average run against the tab's carbon file."""

    def test_refuses_a_difference(self):
        import sys
        import tempfile
        for p in ("connectors", "derived"):
            sys.path.insert(0, os.path.join(ROOT, "warehouse", p))
        import decision_records as dr
        months = [f"2026-{m:02d}" for m in range(1, 13)]
        doc = {"cases": {"ercot|foresight|2": {"months": months, "summary": {"86|1": {"t_avoided_per_mw": 21.5344, "days_carbon": 360}}}}}
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "c.json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump(doc, f)
            self.assertIn("as the tab's file holds", dr.carbon_check({"t_avoided_per_mw": 21.5344, "days_carbon": 360}, months, p))
            with self.assertRaises(RuntimeError):
                dr.carbon_check({"t_avoided_per_mw": 18.3011, "days_carbon": 360}, months, p)
            self.assertIn("other months", dr.carbon_check({"t_avoided_per_mw": 1.0, "days_carbon": 1}, months[1:] + ["2027-01"], p))


class FW11TheCount(unittest.TestCase):
    def test_never_summed_across_records(self):
        s = read("site", "lib", "decisionrecord.ts")
        self.assertIn("mw += r.a.mw || 0;", s)
        self.assertIn("tByRecord", s)
        self.assertNotIn("tDifference", s)
        d = read("site", "app", "internal", "decisions", "Decisions.tsx")
        self.assertIn("never added", d)
        self.assertNotIn("tDifference", d)


class FW12License(unittest.TestCase):
    def test_which_rows_are_public(self):
        d = read("site", "app", "internal", "decisions", "Decisions.tsx")
        self.assertIn("for the rows this record reads; other publishers' rows in the table are held (license needed)", d)


class FW13And15Spans(unittest.TestCase):
    def test_each_figure_has_its_span(self):
        w = read("site", "lib", "decisionworked.ts")
        self.assertIn("usdOver: `over the life, ${a.life} years; on the tab's after-tax panel:", w)
        self.assertIn('tOver: "over the twelve months"', w)
        s = read("site", "app", "cost-of-power", "battery", "Scenarios.tsx")
        self.assertIn("usdOver: cols.a.y.life === cols.b.y.life ? `over the life, ${cols.a.y.life} years`", s)
        self.assertIn("<Over w={usdOver} />", read("site", "app", "internal", "decisions", "Decisions.tsx"))


class FW17To20(unittest.TestCase):
    def test_fw17_no_published_figure_without_its_page(self):
        self.assertNotIn("Modo Energy.", read("docs", "methods", "ercot_sced_curtailment.md"))

    def test_fw19_ercot_months_wait_said_in_the_internal_view(self):
        p = read("site", "app", "cost-of-power", "battery", "page.tsx")
        self.assertIn('const ercotWaits = internal && asked.grid === "ercot" && lastHeld !== null && behind >= 2;', p)
        self.assertIn('data-ercot-months-wait="1"', p)
        self.assertIn("robots", p[p.index('data-ercot-months-wait="1"'):][:600])

    def test_fw20_record_period_dated(self):
        w = read("site", "lib", "decisionworked.ts")
        self.assertIn("(the battery tab's last twelve months when this record was built, ${builtDay(WORKED.built)})", w)
        self.assertIn("when this record was built, ${builtDay(WORKED.built)})", w)
        self.assertNotIn("(the battery tab's last twelve months)`", w)


if __name__ == "__main__":
    unittest.main()
