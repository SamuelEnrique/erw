"""Chain 1010, item AST-06 (lane "sit", session 49101): /map's sentence prints operating and planned units apart.

Energy Research Warehouse (ERW). The sentence of /map's Projects tab added the operating and the planned units of EIA's
inventory into one count of "generating units" and one MW: a fleet that runs and a list of plans as one figure. It now
prints the two apart, each with its own MW, from the same sums (sum.byKind). A choice of one kind reads as it did.

The sentence is drawn by the page's own component on the page's own file (site/scripts/c1010-map-sentence.mjs), and
every expected figure is the sum the page's own functions give: no figure is typed here.

    python -m unittest tests.test_c1010_ast06 -v
"""

import json
import math
import os
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules")) and os.path.isfile(os.path.join(SITE, "data", "map.json"))


def whole(v):
    """lib/projectmap.ts's whole"""
    return f"{int(math.floor(v + 0.5)):,}"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


@unittest.skipUnless(READY, "node, the site's modules or the map's file are not on this machine")
class TheSentence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-map-sentence.mjs"],
                             capture_output=True, text=True, encoding="utf-8", timeout=600, cwd=SITE)
        if out.returncode != 0:
            raise AssertionError(out.stderr[-3000:])
        d = json.loads(out.stdout.strip().splitlines()[-1])
        cls.v, cls.c = d["vintage"], d["cases"]

    def apart(self, c):
        op, pl = c["op"], c["pl"]
        return (f"{whole(op['rows'])} operating units, {whole(op['mw'])} MW, and {whole(pl['rows'])} planned units, {whole(pl['mw'])} MW, "
                f"of EIA's inventory of {self.v}")

    def test_everything_prints_the_two_apart(self):
        c = self.c["everything"]
        self.assertGreater(c["op"]["rows"], 0)
        self.assertGreater(c["pl"]["rows"], 0)
        self.assertIn(f"the map holds {self.apart(c)}; and {whole(c['q']['rows'])} queue positions, {whole(c['q']['mw'])} MW requested.", c["sentence"])

    def test_the_two_are_not_added(self):
        for name in ("everything", "texas_units"):
            c = self.c[name]
            head = c["sentence"].split(".")[0]
            self.assertNotIn("generating units", head, name)
            self.assertNotIn(f"{whole(c['op']['rows'] + c['pl']['rows'])} ", head, name)
            self.assertNotIn(f"{whole(c['op']['mw'] + c['pl']['mw'])} MW", head, name)

    def test_one_state(self):
        c = self.c["texas_units"]
        self.assertIn(f"In every grid and Texas, the map holds {self.apart(c)}.", c["sentence"])

    def test_one_kind_reads_as_it_did(self):
        op, pl = self.c["operating_only"], self.c["planned_only"]
        self.assertIn(f"the map holds {whole(op['op']['rows'])} operating units of EIA's inventory of {self.v}, {whole(op['op']['mw'])} MW.", op["sentence"])
        self.assertIn(f"the map holds {whole(pl['pl']['rows'])} planned units of EIA's inventory of {self.v}, {whole(pl['pl']['mw'])} MW.", pl["sentence"])


class ThePins(unittest.TestCase):
    def test_every_figure_keeps_its_source(self):
        pm = src("site", "app", "map", "ProjectMap.tsx")
        i = pm.index("function Sentence(")
        s = pm[i:pm.index("function Key(", i)]
        self.assertGreaterEqual(s.count("<strong data-source={su}>"), 6)   # two counts and two MW apart, a count and a MW for one kind
        self.assertNotIn("op.mw + pl.mw", s)
        self.assertNotIn("generating units", s)

    def test_the_browser_check_expects_the_two_apart(self):
        c = src("site", "scripts", "check-map.mjs")
        self.assertIn("`${whole(op.rows)} operating units, ${whole(op.mw)} MW, and ${whole(pl.rows)} planned units, ${whole(pl.mw)} MW, of EIA", c)

    def test_the_method_note(self):
        note = src("docs", "methods", "map.md")
        self.assertIn("| The sentence: operating units and planned units, each with its MW |", note)
        self.assertNotIn("| The sentence: generating units and their MW |", note)


if __name__ == "__main__":
    unittest.main()
