"""Session 12201 (chain 800, part B): the reviewer link (site/lib/reviewer.ts, site/proxy.ts, scripts/reviewer_token.py).

Energy Research Warehouse (ERW). No network, no model, no build. The node tests of site/scripts/test-reviewer.mjs hold
the behaviour (switch off: nothing opens; on: the listed pages open to a reviewer's cookie and five unlisted do not; the
transport addresses of an unlisted page 404; a date past EXPIRES closes everything; one label switched off leaves the
others). This file runs them when the site's packages are installed, and holds without them what must never change:
no battery, storage or game page on the list or under it (Samuel's ruling of 4 December 2026), the switch off by
default, no token in the repository, and no live line added to the release list.

    python -m unittest tests.test_session12201_reviewer -v
"""

import importlib.util
import os
import re
import shutil
import subprocess
import unittest

from open_pages import OPEN  # noqa: E402  (session 30079: the one list)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def listed():
    """The list of site/lib/reviewer.ts, read from its source: [(path, under)]."""
    block = src("site", "lib", "reviewer.ts").split("export const REVIEWER_PAGES")[1].split("];")[0]
    return [(m.group(1), m.group(2) == "true") for m in re.finditer(r'\{ path: "([^"]+)", under: (true|false) \}', block)]


FORBIDDEN = ["/cost-of-power/battery", "/cost-of-power/seller", "/battery", "/storage", "/shoulder", "/play", "/demos/battery",
             "/battery/customer", "/play/battery", "/play/ev", "/storage/buildout", "/cost-of-power/battery/awards"]


class TheList(unittest.TestCase):
    def test_the_list_is_tonights(self):
        self.assertEqual([p for p, _ in listed()], ["/start", "/grid", "/cost-of-power", "/ask", "/research", "/thesis", "/about", "/data",
                                                    "/data/methods", "/terms", "/privacy"])
        under = dict(listed())
        # the Datacenters page alone: the battery and seller tabs live under its address
        self.assertFalse(under["/cost-of-power"])
        self.assertFalse(under["/data"])

    def test_no_battery_storage_or_game_path_is_listed_or_reachable_under_one(self):
        never = re.search(r"export const NEVER = /(.*)/i;", src("site", "lib", "reviewer.ts")).group(1)
        rx = re.compile(never.replace("\\/", "/"), re.I)
        for p, under in listed():
            self.assertIsNone(rx.search(p), p)
            for f in FORBIDDEN:
                self.assertFalse(f == p, f)
                if under:
                    self.assertFalse(f.startswith(p + "/"), f"{f} is reachable under {p}")
        for f in FORBIDDEN:
            self.assertIsNotNone(rx.search(f), f"{f} is not refused by NEVER")


class TheSwitchAndTheTokens(unittest.TestCase):
    def test_off_unless_the_variable_says_on(self):
        t = src("site", "lib", "reviewer.ts")
        self.assertIn('return (env.REVIEWER_LINKS ?? "").trim().toLowerCase() === "on";', t)
        self.assertIn("if (!switchedOn(env) || expired(now)", t)
        self.assertRegex(t, r'export const EXPIRES = "2026-\d\d-\d\dT23:59:59Z";')

    def test_compared_in_constant_time_and_the_cookie_holds_a_digest(self):
        t = src("site", "lib", "reviewer.ts")
        self.assertIn("d |= have.charCodeAt(i) ^ want.charCodeAt(i);", t)
        p = src("site", "proxy.ts")
        self.assertIn("res.cookies.set(REVIEWER_COOKIE, dig, { httpOnly: true,", p)
        self.assertNotRegex(p, r"cookies\.set\(REVIEWER_COOKIE, m\[1\]")
        # session 371's line stays the one before the 404 (tests/test_session5101.py, scripts/test-curtain.mjs)
        self.assertRegex(p, r'if \(await cookieOpens\(have, token\)\) return NextResponse\.next\(\);[^\n]*\n\s*if \(gets === "closed"\)')

    def test_no_token_or_digest_in_the_repository(self):
        for parts in (("site", "lib", "reviewer.ts"), ("site", "proxy.ts"), ("scripts", "reviewer_token.py"), (".github", "workflows")):
            path = os.path.join(ROOT, *parts)
            files = [path] if os.path.isfile(path) else [os.path.join(b, n) for b, _, ns in os.walk(path) for n in ns]
            for f in files:
                t = open(f, encoding="utf-8", errors="replace").read()
                self.assertNotRegex(t, r"reviewer-[1-8]:[0-9a-f]{64}", f)
                self.assertNotRegex(t, r"REVIEWER_TOKENS\s*=\s*['\"]?\S*[0-9a-f]{64}", f)

    def test_the_token_script_makes_a_token_the_site_reads(self):
        spec = importlib.util.spec_from_file_location("reviewer_token", os.path.join(ROOT, "scripts", "reviewer_token.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        tok = mod.make_token()
        self.assertRegex(tok, r"^[A-Za-z0-9_-]{43}$")
        self.assertNotEqual(tok, mod.make_token())
        self.assertRegex(mod.digest(tok), r"^[0-9a-f]{64}$")
        # the same prefix as the site's reviewerDigest
        self.assertIn("erw-reviewer:${token}", src("site", "lib", "reviewer.ts"))
        self.assertEqual(mod.main(["--label", "reviewer-9"]), 2)
        self.assertEqual(mod.LABELS, [f"reviewer-{i}" for i in range(1, 9)])


class TheSiteStaysPrivate(unittest.TestCase):
    def test_no_live_line_beyond_the_four_demo_pages(self):
        live = re.findall(r'"(/[^"]*)": "live"', src("site", "lib", "release.ts"))
        self.assertEqual(live, OPEN)

    def test_no_em_or_en_dash(self):
        for parts in (("site", "lib", "reviewer.ts"), ("site", "proxy.ts"), ("site", "components", "Reviewer.tsx"), ("site", "app", "api", "reviewer", "route.ts"),
                      ("site", "scripts", "test-reviewer.mjs"), ("scripts", "reviewer_token.py")):
            t = src(*parts)
            self.assertNotIn(chr(0x2014), t, parts)
            self.assertNotIn(chr(0x2013), t, parts)


class TheNodeTests(unittest.TestCase):
    def test_node_tests_pass(self):
        n = shutil.which("node")
        if not n:
            raise unittest.SkipTest("node is not on the path")
        if not os.path.isdir(os.path.join(SITE, "node_modules", "next")):
            raise unittest.SkipTest("the site's packages are not installed (the gate's suite runs before npm ci)")
        r = subprocess.run([n, "--no-warnings", "--import", "./scripts/alias-register.mjs", "scripts/test-reviewer.mjs"],
                           cwd=SITE, capture_output=True, text=True, timeout=180)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-4000:])
        self.assertIn("11 tests passed", r.stdout)   # session 12205: the held grids by query; chain 900: the links ended

    def test_the_caps_tests_pass(self):
        # session 12205 (chain 800, part B 6): lib/reviewercap.ts, with a stand-in for the database's counter
        n = shutil.which("node")
        if not n:
            raise unittest.SkipTest("node is not on the path")
        if not os.path.isdir(os.path.join(SITE, "node_modules", "next")):
            raise unittest.SkipTest("the site's packages are not installed (the gate's suite runs before npm ci)")
        r = subprocess.run([n, "--no-warnings", "--import", "./scripts/alias-register.mjs", "scripts/test-reviewer-cap.mjs"],
                           cwd=SITE, capture_output=True, text=True, timeout=180)
        self.assertEqual(r.returncode, 0, (r.stdout + r.stderr)[-4000:])
        self.assertIn("5 tests passed", r.stdout)


class TheCaps(unittest.TestCase):
    def test_the_caps_are_samuels_numbers_and_stay_on_the_server(self):
        rv = src("site", "lib", "reviewer.ts")
        self.assertIn("export const THESIS_RUNS_PER_TOKEN = 2;", rv)
        self.assertIn("export const ASK_QUESTIONS_PER_TOKEN_DAY = 20;", rv)
        self.assertNotIn("lib/guard", rv)      # the browser reads reviewer.ts: the database stays out of it
        cap = src("site", "lib", "reviewercap.ts")
        self.assertIn('import { limited, type Limited } from "@/lib/guard";', cap)
        self.assertIn("{ everybody: true }", cap)


if __name__ == "__main__":
    unittest.main()
