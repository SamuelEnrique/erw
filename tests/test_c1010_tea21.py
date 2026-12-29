"""Chain 1010, item TEA-21 (session 49101): "What is under the ground and in the wind", the map's box.

Energy Research Warehouse (ERW). The set called the main part of every layer "the contiguous states". The sun's layers
cover a box of longitude and latitude around the contiguous states, and the source's values for the parts of Canada and
Mexico inside the box are kept (each layer's extent in site/data/resources/manifest.json says so). The lowest and the
highest value of that part need not lie in the United States.

Now the main part of a layer whose extent names Canada and Mexico is called "the map's box, which holds parts of Canada
and Mexico"; a layer whose extent does not is still "the contiguous states". The name is worked out from the layer's
extent, not typed per layer.

    python -m unittest tests.test_c1010_tea21 -v
"""

import json
import os
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BOX = "the map's box, which holds parts of Canada and Mexico"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA21(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = src("site", "lib", "problemsets", "under-the-ground-and-in-the-wind.ts")
        cls.layers = {x["id"]: x for x in json.loads(src("site", "data", "resources", "manifest.json"))["layers"]}

    def test_the_words(self):
        self.assertIn('const mainPart = (id: string) => (/Canada and Mexico/.test(L(id).extent ?? "") ? "' + BOX + '" : "the contiguous states");', self.t)
        self.assertIn('path: ["legend", end], where: mainPart(id) };', self.t)
        self.assertIn("const parts = (id: string) => [mainPart(id), ...", self.t)
        self.assertIn('holds a legend for ${mainPart("solar_ghi")}, and one for each of its other extents:', self.t)

    def test_the_suns_layers_hold_parts_of_canada_and_mexico(self):
        for lid in ("solar_ghi", "solar_dni"):
            self.assertIn("the parts of Canada and Mexico inside the box", self.layers[lid]["extent"], lid)
        # and the wind's does not, so it keeps its name
        self.assertNotIn("Canada and Mexico", self.layers["wind_speed_100m"]["extent"])

    def test_the_decision_says_the_same(self):
        for text in (src("site", "app", "learn", "problems", "Decisions.tsx"), src("docs", "methods", "problem_sets.md")):
            self.assertIn("the map's box around them, which holds parts of Canada and Mexico", text)

    def test_no_em_dash(self):
        self.assertNotIn(chr(0x2014), self.t)


if __name__ == "__main__":
    unittest.main()
