"""Session 30087 (chain 970): scripts/suite_gate.py passes --jobs to the batch runner, and GitHub's merge gate uses it with room in its time."""
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import suite_gate as sg  # noqa: E402


class Jobs(unittest.TestCase):
    def argv(self, **kw):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(sg.subprocess, "run") as run:
            run.return_value = mock.Mock(returncode=0)
            sg.run_suite(d, os.path.join(d, "x.out"), **kw)
            return run.call_args[0][0]

    def test_the_command(self):
        self.assertEqual(self.argv(batch=40, jobs=4)[2:], ["--batch", "40", "--jobs", "4"])
        self.assertEqual(self.argv(batch=40)[2:], ["--batch", "40"])
        self.assertIn("discover", self.argv(jobs=4))          # without batches, one process as before

    def test_a_small_suite_really_run(self):
        """Three modules, one failing: the same verdict with batches at once, and the failing test named."""
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "tests"))
            for i, body in enumerate(("self.assertTrue(True)", "self.fail('no')", "self.assertTrue(True)")):
                with open(os.path.join(d, "tests", f"test_m{i}.py"), "w", encoding="utf-8") as f:
                    f.write(f"import unittest\n\n\nclass T(unittest.TestCase):\n    def test_x(self):\n        {body}\n")
            code, lines = sg.run_suite(d, os.path.join(d, "x.out"), batch=1, jobs=3, timeout=120)
            self.assertNotEqual(code, 0)
            self.assertEqual(sg.verdict(lines), (3, "FAILED"))
            self.assertEqual([n for _, n in sg.failing(lines)], ["test_m1.T.test_x"])

    def test_the_workflow(self):
        with open(os.path.join(ROOT, ".github", "workflows", "code-branch.yml"), encoding="utf-8") as f:
            wf = f.read()
        self.assertEqual(re.findall(r"suite_gate\.py ([^\n]*)", wf.split("jobs:", 1)[1]).count('--batch 40 --jobs 4 --summary "$GITHUB_STEP_SUMMARY"'), 2)
        self.assertEqual(set(re.findall(r"timeout-minutes: (\d+)", wf)), {"75"})


if __name__ == "__main__":
    unittest.main()
