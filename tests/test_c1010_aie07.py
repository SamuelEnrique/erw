"""Chain 1010, item AIE-07 (session 49101): the connector says what a publisher's terms allow for commercial use.

Energy Research Warehouse (ERW). Every figure of the connector came with its publisher's license verdict ("may be
public") and no word on commercial use. For twelve publishers the two differ in warehouse/metadata/license_verdicts.csv:
SPP's terms let anyone copy its files except within a commercial publication, so the verdict is "may be public" and
the commercial one "needs written permission". A client that sells its answer was not told.

  1. each publisher of a figure carries commercial_use, the record's own if_commercial;
  2. the server's instructions and the method note say what to do with it.

    python -m unittest tests.test_c1010_aie07 -v
"""

import csv
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "connector"))
import erw_mcp as M  # noqa: E402

SENTENCE = "When commercial_use says permission is needed, say so with the figure."


def record(name):
    with open(os.path.join(ROOT, "warehouse", "metadata", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


class CommercialUse(unittest.TestCase):
    def setUp(self):
        self.w = M.Warehouse(lambda path, params: [])

    def test_spp_may_be_public_and_needs_permission_for_commercial_use(self):
        p = self.w.terms("spp_as_prices")[0]
        self.assertEqual((p["publisher"], p["license"], p["commercial_use"]),
                         ("SPP", "may be public", "needs written permission"))

    def test_eia_is_free_for_both(self):
        p = self.w.terms("ba_supply_monthly")[0]
        self.assertEqual((p["publisher"], p["license"], p["commercial_use"]), ("EIA", "may be public", "may be public"))

    def test_every_publisher_of_every_table_carries_the_records_own_word(self):
        verdicts = {r["key"]: r for r in record("license_verdicts.csv")}
        differ = 0
        for t in record("license_tables.csv"):
            for p in self.w.terms(t["table"]):
                self.assertIn("commercial_use", p, t["table"])
                v = verdicts.get(p["publisher"])
                if v:
                    self.assertEqual(p["commercial_use"], v["if_commercial"], t["table"])
                    differ += v["if_commercial"] != v["verdict"]
                else:
                    self.assertIn("not recorded", p["commercial_use"])
        self.assertGreater(differ, 0)

    def test_a_table_with_no_publisher_recorded_says_so(self):
        self.assertEqual(self.w.terms("no_such_table_at_all")[0]["commercial_use"], "not recorded")

    def test_it_travels_with_a_figure(self):
        s = M._terms(self.w, "spp_as_prices", [])
        self.assertEqual(s["publishers"][0]["commercial_use"], "needs written permission")

    def test_the_instructions_and_the_note_say_what_to_do(self):
        self.assertIn(SENTENCE, M.INSTRUCTIONS)
        with open(os.path.join(ROOT, "connector", "METHOD.md"), encoding="utf-8") as f:
            text = f.read()
        self.assertIn(SENTENCE, text)
        self.assertIn("commercial_use", text)


if __name__ == "__main__":
    unittest.main()
