"""Chain 910 (session 23151): a queue at the end of a year, read where Berkeley Lab's file gives the queue at that year's end (the fourteenth
thirty's pd03, "How many battery storage requests were still active in SPP's interconnection queue at the end of 2025, and how many MW?",
refused for naming 2025).

On a MADE-UP copy of lbnl_interconnection_queue written here, with session 23012's columns, its vintage "2026 edition (through 2025)": SPP's
active requests are a battery of 100 MW, a solar and battery hybrid the file splits (200 and 50), a hybrid whose MW it gives under solar only
(300 in all) and a wind farm of 40; a battery of 70 MW withdrew. So 3 battery requests stood active, of 100 + 50 + 300 = 450 MW. ERCOT's own
report is never read: an end of year asked of ERCOT is refused before it would be. No warehouse table, no network and no model.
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

MADE_UP = [("active", "Battery", "100", "", "", "2024"), ("active", "Solar", "200", "Battery", "50", "2025"),
           ("active", "Solar", "300", "Battery", "", "2023"), ("active", "Wind", "40", "", "", "2022"), ("withdrawn", "Battery", "70", "", "", "2021")]


def write(folder):
    with open(os.path.join(folder, "lbnl_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in HEADER:
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        for i, (status, t1, m1, t2, m2, year) in enumerate(MADE_UP):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity_id": f"lbnl:MADEUP:{i}", "entity_type": "project", "name": f"Made-up project {i}", "capacity_mw": str(float(m1) + float(m2 or 0)),
                      "status": status, "source": "lbnl:queued_up", "retrieved_at": "2026-10-02T09:16:25Z", "vintage": "2026 edition (through 2025)",
                      "q_id": f"MU{i}", "q_status": status, "q_date": f"{year}-03-01", "region": "SPP", "type_clean": t1 + ("+" + t2 if t2 else ""),
                      "type_1": t1, "type_2": t2, "mw_1": m1, "mw_2": m2, "q_year": year + ".0"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")


class YearEnd(unittest.TestCase):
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

    def test_pd03_wording(self):
        card = self.ask("How many battery storage requests were still active in SPP's interconnection queue at the end of 2025, and how many MW?")
        self.assertEqual(card.get("id"), "queue_mw", card.get("refusal"))
        self.assertTrue(card["reproduced"]["python_all_matched"])
        self.assertEqual((card["numbers"]["projects"], card["numbers"]["mw"]), (3, 450.0))
        self.assertTrue(card["subtitle"].startswith("3 battery projects, 0.5 GW in all, were active in the Southwest Power Pool's interconnection "
                                                    "queue by the end of 2025, as Berkeley Lab's data file gives it"), card["subtitle"])

    def test_other_wordings_of_the_same_day(self):
        for q in ("At the close of 2025, how many MW of battery storage were active in SPP's interconnection queue?",
                  "How many MW of battery storage stood active in SPP's interconnection queue at year-end 2025?"):
            self.assertEqual(self.ask(q)["numbers"]["mw"], 450.0, q)

    def test_what_stays_refused(self):
        for q, said in (("How many battery storage requests were active in SPP's interconnection queue at the end of 2024?",
                         "gives the queues at the end of 2025"),
                        # chain 910 (session 23183, the sixteenth thirty's rd03): ERCOT's and CAISO's queues at the end of the year Berkeley
                        # Lab's file names are read from that file since then (pinned in tests/test_session23183_research_queue_year_end_isos.py);
                        # the file written here holds SPP's requests only, so ERCOT's is refused as holding none
                        ("How many battery storage requests were active in ERCOT's interconnection queue at the end of 2025?",
                         "no active battery projects are listed in ERCOT's queue"),
                        ("How many battery storage requests were active in SPP's interconnection queue in 2025?", "not as of a year named")):
            self.assertIn(said, self.ask(q).get("refusal") or "", q)


if __name__ == "__main__":
    unittest.main()
