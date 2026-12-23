"""Session 30042 (chain 970, row C990-43): no row of a table the license record holds whole is in the project map's file."""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "derived"))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheHold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f = json.loads(src("site", "data", "map.json"))
        cls.all = json.loads(src("site", "data", "license_status.json"))["all"]

    def test_the_file_reads_no_table_held_whole(self):
        for t in self.f["tables"]:
            self.assertNotEqual((self.all.get(t) or {}).get("hold"), "whole", t)

    def test_no_datacenter_is_in_the_file_while_its_table_is_held(self):
        if self.all["datacenter_facilities"].get("hold") != "whole":
            self.skipTest("the table is no longer held")
        self.assertEqual(self.f["kinds"][3]["rows"], 0)
        self.assertEqual([len(v) for v in self.f["more"]["datacenter"].values()], [0] * len(self.f["more"]["datacenter"]))
        self.assertFalse([s for s in self.f["statuses"] if s["slug"].startswith("dc-")])
        held = [h for h in self.f["held"] if h["grid"] == "datacenter"]
        self.assertEqual([h["words"] for h in held], ["license needed"])
        self.assertEqual(held[0]["rows"], self.f["counts"]["datacenter_rows_held"])

    def test_the_builder_asks_the_license_record(self):
        import project_map as pm
        self.assertEqual(pm.held_whole("datacenter_facilities") is not None, self.all["datacenter_facilities"].get("hold") == "whole")
        self.assertIsNone(pm.held_whole("energy_projects"))          # held by grid: its held queues are left out one by one
        self.assertIsNone(pm.held_whole("eia860m_operating_generators"))

    def test_the_page_says_the_layer_is_held(self):
        s = src("site", "app", "map", "ProjectMap.tsx")
        self.assertIn('f.held.some((h) => queueOn || h.grid === "datacenter")', s)
        self.assertIn("shown={f.kinds.map((k) => k.rows > 0)}", s)


if __name__ == "__main__":
    unittest.main()
