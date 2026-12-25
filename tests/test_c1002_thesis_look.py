"""Chain 1002 (session 44003): the composed pages of a Thesis Builder report. What is held here: every figure written on a
composed page stands in the report's own text; a figure that carries a source's mark stands in a line of the report that
carries one of the same marks; the drawn values are those figures; no figure is typed in the components; nothing on the
view offers a download, a copy or a print. The few figures worked out for a drawing are named one by one in WORKED."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
REPORT = SITE / "data" / "thesis" / "us-lng-export-terminals.json"
PAGES = SITE / "data" / "thesis" / "us-lng-export-terminals.pages.json"
PAPER = SITE / "components" / "thesis" / "paper"
FIG = re.compile(r"(?<![\w.,])\d[\d,]*(?:\.\d+)?(?![\w])")
MARK = re.compile(r"\[((?:a|[STR]\d+)(?:, (?:a|[STR]\d+))*)\]")

# figures no line of the report holds as they stand: each is a sum or a remainder of figures the report does hold
WORKED = {
    "21.06": 14.27 + 6.79,                   # running and starting up, EIA's file
    "38.71": 14.27 + 6.79 + 17.65,          # running, starting up and under construction, EIA's file
    "100": 3.0 * 1000 / 30,                 # Rio Grande's fees a year over all it can make, USD a tonne of capacity
    "2000": 3.0 * 1000 / 30 * 20,           # the same over the twenty years of its contracts
    "84": round(100 * 25.3 / 30),                  # Rio Grande sold (Commonwealth's 8 of 9.5 rounds to the same)
    "81": round(100 * 10.5 / 13),                  # Port Arthur's first phase, sold
    "7.82": 7.02 + 0.80,                    # EIA's 2027 with Golden Pass Train 2, which has moved there
    "2.5": 13 - 10.5,                       # Port Arthur's first phase, less what is sold
    "1.5": 9.5 - 8,                         # Commonwealth, less what is sold
    "29.7": 100 - 41.2 - 29.1,              # everyone but Cheniere and Venture Global
    "42.7": 31.0 + 11.7,                    # Venture Global's two expansions
    "6.2": 3.25 + 1.75 + 1.2,               # Cheniere's and its partnership's loan and notes
    "13.35": 8.6 + 1.75 + 0.75 + 2.25,      # Venture Global's project loan, Calcasieu's loan and notes, its own notes
    "18.78": 25.49 - 6.71,                 # Europe's price in September less a cargo's at Sabine Pass's dock
    "5.34": 7.95 - 2.61,                    # the owners' part of three costs, less what is published
    "50.6": 48.6 + 2,                       # Cheniere's units and its general partner's interest
    "23.38": 18.5 + 4.88,                   # Delfin Midstream's two holdings
}
# words of the page about itself: a count of its own rows or beliefs, not a figure of the report
OWN = {"trends.deck", "unknown.deck"}


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def strings(x, at=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from strings(v, f"{at}.{k}".lstrip("."))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from strings(v, f"{at}.{i}")
    elif isinstance(x, str):
        yield at, x


def figures(s: str) -> set[str]:
    s = re.sub(r"\b[STR]\d+\b", " ", MARK.sub(" ", s))
    return {f.rstrip(",") for f in FIG.findall(re.sub(r"\b2,000\b", "2000", s))}


class TheWords(unittest.TestCase):
    def setUp(self):
        self.md = json.loads(read(REPORT))["md"]
        self.body = self.md.split("## 12. References")[0]
        self.pages = {k: v for k, v in json.loads(read(PAGES)).items() if k != "about"}       # "about" is the file's own note
        self.known = figures(self.md)

    def test_every_figure_is_the_reports(self):
        lost = [f"{at}: {f}" for at, s in strings(self.pages) for f in sorted(figures(s)) if f not in self.known and f not in WORKED and at not in OWN]
        self.assertEqual(lost, [])

    def test_every_mark_has_its_line(self):
        lines = set(re.findall(r"^- ([ST]\d+)\. ", self.md, re.M)) | {"a"}
        used = {i for _, s in strings(self.pages) for m in MARK.findall(s) for i in m.split(", ")}
        self.assertEqual(sorted(used - lines), [])
        self.assertTrue(len(used) > 60)

    def test_a_marked_figure_stands_in_a_line_with_its_mark(self):
        """a claim is the words up to its mark; each of its figures must stand in a line of the report that carries one of the
        claim's marks (a table's line, a sentence's paragraph; a table's line that carries none has its section's marks, which
        stand over or under such a table), or, for a figure worked out, anywhere in the report's body"""
        ids_of = lambda q: set(i for m in MARK.findall(q) for i in m.split(", "))
        lines = []
        for part in re.split(r"(?m)^(?=## )", self.body):
            lines += [(ids_of(q) or (ids_of(part) if q.startswith("|") else set()), figures(q)) for q in part.split("\n") if q.strip()]
        weak = []
        for at, s in strings(self.pages):
            last = 0
            for m in MARK.finditer(s):
                ids, claim = set(m.group(1).split(", ")), s[last:m.start()]
                last = m.end()
                for f in figures(claim) - set(WORKED):
                    if re.fullmatch(r"20[123]\d|[1-9]|[12]\d|3[01]", f):      # a year, a day, a small count: held by the test above
                        continue
                    if not any(f in fs and (ids & marks or "a" in ids) for marks, fs in lines):
                        weak.append(f"{at}: {f} [{', '.join(sorted(ids))}]")
        self.assertEqual(weak, [])

    def test_what_is_worked_out_is_worked_out_right(self):
        for k, v in WORKED.items():
            self.assertAlmostEqual(float(k), v, places=6)
        for p in self.pages["capital"]["owners"]["plants"]:
            self.assertAlmostEqual(sum(q[1] for q in p["parts"]), 100, delta=0.35, msg=p["name"])

    def test_a_drawn_value_is_the_one_written_beside_it(self):
        y = self.pages["unit"]["years"]
        self.assertEqual((y["v"]["cost"], y["v"]["fee"], y["v"]["n"]), (31.4, 3, 20))
        self.assertTrue({"31.4", "3.0"} <= self.known)
        self.assertEqual(-(-y["v"]["cost"] // y["v"]["fee"]), 11)          # "in the eleventh year"
        self.assertIn("eleventh", y["cross"])
        c = self.pages["companies"]
        self.assertAlmostEqual(sum(q["value"] for q in c["strip"]["parts"]), 100, places=6)
        for q in c["strip"]["parts"]:
            self.assertEqual(q["says"], f"{q['value']}%")
        gp = next(q for g in c["groups"] for q in g["of"] if q["name"] == "Golden Pass LNG")
        self.assertAlmostEqual(gp["runs"], 0.80 * 40 / 5.2, delta=0.01)     # EIA's 40 Mt/y for 5.2 Bcf/d
        self.assertAlmostEqual(gp["builds"], 2 * 0.80 * 40 / 5.2, delta=0.01)
        split = self.pages["capital"]["split"]["parts"]
        self.assertAlmostEqual(100 * split[0]["value"] / 24.5, 68, delta=0.5)
        self.assertGreater(split[2]["value"], split[1]["value"])            # "most of that is not published"
        for r in self.pages["unit"]["fees"]["rows"]:
            self.assertTrue({f"{r['lo']:.2f}", f"{r['hi']:.2f}"} <= figures(r["says"]), r["name"])
        for r in self.pages["niche"]["sold"]["rows"]:
            self.assertIn(f"{r['sold']:g}", {f"{float(x):g}" for x in figures(r["says"].replace("%", ""))}, r["name"])
        for b in self.pages["believe"]["of"]:
            for r in b["draw"]["rows"]:
                self.assertIn(r["v"], {float(x.replace(",", "")) for x in figures(r["say"].replace("%", ""))}, r["name"])
                self.assertTrue(figures(r["say"].replace("%", "")) <= self.known | set(WORKED), r["name"])
                for q in r.get("more", []):
                    self.assertIn(f"{q['v']:g}", {f"{float(x):g}" for x in self.known if "," not in x} | set(WORKED))


class TheParts(unittest.TestCase):
    def test_nothing_offers_the_report_away(self):
        for p in sorted([*PAPER.glob("*.tsx"), *(SITE / "components" / "news").glob("*.tsx")]):
            s = "\n".join(l for l in read(p).split("\n") if not l.lstrip().startswith("//"))
            for word in ("download", "clipboard", "window.print", "print(", "createObjectURL", "ShareBar", "TableDownloads", "dangerouslySetInnerHTML"):
                self.assertNotIn(word, s, f"{p.name}: {word}")

    def test_the_words_have_no_dash_of_that_kind(self):
        for p in [PAGES, *PAPER.glob("*.tsx"), *(SITE / "components" / "news").glob("*")]:
            self.assertNotIn(chr(0x2014), read(p), p.name)

    @unittest.skipUnless(shutil.which("node"), "no node on this machine")
    def test_the_tables_are_read(self):
        """the figures of the drawings, read by the page's own code out of the report's tables"""
        src = f"""
const P = await import({json.dumps((SITE / 'lib' / 'thesis' / 'paper.ts').as_uri())});
const R = await import({json.dumps((SITE / 'lib' / 'thesis' / 'reportmd.ts').as_uri())});
import {{ readFileSync }} from 'node:fs';
const r = R.readReport(JSON.parse(readFileSync({json.dumps(str(REPORT))}, 'utf-8')).md);
const b = P.build(r), v = P.volumes(r), d = P.deals(r), i = P.income(r), a = P.agreements(r);
console.log(JSON.stringify({{ b, exports: v.exports.at(-1).v, deals: d.length, loans: d.slice(0, 4).reduce((x, q) => x + q.v, 0), net: i.at(-1).v, top: i[0].v,
  agreements: a.length, sold: a.reduce((x, q) => x + q.v, 0), costs: P.costs(r).length, terminals: P.terminals(r).length, rules: P.rules(r).length, makers: P.suppliers(r).length }}));
"""
        reg = (SITE / "scripts" / "tsx-register.mjs").as_uri()
        q = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--import", reg, "--input-type=module", "-e", src], capture_output=True, text=True, encoding="utf-8", cwd=SITE)
        self.assertEqual(q.returncode, 0, q.stderr[-800:])
        v = json.loads(q.stdout)
        self.assertEqual((v["b"]["running"], v["b"]["starting"], v["b"]["total"]), (14.27, 6.79, 17.65))
        self.assertAlmostEqual(sum(q["v"] for q in v["b"]["due"]), 17.65, delta=0.03)
        self.assertEqual((v["exports"], v["deals"], v["agreements"], v["costs"], v["terminals"], v["rules"], v["makers"]), (17.34, 23, 20, 8, 7, 9, 4))
        self.assertAlmostEqual(v["loans"], 25.15, places=6)
        self.assertAlmostEqual(v["sold"], 25.25, places=6)
        self.assertEqual((v["top"], v["net"]), (7.47, 1.69))


class LandingPage(unittest.TestCase):
    """the landing page types no figure that the sample, the trail's rows or the readers' record does not hold"""

    def setUp(self):
        self.words = json.loads(read(SITE / "data" / "thesis" / "landing.json"))
        self.rows = json.loads(read(SITE / "data" / "thesis" / "trace_rows.json"))

    def test_the_trail_sums(self):
        text = read(REPORT)
        dock, heat = dict(self.rows["dock"]["months"])["September"], self.rows["dock"]["heat"]
        self.assertEqual(f"{dock / heat:.2f}", "6.71")
        self.assertEqual(f"{25.49 - 6.71:.2f}", "18.78")
        for f in ("25.49", "6.71", "1.036"):
            self.assertIn(f, text)
        self.assertIn(self.rows["dock"]["heatSource"], text)

    def test_every_figure_has_a_home(self):
        held = read(REPORT) + "".join(read(SITE / "data" / "thesis" / f"{q}.json") for q in ("next-generation-geothermal", "on-site-power-for-ai-datacenters"))
        record = read(ROOT / "docs" / "state" / "c1002" / "lng_readers_record.md")
        years = {"2026", "2027", "24", "22"}
        for at, s in strings({k: v for k, v in self.words.items() if k != "about"}):
            for f in figures(s) - years:
                self.assertTrue(f in held or re.search(rf"\b{re.escape(f)}\b", record), f"{at}: {f}")

    def test_no_testimonial_or_logo(self):
        page = read(PAPER / "Landing.tsx")
        self.assertNotRegex(page, r"<img|<Image|<blockquote")


if __name__ == "__main__":
    unittest.main()
