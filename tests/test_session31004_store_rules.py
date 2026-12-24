"""Chain 975 (session 31002): the rules a store's cell and an entry-year series keep. No network, no model."""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import fill as FL  # noqa: E402
import fit as FT  # noqa: E402
import read_page as RP  # noqa: E402
import series as SR  # noqa: E402

LONG = chr(0x2014)


class Passages(unittest.TestCase):
    def test_a_long_dash_is_kept_as_a_hyphen_and_the_passage_still_stands(self):
        page = f"Cove Point LNG {LONG} the import, export and liquefaction facility in Lusby"
        kept = FL.hyphens(page)
        self.assertNotIn(LONG, kept)
        self.assertEqual(len(kept), len(page))
        self.assertTrue(RP.stands(kept, page))

    def test_three_dots_join_parts_in_order_only(self):
        text = "The first part. Something else. The second part."
        self.assertTrue(RP.stands("The first part ... the second part", text))
        self.assertFalse(RP.stands("The second part ... the first part", text))
        self.assertFalse(RP.stands("The third part", text))
        self.assertFalse(RP.stands("...", text))


class SettledYears(unittest.TestCase):
    HEAD = "# T\n# Retrieved: 2026-12-21T22:06:52Z\n"

    def entry(self):
        return {"id": "erw:queue_outcomes_annual|queue:us:all|cohort_withdrawn_mw_pct", "source": "ERW", "table": "queue_outcomes_annual",
                "entity": "queue:us:all", "variable": "cohort_withdrawn_mw_pct", "unit": "pct", "title": "share withdrawn", "freq": "P1Y", "span": "2003-01-01 to 2018-01-01"}

    def test_the_unsettled_entry_years_are_not_drawn(self):
        rows = "".join(f"queue:us:all,cohort_withdrawn_mw_pct,{y}-01-01T00:00:00Z,{100 - (y - 2010) * 5},pct,P1Y\n" for y in range(2010, 2026))
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {"THESIS_TABLE_OVER": ""}):
            with open(os.path.join(d, "queue_outcomes_annual.csv"), "w", encoding="utf-8") as f:
                f.write(self.HEAD + "entity,variable,ts_utc,value,unit,freq\n" + rows)
            said = []
            got = SR.pull(self.entry(), {}, table_dir=d, log=said.append)
        self.assertEqual(got["points"][-1][0][:4], "2018")
        self.assertTrue(any("not settled" in x for x in said))

    def test_such_a_series_is_current_to_its_settled_year_and_stale_before_it(self):
        today = dt.date(2026, 12, 21)
        self.assertEqual(FT.currency(self.entry(), today)[0], "current")
        self.assertEqual(FT.currency(dict(self.entry(), span="2003-01-01 to 2016-01-01"), today)[0], "stale")

    def test_the_settled_year_is_the_method_notes(self):
        with open(os.path.join(ROOT, "docs", "methods", "queue_outcomes.md"), encoding="utf-8") as f:
            self.assertIn(f"up to about {SR.SETTLED_TO['queue_outcomes_annual']}", f.read())


class AFigureWorkedOutOnThePage(unittest.TestCase):
    def test_a_sum_is_done_again_and_only_from_the_page_s_numbers(self):
        said = "Total revenue from contracts with customers 5,872 3,996 ... 158.2 thousand MMBtu ... 25,923 ... 20,639"
        errors = []
        self.assertEqual(FL.worked([{"figure": "5", "how": "158.2 * 10000 / (33 * 8760)"}], said + " 33", "e1", []), {"5"})  # the hours of a year
        self.assertEqual(FL.worked([{"figure": "37", "how": "5872 / 158.2"}, {"figure": "33", "how": "(25,923 - 20,639) / 158.2"}], said, "e1", errors), {"37", "33"})
        self.assertEqual(errors, [])
        for bad in ({"figure": "38", "how": "5872 / 158.2"}, {"figure": "37", "how": "5800 / 158.2"}, {"figure": "37", "how": "__import__('os')"}, {"figure": "x", "how": "5872 / 158.2"}, {"figure": "1", "how": "5872 / (158.2 - 158.2)"}):
            errors = []
            self.assertEqual(FL.worked([bad], said, "e1", errors), set())
            self.assertEqual(len(errors), 1, bad)


if __name__ == "__main__":
    unittest.main()
