"""Session 30052 (chain 970): every queue owner outside the seven grids is drawn by name, the laboratory's own words."""
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheNames(unittest.TestCase):
    def test_every_owner_of_the_file_has_a_name(self):
        names = dict((a or b, c) for a, b, c in re.findall(r'(?:"([\w-]+)"|\b([\w]+)): "([^"]+)"', src("site", "lib", "queueowners.ts").split("= {")[1].split("};")[0]))
        owners = {o["owner"] for o in json.loads(src("site", "data", "queue_places.json"))["owners"]}
        self.assertEqual(owners - set(names), set())
        self.assertEqual(len(set(names.values())), len(names))
        self.assertEqual(names["TSGT"], "Tri-State G&T")

    def test_the_page_draws_the_name(self):
        page = src("site", "app", "queues", "places", "page.tsx")
        for w in ("{i + 1}. {ownerName(o.owner)}</a>", "s.owners.map(ownerName)", "A: ${ownerName(A.owner)}", "label: `${ownerName(o.owner)}, ${o.region}`"):
            self.assertIn(w, page)


if __name__ == "__main__":
    unittest.main()
