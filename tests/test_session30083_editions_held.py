"""Session 30083 (chain 970): a dated problem set never draws a held grid's own market figure. The edition of 15 October 2026 was frozen
before the hold and its question b2 carried ISO-NE's, MISO's and NYISO's price figures; its page would open with /learn/problems."""
import json
import os
import shutil
import subprocess
import unittest

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")


@unittest.skipUnless(shutil.which("node"), "node is not here")
class Editions(unittest.TestCase):
    def test_no_held_figure_and_nothing_else_moved(self):
        js = ("const e = await import('./lib/problemEditions.ts'); const fs = await import('node:fs'); const out = {};"
              "const held = /\\|(?:isone|miso|nyiso|pjm):/i;"
              "const walk = (x, f) => { if (Array.isArray(x)) x.forEach((y) => walk(y, f)); else if (x && typeof x === 'object') { if ('k' in x && 'v' in x) f(x); Object.values(x).forEach((y) => walk(y, f)); } };"
              "for (const d of e.editions()) { const raw = JSON.parse(fs.readFileSync(`data/problem_editions/${d}.json`, 'utf-8')); const c = { raw: 0, rawHeld: 0, drawn: 0, drawnHeld: 0, eia: 0 };"
              "walk(raw, (x) => { c.raw++; if (held.test(x.k)) c.rawHeld++; }); walk(e.edition(d), (x) => { c.drawn++; if (held.test(x.k)) c.drawnHeld++; if (/eia930:PJM/.test(x.k)) c.eia++; });"
              "c.words = JSON.stringify(e.edition(d)).split('\"license needed\"').length - JSON.stringify(raw).split('\"license needed\"').length; out[d] = c; }"
              "console.log(JSON.stringify(out));")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        out = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertGreater(out["2026-10-15"]["rawHeld"], 0)      # the case this is for
        for d, c in out.items():
            self.assertEqual(c["drawnHeld"], 0, d)
            self.assertEqual(c["drawn"], c["raw"] - c["rawHeld"], d)
            self.assertEqual(c["words"], c["rawHeld"], d)
            self.assertGreater(c["eia"], 0, d)                    # EIA's public figures of PJM stay


if __name__ == "__main__":
    unittest.main()
