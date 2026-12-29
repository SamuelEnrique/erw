"""Chain 1010, item TEA-17 (session 49101): the problem sets' index says where an edition's file holds the answer.

Energy Research Warehouse (ERW). /learn/problems told a teacher that a dated edition's "students' copy has no answers,
each question comes with the rows it needs". For a figure the page computes by a rule or a model (a bill's lines, a
severance tax, a plant's revenue, the network's flows) the question's file holds that figure itself, under its check
key: a student handed the file has the answer.

Now the index adds, outside any fold: "The students' copy shows no answers. For Networks and money, and for four other
questions, the data file still holds the answer: hand out the questions without the file." The set and the count are
worked out from the newest edition's own files (answersInFiles in site/lib/problemEditions.ts), not typed.

    python -m unittest tests.test_c1010_tea17 -v
"""

import csv
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
ASSUMED = {"battery|round_trip_pct"}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def count(date):
    """The same rule, made again here from the committed files."""
    ed = json.loads(src("site", "data", "problem_editions", f"{date}.json"))
    whole, others, ids = [], 0, []
    for s in ed["sets"]:
        held = []
        for q in s["questions"]:
            keys = {p["k"] for p in q["answer"] if isinstance(p, dict) and not p["k"].startswith(("pf|", "calc|")) and p["k"] not in ASSUMED}
            with open(os.path.join(SITE, "public", *q["csv"].strip("/").split("/")), encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
            if any(not r["entity"] and r["variable"] in keys for r in rows):
                held.append(q["id"])
        ids += [f"{s['slug']}-{i}" for i in held]
        if held and len(held) == len(s["questions"]):
            whole.append(s["title"])
        else:
            others += len(held)
    return whole, others, sorted(ids)


class TEA17(unittest.TestCase):
    def test_the_sentence_is_on_the_index_outside_a_fold(self):
        page = src("site", "app", "learn", "problems", "page.tsx")
        self.assertIn("The students&apos; copy shows no answers. For {", page)
        self.assertIn("data file still holds the answer: hand out the questions without the file.</span>", page)
        self.assertIn("const inFiles = editions().length ? answersInFiles(editions()[0]) : null;", page)
        head = page[:page.index("data-answers-in-files")]
        self.assertEqual(head.count("<details"), head.count("</details>"))                # not inside a fold
        self.assertIn("its teacher&apos;s copy has every answer, ready to print.", page)   # what the paragraph had, kept

    def test_the_count_of_the_newest_edition(self):
        newest = json.loads(src("site", "data", "problem_editions", "index.json"))["editions"][0]
        whole, others, ids = count(newest)
        self.assertEqual(whole, ["Networks and money"])
        self.assertEqual(others, 4)
        self.assertEqual([i for i in ids if not i.startswith("networks-and-money-")],
                         ["prices-and-your-bill-b3", "prices-and-your-bill-b4", "storage-and-taxes-d4", "storage-and-taxes-d5"])

    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_the_site_counts_the_same(self):
        js = ("const e = await import('./lib/problemEditions.ts'); console.log(JSON.stringify(Object.fromEntries(e.editions().map((d) => [d, e.answersInFiles(d)]))));"
              "console.log(e.countWord(4));")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        lines = r.stdout.strip().splitlines()
        self.assertEqual(lines[-1], "four")
        out = json.loads(lines[-2])
        for d, got in out.items():
            whole, others, ids = count(d)
            self.assertEqual((got["whole"], got["others"], sorted(got["ids"])), (whole, others, ids), d)

    def test_no_em_dash(self):
        for p in (("site", "app", "learn", "problems", "page.tsx"), ("site", "lib", "problemEditions.ts")):
            self.assertNotIn(chr(0x2014), src(*p), p)


if __name__ == "__main__":
    unittest.main()
