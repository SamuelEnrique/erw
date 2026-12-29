"""Chain 1010, Part 2, /start (lane "sit", session 49101): the words of item QRY-10 on the start page.

Energy Research Warehouse (ERW). The start page's datacenter figure prices power per GPU-hour at 1.275 kW per GPU. That
figure is NVIDIA's maximum system power of a server of 8 GPUs, 10.2 kW, over the 8: the most the server is rated to
draw, not what one was measured to draw (the Datacenters page's hover gives the measurement). The source line under
the figure now says so in the item's words:

    "at 1.275 kW per GPU, at the server's rated maximum, and an overhead ratio of 1.56"

  1. the words are drawn in the source line of the datacenter figure, in the open;
  2. they are one constant of lib/datacenter.ts, beside the rated figure they describe, and the rated figure over the
     server's GPUs is the default the page prices at.

    python -m unittest tests.test_c1010_p2_start -v
"""

import html as _html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
READY = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
WORDS = "at the server's rated maximum"


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def words(h):
    return " ".join(_html.unescape(re.sub(r"<[^>]+>", "", h)).split())


def closed_fold_at(h, pos):
    stack = []
    for m in re.finditer(r"<details\b([^>]*)>|</details>", h[:pos]):
        if m.group(0).startswith("</"):
            stack.pop()
        else:
            stack.append(not re.search(r"\bopen\b", m.group(1)))
    return any(stack)


def draw():
    d = tempfile.mkdtemp(prefix="c1010_p2start_")
    try:
        with open(os.path.join(d, "spec.json"), "w", encoding="utf-8") as f:
            json.dump({"draws": [{"id": "start", "page": "../app/start/page.tsx", "query": {}}]}, f)
        out = subprocess.run(["node", "--no-warnings", "--import", "./scripts/events-page-register.mjs", "scripts/c1010-cop-draw.mjs",
                              os.path.join(d, "spec.json"), os.path.join(d, "out.json")], capture_output=True, text=True, encoding="utf-8", timeout=900, cwd=SITE)
        if out.returncode != 0:
            raise AssertionError((out.stderr or out.stdout)[-3000:])
        with open(os.path.join(d, "out.json"), encoding="utf-8") as f:
            got = json.load(f)["start"]
    finally:
        shutil.rmtree(d, ignore_errors=True)
    if not isinstance(got, str):
        raise AssertionError(got)
    return got


def defaults():
    lib = src("site", "lib", "datacenter.ts")
    gpu = float(re.search(r"gpu: \{ value: ([\d.]+), unit:", lib).group(1))
    pue = float(re.search(r"pue: \{ value: ([\d.]+), unit:", lib).group(1))
    return gpu, pue


@unittest.skipUnless(READY, "node and site/node_modules are needed to draw the page")
class TheStartPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.h = draw()

    def test_the_source_line_says_rated_maximum_in_the_open(self):
        gpu, pue = defaults()
        ms = list(re.finditer(r'<span data-rated-max="1">(.*?)</span>', self.h))
        self.assertEqual(len(ms), 1)
        self.assertEqual(words(ms[0].group(1)), WORDS)
        self.assertFalse(closed_fold_at(self.h, ms[0].start()))
        t = words(self.h)
        self.assertRegex(t, rf"computed by the ERW as the Datacenters page computes them, at {gpu:g} kW per GPU, ?{re.escape(WORDS)} ?, and an overhead ratio of {pue:g} ?\.")

    def test_the_line_is_the_datacenter_figures(self):
        at = self.h.index('data-rated-max="1"')
        self.assertLess(self.h.index('data-stat="gpu_hour"'), at)
        self.assertLess(at - self.h.index('data-stat="gpu_hour"'), 4000)


class TheWords(unittest.TestCase):
    def test_one_constant_beside_the_rated_figure(self):
        lib = src("site", "lib", "datacenter.ts")
        self.assertIn(f'export const RATED_MAX_WORDS = "{WORDS}";', lib)
        m = re.search(r"export const GPU_SERVER = \{ rated_kw: ([\d.]+), gpus: (\d+),", lib)
        self.assertIsNotNone(m)
        self.assertEqual(round(float(m.group(1)) / int(m.group(2)), 3), defaults()[0])
        page = src("site", "app", "start", "page.tsx")
        self.assertIn('at {DEFAULTS.gpu} kW per GPU, <span data-rated-max="1">{RATED_MAX_WORDS}</span>, and an overhead ratio of {DEFAULTS.pue}.', page)
        self.assertNotIn(f'"{WORDS}"', page)


if __name__ == "__main__":
    unittest.main()
