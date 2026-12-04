"""Session 12410 (chain 805, window 3's hostile read T2): a publisher's projections are not drawn or stated as data.

Energy Research Warehouse (ERW). A Thesis report drew eia411_capacity_margins_annual's rows for 2017 to 2027, which are
EIA-411 projections made in November 2016 (x_projected "projected"), as one plain line of data. Samuel's order: drop or
dash projected rows everywhere. The Thesis builder was mended first (warehouse/thesis/series.py). These tests hold the
other readers that can reach a table mixing projections with observations (eia411's x_projected, eia_steo_forecasts'
x_kind "forecast", the AEO's and eia_ieo_projections' x_history "PROJECTION"):

    warehouse/chat/tools.py                       the Ask tools' query says how many rows matched are projections,
                                                  marks a latest, lowest or highest row that is one, and marks a time
                                                  group made only of projections
    warehouse/chat/general_series.py              the general chat's chart does not draw a group so marked; it names it
    warehouse/analysis/findings/findings_scanner.py  the daily scanner leaves projected rows out of every series
"""
import os
import sys
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
FINDINGS = os.path.join(ROOT, "warehouse", "analysis", "findings")
if FINDINGS not in sys.path:
    sys.path.insert(0, FINDINGS)
import tools  # noqa: E402
import general_series as GS  # noqa: E402
import findings_scanner as scanner  # noqa: E402


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def made_up_eia411():
    """A made-up table in eia411's form: one area's summer peak, 2014 to 2016 actual and 2017 to 2019 projected."""
    years = list(range(2014, 2020))
    return pd.DataFrame({
        "entity": "eia411:tre", "variable": "summer_peak_load", "unit": "MW", "freq": "P1Y", "node": "TRE (ERCOT)",
        "ts_utc": pd.to_datetime([f"{y}-06-01T00:00:00Z" for y in years], utc=True),
        "value": [100.0, 110.0, 120.0, 130.0, 140.0, 150.0],
        "x_projected": ["actual"] * 3 + ["projected"] * 3,
    })


def run_query(df, **kw):
    """tools.query on a made-up frame: no file, no citation, no license hold."""
    with mock.patch.object(tools, "_table", lambda name: df), \
            mock.patch.object(tools, "provenance", lambda name: {"table": name}), \
            mock.patch.object(tools.hold, "on", lambda: False):
        return tools.query("made_up_eia411", **kw)


class TheAskTools(unittest.TestCase):
    def test_the_three_projection_columns_are_named(self):
        """The query tool knows the three columns that mark a projection, with the value each publisher writes."""
        s = src("warehouse", "chat", "tools.py")
        self.assertIn('PROJECTION_FLAGS = (("x_projected", "projected"), ("x_kind", "forecast"), ("x_history", "projection"))', s)
        self.assertIn('out["projections"] = pn', s)
        self.assertIn('res[-1]["projected"] = True', s)

    def test_the_mask_reads_each_column(self):
        """A row is a projection where x_projected is projected, x_kind is forecast or x_history is PROJECTION."""
        d = pd.DataFrame({"x_kind": ["history", "forecast"], "x_history": ["HISTORIC", "PROJECTION"]})
        self.assertEqual(list(tools.projected_mask(d)), [False, True])
        self.assertIsNone(tools.projected_mask(pd.DataFrame({"value": [1.0]})))
        self.assertEqual(list(tools.projected_mask(pd.DataFrame({"x_kind": ["state", "region"]}))), [False, False])

    def test_latest_says_it_is_a_projection(self):
        """The newest row of a series whose last years are projections is marked as one, and the result counts them."""
        out = run_query(made_up_eia411(), aggregation="latest", entity="eia411:tre", variable="summer_peak_load")
        self.assertEqual(out["result"][0]["value"], 150.0)
        self.assertIs(out["result"][0]["projected"], True)
        p = out["projections"]
        self.assertEqual((p["column"], p["published"], p["rows"], p["of"]), ("x_projected", "projected", 3, 6))
        self.assertEqual((p["first"][:10], p["last"][:10]), ("2017-06-01", "2019-06-01"))
        self.assertIn("not observed values", p["note"])

    def test_the_observed_rows_alone_carry_no_mark(self):
        """Asked for the actual rows alone, the newest is 2016 and nothing is marked."""
        out = run_query(made_up_eia411(), aggregation="latest", entity="eia411:tre", where={"x_projected": "actual"})
        self.assertEqual((out["result"][0]["value"], out["result"][0]["at"][:10]), (120.0, "2016-06-01"))
        self.assertNotIn("projected", out["result"][0])
        self.assertNotIn("projections", out)

    def test_the_highest_row_is_marked(self):
        """max over the series lands on a projected year and says so."""
        out = run_query(made_up_eia411(), aggregation="max", entity="eia411:tre")
        self.assertEqual(out["result"][0]["value"], 150.0)
        self.assertIs(out["result"][0]["projected"], True)

    def test_a_year_of_projections_is_marked(self):
        """Grouped by year, each projected year is marked and each actual year is not."""
        out = run_query(made_up_eia411(), aggregation="mean", entity="eia411:tre", group_by="year")
        marked = {r["year"]: r.get("projected", False) for r in out["result"]}
        self.assertEqual(marked, {"2014": False, "2015": False, "2016": False, "2017": True, "2018": True, "2019": True})

    def test_a_table_without_projections_is_as_it_was(self):
        """A table with no projection column gets no new field."""
        d = made_up_eia411().drop(columns=["x_projected"])
        out = run_query(d, aggregation="mean", entity="eia411:tre", group_by="year")
        self.assertNotIn("projections", out)
        self.assertFalse(any("projected" in r or "projected_rows" in r for r in out["result"]))


class TheGeneralChatChart(unittest.TestCase):
    def test_a_projected_group_is_named_not_drawn(self):
        """The chart draws the three actual years and names the three projected ones as not drawn."""
        out = run_query(made_up_eia411(), aggregation="mean", entity="eia411:tre", group_by="year")
        out["table"] = "made_up_eia411"
        s = GS.series_of_result(1, {"aggregation": "mean", "group_by": "year", "entity": "eia411:tre"}, out)
        self.assertEqual((s["check"]["points"], s["check"]["not_drawn"]), (3, 3))
        self.assertTrue(s["check"]["same"])
        drawn = GS.chart_points(s["rows"], "year")
        self.assertEqual([u["key"] for u in drawn["undrawn"]], ["2017", "2018", "2019"])
        self.assertEqual({u["why"] for u in drawn["undrawn"]}, {"a projection by the publisher, not an observation"})

    def test_the_source_keeps_the_mark(self):
        """general_series.py carries the mark from the query result to the chart's row."""
        s = src("warehouse", "chat", "general_series.py")
        self.assertIn('elif r.get("projected") is True:', s)
        self.assertIn('row["projected"] = True', s)


class TheScanner(unittest.TestCase):
    def test_projected_rows_are_left_out(self):
        """The scanner's chunk loses its projected rows, and the count of those left out is kept."""
        ch = pd.DataFrame({"entity": ["a"] * 4, "value": ["1", "2", "3", "4"], "x_projected": ["actual", "actual", "projected", "projected"]})
        stats = {}
        out = scanner.drop_projected(ch, [("x_projected", "projected")], stats)
        self.assertEqual(list(out["value"]), ["1", "2"])
        self.assertEqual(stats["projected_rows"], 2)
        same = scanner.drop_projected(ch.iloc[:2], [("x_projected", "projected")], stats)
        self.assertEqual(len(same), 2)
        self.assertEqual(stats["projected_rows"], 2)

    def test_read_series_asks_for_the_flags(self):
        """read_series reads each projection column a table has and drops the rows it marks before anything is counted."""
        s = src("warehouse", "analysis", "findings", "findings_scanner.py")
        self.assertIn('PROJECTION_FLAGS = (("x_projected", "projected"), ("x_kind", "forecast"), ("x_history", "projection"))', s)
        self.assertIn("ch = drop_projected(ch, flags, stats)", s)
        self.assertLess(s.index("ch = drop_projected(ch, flags, stats)"), s.index('ch["value"] = pd.to_numeric(ch["value"], errors="coerce")'))


class NoEmDash(unittest.TestCase):
    def test_the_changed_files(self):
        """No file changed here holds an em dash."""
        for p in (("warehouse", "chat", "tools.py"), ("warehouse", "chat", "general_series.py"),
                  ("warehouse", "analysis", "findings", "findings_scanner.py"), ("tests", "test_session12410_projections.py")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
