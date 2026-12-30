"""Chain 1002 (session 44101): the composed pages of the thesis on power made on site for AI datacenters. The figures were held to chain 998's
store by that chain's own check (docs/state/c998/pages/check.py on wip/c998-thesis-aipower, run again on this copy); what is held here: every
mark opens a line of Sources, no figure is typed in a component, the counts the headlines give are the counts of the rows drawn under
them, the drawn sums are right, and the return a reader can change is the thesis's own."""
import json
import re
import shutil
import subprocess
import unittest

from tests.test_c1002_thesis_look import MARK, SITE, read, strings

ROOT = SITE.parent
AT = SITE / "data" / "thesis"
AIP = SITE / "components" / "thesis" / "paper" / "aip"
W = json.loads(read(AT / "on-site-power-for-ai-datacenters.pages.json"))
KEPT = json.loads(read(AT / "on-site-power-for-ai-datacenters.json"))


class TheWords(unittest.TestCase):
    def test_every_mark_has_its_line_and_every_line_its_mark(self):
        lines = {q["id"] for q in W["sources"]["of"]}
        used = {i for k, v in W.items() if k not in ("sources", "about") for _, s in strings({k: v}) for m in MARK.findall(s) for i in m.split(", ")} - {"a"}
        self.assertEqual((sorted(used - lines), sorted(lines - used)), ([], []))

    def test_no_dash_no_held_grid(self):
        for f in [*AIP.glob("*"), AT / "on-site-power-for-ai-datacenters.pages.json", AT / "on-site-power-for-ai-datacenters.json"]:
            self.assertNotIn(chr(0x2014), read(f), f.name)
        for at, s in strings({k: v for k, v in W.items() if k != "sources"}):
            self.assertNotRegex(s, r"\b(PJM|MISO|NYISO|ISO-NE|ISO New England|SPP)\b", at)

    def test_the_full_text_is_the_file_it_names(self):
        import hashlib
        self.assertEqual(hashlib.sha256(KEPT["md"].encode("utf-8")).hexdigest(), KEPT["sha256"])

    def test_nothing_offers_the_report_away(self):
        for p in AIP.glob("*.tsx"):
            s = "\n".join(l for l in read(p).split("\n") if not l.lstrip().startswith("//"))
            for word in ("download", "clipboard", "window.print", "print(", "createObjectURL", "dangerouslySetInnerHTML"):
                self.assertNotIn(word, s, f"{p.name}: {word}")

    def test_every_page_is_reached(self):
        route = read(SITE / "app" / "thesis" / "on-site-power-for-ai-datacenters" / "page.tsx")
        for key, _ in W["niche"]["inside"]:
            self.assertRegex(route, rf"\b{key}: <", key)
        self.assertEqual(len(W["niche"]["inside"]) + 3, 20)


class TheCounts(unittest.TestCase):
    def test_the_headlines_count_their_rows(self):
        c = W["compare"]["rows"]
        self.assertEqual((len(c), sum(not q[-1] for q in c)), (15, 10))                       # "ten of 15 deals"
        t = W["trends"]
        so = [q["so"] for q in t["rows"]] + [t["days"]["so"]]
        self.assertEqual((len(so), sum(q in ("kept", "beaten") for q in so), so.count("late"), so.count("due")), (11, 2, 5, 4))
        s = W["startups"]["rungs"]
        self.assertTrue(all(n == len(of) for _, n, of in s))
        self.assertEqual((sum(n for _, n, _ in s), s[0][1]), (34, 7))
        i = W["investors"]["rows"]
        self.assertTrue(all(q[1] == len(q[2].split(", ")) for q in i))
        self.assertEqual((i[0][1], len(i) - 1), (9, 12))                                      # NVIDIA, and twelve others
        self.assertEqual(sum(q[1] for q in W["exit"]["fourteen"]["rows"]), 14)
        self.assertEqual(len(W["first"]["rows"]), 7)

    def test_the_drawn_sums(self):
        for name, pay, fee, total in W["compare"]["leave"]["rows"]:
            self.assertEqual(pay + fee, total, name)
        self.assertEqual(W["compare"]["leave"]["rows"][1][2], round(205 * 7 / 2 + 0.01))      # half of seven years at 205
        for q in W["sellers"]["rows"]:
            if q["left"]:
                self.assertEqual(q["sold"] + q["left"], q["has"], q["who"])


@unittest.skipUnless(shutil.which("node"), "no node on this machine")
class TheReturn(unittest.TestCase):
    def test_the_sum_a_reader_can_change_is_the_thesis_s(self):
        src = """import { monthly, yearly, backAt } from "./site/lib/thesis/plant.ts";
const base = { cost: 1000, pay: 205, run: 10, years: 10, back: 0, build: 14 }, r = (o) => Number(yearly(monthly({ ...base, ...o })).toFixed(2));
console.log(JSON.stringify([r({}), r({ build: 0 }), r({ run: 0 }), r({ run: 0, build: 0 }), r({ years: 7 }), r({ years: 7, build: 0 }), r({ years: 5 }), r({ years: 5, build: 0 }), yearly(monthly({ ...base, pay: 0 })), backAt(monthly({ ...base, pay: 0 }))]));"""
        out = subprocess.run(["node", "--import", "./site/scripts/tsx-register.mjs", "--input-type=module", "-e", src], cwd=ROOT, capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr[-600:])
        self.assertEqual(json.loads(out.stdout), [12.53, 14.65, 15.12, 17.84, 6.53, 7.84, -2.5, -3.09, None, None])

    def test_the_terms_open_on_the_thesis_s_case(self):
        self.assertEqual({q["key"]: q["start"] for q in W["return"]["terms"]["inputs"]}, {"cost": 1000, "pay": 205, "run": 10, "years": 10, "back": 0, "build": 14})


if __name__ == "__main__":
    unittest.main()
