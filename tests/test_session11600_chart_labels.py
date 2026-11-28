"""Session 11600 (chain 780): two charts whose labels were printed over each other on a phone.

The read of 28 November (docs/reviews/browser-read-2026-11-28.md, rows CH2 and CH3, with pictures) found, at 390 px:

- /cost-of-power, "Cost by year": the twelve years under the bars printed over each other, each about 29 px wide in a
  column of 19. The category chart of site/components/svgchart.tsx thinned its labels only from thirteen columns up.
- /emissions (the Grid tool's Clean view), the heat map of the cleanest hours: the hours stood end to end
  ("00:0003:0006:00") and on the legend's first words. The heat chart wrote a label every k-th column with no room
  between two, and placed the labels from the foot of the drawing, which is 16 px taller where the legend takes a
  second line.

Three lines of site/components/svgchart.tsx:

- a category chart in which two neighbours' labels would stand on each other (half of each, together, wider than a
  column by more than 15 percent) writes every k-th label, however few its columns; one whose neighbours have room,
  or nearly, writes all, as before (a long name beside a short one is left alone); thirteen columns and more thin
  as they did;
- a heat chart's column labels keep 6 px between one and the next;
- and stand right under the cells whatever the drawing's height.

    python -m pytest tests/test_session11600_chart_labels.py
"""
import json
import math
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EM = chr(0x2014)


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def text_width(s, size=12):
    """site/components/svgchart.tsx, textWidth: the chart's own estimate of a label's width."""
    return len(s) * size * 0.56


def every_k(labels, bw):
    """The category chart's rule as the file now writes it."""
    n = len(labels)
    widest = max([1] + [text_width(s, 11) for s in labels])
    clash = any((text_width(labels[i - 1], 11) + text_width(labels[i], 11)) / 2 > bw * 1.15 for i in range(1, n))
    return math.ceil((widest + 6) / bw) if n > 12 or clash else 1


class TheCategoryChart(unittest.TestCase):
    def setUp(self):
        self.chart = src("site", "components", "svgchart.tsx")

    def test_the_rule_as_written(self):
        self.assertIn("const textWidth = (s: string, size = 12) => s.length * size * 0.56;", self.chart)
        self.assertIn("const widestX = Math.max(1, ...x.map((s) => textWidth(s, 11)));", self.chart)
        self.assertIn("const clashX = x.some((s, i) => i > 0 && (textWidth(x[i - 1], 11) + textWidth(s, 11)) / 2 > bw * 1.15);", self.chart)
        self.assertIn("const everyK = every ?? (n > 12 || clashX ? Math.ceil((widestX + 6) / bw) : 1);", self.chart)
        self.assertNotIn("const everyK = every ?? (n > 12 ? ", self.chart)
        self.assertNotIn("Math.ceil(widestX / bw)", self.chart)             # row CH9: no thinning without room between two

    def test_dates_of_one_width_keep_room_between_them(self):
        # row CH9: 28 days at 390 px, a column of about 4.74 px; every 13th date was written, 13 columns being 61.62 px
        # and a date 61.6 px by the chart's estimate: end to end, and as drawn 3 px on each other
        days = [f"2021-01-{d:02d}" for d in range(24, 32)] + [f"2021-02-{d:02d}" for d in range(1, 21)]
        self.assertEqual(len(days), 28)
        bw = 61.62 / 13
        self.assertEqual(math.ceil(text_width(days[0], 11) / bw), 13)       # as it was
        k = every_k(days, bw)
        self.assertGreater(k, 13)
        self.assertGreaterEqual(k * bw - text_width(days[0], 11), 5.9)      # 6 px between one date and the next written

    def test_twelve_years_on_a_phone_are_thinned(self):
        years = [str(y) for y in range(2015, 2027)]
        self.assertEqual(len(years), 12)
        # as seen at 390 px: a column of 19 px, a year about 25 px wide by the chart's estimate
        k = every_k(years, 19)
        self.assertEqual(k, 2)
        self.assertLess(text_width("2015", 11), k * 19)   # a label now has room before the next one written

    def test_labels_that_fit_are_all_written_as_before(self):
        years = [str(y) for y in range(2015, 2027)]
        self.assertEqual(every_k(years, 70), 1)           # a wide screen
        self.assertEqual(every_k(years, 22), 1)           # nearly: within 15 percent, as before
        self.assertEqual(every_k(["Wind", "Solar", "Gas"], 100), 1)

    def test_a_long_name_beside_short_ones_is_left_alone(self):
        # "Natural gas" (about 68 px) is wider than a column of 50 px, but no two neighbours meet: half of it and half
        # of "Coal" are 46 px together. Every name is written, as before this change
        names = ["Coal", "Natural gas", "Wind", "Solar", "Hydro"]
        self.assertGreater(text_width("Natural gas", 11), 50 * 1.15)
        self.assertEqual(every_k(names, 50), 1)
        # two long names side by side do meet, and the chart writes every second
        self.assertEqual(every_k(["Natural gas", "Pumped hydro", "Wind"], 50), 2)

    def test_thirteen_columns_and_more_thin_by_the_widest_label_and_its_room(self):
        months = [f"2026-{m:02d}" for m in range(1, 13)] + ["2027-01"]
        for bw in (20, 45, 80):
            self.assertEqual(every_k(months, bw), math.ceil((text_width("2026-01", 11) + 6) / bw))
        self.assertEqual(every_k(months, 80), 1)                             # columns with room: every label, as before


class TheHeatChart(unittest.TestCase):
    def setUp(self):
        self.chart = src("site", "components", "svgchart.tsx")

    def test_the_labels_keep_room_between_them(self):
        self.assertIn("const everyC = Math.max(1, Math.ceil((Math.max(1, ...cols.map((c) => textWidth(c, 11))) + 6) / cw));", self.chart)
        # 24 hours on a phone: a cell about 11 px, an hour about 31 px: every fourth hour, where every third stood end to end
        cw = (358 - 80 - 10) / 24
        self.assertEqual(max(1, math.ceil((text_width("00:00", 11) + 6) / cw)), 4)
        self.assertEqual(max(1, math.ceil(text_width("00:00", 11) / cw)), 3)
        # on a wide screen every hour is written, as before
        self.assertEqual(max(1, math.ceil((text_width("00:00", 11) + 6) / 45)), 1)

    def test_the_labels_stand_under_the_cells_whatever_the_height(self):
        self.assertIn('{cols.map((c, j) => (j % everyC === 0 ? <text key={c} x={L + j * cw + cw / 2} y={TOP + rows.length * ch + 14} textAnchor="middle" fontSize="11" fill="var(--color-ink)">{c}</text> : null))}', self.chart)
        self.assertNotIn("y={height - BOT + 14}", self.chart)
        # where the legend is one line the place is the one it was: height - BOT + 14 with height = TOP + rows * ch + BOT
        self.assertIn("const height = TOP + rows.length * ch + BOT + (split ? 16 : 0);", self.chart)

    def test_no_em_dash(self):
        self.assertNotIn(EM, self.chart)


class TheBandChart(unittest.TestCase):
    """Row CH8 of the read of 28 November: the dates under /supply's storage charts ran together ("2 Jan27 Mar").

    The band chart writes its first label from the left edge and the others about their middles, with no room
    between two: measured on production, the second stood 6 px on the first at 1280 px and 10 px at 390 px, and the
    others had 0 to 6 px between them. A label now has the widest's width, or the first's whole width and half the
    widest's, and 6 px.
    """

    def setUp(self):
        self.chart = src("site", "components", "svgchart.tsx")

    def every_k(self, labels, plot):
        n = len(labels)
        widest = max([1] + [text_width(s, 11) for s in labels])
        need = max(widest, text_width(labels[0], 11) + widest / 2) + 6
        return max(1, math.ceil(n * need / plot))

    def gaps(self, labels, plot, k):
        """The room between neighbouring labels as the chart places them: the first from the left, the rest centred."""
        n = len(labels)
        at = [i for i in range(n) if i % k == 0]
        box = []
        for i in at:
            x = i / max(1, n - 1) * plot
            w = text_width(labels[i], 11)
            box.append((x, x + w) if i == 0 else (x - w / 2, x + w / 2))
        return [round(box[j + 1][0] - box[j][1], 1) for j in range(len(box) - 1)]

    def test_the_rule_as_written(self):
        self.assertIn("const widestB = Math.max(1, ...x.map((s) => textWidth(s, 11)));", self.chart)
        self.assertIn('const everyK = Math.max(1, Math.ceil((n * (Math.max(widestB, textWidth(x[0] ?? "", 11) + widestB / 2) + 6)) / (plotR - L)));', self.chart)
        self.assertNotIn("const everyK = Math.max(1, Math.ceil((n * Math.max(1, ...x.map((s) => textWidth(s, 11)))) / (plotR - L)));", self.chart)
        # the first label is still written from the left edge, the others about their middles
        self.assertIn('textAnchor={i === 0 ? "start" : "middle"}', self.chart)

    def test_fifty_two_weeks_on_a_phone_and_on_a_wide_screen(self):
        weeks = ["2 Jan", "9 Jan", "16 Jan", "23 Jan", "30 Jan", "6 Feb", "13 Feb", "20 Feb", "27 Feb", "6 Mar", "13 Mar", "20 Mar", "27 Mar"] + [f"{d} Xxx" for d in range(10, 49)]
        self.assertEqual(len(weeks), 52)
        for plot, old_k in ((174, 12), (328, 6)):
            # the rule as it was: neighbours had no room, and the second label stood on the first
            widest = max(text_width(s, 11) for s in weeks)
            was = max(1, math.ceil(len(weeks) * widest / plot))
            self.assertEqual(was, old_k)
            self.assertLess(min(self.gaps(weeks, plot, was)), 0)
            k = self.every_k(weeks, plot)
            self.assertGreater(k, was)
            self.assertGreaterEqual(min(self.gaps(weeks, plot, k)), 5.9, (plot, k, self.gaps(weeks, plot, k)))

    def test_few_labels_with_room_are_all_written(self):
        self.assertEqual(self.every_k(["Jan", "Feb", "Mar", "Apr"], 400), 1)


def node(js):
    exe = shutil.which("node")
    if not exe:
        raise unittest.SkipTest("node is not on this machine")
    r = subprocess.run([exe, "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        if "ERR_UNKNOWN_FILE_EXTENSION" in r.stderr:
            raise unittest.SkipTest("this node does not read TypeScript files")
        raise AssertionError(r.stderr[-800:])
    return json.loads(r.stdout.strip().splitlines()[-1])


class TheNamesAtTheFoot(unittest.TestCase):
    """Row CH9 of the read of 28 November: /research, the card "Impact of an event on a series". Both lines end near
    zero, so both names stand at the plot's foot; the last date under the plot is centred on its column and runs
    past the plot's right edge, and the lower name was printed on it. The names keep above the dates' band when the
    last date reaches their column."""
    HEIGHT, BOT, TOP = 340, 30, 24

    def setUp(self):
        self.chart = src("site", "components", "svgchart.tsx")
        self.lib = src("site", "lib", "chartwrap.ts")

    def test_the_rule_as_written(self):
        self.assertIn("stackNames(ends, height - 6);", self.chart)                 # the first placing, as it was
        self.assertIn("const namesFoot = height - BOT - 3;", self.chart)
        self.assertIn("if (!small && lastRight > endX - 2 && ends.some((e) => e.y + 13 * (e.lines.length - 1) > namesFoot)", self.chart)
        self.assertIn("&& ends.reduce((a, e) => a + e.lines.length, 0) * 13 <= namesFoot - TOP) stackNames(ends, namesFoot, true);", self.chart)
        self.assertIn("export function stackNames<T extends { y: number; lines: string[] }>(names: T[], bottom: number, always = false): T[] {", self.lib)
        self.assertIn("if (always || names.some((e) => e.lines.length > 1)) {", self.lib)

    def placed(self, names, bottom, always):
        return node("const w = await import('./lib/chartwrap.ts'); const e = " + json.dumps(names) + ";"
                    f"console.log(JSON.stringify(w.stackNames(e, {bottom}, {'true' if always else 'false'}).map((x) => [x.k, x.y, x.lines.length])));")

    def test_two_names_at_zero_keep_above_the_dates(self):
        foot = self.HEIGHT - self.BOT - 3
        zero = self.HEIGHT - self.BOT                       # where a line that ends at zero has its name
        dates_top = self.HEIGHT - self.BOT + 16 - 9         # the top of the dates' glyphs
        for names in ([{"k": 0, "y": zero, "lines": ["a"]}, {"k": 1, "y": zero - 1, "lines": ["b"]}],
                      [{"k": 0, "y": zero, "lines": ["a", "b"]}, {"k": 1, "y": zero - 1, "lines": ["c", "d"]}]):
            was = self.placed(names, self.HEIGHT - 6, False)
            self.assertTrue(any(y + 13 * (lines - 1) + 4 > dates_top for _, y, lines in was), was)   # the fault: a name's baseline in the dates' band
            now = self.placed(names, foot, True)
            for _, y, lines in now:
                self.assertLessEqual(y + 13 * (lines - 1) + 4, dates_top - 1, now)                 # each name's last baseline is above the dates
            ys = sorted((y, lines) for _, y, lines in now)
            for (y0, l0), (y1, _) in zip(ys, ys[1:]):
                self.assertGreaterEqual(y1 - y0, 13 * l0, now)                                     # and no name stands on another

    def test_names_clear_of_the_dates_are_placed_as_before(self):
        names = [{"k": 0, "y": 60, "lines": ["a"]}, {"k": 1, "y": 120, "lines": ["b"]}]
        self.assertEqual(self.placed(names, self.HEIGHT - self.BOT - 3, True), [[0, 60, 1], [1, 120, 1]])
        low = [{"k": 0, "y": 300, "lines": ["a"]}, {"k": 1, "y": 305, "lines": ["b"]}]
        self.assertEqual(self.placed(low, self.HEIGHT - 6, False), [[0, 300, 1], [1, 313, 1]])    # one-line names without `always`: untouched by the foot


if __name__ == "__main__":
    unittest.main()
