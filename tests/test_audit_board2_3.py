"""Second audit of the price board, finding 3 (session 11411, docs/reviews/board-model-audit-2026-11-28.md): the week
table's five means carried no stale mark, while the volatility cell beside them, the headline strip and every power
row are marked stale past a market's 3 days (weekStale, closeAge). On the file of 28 November 2026 the heat rate's
week ends on 21 November, 7 days before the build, drawn as current beside the group "Spark and dark spreads", whose
implied heat rate rows of the same days read stale.

1. The measured ages on the file. Passes on main (on the file of 28 November; skipped on another).
2. The fix on this branch, a mark: a mean whose end is past 3 days reads "stale" with the age on hover; one dated the
   build's day reads none. Drawn with the page's own component (no build). Fails on main. No figure moves."""
import datetime as dt
import json
import os
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
BUILT = "2026-11-28T03:44:37Z"
URL = lambda *p: "file:///" + os.path.join(SITE, *p).replace("\\", "/")   # noqa: E731
JS = """
import fs from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
const B = await import(process.argv[1]);
const { BoardView } = await import(process.argv[2]);
const raw = JSON.parse(fs.readFileSync(process.argv[3], "utf-8"));
const draw = (f) => renderToStaticMarkup(h(BoardView, { file: B.holdRows(f, ["NYISO", "ISO-NE", "MISO", "PJM"]) }));
const html = draw(raw);
const marks = [...html.matchAll(/data-week-mean-stale="([^"]+)"/g)].map((m) => m[1]);
const fresh = structuredClone(raw);
for (const w of fresh.week) for (const k of Object.keys(w.means)) w.means[k].end = fresh.built.slice(0, 10);
const none = [...draw(fresh).matchAll(/data-week-mean-stale="/g)].length;
const hover = html.includes("Stale: a market&#x27;s daily figure is marked stale past 3 days");
console.log(JSON.stringify({ marks, none, hover }));
"""


class WeekMeansMarkedStale(unittest.TestCase):
    def test_the_heat_rate_week_is_seven_days_old_and_its_rows_stale(self):
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        if b["built"] != BUILT:
            self.skipTest(f"the measured file was built {BUILT}; this one {b['built']}")
        built = dt.date.fromisoformat(b["built"][:10])
        ends = {w["means"]["implied_heat_rate"]["end"] for w in b["week"] if "implied_heat_rate" in w["means"]}
        self.assertEqual(ends, {"2026-11-21"})
        self.assertEqual((built - dt.date(2026, 11, 21)).days, 7)
        heat = [r for r in b["rows"] if r["id"].endswith("-heat") and r.get("status") == "ok"]
        self.assertTrue(heat)
        self.assertTrue(all(r["last"]["t"][:10] == "2026-11-21" and r["group"] == "spark" for r in heat))
        self.assertEqual(sum(1 for w in b["week"] if "implied_heat_rate" in w["means"]), 11)

    @unittest.skipUnless(os.path.isdir(os.path.join(SITE, "node_modules")), "site/node_modules is not on this copy")
    def test_a_stale_week_mean_is_marked(self):
        with open(os.path.join(SITE, "data", "board.json"), encoding="utf-8") as f:
            b = json.load(f)
        out = subprocess.run(["node", "--import", "./scripts/tsx-register.mjs", "--input-type=module", "-e", JS,
                              URL("lib", "board.ts"), URL("components", "board", "BoardView.tsx"), os.path.join(SITE, "data", "board.json")],
                             cwd=SITE, capture_output=True, text=True, timeout=600)
        self.assertEqual(out.returncode, 0, out.stderr[-2000:])
        r = json.loads(out.stdout.strip().splitlines()[-1])
        built = dt.date.fromisoformat(b["built"][:10])
        want = sorted(f"{w['hub']}|{k}" for w in b["week"] for k, m in w["means"].items()
                      if (built - dt.date.fromisoformat(m["end"])).days > 3)
        self.assertEqual(sorted(r["marks"]), want)
        self.assertEqual(r["none"], 0)
        if b["built"] == BUILT:
            self.assertEqual(len(want), 11)
            self.assertTrue(all(x.endswith("|implied_heat_rate") for x in want))
            self.assertTrue(r["hover"])
        with open(os.path.join(ROOT, "docs", "methods", "price_board.md"), encoding="utf-8") as f:
            self.assertIn("**A week's mean past a market's 3 days is marked stale (session 11411", f.read())


if __name__ == "__main__":
    unittest.main()
