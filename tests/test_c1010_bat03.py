"""Chain 1010, item BAT-03 (chain 1003's row C1003-25): the line of the highest and the lowest year carries no NPV, and
names Winter Storm Uri beside 2021.

Energy Research Warehouse (ERW). /cost-of-power/battery gave, in the line of the highest and the lowest whole year
held, scenario A's NPV on each year's revenue (USD 1.64 billion at 2021's, for the page's default battery). The sum was
right and the sentence left out that the one year is repeated in every year of the battery's life. The owner's list
(chain 1010, BAT-03): drop the NPV clause from that line and name Winter Storm Uri beside 2021. The "Price years"
choice in the box still prices the whole page, NPV included, on any year, and says which.

  1. the line holds no NPV: no "NPV", no result worked out for a year, and the year's revenue keeps its check key;
  2. beside 2021 at an ERCOT price point the line says "the year of Winter Storm Uri"; beside no other year, and at
     no other grid;
  3. the line as drawn (node, without a build; skipped where node or the site's packages are absent);
  4. the method note says the line gives no NPV.

    python -m unittest tests.test_c1010_bat03 -v
"""

import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
BATTERY = ("site", "app", "cost-of-power", "battery")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def years_line():
    """The line's own code: the file of its own it has since this item, without the comment at its head."""
    path = os.path.join(ROOT, *BATTERY, "Years.tsx")
    if not os.path.isfile(path):          # the parent commit: the line was a function of Scenarios.tsx
        sc = src(*BATTERY, "Scenarios.tsx")
        start = sc.index("function YearsLine(")
        return sc[start:sc.index("\nfunction ", start + 10)]
    return "\n".join(l for l in src(*BATTERY, "Years.tsx").splitlines() if not l.startswith("//"))


class TheLineOfTheYears(unittest.TestCase):
    def test_no_npv_in_the_line(self):
        line = years_line()
        self.assertNotIn("NPV", line)
        self.assertNotIn("resultOf(", line)
        self.assertNotIn("usd(", line)

    def test_the_revenue_is_the_figure_it_had(self):
        line = years_line()
        self.assertIn("<Num check={`series|price_years_by_window|${w.entity}|${w.variable}|${w.ts}`} raw={w.value}>{num(w.value)}</Num> per kW in {w.id.slice(5)}", line)
        self.assertIn('data-years-line="1"', line)
        self.assertEqual(len(re.findall(r"\{one\(bw\.(?:high|low)\)\}", line)), 2)
        self.assertIn("The &quot;Price years&quot; choice in the box prices the page on any of them.", line)

    def test_uri_is_named_beside_2021(self):
        line = years_line()
        self.assertIn("uriYear(w)", line)
        self.assertIn(", the year of Winter Storm Uri,", line)
        m = re.search(r"export const uriYear = \(w: \{ id: string; entity: string \}\) => (.+);", line)
        self.assertIsNotNone(m, "uriYear is one expression a test can read")
        self.assertIn('w.id === "year_2021"', m.group(1))
        self.assertIn('w.entity.startsWith("ercot:")', m.group(1))

    def test_the_page_draws_the_line_where_it_did(self):
        sc = src(*BATTERY, "Scenarios.tsx")
        self.assertIn('import { YearsLine } from "./Years";', sc)
        self.assertIn("<ContractLine cols={[cols.a, cols.b]} />\n      <YearsLine ws={ws} size={size} />", sc)
        self.assertNotIn("function YearsLine(", sc)


@unittest.skipUnless(shutil.which("node") and os.path.isdir(os.path.join(SITE, "node_modules")), "node or the site's packages are absent")
class TheLineAsDrawn(unittest.TestCase):
    def test_drawn(self):
        r = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "scripts/test-c1010-bat03.mjs"], cwd=SITE,
                           capture_output=True, text=True, encoding="utf-8", timeout=300)
        self.assertEqual(r.returncode, 0, (r.stdout or "")[-3000:] + (r.stderr or "")[-3000:])


class TheNote(unittest.TestCase):
    def test_the_method_note_says_the_line_gives_no_npv(self):
        n = src("docs", "methods", "battery_earns_algorithm.md")
        self.assertIn("The line gives no NPV", n)
        self.assertIn("the year of Winter Storm Uri", n)
        self.assertNotIn("each with scenario A's NPV on it, and,", n)

    def test_no_em_dash(self):
        for p in ((*BATTERY, "Scenarios.tsx"), (*BATTERY, "Years.tsx"), ("docs", "methods", "battery_earns_algorithm.md"),
                  ("tests", "test_c1010_bat03.py"), ("site", "scripts", "test-c1010-bat03.mjs")):
            self.assertNotIn(EM, src(*p), "/".join(p))


if __name__ == "__main__":
    unittest.main()
