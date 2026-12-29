"""Session 30035 (chain 970, rows C990-28, 34, 35, 42 and 46): what five pages say first, and what they no longer promise."""

import csv
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheFlexAlerts(unittest.TestCase):
    def test_the_finding_stands_before_the_one_models_figure(self):
        s = src("site", "app", "grid", "caiso", "alerts", "page.tsx")
        self.assertLess(s.index('data-alerts-finding="1"'), s.index("In that best model, over"))
        # said only while the table bears it out: estimates on both sides of zero, and the best model's interval with zero in it
        self.assertIn('best.id === "chosen" && low.value < 0 && high.value > 0 && best.lo!.value < 0 && best.hi!.value > 0', s)

    def test_the_table_bears_it_out(self):
        p = os.path.join(ROOT, "warehouse", "output", "flex_alert_model.csv")
        if not os.path.exists(p):
            self.skipTest("the table is not on this machine")
        with open(p, encoding="utf-8") as f:
            v = {r["variable"]: float(r["value"]) for r in csv.DictReader(ln for ln in f if not ln.startswith("#"))}
        ids = re.findall(r"^variant_(.*)_oos_rmse_mw$", "\n".join(v), re.M)
        self.assertEqual(len(ids), 5)
        self.assertEqual(min(ids, key=lambda i: v[f"variant_{i}_oos_rmse_mw"]), "chosen")


class ThePrivacyPage(unittest.TestCase):
    def test_the_reviewer_links_are_in_the_past_and_the_page_has_a_date(self):
        s = src("site", "app", "privacy", "page.tsx")
        self.assertNotIn("lasts until", s)
        self.assertRegex(s, r'data-privacy-changed="2026-\d\d-\d\d"')


class TheTour(unittest.TestCase):
    def test_the_introduction_names_the_stops_there_are(self):
        s = src("site", "app", "tour", "page.tsx")
        self.assertNotIn("energy equities\"", s)
        # chain 1010, TEA-23: the titles are those of the stops shown after the ruled seven (a stop whose page is shut is not named)
        self.assertIn("listWords(later.map((s) => small(s.title)))", s)


class ThePolicyMonitor(unittest.TestCase):
    def test_each_national_block_says_so_when_a_state_is_chosen(self):
        s = src("site", "app", "policy", "MonitorCharts.tsx")
        self.assertEqual(s.count("<EveryState chosen={states} />"), 3)
        self.assertIn("states={f.states}", src("site", "app", "policy", "MonitorView.tsx"))


class TheHubPage(unittest.TestCase):
    def test_the_heading_is_the_plain_name_and_the_chart_says_when_it_is_filled(self):
        s = src("site", "app", "prices", "[entity]", "page.tsx")
        self.assertIn("data-hub-name={entity}>{name}</h1>", s)
        self.assertIn("filled once a day, to the end of the last full day", s)

    def test_only_the_grids_own_reports_are_named(self):
        self.assertIn('grid={entity.split(":")[0]}', src("site", "app", "prices", "[entity]", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
