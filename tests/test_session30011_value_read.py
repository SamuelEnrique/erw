"""Sessions 30011 to 30013 (chain 970): rows BW11, BW13 and BW17 of the value read of 10 December 2026, held as mended."""
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, "site", "app", *p), encoding="utf-8") as f:
        return f.read()


class Bw11(unittest.TestCase):
    def test_the_battery_tab_says_where_to_look_for_a_place(self):
        s = src("cost-of-power", "battery", "BatteryForm.tsx")
        for page in ("/curtailment/where-when", "/congestion", "/storage/places"):
            self.assertIn(f'<Link href="{page}">', s)

    def test_both_place_pages_link_the_battery_tab(self):
        for p in (("storage", "places"), ("curtailment", "where-when")):
            self.assertIn('href="/cost-of-power/battery"', src(*p, "page.tsx"))


class Bw13(unittest.TestCase):
    def test_the_coverage_card_names_its_debt(self):
        self.assertIn("scenario A&apos;s debt, {plain(a.share)} percent of the cost at {plain(a.rate)} percent over {plain(debtYears(a))} years", src("cost-of-power", "battery", "Scenarios.tsx"))


class Bw17(unittest.TestCase):
    def test_asks_note_says_what_an_answer_can_reach(self):
        self.assertIn("the daily, monthly and yearly tables go further back", src("ask", "page.tsx"))


class Bw18(unittest.TestCase):
    def test_ercots_report_is_said_to_be_the_newest_held(self):
        self.assertIn("own report of {day(t.day)}, the newest the ERW holds,", src("cost-of-power", "LoadAnswers.tsx"))
        self.assertIn("report of {dayWords(s.last.day)}, the newest the ERW holds", src("datacenters", "LargeLoad.tsx"))


class Bw12(unittest.TestCase):
    def test_the_data_page_begins_with_how_to_cite_and_the_csv_has_the_line(self):
        page = src("data", "page.tsx")
        self.assertLess(page.index('data-cite-today="1"'), page.index("<WarehouseCounts"))
        self.assertIn("`# Cite: ${head}", src("api", "download", "route.ts"))


class Bw26(unittest.TestCase):
    def test_b_less_a_is_the_difference_of_the_printed_tons(self):
        s = src("cost-of-power", "battery", "Scenarios.tsx")
        for x in ("co2a", "co2ma"):
            self.assertIn(f"tons(Math.round(at.t) - Math.round({x}.t), true)", s)


if __name__ == "__main__":
    unittest.main()
