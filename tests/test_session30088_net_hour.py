"""Session 30088: the value check reads an hour the 48-hour network file has just dropped from its stored row, and no other hour."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "site" / "scripts"

NODE = """
import { netHour } from "./net-hour.mjs";
const recent = { "2026-12-21T07:00:00Z": 3, "2026-12-21T05:00:00Z": 1 };
const asked = [];
const stored = async (h) => { asked.push(h); return h === "2026-12-21T04:00:00Z" ? 49575 : undefined; };
const out = {
  held: await netHour(recent, "2026-12-21T05:00:00Z", stored),
  gap: await netHour(recent, "2026-12-21T06:00:00Z", stored) ?? null,
  later: await netHour(recent, "2026-12-21T08:00:00Z", stored) ?? null,
  none: await netHour(undefined, "2026-12-21T04:00:00Z", stored) ?? null,
  dropped: await netHour(recent, "2026-12-21T04:00:00Z", stored),
  unknown: await netHour(recent, "2026-12-20T04:00:00Z", stored) ?? null,
  asked,
};
console.log(JSON.stringify(out));
"""


class NetHour(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_only_a_dropped_hour_is_read_from_the_stored_row(self):
        r = subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=SCRIPTS, capture_output=True, text=True,
                           encoding="utf-8", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), {
            "held": 1, "gap": None, "later": None, "none": None, "dropped": 49575, "unknown": None,
            "asked": ["2026-12-21T04:00:00Z", "2026-12-20T04:00:00Z"]})

    def test_the_check_uses_it(self):
        cv = (SCRIPTS / "check-values.mjs").read_text(encoding="utf-8")
        self.assertIn('import { netHour } from "./net-hour.mjs";', cv)
        self.assertIn("return netHour(recent, p[3]", cv)


if __name__ == "__main__":
    unittest.main()
