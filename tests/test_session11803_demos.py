"""Session 11803 (chain 790, part E) and session 11808 (the owner's instruction of 30 November 2026): /demos and its three
single pages are open to visitors, they and no other page, in no menu, and show a visitor no link into a tool; a recording has
its page's status."""

import json
import os
import re
import shutil
import subprocess
import unittest

from open_pages import OPEN, status_of  # noqa: E402  (session 30079: the one list)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class Demos(unittest.TestCase):
    def test_the_four_are_open_and_no_other_and_in_no_menu(self):
        rel = src("site", "lib", "release.ts")
        live = re.findall(r'"(/[^"]*)": "live"', rel)
        self.assertEqual(live, OPEN)
        self.assertIn('const ONLY_ITSELF = ["/demos", "/demos/battery", "/demos/network", "/demos/datacenter"];', rel)
        self.assertNotIn('"/demos', src("site", "lib", "pages.ts"))

    @unittest.skipUnless(shutil.which("node"), "node is not on this machine")
    def test_the_status_of_every_address_under_demos(self):
        js = ("import { statusOf } from './lib/release.ts'; const a = " + json.dumps(
            ["/demos", "/demos/", "/demos?x=1", "/demos/battery", "/demos/network", "/demos/datacenter", "/demos/media/battery", "/demos/media/network", "/demos/media/datacenter",
             "/demos/media", "/demos/media/other", "/demos/other", "/demos/battery/x", "/", "/network", "/cost-of-power", "/cost-of-power/battery", "/about"])
              + "; console.log(JSON.stringify(a.map((p) => [p, statusOf(p)])));")
        r = subprocess.run([shutil.which("node"), "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        got = json.loads(r.stdout)
        self.assertEqual([s for _, s in got], ["live"] * 9 + ["review"] * 4 + [status_of(p) for p, _ in got[13:]], got)

    def test_a_visitor_is_shown_no_link_into_a_tool(self):
        for page in (("page.tsx",), ("[id]", "page.tsx")):
            t = src("site", "app", "demos", *page)
            self.assertNotIn("<Link href={d.href}>", t)          # the one way to a tool is ToolLink, which a visitor is not shown
            self.assertIn("ToolLink", t)
        self.assertIn("if (!useInternal()) return", src("site", "app", "demos", "ToolLink.tsx"))

    def test_a_recording_is_behind_the_curtain(self):
        # no file under public/, which a visitor reads whatever the page's status; the route's address has no extension
        for base, _dirs, files in os.walk(os.path.join(ROOT, "site", "public")):
            self.assertEqual([f for f in files if f.endswith((".mp4", ".webm"))], [], base)
        self.assertTrue(os.path.exists(os.path.join(ROOT, "site", "app", "demos", "media", "[id]", "route.ts")))
        self.assertIn('"./data/demos/*"', src("site", "next.config.ts"))

    def test_three_demos_each_opening_its_tool(self):
        lib = src("site", "lib", "demos.ts")
        self.assertEqual(re.findall(r'\{ id: "([a-z]+)", title: ', lib), ["battery", "network", "datacenter"])
        for href in ("/cost-of-power/battery", "/network", "/cost-of-power"):
            self.assertIn(f'href: "{href}"', lib)
        self.assertIn("autoPlay muted loop playsInline", src("site", "app", "demos", "Film.tsx"))
        self.assertIn("v.muted = true;", src("site", "app", "demos", "Film.tsx"))
        self.assertIn("Not recorded yet.", src("site", "app", "demos", "DemoVideo.tsx"))

    def test_a_recording_held_is_small_enough_to_be_served_and_dated(self):
        d = os.path.join(ROOT, "site", "data", "demos")
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".mp4"):
                self.assertLess(os.path.getsize(os.path.join(d, f)), 4_300_000, f)   # a function's answer is at most 4.5 MB
                held = json.loads(src("site", "data", "demos", "recorded.json"))
                self.assertRegex(held[f[:-4]]["recorded"], r"^\d{1,2} [A-Z][a-z]+ 20\d\d$")

    def test_the_script_records_only_public_grids(self):
        demos = src("motion", "demos", "demos.mjs")
        for url in re.findall(r'(?:url|go): "([^"]+)"', demos):
            self.assertNotRegex(url, r"nyiso|isone|miso|pjm|spp")


if __name__ == "__main__":
    unittest.main()
