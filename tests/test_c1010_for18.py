"""Chain 1010, item FOR-18: the second place of the problem set "A forecast's report card" is the Carolinas.

Energy Research Warehouse (ERW). The set's last question took the worked example again for California, setting the
ERW forecast's error beside CAISO's own. EIA's demand for California counts the power the grid's batteries take to
charge and CAISO's forecast does not (chain 1010, FOR-06), so the two are not scored against the same demand. The
second place is now the Carolinas (region-car): the next region in the score file's own order, whose filed forecast
the filing check flags in no month. The figures are the file's own, found here again by place, method and cut.

    python -m unittest tests.test_c1010_for18 -v
"""

import csv
import html as htmllib
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
SLUG = "a-forecasts-report-card"
EM = chr(0x2014)


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def scores():
    with open(os.path.join(SITE, "data", "predict", "scores.json"), encoding="utf-8") as f:
        d = json.load(f)
    at = {c: i for i, c in enumerate(d["rows_columns"])}

    def mape(place, method):
        hits = [r for r in d["rows"] if r[at["place"]] == place and r[at["series"]] == "demand" and r[at["method"]] == method
                and r[at["cut"]] == "all" and r[at["key"]] in (None, "")]
        assert len(hits) == 1, (place, method, len(hits))
        return hits[0][at["mape"]]

    order = []
    for r in d["rows"]:
        if r[at["place"]] not in order:
            order.append(r[at["place"]])
    return mape, order


def node(args, timeout=600):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    try:
        r = subprocess.run(["node", *args], cwd=SITE, capture_output=True, text=True, timeout=timeout, encoding="utf-8")
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise unittest.SkipTest(f"node did not answer: {exc}")
    if r.returncode != 0:
        raise AssertionError((r.stdout + r.stderr)[-1500:])
    return r


class TheModule(unittest.TestCase):
    def test_the_second_place_is_the_carolinas(self):
        mod = src("site", "lib", "problemsets", "a-forecasts-report-card.ts")
        self.assertIn('SECOND = "region-car"', mod)
        self.assertNotIn("region-cal", mod)
        self.assertNotIn("SECOND_NAME = \"California\"", mod)
        self.assertNotIn(EM, mod)

    def test_the_carolinas_are_the_next_region_of_the_file_and_no_month_is_flagged(self):
        _, order = scores()
        self.assertEqual(order[:2], ["region-cal", "region-car"])
        with open(os.path.join(SITE, "data", "predict", "region-car.json"), encoding="utf-8") as f:
            of = json.load(f)["series"]["demand"]["operator_filing"]
        cols = of["months_columns"]
        self.assertGreater(len(of["months"]), 24)
        self.assertFalse(any(m[cols.index("flagged")] is True for m in of["months"]))


class TheSetAsBuilt(unittest.TestCase):
    def test_the_last_question_reads_the_carolinas_rows(self):
        mape, _ = scores()
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "figures.json")
            node(["--import", "./scripts/tsx-register.mjs", "scripts/problem-sets-country-figures.mjs", out])
            with open(out, encoding="utf-8") as f:
                got = json.load(f)[SLUG]["f5"]["answer"]
        erw, op = mape("region-car", "erw"), mape("region-car", "operator")
        tex = mape("region-tex", "erw") - mape("region-tex", "operator")
        want = [erw, op, erw - op, tex]
        self.assertEqual(len(got), 4)
        for g, w in zip(got, want):
            self.assertAlmostEqual(g, w, places=9)
        self.assertNotAlmostEqual(got[0], mape("region-cal", "erw"), places=6)

    def test_the_page_names_the_carolinas_and_not_california(self):
        with tempfile.TemporaryDirectory() as tmp:
            sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
            with open(sp, "w", encoding="utf-8") as f:
                json.dump({"draws": [{"id": "set", "page": "../app/learn/problems/[slug]/page.tsx", "params": {"slug": SLUG}}]}, f)
            node(["--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out])
            with open(out, encoding="utf-8") as f:
                page = json.load(f)["set"]
        self.assertIsInstance(page, str, page)
        text = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", page)))
        self.assertIn("Take the worked example again for the Carolinas", text)
        self.assertIn("compares it with the Carolinas in its last question", text)
        self.assertIn("EIA's demand for California counts the power the grid's batteries take to charge", text)
        self.assertNotIn("again for California", text)
        self.assertNotIn("California is the first region", text)
        self.assertNotIn(EM, page)


class TheReplication(unittest.TestCase):
    def test_the_script_and_its_two_files_read_the_carolinas(self):
        code = src("replication", "problem_sets", "replicate_country.py")
        card = code[code.index("def card(sh):"):code.index("def write(path")]
        self.assertIn('"region-car"', card)
        self.assertNotIn("region-cal", card)
        mape, _ = scores()
        with open(os.path.join(ROOT, "replication", "problem_sets", "country_answers.csv"), encoding="utf-8", newline="") as f:
            lines = [ln for ln in f if not ln.startswith("#")]
        rows = [r for r in csv.reader(lines) if r and r[0] == SLUG and r[1] == "f5"]
        values = [float(r[-1]) for r in rows]
        erw, op = mape("region-car", "erw"), mape("region-car", "operator")
        for want in (erw, op, erw - op):
            self.assertTrue(any(abs(v - want) < 1e-9 for v in values), (want, values))
        inputs = src("replication", "problem_sets", "country_inputs.csv")
        mine = [ln for ln in inputs.splitlines() if ln.startswith(f"{SLUG},f5,")]
        self.assertTrue(any("@place=region-car+" in ln for ln in mine))
        self.assertFalse(any("@place=region-cal+" in ln for ln in mine))


class TheMethodNote(unittest.TestCase):
    def test_the_note_names_the_carolinas(self):
        note = src("docs", "methods", "problem_sets.md")
        row = next(ln for ln in note.splitlines() if ln.startswith("| `report-card-place`"))
        self.assertIn("the Carolinas (`region-car`)", row)
        self.assertNotIn("`region-cal`", row)
        self.assertNotIn("the second is California", note)


if __name__ == "__main__":
    unittest.main()
