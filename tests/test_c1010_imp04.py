"""Chain 1010, item IMP-04 (lane "sit", session 49101): /impact's datacenter total says "before any exemption" when its
sales cell does.

Energy Research Warehouse (ERW). The datacenter view opens on Texas. No rule of Texas's exemption is held (the statute's
hosts could not be read), so the "Sales and use tax" cell prints the tax before any exemption and says so. The cell
"Taxes, present value" under it adds that same tax (USD 1.58 billion, every dollar of it) and said nothing.

  1. as drawn (node, without a build; skipped where node or the site's packages are absent): the total's cell of the
     default Texas datacenter holds "before any exemption", with the reason on hover, and so does a state whose relief is
     held as words only (Nevada); a state whose rule is applied (Virginia) holds it in neither cell;
  2. the list's own rule, as a fixture of this test and in no file of the site: an exemption of the equipment at the
     state's part of the rate, with USD 500 million and 40 jobs, for 20 years, gives the list's figure, a present value
     of USD 375,131,672. It is not in site/data/forecast/datacenter_rules.json: on 29 December 2026 the statute's host
     (statutes.capitol.texas.gov) answered its robots address and the chapter's address with one script page, so no
     threshold was read from the statute and none is typed. tests/test_audit_impact_1.py still holds.

    python -m unittest tests.test_c1010_imp04 -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules"))
URL = "file:///" + os.path.join(SITE, "lib", "dcimpact.ts").replace("\\", "/")
DATA = os.path.join(SITE, "data", "forecast")
# the list's rule for Texas, a fixture: read from no statute by this test and written to no file
FIXTURE = {"cite": "fixture", "covers": ["equipment"], "min_investment_usd": 500000000, "min_jobs": 40, "term_years": 20,
           "rate_part": "state", "tip": "fixture"}
JS = """
const D = await import(process.argv[1]);
const fs = await import("node:fs");
const data = (n) => JSON.parse(fs.readFileSync(process.argv[2] + "/" + n, "utf-8"));
const A = data("datacenter_announced.json"), W = data("datacenter_wages.json");
const P = { announced: { defaults: A.defaults }, rules: data("datacenter_rules.json"), wages: W, sales: data("sales_tax.json"), income: data("income_tax.json"), deflator: data("deflator.json") };
const now = D.dcRun(D.dcDefaults(P, "tx"), P);
P.rules.states.tx = { ...(P.rules.states.tx ?? { name: "Texas" }), sales_exemption: JSON.parse(process.argv[3]) };
const x = D.dcDefaults(P, "tx");
const r = D.dcRun(x, P);
console.log(JSON.stringify({ now: now.pv.taxes, taxes: r.pv.taxes, applied: r.exemption.applied, perm: x.perm, invest: x.invest,
  state: P.sales.states.tx.state_rate, local: P.sales.states.tx.avg_local_rate }));
"""


def draw(query):
    p = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-impact-draw.mjs", query],
                       cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=600)
    if p.returncode != 0:
        raise AssertionError(p.stderr[-2000:])
    return json.loads(p.stdout)["html"]


def cell(html, key):
    m = re.search(r'<td[^>]*data-cell="a\|%s"[^>]*>(.*?)</td>' % key, html, re.S)
    if not m:
        raise AssertionError(f"no cell a|{key}")
    return m.group(1)


@unittest.skipUnless(NODE, "node or the site's packages are not on this machine")
class TheTotalSaysSo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = {st: draw(f"tech=datacenter&state={st}") for st in ("tx", "nv", "va")}

    def test_texas_the_page_as_the_datacenter_view_opens(self):
        sales, total = cell(self.html["tx"], "sales"), cell(self.html["tx"], "pvtax")
        self.assertIn('data-before-exemption="1"', sales)
        self.assertIn('data-before-exemption="1"', total)
        self.assertIn(">before any exemption</span>", total)
        # the reason on hover is the sales cell's own
        self.assertIn("Tax Code 151.359", total)
        # what the total leaves out is still said
        self.assertIn("without property tax", total)

    def test_relief_held_as_words_only(self):
        self.assertIn('data-before-exemption="1"', cell(self.html["nv"], "sales"))
        self.assertIn('data-before-exemption="1"', cell(self.html["nv"], "pvtax"))

    def test_a_rule_that_is_applied_marks_neither_cell(self):
        self.assertNotIn("data-before-exemption", cell(self.html["va"], "sales"))
        self.assertNotIn("data-before-exemption", cell(self.html["va"], "pvtax"))

    def test_no_other_cell_is_marked(self):
        marked = re.findall(r'data-cell="a\|([a-z0-9]+)"[^>]*>(?:(?!</td>).)*data-before-exemption', self.html["tx"], re.S)
        self.assertEqual(sorted(marked), ["pvtax", "sales"])


class TheListsRule(unittest.TestCase):
    def test_no_threshold_of_the_unread_statute_is_typed(self):
        with open(os.path.join(DATA, "datacenter_rules.json"), encoding="utf-8") as f:
            rules = json.load(f)["states"]
        self.assertNotIn("sales_exemption", rules.get("tx", {}))

    @unittest.skipUnless(shutil.which("node"), "node is not on this machine")
    def test_the_lists_rule_gives_the_lists_figure(self):
        out = subprocess.run(["node", "--input-type=module", "-e", JS, URL, DATA, json.dumps(FIXTURE)], capture_output=True, text=True, timeout=300)
        self.assertEqual(out.returncode, 0, out.stderr)
        r = json.loads(out.stdout.strip().splitlines()[-1])
        print(json.dumps(r))
        self.assertTrue(r["applied"])
        self.assertAlmostEqual(r["now"], 1577476774.40, delta=1.0)
        self.assertAlmostEqual(r["taxes"], 375131672, delta=1.0)
        # what is left is the tax at the average local rate: the state's part of the rate is forgone in every year
        self.assertAlmostEqual(r["taxes"] / r["now"], r["local"] / (r["state"] + r["local"]), places=9)


if __name__ == "__main__":
    unittest.main()
