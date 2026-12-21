"""Session 30004 (chain 970): the data machine's run does its maths on one thread, set before its first step, and a fit of
the forecast's size gives the same coefficients, to the last bit, as on the library's own number of threads."""

import os
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIT = ("import hashlib, numpy as np\n"
       "g = np.random.default_rng(1)\nX = g.normal(size=(730, 18))\nX[:, 0] = 1\nY = X @ g.normal(size=18) + g.normal(size=730)\n"
       "h = hashlib.sha256()\n"
       "for c in range(40):\n    h.update(np.linalg.lstsq(X[c:], Y[c:], rcond=None)[0].tobytes())\n"
       "print(h.hexdigest())\n")


class OneThread(unittest.TestCase):
    def test_the_run_sets_it_before_its_first_step(self):
        with open(os.path.join(ROOT, "warehouse", "run_data_machine.sh"), encoding="utf-8") as f:
            text = f.read()
        at = text.index('export OPENBLAS_NUM_THREADS="${OPENBLAS_NUM_THREADS:-1}"')
        self.assertLess(at, text.index('\nsoft_step dm_predict "$PYTHON"'))
        self.assertLess(at, text.index('"$PYTHON" '))      # no python has started before it

    def test_a_fit_is_the_same_on_one_thread_and_on_four(self):
        got = {subprocess.run([sys.executable, "-c", FIT], env=dict(os.environ, OPENBLAS_NUM_THREADS=n, OMP_NUM_THREADS=n),
                              capture_output=True, text=True, check=True).stdout for n in ("1", "4")}
        self.assertEqual(len(got), 1)


if __name__ == "__main__":
    unittest.main()
