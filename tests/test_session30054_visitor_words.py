"""Session 30054 (chain 970): words the launch audit's readers met on a page and could not use: a script's path, a side of the page
that a phone does not have, "license needed facilities"."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


class TheWords(unittest.TestCase):
    def test_no_source_line_names_a_script(self):
        bad = []
        for top in ("app", "components"):
            for base, dirs, names in os.walk(os.path.join(SITE, top)):
                dirs[:] = [d for d in dirs if d not in ("_retired", "internal", "draft", "node_modules")]
                for n in names:
                    if n.endswith(".tsx"):
                        with open(os.path.join(base, n), encoding="utf-8") as f:
                            for m in re.finditer(r'<Cite [^>]*note="([^"]*)"', f.read()):
                                if re.search(r"(warehouse|site)/[\w/.-]+\.(py|ts|mjs)|lib/\w+\.ts", m.group(1)) and n != "page.tsx":
                                    bad.append((n, m.group(1)[:80]))
        self.assertEqual(bad, [])

    def test_the_grid_page_and_ask(self):
        with open(os.path.join(SITE, "components", "grid", "YourGrid.tsx"), encoding="utf-8") as f:
            self.assertIn("Facilities: <Num check={`griddc|${g.slug}|n`}", f.read())
        with open(os.path.join(SITE, "app", "ask", "StoredAnswer.tsx"), encoding="utf-8") as f:
            self.assertNotIn("at the left.<", f.read())


if __name__ == "__main__":
    unittest.main()
