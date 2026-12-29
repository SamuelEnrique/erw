"""Chain 1010, item QRY-08: a large-load row in an authority's facts is printed with its stage, and without its MW
where it has none.

Energy Research Warehouse (ERW). The panel "Its own facts" of the Grid tool's map lists what public documents say of
large loads in an authority: a date, who said it, the document and a figure in MW. The figures are of many kinds (all
the requests a grid operator has received, the part of them under study, a signed contract), and the panel printed
every one alike: Texas drew "302,200 MW" beside "1,400 MW". Each row now carries its stage after its MW (request or
inquiry; study or engineering; financial commitment; signed service agreement; under construction or energized); a row
whose stage is "not classed" or none is printed without its MW; and under the list the panel says what the rows are.

Drawn here from the site's own facts files (site/data/regions/authority/), with no request and no table read.

    python -m unittest tests.test_c1010_qry08 -v
"""

import html as htmllib
import json
import os
import re
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
EM = chr(0x2014)
UNDER = "These are requests, studies and contracts, not load on the grid, and they do not add up."
STAGES = ("request or inquiry", "study or engineering", "financial commitment", "signed service agreement", "under construction or energized")
SHOWN = 8   # the panel draws the newest eight rows


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def facts(stem):
    with open(os.path.join(SITE, "data", "regions", "authority", f"{stem}.json"), encoding="utf-8") as f:
        return json.load(f)


def newest(block):
    """The rows the panel draws: newest first, the file's order among rows of one day (a stable sort, as the panel's)."""
    return sorted(block.get("rows") or [], key=lambda r: r.get("date") or "", reverse=True)[:SHOWN]


def classed(r):
    """The stage the panel prints for a row, or None where the row is not classed or has none."""
    s = (r.get("stage_class") or "").strip().lower()
    return None if s in ("", "none", "not classed") else re.sub(r"^\d+\s+", "", s)


def group(v):
    return f"{round(v):,}"


def draw(draws):
    if not os.path.isdir(os.path.join(SITE, "node_modules", "react-dom")):
        raise unittest.SkipTest("the site's packages are not installed here")
    with tempfile.TemporaryDirectory() as tmp:
        sp, out = os.path.join(tmp, "spec.json"), os.path.join(tmp, "out.json")
        with open(sp, "w", encoding="utf-8") as f:
            json.dump({"draws": draws}, f)
        try:
            r = subprocess.run(["node", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-page-draw.mjs", sp, out],
                               cwd=SITE, capture_output=True, text=True, timeout=900, encoding="utf-8")
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise unittest.SkipTest(f"node did not answer: {exc}")
        if r.returncode != 0:
            raise AssertionError((r.stdout + r.stderr)[-1500:])
        with open(out, encoding="utf-8") as f:
            return json.load(f)


def text(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


STEMS = ("erco", "region-tex", "pjm", "ciso", "sec")


class ThePanel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blocks = {s: facts(s)["large_loads"] for s in STEMS}
        cls.got = draw([{"id": s, "component": "../components/grid/AuthorityFacts.tsx", "name": "LargeLoads", "props": {"block": b}} for s, b in cls.blocks.items()])
        for k, v in cls.got.items():
            if not isinstance(v, str):
                raise AssertionError(f"{k}: {str(v)[:1200]}")

    def items(self, stem):
        return [text(x) for x in re.findall(r"<li[^>]*>([\s\S]*?)</li>", self.got[stem])]

    def test_texas_draws_no_302200(self):
        for stem in ("erco", "region-tex"):
            rows = newest(self.blocks[stem])
            self.assertTrue(any(r.get("mw") == 302200 and classed(r) is None for r in rows), "the file no longer holds the row this test is about among the eight drawn")
            self.assertNotIn("302,200", text(self.got[stem]), stem)
            self.assertNotIn("302200", self.got[stem], stem)
            self.assertIn("Batch Zero Update", text(self.got[stem]), "the row itself is still printed")

    def test_a_classed_row_carries_its_stage_after_its_mw(self):
        seen = 0
        for stem in STEMS:
            rows, items = newest(self.blocks[stem]), self.items(stem)
            self.assertEqual(len(items), len(rows), stem)
            for r, li in zip(rows, items):
                stage = classed(r)
                if stage is None:
                    continue
                self.assertIn(stage, STAGES)
                if isinstance(r.get("mw"), (int, float)):
                    self.assertTrue(li.endswith(f"({group(r['mw'])} MW, {stage})"), (stem, li))
                    seen += 1
                elif isinstance(r.get("mw_low"), (int, float)) and isinstance(r.get("mw_high"), (int, float)):
                    self.assertTrue(li.endswith(f"({group(r['mw_low'])} to {group(r['mw_high'])} MW, {stage})"), (stem, li))
                else:
                    self.assertTrue(li.endswith(f"({stage})"), (stem, li))
        self.assertGreater(seen, 5)
        self.assertTrue(self.items("erco")[1].endswith("(1,400 MW, study or engineering)"))

    def test_a_row_not_classed_or_with_no_stage_is_printed_without_its_mw(self):
        seen = 0
        for stem in STEMS:
            for r, li in zip(newest(self.blocks[stem]), self.items(stem)):
                if classed(r) is None:
                    self.assertNotRegex(li, r"\bMW\b", (stem, li))
                    self.assertFalse(li.endswith(")") and "MW" in li.rsplit("(", 1)[-1], (stem, li))
                    if isinstance(r.get("mw"), (int, float)):
                        self.assertNotIn(group(r["mw"]) + " MW", li)
                        seen += 1
                    self.assertIn(r.get("date") or "undated", li)
        self.assertGreater(seen, 5)

    def test_the_sentence_stands_under_the_list(self):
        for stem in STEMS:
            h = self.got[stem]
            if not self.blocks[stem].get("count"):
                self.assertNotIn(UNDER, text(h), stem)
                continue
            said = re.search(r'</ul>\s*<p[^>]*data-facts-loads-what="1"[^>]*>([\s\S]*?)</p>', h)
            self.assertIsNotNone(said, stem)
            self.assertEqual(text(said.group(1)), UNDER)

    def test_an_authority_with_no_rows_says_why_as_before(self):
        none = [s for s in STEMS if not self.blocks[s].get("count")]
        self.assertTrue(none, "one of the files drawn is to hold no large-load row")
        for stem in none:
            self.assertIn("Not held:", text(self.got[stem]))


class TheFiles(unittest.TestCase):
    def test_every_stage_the_files_hold_is_one_the_panel_knows(self):
        folder = os.path.join(SITE, "data", "regions", "authority")
        held = set()
        for name in os.listdir(folder):
            if name.endswith(".json"):
                for r in (facts(name[:-5]).get("large_loads") or {}).get("rows") or []:
                    held.add(classed(r))
        self.assertLessEqual(held - {None}, set(STAGES))
        self.assertIn(None, held)


class TheSource(unittest.TestCase):
    def test_the_panel_draws_the_block_and_the_note_says_it(self):
        c = src("site", "components", "grid", "AuthorityFacts.tsx")
        self.assertIn("<LargeLoads block={f.large_loads} />", c)
        self.assertIn("stage_class", c)
        self.assertNotIn(EM, c)
        note = " ".join(src("docs", "methods", "authority_facts.md").split())
        self.assertIn(UNDER, note)
        self.assertIn("without its MW", note)
        self.assertNotIn(EM, note)


if __name__ == "__main__":
    unittest.main()
