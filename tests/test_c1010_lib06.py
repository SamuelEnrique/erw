"""Chain 1010, item LIB-06 (session 49101): CITATION.cff cites what the DOI names, and the hover on /data no longer
says nothing is released.

Energy Research Warehouse (ERW). CITATION.cff gave the DOI 10.57761/4f55-6d55 with "version: v1.1" and the title of
the whole warehouse, and its abstract said the released record holds every table whose license allows it. The DOI's
own record says otherwise: version 1.0, one table, the hourly demand of the seven US ISOs' balancing authorities for
2019 to 2025 (exports/redivis-starter). v1.1, the first full release, is staged in the draft and not released. And
the hover "how to cite a table" on /data said of the two Redivis datasets "Neither is released": one table is.

The file is compared here with a committed copy of the DOI's record (docs/redivis/doi_record.json, as the registrar
served it on 29 December 2026). No network.

    python -m unittest tests.test_c1010_lib06 -v
"""

import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TITLE = "Hourly demand of the seven US ISOs, 2019 to 2025 (ERW starter table)"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def field(text, key):
    m = re.search(rf'^{key}: "?(.*?)"?$', text, re.M)
    return m.group(1) if m else None


class TheCitationFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cff = src("CITATION.cff")
        cls.doi = json.loads(src("docs", "redivis", "doi_record.json"))["record"]

    def test_the_doi_is_the_records(self):
        self.assertEqual(field(self.cff, "doi"), self.doi["doi"])
        self.assertEqual(self.doi["state"], "findable")
        self.assertEqual(self.doi["publisher"], "Redivis")

    def test_the_version_is_the_one_the_doi_names(self):
        self.assertEqual(field(self.cff, "version"), "v" + self.doi["version"])
        self.assertEqual(field(self.cff, "version"), "v1.0")
        ref = next(i["identifier"] for i in self.doi["identifiers"] if i["identifierType"] == "redivis_reference")
        self.assertTrue(ref.endswith(":" + field(self.cff, "version").replace(".", "_")), ref)

    def test_the_title_names_the_one_table(self):
        self.assertEqual(field(self.cff, "title"), TITLE)
        self.assertIn("1 tables", self.doi["sizes"])
        cover = next(d["date"] for d in self.doi["dates"] if d["dateType"] == "Coverage")
        first, last = (x[:4] for x in cover.split("/"))
        self.assertIn(f"{first} to {last}", TITLE)

    def test_the_rows_named_are_the_records_and_the_starter_tables(self):
        records = next(int(s.split()[0]) for s in self.doi["sizes"] if s.endswith(" records"))
        self.assertIn(f"{records:,} rows", self.cff)
        self.assertIn(f"{records:,} rows", src("exports", "redivis-starter", "README.md"))

    def test_the_address_is_the_records(self):
        self.assertEqual(field(self.cff, "url"), self.doi["url"])
        self.assertEqual(self.doi["url"].split("?")[1], "v=" + self.doi["version"])

    def test_it_no_longer_says_the_release_holds_every_table(self):
        self.assertNotIn("The released record holds every table", self.cff)
        self.assertNotIn("v1.1", self.cff.replace("v1.1, the first full release, is staged", ""))
        self.assertIn("citable record", self.cff)                      # the words are left as they were
        self.assertIn("The live, citable record of the US energy system", self.cff)

    def test_the_copy_says_where_it_came_from_and_names_no_person(self):
        whole = json.loads(src("docs", "redivis", "doi_record.json"))
        self.assertEqual(whole["_source"], "https://api.datacite.org/dois/10.57761/4f55-6d55")
        self.assertRegex(whole["_retrieved"], r"^2026-12-29T\d\d:\d\d:\d\dZ$")
        self.assertNotIn("contributors", whole["record"])
        self.assertNotIn("xml", whole["record"])
        self.assertTrue(all(c["nameType"] == "Organizational" for c in whole["record"]["creators"]))


class TheHoverOnTheDataPage(unittest.TestCase):
    def test_one_table_is_released(self):
        page = src("site", "app", "data", "page.tsx")
        tip = page[page.index('<Tip label="how to cite a table" id="data-cite">'):]
        tip = tip[:tip.index("</Tip>")]
        self.assertNotIn("Neither is released", tip)
        self.assertIn("has one released version, v1.0, which holds one table", tip)
        self.assertIn("10.57761/4f55-6d55", tip)
        self.assertIn("so a citation names the dataset the table was read from", tip)   # what the hover had


if __name__ == "__main__":
    unittest.main()
