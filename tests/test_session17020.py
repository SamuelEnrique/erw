"""Chain 870, session 17020 (Samuel's part C of 11 December 2026): /internal/ask's "Today" and "This month" lines print
the public figures that decide whether Ask answers, summed as site_ask_admit sums them (migration 035: every step but
site_ask_eval); the evaluation's spend stands on a line of its own against its own ceiling.

On 11 December at 18:15 UTC the page printed "Today, 2026-12-11 3.6337 3.00 reached: not answering" while the public day
stood at USD 0.00 and Ask answered: the evaluation's rows were added to the public figures.
"""

import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TestInternalAskDeciding(unittest.TestCase):
    def test_the_page_sums_as_the_admission_check(self):
        p = src("site", "app", "internal", "ask", "page.tsx")
        self.assertIn("const d = deciding(s.days, s.today);", p)
        self.assertIn('data-n="eval-today"', p)
        self.assertIn("site_ask_admit", p)
        # the old sum of every step is gone
        self.assertNotIn("sum(s.days.filter((r) => r.day === s.today))", p)
        lib = src("site", "lib", "askspend.ts")
        self.assertIn('export const EVAL_STEP = "site_ask_eval";', lib)
        self.assertIn('export const EVAL_STEP = "site_ask_eval";', src("site", "lib", "chat", "limits.ts"))
        mig = src("warehouse", "supabase", "migrations", "035_ask_eval_step.sql")
        self.assertIn("step <> 'site_ask_eval'", mig)

    def test_the_page_keeps_its_guards(self):
        p = src("site", "app", "internal", "ask", "page.tsx")
        self.assertIn("if (want.length < 24 || (token !== want && !(await internalOk((await cookies()).get(COOKIE)?.value)))) notFound();", p)
        self.assertIn('rpc<Spend>("internal_ask_spend", { p_token: want })', p)

    def test_no_dash_in_what_the_session_wrote(self):
        for p in (("site", "lib", "askspend.ts"), ("site", "scripts", "test-askspend.mjs"), ("site", "app", "internal", "ask", "page.tsx"),
                  ("tests", "test_session17020.py")):
            t = src(*p)
            self.assertNotIn(chr(0x2014), t, p)
            self.assertNotIn(chr(0x2013), t, p)

    @unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or site/node_modules not here")
    def test_the_cases(self):
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "scripts/test-askspend.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
