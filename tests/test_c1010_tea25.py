"""Chain 1010, item TEA-25 (session 49101): on a watch-list day the daily chart no longer says the scanner flagged it.

Energy Research Warehouse (ERW). The chart-maker of the Digest takes the scanner's strongest new flag of the day, or,
when the scanner has none, the largest change on the watch list (warehouse/analysis/watch.py). Its record says which
in "source": "scanner" or "watch". The site's bundle did not carry that field (site/scripts/build-content.mjs kept
only the flag's publisher), so the home page and /research printed "drawn by code from the scanner's strongest flag of
the day" under every chart, and on a watch day that is untrue: the record of 24 December 2026 holds no flag at all.

Now the bundle carries the record's source as "from", and on a watch day both pages print "the scanner had no new
flag, so this is the largest change on a fixed watch list". A scanner day reads as it did.

  1. the record of 24 December 2026 is a watch record with no flag, and every watch record held is so;
  2. the bundle carries the record's source;
  3. the two pages choose their words by it (the words in one place, site/lib/chartfrom.ts);
  4. the words as the helper gives them for the stored records (node, no build; skipped where node or the site's
     packages are absent).

    python -m unittest tests.test_c1010_tea25 -v
"""

import glob
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
WATCH = "the scanner had no new flag, so this is the largest change on a fixed watch list"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def records():
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "docs", "digest", "charts", "*.json"))):
        day = os.path.basename(p)[:-5]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            with open(p, encoding="utf-8") as f:
                out[day] = json.load(f)
    return out


class TheRecord(unittest.TestCase):
    def test_24_december_2026_is_a_watch_day_with_no_flag(self):
        r = records()["2026-12-24"]
        self.assertEqual(r["source"], "watch")
        self.assertNotIn("flag", r)
        self.assertTrue(r["key"].startswith("watch|"))

    def test_every_record_names_one_of_the_two_and_a_watch_record_holds_no_flag(self):
        rs = records()
        self.assertGreater(len(rs), 20)
        for day, r in rs.items():
            self.assertIn(r.get("source"), ("watch", "scanner"), day)
            self.assertEqual("flag" in r, r["source"] == "scanner", day)


class TheBundle(unittest.TestCase):
    def test_build_content_carries_the_records_source(self):
        b = src("site", "scripts", "build-content.mjs")
        line = next(l for l in b.splitlines() if l.lstrip().startswith("digestChartRecords[m[1]] = {"))
        self.assertIn('from: r.source ?? ""', line)
        self.assertIn('source: r.flag?.source ?? ""', line)   # the flag's publisher, as before

    def test_the_type_holds_it(self):
        t = src("site", "lib", "markdown.ts")
        kind = t[t.index("export type DigestChart = {"):]
        self.assertIn("from?: string;", kind[:kind.index("};") + 2])


class ThePages(unittest.TestCase):
    def test_the_words_live_in_one_place(self):
        lib = src("site", "lib", "chartfrom.ts")
        self.assertIn(f'"{WATCH}"', lib)
        for page in (("site", "app", "page.tsx"), ("site", "app", "research", "page.tsx")):
            text = src(*page)
            self.assertIn('from "@/lib/chartfrom"', text, page)
            self.assertIn('chartFrom(today) === "watch"', text, page)
            self.assertIn("WATCH_WORDS", text, page)
            self.assertIn("scanner&apos;s strongest flag of the day", text, page)   # a scanner day reads as it did

    def test_a_watch_day_prints_no_rule_not_recorded(self):
        text = src("site", "app", "research", "page.tsx")
        block = text[text.index('data-today-source="1"'):]
        block = block[:block.index("</p>")]
        watch = block[block.index('chartFrom(today) === "watch"'):]
        self.assertLess(watch.index("WATCH_WORDS"), watch.index("rule not recorded"))


class TheWordsAsGiven(unittest.TestCase):
    def test_node(self):
        node = shutil.which("node")
        if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
            self.skipTest("node or the site's packages are absent: node --import ./scripts/alias-register.mjs scripts/test-c1010-tea25.mjs")
        r = subprocess.run([node, "--import", "./scripts/alias-register.mjs", "scripts/test-c1010-tea25.mjs"], cwd=SITE,
                           capture_output=True, text=True, timeout=300)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-1500:])
        self.assertIn("ok", r.stdout)


if __name__ == "__main__":
    unittest.main()
