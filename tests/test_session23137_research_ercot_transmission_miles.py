"""Chain 910 (session 23137): the transmission circuit miles ERCOT's transmission owners put into service in a year (the thirteenth thirty's
of03, "How many miles of new transmission line did ERCOT energize in 2025?", given no answer).

Pinned on a MADE-UP ercot_transmission_projects written here, with the codebook's columns (every row invented): actual in-service dates
from 20 June 2022; in 2023 a 345 kV phase of 40.5 new miles and 10 rebuilt, a 138 kV phase of 0 new and 12.25 rebuilt, a 138 kV phase of
7 new, and a cancelled phase of 99 new miles; in 2024 one phase of 5 new; one phase with ERCOT's 9999-01-01. On a folder without the table
the engine refuses with its name. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

COLS = ("event_id,event_date,event_type,parties,entity_ids,mw,price,currency,status,source,source_url,x_project_number,x_phase,x_title,"
        "x_ercot_status,x_owner,x_projected_in_service,x_actual_in_service,x_kv,x_new_circuit_miles,x_upgraded_circuit_miles,x_sheet,retrieved_at").split(",")
ROWS = [("1", "2022-06-20", "completed", 138, 1, 0), ("2", "2023-03-05", "completed", 345, 40.5, 10), ("3", "2023-07-01", "completed", 138, 0, 12.25),
        ("4", "2023-11-30", "completed", 138, 7, 0), ("5", "2023-08-08", "cancelled", 345, 99, 0), ("6", "2024-02-02", "completed", 69, 5, 0),
        ("7", "9999-01-01", "planned", 345, 50, 0)]


def table(folder):
    with open(os.path.join(folder, "ercot_transmission_projects.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910, session 23137)\n# Retrieved: 20261215T000000Z (UTC) by a test\n" + ",".join(COLS) + "\n")
        for pid, actual, status, kv, new, up in ROWS:
            r = dict.fromkeys(COLS, "")
            r.update({"event_id": f"ercot_tpit:P{pid}:{pid}", "event_date": actual, "event_type": "transmission_project", "parties": "OWNER",
                      "status": status, "source": "ercot:tpit", "source_url": "https://example.invalid/TPIT-No-Cost.xlsx", "x_project_number": f"P{pid}",
                      "x_phase": pid, "x_title": f"Phase {pid}", "x_owner": "OWNER", "x_projected_in_service": actual, "x_actual_in_service": actual,
                      "x_kv": str(kv), "x_new_circuit_miles": str(new), "x_upgraded_circuit_miles": str(up), "x_sheet": status.capitalize(),
                      "retrieved_at": "2026-12-15T00:00:00Z"})
            f.write(",".join(r[c] for c in COLS) + "\n")


class Miles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        table(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question, folder=None):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=folder or self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_of03_wording(self):
        card = self.ask("How many miles of new transmission line did ERCOT energize in 2023?")
        self.assertEqual(card.get("id"), "ercot_transmission_miles", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual(card["subtitle"], "In 2023, ERCOT's transmission owners put 47.5 miles of new transmission circuit into service, in 2 of the "
                                           "3 project phases that went into service that year, and rebuilt or upgraded 22.2 miles; new miles by "
                                           "voltage: 345 kV 40.5, 138 kV 7.0")
        self.assertIn("cancelled phases are left out (1 carried a date in 2023)", card["why"])

    def test_a_year_before_the_first_date_and_this_year_are_refused_by_name(self):
        self.assertIn("lists actual in-service dates from 2022-06-20, so 2022 is not whole in it",
                      self.ask("How many miles of new transmission line did ERCOT energize in 2022?").get("refusal") or "")
        now = str(__import__("datetime").datetime.now(__import__("datetime").timezone.utc).year)
        self.assertIn(f"{now} is not over", self.ask(f"How many miles of new transmission line did ERCOT energize in {now}?").get("refusal") or "")

    def test_a_machine_without_the_table_names_it(self):
        with tempfile.TemporaryDirectory() as empty:
            self.assertIn("table ercot_transmission_projects is not in",
                          self.ask("How many miles of new transmission line did ERCOT energize in 2025?", empty).get("refusal") or "")


if __name__ == "__main__":
    unittest.main()
