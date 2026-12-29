"""Chain 1010, item LIB-01 (the words part): the register says which of EIA's California columns sit one hour late,
and when.

Energy Research Warehouse (ERW). The entry said "EIA's California hours sit one hour late from 1 November 2023 to 2
December 2025", as if every column did and none before. Measured against CAISO's own load and supply, day by day:
EIA's demand for California sits one hour late on 14 June 2022 and from 16 June 2022 to 2 December 2025; generation
sits one hour late from 1 November 2023 to 2 December 2025; the demand forecast and total interchange are on time
throughout. The register says so, its dates start where the fault starts, it says what is not yet set back (the
demand of June 2022 to October 2023: needs rebuild), and the site's copy says what the register says.

    python -m unittest tests.test_c1010_lib01 -v
"""

import json
import os
import re
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
import data_faults as df  # noqa: E402

ID = "eia930_ciso_hours_one_hour_late"
EM = chr(0x2014)
SAID = ("EIA's demand for California sits one hour late on 14 June 2022 and from 16 June 2022 to 2 December 2025. "
        "Generation sits one hour late from 1 November 2023 to 2 December 2025. "
        "The demand forecast and total interchange are on time throughout.")


def flat(v):
    return " ".join(str(v or "").split())


class TheRegister(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.faults = df.read_register()
        cls.entry = next(f for f in cls.faults if f["id"] == ID)

    def test_the_entry_says_which_column_and_when(self):
        self.assertIn(SAID, flat(self.entry["evidence"]))
        self.assertNotIn("California hours sit one hour late from 1 November 2023", flat(self.entry["title"]))
        self.assertIn("demand", flat(self.entry["title"]))
        self.assertIn("generation", flat(self.entry["title"]))

    def test_the_dates_start_where_the_fault_starts(self):
        self.assertEqual((self.entry["first"], self.entry["last"]), ("2022-06-14", "2025-12-02"))
        note = flat(self.entry["dates_note"])
        for part in ("14 June 2022", "16 June 2022", "1 November 2023", "2 December 2025"):
            self.assertIn(part, note)

    def test_it_says_what_is_not_set_back_yet(self):
        # the correction (caiso_join.true_hours) moves the hours of November 2023 to December 2025 and no earlier one
        code = open(os.path.join(ROOT, "warehouse", "derived", "caiso_join.py"), encoding="utf-8").read()
        self.assertIn('LATE_FROM = "2023-10-31T23:00:00Z"', code)
        self.assertEqual(self.entry["resolution"], "open")
        reason = flat(self.entry["resolution_reason"])
        self.assertIn("14 June 2022 to 31 October 2023", reason)
        self.assertIn("rebuild", reason)

    def test_the_register_is_sound(self):
        tables = set(pd.read_csv(df.COVERAGE, dtype=str, keep_default_na=False)["table"])
        sources = set(pd.read_csv(df.SOURCES, dtype=str, keep_default_na=False)["source"])
        self.assertEqual(df.check(self.faults, tables, sources), [])
        with open(df.REGISTER, encoding="utf-8") as f:
            self.assertNotIn(EM, f.read())


class TheSitesCopy(unittest.TestCase):
    def test_it_says_what_the_register_says(self):
        faults = df.read_register()
        t = df.rows_of(faults, "2026-12-29T00:00:00Z", "2026-12-29")
        self.assertTrue(df.same_as_site(t), "site/data/data_faults.json does not say what the register says")
        with open(df.SITE_FILE, encoding="utf-8") as f:
            site = json.load(f)
        row = next(r for r in site["rows"] if r["id"] == ID)
        self.assertIn(SAID, row["evidence"])
        self.assertEqual((row["first"], row["last"], row["resolution"]), ("2022-06-14", "2025-12-02", "open"))
        self.assertEqual(site["faults"], len(faults))


class TheMethodNote(unittest.TestCase):
    def test_the_note_on_the_late_hours_says_it_too(self):
        with open(os.path.join(ROOT, "docs", "methods", "eia930_caiso_break.md"), encoding="utf-8") as f:
            note = " ".join(f.read().split())
        self.assertIn(SAID, note)
        self.assertIsNotNone(re.search(r"1,262 of (the )?1,265 days", note))


if __name__ == "__main__":
    unittest.main()
