"""Session 11412 (changed since audit, battery finding 1): the steps file's builder takes a month the page does not.

The page ends its last twelve months, and so its 36-month window, with the newest month that is whole: every day of it
solved or left out (site/lib/batterystack.ts, lastTwelve and last36; sessions 195 and 1892). The builders of the public
dispatch file and of the steps file take the newest month held from 90 percent of its days, whole or not
(warehouse/derived/battery_dispatch_export.py, held, last_twelve and last_36, used by battery_scenario_steps.py), and the
docstring of held calls that "the page's rule".

So on the last days of a month the steps file moves a month ahead of the page. The file the daily run built at
2026-11-28T04:54:10Z holds CAISO's day-ahead cases for 2023-12 to 2026-11 (November 27 of 30 days solved), while the
page's window is 2023-11 to 2026-10. stepState (site/lib/battery/finance.ts) finds 2023-11 missing and returns
"months": for CAISO day-ahead at 2, 4 and 8 hours the round-trip and cycle steps are not offered, and the foot of the
scenarios reads "The other steps are held for months to November 2026; the table now reaches October 2026", the wrong
way round (docs/reviews/changed-since-audit-2026-11-28/battery/steps_months.out).

Not fixed here: the fix is in the builder (apply the page's whole-month rule in last_twelve and last_36), then the data
machine writes the steps file again. No default figure moves; the two controls come back for CAISO day-ahead. The first
test fails until the builder is fixed; the second fails while the committed file is a month ahead of the page (it passes
again by itself once the running month is whole, and fails again on the next month's last days).
"""
import calendar
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def prev(m, k):
    y, mo = int(m[:4]), int(m[5:7]) - 1 - k
    return "%04d-%02d" % (y + mo // 12, mo % 12 + 1)


def month(m, days_held, left_out=0):
    dim = calendar.monthrange(int(m[:4]), int(m[5:7]))[1]
    return {"revenue_total_usd_per_mw": 1000.0, "days_held": float(days_held), "days_in_month": float(dim),
            "days_left_out": float(left_out)}


class TheBuilderTakesTheRunningMonth(unittest.TestCase):
    def test_last_twelve_ends_with_the_newest_whole_month(self):
        try:
            sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
            import battery_dispatch_export as ex
        except Exception as e:  # pandas or the connectors not importable here
            self.skipTest("battery_dispatch_export not importable: %r" % (e,))
        months = {}
        m = "2023-11"
        while m <= "2026-10":
            months[m] = month(m, calendar.monthrange(int(m[:4]), int(m[5:7]))[1])
            y, mo = int(m[:4]), int(m[5:7])
            m = "%04d-%02d" % (y + mo // 12, mo % 12 + 1)
        months["2026-11"] = month("2026-11", 27)          # 90 percent of its days, the month still running
        l12 = ex.last_twelve(months)
        self.assertEqual(l12[-1], "2026-10", "the page's lastTwelve ends with the newest whole month, not 2026-11")
        self.assertEqual(ex.last_36(months)[:2], ("2023-11", "2026-10"))


class TheCommittedStepsFileMatchesThePagesWindow(unittest.TestCase):
    def test_every_case_holds_the_months_the_page_needs(self):
        with open(os.path.join(ROOT, "site", "data", "battery_scenario_steps.json"), encoding="utf-8") as f:
            s = json.load(f)
        built = s["built"][:10]
        bad = []
        for case, c in sorted(s["cases"].items()):
            last = c["last"]
            dim = calendar.monthrange(int(last[:4]), int(last[5:7]))[1]
            whole = c["days"][-1] >= dim or "%s-%02d" % (last, dim) < built
            to = last if whole else prev(last, 1)
            need = [prev(to, k) for k in range(35, -1, -1)]
            missing = [m for m in need if m not in c["months"]]
            if missing:
                bad.append("%s: file %s..%s, the page needs %s..%s, missing %s" % (case, c["first"], last, need[0], to, missing))
        self.assertEqual(bad, [], "steps the page will not offer: " + "; ".join(bad))


if __name__ == "__main__":
    unittest.main()
