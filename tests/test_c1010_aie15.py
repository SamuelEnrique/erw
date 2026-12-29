"""Chain 1010, item AIE-15 (session 49101): the Ask page says how Ask did on questions it had not seen, and when.

Energy Research Warehouse (ERW). /ask said nothing of how often Ask is right. It has been measured once on questions
it had never been asked: on 14 November 2026 (session 6192) a set of 35 written after its mends was put to the site's
own loop. 25 were asked before the API key reached its limit; one ended in the API's error; of the 24 that came back,
23 were right by keys committed beforehand and one was wrong. The rules Ask answers by have been changed since.

The page now says, under its lead and outside any fold: "On 14 November 2026 Ask answered 24 questions it had not
seen, 23 of them right. Its rules have changed since." A hover beside it gives the 35, the 25, the error and the 10
never asked.

The counts are not typed: warehouse/chat/eval/heldout_summary.py counts the run's grades and writes
site/data/ask_heldout.json, and site/lib/askmeasured.ts writes the sentence from that file.

    python -m unittest tests.test_c1010_aie15 -v
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def summary_module():
    path = os.path.join(ROOT, "warehouse", "chat", "eval", "heldout_summary.py")
    if not os.path.isfile(path):
        raise AssertionError("warehouse/chat/eval/heldout_summary.py is not there")
    spec = importlib.util.spec_from_file_location("heldout_summary", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TheCounts(unittest.TestCase):
    def test_counted_from_the_grades(self):
        s = summary_module().summary()
        self.assertEqual((s["day"], s["in_set"], s["asked"], s["answered"], s["right"], s["wrong"], s["no_answer"], s["not_asked"]),
                         ("2026-11-14", 35, 25, 24, 23, 1, 1, 10))

    def test_the_grades_file_says_the_same_read_directly(self):
        q = json.loads(src("warehouse", "chat", "eval", "eval_s6192_site_heldout_grades.json"))["questions"]
        q = list(q.values()) if isinstance(q, dict) else q
        self.assertEqual(len(q), 25)
        self.assertEqual(sorted(x["id"] for x in q if x["status"] == "error"), ["h30"])
        self.assertEqual(sorted(x["id"] for x in q if x["status"] != "error" and not x["ok"]), ["h19"])

    def test_the_sites_file_is_the_scripts(self):
        self.assertEqual(src("site", "data", "ask_heldout.json"), summary_module().text())


class ThePage(unittest.TestCase):
    def test_the_sentence_is_drawn_under_the_lead_and_outside_the_fold(self):
        page = src("site", "app", "ask", "page.tsx")
        self.assertIn('import heldout from "@/data/ask_heldout.json";', page)
        self.assertIn('import { askMeasuredWhy, askMeasuredWords, type AskHeldout } from "@/lib/askmeasured";', page)
        m = re.search(r'<p [^>]*data-ask-measured="1"[^>]*>(.*?)</p>', page, re.S)
        self.assertIsNotNone(m)
        self.assertIn("askMeasuredWords(HELDOUT)", m.group(1))
        self.assertIn("askMeasuredWhy(HELDOUT)", m.group(1))
        at = page.index('data-ask-measured="1"')
        self.assertLess(page.index('data-ask-intro="1"'), at)
        self.assertLess(at, page.index("about={"))                      # the fold "What Ask can answer" comes after
        self.assertNotIn("<Fold", page[page.index("intro={"):at])
        self.assertNotIn("<details", page[page.index("intro={"):at])

    def test_no_count_is_typed_in_the_page_or_the_lib(self):
        for p in (("site", "app", "ask", "page.tsx"), ("site", "lib", "askmeasured.ts")):
            code = "\n".join(ln for ln in src(*p).split("\n") if not ln.lstrip().startswith("//"))
            self.assertNotRegex(code, r"\b24 questions\b", p)
            self.assertNotRegex(code, r"\b23 of them\b", p)
            self.assertNotIn(chr(0x2014), code)

    def test_the_rules_have_changed_since(self):
        # the named model became part of Ask's rules on 29 December 2026 (chain 1010, AIE-13); the set was asked on 14 November
        spec = json.loads(src("site", "lib", "chat", "spec.json"))
        self.assertIn("model", spec)

    def test_the_words(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or site/node_modules is not on this machine")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-c1010-aie15.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        self.assertIn("ok: test-c1010-aie15", r.stdout)


if __name__ == "__main__":
    unittest.main()
