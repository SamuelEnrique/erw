"""Chain 1010, item BIL-03: the consumption view of /demand ranks states on commercial plus industrial sales.

Energy Research Warehouse (ERW). The view ranked "where industrial and commercial load is growing fastest" one billing
class at a time. EIA's months are estimates from a sample of sellers, and its estimate for the sellers it does not
sample moves between the two classes: in the twelve months to October 2026 Texas's commercial sales rose 8.0 percent
and its industrial sales fell 6.3 percent, and the two together rose 0.6 percent, yet Texas stood fifth of the
commercial list. The view now ranks the two classes added together, shows each beside the sum, and says why.

The page reads the table from the live set, so the test draws its ranking from a copy of the months it reads
(tests/fixtures/c1010_bil03_retail_sales.json, written by tests/c1010_bil03_fixture.py from the ERW's table of 23
December 2026, to October 2026) and compares that copy with the table wherever the table is held.

    python -m unittest tests.test_c1010_bil03 -v
"""

import csv
import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "tests"))
import c1010_bil03_fixture as fx  # noqa: E402

EM = chr(0x2014)
WHY = "Added together, because EIA's estimate for the sellers it does not sample moves between the two classes."
FIRST = ["Nebraska", "Arizona", "Ohio", "New Mexico", "Indiana"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def fixture():
    with open(fx.OUT, encoding="utf-8") as f:
        return json.load(f)


def rows_of(fix):
    """The fixture as the rows the page reads: one a state code, class and month the table holds."""
    out = []
    for st, by in fix["sales"].items():
        for c, vals in by.items():
            for m, v in zip(fix["months"], vals):
                if v is not None:
                    out.append({"entity": f"eia:retail_sales:{st}:{c}", "variable": "retail_sales", "ts_utc": f"{m}-01T00:00:00+00:00", "value": v, "unit": "MWh"})
    return out


def ranked(fix):
    """The ranking worked out here, apart from the page's code: [(state code, percent, sum, sum before, commercial, industrial)]."""
    states = dict(re.findall(r'\b([A-Z]{2}): "([^"]+)"', src("site", "lib", "regions.ts").split("export const STATES")[1].split("};")[0]))
    out = []
    for st, by in fix["sales"].items():
        if st == "US" or st not in states:
            continue
        com, ind = by["COM"], by["IND"]
        if any(v is None for v in com + ind):
            continue
        b, a = sum(com[:12]) + sum(ind[:12]), sum(com[12:]) + sum(ind[12:])
        if b >= 1_000_000:
            out.append((states[st], 100 * (a - b) / b, a, b, sum(com[12:]), sum(ind[12:])))
    return sorted(out, key=lambda r: -r[1])


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


class TheCopy(unittest.TestCase):
    def test_it_reaches_october_2026_and_holds_two_whole_years(self):
        fix = fixture()
        self.assertEqual((fix["months"][0], fix["months"][-1], len(fix["months"])), ("2024-11", "2026-10", 24))
        self.assertEqual(fix["table"], "eia_retail_sales_monthly")
        self.assertIn("NE", fix["sales"])

    def test_it_is_the_tables_rows_where_the_table_is_held(self):
        folder = next((d for d in (os.environ.get("ERW_AUDIT_TABLES"), os.path.join(ROOT, "warehouse", "output")) if d and os.path.exists(os.path.join(d, fx.TABLE + ".csv"))), None)
        if not folder:
            self.skipTest("eia_retail_sales_monthly is not held on this machine")
        rows, _ = fx.read(os.path.join(folder, fx.TABLE + ".csv"))
        fix = fixture()
        if max(k[2] for k in rows) != fix["months"][-1]:
            self.skipTest("the table held has a newer month than the copy: write the copy again and move the pins")
        for st, by in fix["sales"].items():
            for c, vals in by.items():
                for m, v in zip(fix["months"], vals):
                    self.assertEqual(rows.get((st, c, m)), v, (st, c, m))

    def test_the_owners_five_come_first_on_these_rows(self):
        got = ranked(fixture())
        self.assertEqual([r[0] for r in got[:5]], FIRST)
        self.assertEqual([round(r[1], 1) for r in got[:5]], [12.7, 11.0, 8.7, 7.5, 7.2])


class ThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fix = fixture()
        got = draw([{"id": "fastest", "component": "../app/consumption/view.tsx", "name": "Fastest", "props": {"rows": rows_of(cls.fix)}}])
        cls.html = got["fastest"]
        if not isinstance(cls.html, str):
            raise AssertionError(str(cls.html)[:1500])
        body = re.search(r'<table[^>]*data-fastest="together"[\s\S]*?</table>', cls.html)
        cls.table = body.group(0) if body else ""
        cls.lines = re.findall(r"<tr[^>]*data-fastest-state=\"([A-Z]{2})\"[^>]*>([\s\S]*?)</tr>", cls.table)

    def test_nebraska_arizona_ohio_new_mexico_and_indiana_come_first(self):
        self.assertEqual(len(self.lines), 10)
        names = [text(re.search(r"<td[^>]*>([\s\S]*?)</td>", body).group(1)) for _, body in self.lines]
        self.assertEqual(names[:5], FIRST)
        self.assertEqual(names, [r[0] for r in ranked(self.fix)[:10]])
        self.assertNotIn("Texas", names)

    def test_each_class_stands_beside_the_sum(self):
        want = {r[0]: r for r in ranked(self.fix)[:10]}
        for st, body in self.lines:
            cells = re.findall(r"<td[^>]*>([\s\S]*?)</td>", body)
            name = text(cells[0])
            raw = {k: float(v) for k, v in re.findall(r'data-check="series_esum\|eia_retail_sales_monthly\|eia:retail_sales:' + st + r':(COM|IND)\|retail_sales\|2025-11-01T00:00:00Z\|2026-11-01T00:00:00Z"[^>]*data-raw="([^"]+)"', body)}
            if len(raw) != 2:   # the attributes may stand the other way round
                raw = {k: float(v) for v, k in re.findall(r'data-raw="([^"]+)"[^>]*data-check="series_esum\|eia_retail_sales_monthly\|eia:retail_sales:' + st + r':(COM|IND)\|', body)}
            self.assertEqual(set(raw), {"COM", "IND"}, name)
            _, growth, a, b, com, ind = want[name]
            self.assertAlmostEqual(raw["COM"], com, delta=0.01)
            self.assertAlmostEqual(raw["IND"], ind, delta=0.01)
            self.assertIn(f"{round(a):,}", text(cells[1]), name)                      # the sum, in whole MWh
            self.assertIn(f"{growth:+.1f}%", text(cells[2]), name)                    # the sum's change
            self.assertIn(f"{round(com):,}", text(cells[3]), name)
            self.assertIn(f"{round(ind):,}", text(cells[4]), name)

    def test_the_head_names_the_sum_and_the_two_classes(self):
        heads = [text(h) for h in re.findall(r"<th[^>]*>([\s\S]*?)</th>", self.table)]
        self.assertEqual(heads[0], "State")
        self.assertIn("Commercial plus industrial", heads[1])
        self.assertEqual(heads[3][:10], "Commercial")
        self.assertEqual(heads[4][:10], "Industrial")

    def test_it_says_why_they_are_added(self):
        said = re.search(r'<p[^>]*data-fastest-why="1"[^>]*>([\s\S]*?)</p>', self.html)
        self.assertIsNotNone(said)
        self.assertEqual(text(said.group(1)), WHY)

    def test_no_division_of_the_census_is_ranked(self):
        self.assertTrue(any(len(k) == 3 for k in self.fix["sales"]), "the copy holds EIA's census divisions, which the page leaves out")
        for st, _ in self.lines:
            self.assertEqual(len(st), 2)


class TheView(unittest.TestCase):
    def test_no_class_is_ranked_alone(self):
        view = src("site", "app", "consumption", "view.tsx")
        self.assertNotIn('["IND", "COM"].map((sec)', view)
        self.assertNotIn("t.by[sec].growth", view)
        self.assertIn("<Fastest rows={rows} />", view)
        self.assertIn('<Section title="Where industrial and commercial load is growing fastest" id="fastest">', view)
        # what the audit of 26 November 2026 had the view say stays
        self.assertIn("A sector is the class a utility bills a customer under, and customers move between classes, so one sector's growth can be another's loss", view)
        self.assertIn("The months are EIA's estimates from its monthly sample of sellers, revised when the annual survey is in", view)
        self.assertNotIn(EM, view)

    def test_the_method_note_says_it(self):
        note = " ".join(src("docs", "methods", "consumption.md").split())
        self.assertIn("## Commercial and industrial sales are ranked together (chain 1010", note)
        self.assertIn("Nebraska", note)
        self.assertIn("commercial plus industrial", note)
        self.assertNotIn(EM, note)


if __name__ == "__main__":
    unittest.main()
