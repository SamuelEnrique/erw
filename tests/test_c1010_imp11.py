"""Chain 1010, item IMP-11 (lane "sit", session 49101): /impact's construction rows say job-years, and jobs a year.

Energy Research Warehouse (ERW). The two construction rows of the A and B table held job-years over the build under the
labels "Construction jobs" and "Construction jobs on site": a two-year build read as twice the workers. The labels are
now "Construction job-years" and "Construction job-years on site", and under the figure of a build longer than a year
the page says "about N a year for M years", N the job-years over the build's years.

  1. a gas plant in Texas (two construction years): both labels, and under each figure "about N a year for 2 years"
     with N half the figure;
  2. a solar plant (one construction year): the labels, and no second line;
  3. a datacenter (two construction years): the same line, N the construction workers on site;
  4. scenario B with a three-year build says "for 3 years".

    python -m unittest tests.test_c1010_imp11 -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))


def draw(query, view="a"):
    out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-impact-draw.mjs", query, view],
                         capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=SITE)
    if out.returncode != 0:
        raise AssertionError(out.stderr[-3000:])
    return json.loads(out.stdout.strip().splitlines()[-1])["html"]


def row(html, key):
    at = html.index(f'data-row="{key}"')
    return html[at:html.index("</tr>", at)]


def cell(html, key, view="a"):
    r = row(html, key)
    at = r.index(f'data-cell="{view}|{key}"')
    return r[at:r.index("</td>", at)]


def jobs_text(v):
    """lib/forecast.ts's jobsText: one decimal under 100, none from 100"""
    return f"{v:,.1f}".rstrip("0").rstrip(".") if v < 100 else f"{v:,.0f}"


def per_year(c):
    raw = float(re.search(r'data-raw="([^"]+)"', c).group(1))
    m = re.search(r'data-per-year="([^"]+)" data-build-years="(\d+)"[^>]*>([^<]+)<', c)
    return raw, (float(m.group(1)), int(m.group(2)), m.group(3)) if m else None


@unittest.skipUnless(READY, "node or the site's modules are not on this machine")
class ConstructionJobYears(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gas = draw("tech=natural_gas&state=tx")
        cls.pv = draw("tech=utility_pv&state=tx&btech=utility_pv&bstate=tx&bbuild=3")
        cls.dc = draw("tech=datacenter&state=tx")

    def test_the_labels(self):
        for html in (self.gas, self.pv, self.dc):
            self.assertIn(">Construction job-years<", row(html, "cjobs"))
            self.assertIn(">Construction job-years on site<", row(html, "cjobsite"))
            self.assertNotIn(">Construction jobs<", html)
            self.assertNotIn(">Construction jobs on site<", html)

    def test_a_two_year_build_says_jobs_a_year(self):
        for key in ("cjobs", "cjobsite"):
            raw, line = per_year(cell(self.gas, key))
            self.assertIsNotNone(line, key)
            self.assertAlmostEqual(line[0], raw / 2, places=6)
            self.assertEqual(line[1], 2)
            self.assertEqual(line[2], f"about {jobs_text(raw / 2)} a year for 2 years")

    def test_a_one_year_build_has_no_second_line(self):
        for key in ("cjobs", "cjobsite"):
            raw, line = per_year(cell(self.pv, key))
            self.assertGreater(raw, 0)
            self.assertIsNone(line)
            self.assertNotIn("a year for", cell(self.pv, key))

    def test_scenario_b_with_three_years(self):
        raw, line = per_year(cell(self.pv, "cjobs", "b"))
        self.assertEqual(line[1], 3)
        self.assertEqual(line[2], f"about {jobs_text(raw / 3)} a year for 3 years")

    def test_a_datacenter(self):
        raw, line = per_year(cell(self.dc, "cjobsite"))
        self.assertIsNotNone(line)
        self.assertEqual(line[1], 2)
        self.assertEqual(line[2], f"about {jobs_text(raw / 2)} a year for 2 years")
        # the workers on site the scenario holds in each construction year
        workers = float(re.search(r'data-assumption="cons"[^>]*value="([^"]+)"', self.dc).group(1)) if 'data-assumption="cons"' in self.dc else None
        if workers is not None:
            self.assertAlmostEqual(line[0], workers, places=6)


class TheNote(unittest.TestCase):
    def test_the_method_note_names_the_rows(self):
        with open(os.path.join(ROOT, "docs", "methods", "forecast.md"), encoding="utf-8") as f:
            note = f.read()
        self.assertIn('"Construction job-years" and "Operating jobs, each year"', note)
        self.assertIn('"Construction job-years on site"', note)
        self.assertIn("about N a year for M years", note)


if __name__ == "__main__":
    unittest.main()
