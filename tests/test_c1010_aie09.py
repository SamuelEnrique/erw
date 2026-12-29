"""Chain 1010, item AIE-09 (session 49101): the method address the connector gives is a file, or none.

Energy Research Warehouse (ERW). Every figure of the connector named its method as docs/methods/<table>.md, written
from the table's name without a look. About a third of the public tables have no note of that name: their note is
the one the codebook names (a family's note, a connector's note), or there is none. A client that followed the
address found nothing.

  1. the address is the codebook's method note; else docs/methods/<table>.md if that file exists; else none;
  2. every address returned is a file of the repository.

    python -m unittest tests.test_c1010_aie09 -v
"""

import csv
import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "connector"))
import erw_mcp as M  # noqa: E402


def public_tables():
    with open(os.path.join(ROOT, "warehouse", "metadata", "coverage.csv"), encoding="utf-8") as f:
        return [r["table"] for r in csv.DictReader(f) if r["license"] == "public"]


def codebook():
    with open(os.path.join(ROOT, "package", "src", "erw", "data", "codebook.json"), encoding="utf-8") as f:
        return json.load(f)["tables"]


class TheMethodAddress(unittest.TestCase):
    def setUp(self):
        self.w = M.Warehouse(lambda path, params: [])

    def address(self, table):
        return M._terms(self.w, table, [])["method"]

    def test_every_address_is_a_file_of_the_repository_or_none(self):
        tables = sorted(set(public_tables()) | set(codebook()))
        self.assertGreater(len(tables), 500)
        named = 0
        for t in tables:
            a = self.address(t)
            if a is None:
                continue
            named += 1
            self.assertTrue(os.path.isfile(os.path.join(ROOT, a)), f"{t}: {a} is not a file")
            self.assertTrue(a.startswith("docs/"), a)
        self.assertGreater(named, 500)

    def test_the_codebooks_note_comes_first(self):
        book = codebook()
        other = [t for t, b in book.items() if b.get("method") and b["method"] != f"docs/methods/{t}.md"
                 and os.path.isfile(os.path.join(ROOT, b["method"]))]
        self.assertTrue(other, "the codebook names no note other than the table's own")
        for t in other[:50]:
            self.assertEqual(self.address(t), book[t]["method"])

    def test_a_table_without_a_note_of_its_own_name_is_not_given_one(self):
        missing = [t for t in public_tables() if not os.path.isfile(os.path.join(ROOT, "docs", "methods", t + ".md"))]
        self.assertTrue(missing)
        for t in missing:
            self.assertNotEqual(self.address(t), f"docs/methods/{t}.md")

    def test_the_tables_own_note_when_the_codebook_names_none(self):
        w = M.Warehouse(lambda path, params: [])
        w._book = {}
        own = next(t for t in public_tables() if os.path.isfile(os.path.join(ROOT, "docs", "methods", t + ".md")))
        self.assertEqual(M._terms(w, own, [])["method"], f"docs/methods/{own}.md")

    def test_none_when_there_is_no_note(self):
        w = M.Warehouse(lambda path, params: [])
        w._book = {"a_table_with_a_lost_note": {"method": "docs/methods/no_such_note_anywhere.md"}}
        self.assertIsNone(M._terms(w, "a_table_with_a_lost_note", [])["method"])
        self.assertIsNone(M._terms(w, "a_table_nobody_wrote_up", [])["method"])

    def test_the_method_note_of_the_connector_says_so(self):
        with open(os.path.join(ROOT, "connector", "METHOD.md"), encoding="utf-8") as f:
            self.assertIn("**Method.**", f.read())


if __name__ == "__main__":
    unittest.main()
