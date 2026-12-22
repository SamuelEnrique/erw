"""Session 31010: EPA's file names on its listing pages, for warehouse/connectors/epa_rfs_rins.py. No network.

    python -m unittest tests.test_session31011_rfs_file_names -v
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import epa_rfs_rins as W  # noqa: E402

AT = "https://www.epa.gov/system/files/other-files/"


def page(*names):
    return "".join(f'<a href="{AT}{n}">x</a>' for n in names)


class Newest(unittest.TestCase):
    def test_a_hyphen_is_read_as_the_underscore_is(self):      # EPA's names of November and December 2026
        self.assertEqual(W.newest(page("2026-11/rindata_oct2026.csv", "2026-12/rindata-nov2026.csv"), "rindata"),
                         (2026, 11, AT + "2026-12/rindata-nov2026.csv"))

    def test_the_other_forms_epa_has_used(self):
        for name, want in (("rindata_sept2018.csv", (2018, 9)), ("rindata_june2021.csv", (2021, 6)), ("rindata_Jul2022_0.csv", (2022, 7)),
                           ("rindata-Aug2023.csv", (2023, 8)), ("rindata_march2019.csv", (2019, 3))):
            self.assertEqual(W.newest(page(name), "rindata")[:2], want, name)

    def test_a_name_that_cannot_be_read_stops_the_run(self):
        with self.assertRaises(RuntimeError):
            W.newest(page("2026-11/rindata_oct2026.csv", "2026-12/rindata_2026_11.csv"), "rindata")

    def test_another_file_is_passed_over(self):
        self.assertEqual(W.newest(page("rindata_oct2026.csv", "generationbreakout-nov2026.csv"), "rindata")[:2], (2026, 10))


if __name__ == "__main__":
    unittest.main()
