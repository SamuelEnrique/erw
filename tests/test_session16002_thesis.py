"""Chain 845 (session 16002), Thesis Builder's writer: what the first report written with the year's events showed.

Nuclear restarts and uprates, run 5e0157: Constellation Energy, the owner of two of the three restarts and the largest
loan commitment, had no row. The Nuclear Regulatory Commission's page for the Crane Clean Energy Center names it as the
operator in the sentence that says the plant "permanently ceased operations" in 2019, and the rule that leaves out a
company that has stopped operating (chain 825) read the plant's closing as the company's. And the companies' lead, with
that company's name taken out, read "and and an uprate technology developer".
"""
import importlib.util
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _load(name, *parts):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *parts))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


T = _load("erw_test_session169_for_16002", "tests", "test_session169.py")
R = T.R

CRANE = ("Crane Clean Energy Center Crane Clean Energy Center Operator: Constellation Energy Generation, LLC Crane Clean Energy Center (CCEC), "
         "formerly Three Mile Island Nuclear Station, Unit 1 (TMI-1)1, permanently ceased operations on September 26, 2019, after more than "
         "40 years of commercial operation.")


class APlantThatClosedIsNotACompanyThatClosed(unittest.TestCase):
    def test_the_plants_closing_is_not_its_operators(self):
        self.assertFalse(R.gone_says("Constellation", CRANE))
        self.assertFalse(R.gone_says("Holtec", "Holtec's Palisades plant ceased operations in May 2022."))
        self.assertFalse(R.gone_says("NextEra", "NextEra Energy's Duane Arnold Energy Center ceased operations in 2020 after a derecho."))

    def test_a_company_that_closed_still_is(self):
        self.assertTrue(R.gone_says("Natron", "Natron Energy ceased operations in September 2025."))
        self.assertTrue(R.gone_says("Natron", "Sodium-ion battery maker Natron Energy has shut down, its investors said."))
        self.assertTrue(R.gone_says("Powin", "Powin filed for Chapter 11 in June 2025."))

    def test_the_rule_in_the_run(self):
        r = T.FakeR(None)
        r.source("https://www.nrc.gov/facilities-safety/facility-finder/reactors/ccec", "Christopher M. Crane Clean Energy Center", cited=CRANE)
        r.source("https://www.example.org/natron", "Natron", cited="Natron Energy ceased operations in September 2025.")
        players = [{"name": "Constellation Energy"}, {"name": "Natron Energy"}]
        rounds = [{"company": "Constellation Energy"}, {"company": "Natron Energy"}]
        log = []
        kept, rows = R.gone_companies(r, players, rounds, log.append)
        self.assertEqual([p["name"] for p in kept], ["Constellation Energy"])
        self.assertEqual([x["company"] for x in rows], ["Constellation Energy"])


class AHeldGridAsThePlace(unittest.TestCase):
    """The owner's bar of 6 December stands: no held grid's figure. A company's own agreement is not the grid's figure."""

    def test_the_writer_keeps_the_agreement_and_cuts_the_grids_figure(self):
        src = open(os.path.join(ROOT, "warehouse", "thesis", "run.py"), encoding="utf-8").read()
        self.assertIn("placed = ev.place_only(s)", src)
        self.assertLess(src.index("placed = ev.place_only(s)"), src.index("gives a figure of a grid held for a license ({HELD_GRID.search(s).group(1)}); cut"))
        ev = R.ev
        own = "Meta entered into 20-year power purchase agreements for more than 2,600 megawatts from three Vistra nuclear plants in PJM."
        self.assertFalse(R.HELD_GRID.search(ev.place_only(own)))
        for grids in ("PJM's capacity auction cleared at USD 329 per MW-day.", "Load in PJM reached 160 GW in July 2026.",
                      "PJM approved 11 GW of large load requests.", "The MISO queue held 300 GW of requests."):
            self.assertEqual(ev.place_only(grids), grids)
            self.assertTrue(R.HELD_GRID.search(grids) and R.MEASURED.search(grids))


class TheListsOwnAnd(unittest.TestCase):
    def test_one_and(self):
        fact = {"text": "The companies are fleet owners planning uprates (Gone Power, Vistra and Southern Company), restart owners and operators "
                        "(NextEra Energy and Holtec International), and an uprate technology developer (Alva Energy).", "sources": ["S1"]}
        players = [{"name": n} for n in ("Vistra", "Southern Company", "NextEra Energy", "Holtec International", "Alva Energy")]
        got = R.named_have_rows(fact, players, lambda *_: None)["text"]
        self.assertNotIn("and and", got)
        self.assertNotIn("Gone Power", got)
        self.assertIn("(NextEra Energy and Holtec International) and an uprate technology developer (Alva Energy).", got)


if __name__ == "__main__":
    unittest.main()
