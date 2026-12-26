"""Session 12210 (chain 800, hostile read D1, D2, P1 and P2, Samuel's word of 4 December 2026): words that were not true.

Energy Research Warehouse (ERW). No network, no model, no build: the source files are read as they are, and where node
is on the path the foot's classifier (site/lib/datacenter/crosschecks.ts, which has no import) is run on the note.

  D1  /cost-of-power's summary sentence says the figure is wholesale energy only, before delivery and fees, for every
      grid it is drawn for (one template), and the first headline card says the same.
  D2  the foot no longer says "Checked against: 8 published figures"; it counts what the comparison shows, from the
      note's own table (3 agree within USD 1, 3 are retail prices, 2 are assumptions), never a typed count.
  P1  /privacy names the third cookie, erw_reviewer, its last day and its three uses, from site/lib/reviewer.ts.
  P2  /privacy says visits made with a reviewer link are counted under its label, and that the daily totals are kept
      two years, which migration 028 deletes after 730 days.

    python -m unittest tests.test_session12210_words -v
"""

import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NOTE = ("docs", "methods", "datacenter_pays_algorithm.md")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def cross_rows():
    """The note's Cross-checks table, classified by the rule written in site/lib/datacenter/crosschecks.ts."""
    md = src(*NOTE)
    lines = md.split("\n")
    at = [i for i, l in enumerate(lines) if l.strip() == "## Cross-checks"][0]
    table = []
    for l in lines[at + 1:]:
        if l.startswith("## "):
            break
        if l.strip().startswith("|"):
            table.append(l)
        elif table:
            break
    plain = lambda s: re.sub(r"\s+", " ", re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", s).replace("`", "").replace("*", "")).strip()
    cells = lambda l: [plain(c) for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    head = cells(table[0])
    o, p, g = head.index("Our figure"), head.index("Published figure"), head.index("Gap")
    out = []
    for l in table[2:]:
        c = cells(l)
        m = re.match(r"^[+-]?\d+(?:\.\d+)?", c[g])
        gap = float(m.group(0)) if m else None
        if re.search(r"license needed", c[o], re.I):
            kind = "held"
        elif not re.search(r"per MWh", c[o], re.I):
            kind = "assumption"
        elif gap is not None and abs(gap) <= 1:
            kind = "agree"
        elif re.search(r"customers", c[p], re.I) and re.search(r"cents per kWh", c[p], re.I):
            kind = "retail"
        else:
            kind = "differ"
        out.append((gap, kind))
    return out


class D1WholesaleOnly(unittest.TestCase):
    def test_the_summary_sentence_says_wholesale_energy_only(self):
        page = src("site", "app", "cost-of-power", "page.tsx")
        self.assertIn('const ENERGY_ONLY = "wholesale energy only, before delivery and fees";', page)
        # chain 800, session 13000 (look B, Samuel's choice of 5 December 2026): the headline is one figure (l12_per, its
        # label "Wholesale energy only, last twelve months") with its sentence under it; the sentence still carries the
        # words after the total, and the three keys stay on the headline (scripts/check-datacenter.mjs reads them)
        head = page[page.index("<HeadlineFigure value={two(s12.per)}"):page.index("</div>", page.index("<HeadlineFigure value={two(s12.per)}"))]
        self.assertIn('label={`Wholesale energy only, last twelve months, ${place}`}', head)
        summary = head[head.index('data-summary="1"'):]
        self.assertEqual(summary.count('data-energy-only="1"'), 1)
        self.assertRegex(summary, r"USD <span data-stat=\"l12_cost\">\{usdShort\(s12\.cost \* x\.mw\)\}</span> over the last twelve months, <span data-energy-only=\"1\">\{ENERGY_ONLY\}</span>")
        self.assertIn('stat="l12_per"', head)  # HeadlineFigure writes it as data-stat
        for key in ("l12_cost", "gpu_hour"):
            self.assertIn(f'data-stat="{key}"', head)

    def test_the_headline_card_says_it_too(self):
        card = src("site", "app", "cost-of-power", "LoadHeadline.tsx")
        self.assertIn('"Last twelve months, wholesale energy only"', card)
        self.assertNotIn('"Last twelve months, market energy"', card)


class D2WhatTheComparisonShows(unittest.TestCase):
    def test_no_typed_count(self):
        page = src("site", "app", "cost-of-power", "page.tsx")
        self.assertNotIn("Checked against: 8", page)
        self.assertNotIn('data-checked-against="8"', page)
        self.assertIn('crossChecks(DOCS.methods["datacenter_pays_algorithm"])', page)
        self.assertIn("data-checked-against={CROSS.length}", page)
        self.assertIn("Compared with {CROSS.length} published figures (EIA, Lazard, the Annual Technology Baseline): {crossWords(CROSS)}.", page)
        lib = src("site", "lib", "datacenter", "crosschecks.ts")
        self.assertNotRegex(lib, r"^import ", "the classifier has no import, so node runs it as it is")
        self.assertIn("export const AGREE_USD = 1;", lib)

    def test_the_rule_gives_tonights_counts(self):
        rows = cross_rows()
        kinds = [k for _, k in rows]
        self.assertEqual(len(rows), 8)
        self.assertEqual((kinds.count("agree"), kinds.count("retail"), kinds.count("assumption"), kinds.count("differ")), (2, 2, 2, 0))
        self.assertEqual(kinds.count("held"), 2)   # session 30104: two grids' prices wait for a license
        self.assertEqual(sorted(g for g, k in rows if k == "retail"), [-211.63, -40.11])

    def test_the_library_agrees_with_the_rule(self):
        n = shutil.which("node")
        if not n:
            raise unittest.SkipTest("node is not on the path")
        script = ("import fs from 'node:fs';"
                  "const m = await import('./lib/datacenter/crosschecks.ts');"
                  "const rows = m.crossChecks(fs.readFileSync('../docs/methods/datacenter_pays_algorithm.md', 'utf-8'));"
                  "console.log(JSON.stringify({ rows: rows.map((r) => [r.gap, r.kind]), words: m.crossWords(rows) }));")
        r = subprocess.run([n, "--no-warnings", "--input-type=module", "-e", script], cwd=SITE, capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr)
        got = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual([tuple(x) for x in got["rows"]], cross_rows())
        self.assertEqual(got["words"], "2 agree within USD 1; 2 are retail prices, which include delivery; 2 are assumptions, set beside the page's own; 2 wait for a license")


class P1TheReviewerCookie(unittest.TestCase):
    def test_the_page_names_the_third_cookie_from_the_library(self):
        p = src("site", "app", "privacy", "page.tsx")
        rev = src("site", "lib", "reviewer.ts")
        self.assertEqual(re.search(r'export const REVIEWER_COOKIE = "(\w+)";', rev).group(1), "erw_reviewer")
        self.assertIn('import { EXPIRES, LABELS, REVIEWER_COOKIE } from "@/lib/reviewer";', p)
        self.assertIn("{REVIEWER_COOKIE}", p)
        self.assertIn("Every reviewer link ended on {REVIEWER_END}", p)
        self.assertIn('new Date(EXPIRES).toLocaleDateString("en-GB"', p)
        self.assertNotIn("Two cookies exist", p)
        self.assertIn("Three cookies exist.", p)
        for words in ("to open the\n          pages listed for review and nothing else", "to count that reviewer&apos;s visits under the link&apos;s label",
                      "count that reviewer&apos;s questions on Ask and reports on Thesis Builder against the limits each link has"):
            self.assertIn(words, p)
        # the two internal cookies keep their sentence; the reviewer's is never said to count or follow nobody
        self.assertEqual(p.count("not used to count or follow anyone"), 1)
        self.assertLess(p.index("not used to count or follow anyone"), p.index("{REVIEWER_COOKIE}"))

    def test_what_the_page_says_is_what_the_proxy_sets(self):
        proxy = src("site", "proxy.ts")
        line = [l for l in proxy.split("\n") if "cookies.set(REVIEWER_COOKIE" in l]
        self.assertEqual(len(line), 1)
        self.assertIn("httpOnly: true", line[0])        # "cannot be read by a script in the page"
        self.assertIn("maxAge: secondsLeft(now)", line[0])   # "lasts until" EXPIRES
        self.assertIn("cannot be read by a script in the page", src("site", "app", "privacy", "page.tsx"))
        # every cookie the site sets is one the page names: the two of release.ts and the reviewer's
        names = set()
        for base, _, files in os.walk(SITE):
            if "node_modules" in base or os.sep + ".next" in base:
                continue
            for f in files:
                if f.endswith((".ts", ".tsx")):
                    with open(os.path.join(base, f), encoding="utf-8") as h:
                        names.update(re.findall(r"cookies\.set\((\w+)", h.read()))
        self.assertLessEqual(names, {"COOKIE", "VIEW", "REVIEWER_COOKIE"})


class P2CountedByLabelForTwoYears(unittest.TestCase):
    def test_two_years_is_the_migrations(self):
        mig = src("warehouse", "supabase", "migrations", "028_security_usage.sql")
        self.assertIn("delete from public.site_usage_daily where day < today - 730;", mig)
        p = src("site", "app", "privacy", "page.tsx")
        self.assertIn("The day&apos;s totals are kept for two years (730 days).", p)
        self.assertIn("Those totals are kept for two years like the others", p)

    def test_the_page_says_visits_are_counted_by_label(self):
        route = src("site", "app", "api", "usage", "route.ts")
        self.assertIn("`${label}: ${toolOf(path)}`", route)
        p = src("site", "app", "privacy", "page.tsx")
        self.assertIn("is counted under that link&apos;s label, {FIRST_LABEL} to {LAST_LABEL}", p)
        self.assertIn("const FIRST_LABEL = LABELS[0], LAST_LABEL = LABELS[LABELS.length - 1];", p)
        self.assertIn("the\n          visits made with one reviewer link can be followed from day to day", p)
        # the old absolute is gone; the daily code's own claim stands, said of the code
        self.assertNotRegex(p, r"nobody\s+can be followed from day to day\.")
        self.assertRegex(p, r"nobody\s+can be followed from day to day by it\.")
        self.assertIn("other than a reviewer link&apos;s label", p)

    def test_no_dash(self):
        for parts in (("site", "app", "privacy", "page.tsx"), ("site", "app", "cost-of-power", "page.tsx"), ("site", "app", "cost-of-power", "LoadHeadline.tsx"),
                      ("site", "lib", "datacenter", "crosschecks.ts"), ("site", "scripts", "check-cross-checks.mjs"), ("tests", "test_session12210_words.py")):
            text = src(*parts)
            self.assertNotIn(chr(0x2014), text, parts)
            self.assertNotIn(chr(0x2013), text, parts)


if __name__ == "__main__":
    unittest.main()
