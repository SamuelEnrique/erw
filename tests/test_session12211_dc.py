"""Chain 800, session 12211: the hostile read of 4 December 2026 (docs/reviews/scv-2026-12-04/hostile-read.md), rows D3
and D5 to D15, on /cost-of-power ("Datacenters") and its All grids view. Samuel's word of 4 December 2026: each fault
mended with a test. One test a fault; each reads the source files the page is built from, and where a count is printed,
recounts it from the page's own data files. No request, no model call, no build.

    python -m unittest tests.test_session12211_dc -v
"""

import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DASHES = (chr(0x2014), chr(0x2013))
VIEW = ("site", "app", "cost-of-power", "AllGridsView.tsx")
NODES = ("site", "app", "cost-of-power", "AllGridsNodes.tsx")
FORM = ("site", "app", "cost-of-power", "AllGridsForm.tsx")
SITING = ("site", "lib", "siting.ts")
PAGE = ("site", "app", "cost-of-power", "page.tsx")
VALUES = ("site", "scripts", "check-values.mjs")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def whole_rule():
    m = re.search(r"const whole = /(.+)/\.test\(check\);", src(*VALUES))
    assert m, "the whole-number rule of check-values"
    return re.compile(m.group(1))


def headroom_cell():
    v = src(*VIEW)
    start = v.index("function HeadroomTd(")
    return v[start:v.index("\nfunction ", start + 1)]


class D5GeneratorQueueMonths(unittest.TestCase):
    def test_the_head_says_whose_months(self):
        s = src(*SITING)
        self.assertIn('{ id: "connect", head: "Generator queue, median months", unit: "months",', s)
        self.assertNotIn('head: "Time to connect"', s)

    def test_whole_months_and_no_stray_unit(self):
        v = src(*VIEW)
        self.assertIn('const months = (v: number) => Math.round(v).toLocaleString("en-US");', v)
        self.assertIn("<Months check={`allgrids|connect|${r.id}`} v={g.median}", v)
        self.assertIn("<Months check={`allgrids|connect|${hub.id}`} v={con.gen.median}", v)
        self.assertIn("raw={c.gen.median}>{months(c.gen.median)}</Num>", v)
        self.assertNotIn("/> mo</span>", v)
        self.assertNotIn("{two(c.gen.median)}", v)
        self.assertIn('c.id === "connect" ? months(v) : two(v)', v)
        self.assertIn('c.id === "connect" ? months(vb - va) : two(vb - va)', v)
        # the line under the figure starts a word of its own: "large load:", never run into the figure's unit
        self.assertIn('{" "}\n      <span className="block text-xs" data-connect-load="1">\n        large load: ', v.replace("\r\n", "\n"))

    def test_the_value_check_reads_them_whole(self):
        w = whole_rule()
        for k in ("allgrids|connect|ercot:HB_HUBAVG", "allgrids|col|connect|caiso:TH_SP15_GEN-APND|flat", "allgrids|diff|connect|ercot:HB_HUBAVG|spp:SPPNORTH_HUB|flat"):
            self.assertTrue(w.search(k), k)
        for k in ("allgrids|energy|ercot:HB_HUBAVG|da", "allgrids|col|energy|ercot:HB_HUBAVG|flat", "allgrids|diff|allin|a|b|flat"):
            self.assertFalse(w.search(k), k)


class D9PricedRows(unittest.TestCase):
    def test_the_count_line_leads_with_the_priced_rows(self):
        v = src(*VIEW)
        line = v[v.index('data-allgrids-count={x.rows}'):v.index("<RowToggle ")]
        self.assertLess(line.index('check="allgrids|rows|priced"'), line.index('check="allgrids|rows|hubs"'))
        self.assertIn('check="allgrids|rows|pricedgrids"', line)
        self.assertIn("of the {GRID_ORDER.length} grids", line)
        self.assertNotIn("Every hub and load zone the page&apos;s price files hold, and the grids they do not price", v)
        self.assertIn("priced = pricedRows(SITING_DC, SITING_FILES)", v)

    def test_the_keys_are_counted_again(self):
        s = src(*SITING)
        self.assertIn("export function pricedRows(dc: DC, f: Files)", s)
        self.assertIn('if (p[1] === "rows" && (p[2] === "priced" || p[2] === "pricedgrids")) {', s)

    def test_the_counts_on_this_build(self):
        # the page's own index: a region of a priced grid holds a day-ahead or a real-time side; the other rows are blank
        idx = json.loads(src("site", "data", "datacenter", "index.json"))
        priced = {g: sum(1 for r in v["regions"] if r.get("da") or r.get("rt")) for g, v in idx["grids"].items()}
        self.assertGreater(sum(priced.values()), 0)
        self.assertLess(len([g for g, n in priced.items() if n]), 7)


class D10ThreeParts(unittest.TestCase):
    def test_the_head_names_the_three_parts(self):
        s, n = src(*SITING), src(*NODES)
        self.assertIn('{ id: "allin", head: "Energy + transmission + capacity", unit: "USD per MWh", tables: [],', s)
        self.assertNotIn('head: "All-in"', s)
        self.assertIn('allin: "Energy + transmission + capacity"', n)
        self.assertNotIn('allin: "All-in"', n)
        self.assertIn('allin: "energy, transmission and capacity added"', s)

    def test_no_all_in_word_a_reader_sees_on_the_view(self):
        v = src(*VIEW)
        for words in ("per MWh all-in, USD", "A year all-in, USD", "has no all-in figure", "Counted as zero in the all-in figure"):
            self.assertNotIn(words, v)


class D11ReserveMarginFirst(unittest.TestCase):
    def test_the_reserve_margin_leads_and_capacity_is_named_as_installed(self):
        cell = headroom_cell()
        self.assertLess(cell.index('data-headroom-reserve="1"'), cell.index('data-headroom-planned="1"'))
        self.assertIn(">installed capacity <Num check={`allgrids|capratio|${r.id}`}", cell)
        self.assertIn("% over the {c.peakYear} peak, at rating</Tp>", cell)
        self.assertNotIn("% above peak</Tp>", cell)


class D12ScarceTitle(unittest.TestCase):
    def test_the_section_asks_what_it_answers(self):
        p = src(*PAGE)
        self.assertIn('<ToolSection title="How often was power scarce?" id="there">', p)
        self.assertNotIn('title="Will the power be there?"', p)
        self.assertIn('"How often was power scarce?"', src("site", "scripts", "check-datacenter-scenarios.mjs"))
        self.assertIn('"How often was power scarce?"', src("site", "scripts", "check-datacenter.mjs"))


class D7NoProcessWords(unittest.TestCase):
    def test_no_machine_session_or_file_in_the_views_hovers(self):
        v, s, f = src(*VIEW), src(*SITING), src(*FORM)
        for words in ("the data machine found", "(session 681)", "(session 408's rule)", "(lib/datacenter.ts)", "filled one session at a time"):
            self.assertNotIn(words, v)
        self.assertNotIn("the data machine's, by each generator's", v)
        self.assertNotIn("050-night-23-october-code-allgrids.md", s)
        self.assertNotIn("(lib/datacenter/answers.ts, SCARCITY_USD)\",", s)
        self.assertNotIn('own hourly files (lib/datacenter.ts, as', s)
        self.assertNotIn("(lib/datacenter.ts, DEFAULTS.mw)", f)
        self.assertIn('const PROMPT = "an assumption the ERW\'s owner set on 22 October 2026, not a measured figure";', s)


class NoDashes(unittest.TestCase):
    def test_no_em_or_en_dash_in_what_the_session_wrote(self):
        for p in (VIEW, NODES, FORM, SITING, PAGE, VALUES, ("tests", "test_session12211_dc.py")):
            t = src(*p)
            for d in DASHES:
                self.assertNotIn(d, t, p)


if __name__ == "__main__":
    unittest.main()
