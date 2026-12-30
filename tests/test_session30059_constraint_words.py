"""Session 30059: a binding constraint is said in words on /congestion, from what its operator writes and nothing else."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def words(pairs):
    exe = shutil.which("node")
    if not exe:
        raise unittest.SkipTest("node is not here")
    with open(os.path.join(ROOT, "site", "lib", "constraintwords.ts"), encoding="utf-8") as f:
        s = f.read().split("/** Session 30067")[0]   # the functions session 30067 added below read this one
    s = s.replace("export function constraintWords(name: string, monitored: string | null | undefined): string | null", "function constraintWords(name, monitored)").replace("(s: string)", "(s)")
    r = subprocess.run([exe, "-e", s + "\nconsole.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0, 'utf8')).map(([n, m]) => constraintWords(n, m))))"],
                       input=json.dumps(pairs), capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


class ConstraintWords(unittest.TestCase):
    def test_the_two_operators_forms(self):
        self.assertEqual(words([
            ["10897A_LN@CRKCREEK<7950>", "LN CRKCREEK - CUDAHY1"], ["BIGSTON", "XFMR BIGSTON - BIGSTON"], ["X", "Multi-Element Constraint"],
            ["22192_DOUBLTTP_138_22300_FRIARS  _138_BR_1 _1", None], ["22464_MIGUEL  _230_22468_MIGUEL  _500_XF_81", None],
            ["22256_ESCNDIDO_69.0_22724_SANMRCOS_69.0_BR_1 _1", None], ["6410_CP5_NG", None], ["OMS 4646112_OP-6610", None], ["Y", "PS SOONER - SOONER"]]),
            ["Line from CRKCREEK to CUDAHY1", "Transformer at BIGSTON", "Several elements together", "Line from DOUBLTTP to FRIARS, 138 kV",
             "Transformer at MIGUEL, 230 to 500 kV", "Line from ESCNDIDO to SANMRCOS, 69 kV", "Nomogram: one limit on several elements together", None, "Phase shifter at SOONER"])   # session 30067: SPP's name for it holds PHSHFT

    def test_most_of_the_pages_constraints_have_words_and_each_name_in_them_is_the_operators(self):
        with open(os.path.join(ROOT, "site", "data", "conditions", "congestion.json"), encoding="utf-8") as f:
            d = json.load(f)["constraints"]
        rows = [(c["name"], c.get("monitored")) for o in d.values() for c in o["constraints"].values()]
        got = words([list(r) for r in rows])
        self.assertGreater(sum(w is not None for w in got) / len(got), 0.85)
        for (name, mon), w in zip(rows, got):
            m = re.match(r"(?:Line|Transformer|Phase shifter|Branch) (?:at|from) (.+?)(?: to (\S.*?))?(?:, [\d.]+(?: to [\d.]+)? kV)?$", w or "")
            for part in filter(None, m.groups() if m else ()):
                self.assertIn(part, f"{name} {mon}")

    def test_the_page_draws_them(self):
        with open(os.path.join(ROOT, "site", "app", "congestion", "page.tsx"), encoding="utf-8") as f:
            self.assertIn('data-constraint-words="1"', f.read())


if __name__ == "__main__":
    unittest.main()
