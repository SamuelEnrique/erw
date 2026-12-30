"""Session 30057 (the launch audit's lines on /storage and /grid): an amount of power or energy is written whole from 100 up,
the check of page numbers accepts that form for its keys alone, and a chart of hours has its labels on whole hours."""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def node(code):
    exe = shutil.which("node")
    if not exe:
        raise unittest.SkipTest("node is not here")
    r = subprocess.run([exe, "-e", code], capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


class HourTicks(unittest.TestCase):
    def run_ticks(self, cases):
        s = src("site", "components", "TimeChart.tsx")
        body = re.search(r"export function hourTicks\(.*?\n\}", s, re.S).group(0)
        body = body.replace("export function hourTicks(t0: number, t1: number, n: number): number[]", "function hourTicks(t0, t1, n)").replace("const out: number[]", "const out")
        return node(body + f"console.log(JSON.stringify({json.dumps(cases)}.map(([a, b, n]) => hourTicks(Date.parse(a), Date.parse(b), n).map((t) => new Date(t).toISOString().slice(11, 16)))))")

    def test_a_day_of_hours_is_labelled_on_whole_hours(self):
        day, phone, long, short = self.run_ticks([
            ["2026-12-20T00:00:00Z", "2026-12-20T23:00:00Z", 6], ["2026-12-20T06:00:00Z", "2026-12-21T05:00:00Z", 2],
            ["2026-12-01T00:00:00Z", "2026-12-20T00:00:00Z", 6], ["2026-12-20T00:10:00Z", "2026-12-20T00:40:00Z", 6]])
        self.assertEqual(day, ["00:00", "04:00", "08:00", "12:00", "16:00", "20:00"])
        self.assertEqual(phone, ["12:00", "00:00"])
        self.assertEqual((long, short), ([], []))          # over three days the labels are dates; within an hour none fits


class Amounts(unittest.TestCase):
    def test_the_pages_write_amounts(self):
        self.assertIn("return Math.abs(v) >= 100 ? count(v) : shown(v);", src("site", "lib", "format.ts"))
        self.assertIn("const mwText = amount;", src("site", "app", "storage", "page.tsx"))
        self.assertNotIn("shown(mw", src("site", "components", "grid", "YourGrid.tsx"))

    def test_the_check_takes_the_form_for_amounts_alone(self):
        c = src("site", "scripts", "check-values.mjs")
        line = re.search(r"const amountOk = (/.*?/)\.test\(check\) && Math\.abs\(Number\(raw\)\) >= 100", c)
        keys = ["storage|mw|operating", "storage|iso_mwh|ERCOT|operating", "series_sum|t|v|a|b|e", "griddc|ercot|mw", "gridq|t|active|x|mw",
                "storage|n|operating", "storage|n_mwh|operating", "series|ercot_dam_hub_prices|x", "battery|npv"]
        self.assertEqual(node(f"console.log(JSON.stringify({json.dumps(keys)}.map((k) => {line.group(1)}.test(k))))"), [True] * 5 + [False] * 4)


if __name__ == "__main__":
    unittest.main()
