"""Session 11802 (chain 790, part B): the newsletters and the scheduled model steps are switched off by one named line each
(warehouse/config/switches.env), read by warehouse/run_daily.sh, warehouse/health.py and .github/workflows/roundup.yml."""

import contextlib
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse"))
import health  # noqa: E402
import switches  # noqa: E402


def text(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Switches(unittest.TestCase):
    def file(self, words):
        fd, p = tempfile.mkstemp(suffix=".env")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(words)
        self.addCleanup(os.remove, p)
        return p

    def test_one_line_turns_it_on(self):
        p = self.file("# a note\nNEWSLETTERS=off\nMODEL_STEPS=off\n")
        self.assertFalse(switches.is_on("NEWSLETTERS", p))
        p = self.file("# a note\nNEWSLETTERS=on\nMODEL_STEPS=off\n")
        self.assertTrue(switches.is_on("NEWSLETTERS", p))
        self.assertFalse(switches.is_on("MODEL_STEPS", p))

    def test_a_lost_line_or_file_is_off(self):
        self.assertFalse(switches.is_on("NEWSLETTERS", self.file("# nothing\n")))
        self.assertFalse(switches.is_on("NEWSLETTERS", os.path.join(tempfile.gettempdir(), "no_such_switches.env")))
        self.assertFalse(switches.is_on("NEWSLETTERS", self.file("NEWSLETTERS=yes\n")))

    def test_the_file_names_both_switches(self):
        self.assertEqual(sorted(switches.read()), ["MODEL_STEPS", "NEWSLETTERS"])

    def test_exit_codes(self):
        for state, code in (("on", 0), ("off", 75)):
            p = self.file(f"NEWSLETTERS={state}\n")
            keep = switches.FILE
            try:
                switches.is_on.__defaults__ = (p,)
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(switches.main(["NEWSLETTERS"]), code)
            finally:
                switches.is_on.__defaults__ = (keep,)


class ModelSteps(unittest.TestCase):
    def test_off_is_a_recorded_skip_and_on_is_none(self):
        rows = []
        with contextlib.redirect_stdout(io.StringIO()):
            why = health.model_steps_off("news_score", rec=lambda *a: rows.append(a), is_on=lambda name: False)
            self.assertIn("until the owner approves an amount; news_score not run", why)
            self.assertEqual(rows[0][:2], ("news_score", "skipped"))
            self.assertIsNone(health.model_steps_off("news_score", rec=lambda *a: rows.append(a), is_on=lambda name: True))
        self.assertEqual(len(rows), 1)

    def test_the_budget_command_asks_first(self):
        src = text("warehouse", "health.py")
        cmd = src[src.index('if a.cmd == "budget":'):]
        self.assertLess(cmd.index("model_steps_off("), cmd.index("budget(a.step"))

    def test_every_model_step_of_the_daily_run_asks_the_budget(self):
        src = text("warehouse", "run_daily.sh")
        body = src[src.index("model_step() {"):src.index("run_other() {")]
        self.assertIn("health.py budget --step", body)
        for line in src.splitlines():
            if not line.startswith("#") and ("warehouse/news/score.py" in line or "warehouse/policy/score.py" in line
                                             or "warehouse/policy/reads.py" in line or "warehouse/deals/extract.py" in line
                                             or "warehouse/datacenters/extract.py" in line or "warehouse/news/funfact.py" in line):
                self.assertIn("model_step", line, line)


class Newsletters(unittest.TestCase):
    def test_the_daily_run_writes_and_sends_no_digest_while_off(self):
        src = text("warehouse", "run_daily.sh")
        on = src.index('if [ "$newsletters" = "on" ]; then')
        self.assertLess(src.index("warehouse/switches.py NEWSLETTERS"), on)
        for step in ("warehouse/news/funfact.py\n", "warehouse/news/brief.py\n"):
            self.assertLess(on, src.index(step))
        self.assertLess(on, src.index('if [ "$newsletters" != "on" ]; then\n  echo "news_email: skipped'))
        self.assertIn('[ "$newsletters" = "on" ] && model_step news_digest_shadow', src)
        self.assertIn("daily_chart.py --section", src)

    def test_the_roundup_workflow_writes_and_sends_nothing_while_off(self):
        src = text(".github", "workflows", "roundup.yml")
        self.assertIn("if ! python warehouse/switches.py NEWSLETTERS; then echo 'the Roundup is not written'; elif", src)
        self.assertIn("if: steps.commit.outcome == 'success' && steps.newsletters.outputs.state == 'on'", src)


if __name__ == "__main__":
    unittest.main()
