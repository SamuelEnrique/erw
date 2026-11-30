"""Chain 795 (29 November 2026), entry 122 of the rulings: the Uri page gives the intervals in which the hub average stood
at its cap beside EIA's "approximately 77 hours", and names the cap with EIA's document (docs/reviews/rulings-decided-2026-11-29.md).

HB_HUBAVG stood at or above USD 8,900 per MWh in 345 fifteen-minute intervals (86.25 hours) of 15 to 19 February 2021
(UTC days 15, 80, 94, 96 and 60), from ercot_all_hub_prices_history, which the site's database does not hold, so the
count stands in lib/eventstudy.ts URI_NEAR_CAP and this test counts it again in the table where it is on the machine
(warehouse/output, or the folder ERW_TABLES_DIR names).
"""

import collections
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TABLES = os.environ.get("ERW_TABLES_DIR") or os.path.join(ROOT, "warehouse", "output")
CSV = os.path.join(TABLES, "ercot_all_hub_prices_history.csv")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def constant():
    s = src("site", "lib", "eventstudy.ts")
    m = re.search(r"export const URI_NEAR_CAP = \{ threshold: (\d+), intervals: (\d+), hours: ([\d.]+), byDay: \{ (.*?) \}", s)
    by = {d: int(n) for d, n in re.findall(r'"(\d{4}-\d{2}-\d{2})": (\d+)', m.group(4))}
    return int(m.group(1)), int(m.group(2)), float(m.group(3)), by


class TheSentence(unittest.TestCase):
    def test_the_constant_adds_up(self):
        thr, n, hours, by = constant()
        self.assertEqual((thr, n, hours, sum(by.values())), (8900, 345, 86.25, 345))
        self.assertEqual(n / 4, hours)

    def test_the_cap_has_its_document(self):
        s = src("site", "lib", "eventstudy.ts")
        self.assertIn('cap: 9000, eiaHours: 77, eiaUrl: "https://www.eia.gov/todayinenergy/detail.php?id=47876"', s)
        p = src("site", "app", "events", "uri-2021", "page.tsx")
        self.assertIn("data-uri-near-cap={URI_NEAR_CAP.intervals}", p)
        self.assertIn("<a href={URI_NEAR_CAP.eiaUrl}>EIA, Today in Energy, 7 May 2021</a>", p)
        self.assertNotIn("whose document the warehouse does not hold", p)

    def test_the_note_says_it(self):
        n = src("docs", "methods", "events.md")
        self.assertIn("Uri's price at its cap (entry 122, decided by chain 795 on 29 November 2026)", n)
        self.assertIn("https://www.eia.gov/todayinenergy/detail.php?id=47876", n)


@unittest.skipUnless(os.path.exists(CSV), "ercot_all_hub_prices_history is not on this machine")
class OnTheTable(unittest.TestCase):
    def test_the_count_is_the_tables(self):
        thr, n, _, by = constant()
        days = collections.Counter()
        with open(CSV, encoding="utf-8") as f:
            for line in f:
                if not line.startswith("ercot:HB_HUBAVG,spp_rtm,2021-02-"):
                    continue
                p = line.split(",")
                if float(p[3]) >= thr:
                    days[p[2][:10]] += 1
        self.assertEqual((sum(days.values()), dict(days)), (n, by))


if __name__ == "__main__":
    unittest.main()
