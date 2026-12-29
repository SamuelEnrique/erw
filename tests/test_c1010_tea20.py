"""Chain 1010, item TEA-20 (session 49101): "What is under the ground and in the wind", the geothermal total counts
what is already built.

Energy Research Warehouse (ERW). Question 4 adds the estimated output of the identified hydrothermal systems and closed
with "MWe is megawatts of electricity a resource is estimated to support, not a plant that exists". The identified
systems include the fields that already had power plants when the assessment was made (The Geysers is a row of the
layer), so part of the total is plants that exist.

Now the closing sentence says: "It counts what is already built: more than 2,500 of the 9,057 MW were plants in use when
this was made." Both figures are the publisher's (USGS Fact Sheet 2008-3082), typed, with the link in the method note; a
step names the fact sheet and sets the layer's own sum beside its total.

    python -m unittest tests.test_c1010_tea20 -v
"""

import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA20(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t = src("site", "lib", "problemsets", "under-the-ground-and-in-the-wind.ts")
        cls.t = t
        cls.r4 = t[t.index("// ---------------------------------------------------------------- r4"):t.index("// ---------------------------------------------------------------- r5")]

    def test_the_sentence(self):
        self.assertIn("It counts what is already built: more than 2,500 of the 9,057 MW were plants in use when this was made.", self.r4)
        self.assertNotIn("not a plant that exists", self.t)
        self.assertIn("it says what could be built, and much of it may never be.`", self.r4)       # what the sentence had, kept

    def test_the_publishers_figures_carry_their_source(self):
        self.assertIn("USGS's fact sheet of the 2008 assessment (Fact Sheet 2008-3082) gives 9,057 MWe for the identified systems", self.r4)
        self.assertIn('The layer\'s rows, a data file dated 2010, add to ", gt, "."]', self.r4)
        row = next(ln for ln in src("docs", "methods", "problem_sets.md").split("\n") if ln.startswith("| What is under the ground and in the wind |"))
        self.assertIn("https://pubs.usgs.gov/fs/2008/3082/", row)
        self.assertIn("more than 2,500 MWe", row)

    def test_the_layer_is_that_assessment_and_holds_a_field_with_plants(self):
        m = json.loads(src("site", "data", "resources", "manifest.json"))
        layer = next(x for x in m["layers"] if x["id"] == "geothermal_hydrothermal_sites")
        self.assertIn("USGS Fact Sheet 2008-3082", layer["vintage"])
        self.assertAlmostEqual(layer["total_mwe_mean"], 9060.8, places=1)                # the file's own sum, beside the fact sheet's 9,057
        rows = json.loads(src("site", "data", "resources", "layers", "geothermal_hydrothermal_sites.json"))["rows"]
        self.assertTrue(any("Geysers" in str(r) for r in rows))

    def test_it_is_drawn(self):
        self.assertIn("Why it matters: {q.why}", src("site", "app", "learn", "problems", "[slug]", "page.tsx"))
        self.assertNotIn(chr(0x2014), self.t)


if __name__ == "__main__":
    unittest.main()
