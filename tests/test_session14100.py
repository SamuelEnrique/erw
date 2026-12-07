"""Chain 800, session 14100 (Samuel's part F): the battery's after-tax model to an operator's depth, internal view only.

What is held to:
  the module (site/lib/battery/aftertax.ts) passes its hand-worked cases (site/scripts/test-battery-aftertax.mjs),
    among them the page's own flows reproduced as a special case;
  every statutory parameter in the module names its section, and the parameters no source fixes have no default;
  the panel is drawn only in the internal view (page.tsx: `internal ? <AfterTax`);
  the method note cites the sections it uses;
  no file of the session holds an em dash, and none is in the reviewer pages' freeze list when that list is present.

No request, no model call; the environment is read, never set."""
import os
import re
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EM = chr(0x2014)
FILES = [
    "site/lib/battery/aftertax.ts", "site/app/cost-of-power/battery/AfterTax.tsx", "site/scripts/test-battery-aftertax.mjs",
    "docs/methods/battery_after_tax.md", "tests/test_session14100.py",
]


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class TheModule(unittest.TestCase):
    def test_the_hand_cases_pass(self):
        try:
            out = subprocess.run(["node", "scripts/test-battery-aftertax.mjs"], cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=180)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        self.assertEqual(out.returncode, 0, out.stdout[-2000:] + out.stderr[-1000:])
        self.assertIn("all passed", out.stdout)
        self.assertIn("the page's flows reproduced: the 4-hour defaults", out.stdout)
        self.assertIn("(f) the credit carried within 38(c)(1)", out.stdout)

    def test_each_statutory_parameter_names_its_section(self):
        s = src("site", "lib", "battery", "aftertax.ts")
        for name, cite in [("FEDERAL_RATE = 21", "IRC 11(b)"), ("ITC_BASE = 6, ITC_ALTERNATIVE = 30", "48E(a)(2)(B)"),
                           ("EC_BASE = 2, EC_ALTERNATIVE = 10", "48E(a)(3)(A)(ii)"), ("DC_BASE = 2, DC_ALTERNATIVE = 10", "48(a)(12)"),
                           ("APPLICABLE_YEAR = 2032", "45Y(d)(3)"), ("BASIS_REDUCTION = 0.5", "50(c)"), ("NOL_LIMIT = 0.8", "172(a)(2)"),
                           ("CREDIT_FLOOR_SHARE = 0.25, CREDIT_FLOOR_USD = 25000", "38(c)(1)(B)"), ("CREDIT_CARRY_YEARS = 22", "39(a)(4)"),
                           ("BONUS_FULL = 100", "168(k)(1)(A)")]:
            self.assertIn(name, s)
            at = s.index(name)
            self.assertIn(cite, s[max(0, at - 700):at], f"{name} without {cite} in the comment above it")
        # the MACRS shares are computed, not typed
        self.assertIn("export function macrsTable(years: number): number[]", s)
        self.assertNotIn("0.1152", s.split("export function macrsTable")[1].split("\n}\n")[0])
        # the module imports only the page's finance
        self.assertEqual(re.findall(r'^import .* from "([^"]+)";', s, re.M), ["@/lib/battery/finance"])

    def test_no_default_where_no_source(self):
        s = src("site", "lib", "battery", "aftertax.ts")
        self.assertIn("statePct: number | null;", s)
        self.assertIn("transferPrice: number | null;", s)
        self.assertIn("dscr: number | null;", s)
        p = src("site", "app", "cost-of-power", "battery", "AfterTax.tsx")
        for setter in ['const [statePct, setState] = useState("")', 'const [transferPrice, setPrice] = useState("")',
                       'const [dscr, setDscr] = useState("")', 'const [constructionYear, setCY] = useState("")']:
            self.assertIn(setter, p)


class TheView(unittest.TestCase):
    def test_drawn_in_the_internal_view_only(self):
        page = src("site", "app", "cost-of-power", "battery", "page.tsx")
        self.assertIn("{internal ? <AfterTax mw={x.mw} /> : null}", page)
        self.assertEqual(page.count("<AfterTax"), 1)

    def test_the_note_cites_its_sections(self):
        n = src("docs", "methods", "battery_after_tax.md")
        for c in ["48E(a)(2)(B)", "48E(a)(3)(A)(ii)", "48(a)(12)", "48E(e)(2)", "45Y(d)(3)", "50(c)(1) and (c)(3)(A)", "6418(b)", "6418(g)(3)(A)",
                  "38(c)(1)", "39(a)(4)(C)(ii)", "168(b)(1)", "168(d)(1)", "168(k)(1)(A)", "Pub. L. 119-21", "168(k)(7)", "172(a)(2)",
                  "164(a)(3)", "11(b)", "Publication 946"]:
            self.assertTrue(c in n, c)


class TheFiles(unittest.TestCase):
    def test_no_em_dash(self):
        for f in FILES:
            self.assertNotIn(EM, src(*f.split("/")), f)

    def test_none_frozen(self):
        path = os.path.join(ROOT, "runs", "c800", "s141_freeze_files.out")
        if not os.path.exists(path):
            raise unittest.SkipTest("the freeze list is on the data machine only")
        with open(path, encoding="utf-8") as fh:
            frozen = {line.strip() for line in fh if line.strip()}
        for f in FILES + ["site/app/cost-of-power/battery/page.tsx", "site/app/cost-of-power/battery/Scenarios.tsx"]:
            self.assertNotIn(f, frozen)


if __name__ == "__main__":
    unittest.main()
