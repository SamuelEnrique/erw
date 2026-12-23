"""Session 30077 (chain 970; Samuel's yes of 22 December 2026 to the launch audit's question 9): once the site is open, the menu and the home page's
text name open pages only, and a page returns to both as its line opens; until then nothing changes. The site's own rule run in node on the
site's own menu; skipped where node is not here."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
CODE = """
const { RELEASE } = await import('./lib/release.ts'); const o = await import('./lib/openpages.ts'); const { GROUPS } = await import('./lib/pages.ts');
const M = GROUPS.filter((g) => !g.aside);
const at = () => ({ open: o.siteOpen(), menu: o.namedMenus(M).map((g) => [g.label, g.pages.map((p) => p.href), g.sub ? g.sub.pages.map((p) => p.href) : null]),
  line: o.namedLine('Lead', [['/grid', 'one'], ['/demand', 'two'], ['/curtailment', 'three']]) });
const whole = M.map((g) => [g.label, g.pages.map((p) => p.href), g.sub ? g.sub.pages.map((p) => p.href) : null]);
for (const p of Object.keys(RELEASE)) RELEASE[p] = p.startsWith('/demos') ? 'live' : 'review';
const shut = at(); const go = (...p) => { for (const x of p) RELEASE[x] = 'live'; return at(); };
const one = go('/cost-of-power/battery', '/grid'); const more = go('/demand', '/storage'); const three = go('/curtailment');
console.log(JSON.stringify({ whole, shut, one, more, three }));
"""


class TheMenu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("node"):
            raise unittest.SkipTest("node is not here")
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", CODE], cwd=SITE, capture_output=True,
                           text=True, encoding="utf-8", timeout=60)
        if r.returncode:
            raise AssertionError(r.stderr[-1200:])
        cls.got = json.loads(r.stdout.strip().splitlines()[-1])

    def test_until_the_site_is_open_nothing_changes(self):
        self.assertFalse(self.got["shut"]["open"])
        self.assertEqual(self.got["shut"]["menu"], self.got["whole"])
        self.assertEqual(self.got["shut"]["line"], "Lead: one, two, and three.")

    def test_open_pages_only_and_no_empty_group(self):
        self.assertEqual(self.got["one"]["menu"], [["Economics", [], ["/cost-of-power/battery"]], ["Grid", ["/grid"], None]])
        self.assertEqual(self.got["one"]["line"], "Lead: one.")

    def test_a_page_returns_as_it_opens(self):
        labels = [m[0] for m in self.got["more"]["menu"]]
        self.assertEqual(labels, ["Economics", "Grid", "Infrastructure"])
        self.assertEqual(self.got["more"]["menu"][1][1], ["/grid", "/demand"])
        self.assertEqual(self.got["more"]["line"], "Lead: one and two.")
        self.assertEqual(self.got["three"]["line"], "Lead: one, two, and three.")


if __name__ == "__main__":
    unittest.main()
