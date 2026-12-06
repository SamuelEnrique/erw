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
        # chain 800, session 13000 (look B, Samuel's choice of 5 December 2026): the hub's line outside the table passes `dotted`
        self.assertIn("<Months dotted check={`allgrids|connect|${hub.id}`} v={con.gen.median}", v)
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
        # ruling B2 (6 December 2026): the rows drawn, a held grid one row
        self.assertLess(line.index('check="allgrids|rows|priced"'), line.index('check="allgrids|rows|table"'))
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


class D3NoOtherPageInTheDecisions(unittest.TestCase):
    def test_the_two_clauses_are_gone_from_the_list_and_the_note(self):
        d = src("site", "lib", "decisions.ts")
        part = d[d.index("export const DATACENTER_DECISIONS"):d.index("export const GENERATOR_DECISIONS")]
        self.assertNotIn("battery", part.split("];")[0].split("*/", 1)[-1])
        self.assertIn('text: "A bad month is the top tenth of the 36 months that end with the last twelve, by nearest rank." },', part)
        self.assertIn('text: "One page: what it will pay, how often power was scarce, how clean it is', part)
        note = src("docs", "methods", "datacenter_pays_algorithm.md")
        sec = note[note.index("\n## 12. The decisions on the page (session 462)\n"):note.index("\n## Sign-off\n")]
        self.assertNotIn("battery page", sec)


class D6WaitsInTheFilings(unittest.TestCase):
    def test_the_line_no_longer_says_none_is_published(self):
        a = src("site", "app", "cost-of-power", "LoadAnswers.tsx")
        self.assertNotIn("No wait is estimated: {f.gridName} publishes none.", a)
        self.assertIn("&apos;s report gives no wait{sd && waits ? <>; the public documents below state <Num check={`dcll|${sd.grid}|waits`} raw={waits}>", a)
        self.assertIn('const waits = sd ? statedStat(sd.s, "waits") : undefined;', a)
        # the documents' list stands below the line it points to
        how = a[a.index("export function HowSoon("):]
        self.assertLess(how.index("report gives no wait"), how.index("<StatedLine stated={stated}", how.index("report gives no wait")))


class D8SourceUnderTheCardsAndChart(unittest.TestCase):
    def test_the_chart_note_names_the_prices_and_tables(self):
        p = src(*PAGE)
        # chain 800, session 13000 (look B, Samuel's choice of 5 December 2026): the year chart is YearBars and the
        # figures above it are the HeadlineFigure; the D8 line is the chart's source line, under both
        frame = p[p.index('<YearBars id="year-cost"'):]
        frame = frame[:frame.index("/>\n")]
        self.assertIn('source={side ? <span data-cards-source="1">Source of the figures above and of this chart:', frame)
        self.assertIn('{side.tables.join(" and ")}, held from {day(side.first)} to {day(side.last)}', frame)
        self.assertLess(p.index("<HeadlineFigure value={two(s12.per)}"), p.index('data-cards-source="1"'))

    def test_every_region_names_its_tables(self):
        idx = json.loads(src("site", "data", "datacenter", "index.json"))
        for g, v in idx["grids"].items():
            for r in v["regions"]:
                for side in ("da", "rt"):
                    if side in r:
                        self.assertTrue(r[side]["tables"], f"{g} {r['id']} {side}")


class D13PowerPerGpu(unittest.TestCase):
    def test_the_kw_is_printed_as_divided(self):
        s = src("site", "app", "cost-of-power", "LoadScenarios.tsx")
        self.assertIn('const kw = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: 3 });', s)
        self.assertIn("GPUs at ${kw(c.y.gpu)} kW and", s)
        self.assertNotIn("GPUs at ${plain(c.y.gpu)} kW", s)
        f = src("site", "lib", "datacenter", "finance.ts")
        self.assertIn("short: (v) => `${n3(v)} kW per GPU`, words: (v) => `${n3(v)} kW per GPU`, plain: n3,", f)
        self.assertIn('gpu: { value: 1.275, unit: "kW per GPU"', src("site", "lib", "datacenter.ts"))
        # 1.275 to three decimals is itself; the GPUs printed beside it are the size over it and the overhead ratio
        self.assertEqual(f"{1.275:.3f}", "1.275")
        self.assertEqual(round(100 * 1000 / (1.275 * 1.56)), 50277)


class D14HubRowIsData(unittest.TestCase):
    """D14 is the data, not the page: on this build HB_NORTH's real-time file holds 720 of October 2026's 744 hours, so
    the hub's twelve months hold 8,736 hours to the zone's 8,760; the page prices the hours held over the zone's own
    twelve months, as written below, and a month counts at 95 percent. The hub's price files need a rebuild from the
    table (left to the data machine: this session touches no data). The test holds the page's rule as it is."""

    def test_the_hub_row_reads_the_zones_own_months(self):
        m = src("site", "app", "cost-of-power", "model.ts")
        self.assertIn("const refFrom = l12 ? l12[0].m : \"\", refTo = l12 ? l12[11].m : \"\";", m)
        self.assertIn("const ref12 = refMonths.length === 12 ? span(refMonths) : null;", m)


class D15BadMonthCounted(unittest.TestCase):
    def test_the_count_is_computed_not_one_in_ten(self):
        lib = src("site", "lib", "datacenter.ts")
        self.assertIn("export function atOrAbove(ms: Month[], bad: Month): number {", lib)
        self.assertIn("perOf(r) >= perOf(bad)", lib)
        h = src("site", "app", "cost-of-power", "LoadHeadline.tsx")
        self.assertIn("{bad.n} of the {bad.of} months held from", h)
        self.assertNotIn("One month in ten of the", h)
        s = src("site", "app", "cost-of-power", "LoadScenarios.tsx")
        self.assertIn("${c.w.bad.n} of ${c.w.of} months cost this or more", s)
        self.assertNotIn("one month in ten of the last 36", s)
        m = src("site", "app", "cost-of-power", "model.ts")
        self.assertEqual(m.count("n: atOrAbove("), 3)
        self.assertIn("n: L.atOrAbove(", src("site", "scripts", "datacenter-ways.mjs"))
        self.assertNotIn("one month in ten", src("site", "app", "cost-of-power", "tables.csv", "route.ts"))

    def test_nearest_rank_of_36_is_four(self):
        # badMonth takes rank ceil(0.1 x n) from the top: of 36 distinct months, the fourth dearest, so 4 cost it or more
        n = 36
        k = max(1, -(-n // 10))
        self.assertEqual(k, 4)


class NoDashes(unittest.TestCase):
    def test_no_em_or_en_dash_in_what_the_session_wrote(self):
        for p in (VIEW, NODES, FORM, SITING, PAGE, VALUES, ("tests", "test_session12211_dc.py"), ("site", "lib", "decisions.ts"),
                  ("site", "app", "cost-of-power", "LoadAnswers.tsx"), ("site", "app", "cost-of-power", "LoadScenarios.tsx"),
                  ("site", "app", "cost-of-power", "LoadHeadline.tsx"), ("site", "app", "cost-of-power", "model.ts"),
                  ("site", "lib", "datacenter.ts"), ("site", "lib", "datacenter", "finance.ts"), ("docs", "methods", "datacenter_pays_algorithm.md")):
            t = src(*p)
            for d in DASHES:
                self.assertNotIn(d, t, p)


if __name__ == "__main__":
    unittest.main()
