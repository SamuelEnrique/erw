"""Sessions 30088 and 30089: the value check reads an hour the 48-hour network file has just dropped from its stored row, reads the
file once more for an hour newer than its copy holds, and leaves an hour missing inside the file's span missing."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "site" / "scripts"

NODE = """
import { netHour, readAgain } from "./net-hour.mjs";
const recent = { "2026-12-21T07:00:00Z": 3, "2026-12-21T05:00:00Z": 1 };
const asked = [], newer = { ...recent, "2026-12-21T08:00:00Z": 95019 };
let waits = 0, reads = 0, clock = 1_000_000;
const again = readAgain(async () => { reads++; return newer; }, async () => { waits++; }, () => clock);
const stored = async (h) => { asked.push(h); return h === "2026-12-21T04:00:00Z" ? 49575 : undefined; };
const out = {
  held: await netHour(recent, "2026-12-21T05:00:00Z", stored),
  gap: await netHour(recent, "2026-12-21T06:00:00Z", stored, again) ?? null,
  later: await netHour(recent, "2026-12-21T08:00:00Z", stored, again),
  never: await netHour(recent, "2026-12-21T09:00:00Z", stored, again) ?? null,
  none: await netHour(undefined, "2026-12-21T04:00:00Z", stored) ?? null,
  dropped: await netHour(recent, "2026-12-21T04:00:00Z", stored),
  unknown: await netHour(recent, "2026-12-20T04:00:00Z", stored) ?? null,
  asked, once: [waits, reads],
};
clock += 600_001;
await again();
out.twice = [waits, reads];
console.log(JSON.stringify(out));
"""


class NetHour(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_only_a_dropped_hour_is_read_from_the_stored_row(self):
        r = subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=SCRIPTS, capture_output=True, text=True,
                           encoding="utf-8", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), {
            "held": 1, "gap": None, "later": 95019, "never": None, "none": None, "once": [1, 1], "twice": [2, 2], "dropped": 49575, "unknown": None,
            "asked": ["2026-12-21T04:00:00Z", "2026-12-20T04:00:00Z"]})

    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_a_page_may_hold_the_build_the_run_began_with_and_no_other_figure(self):
        code = """
import { fromNetFile, netFigure } from "./net-hour.mjs";
let asked = 0;
const first = async () => { asked++; return 310; };
console.log(JSON.stringify({
  now: await netFigure("311", 311, first), none: asked,
  start: await netFigure("310", 311, first), other: await netFigure("312", 311, first), empty: await netFigure("", 311, async () => 0),
  gone: await netFigure("310", undefined, first), never: (await netFigure("310", undefined, async () => undefined)).atStart,
  keys: ["net|tie|SWPP|AECI|h", "netsnap|PJM|demand_mw|h", "calc|pct|net~import~SWPP~h|series~x", "series|eia930_all_demand|net_x|h", "calc|diff|series~planet~x|y"].map(fromNetFile),
}));
"""
        r = subprocess.run(["node", "--input-type=module", "-e", code], cwd=SCRIPTS, capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), {
            "now": {"t": 311, "atStart": False}, "none": 0, "start": {"t": 310, "atStart": True}, "other": {"t": 311, "atStart": False},
            "empty": {"t": 311, "atStart": False}, "gone": {"t": 310, "atStart": True}, "never": False,
            "keys": [True, True, True, False, False]})

    def test_the_check_uses_it(self):
        cv = (SCRIPTS / "check-values.mjs").read_text(encoding="utf-8")
        self.assertIn('import { fromNetFile, netFigure, netHour, readAgain } from "./net-hour.mjs";', cv)
        self.assertIn("netFirst = await netFile()", cv)
        self.assertIn("finally { netFixed = null; }", cv)
        self.assertIn("return netHour(recentOf(await netFile()), p[3]", cv)
        self.assertIn("async () => (netFixed ? undefined : recentOf(await netFileAgain()))", cv)


if __name__ == "__main__":
    unittest.main()
