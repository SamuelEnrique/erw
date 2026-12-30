"""Session 30070 (chain 970): the replication of the event pages' whole country follows the page's own rule of session 30047, so a region that
holds under nine tenths of the window's hours has its hours and no total. Read on the files the site draws; no node, no warehouse table."""
import importlib.util
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load():
    p = os.path.join(ROOT, "replication", "events", "replicate_regions.py")
    spec = importlib.util.spec_from_file_location("replicate_regions_30070", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheRule(unittest.TestCase):
    def test_one_share_in_the_script_and_on_the_page(self):
        with open(os.path.join(ROOT, "site", "lib", "countryfiles.ts"), encoding="utf-8") as f:
            self.assertIn(f"export const HOURS_ENOUGH = {load().HOURS_ENOUGH};", f.read())

    def test_the_northwest_of_the_covid_window_has_no_total(self):
        with open(os.path.join(ROOT, "site", "data", "regions", "events", "covid_2020.json"), encoding="utf-8") as f:
            file = json.load(f)
        got = load().expected(file)
        n = file["hours"]["n"]
        self.assertGreater(got["wc|NW|hours"], 0)
        self.assertLess(got["wc|NW|hours"], 0.9 * n)
        for k in ("demand_gwh", "demand_pct", "peak_mw", "peak_base_mw"):
            self.assertNotIn(f"wc|NW|{k}", got)
            self.assertIn(f"wc|CAL|{k}", got)
        told = [k for k in got if k.endswith("|demand_pct")]
        self.assertEqual(got["reached|covid_2020|of"], len(told))


if __name__ == "__main__":
    unittest.main()
