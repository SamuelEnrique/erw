"""Session 30073 (chain 970): the release list of /supply says a report due on a holiday may move, instead of promising the CFTC's report for
Christmas Day. The site's own rule, run in node; skipped where node is not here. No page and no table is read."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
SCRIPT = """
const s = await import('./lib/supply.ts');
const cot = { weekday: 4, time: '15:30', exceptions: [], next: '', moved: null };
const gas = { weekday: 3, time: '10:30', exceptions: [{ date: '2026-12-23', time: '12:00', holiday: 'Christmas Day' }], next: '', moved: null };
const at = (r, t) => { const n = s.nextRelease(r, t); return [n.next, s.onHoliday(n)]; };
console.log(JSON.stringify([at(cot, '2026-12-22T21:00'), at(cot, '2026-12-28T09:00'), at(cot, '2027-01-04T09:00'), at(cot, '2026-11-23T09:00'), at(gas, '2026-12-22T21:00')]));
"""


class TheReleaseList(unittest.TestCase):
    def test_a_standing_day_on_a_holiday_is_marked_and_no_other(self):
        if not shutil.which("node"):
            self.skipTest("node is not here")
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", SCRIPT], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        self.assertEqual(json.loads(r.stdout.strip().splitlines()[-1]), [
            ["2026-12-25T15:30", "Christmas Day"], ["2027-01-01T15:30", "New Year's Day"], ["2027-01-08T15:30", None],
            ["2026-11-27T15:30", "the day after Thanksgiving"],
            ["2026-12-23T12:00", None]])  # the publisher named the moved day itself

    def test_the_page_says_so(self):
        with open(os.path.join(SITE, "app", "supply", "page.tsx"), encoding="utf-8") as f:
            page = f.read()
        self.assertIn("a holiday, may move", page)
        self.assertIn("const off = onHoliday(n);", page)


if __name__ == "__main__":
    unittest.main()
