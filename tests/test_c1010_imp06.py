"""Chain 1010, item IMP-06 (lane "sit", session 49101): /impact's datacenter has a field for the share of the equipment
that is bought again.

Energy Research Warehouse (ERW). The model bought the whole of the equipment again at every refresh cycle. "Equipment"
is JLARC's exempt equipment, 68.2 percent of the investment, and it holds chillers, backup generators and electrical
gear beside the servers; those are not replaced every five years. The field "Share of the equipment bought again" lets a
reader say how much is.

  1. the model (lib/dcimpact.ts, run by node): at 68.8 percent the default Texas datacenter's sales and use tax over the
     life is USD 2,057 million within 0.1 percent (the list's test; 2,684 million with the whole bought again), which is
     the first purchase times one plus three refreshes of 68.8 percent;
  2. the property tax schedule follows: the part bought again starts its age again, the part kept goes on aging;
  3. the default is 100, today's figure, and is read from site/data/forecast/datacenter_rules.json (refresh.share_pct).
     The list's default of 68.8 is not typed: no document the ERW holds gives it (see the commit). The file's words say
     that 100 is an upper reading;
  4. the field is on the page, in the check key, and in the downloaded Python and Stata, which still agree with the
     tool (the Python is run here; Stata is not on this machine);
  5. replication/impact/datacenter carries the field and agrees with the page on every case.

    python -m unittest tests.test_c1010_imp06 -v
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
DATA = os.path.join(SITE, "data", "forecast")
URL = "file:///" + os.path.join(SITE, "lib", "dcimpact.ts").replace("\\", "/")
FILES = "file:///" + os.path.join(SITE, "lib", "dcfiles.ts").replace("\\", "/")
JS = """
const D = await import(process.argv[1]);
const X = await import(process.argv[3]);
const fs = await import("node:fs");
const data = (n) => JSON.parse(fs.readFileSync(process.argv[2] + "/" + n, "utf-8"));
const A = data("datacenter_announced.json"), W = data("datacenter_wages.json");
const P = { announced: { defaults: A.defaults }, rules: data("datacenter_rules.json"), wages: W, sales: data("sales_tax.json"), income: data("income_tax.json"), deflator: data("deflator.json") };
const run = (st, set) => { const x = D.dcDefaults(P, st, set); return { x, r: D.dcRun(x, P) }; };
const d = run("tx", {}), s = run("tx", { eqagain: 68.8 }), none = run("tx", { eqagain: 0 }), once = run("tx", { refresh: 0 });
// a schedule that falls 20 points a year from 100 to a floor of 10, at 1 percent on the equipment: the kept part goes on aging
const sch = run("tx", { eqagain: 40, erate: 1, brate: 0, eqv1: 100, eqstep: 20, eqfloor: 10 });
const key = D.dcKey(s.x), back = D.dcParseKey(key + "|sum:sales");
const files = { py: X.dcPython(P, { a: { dc: true, ...s }, b: { dc: true, ...sch } }), do: X.dcStata(P, { a: { dc: true, ...s }, b: { dc: true, ...sch } }) };
console.log(JSON.stringify({ def: d.x.eqagain, d: d.r.sums.sales, s: s.r.sums.sales, none: none.r.sums.sales, once: once.r.sums.sales,
  first: d.x.invest * 1e6 * d.x.eq / 100 * d.x.sales / 100, rate: d.x.sales, bad: D.dcRun({ ...d.x, eqagain: 101 }, P).ok,
  prope: sch.r.years.filter((y) => y.phase === "operations").map((y) => y.prope), eqcost: sch.x.invest * 1e6 * sch.x.eq / 100,
  bought: s.r.years.filter((y) => y.phase === "operations").map((y) => y.equipment),
  key, back: back && back.x.eqagain, order: D.DC_KEY_ORDER[D.DC_KEY_ORDER.length - 1], files }));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(NODE, "node is not on this machine")
class TheModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--input-type=module", "-e", JS, URL, DATA, FILES], capture_output=True, text=True, encoding="utf-8", timeout=300)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        cls.r = json.loads(out.stdout.strip().splitlines()[-1])

    def test_the_lists_figure_at_68_8_percent(self):
        r = self.r
        self.assertAlmostEqual(r["s"] / 1e6, 2057, delta=2057 * 0.001)
        # the first purchase and three refreshes (operating years 5, 10 and 15 of 20) of 68.8 percent
        self.assertAlmostEqual(r["s"], r["first"] * (1 + 3 * 0.688), delta=1.0)
        cost = r["first"] / (r["rate"] / 100)
        self.assertEqual([round(v / cost, 6) for v in r["bought"]], [0.688 if i in (5, 10, 15) else 0 for i in range(20)])

    def test_the_default_is_the_whole_and_todays_figure(self):
        r = self.r
        self.assertEqual(r["def"], 100)
        self.assertAlmostEqual(r["d"], 2684352000.0, delta=1.0)
        self.assertAlmostEqual(r["d"], r["first"] * 4, delta=1.0)
        self.assertAlmostEqual(r["none"], r["first"], delta=1.0)
        self.assertAlmostEqual(r["once"], r["first"], delta=1.0)
        self.assertFalse(r["bad"])

    def test_the_default_is_read_from_the_rules_file(self):
        refresh = json.loads(src("site", "data", "forecast", "datacenter_rules.json"))["refresh"]
        self.assertEqual(refresh["share_pct"], 100)
        self.assertIn("upper reading", refresh["share_words"])
        self.assertIn("chillers and backup generators", refresh["share_words"])
        self.assertNotIn("68.8", json.dumps(refresh))

    def test_the_property_schedule_follows(self):
        r = self.r
        c, rate = r["eqcost"], 0.01
        val = lambda age: max(10, 100 - 20 * age) / 100
        # 40 percent is bought again in operating years 5, 10 and 15 and starts its age again; 60 percent goes on aging
        want = [c * rate * (val(i) if i < 5 else 0.4 * val(i % 5) + 0.6 * val(i)) for i in range(20)]
        for got, w in zip(r["prope"], want):
            self.assertAlmostEqual(got, w, delta=1e-6 * max(1.0, w))
        self.assertAlmostEqual(r["prope"][5], c * rate * (0.4 * 1.0 + 0.6 * 0.1), delta=1.0)

    def test_the_check_key_carries_the_field(self):
        r = self.r
        self.assertEqual(r["order"], "eqagain")
        self.assertTrue(r["key"].endswith("|68.8"))
        self.assertEqual(r["back"], 68.8)

    def test_the_downloaded_python_agrees_with_the_tool(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "erw_local_impact_datacenter.py")
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.r["files"]["py"])
            out = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=120)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("A sales: ", out.stdout)
        self.assertIn("B property: ", out.stdout)
        self.assertNotIn("DIFFERS", out.stdout)
        self.assertIn('x["eqagain"]', self.r["files"]["py"])

    def test_the_downloaded_stata_carries_the_share(self):
        do = self.r["files"]["do"]
        self.assertIn("eq * 0.688, 0))", do)
        self.assertIn("gen eqval = eq * (", do)


class ThePage(unittest.TestCase):
    def test_the_field(self):
        ui = src("site", "lib", "dcui.ts")
        self.assertIn('name: "eqagain", input: "eqagain", label: "Share of the equipment bought again"', ui)

    def test_the_method_note_says_it(self):
        self.assertIn("share of the equipment bought again", src("docs", "methods", "forecast.md"))


class TheReplication(unittest.TestCase):
    def test_the_cases_carry_the_field(self):
        cases = json.loads(src("replication", "impact", "datacenter", "page_figures.json"))["cases"]
        self.assertTrue(all(c["inputs"].get("eqagain") is not None for c in cases))
        self.assertIn(68.8, [c["inputs"]["eqagain"] for c in cases])

    def test_it_agrees_with_the_page(self):
        out = subprocess.run([sys.executable, os.path.join(ROOT, "replication", "impact", "datacenter", "replicate.py")], cwd=ROOT, capture_output=True, text=True, timeout=300)
        self.assertEqual(out.returncode, 0, out.stdout[-2000:] + out.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
