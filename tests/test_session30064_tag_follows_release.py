"""Session 30064 (row C990-4 of the launch audit): a page's tag asking search engines to stay away ends when its release line
says live, and not before; no page's tag changes while its line says review. The four demos follow theirs since session 30075."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, "site", "app")
KEEP = ("internal", "demos", "home", "in-review", "reports", "severance", "start", "thesis", "contracts", "not-found.tsx")   # an own reason each
# chain 1011 (session 49200, 30 December 2026): the design pages under /design. Their tag stays whatever the release list says: a design
# never opens to visitors at its /design address; one Samuel picks lands as the real page at that page's own address, which follows its own line.
KEEP += ("design",)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class TagFollowsRelease(unittest.TestCase):
    def test_every_page_that_can_open_follows_its_own_line(self):
        n = 0
        for d, sub, files in os.walk(APP):
            sub[:] = [x for x in sub if x != "_retired"]
            for f in files:
                if not f.endswith(".tsx"):
                    continue
                rel = os.path.relpath(os.path.join(d, f), APP).replace(os.sep, "/")
                s = read(os.path.join(d, f))
                if "robots: { index: false" not in s or rel.split("/")[0] in KEEP:
                    continue
                m = re.search(r'untilLive\("(/[^"]+)", \{', s)
                self.assertIsNotNone(m, rel)
                self.assertTrue(("/" + rel).startswith(m.group(1) + "/"), rel)
                n += 1
        self.assertGreaterEqual(n, 22)

    def test_the_tag_stays_in_review_and_goes_when_live(self):
        exe = shutil.which("node")
        if not exe:
            self.skipTest("node is not here")
        js = ("import('./site/lib/release.ts').then((r) => { const m = { title: 'T', robots: { index: false } };"
              "r.RELEASE['/board'] = 'review'; const before = r.untilLive('/board', m); r.RELEASE['/board'] = 'live'; const after = r.untilLive('/board', m);"
              "console.log(JSON.stringify([before, after, m])); })")
        r = subprocess.run([exe, "--no-warnings", "-e", js], capture_output=True, text=True, timeout=60, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stderr)
        whole = {"title": "T", "robots": {"index": False}}
        self.assertEqual(json.loads(r.stdout), [whole, {"title": "T"}, whole])


if __name__ == "__main__":
    unittest.main()
