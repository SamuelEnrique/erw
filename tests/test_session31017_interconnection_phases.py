"""Session 31017: interconnection_phases_annual. No network, no table or workbook on disk: made-up durations and sheets."""

import os
import sys
import unittest
from unittest import mock

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import interconnection_phases as ph  # noqa: E402

PHASE = "request_to_agreement"


def durations(years=range(2018, 2026), sizes=(("ERCOT", 35, 20.0), ("CAISO", 10, 50.0), ("SPP", 30, 60.0), ("PJM", 5, 45.0), ("West", 4, 30.0))):
    rows = [(y, r, base + i % 5) for y in years for r, n, base in sizes for i in range(n)]
    return pd.DataFrame(rows, columns=["year", "region", "months"])


def parts():
    lst = durations()
    early = durations([2016, 2017], (("ERCOT", 12, 15.0), ("MISO", 20, 25.0)))
    req = pd.concat([early, lst[lst["region"] != "SPP"]], ignore_index=True)
    pub = pd.concat([pd.DataFrame({"n": [29.0, 40.0], "p25": 10.0, "median": 20.0, "p75": 30.0}, index=[2016, 2017]), ph.summary(lst)])
    return pub, lst, req


def checked(pub, lst, req):
    said = dict(ph.PHASES)
    said[PHASE] = said[PHASE][:5] + (round(ph.summary(durations()).loc[2025, "median"]),)
    with mock.patch.object(ph, "PHASES", said):
        ph.check(PHASE, pub, lst, req)


class TheSheets(unittest.TestCase):
    def test_the_yearly_table(self):
        t = pd.DataFrame([["RETURN", None, None, None, None, None], [None] * 6, ["Year of IA", "n", "mean", "p25", "Median", "p75"],
                          [2024, 322, 38.8, 19.4, 35.2, 52.3], [2025, 498, 42.2, 20.2, 44.8, 60.0]])
        p = ph.published(t, "Year of IA")
        self.assertEqual((p.loc[2025, "median"], p.loc[2025, "n"], list(p.index)), (44.8, 498, [2024, 2025]))

    def test_the_list_is_the_second_table(self):
        t = pd.DataFrame([["Year of IA", "Region", "n", "Year of IA", "Region", "Duration (months)"], ["2004-2008", "ERCOT", 77, 2018, "CAISO", 36.0],
                          [None, None, None, 2018, "SPP", 3.5]], dtype=object)
        b = ph.listed(t, "Year of IA")
        self.assertEqual(b.values.tolist(), [[2018, "CAISO", 36.0], [2018, "SPP", 3.5]])
        with self.assertRaises(RuntimeError):
            ph.listed(t.iloc[:, :3], "Year of IA")
        t.iat[1, 4] = "Atlantis"
        with self.assertRaises(RuntimeError):
            ph.listed(t, "Year of IA")

    def test_request_rows_need_both_dates_in_order(self):
        d = pd.DataFrame([["ERCOT", "2020-01-01", "2022-01-01"], ["ERCOT", "", "2022-01-01"], ["ERCOT", "2020-01-01", ""], ["ERCOT", "2023-01-01", "2022-01-01"]],
                         columns=["region", "q_date", "ia_date"])
        r = ph.from_requests(d, "q_date", "ia_date")
        self.assertEqual(len(r), 1)
        self.assertEqual((r["year"][0], round(r["months"][0], 2)), (2022, 24.02))


class TheRows(unittest.TestCase):
    def setUp(self):
        self.own, self.erw = ph.phase_rows(PHASE, *parts())
        self.v = {(e, y, k[len(PHASE) + 1:]): x for e, _, y, k, x, _ in self.own + self.erw}

    def test_no_year_of_fewer_than_thirty(self):
        self.assertEqual(min(y for _, y, _ in self.v), 2017)
        self.assertNotIn("queue:caiso:all", {e for e, _, _ in self.v})
        self.assertEqual(self.v["queue:ercot:all", 2025, "projects"], 35)

    def test_only_two_operators_have_a_row(self):
        with_caiso = durations(sizes=(("ERCOT", 35, 20.0), ("CAISO", 31, 50.0), ("MISO", 60, 40.0)))
        _, erw = ph.phase_rows(PHASE, ph.summary(with_caiso), with_caiso, with_caiso)
        self.assertEqual({r[0] for r in erw}, {"queue:us:all", "queue:ercot:all", "queue:caiso:all"})
        for r in self.own + self.erw + erw:
            self.assertFalse([g for g in ("miso", "pjm", "nyiso", "spp", "iso-ne", "isone") if g in (r[0] + r[3]).lower().split("_")], r)

    def test_the_groups_sum_to_the_sample(self):
        for y in range(2018, 2026):
            self.assertEqual(sum(self.v["queue:us:all", y, f"projects_{g}"] for g in ph.GROUPS), self.v["queue:us:all", y, "projects"])
        self.assertEqual(self.v["queue:us:all", 2017, "dated_requests_other_grid_operators"], 20)
        self.assertNotIn(("queue:us:all", 2017, "projects_ercot"), self.v)

    def test_outside_ercot(self):
        self.assertGreater(self.v["queue:us:all", 2025, "median_months_outside_ercot"], self.v["queue:us:all", 2025, "median_months"])

    def test_the_table(self):
        s = ph.frame(self.own, self.erw, "2026-12-21T00:00:00Z")
        self.assertEqual(set(s["unit"]), {"month", "count"})
        self.assertEqual(set(s.loc[s["variable"] == PHASE + "_median_months", "source"]), {ph.lq.SOURCE, ph.SOURCE})
        with self.assertRaises(RuntimeError):
            ph.frame(self.own + self.own, [], "")


class TheStops(unittest.TestCase):
    def test_the_parts_agree(self):
        checked(*parts())

    def test_a_changed_file_stops_the_build(self):
        pub, lst, req = parts()
        moved = pub.copy()
        moved.loc[2020, "median"] += 0.2
        fewer = pub.copy()
        fewer.loc[2020, "n"] += 2
        spp = pd.concat([req, lst[lst["region"] == "SPP"].head(1)])
        ercot = req.drop(req.index[(req["region"] == "ERCOT") & (req["year"] == 2021)][0])
        for case in ((moved, lst, req), (fewer, lst, req), (pub, lst[lst["year"] < 2025], req), (pub, lst, spp), (pub, lst, ercot)):
            with self.assertRaises(RuntimeError):
                checked(*case)

    def test_the_report_s_own_figure(self):
        with self.assertRaises(RuntimeError):      # the made-up median is not the 45 months of the report
            ph.check(PHASE, *parts())


class TheFiles(unittest.TestCase):
    def test_words(self):
        for f in ("warehouse/derived/interconnection_phases.py", ph.METHOD, "tests/test_session31017_interconnection_phases.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                text = h.read()
            self.assertFalse(chr(0x2014) in text or chr(0x2013) in text, f)
            if f == ph.METHOD:
                self.assertNotIn("warehouse/", text)
                self.assertNotIn(".py", text)


if __name__ == "__main__":
    unittest.main()
