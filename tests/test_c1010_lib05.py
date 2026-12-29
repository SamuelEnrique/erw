"""Chain 1010, item LIB-05 (session 49101): the starter table's README says which California hours stand an hour late.

Energy Research Warehouse (ERW). exports/redivis-starter holds the one table of the released Redivis version: EIA-930
hourly demand of the seven ISOs, 2019 to 2025, with EIA's stamps as published. For California (ba = CISO) the demand of
14 June 2022 and of 16 June 2022 to 2 December 2025 (Pacific days) stands one hour late in EIA's file: set beside the
California ISO's own hourly load on 29 December 2026, one hour late was the best match on 14 June 2022 and on 1,262 of
the 1,265 days scored in the span, and no shift on every day scored after it. The README did not say so, and a reader
who takes the peak hour or joins prices by hour is one hour off.

The README now carries the sentence, says nothing in the file is moved, and says how it was checked. The builder
(warehouse/exports/redivis_starter.py) writes the same lines, so a rebuild keeps them. The table is not changed: its
sha256 is the one the README names.

    python -m unittest tests.test_c1010_lib05 -v
"""

import hashlib
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STARTER = os.path.join(ROOT, "exports", "redivis-starter")
SENTENCE = ("California (ba = CISO): demand from 16 June 2022 to 2 December 2025 Pacific, and on 14 June 2022, belongs to "
            "the hour before utc_hour_start.")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheReadme(unittest.TestCase):
    def test_the_sentence(self):
        readme = src("exports", "redivis-starter", "README.md")
        self.assertIn(SENTENCE, readme)
        self.assertIn("## California's hours", readme)
        self.assertLess(readme.index("## Source"), readme.index("## California's hours"))
        self.assertLess(readme.index("## California's hours"), readme.index("## License"))

    def test_it_says_nothing_is_moved_and_how_it_was_checked(self):
        readme = src("exports", "redivis-starter", "README.md")
        part = readme[readme.index("## California's hours"):readme.index("## License")]
        self.assertIn("nothing is moved in the file", part)
        self.assertIn("California ISO's own hourly load", part)
        self.assertRegex(part, r"on [\d,]+ of the [\d,]+ days scored from 16 June 2022 to 2 December 2025")
        self.assertIn("The other six ISOs were not checked this way.", part)
        self.assertNotIn(chr(0x2014), part)

    def test_the_builder_writes_the_same_lines(self):
        import ast
        builder = src("warehouse", "exports", "redivis_starter.py")
        tree = ast.parse(builder)
        lines = next(ast.literal_eval(n.value) for n in tree.body
                     if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CISO_HOURS")
        readme = src("exports", "redivis-starter", "README.md")
        self.assertIn("\n".join(lines), readme)
        self.assertIn(SENTENCE, "\n".join(lines))
        self.assertIn("*CISO_HOURS,", builder)

    def test_the_table_is_the_one_it_was(self):
        path = os.path.join(STARTER, "eia930_iso_hourly_demand_2019_2025.csv")
        if not os.path.isfile(path):
            self.skipTest("the starter table is not in this checkout")
        with open(path, "rb") as f:
            raw = f.read()
        named = re.search(r"sha256 `([0-9a-f]{64})`", src("exports", "redivis-starter", "README.md")).group(1)
        self.assertIn(named, (hashlib.sha256(raw).hexdigest(), hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()))


if __name__ == "__main__":
    unittest.main()
