"""Session 49510 (chain 1016, 1 January 2027): the word budget of every page (site/scripts/word-budget.mjs, check-words.mjs).

Samuel's review of 30 December 2026: every page has far too much text. The budget is section 6c of
docs/reviews/review-2026-12-31-design-roadmap.md. The check warns on the pages there are and fails on a page marked new. This test holds
the budget's figures, the type of a page, the verdict, the table's order, and, where the machine has a browser, the counting itself on a
small page whose words are known. Energy Research Warehouse (ERW)."""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")

PAGE = """<!doctype html><meta charset="utf-8"><title>t</title><style>
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; } .tall { height: 3000px; }</style>
<body><header>menu words here</header><nav>more menu</nav>
<main><h1>Two words</h1><p>Seven<b>th</b> is <span>$</span><span>93</span></p><p class="sr">for a screen reader</p>
<details><summary>Open me</summary><p>closed words are not seen</p></details>
<span popover id="c">a closed card</span><p hidden>hidden words</p><div data-words="head">the page's own head</div>
<div hidden><div style="display: contents">hidden too</div></div>
<div class="tall"></div><div style="display: contents">boxless <p>below the fold</p></div><svg><text>axis</text><title>name</title></svg></main><footer>the foot</footer></body>"""


def node(code, timeout=90):
    r = subprocess.run([NODE, "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    assert r.returncode == 0, r.stderr[-2000:]
    return json.loads(r.stdout.strip().splitlines()[-1])


@unittest.skipUnless(NODE, "node is not here")
class TheBudget(unittest.TestCase):
    def test_the_figures_are_the_roadmaps(self):
        b = node('import { BUDGET } from "./scripts/word-budget.mjs"; console.log(JSON.stringify(BUDGET))')
        self.assertEqual({k: [v["words"], v["wide"], v["phone"]] for k, v in b.items() if v},
                         {"home": [350, 70, 35], "section": [400, 60, 35], "tool": [300, 50, 30], "finding": [300, 60, 40], "report": [None, 60, 40]})
        self.assertEqual([b["report"]["first"], b["report"]["screen"], b["reference"]], [250, 150, None])

    def test_a_page_has_the_type_of_its_address(self):
        want = {"/": "home", "/design/front": "home", "/grid": "section", "/grid?grid=ercot": "section", "/board": "section", "/design/kit": "section",
                "/thesis": "section", "/thesis/paper": "section", "/thesis/us-lng-export-terminals": "report", "/events/uri-2021": "report", "/events": "section",
                "/research/card/siting_flexible": "finding", "/digest/2026-11-12": "finding", "/data": "reference", "/data/methods/storage": "reference",
                "/terms": "reference", "/datacenters": "tool", "/cost-of-power/battery": "tool", "/map": "tool", "/play/battery": "tool"}
        got = node('import { typeOf } from "./scripts/word-budget.mjs"; console.log(JSON.stringify(Object.fromEntries(%s.map((p) => [p, typeOf(p)]))))' % json.dumps(list(want)))
        self.assertEqual(got, want)

    def test_an_old_page_is_warned_about_and_a_new_one_fails(self):
        got = node("""import { judge, table, allowed } from "./scripts/word-budget.mjs";
          const at = (page, words, wide, phone, isNew, screens = 1) => judge({ page, words, wide, phone, screens }, isNew);
          const rows = [at("/map", 300, 50, 30, true), at("/map", 301, 50, 30, true), at("/map", 900, 50, 30, false), at("/board", 10, 600, 10, false), at("/data", 9999, 999, 999, true)];
          console.log(JSON.stringify({ v: rows.map((r) => r.verdict), order: table(rows).split("\\n").slice(1).map((l) => l.split(/ +/)[0]), three: allowed("report", 2.4).words, one: allowed("report", 1).words }))""")
        self.assertEqual(got["v"], ["within", "FAIL", "warn", "warn", "no budget"])
        self.assertEqual(got["order"], ["/board", "/map", "/map", "/map", "/data"])
        self.assertEqual([got["one"], got["three"]], [250, 550])

    def test_the_new_pages_are_pages_and_the_check_reads_the_release_list(self):
        new = node('import { NEW } from "./scripts/word-budget.mjs"; console.log(JSON.stringify(NEW))')
        self.assertIn("/design/kit", new)
        with open(os.path.join(SITE, "lib", "release.ts"), encoding="utf-8") as f:
            release = f.read()
        for p in new:
            self.assertTrue(os.path.exists(os.path.join(SITE, "app", *p.strip("/").split("/"), "page.tsx")), p)
            self.assertRegex(release, r'\n\s*"%s":' % re.escape(p))
        with open(os.path.join(SITE, "scripts", "check-words.mjs"), encoding="utf-8") as f:
            self.assertIn("Object.keys(RELEASE)", f.read())

    def test_the_count_on_a_page_whose_words_are_known(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "page.html")
            with open(p, "w", encoding="utf-8") as f:
                f.write(PAGE)
            got = node("""import { browserPath, withBrowser } from "./scripts/browser.mjs"; import { measure } from "./scripts/word-budget.mjs"; import { pathToFileURL } from "node:url";
              const r = !browserPath() ? null : await withBrowser(async ({ go, evaluate }) => { await go(pathToFileURL(%s).href); return evaluate(`(${measure})()`); });
              console.log(JSON.stringify(r)); process.exitCode = 0;""" % json.dumps(p))
        if got is None:
            self.skipTest("no browser on this machine")
        # seen: Two words / Seventh is $93 / Open me / boxless / below the fold / axis. The first screen: all but the last three
        self.assertEqual([got["words"], got["first"]], [12, 7], got)


if __name__ == "__main__":
    unittest.main()
