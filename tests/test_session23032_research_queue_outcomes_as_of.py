"""Chain 910 (session 23032): the queue-outcomes answer and the day its file stands at (the fourth thirty's fb08).

"What share of the battery projects that entered CAISO's interconnection queue in 2021 had reached operation by the end of 2025?"
was refused as naming two years. The second is the day Berkeley Lab's file stands at, the end of 2025, which every sentence of the
card already says. Pinned here on a MADE-UP table (every project and figure is invented): that question is answered of the projects
that entered in 2021; "by the end of 2025" with no year of entry reads every year; a question that asks how the projects stood at the
end of another year is refused by that name; two years of entry are refused as before. RESEARCH_GENERAL is set to off for each test
and put back after. No real table is read and no model is called.
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "analysis", "research"))
import engine  # noqa: E402
import q_queue_outcomes as mod  # noqa: E402
from research_common import NoData  # noqa: E402

FB08 = "What share of the battery projects that entered CAISO's interconnection queue in 2021 had reached operation by the end of 2025?"
COLUMNS = ("entity_id,entity_type,name,geo,lat,lon,capacity_mw,status,status_date,operator,source,source_url,retrieved_at,vintage,q_id,q_status,q_date,"
           "prop_date,on_date,wd_date,ia_date,ia_phase,region,lbnl_entity,utility,state,county,fips_code,poi_name,service,project_type,type_clean,"
           "type_1,type_2,type_3,mw_1,mw_2,mw_3,q_year,prop_year").split(",")
# (region, status, type, MW, year of entry): every project and figure below is made up
MADE_UP = [("CAISO", "operating", "Battery", "100", "2021"), ("CAISO", "withdrawn", "Battery", "200", "2021"), ("CAISO", "withdrawn", "Battery", "50", "2021"),
           ("CAISO", "active", "Battery", "300", "2021"), ("CAISO", "suspended", "Battery", "40", "2021"),
           ("CAISO", "operating", "Battery", "60", "2019"), ("CAISO", "operating", "Solar", "500", "2021"), ("CAISO", "withdrawn", "Battery", "70", "2022"),
           ("ERCOT", "operating", "Battery", "9999", "2021")]


def write_table(folder):
    with open(os.path.join(folder, "lbnl_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# MADE UP for a test (chain 910): interconnection queue requests\n# Retrieved: 2026-10-02T09:16:25Z (UTC) by a test\n")
        f.write(",".join(COLUMNS) + "\n")
        for i, (region, status, t1, mw, year) in enumerate(MADE_UP):
            r = dict.fromkeys(COLUMNS, "")
            r.update({"entity_id": f"lbnl:MADEUP:{i}", "entity_type": "project", "name": f"Made-up project {i}", "capacity_mw": mw, "status": status,
                      "source": "lbnl:queued_up", "retrieved_at": "2026-10-02T09:16:25Z", "vintage": "2026 edition (through 2025)", "q_id": f"MU{i}",
                      "q_status": "operational" if status == "operating" else status, "q_date": f"{year}-03-01", "region": region,
                      "type_clean": t1, "type_1": t1, "mw_1": mw, "q_year": year + ".0"})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")


class TheDayTheFileStandsAt(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def ask(self, question):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as out:
            write_table(d)
            return engine.answer(question, in_dir=d, out_dir=out, checks=True, log=lambda *a: None)

    def test_the_file_s_own_end_is_not_a_second_year(self):
        self.assertEqual(mod.read_question(FB08), ("CAISO", "battery", 2021))
        for tail in ("by the close of 2025", "as of the end of 2025", "as of 2025", "through the end of 2025", "at the end of 2025"):
            self.assertEqual(mod.read_question(FB08.replace("by the end of 2025", tail)), ("CAISO", "battery", 2021), tail)

    def test_fb08_is_answered_of_the_projects_that_entered(self):
        card = self.ask(FB08)
        self.assertEqual(card["id"], "queue_outcomes", card.get("refusal"))
        n = card["numbers"]
        self.assertEqual(n["entered"], 5)
        self.assertAlmostEqual(n["operating_of_entered_pct"], 20.0, places=4)
        self.assertAlmostEqual(n["withdrawn_of_entered_pct"], 40.0, places=4)
        self.assertAlmostEqual(n["still_of_entered_pct"], 40.0, places=4)
        self.assertTrue(card["subtitle"].startswith("Of the 5 battery projects that entered CAISO's interconnection queue in 2021, 20.0% had reached operation by "
                                                    "the end of 2025"), card["subtitle"])
        self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"])

    def test_the_end_of_2025_with_no_year_of_entry_reads_every_year(self):
        self.assertEqual(mod.read_question("Of the battery projects that have left CAISO's interconnection queue by the end of 2025, what share reached operation?"),
                         ("CAISO", "battery", None))
        card = self.ask("Of the battery projects that have left CAISO's interconnection queue by the end of 2025, what share reached operation and what share withdrew?")
        self.assertEqual(card["id"], "queue_outcomes", card.get("refusal"))
        self.assertEqual(card["numbers"]["left"], 5)      # two operating and three withdrawn, of every year of entry
        self.assertAlmostEqual(card["numbers"]["operating_share_pct"], 40.0, places=4)

    def test_the_end_of_another_year_is_refused_by_that_name(self):
        for tail in ("by the end of 2023", "as of 2024", "at the close of 2022"):
            with self.assertRaises(NoData) as c:
                mod.read_question(FB08.replace("by the end of 2025", tail))
            self.assertIn("how the projects stood at the end of 20", str(c.exception), tail)
            self.assertIn("holds no earlier edition", str(c.exception))
        card = self.ask(FB08.replace("by the end of 2025", "by the end of 2023"))
        self.assertEqual(card["id"], "research_refusal")
        self.assertIn("at the end of 2023", card["refusal"])

    def test_two_years_of_entry_and_a_year_not_of_entry_are_refused_as_before(self):
        with self.assertRaises(NoData) as c:
            mod.read_question("What share of the battery projects that entered CAISO's interconnection queue in 2020 or 2021 had reached operation?")
        self.assertIn("more than one year", str(c.exception))
        with self.assertRaises(NoData) as c:
            mod.read_question("What share of the battery projects in CAISO's interconnection queue reached operation in 2021?")
        self.assertIn("without saying the projects entered the queue in it", str(c.exception))
        with self.assertRaises(NoData) as c:      # "by 2025" alone is not read as the file's end: left as it was
            mod.read_question("What share of the battery projects in CAISO's interconnection queue had reached operation by 2025?")
        self.assertIn("without saying the projects entered the queue in it", str(c.exception))


if __name__ == "__main__":
    unittest.main()
