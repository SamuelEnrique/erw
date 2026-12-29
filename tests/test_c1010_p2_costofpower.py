"""Chain 1010, Part 2, /cost-of-power (lane "sit", session 49101): the sentences of items SIT-13, SIT-14, SIT-15,
SIT-16, SIT-17, QRY-10 and QRY-11.

Energy Research Warehouse (ERW). Each sentence is drawn by the page's own code on the committed files, without a build
(site/scripts/c1010-cop-draw.mjs), and each is outside a closed fold unless the owner's list names a hover or a note.

  SIT-14  beside the headline of an ERCOT load: "Delivered, a load this size on Oncor's lines pays about USD N more per
          MWh. See the fold." N is not typed: it is Oncor's total of the fold "Delivery charges" for the load's size
          (the fold's own checked figure), rounded to the dollar. The headline's second small figure is labelled
          "Power per GPU-hour, energy only".
  SIT-15  the four ERCOT zones of a city-owned or cooperative utility (data/siting/tx_wires_rule.json): "A city or
          cooperative utility's zone. It is not open to retail choice: a load there pays the utility's own rate.", on
          each one's row of the All grids tab and beside the headline of a load there, where no wires utility's figure
          is drawn in its place.
  SIT-16  the page's decision on a node's band and the hover "at a node": a load settles at its load zone, "unless it
          registers with ERCOT as a controllable load, which is planned to be priced at its own node". The day the
          owner's list gives for the start was read in no document, so the words name the rule change read and say
          that the day is not held.
  SIT-17  under the regions title of the All grids tab: "None of these says that a gigawatt can connect at a place.
          That takes a study."
  QRY-10  the hover of the default power per GPU: "That is the most the server is rated to draw. Measured in
          language-model training it draws 7.92 kW, 22 percent less", the 7.92 the publisher's with its address, the
          22 worked out from it and the rated 10.2.
  SIT-13  the hover of the default overhead ratio: "That is an average of sites of every age."
  QRY-11  under the hub table of the All grids tab: "Two carbon rates stand on this page. The one above is EPA's for
          the area's plants in 2023. The one below is ERW's for the power used there in the last twelve months,
          imports included." The year is the page's file's; the regions files say what the one below is.

    python -m unittest tests.test_c1010_p2_costofpower -v
"""

import datetime as dt
import glob
import html as _html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
PAGE = "../app/cost-of-power/page.tsx"
ZONE_WORDS = "A city or cooperative utility's zone. It is not open to retail choice: a load there pays the utility's own rate."
STUDY_WORDS = "None of these says that a gigawatt can connect at a place. That takes a study."
NODE_WORDS = "unless it registers with ERCOT as a controllable load, which is planned to be priced at its own node"
DRAWN = {}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def zones():
    return json.loads(src("site", "data", "siting", "tx_wires_rule.json"))["utility_set"]


def words(h):
    return " ".join(_html.unescape(re.sub(r"<[^>]+>", "", h)).split())


def closed_fold_at(h, pos):
    """True when the place is inside a <details> drawn without `open`."""
    stack = []
    for m in re.finditer(r"<details\b([^>]*)>|</details>", h[:pos]):
        if m.group(0).startswith("</"):
            stack.pop()
        else:
            stack.append(not re.search(r"\bopen\b", m.group(1)))
    return any(stack)


def setUpModule():
    if not READY:
        return
    draws = [{"id": "default", "page": PAGE, "query": {}}, {"id": "mw500", "page": PAGE, "query": {"mw": "500"}},
             {"id": "caiso", "page": PAGE, "query": {"grid": "caiso"}}, {"id": "allgrids", "page": PAGE, "query": {"view": "allgrids"}}]
    draws += [{"id": z, "page": PAGE, "query": {"region": z}} for z in zones()]
    d = tempfile.mkdtemp(prefix="c1010_p2cop_")
    try:
        with open(os.path.join(d, "spec.json"), "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-cop-draw.mjs",
                              os.path.join(d, "spec.json"), os.path.join(d, "out.json")], capture_output=True, text=True, encoding="utf-8", timeout=900, cwd=SITE)
        if out.returncode != 0:
            raise AssertionError((out.stderr or out.stdout)[-3000:])
        with open(os.path.join(d, "out.json"), encoding="utf-8") as f:
            got = json.load(f)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    for k, v in got.items():
        if not isinstance(v, str):
            raise AssertionError(f"{k}: {v}")
        DRAWN[k] = v


def one(test, h, pattern):
    ms = list(re.finditer(pattern, h, re.S))
    test.assertEqual(len(ms), 1, pattern)
    return ms[0]


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class DeliveredOnOncorsLines(unittest.TestCase):
    """SIT-14, the sentence."""

    def line(self, key):
        h = DRAWN[key]
        m = one(self, h, r'<p[^>]*data-delivered="oncor"[^>]*>(.*?)</p>')
        return h, m

    def test_the_sentence_is_beside_the_headline_in_the_open(self):
        h, m = self.line("default")
        usd = one(self, m.group(1), r'data-delivered-usd="([\d.]+)">(\d+)<')
        self.assertEqual(words(m.group(1)), f"Delivered, a load this size on Oncor's lines pays about USD {usd.group(2)} more per MWh. See the fold.")
        self.assertFalse(closed_fold_at(h, m.start()))
        # beside the headline: after the summary sentence and before the year chart
        self.assertLess(h.index('data-summary="1"'), m.start())
        self.assertLess(m.start(), h.index('data-look="year-bars"'))

    def test_the_figure_is_the_folds_own_for_the_loads_size(self):
        for key, mw in (("default", 100), ("mw500", 500)):
            h, m = self.line(key)
            usd = one(self, m.group(1), r'data-delivered-usd="([\d.]+)">(\d+)<')
            fold = one(self, h, rf'data-check="dcd\|{mw}\|oncor:held" data-raw="([\d.]+)"')
            self.assertEqual(float(usd.group(1)), round(float(fold.group(1)), 2), key)
            self.assertEqual(int(usd.group(2)), round(float(fold.group(1))), key)
            self.assertGreater(float(fold.group(1)), 0)
            # the fold it sends the reader to is on the page
            self.assertIn("Delivery charges", words(h))

    def test_no_such_line_outside_texas(self):
        self.assertNotIn("data-delivered=", DRAWN["caiso"])
        self.assertNotIn("Oncor's lines", words(DRAWN["caiso"]))


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheGpuHourLabel(unittest.TestCase):
    """SIT-14, the second figure."""

    def test_the_headlines_figure_says_energy_only(self):
        t = words(DRAWN["default"])
        self.assertRegex(t, r"Power per GPU-hour, energy only ?USD ?\d\.\d{4}")
        self.assertIn('label: GPU_HOUR_LABEL }', src("site", "app", "cost-of-power", "page.tsx"))
        self.assertIn('export const GPU_HOUR_LABEL = "Power per GPU-hour, energy only";', src("site", "lib", "datacenter.ts"))


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheFourUtilityZones(unittest.TestCase):
    """SIT-15."""

    def test_the_file_names_four_zones(self):
        self.assertEqual(sorted(zones()), ["LZ_AEN", "LZ_CPS", "LZ_LCRA", "LZ_RAYBN"])

    def test_each_zones_row_of_all_grids_says_so(self):
        h = DRAWN["allgrids"]
        got = re.findall(r'<span[^>]*data-utility-zone="([^"]+)"[^>]*>(.*?)</span>', h, re.S)
        self.assertEqual(sorted(z for z, _ in got), sorted(zones()))
        for z, w in got:
            self.assertEqual(words(w), ZONE_WORDS, z)
        for m in re.finditer(r'data-utility-zone="([^"]+)"', h):
            # in the row's own head cell
            head = h.rfind("<th ", 0, m.start())
            self.assertIn(m.group(1), words(h[head:m.start()]))

    def test_a_load_in_one_is_told_beside_its_headline(self):
        for z in zones():
            h = DRAWN[z]
            m = one(self, h, rf'<p[^>]*data-utility-zone="{z}"[^>]*>(.*?)</p>')
            self.assertEqual(words(m.group(1)), f"{z}: {ZONE_WORDS}")
            self.assertFalse(closed_fold_at(h, m.start()), z)
            self.assertLess(h.index('data-summary="1"'), m.start(), z)
            # a wires utility's figure is not drawn as what a load there adds
            self.assertNotIn('data-delivered="oncor"', h, z)

    def test_no_other_zone_is_told_so(self):
        self.assertNotIn("data-utility-zone", DRAWN["default"])
        self.assertNotIn("data-utility-zone", DRAWN["caiso"])


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class AControllableLoad(unittest.TestCase):
    """SIT-16."""

    def test_the_decision_is_drawn_with_the_exception(self):
        t = words(DRAWN["default"])
        self.assertIn(f"a load settles at its load zone, {NODE_WORDS} (ERCOT's rule change NPRR1188, approved by the Commission on 21 November 2024, "
                      "https://www.ercot.com/mktrules/issues/NPRR1188; the day it starts is not held).", t)

    def test_the_hover_at_a_node_carries_the_same_words(self):
        page = src("site", "app", "cost-of-power", "page.tsx")
        self.assertIn('A load settles at its load zone ({x.region}), <span data-controllable-load="1">{CONTROLLABLE_LOAD_WORDS}</span>; a site behind', page)
        lib = src("site", "lib", "datacenter.ts")
        self.assertIn("export const CONTROLLABLE_LOAD_WORDS = `" + NODE_WORDS + " (ERCOT's rule change ${CONTROLLABLE_LOAD.nprr}, approved by the Commission on "
                      "${CONTROLLABLE_LOAD.approved}, ${CONTROLLABLE_LOAD.url}; the day it starts is not held)`;", lib)
        self.assertIn('export const CONTROLLABLE_LOAD = { nprr: "NPRR1188", approved: "21 November 2024", url: "https://www.ercot.com/mktrules/issues/NPRR1188" } as const;', lib)

    def test_the_list_and_the_method_note_say_it_in_the_same_words(self):
        line = (f"added to no figure: a load settles at its load zone, {NODE_WORDS} (ERCOT's rule change NPRR1188, approved by the Commission on "
                "21 November 2024, https://www.ercot.com/mktrules/issues/NPRR1188; the day it starts is not held).")
        self.assertIn(line + '" },', src("site", "lib", "decisions.ts"))
        self.assertIn(line + " (session 354)", src("docs", "methods", "datacenter_pays_algorithm.md"))


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class UnderTheRegionsTitle(unittest.TestCase):
    """SIT-17."""

    def test_the_sentence_stands_under_the_title_in_the_open(self):
        h = DRAWN["allgrids"]
        title = one(self, h, r"<h2[^>]*>Where the next gigawatts can go</h2>")
        m = one(self, h, r'<p[^>]*data-sr-study="1"[^>]*>(.*?)</p>')
        self.assertEqual(words(m.group(1)), STUDY_WORDS)
        self.assertEqual(h[title.end():m.start()], "")
        self.assertFalse(closed_fold_at(h, m.start()))


def gpu_server():
    m = re.search(r'export const GPU_SERVER = \{ rated_kw: ([\d.]+), gpus: (\d+), measured_kw: ([\d.]+), measured_url: "([^"]+)" \} as const;', src("site", "lib", "datacenter.ts"))
    if not m:
        raise AssertionError("GPU_SERVER is not in lib/datacenter.ts")
    return float(m.group(1)), int(m.group(2)), float(m.group(3)), m.group(4)


def hover(h, label):
    m = re.search(rf'<span[^>]*title="([^"]*)"[^>]*>{label}</span>', h)
    if not m:
        raise AssertionError(f"no hover on {label}")
    return _html.unescape(m.group(1))


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheServersRatedMaximum(unittest.TestCase):
    """QRY-10 on /cost-of-power."""

    def test_the_hover_says_rated_and_measured(self):
        rated, gpus, measured, url = gpu_server()
        less = round((1 - measured / rated) * 100)
        tip = hover(DRAWN["default"], "power per GPU")
        self.assertIn(f"That is the most the server is rated to draw. Measured in language-model training it draws {measured:g} kW, {less} percent less", tip)
        self.assertIn(url, tip)
        self.assertTrue(url.startswith("https://arxiv.org/abs/"))
        # what the item's own words give
        self.assertEqual((f"{measured:g}", less), ("7.92", 22))

    def test_the_rated_figure_is_the_defaults(self):
        rated, gpus, measured, url = gpu_server()
        lib = src("site", "lib", "datacenter.ts")
        value = float(re.search(r"gpu: \{ value: ([\d.]+), unit:", lib).group(1))
        self.assertEqual(round(rated / gpus, 3), value)
        self.assertIn(f"a maximum system power of {rated:g} kW, so {value:g} kW per GPU", hover(DRAWN["default"], "power per GPU"))
        self.assertLess(measured, rated)


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheOverheadSource(unittest.TestCase):
    """SIT-13: the first of the item's two sentences; its second gives a figure read in no document, and it is not typed."""

    def test_the_hover_says_what_the_average_is_of(self):
        tip = hover(DRAWN["default"], "overhead ratio")
        self.assertIn("the industry's average power usage effectiveness, 1.56. That is an average of sites of every age. Large operators report lower", tip)


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TwoCarbonRates(unittest.TestCase):
    """QRY-11."""

    def test_the_sentence_stands_between_the_two_tables_in_the_open(self):
        h = DRAWN["allgrids"]
        year = json.loads(src("site", "data", "siting", "carbon.json"))["data_year"]
        m = one(self, h, r'<p[^>]*data-two-carbon="(\d+)"[^>]*>(.*?)</p>')
        self.assertEqual(int(m.group(1)), year)
        self.assertEqual(words(m.group(2)), f"Two carbon rates stand on this page. The one above is EPA's for the area's plants in {year}. "
                         "The one below is ERW's for the power used there in the last twelve months, imports included.")
        self.assertFalse(closed_fold_at(h, m.start()))
        self.assertLess(h.index("</table>"), m.start())                                   # under the hub table
        self.assertLess(m.start(), h.index("Where the next gigawatts can go</h2>"))        # over the regions

    def test_the_one_above_is_epas_plants_of_that_year(self):
        c = json.loads(src("site", "data", "siting", "carbon.json"))
        self.assertEqual(c["egrid_table"], "egrid_power_plants")
        self.assertTrue(c["vintage"].endswith(str(c["data_year"])))
        # the default table draws that annual rate, not an hourly one
        self.assertNotIn("data-carbon-annual", DRAWN["allgrids"])
        self.assertIn("data-carbon-lb", DRAWN["allgrids"])

    def test_the_one_below_is_of_the_power_used_over_twelve_months(self):
        files = [p for p in glob.glob(os.path.join(SITE, "data", "siting", "regions", "*.json")) if not p.endswith("index.json")]
        self.assertGreater(len(files), 30)
        whole, n = 0, 0
        for p in files:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            s = json.dumps(d)
            for m in re.finditer(r'"intensity": \{"v": [\d.]+, "unit": "kgCO2/MWh", "period": "(\d{4}-\d\d-\d\d)\.\.(\d{4}-\d\d-\d\d)", "src": "([^"]+)"', s):
                n += 1
                a, b = dt.date.fromisoformat(m.group(1)), dt.date.fromisoformat(m.group(2))
                whole += 364 <= (b - a).days <= 365
                source = d["sources"][m.group(3)]
                # consumed CO2 over demand (EIA's estimates), or the ERW's derivation of the same: imports are in both
                self.assertIn(source["table"], ("eia930_more_emissions", "carbon_intensity_hourly"), p)
                if source["table"] == "eia930_more_emissions":
                    self.assertIn("consumed CO2 over demand", source["report"], p)
        self.assertGreater(n, 30)
        self.assertGreaterEqual(whole, n - 1)    # one place may hold fewer months


if __name__ == "__main__":
    unittest.main()
