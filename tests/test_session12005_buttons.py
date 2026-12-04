"""Samuel's ruling of 30 November 2026 (item 9 of docs/reviews/for-samuel-2026-11-30.md): the Digest, Roundup and Email
buttons leave the header while the newsletters are stopped, and the Digest's and the Roundup's pages say "paused". One
line, NEWSLETTERS_PAUSED in site/lib/pages.ts, puts them back; it must agree with warehouse/config/switches.env."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheButtons(unittest.TestCase):
    def test_the_line_agrees_with_the_switch(self):
        off = re.search(r"(?m)^NEWSLETTERS=(\w+)", src("warehouse", "config", "switches.env"))
        paused = re.search(r"export const NEWSLETTERS_PAUSED: boolean = (true|false);", src("site", "lib", "pages.ts"))
        self.assertEqual(paused.group(1) == "true", not off or off.group(1) != "on")

    def test_the_header_draws_them_by_that_line_alone(self):
        self.assertIn("{ASIDE.length && !NEWSLETTERS_PAUSED ? (", src("site", "components", "Nav.tsx"))

    def test_the_two_pages_say_paused(self):
        for page in ("digest", "roundup"):
            self.assertIn(f'data-newsletters-paused="{page}">Paused: no ', src("site", "app", page, "page.tsx"))


if __name__ == "__main__":
    unittest.main()
