"""Session 30076 (chain 970; Samuel's yes of 22 December 2026): a visitor may download a public table from the day the first page beyond the demos is
open, and a held table is refused by name before and after. The route itself run in node with no cookie; its network is a stand-in that answers
only the catalogue, the headers and one page of rows. Skipped where node is not here."""
import json
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
CODE = """
const asked = [];
globalThis.fetch = async (url) => {
  const u = String(url); asked.push(u);
  const j = (x) => new Response(JSON.stringify(x), { status: 200, headers: { 'Content-Type': 'application/json' } });
  if (u.includes('/catalogue?')) return j([{ in_live_set: 'yes', license: 'public', columns: JSON.stringify(['entity', 'variable', 'ts_utc', 'value']) }]);
  if (u.includes('/headers?')) return j([{ line: 'a header line' }]);
  if (u.includes('/series?')) return j([{ entity: 'a:b', variable: 'v', ts_utc: '2020-01-01T00:00:00+00:00', value: 1, event: '' }]);
  return j([]);
};
const { RELEASE } = await import('./lib/release.ts'); const { siteOpen } = await import('./lib/openpages.ts');
const { GET } = await import('./app/api/download/route.ts');
const ask = async (t) => { const r = await GET(new Request('https://x.test/api/download?table=' + t)); return [r.status, (await r.text()).slice(0, 4000)]; };
const both = async () => ({ open: siteOpen(), pub: await ask('eia_petroleum_stocks_weekly'), held: await ask('iso_hub_prices_history'), unsettled: await ask(process.env.UNSETTLED) });
const saved = { ...RELEASE };
for (const p of Object.keys(RELEASE)) if (!p.startsWith('/demos')) RELEASE[p] = 'review';
const shut = await both(); const askedShut = asked.length;
RELEASE['/storage'] = 'live'; const open = await both();
console.log(JSON.stringify({ shut, askedShut, open, saved: Object.keys(saved).length }));
"""


class ADownloadOpensWithTheSite(unittest.TestCase):
    def test_the_route(self):
        if not shutil.which("node"):
            self.skipTest("node is not here")
        with open(os.path.join(SITE, "data", "table_verdicts.json"), encoding="utf-8") as f:
            verdicts = json.load(f)
        with open(os.path.join(SITE, "data", "license_status.json"), encoding="utf-8") as f:
            held = json.load(f)["tables"]
        unsettled = sorted(t for t, v in verdicts.items() if v[0] != "public" and t not in held)[0]
        env = {**os.environ, "UNSETTLED": unsettled, "SUPABASE_URL": "https://fixture.invalid", "SUPABASE_ANON_KEY": "x", "INTERNAL_COSTS_TOKEN": ""}
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", CODE], cwd=SITE, capture_output=True,
                           text=True, encoding="utf-8", timeout=60, env=env)
        self.assertEqual(r.returncode, 0, r.stderr[-1200:])
        got = json.loads(r.stdout.strip().splitlines()[-1])
        shut, now = got["shut"], got["open"]
        self.assertEqual((shut["open"], now["open"], got["askedShut"]), (False, True, 0))
        for k in ("pub", "held", "unsettled"):
            self.assertEqual(shut[k][0], 403, k)
        self.assertEqual(now["pub"][0], 200, now["pub"][1])
        self.assertIn("# a header line", now["pub"][1])
        self.assertIn("a:b,v,2020-01-01", now["pub"][1])
        self.assertEqual(now["held"][0], 403)
        self.assertIn("iso_hub_prices_history is held: license needed", now["held"][1])
        self.assertEqual(now["unsettled"][0], 403)
        self.assertIn(f"{unsettled} is not public", now["unsettled"][1])


if __name__ == "__main__":
    unittest.main()
