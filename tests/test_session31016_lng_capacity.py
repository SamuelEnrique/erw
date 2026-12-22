"""Session 31016: us_lng_capacity_annual. No network, no table on disk: made-up rows in the form of the input table."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import lng_capacity as lc  # noqa: E402

VINTAGE = "2026-10-01T20:44:22Z"


def train(eid, status, date="", base="0.5", x_status="Commercial operation", **more):
    r = dict(entity_id=eid, status=status, status_date=date, x_sheet="existing_under_construction", x_status=x_status, x_trains="",
             x_baseload_bcfd=base, x_peak_bcfd="0.7", x_marks="", vintage=VINTAGE)
    r.update(more)
    return r


def approved(eid, each="0.5", trains="2", total="1.0", **more):
    return train(eid, "planned", base=each, x_status="Proposed", x_sheet="approved", x_trains=trains, x_peak_bcfd=total, **more)


ROWS = [train("a:1", "operating", "2021-02-01"), train("a:2", "operating", "2023-12-01", "0.25"),
        train("b:1", "", "2025-03-01", "1.0", "Commissioning"), train("c:1", "", "2026-04-01", "0.6", "Commissioning"),
        train("d:1", "under_construction", "", "2.0", "Under construction", x_in_service="2027"), approved("e"),
        approved("e2", "", "", "", )]
ROWS[-1]["x_marks"] = "baseload_bcfd:Note A; peak_bcfd:Note A"


def table(rows=None, **change):
    d = pd.DataFrame(rows or ROWS).fillna("")
    for k, v in change.items():
        d.loc[0, k] = v
    return d


def values(d):
    return {(v, t[:10]): x for v, t, x, _ in lc.capacity_rows(*lc.prepare(d))}


class TheYears(unittest.TestCase):
    def test_a_train_counts_from_its_first_cargo(self):
        v = values(table())
        self.assertEqual([v["baseload_in_operation", f"{y}-01-01"] for y in range(2021, 2026)], [0.5, 0.5, 0.75, 0.75, 0.75])
        self.assertEqual([v["baseload_shipping", f"{y}-01-01"] for y in range(2021, 2026)], [0.5, 0.5, 0.75, 0.75, 1.75])
        self.assertEqual([v["baseload_shipping_added", f"{y}-01-01"] for y in range(2021, 2026)], [0.5, 0, 0.25, 0, 1.0])

    def test_the_file_s_own_year_has_no_yearly_row(self):
        self.assertFalse([k for k in values(table()) if k[1] == "2026-01-01"])

    def test_a_planned_train_is_only_in_the_present_day(self):
        v = values(table())
        day = "2026-10-01"
        self.assertEqual((v["baseload_operating_at_file_date", day], v["baseload_commissioning_at_file_date", day],
                          v["baseload_under_construction_at_file_date", day], v["approved_not_begun_at_file_date", day]), (0.75, 1.6, 2.0, 1.0))
        self.assertLess(max(x for (k, _), x in v.items() if k.startswith("baseload_shipping")), 2.0)


class TheStops(unittest.TestCase):
    def stops(self, d):
        with self.assertRaises(RuntimeError):
            lc.prepare(d)

    def test_a_changed_input_stops_the_build(self):
        self.stops(table(status="retired"))
        self.stops(table(status=""))                      # no status, and not EIA's Commissioning
        self.stops(table(status_date=""))
        self.stops(table(status_date="2026-12-01"))       # after the file's own day: a plan
        self.stops(table(status_date="2H2026"))
        self.stops(table(x_baseload_bcfd=""))
        self.stops(table(x_baseload_bcfd="0"))
        self.stops(table(vintage="2026-07-01T00:00:00Z"))
        self.stops(table([ROWS[0], ROWS[0]]))
        self.stops(table([ROWS[0], train("d", "under_construction", "2027-01-01")]))

    def test_the_trains_must_give_the_project(self):
        self.stops(table([ROWS[0], approved("e", total="1.4")]))
        self.stops(table([ROWS[0], approved("e", trains="")]))
        lc.prepare(table([ROWS[0], approved("e", total="1.01")]))

    def test_the_figure_eia_states(self):
        lc.check([("baseload_in_operation", "2023-01-01T00:00:00Z", 11.42, "P1Y")])
        for rows in ([("baseload_in_operation", "2023-01-01T00:00:00Z", 12.0, "P1Y")], [("baseload_shipping", "2023-01-01T00:00:00Z", 11.4, "P1Y")]):
            with self.assertRaises(RuntimeError):
                lc.check(rows)


class TheFiles(unittest.TestCase):
    def test_shape_and_words(self):
        s = lc.frame(lc.capacity_rows(*lc.prepare(table())), "2026-10-23T18:59:44Z")
        self.assertFalse(s.duplicated(["entity", "variable", "ts_utc"]).any())
        self.assertEqual(set(s["unit"]), {"bcf/d"})
        for f in ("warehouse/derived/lng_capacity.py", lc.METHOD, "tests/test_session31016_lng_capacity.py"):
            with open(os.path.join(ROOT, *f.split("/")), encoding="utf-8") as h:
                text = h.read()
            self.assertFalse(chr(0x2014) in text or chr(0x2013) in text, f)
            if f == lc.METHOD:
                self.assertNotIn("warehouse/", text)
                self.assertNotIn(".py", text)


if __name__ == "__main__":
    unittest.main()
