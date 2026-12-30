"""Session 30075 (chain 970; Samuel's yes of 22 December 2026): robots.txt and the site map name the open pages of site/lib/release.ts and no
other, a page's line opened puts it in both, and a page in review under an open one stays shut. Run in node on the site's own rules, with the
longest matching rule deciding, as RFC 9309 has it; skipped where node is not here."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
CODE = """
const { RELEASE } = await import('./lib/release.ts'); const o = await import('./lib/openpages.ts');
const at = () => ({ pages: o.openPages(), rules: o.robotsRules(), address: o.siteAddress() });
const now = at(); for (const p of Object.keys(RELEASE)) if (!p.startsWith('/demos')) RELEASE[p] = 'review';
for (const p of ['/', '/data', '/cost-of-power/battery', '/events']) RELEASE[p] = 'live'; const later = at();
for (const p of Object.keys(RELEASE)) RELEASE[p] = 'review'; console.log(JSON.stringify([now, later, at()]));
"""


def may(rules, path):
    """Whether a reader that keeps robots.txt may read a path: the longest rule that fits decides, an allow before a refusal of its length."""
    best = (-1, False)
    for ok, group in ((True, rules["allow"]), (False, rules["disallow"])):
        for r in group:
            rx = re.escape(r[:-1]) + "$" if r.endswith("$") else re.escape(r)
            if re.match(rx, path) and (len(r), ok) > best:
                best = (len(r), ok)
    return best[1]


class TheTwoFiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("node"):
            raise unittest.SkipTest("node is not here")
        env = {k: v for k, v in os.environ.items() if k != "VERCEL_PROJECT_PRODUCTION_URL"}
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", CODE], cwd=SITE, capture_output=True,
                           text=True, encoding="utf-8", timeout=60, env=env)
        if r.returncode:
            raise AssertionError(r.stderr[-800:])
        cls.now, cls.later, cls.none = json.loads(r.stdout.strip().splitlines()[-1])

    def test_they_name_the_open_lines_and_no_other(self):
        with open(os.path.join(SITE, "lib", "release.ts"), encoding="utf-8") as f:
            live = re.findall(r'^  "(/[^"]*)": "live"', f.read(), re.M)
        self.assertEqual(self.now["pages"], live)
        for p in live:
            self.assertTrue(may(self.now["rules"], p), p)
        for p in ("/", "/board", "/data", "/thesis", "/demos/other", "/internal/open", "/api/download?table=x"):
            if p not in live:
                self.assertFalse(may(self.now["rules"], p), p)

    def test_a_page_opened_enters_both_and_its_neighbour_does_not(self):
        r = self.later["rules"]
        self.assertIn("/cost-of-power/battery", self.later["pages"])
        for p in ("/", "/data", "/data?q=x", "/data/tables", "/cost-of-power/battery", "/cost-of-power/battery?grid=caiso", "/events/uri-2021", "/_next/static/a.js"):
            self.assertTrue(may(r, p), p)
        for p in ("/datacenters", "/data/methods", "/cost-of-power", "/cost-of-power/battery/awards", "/about", "/board"):
            self.assertFalse(may(r, p), p)

    def test_with_no_page_open_nothing_is_named(self):
        self.assertEqual((self.none["pages"], self.none["rules"]), ([], {"allow": [], "disallow": ["/"]}))

    def test_the_address_is_the_sites(self):
        self.assertEqual(self.now["address"], "https://erw-flame.vercel.app")


if __name__ == "__main__":
    unittest.main()
