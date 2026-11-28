"""Session 11410 (the grid views' second audit, finding 4): /congestion's method note on how deep the tables go.

The note said SPP's constraints run "from 2025, deepening a year at a time toward 2014", and its decision 6 that SPP's
price files for archived years "are not read until a later session chooses to". The page files built from 26 November
2026 hold SPP's constraints and both SPP hubs from 1 March 2014 (the file of 20 November held the hubs from 2022), so the
places' year chooser offers SPP from 2014. The note also did not say that the replication stopped on 26 November
(data request 31: an old page file against newer tables).

The first class shows the files (passes on main). The second holds the note's words (fails on main).
"""
import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FILE = os.path.join(ROOT, "site", "data", "conditions", "congestion.json")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(os.path.exists(FILE), "the congestion file is not on this machine")
class TheFileGoesBackTo2014(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FILE, encoding="utf-8") as f:
            cls.f = json.load(f)

    def test_spp_constraints_and_hubs_from_march_2014(self):
        self.assertEqual(self.f["constraints"]["spp"]["years"][0], "2014")
        self.assertTrue(self.f["constraints"]["spp"]["first"].startswith("2014-03-01"))
        self.assertEqual(self.f["constraints"]["caiso"]["years"][0], "2015")
        for p in self.f["places"]["spp"]:
            self.assertEqual(p["years"][0], "2014", p["id"])
            self.assertTrue(p["first"].startswith("2014-03-01"), p["id"])
        for p in self.f["places"]["caiso"]:
            self.assertEqual(p["years"][0], "2023", p["id"])


class TheNoteSaysSo(unittest.TestCase):
    def test_the_words(self):
        n = src("docs", "methods", "grid_congestion.md")
        self.assertNotIn("SPP (from 2025, deepening a year at a time toward 2014)", n)
        self.assertNotIn("they are not read until a later session chooses to", n)
        self.assertIn("holds SPP's constraints from 1 March 2014 and CAISO's from 1 January 2015", n)
        self.assertIn("the page files built from 26 November 2026 hold both hubs from 1 March 2014", n)
        self.assertIn("On 26 November 2026 it stopped at once (`KeyError: '2014'`)", n)


if __name__ == "__main__":
    unittest.main()
