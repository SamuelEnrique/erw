"""Session 30066 (row C990-55 of the launch audit): a summary in the policy monitor says which document it is of when that is not
the newest, and a day that was ahead when the document was written and is behind today carries "(passed)"."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

JS = r"""
import('./site/lib/policymonitor.ts').then(async (M) => {
  const fs = await import('node:fs');
  const say = (t, w = '2026-06-24', now = '2026-12-22') => M.sayPassed(t, w, now);
  const rows = JSON.parse(fs.readFileSync('site/data/policy/monitor.json', 'utf-8')).rows;
  const drawn = rows.map((r) => [r, M.summaryOf(r, '2026-12-22')]).filter(([, s]) => s);
  // no drawn summary of a document holds an ISO day between the document and today that is not marked, but for a start or a span
  const bare = drawn.filter(([r, s]) => r.plain_doc && !r.impact && [...s.text.matchAll(/(?:by|until|due) (\d{4}-\d\d-\d\d)(?! \(passed\))/g)].some((m) => m[1] > r.plain_doc.date && m[1] < '2026-12-22'));
  console.log(JSON.stringify({
    said: [say('Comments are due by August 5, 2026, and sessions run July 21 to July 30, 2026.'), say('open until Aug. 21.'), say('has until 2026-11-05 to file.'), say('comment until 2026-10-05.'),
      say('comment until April 20.', '2026-03-01'), say('hearing requests by January 4, 2027.'), say('a rule effective July 1, 2026.'), say('its March 24, 2026 filing.'),
      say('comment until January 9.', '2026-12-10')],
    bare: bare.length, drawn: drawn.length,
    older: drawn.filter(([r, s]) => r.plain_doc && !r.impact && r.plain_doc.date < r.date && !s.of).length,
    same: drawn.filter(([r, s]) => r.plain_doc && !r.impact && r.plain_doc.date === r.date && s.of).length,
    of: M.summaryOf({ date: '2026-12-18', plain: 'Comment until 2026-07-08.', plain_doc: { event_id: 'x:1', date: '2026-06-24', newest: false }, history: ['2026-06-24 application filed x:1', '2026-12-18 order issued x:2'] }, '2026-12-22'),
  }));
});
"""


class PassedDays(unittest.TestCase):
    def test_the_words(self):
        exe = shutil.which("node")
        if not exe:
            self.skipTest("node is not here")
        try:
            r = subprocess.run([exe, "--no-warnings", "-e", JS], capture_output=True, text=True, encoding="utf-8", timeout=60, cwd=ROOT)
        except OSError:
            self.skipTest("node did not start")
        if "ERR_MODULE_NOT_FOUND" in r.stderr or "ERR_UNKNOWN_FILE_EXTENSION" in r.stderr:
            self.skipTest("this node reads no TypeScript alone")
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(d["said"], [
            "Comments are due by August 5, 2026 (passed), and sessions run July 21 to July 30, 2026 (passed).", "open until Aug. 21 (passed).", "has until 2026-11-05 (passed) to file.",
            "comment until 2026-10-05 (passed).", "comment until April 20 (passed).", "hearing requests by January 4, 2027.", "a rule effective July 1, 2026.",
            "its March 24, 2026 filing.", "comment until January 9."])
        self.assertEqual((d["bare"], d["older"], d["same"]), (0, 0, 0))
        self.assertGreater(d["drawn"], 200)
        self.assertEqual(d["of"], {"of": "From the application of 24 June 2026: ", "text": "Comment until 2026-07-08 (passed)."})

    def test_the_page_draws_it(self):
        with open(os.path.join(ROOT, "site", "app", "policy", "MonitorView.tsx"), encoding="utf-8") as f:
            v = f.read()
        self.assertEqual(v.count("{sum!.of}{sum!.text}"), 2)
        self.assertNotIn(">{r.plain}<", v)


if __name__ == "__main__":
    unittest.main()
