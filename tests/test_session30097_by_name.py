"""Session 30097: every test the scheduled scripts run by name can be imported that way.

Energy Research Warehouse (ERW). GitHub's daily run of 24 December 2026 put the price board back because
tests.test_session132, run by name from the root, did not find tests/open_pages.py. tests/__init__.py puts the folder on
the path; this test imports each module the scripts name, in a new interpreter, as they do.
"""
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS = ("run_daily.sh", "run_data_machine.sh", "run_monthly.sh")


def named():
    found = set()
    for s in SCRIPTS:
        with open(os.path.join(ROOT, "warehouse", s), encoding="utf-8") as f:
            for line in f:
                if not line.lstrip().startswith("#"):
                    found.update(re.findall(r"\btests\.(test_\w+)", line))
    return sorted(found)


class ByName(unittest.TestCase):
    def test_the_scripts_name_tests_that_exist(self):
        names = named()
        self.assertGreater(len(names), 20)
        self.assertIn("test_session132", names)
        self.assertEqual([n for n in names if not os.path.isfile(os.path.join(ROOT, "tests", n + ".py"))], [])

    def test_each_is_imported_by_name_from_the_root(self):
        code = ("import importlib, sys, unittest\nbad = []\nfor n in sys.argv[1:]:\n    try:\n        importlib.import_module('tests.' + n)\n"
                "    except unittest.SkipTest:\n        pass\n    except Exception as e:\n        bad.append(f'{n}: {type(e).__name__}: {e}')\n"
                "print('\\n'.join(bad))\nsys.exit(bool(bad))\n")
        env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}   # the scripts set none for these
        r = subprocess.run([sys.executable, "-c", code, *named()], cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
