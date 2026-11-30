"""Session 11806 (chain 790, part G): /cost-of-power opened in more than two seconds because the flexible load's rule sorted 720
prices for each of 4,000 days at every request. The k-th dearest is read in one pass; every figure is the same
(site/scripts/test-kth-dearest.mjs compares 11,384 of them)."""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class KthDearest(unittest.TestCase):
    def test_the_same_figures(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not on this machine")
        p = subprocess.run([node, "--experimental-strip-types", "--no-warnings", "scripts/test-kth-dearest.mjs"],
                           cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=120)
        if "bad option" in p.stderr:
            self.skipTest("this node does not read TypeScript")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("0 different", p.stdout)

    def test_the_rule_reads_it(self):
        with open(os.path.join(ROOT, "site", "lib", "datacenter.ts"), encoding="utf-8") as f:
            self.assertIn("out.push(kthDearest(prior, k));", f.read())


if __name__ == "__main__":
    unittest.main()
