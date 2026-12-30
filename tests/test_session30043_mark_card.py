"""Session 30043 (chain 970, row C990-6): a chart whose marks say their value in a <title> answers a mouse at once and a finger at all."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STAND_INS = """
const M = await import('./lib/markcard.ts');
class E { constructor(tag, kids = [], at = {}) { this.tagName = tag; this.children = kids; this.at = at; this.parentElement = null; this._t = ''; for (const k of kids) k.parentElement = this; }
  get textContent() { return this._t; } set textContent(v) { this._t = v; }
  getAttribute(k) { return k in this.at ? this.at[k] : null; } setAttribute(k, v) { this.at[k] = v; } removeAttribute(k) { delete this.at[k]; }
  closest(s) { for (let e = this; e; e = e.parentElement) { if (e.tagName === s) return e; if (s === M.OWN_CARD && 'data-bars-hover' in e.at) return e; } return null; }
  all() { return this.children.flatMap((c) => [c, ...c.all()]); }
  querySelectorAll() { return this.all().filter((e) => e.tagName === 'title' || 'data-mark-words' in e.at); }
  getBoundingClientRect() { return this.box; } }
const title = (w) => { const t = new E('title'); t.textContent = w; return t; };
const bar = (w, x) => { const b = new E('rect', [title(w)]); b.box = { left: x, right: x + 4, top: 50, bottom: 100 }; return b; };
const build = (frame) => { const a = bar('2020: 5 MW', 10), b = bar('2021: 9 MW', 100), bare = new E('line'); const svg = new E('svg', [title('The chart'), a, b, bare]); new E('main', [new E('div', [svg], frame)]); return { a, b, bare, svg }; };
const o = {}; const c = build({});
o.under = M.markUnder(c.a) === c.a; o.chartName = M.markUnder(c.svg) === null; o.bare = M.markUnder(c.bare) === null;
o.near = M.markNear(c.svg, 110, 60) === c.b; o.far = M.markNear(c.svg, 60, 60) === null;
o.words = M.take(c.a); o.asleep = c.a.children[0].textContent === ''; o.again = M.take(c.a); o.nearAsleep = M.markNear(c.svg, 12, 60) === c.a;
M.wake(c.a); o.awake = c.a.children[0].textContent; o.clean = !('data-mark-words' in c.a.at);
const own = build({ 'data-bars-hover': 'x' }); o.own = M.markUnder(own.a) === null && M.markNear(own.svg, 12, 60) === null;
console.log(JSON.stringify(o));
"""


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class TheRules(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not on this machine")
    def test_the_mark_its_words_and_the_browsers_tooltip(self):
        r = subprocess.run([shutil.which("node"), "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", STAND_INS],
                           cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, encoding="utf-8", timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        o = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual((o.pop("words"), o.pop("again"), o.pop("awake")), ("2020: 5 MW",) * 3)
        self.assertTrue(all(o.values()), o)

    def test_it_is_mounted_once_and_asks_no_server(self):
        self.assertEqual(src("site", "app", "layout.tsx").count("<MarkCard />"), 1)
        for p in (("site", "components", "MarkCard.tsx"), ("site", "lib", "markcard.ts")):
            self.assertNotIn("fetch(", src(*p))


if __name__ == "__main__":
    unittest.main()
