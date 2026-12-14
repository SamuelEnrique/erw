"""Chain 910 (session 23012): the Research answer queue_outcomes, written for the thirty's l06.

Of the projects that have left a grid's interconnection queue, the share that reached operation and the share that
withdrew, by count and by MW (warehouse/analysis/research/q_queue_outcomes.py). Pinned here: the pick for three wordings
and for the questions it must not answer (no table needed), and, on a small made-up table written into a temporary
folder, the numbers and the Python file that reprints them. No table of the warehouse, no network and no model is used:
RESEARCH_GENERAL is set to off for each test and put back after it.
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
import q_queue_mw  # noqa: E402

L06 = "Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?"
WORDINGS = [L06,
            "What percent of the projects no longer active in ERCOT's interconnection queue are operating, and what percent withdrew?",
            "In Texas, what fraction of the interconnection queue requests that exited the queue were built, and what fraction were withdrawn?"]
COLUMNS = ("entity_id,entity_type,name,geo,lat,lon,capacity_mw,status,status_date,operator,source,source_url,retrieved_at,vintage,q_id,q_status,q_date,"
           "prop_date,on_date,wd_date,ia_date,ia_phase,region,lbnl_entity,utility,state,county,fips_code,poi_name,service,project_type,type_clean,"
           "type_1,type_2,type_3,mw_1,mw_2,mw_3,q_year,prop_year").split(",")
HEADER = ["Energy Research Warehouse (ERW): U.S. interconnection queue requests, Berkeley Lab's Queued Up data file (a made-up copy for a test)",
          "Shape: entities (docs/datastandard.md v0). One row per interconnection request.",
          "Retrieved: 2026-10-02T09:16:25Z (UTC) from a made-up address; written by a test",
          "Source: lbnl:queued_up (made up)"]
# (region, status, type_1, mw_1, type_2, mw_2, year of entry): every project and figure below is made up
MADE_UP = [("ERCOT", "operating", "Solar", "100", "", "", "2018"), ("ERCOT", "operating", "Wind", "50", "", "", "2018"),
           ("ERCOT", "operating", "Solar", "30", "Battery", "20", "2019"),      # a hybrid the file splits
           ("ERCOT", "withdrawn", "Solar", "200", "", "", "2018"), ("ERCOT", "withdrawn", "Gas", "300", "", "", "2019"),
           ("ERCOT", "withdrawn", "Solar", "80", "Battery", "", "2019"),      # a hybrid whose MW the file gives under one type
           ("ERCOT", "withdrawn", "Battery", "60", "", "", ""), ("ERCOT", "withdrawn", "Wind", "60", "", "", "2020"),
           ("ERCOT", "active", "Solar", "500", "", "", "2024"), ("ERCOT", "active", "Battery", "250", "", "", "2025"),
           ("ERCOT", "suspended", "Wind", "40", "", "", "2021"),
           ("MISO", "operating", "Solar", "9999", "", "", "2018"), ("NYISO", "withdrawn", "Wind", "8888", "", "", "2018"),      # never read
           ("CAISO", "withdrawn", "Solar", "70", "", "", "2018")]


def write_table(folder):
    with open(os.path.join(folder, "lbnl_interconnection_queue.csv"), "w", encoding="utf-8", newline="\n") as f:
        for line in HEADER:
            f.write("# " + line + "\n")
        f.write(",".join(COLUMNS) + "\n")
        for i, (region, status, t1, m1, t2, m2, year) in enumerate(MADE_UP):
            r = dict.fromkeys(COLUMNS, "")
            cap = float(m1 or 0) + float(m2 or 0)
            r.update({"entity_id": f"lbnl:MADEUP:{i}", "entity_type": "project", "name": f"Made-up project {i}", "capacity_mw": str(cap), "status": status,
                      "source": "lbnl:queued_up", "retrieved_at": "2026-10-02T09:16:25Z", "vintage": "2026 edition (through 2025)", "q_id": f"MU{i}",
                      "q_status": "operational" if status == "operating" else status, "q_date": f"{year}-03-01" if year else "", "region": region,
                      "type_clean": t1 + ("+" + t2 if t2 else ""), "type_1": t1, "type_2": t2, "mw_1": m1, "mw_2": m2,
                      "q_year": year + ".0" if year else ""})
            f.write(",".join(r[c] for c in COLUMNS) + "\n")


class QueueOutcomes(unittest.TestCase):
    def setUp(self):
        p = mock.patch.dict(os.environ, {"RESEARCH_GENERAL": "off"})
        p.start()
        self.addCleanup(p.stop)

    def test_three_wordings_go_to_the_module(self):
        for q in WORDINGS:
            m, why = engine.pick(q)
            self.assertIsNotNone(m, (q, why))
            self.assertEqual(m.NAME, "queue_outcomes", q)

    def test_a_held_grid_pjm_and_another_place_are_refused_before_any_module(self):
        for place, kind in (("NYISO's", "held"), ("MISO's", "held"), ("New England's", "held"), ("PJM's", "none"), ("Florida's", "place")):
            m, why = engine.pick(L06.replace("ERCOT's", place))
            self.assertIsNone(m, place)
            self.assertEqual(why[0], kind, place)

    def test_the_queue_card_keeps_its_questions(self):
        for q in (q_queue_mw.EXAMPLE, "How many MW of solar projects have withdrawn from CAISO's interconnection queue?",
                  "How many projects are withdrawn in the Southwest Power Pool's interconnection queue, and how many MW?"):
            m, _ = engine.pick(q)
            self.assertEqual(m.NAME, "queue_mw", q)
        m, _ = engine.pick("How long did projects take from interconnection request to commercial operation in ERCOT?")
        self.assertEqual(m.NAME, "interconnection_time")

    def test_a_chance_is_not_a_share_of_what_left(self):
        m, _ = engine.pick("What is the chance that a project in ERCOT's interconnection queue gets built, as a share?")
        self.assertTrue(m is None or m.NAME != "queue_outcomes")

    def test_the_question_is_read_or_refused_by_name(self):
        self.assertEqual(mod.read_question(L06), ("ERCOT", None, None))
        self.assertEqual(mod.read_question("Of the solar projects that entered CAISO's interconnection queue in 2018, what share reached operation?"),
                         ("CAISO", "solar", 2018))
        for q, word in (("Of the projects that left ERCOT's interconnection queue in 2023, what share reached operation?", "without saying"),
                        ("Of the projects that entered ERCOT's queue and left it in 2023, what share reached operation?", "without saying"),
                        ("Of the hydro projects that have left ERCOT's interconnection queue, what share withdrew?", "hydro"),
                        ("Of the projects that have left ERCOT's and CAISO's interconnection queues, what share withdrew?", "more than one"),
                        ("Of the projects that entered ERCOT's queue in 2018 or 2019, what share withdrew?", "more than one year"),
                        ("Of the solar and wind projects that have left ERCOT's interconnection queue, what share withdrew?", "more than one fuel")):
            with self.assertRaises(mod.NoData) as e:
                mod.read_question(q)
            self.assertIn(word, str(e.exception), q)

    def test_the_numbers_on_a_made_up_table_and_the_python_file(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            card = engine.answer(L06, in_dir=d, out_dir=os.path.join(d, "out"), checks=True, log=lambda *_: None)
            self.assertEqual(card["id"], "queue_outcomes", card.get("refusal"))
            n = card["numbers"]
            self.assertEqual((n["left"], n["operating"], n["withdrawn"], n["active"], n["suspended"]), (8, 3, 5, 2, 1))
            self.assertAlmostEqual(n["operating_share_pct"], 37.5)
            self.assertAlmostEqual(n["withdrawn_share_pct"], 62.5)
            self.assertAlmostEqual(n["operating_mw"], 200.0)      # 100 + 50 + the hybrid's 50
            self.assertAlmostEqual(n["withdrawn_mw"], 700.0)      # 200 + 300 + 80 + 60 + 60
            self.assertAlmostEqual(n["operating_mw_share_pct"], 200 / 900 * 100, places=5)
            self.assertAlmostEqual(n["still_mw"], 790.0)
            self.assertTrue(card["reproduced"]["python_all_matched"], card["reproduced"]["python"])
            printed = {x["key"] for x in card["reproduced"]["python"]}
            self.assertFalse({k for k, v in n.items() if isinstance(v, (int, float))} - printed)
            self.assertEqual({r["grid"] for r in card["rows"]}, {"ERCOT"})      # the other regions' rows were not read
            self.assertIn("37.5%", card["subtitle"])
            self.assertIn("by the end of 2025", card["subtitle"])
            self.assertIn("in neither share", card["why"])
            self.assertIn("not the chance", card["why"])
            self.assertEqual(card["table_lines"][0]["read"], "2026-10-02")
            self.assertNotIn(chr(0x2014), card["subtitle"] + card["why"])

    def test_a_fuel_counts_a_hybrid_with_its_own_part_and_a_year_is_the_year_of_entry(self):
        with tempfile.TemporaryDirectory() as d:
            write_table(d)
            rows, meta = mod.compute(d, "Of the solar projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?")
            n = mod.numbers(rows)
            self.assertEqual((n["left"], n["operating"], n["withdrawn"], n["hybrids"], n["unsplit"]), (4, 2, 2, 2, 1))
            self.assertAlmostEqual(n["operating_mw"], 130.0)      # 100, and the 30 MW solar part of the split hybrid
            self.assertAlmostEqual(n["withdrawn_mw"], 280.0)      # 200, and the whole 80 MW of the hybrid the file does not split
            self.assertIn("hybrids", mod.card(rows, meta, n)["why"])
            rows, meta = mod.compute(d, "Of the projects that entered ERCOT's interconnection queue in 2018, what share reached operation and what share withdrew?")
            n = mod.numbers(rows)
            self.assertEqual((n["left"], n["operating"], n["withdrawn"]), (3, 2, 1))
            self.assertEqual(meta["no_year"], 1)      # the withdrawn battery with no queue date is in no year
            self.assertIn("entered ERCOT's interconnection queue in 2018", mod.card(rows, meta, n)["subtitle"])
            with self.assertRaises(mod.NoData):      # nothing of that year has left: refused, not a share of nothing
                mod.compute(d, "Of the projects that entered ERCOT's interconnection queue in 2024, what share reached operation?")

    def test_the_do_file_keeps_the_owner_s_rules(self):
        text = mod.stata(9)
        self.assertNotIn("///", text)
        self.assertIn("destring mw hybrid unsplit queue_year, replace force", text)
        self.assertIn("varnames(10) rowrange(11)", text)


if __name__ == "__main__":
    unittest.main()
