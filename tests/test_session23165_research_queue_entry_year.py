"""Chain 910 (session 23165): the requests that entered a grid's interconnection queue in one year, by their status at the end of the year
Berkeley Lab's file stands at (the fifteenth thirty's qb02, "Of the solar projects that entered ERCOT's interconnection queue in 2021, how many
had withdrawn by the end of 2025, and how many MW?", and qd04, "How many battery projects entered ERCOT's interconnection queue in 2023, and how
many MW did they request?", both refused for naming a year).

On a MADE-UP copy of lbnl_interconnection_queue written here, with session 23012's columns, its vintage "2026 edition (through 2025)", region
ERCOT. Queue year 2021: a withdrawn solar request of 100 MW, a withdrawn solar and battery hybrid the file splits (200 solar, 50 battery), an
operating hybrid whose MW it gives whole (300), an active solar request of 40 and an active wind farm of 500. A withdrawn solar request of 70 in
2022, and an active solar request of 60 dated 1 May 2021 with no queue year. So 4 solar requests entered in 2021, 640 MW: 2 withdrew (300 MW),
1 reached operation (300), 1 is active (40); 1 more is dated in 2021 without a queue year. No warehouse table, no network and no model.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import engine  # noqa: E402
from test_session23012_research_queue_outcomes import COLUMNS, HEADER  # noqa: E402

MADE_UP = [("withdrawn", "Solar", "100", "", "", "2021"), ("withdrawn", "Solar", "200", "Battery", "50", "2021"),
           ("operating", "Solar", "300", "Battery", "", "2021"), ("active", "Solar", "40", "", "", "2021"), ("active", "Wind", "500", "", "", "2021"),
           ("withdrawn", "Solar", "70", "", "", "2022"), ("active", "Solar", "60", "", "", "")]


def write(folder):
    with open(os.path.join(folder, "lbnl_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in HEADER:
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        for i, (status, t1, m1, t2, m2, year) in enumerate(MADE_UP):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity_id": f"lbnl:MADEUP:{i}", "entity_type": "project", "name": f"Made-up project {i}", "capacity_mw": str(float(m1) + float(m2 or 0)),
                      "status": status, "source": "lbnl:queued_up", "retrieved_at": "2026-10-02T09:16:25Z", "vintage": "2026 edition (through 2025)",
                      "q_id": f"MU{i}", "q_status": "operational" if status == "operating" else status, "q_date": f"{year or '2021'}-05-01",
                      "region": "ERCOT", "type_clean": t1 + ("+" + t2 if t2 else ""), "type_1": t1, "type_2": t2, "mw_1": m1, "mw_2": m2,
                      "q_year": year + ".0" if year else ""})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")


class EntryYear(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        write(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def ask(self, question):
        with mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"}), tempfile.TemporaryDirectory() as out:
            return engine.answer(question, in_dir=self.tmp.name, out_dir=out, checks=True, log=lambda *a: None)

    def test_qb02_wording(self):
        card = self.ask("Of the solar projects that entered ERCOT's interconnection queue in 2021, how many had withdrawn by the end of 2025, and how many MW?")
        self.assertEqual(card.get("id"), "queue_mw", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        n = card["numbers"]
        self.assertEqual((n["projects"], n["mw"], n["withdrawn_projects"], n["withdrawn_mw"], n["operating_projects"], n["operating_mw"],
                          n["active_projects"], n["active_mw"], n["suspended_projects"]), (4, 640.0, 2, 300.0, 1, 300.0, 1, 40.0, 0))
        self.assertTrue(card["subtitle"].startswith("Of the 4 solar requests that entered ERCOT's interconnection queue in 2021, 2 had withdrawn by the end "
                                                    "of 2025, 300 MW of the 640 MW requested; 1 reached operation (300 MW), 1 was still active (40 MW)"),
                        card["subtitle"])
        self.assertIn("Berkeley Lab gives no queue year to 1 further solar request whose queue date is in 2021; it is not counted.", card["why"])

    def test_qd04_wording_every_status(self):
        card = self.ask("How many wind projects entered ERCOT's interconnection queue in 2021, and how many MW did they request?")
        self.assertEqual((card["numbers"]["projects"], card["numbers"]["mw"], card["numbers"]["active_projects"]), (1, 500.0, 1))
        self.assertTrue(card["subtitle"].startswith("1 wind request entered ERCOT's interconnection queue in 2021, 500 MW requested"), card["subtitle"])

    def test_what_stays_refused(self):
        for q, said in (("Of the solar projects that entered ERCOT's interconnection queue in 2021, how many had withdrawn by the end of 2024?",
                         "gives the queues at the end of 2025"),
                        ("How many solar projects entered ERCOT's interconnection queue in 2026?", "runs to the end of 2025")):
            card = self.ask(q)
            self.assertEqual(card.get("id"), "research_refusal", q)
            self.assertIn(said, card["refusal"], q)


if __name__ == "__main__":
    unittest.main()
