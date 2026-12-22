"""Session 30032 (chain 970, row C990-5): "This page is in review" is said by a page that is, and by no other.

Nine places wrote the sentence out by hand, so a page opened to visitors would have kept it.
"""

import glob
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def files():
    for ext in ("tsx", "ts"):
        for d in ("app", "components"):
            for f in glob.glob(os.path.join(SITE, d, "**", f"*.{ext}"), recursive=True):
                f = f.replace("\\", "/")
                if "/_retired/" not in f and not f.endswith("/tool/InReview.tsx"):
                    with open(f, encoding="utf-8") as h:
                        yield f[f.index("/site/") + 6:], h.read()


class TheWords(unittest.TestCase):
    def test_no_page_writes_them_by_hand(self):
        bad = [n for n, s in files() for ln in s.splitlines() if "This page is in review" in ln and not ln.lstrip().startswith(("//", "*", "/*"))]
        self.assertEqual(bad, [])

    def test_each_page_named_has_a_line_of_its_own(self):
        with open(os.path.join(SITE, "lib", "release.ts"), encoding="utf-8") as f:
            release = f.read()
        used = [m for _, s in files() for m in re.findall(r'<InReview page="([^"]+)"', s)]
        self.assertEqual(len(used), 9)
        for p in used:
            self.assertIn(f'"{p}": "', release, p)

    def test_the_download_line_is_for_a_visitor(self):
        with open(os.path.join(SITE, "components", "tool", "TableDownloads.tsx"), encoding="utf-8") as f:
            self.assertNotIn("live set; every table", f.read())


if __name__ == "__main__":
    unittest.main()
