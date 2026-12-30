"""Session 30045 (chain 970, row C990-38): which session or ruling made a choice is drawn in the internal view alone."""
import os
import re
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(p):
    with open(os.path.join(ROOT, *p.split("/")), encoding="utf-8") as f:
        return f.read()


def files(*under):
    r = subprocess.run(["git", "ls-files", *under], cwd=ROOT, capture_output=True, text=True, check=True)
    return [p for p in r.stdout.split() if "_retired" not in p and "/internal/" not in p]


class TheWordsOfTheBuilders(unittest.TestCase):
    def test_every_decisions_list_draws_its_session_inside_internal_only(self):
        lists = [p for p in files("site/app", "site/components") if p.endswith("ecisions.tsx") or p.endswith("DecisionsBlock.tsx")]
        self.assertGreater(len(lists), 15)
        for p in lists:
            s = src(p)
            for m in re.finditer(r"\{d\.session\}", s):
                before = s[:m.start()]
                self.assertGreater(before.count("<InternalOnly>"), before.count("</InternalOnly>"), p)

    def test_internal_only_shows_nothing_to_a_visitor(self):
        self.assertIn("return useInternal() ? <>{children}</> : null;", src("site/components/Internal.tsx"))

    def test_the_event_pages_name_no_session_and_nobody(self):
        for p in files("site/app/events"):
            if p.endswith(".tsx"):
                words = "\n".join(x for x in src(p).splitlines() if not x.strip().startswith(("//", "*", "/*", "{/*")))
                self.assertNotRegex(words, r"\(session \d", p)
                self.assertNotIn("approved by Samuel", words, p)


if __name__ == "__main__":
    unittest.main()
