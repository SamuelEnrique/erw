"""Session 30029 (chain 970, rows C990-1 and C990-45): the stacked time chart where a layer goes below zero, and its axis.

"Other" in the hourly mix is below zero whenever batteries charge. Each layer was drawn from the top of the layer named
before it, so that one was filled from the top of the stack down past zero, over the others. The axis of a monthly mix
since 2001 carried 25 marks.
"""

import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def run(js):
    r = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", js],
                       cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise AssertionError(r.stderr[:800])
    return json.loads(r.stdout)


@unittest.skipUnless(shutil.which("node"), "node is needed")
class Stacking(unittest.TestCase):
    def test_a_layer_starts_from_its_own_side_of_zero(self):
        o = run('import { stackLayers } from "./lib/stacking.ts"; console.log(JSON.stringify(stackLayers([[10, 10, null], [-3, 4, 2], [5, 5, 5], [-1, 0, 1]])));')
        self.assertEqual(o["stacked"], [[10, 10, None], [-3, 14, 2], [15, 19, 7], [-4, 19, 8]])
        self.assertEqual(o["above"], [[0, 0, 0], [10, 10, 0], [10, 14, 2], [15, 19, 7]])
        self.assertEqual(o["under"], [[0, 0, 0], [0, 0, 0], [-3, 0, 0], [-3, 0, 0]])

    def test_an_axis_has_five_steps_or_fewer(self):
        spans = [0.03, 0.4, 7, 480, 9_999, 48e6, 51e6, 480e6, 5e9, 7.3e12]
        steps = run('import { niceStep } from "./lib/stacking.ts"; console.log(JSON.stringify(%s.map(niceStep)));' % json.dumps(spans))
        for span, step in zip(spans, steps):
            self.assertLessEqual(span / step, 5.000001, span)
            self.assertGreater(span / step, 1.6, span)
        self.assertEqual(steps[spans.index(480e6)], 100e6)

    def test_the_chart_draws_a_layer_that_changes_sign_as_two_areas(self):
        with open(os.path.join(ROOT, "site", "components", "TimeChart.tsx"), encoding="utf-8") as f:
            s = f.read()
        self.assertIn("stackLayers(", s)
        self.assertIn("part(above[k], (i) => !neg(i))", s)
        self.assertIn("part(under[k], neg)", s)
        self.assertNotIn("stacked[k - 1]", s)


if __name__ == "__main__":
    unittest.main()
