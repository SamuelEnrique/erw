"""Chain 985 (session 33065): a finished Thesis Builder report as a page (/thesis/us-lng-export-terminals). What is held here: the
page's text is the report's file, letter for letter; every mark it carries has a line in its references; the page asks for the
internal view's cookie itself; and nothing on it offers a download, a copy or a print. What the browser draws is read by
docs/state/c985/tools/report_see.mjs (a served page is needed), which compares each tab's text with the report's."""
import hashlib
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEPT = ROOT / "site" / "data" / "thesis" / "us-lng-export-terminals.json"
PAGE = ROOT / "site" / "app" / "thesis" / "us-lng-export-terminals" / "page.tsx"
PARTS = ROOT / "site" / "components" / "thesis" / "reportview"
LIB = ROOT / "site" / "lib" / "thesis"


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


class TheReport(unittest.TestCase):
    def setUp(self):
        self.kept = json.loads(read(KEPT))
        self.md = self.kept["md"]

    def test_the_text_is_the_reports(self):
        self.assertEqual(self.md, read(ROOT / self.kept["report"]), "run docs/state/c985/tools/report_data.mjs")
        self.assertEqual(self.kept["sha256"], hashlib.sha256(self.md.encode("utf-8")).hexdigest())

    def test_every_mark_has_its_line(self):
        body, refs = self.md.split("## 12. References")
        lines = re.findall(r"^- ([ST]\d+)\. ", refs, re.M)
        self.assertEqual(len(lines), len(set(lines)))
        used = {i for m in re.findall(r"\[((?:a|[ST]\d+)(?:, (?:a|[ST]\d+))*)\]", body) for i in m.split(", ")} - {"a"}
        self.assertEqual(sorted(used - set(lines)), [])
        said = int(re.search(r"\| (\d+) sources cited \|", self.md).group(1))
        self.assertEqual(said, len(lines))

    def test_the_tabs_hold_every_section_once(self):
        n = [int(x) for m in re.findall(r"of: \[([\d, ]+)\]", read(PAGE)) for x in m.split(",")]
        self.assertEqual(n, [int(x) for x in re.findall(r"^## (\d+)\. ", self.md, re.M)])


class ThePage(unittest.TestCase):
    def test_the_page_asks_for_the_internal_view(self):
        s = read(PAGE)
        self.assertIn("if (!(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();", s)
        self.assertIn("robots: { index: false, follow: false }", s)
        self.assertIn('dynamic = "force-dynamic"', s)

    def test_nothing_offers_the_report_away(self):
        for p in [PAGE, *sorted(PARTS.glob("*.tsx"))]:
            s = "\n".join(l for l in read(p).split("\n") if not l.lstrip().startswith("//"))
            for word in ("download", "clipboard", "window.print", "print(", "createObjectURL", "ShareBar", "TableDownloads", "dangerouslySetInnerHTML"):
                self.assertNotIn(word, s, f"{p.name}: {word}")

    @unittest.skipUnless(shutil.which("node"), "no node on this machine")
    def test_the_reader_and_the_drawings(self):
        """the page's own reader, run by node: twelve sections, 151 sources, and the series' values as the tables write them"""
        src = f"""
import {{ readFileSync }} from 'node:fs';
const R = await import({json.dumps((LIB / 'reportmd.ts').as_uri())});
const r = R.readReport(JSON.parse(readFileSync({json.dumps(str(KEPT))}, 'utf-8')).md);
const t = r.sections.find((s) => s.n === 4).blocks.filter((b) => b.t === 'table');
console.log(JSON.stringify({{ n: r.sections.length, src: r.sources.reduce((a, g) => a + g.lines.length, 0), count: r.count, title: r.title, written: r.written,
  jan: t[1].rows.find((q) => q[0] === 'January 2026').slice(1).map(R.numberOf), early: t[1].rows[0].slice(1).map(R.numberOf), last: t[0].rows.at(-1).slice(1).map(R.numberOf), law: R.inline('under section 303 of the Act').map((p) => p.t) }}));
"""
        q = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", src], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(q.returncode, 0, q.stderr[-800:])
        v = json.loads(q.stdout)
        self.assertEqual((v["n"], v["src"], v["count"], v["title"], v["written"]), (12, 151, "151", "US LNG export terminals", "22 December 2026"))
        self.assertEqual(v["jan"], [8.09, 7.39, 8.72, 7.72, 11.99, 10.44])
        self.assertEqual(v["early"], [None, None, None, 2.56, 4.45, 5.44])
        self.assertEqual(v["last"], [17.34, 11.42, 16.06, 15.7])
        self.assertEqual(set(v["law"]), {"text"})


if __name__ == "__main__":
    unittest.main()
