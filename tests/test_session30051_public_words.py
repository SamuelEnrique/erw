"""Session 30051 (chain 970, row C990-38, its rest): a visitor's page names no session, chain or ruling; the internal view does."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
WHO = re.compile(r"\b[Ss]essions? \d+|\b[Cc]hains? \d+|\bdata requests? \d+|owner's (?:\w+ )?(?:ruling|word|idea|menu|list)|owner's (?:to rule|\()|\bSamuel\b")


def said(pairs):
    code = ('const P = await import("./lib/publicwords.ts"); let s = ""; for await (const c of process.stdin) s += c; '
            'console.log(JSON.stringify(JSON.parse(s).map(([k, t]) => (k === "source" ? P.publicSource(t) : P.publicText(t)))));')
    r = subprocess.run([NODE, "--no-warnings", "--input-type=module", "-e", code], cwd=SITE, input=json.dumps(pairs), capture_output=True, text=True,
                       encoding="utf-8", timeout=120)
    assert r.returncode == 0, r.stderr[-800:]
    return json.loads(r.stdout)


def lists():
    out = []
    for base, _, names in os.walk(SITE):
        if any(x in base for x in ("node_modules", ".next", "public")):
            continue
        for n in names:
            if n.endswith("Decisions.tsx") or (n == "decisions.ts" and base.endswith("lib")):
                with open(os.path.join(base, n), encoding="utf-8") as f:
                    for k, t in re.findall(r'\b(text|def|source): ("(?:[^"\\\n]|\\.)*")', f.read()):
                        out.append([k, json.loads(t)])
    return out


@unittest.skipUnless(NODE, "node is not on this machine")
class TheWords(unittest.TestCase):
    def test_every_list_reads_without_a_session(self):
        pairs = lists()
        self.assertGreater(len(pairs), 300)
        for (k, t), got in zip(pairs, said(pairs)):
            self.assertIsNone(WHO.search(got), got)
            self.assertTrue(got.strip(), t)
            if not WHO.search(t):
                self.assertEqual(got, t)

    def test_what_stays(self):
        got = said([["source", "Session 75; docs/methods/shoulder_hours.md, \"On the average day\". The term is this page's."],
                    ["source", "Session 16's ruling: nothing inferred beyond the stated words."],
                    ["source", "A choice of session 88."],
                    ["text", "The supply is CAISO's own (session 118; docs/methods/x.md), and no row is filled."],
                    ["text", "Read again 26 November 2026 (chain 701, data request 27): the bill page gives 1 June 2025."]])
        self.assertEqual(got, ["docs/methods/shoulder_hours.md, \"On the average day\". The term is this page's.",
                               "Nothing inferred beyond the stated words.", "The ERW's own choice.",
                               "The supply is CAISO's own (docs/methods/x.md), and no row is filled.",
                               "Read again 26 November 2026: the bill page gives 1 June 2025."])

    def test_the_lists_draw_through_it(self):
        for base, _, names in os.walk(os.path.join(SITE, "app")):
            for n in names:
                if n == "Decisions.tsx":
                    with open(os.path.join(base, n), encoding="utf-8") as f:
                        self.assertNotRegex(f.read(), r"</strong> \{d\.(def|source)\}", os.path.join(base, n))


if __name__ == "__main__":
    unittest.main()
