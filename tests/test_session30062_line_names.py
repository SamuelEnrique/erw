"""Session 30062 (the launch audit's line on /map?tab=queues): the names at the ends of two lines that end together stand apart."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class LineNames(unittest.TestCase):
    def test_the_names_stand_apart(self):
        exe = shutil.which("node")
        if not exe:
            self.skipTest("node is not here")
        with open(os.path.join(ROOT, "site", "components", "tool", "SeriesChart.tsx"), encoding="utf-8") as f:
            s = f.read().replace("\r\n", "\n")
        self.assertIn("y={nameY[k] ?? last[1] - 4}", s)
        body = re.search(r"export function spread\(.*?\n\}", s, re.S).group(0)
        body = body.replace("export function spread(ys: (number | null)[], gap = 13): (number | null)[]", "function spread(ys, gap = 13)").replace("]!", "]")
        cases = [[189, 193], [100, 193], [193, 193, 190], [None, 50], [180, None, 185]]
        r = subprocess.run([exe, "-e", body + f"\nconsole.log(JSON.stringify({json.dumps(cases)}.map((c) => spread(c))))"], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), [[180, 193], [100, 193], [193, 180, 167], [None, 50], [172, None, 185]])


if __name__ == "__main__":
    unittest.main()
