"""Chain 1010, item TEA-18 (session 49101): one new edition of the problem sets, and the old ones marked as replaced.

Energy Research Warehouse (ERW). A dated edition freezes the problem sets' questions and answers for a class. The three
editions held (15 October, 20 and 21 November 2026) carry what the sets said before chain 1010's corrections, and
nothing told a teacher that a newer one exists.

Now the edition of 29 December 2026, built after every set fix, is listed first. Each older edition is marked with the
day it was replaced (the day of the next edition), stays listed, keeps its files, and its students' and teacher's
copies say "Replaced on <day>" with a link to the newest.

    python -m unittest tests.test_c1010_tea18 -v
"""

import csv
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NEW = "2026-12-29"
OLD = ["2026-11-21", "2026-11-20", "2026-10-15"]
NODE = shutil.which("node")
REACT = os.path.isdir(os.path.join(SITE, "node_modules", "react"))
# words this chain's fixes gave the sets: in the new edition, in no older one
FIXED = ["hubs outside California", "Over the thirty latest days held", "with perfect foresight of energy prices",
         "The two baseline days are 24 December 2021 and 25 December 2020", "Neighbours use a common meter",
         "more than 2,500 of the 9,057 MW were plants in use when this was made"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TEA18(unittest.TestCase):
    def test_the_new_edition_is_first_and_the_old_stay_listed_and_marked(self):
        index = json.loads(src("site", "data", "problem_editions", "index.json"))
        self.assertEqual(index["editions"], [NEW, *OLD])
        # each is marked with the day of the next edition; the newest has no mark
        self.assertEqual(index["replaced"], {"2026-11-21": NEW, "2026-11-20": "2026-11-21", "2026-10-15": "2026-11-20"})
        for d in OLD:
            self.assertTrue(os.path.isfile(os.path.join(SITE, "data", "problem_editions", d + ".json")), d)
            self.assertTrue(os.listdir(os.path.join(SITE, "public", "problems", d)), d)

    def test_the_new_edition_holds_every_listed_set_and_each_questions_rows(self):
        text = src("site", "data", "problem_editions", NEW + ".json")
        ed = json.loads(text)
        self.assertTrue(ed["built_at"].startswith(NEW))
        listed = re.findall(r'\{ slug: "([a-z0-9-]+)", title: ', src("site", "lib", "problems.ts"))
        slugs = [s["slug"] for s in ed["sets"]]
        self.assertEqual(slugs[:5], listed[:5])
        self.assertEqual(len(slugs), 11)
        self.assertEqual(sum(len(s["questions"]) for s in ed["sets"]), 65)
        self.assertIsNone(re.search(r"(?:isone|miso|nyiso|pjm):", text, re.I))     # no held grid's own figure
        self.assertNotIn(chr(0x2014), text)
        for s in ed["sets"]:
            for q in s["questions"]:
                p = os.path.join(SITE, "public", *q["csv"].strip("/").split("/"))
                with open(p, encoding="utf-8", newline="") as f:
                    body = f.read()
                self.assertIsNone(re.search(r"(?:isone|miso|nyiso|pjm):", body, re.I), q["csv"])
                rows = list(csv.DictReader(ln for ln in body.splitlines() if not ln.startswith("#")))
                self.assertEqual(len(rows), q["rows"], q["csv"])
                self.assertGreater(len(rows), 0, q["csv"])

    def test_the_new_edition_carries_the_fixes_and_the_old_keep_what_they_printed(self):
        new = src("site", "data", "problem_editions", NEW + ".json")
        for words in FIXED:
            self.assertIn(words, new, words)
            for d in OLD:
                self.assertNotIn(words, src("site", "data", "problem_editions", d + ".json"), (d, words))

    def test_the_builder_and_the_replication(self):
        b = src("site", "scripts", "build-problem-edition.mjs")
        self.assertIn("all.forEach((d, i) => { if (i > 0 && !replaced[d]) replaced[d] = all[i - 1]; });", b)
        self.assertIn('JSON.stringify({ editions: all, replaced }, null, 1)', b)
        rep = src("replication", "problem_sets", "replicate.py")
        self.assertIn('"merchant_snapshot_2026-11-30.json"', rep)
        snap = json.loads(src("replication", "problem_sets", "merchant_snapshot_2026-11-30.json"))
        site = json.loads(src("site", "data", "merchant_snapshot.json"))
        if site["built"].startswith("2026-11-30"):          # the page's snapshot as the edition read it: the kept copy is its values
            for m, r in snap["isos"]["ercot"]["months"].items():
                for k, v in r.items():
                    self.assertEqual(v, site["isos"]["ercot"]["months"][m][k], (m, k))

    @unittest.skipUnless(NODE and REACT, "node or the site's packages are not installed")
    def test_the_pages_say_replaced_and_link_the_newest(self):
        js = ("import { renderToStaticMarkup } from 'react-dom/server';"
              "const S = (await import('./app/learn/problems/[slug]/[edition]/page.tsx')).default;"
              "const T = (await import('./app/learn/problems/[slug]/[edition]/teacher/page.tsx')).default;"
              "const e = await import('./lib/problemEditions.ts'); const out = {};"
              "for (const d of e.editions()) { const p = { params: Promise.resolve({ slug: 'know-your-grid', edition: d }) };"
              "out[d] = { mark: e.replacedOn(d), s: renderToStaticMarkup(await S(p)), t: renderToStaticMarkup(await T(p)) }; }"
              "console.log(JSON.stringify(out));")
        r = subprocess.run([NODE, "--no-warnings", "--import", "./scripts/problem-sets-register.mjs", "--input-type=module", "-e", js], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        out = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertIsNone(out[NEW]["mark"])
        for page in ("s", "t"):
            self.assertNotIn("data-replaced", out[NEW][page])
            self.assertNotIn("Replaced on", out[NEW][page])
        words = {"2026-11-21": "Replaced on 29 December 2026.", "2026-11-20": "Replaced on 21 November 2026.", "2026-10-15": "Replaced on 20 November 2026."}
        for d, w in words.items():
            for page, link in (("s", f"/learn/problems/know-your-grid/{NEW}"), ("t", f"/learn/problems/know-your-grid/{NEW}/teacher")):
                html = out[d][page]
                self.assertIn(f'data-replaced="{out[d]["mark"]}"', html, (d, page))
                self.assertIn(w, re.sub(r"<[^>]+>", "", html), (d, page))
                self.assertIn(link, html, (d, page))
                self.assertIn("This one is kept as it was built", html, (d, page))

    def test_no_em_dash(self):
        for p in (("site", "lib", "problemEditions.ts"), ("site", "scripts", "build-problem-edition.mjs"),
                  ("site", "app", "learn", "problems", "[slug]", "[edition]", "page.tsx"),
                  ("site", "app", "learn", "problems", "[slug]", "[edition]", "teacher", "page.tsx")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
