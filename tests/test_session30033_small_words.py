"""Session 30033 (chain 970, rows C990-13, 17, 18, 19 and 23): five places where a page said too little, or the wrong thing."""

import glob
import json
import os

import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheForecast(unittest.TestCase):
    """/forecast says which forecast was closer, whichever it was."""

    def test_the_sentence_stands_above_the_charts_and_can_say_the_erw_lost(self):
        s = src("site", "app", "forecast", "view.tsx")
        self.assertLess(s.index("<Verdict slots={slots}"), s.index('id="tomorrow"'))
        for end in ("The ERW's was closer.", "The operator's was closer.", "The simple guess was closer.", "The two did equally well."):
            self.assertIn(end, s)

    def test_its_figures_are_the_report_cards(self):
        s = src("site", "app", "forecast", "view.tsx")
        v = s[s.index("function Verdict("):s.index("function ScoreTable(")]
        self.assertIn('["series", s, "summary", "last_30_days", metric, m]', v)


class TheImpact(unittest.TestCase):
    def test_a_plants_total_says_what_it_leaves_out(self):
        self.assertIn("without property tax</span>", src("site", "app", "impact", "Forecast.tsx"))


class TheGrid(unittest.TestCase):
    def test_no_unit_after_a_missing_estimate(self):
        s = src("site", "components", "grid", "YourGrid.tsx")
        i = s.index("kg CO2 per MWh used here (imports")
        self.assertIn("{dem\n", s[i - 200:i].replace("\r\n", "\n"))
        self.assertIn("data-no-demand-intensity", s)


class TheCompanies(unittest.TestCase):
    def test_the_ranking_says_what_it_sums(self):
        self.assertIn('data-footprint-rule="1"', src("site", "app", "companies", "page.tsx"))


@unittest.skipUnless(shutil.which("node"), "node is needed")
class TheMethodTitles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        mds = {os.path.basename(f)[:-3]: open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(ROOT, "docs", "methods", "*.md"))}
        heads = {k: "\n".join(ln for ln in v.splitlines() if ln.startswith("# "))[:600] for k, v in mds.items()}
        js = ('import { noteTitle } from "./lib/notetitle.ts"; let s = ""; for await (const c of process.stdin) s += c;'
              " console.log(JSON.stringify(Object.fromEntries(Object.entries(JSON.parse(s)).map(([k, v]) => [k, noteTitle(v)]))));")
        r = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"),
                           input=json.dumps(heads), capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            raise AssertionError(r.stderr[:800])
        cls.titles, cls.heads = json.loads(r.stdout), heads

    def test_every_note_has_a_title_a_reader_can_read(self):
        self.assertGreater(len(self.titles), 200)
        for k, t in self.titles.items():
            if self.heads[k]:
                self.assertGreater(len(t), 5, k)
            self.assertNotRegex(t, r"`|site/data|warehouse/|platform tool|\(session|\(/[a-z]", k)

    def test_words_in_brackets_that_are_not_ours_stay(self):
        self.assertIn("(the AESO's Historical Pool Price report)", self.titles["aeso_alberta_load_hourly"])
        self.assertEqual(self.titles["play_ev"] if "play_ev" in self.titles else "Should your family get an EV?", "Should your family get an EV?")


if __name__ == "__main__":
    unittest.main()
