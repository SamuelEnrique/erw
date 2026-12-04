"""Chain 810 (sessions 12600 and 12601, 4 December 2026): the ERW's mark is the three bars.

Samuel's ruling of 30 November 2026: the mark is the three bars from the character's chest, with no circle and no
square around it, in the proportions he approved on the poster and the pitch deck. What is held to:

  in a 100 by 100 box the three bars have their left edges at x = 10, their tops at y = 13, 41.5 and 70, each 17 high,
    widths 80, 56 and 80, corner radius 2.72, in every file of the mark, in the header, in the icon and in the motion frame;
  the colors: cardinal on white or fog, ink for one-color use, white on cardinal;
  nothing stands behind the bars except in the two on-cardinal files (a plain ground) and the favicon (a cardinal tile
    with the old icon's radius, 3 of 32);
  the lockup: the word begins a quarter of the bars' width after them, in ink, as outlines (no text, no font needed);
  docs/ and site/public/ hold the same files, and each is what docs/brand/mark-2026-12-04/build_mark.py writes;
  the old E's files are kept and said to be retired.
"""

import json
import os
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EM = chr(0x2014)
SVG = "{http://www.w3.org/2000/svg}"
CARDINAL, INK, WHITE = "#8C1515", "#2E2D29", "#FFFFFF"
BARS = [("10", "13", "80", "17", "2.72"), ("10", "41.5", "56", "17", "2.72"), ("10", "70", "80", "17", "2.72")]
FOLDERS = (("docs", "brand"), ("site", "public", "brand"))
# file: the bars' color, the ground behind them (None, or its color and radius), the word's color (None: no word)
FILES = {
    "erw-mark-bars.svg": (CARDINAL, None, None),
    "erw-mark-bars-ink.svg": (INK, None, None),
    "erw-mark-bars-on-cardinal.svg": (WHITE, (CARDINAL, None), None),
    "erw-lockup.svg": (CARDINAL, None, INK),
    "erw-lockup-on-cardinal.svg": (WHITE, (CARDINAL, None), WHITE),
    "erw-favicon.svg": (WHITE, (CARDINAL, "9.375"), None),
}


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def record():
    return json.loads(src("docs", "brand", "mark-2026-12-04", "letters.json"))


def bars_of(rects):
    return [(r.get("x"), r.get("y"), r.get("width"), r.get("height"), r.get("rx")) for r in rects]


class TheFiles(unittest.TestCase):
    def test_each_file_draws_the_three_bars_and_nothing_behind_them_but_a_stated_ground(self):
        for folder in FOLDERS:
            for name, (fill, ground, word) in FILES.items():
                with self.subTest(file="/".join(folder + (name,))):
                    root = ET.fromstring(src(*folder, name))
                    rects = root.findall(f"{SVG}rect")
                    if ground:
                        g, rects = rects[0], rects[1:]
                        self.assertIsNone(g.get("x"))
                        self.assertEqual(g.get("fill"), ground[0])
                        self.assertEqual(g.get("rx"), ground[1])
                        self.assertEqual(g.get("height"), "100")
                    self.assertEqual(bars_of(rects), BARS)
                    self.assertEqual({r.get("fill") for r in rects}, {fill})
                    self.assertEqual(len(root.findall(f"{SVG}circle")), 0)
                    self.assertEqual(len(root.findall(f".//{SVG}text")), 0)
                    box = [float(v) for v in root.get("viewBox").split()]
                    self.assertEqual(box[:2] + box[3:], [0, 0, 100])
                    if word is None:
                        self.assertEqual(box[2], 100)
                        self.assertEqual(len(root.findall(f".//{SVG}path")), 0)

    def test_no_file_needs_anything_outside_itself(self):
        for folder in FOLDERS:
            for name in FILES:
                s = src(*folder, name)
                for bad in ("<script", "href", "url(", "font-family", "<image", EM):
                    self.assertNotIn(bad, s, f"{name}: {bad}")

    def test_docs_and_the_site_hold_the_same_files(self):
        for name in FILES:
            self.assertEqual(src("docs", "brand", name), src("site", "public", "brand", name), name)

    def test_the_icon_is_the_favicon_file(self):
        self.assertEqual(src("site", "app", "icon.svg"), src("docs", "brand", "erw-favicon.svg"))

    def test_the_favicon_tile_has_the_old_icons_radius(self):
        old = ET.fromstring(src("docs", "brand", "erw-mark.svg")).find(f"{SVG}rect")
        self.assertEqual(float(old.get("rx")) / float(old.get("width")) * 100, 9.375)


class TheLockup(unittest.TestCase):
    def test_the_word_begins_a_quarter_of_the_bars_width_after_them(self):
        r = record()
        self.assertEqual(r["gap"], 80 / 4)
        self.assertEqual(r["word_x"], 10 + 80 + 20)
        self.assertEqual(r["cap_height"], 87 - 13)          # the capitals are as tall as the three bars together
        self.assertEqual(r["baseline"], 87)                 # and stand on the lowest bar's lower edge
        self.assertEqual(r["read_from_the_font"]["weight"], 600)
        self.assertEqual(r["read_from_the_font"]["font"], "SourceSerif4-Variable.ttf")
        for name, word in (("erw-lockup.svg", INK), ("erw-lockup-on-cardinal.svg", WHITE)):
            root = ET.fromstring(src("docs", "brand", name))
            g = root.find(f"{SVG}g")
            self.assertEqual(g.get("transform"), "translate(110 87)")
            self.assertEqual(g.get("fill"), word)
            self.assertEqual([p.get("d") for p in g.findall(f"{SVG}path")], r["paths"])
            self.assertAlmostEqual(float(root.get("viewBox").split()[2]), 110 + r["word_ink_width"] + 10, places=2)

    def test_the_first_letters_ink_starts_at_the_words_origin(self):
        # the E's outline begins at x = 0, so the gap seen is the gap stated
        e = record()["paths"][0]
        self.assertTrue(e.startswith("M0 0V"), e[:20])
        # no point of the E lies left of the origin: every x written after M, L, H or as a pair's first number is 0 or more
        pairs = re.findall(r"(-?\d+(?:\.\d+)?)[ ](-?\d+(?:\.\d+)?)", e)
        self.assertGreater(len(pairs), 20)
        self.assertGreaterEqual(min(float(x) for x, _ in pairs), 0)
        self.assertGreaterEqual(min(float(x) for x in re.findall(r"H(-?\d+(?:\.\d+)?)", e)), 0)

    @unittest.skipUnless(__import__("importlib").util.find_spec("fontTools"), "fontTools is not installed")
    def test_every_file_is_what_the_builder_writes(self):
        run = subprocess.run([sys.executable, os.path.join(ROOT, "docs", "brand", "mark-2026-12-04", "build_mark.py"), "--check"],
                             capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn("13 files are as built", run.stdout)


class WhereTheMarkIsDrawn(unittest.TestCase):
    def test_the_header_draws_the_lockup(self):
        w = src("site", "components", "Wordmark.tsx")
        for y, width in (("13", "80"), ("41.5", "56"), ("70", "80")):
            self.assertIn(f"{{ y: {y}, width: {width} }}", w)
        self.assertIn('x="10" y={b.y} width={b.width} height="17" rx="2.72" fill="#8C1515"', w)
        self.assertIn('<g transform="translate(110 87)" fill="#2E2D29">', w)
        self.assertEqual(re.findall(r'^  "(M[^"]+)",$', w, re.M), record()["paths"])
        for gone in ("fontFamily", "<text", 'width="32" height="32"', 'x="8" y="7"', "<circle"):
            self.assertNotIn(gone, w, gone)
        self.assertIn('aria-label="ERW"', w)
        # the view is the lockup without its clear space: 2 units around the bars and the word
        self.assertIn("const VIEW = { x: 8, y: 11, width: 342.6, height: 78 };", w)
        self.assertAlmostEqual(8 + 342.6, 110 + record()["word_ink_width"] + 2, places=2)

    def test_the_motion_frame_draws_the_bars_with_no_square(self):
        f = src("motion", "src", "Frame.tsx")
        mark = f.split("const Mark")[1].split(");")[0]
        self.assertEqual(re.findall(r'<rect x="(\S+)" y="(\S+)" width="(\S+)" height="(\S+)" rx="(\S+)" fill=\{C\.cardinal\} />', mark), BARS)
        self.assertEqual(mark.count("<rect"), 3)
        self.assertIn('viewBox="0 0 100 100"', mark)
        self.assertNotIn("#FFFFFF", mark)


class TheRecord(unittest.TestCase):
    def test_the_brand_file_states_the_mark_with_its_date_and_the_ruling(self):
        b = src("docs", "brand.md").split("## 8. The mark")[1].split("## 9.")[0]
        for words in ("4 December 2026", "the owner's ruling of 30 November 2026", "three bars from the character's chest",
                      "no circle and no square", "tops at y = 13, 41.5 and 70", "each 17 high", "widths 80, 56 and 80",
                      "corner radius 2.72", "a gap of one quarter of their width", "Source Serif 4 at weight 600", "retired"):
            self.assertIn(words, b, words)

    def test_the_old_files_are_kept_and_said_to_be_retired(self):
        for name in ("erw-mark.svg", "erw-wordmark.svg"):
            self.assertIn('<rect width="32" height="32" rx="3" fill="#8C1515"/>', src("docs", "brand", name))
            self.assertIn(f"`{name}` (retired)", src("docs", "brand", "README.md"))
        for name in FILES:
            self.assertIn(f"`{name}`", src("docs", "brand", "README.md"), name)

    def test_no_em_dash_in_what_the_session_wrote(self):
        for f in ("site/components/Wordmark.tsx", "motion/src/Frame.tsx", "docs/brand.md", "docs/brand/README.md",
                  "docs/brand/mark-2026-12-04/build_mark.py", "tests/test_session12600_mark.py"):
            self.assertNotIn(EM, src(*f.split("/")), f)


if __name__ == "__main__":
    unittest.main()
