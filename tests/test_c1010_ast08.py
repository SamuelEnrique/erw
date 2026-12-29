"""Chain 1010, Part 2, item AST-08: the footprint's rule above the table of /companies.

Energy Research Warehouse (ERW). The owner's sentence: "The footprint counts planned plants. A planned plant that also
has a request in ERCOT's queue counts twice." Checked against the builder and the page's file: the footprint adds a
company's planned MW (EIA-860M's planned generators) and its queue MW (ERCOT's interconnection queue) with nothing
taken off between them, and the index holds companies with no operating or owned plant whose footprint is their
planned MW plus their queue MW. The sentence types no figure.

    python -m unittest tests.test_c1010_ast08 -v
"""

import html
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
SAID = "The footprint counts planned plants. A planned plant that also has a request in ERCOT's queue counts twice."


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("site/node_modules is not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=600)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError(f"the draw failed: {r.stderr[-1500:]}")
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def text(page):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


def open_text(page):
    """The text a reader sees without opening anything: every closed <details> body is left out."""
    return text(re.sub(r"<details(?![^>]*\sopen)[^>]*>.*?</details>", " ", page, flags=re.S))


class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got = draw([
            {"id": "list", "page": "../app/companies/page.tsx", "query": {}},
            {"id": "queue", "page": "../app/companies/page.tsx", "query": {"sort": "queue"}},
        ])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k} was not drawn: {v}")

    def test_it_is_drawn_above_the_table_outside_a_fold(self):
        for k, page in self.got.items():
            self.assertIn(SAID, open_text(page), k)
            self.assertEqual(text(page).count("counts twice"), 1, k)
            at = page.index("data-footprint-planned")
            rule = page.index('data-footprint-rule="1"')
            self.assertTrue(rule < at < page.index("</p>", rule) < page.index("<table"), k)

    def test_the_rule_keeps_what_it_said(self):
        page = self.got["list"]
        rule = page.index('data-footprint-rule="1"')
        p = text(page[rule - 60:page.index("</p>", rule)])
        for kept in ("A row is a name that files with EIA, not a corporate group: one group's plants can stand under dozens of rows.",
                     "Footprint MW is the sum of what a company operates, owns, plans and has in the queue.", "A generator it both owns and operates counts once."):
            self.assertIn(kept, p)
        self.assertTrue(p.endswith(SAID), p[-200:])

    def test_no_figure_is_typed(self):
        m = re.search(r'<span data-footprint-planned="1">([^<]+)</span>', src("site", "app", "companies", "page.tsx"))
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1).replace("&apos;", "'"), SAID)
        self.assertIsNone(re.search(r"\d", m.group(1)))
        self.assertNotIn(EM, m.group(1))


class TheRuleIsTheBuilders(unittest.TestCase):
    def test_the_builder_adds_planned_and_queue_with_nothing_taken_off(self):
        code = src("warehouse", "derived", "companies_page.py")
        i = code.index('out["footprint_mw"] = ')
        sum_ = " ".join(code[i:code.index("\n    fuel = ", i)].split())
        self.assertIn('out["planned_mw"] + out["queue_mw"]', sum_)
        self.assertEqual(sum_.count(" - "), 1, "the one thing taken off is the owned share of a generator the company operates")
        self.assertIn("- r1(both)", sum_)

    def test_the_index_holds_companies_whose_footprint_is_their_planned_plus_their_queue(self):
        ix = json.loads(src("site", "data", "companies", "index.json"))
        cols = ix["columns"]
        rows = [dict(zip(cols, r)) for r in ix["rows"]]
        both = [r for r in rows if r["planned_mw"] > 0 and r["queue_mw"] > 0]
        self.assertTrue(both, "no company has planned MW and queue MW")
        only = [r for r in both if not r["plants_mw"] and not r["owned_mw"]]
        twice = [r for r in only if abs(r["footprint_mw"] - (r["planned_mw"] + r["queue_mw"])) < 0.15]
        self.assertTrue(twice, "no company's footprint is its planned MW plus its queue MW")
        # the queue the page shows is ERCOT's: the page's own words for the filter
        self.assertIn('queue: "ERCOT queue positions"', src("site", "app", "companies", "page.tsx"))


if __name__ == "__main__":
    unittest.main()
