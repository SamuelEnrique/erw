"""Session 30090: a batch of the suite finds the erw package from the checkout, in a process where the package is not installed."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# run by site after the .pth files, so an editable install's folder is off the path again, as on GitHub's runner
UNINSTALL = "import sys\nsys.path[:] = [p for p in sys.path if not p.replace(chr(92), '/').endswith('package/src')]\n"


class BatchPath(unittest.TestCase):
    def batch(self, body):
        with tempfile.TemporaryDirectory() as tmp:
            tests, hook = Path(tmp) / "t", Path(tmp) / "hook"
            tests.mkdir()
            hook.mkdir()
            (hook / "sitecustomize.py").write_text(UNINSTALL, encoding="utf-8")
            (tests / "test_probe_30090.py").write_text(body, encoding="utf-8")
            code = ("import sys; sys.path.insert(0, 'scripts'); import suite_batches; "
                    f"sys.exit(suite_batches.worker(['test_probe_30090'], {str(tests)!r}))")
            env = {**os.environ, "PYTHONPATH": str(hook)}
            bare = subprocess.run([sys.executable, "-c", "import erw"], cwd=tmp, env=env, capture_output=True, text=True, timeout=60)
            run = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
            return bare, run

    def test_a_batch_imports_erw_where_it_is_not_installed(self):
        bare, run = self.batch("import unittest\nimport erw\n\nclass T(unittest.TestCase):\n    def test_a(self):\n"
                               "        self.assertIn('package', erw.__file__)\n")
        self.assertNotEqual(bare.returncode, 0, "the probe's process still finds an installed erw, so it proves nothing")
        self.assertEqual(run.returncode, 0, run.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
