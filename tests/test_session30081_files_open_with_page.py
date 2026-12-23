"""Session 30081 (chain 970, row C990-2; Samuel's yes of 22 December 2026): a tool's own files open with its page and shut with it.

Read from site/proxy.ts in node, with a page's line in site/lib/release.ts set each way in memory: no build, no network."""
import glob
import json
import os
import shutil
import subprocess
import unittest

from open_pages import status  # noqa: E402  (session 30079: the one list)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
OWNER = {"seller": "/cost-of-power/seller", "battery": "/cost-of-power/battery", "board": "/board"}
HELD = ("pjm", "miso", "nyiso", "isone")


def files(folder):
    out = [os.path.relpath(p, os.path.join(SITE, "public")).replace(os.sep, "/") for p in glob.glob(os.path.join(SITE, "public", folder, "**", "*.*"), recursive=True)]
    return sorted("/" + p for p in out if "__pycache__" not in p)


@unittest.skipUnless(shutil.which("node"), "node is not here")
class FilesOpenWithTheirPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        board = [p for p in files("board/s") if "battery" in p or "storage" in p]
        cls.own = {"seller": files("seller"), "battery": files("battery"), "board": board}
        cls.never = ["/seller/../problems/2026-11-21/networks-and-money-e4.csv", "/battery/%2e%2e/problems/x.csv", "/problems/2026-10-15/prices-and-your-bill-b2.csv",
                     "/problems/2026-11-21/networks-and-money-e4.csv", "/findings/siting_gigawatt.csv", "/findings/batteries_lunch.csv", "/attention/stories/2026-10-05.json", "/network/story_uri_2021.json"]
        js = ("const proxy = await import('./proxy.ts'); const { RELEASE } = await import('./lib/release.ts');"
              f"const own = {json.dumps(cls.own)}, owner = {json.dumps(OWNER)}, never = {json.dumps(cls.never)}; const out = {{ today: {{}} }};"
              "const read = () => Object.fromEntries(Object.entries(own).map(([k, fs]) => [k, [...new Set(fs.map((f) => proxy.visitorGets(f)))]]));"
              "out.today = read(); for (const p of Object.values(owner)) RELEASE[p] = 'review'; out.shut = read();"
              "for (const [k, p] of Object.entries(owner)) { RELEASE[p] = 'live'; out[k] = read(); out[k + '_never'] = never.map((f) => proxy.visitorGets(f)); RELEASE[p] = 'review'; }"
              "console.log(JSON.stringify(out));")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=120)
        if r.returncode:
            raise AssertionError(r.stderr[-1200:])
        cls.out = json.loads(r.stdout.strip().splitlines()[-1])

    def test_there_are_files_to_open(self):
        for k, n in (("seller", 6), ("battery", 12), ("board", 30)):
            self.assertGreaterEqual(len(self.own[k]), n, k)

    def test_shut_while_the_page_is_in_review(self):
        self.assertEqual(self.out["shut"], {k: ["closed"] for k in OWNER})

    def test_a_page_opens_its_own_files_and_no_others(self):
        for k in OWNER:
            self.assertEqual(self.out[k], {x: ["open" if x == k else "closed"] for x in OWNER}, k)
            self.assertEqual(set(self.out[k + "_never"]), {"closed"}, k)

    def test_the_problem_sets_files_need_all_three_pages(self):
        """Session 30086: open only when the problem sets, Batteries and Generators are; the one file with held prices never."""
        need = ["/learn/problems", "/cost-of-power/seller", "/cost-of-power/battery"]
        js = ("const proxy = await import('./proxy.ts'); const { RELEASE } = await import('./lib/release.ts');"
              f"const fs = {json.dumps(files('problems'))}, need = {json.dumps(need)}; const out = [];"
              "for (let m = 0; m < 8; m++) { need.forEach((p, i) => { RELEASE[p] = m & (1 << i) ? 'live' : 'review'; }); out.push(fs.filter((f) => proxy.visitorGets(f) === 'open')); }"
              "out.push(['/problems/2026-10-15//prices-and-your-bill-b2.csv', '/problems/x/2026-10-15/prices-and-your-bill-b2.csv', '/problems/2026-10-15/Prices-And-Your-Bill-B2.csv',"
              "'/problems/2026-10-15/prices%2Dand-your-bill-b2.csv', '/problems/../findings/siting_gigawatt.csv'].filter((f) => proxy.visitorGets(f) === 'open'));"
              "console.log(JSON.stringify(out));")
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=SITE, capture_output=True, text=True,
                           encoding="utf-8", timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-1200:])
        out = json.loads(r.stdout.strip().splitlines()[-1])
        self.assertEqual(out[:7] + [out[8]], [[]] * 8)
        csvs = [f for f in files("problems") if f != "/problems/2026-10-15/prices-and-your-bill-b2.csv"]
        self.assertGreater(len(csvs), 100)
        self.assertEqual(out[7], csvs)

    def test_today_follows_the_list(self):
        self.assertEqual(self.out["today"], {k: ["open" if status(p) == "live" else "closed"] for k, p in OWNER.items()})

    def test_no_file_that_opens_is_of_a_held_grid(self):
        for k, fs in self.own.items():
            for f in fs:
                self.assertFalse(any(g in f.lower() for g in HELD), f)


if __name__ == "__main__":
    unittest.main()
