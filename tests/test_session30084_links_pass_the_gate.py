"""Session 30084 (chain 970, from the rehearsal of opening day): no page writes a bare link to a method note. Twelve did, and a visitor would
have followed 57 of them to the in-review page once their pages open; SiteLink draws a link to a page in review as words."""
import glob
import os
import re
import unittest

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")


class Links(unittest.TestCase):
    def test_no_bare_link_to_a_method_note(self):
        bad = []
        for root in ("app", "components"):
            for p in glob.glob(os.path.join(SITE, root, "**", "*.tsx"), recursive=True):
                if "_retired" in p:
                    continue
                for n, line in enumerate(open(p, encoding="utf-8"), 1):
                    if re.search(r"<a [^>]*href=[{`\"]+/data/methods", line):
                        bad.append(f"{os.path.relpath(p, SITE)}:{n}")
        self.assertEqual(bad, [])

    def test_the_licenses_list_of_terms_passes_the_gate(self):
        with open(os.path.join(SITE, "app", "terms", "page.tsx"), encoding="utf-8") as f:
            t = f.read()
        self.assertIn('import { SiteLink as Link }', t)
        self.assertIn('<Link gate="plain" prefetch={false} href={reportHref(s.report_url)!}>', t)


if __name__ == "__main__":
    unittest.main()
