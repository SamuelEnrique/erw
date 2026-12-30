"""Session 30104 (chain 970, rows C1003-71 to 73): the line under each public film says what the film's figures leave unsaid,
and every figure in it is counted again here from the page's own files and rules."""

import datetime as dt
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIRST, LAST = dt.datetime(2025, 11, 1), dt.datetime(2026, 11, 1)   # the films' twelve months, November 2025 to October 2026


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def notes():
    lib = src("site", "lib", "demos.ts")
    return dict(re.findall(r'\{ id: "([a-z]+)".*?\n?\s*note: "([^"]+)"', lib, re.S))


def hours(year, market):
    """The North zone's hourly prices of one year, None where not held."""
    d = json.loads(src("site", "data", "datacenter", f"ercot_{year}.json"))
    s = d["regions"]["LZ_NORTH"][market]
    out = [None] * d["hours"]
    for i, v in enumerate(s["v"]):
        out[s["s"] + i] = v
    return out


class TheDatacenterFilm(unittest.TestCase):
    """The load turns off by a rule on day-ahead prices, not knowing the year: 100 hours a calendar year."""

    @classmethod
    def setUpClass(cls):
        at = lambda y, i: dt.datetime(y, 1, 1) + dt.timedelta(hours=i)
        rt = {y: hours(y, "rt") for y in (2025, 2026)}
        da = {y: hours(y, "da") for y in (2024, 2025, 2026)}   # 2024 for the thirty days before January 2025
        cls.held = {(y, i): v for y in rt for i, v in enumerate(rt[y]) if v is not None and FIRST <= at(y, i) < LAST}
        dearest = lambda hs, k: set(sorted(hs, key=lambda h: (-hs[h], h))[:k])
        cls.top = dearest(cls.held, 100)
        # "if perfectly foreseen": the 100 dearest hours of each calendar year, of the prices the film had (to October)
        cls.foreseen = set()
        for y in rt:
            cls.foreseen |= dearest({(y, i): v for i, v in enumerate(rt[y]) if v is not None and at(y, i) < LAST}, 100)
        cls.foreseen &= set(cls.held)
        # the rule: an hour whose day-ahead price is at or above the k-th dearest of the 30 days before its day
        line = [(y, i) for y in da for i in range(len(da[y]))]
        pos = {h: n for n, h in enumerate(line)}
        price = [da[y][i] for y, i in line]
        cls.off = set()
        for y in rt:
            left = 100
            for d in range(0, len(da[y]) - 23, 24):
                g = pos[(y, d)]
                prior = sorted((v for v in price[max(0, g - 720):g] if v is not None), reverse=True)
                if g < 720 or len(prior) < 0.95 * 720 or left <= 0:
                    continue
                bar = prior[min(len(prior), max(1, round(100 / 8760 * len(prior)))) - 1]
                over = sorted((i for i in range(d, d + 24) if da[y][i] is not None and da[y][i] >= bar and rt[y][i] is not None), key=lambda i: (-da[y][i], i))
                cls.off |= {(y, i) for i in over[:left]}
                left -= min(left, len(over))
        cls.off &= set(cls.held)

    def per(self, off):
        kept = [v for h, v in self.held.items() if h not in off]
        return sum(kept) / len(kept)

    def test_the_recount_is_the_film(self):
        self.assertEqual(len(self.held), 8760)
        self.assertEqual(f"{self.per(self.off):.2f}", "31.80")
        self.assertEqual(f"{self.per(set()) - self.per(self.off):.2f}", "2.27")
        self.assertEqual(f"{self.per(set()) - self.per(self.foreseen):.2f}", "4.37")
        self.assertEqual(len(self.off), 100)

    def test_the_line_holds_the_recount(self):
        self.assertEqual(notes()["datacenter"], "The load follows a rule using day-ahead prices; it caught "
                         f"{len(self.off & self.top)} of the {len(self.top)} dearest hours. Avoiding all {len(self.top)} would give USD {self.per(self.top):.2f}. "
                         f"The foreseen figure turns off {len(self.foreseen)} hours.")


class TheNetworkFilm(unittest.TestCase):
    def test_the_line_holds_both_of_eias_totals(self):
        # EIA-930's balance file, CISO, 26 November 2026: the hours that end at 18 and 19 in California
        demand, out = {17: 24307, 18: 23630}, {17: -6931, 18: -7434}
        line = notes()["network"]
        self.assertIn(f"{-out[17]:,} MW at 17:00 and {-out[18]:,} MW at 18:00 ({100 * -out[18] / demand[18]:.2f} percent of demand)", line)
        self.assertIn("The California operator's own report to EIA is higher", line)
        review = src("docs", "reviews", "demos-2026-11-29.md")
        self.assertIn("demand 24,307 and 23,630 MW, total interchange -6,931 and -7,434 MW", review)
        for filmed in ("6,337 MW", "6,740 MW", "28.52 percent"):   # what the film shows, the smaller figures
            self.assertIn(filmed, review)


class TheBatteryFilm(unittest.TestCase):
    CASES = (("4 hours", 80.40, 1110, 22, 58.4, 2.58), ("2 hours", 57.90, 610, 11.2, 24.6, 3.76), ("2 hours, day-ahead", 50.45, 610, 11.2, 28.4, 3.16))

    @staticmethod
    def equity(rev, capex, fom, share=0.20, rate=0.08, years=20, deg=0.026, hurdle=0.12, tax=0.21):
        """Equity's value today per kW after federal income tax, and the first year's debt coverage."""
        due = capex * share * rate / (1 - (1 + rate) ** -years)
        owed, value = capex * share, -capex * (1 - share)
        for t in range(1, years + 1):
            interest = owed * rate
            owed -= due - interest
            earned = rev * (1 - deg) ** (t - 1) - fom
            written_off = capex * (0.2, 0.32, 0.192, 0.1152, 0.1152, 0.0576)[t - 1] if t <= 6 else 0
            value += (earned - due - tax * (earned - interest - written_off)) / (1 + hurdle) ** t
        return value, (rev - fom) / due

    def test_all_three_lose_money_over_twenty_years(self):
        review = src("docs", "reviews", "demos-2026-11-29.md")
        for name, rev, capex, fom, lost, covered in self.CASES:
            value, cover = self.equity(rev, capex, fom)
            self.assertEqual(round(-value * 100_000 / 1e6, 1), lost, name)
            self.assertEqual(round(cover, 2), covered, name)      # the coverage the film shows
            self.assertIn(f"USD {rev:.2f} per kW", review, name)  # the revenue the film shows

    def test_the_costs_are_the_pages_own(self):
        costs = src("site", "lib", "batterystack.ts")
        for capex, fom in ((610, "11.2"), (1110, "22")):
            self.assertIn(f"{{ capex: {capex}, fom: {fom},", costs)
        self.assertIn("export const DEBT = { share: 0.2, rate: 0.08, life: 20 };", costs)

    def test_the_line_says_it(self):
        line = notes()["battery"]
        for words in ("A model, not a real battery", "the first two results know every price ahead", "Debt is 20 percent of cost", "all three lose money"):
            self.assertIn(words, line)


class WhereTheLineStands(unittest.TestCase):
    def test_every_film_has_its_line_under_it_on_both_pages(self):
        self.assertEqual(sorted(notes()), ["battery", "datacenter", "network"])
        video = src("site", "app", "demos", "DemoVideo.tsx")
        self.assertLess(video.index("<Film "), video.index("data-demo-note={demo.id}>{demo.note}<"))
        for page in (("page.tsx",), ("[id]", "page.tsx")):
            self.assertIn("<DemoVideo demo={d} />", src("site", "app", "demos", *page))


if __name__ == "__main__":
    unittest.main()
