"""Session 12410 (chain 805, window 3's hostile read, runs/c805/hostile-read.md rows M4, M5, M9, M11, M12): /data says one
status a table row, calls no held publisher public, draws no list of every method note, links no row to the unreleased
Redivis dataset, and lists method notes only under tools a reviewer may open.

No request, no model call, nothing written. The checks that run the site's own code (lib/datasources.ts through node and
scripts/alias-register.mjs) skip when node or the site's node_modules is not here.
"""
import json
import os
import shutil
import subprocess
import unittest
from open_pages import status_of  # noqa: E402  (session 30079: the one list)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def node_json(code):
    """Run code in node with the site's aliases; it prints one JSON value."""
    node = shutil.which("node")
    if not node or not os.path.isdir(os.path.join(SITE, "node_modules")):
        raise unittest.SkipTest("node or the site's node_modules is not here")
    r = subprocess.run([node, "--no-warnings", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", code],
                       cwd=SITE, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        raise AssertionError(r.stdout[-2000:] + r.stderr[-2000:])
    return json.loads(r.stdout.strip().splitlines()[-1])


class DataPage(unittest.TestCase):
    def test_m4_a_row_says_one_status_and_a_table_not_public_is_held(self):
        page = src("site", "app", "data", "page.tsx")
        # one status from the license record, said by the License, Download and In your tools columns alike
        self.assertIn("function rowStatus(r: { table_name: string; license: string }): string {", page)
        self.assertIn('<span className="text-muted" data-held="unsettled">Held</span>', page)  # session 13508 (FD16)
        self.assertIn("Not public ({rowStatus(r)})", page)
        self.assertNotIn("Not public ({verdictOf(r.table_name)})", page)
        # the License column no longer prints the catalogue's "public" for a table the packages refuse
        lic = page[page.index("the publisher's own page asks for permission; none is recorded yet"):]
        lic = lic[:lic.index("</td>")]
        self.assertLess(lic.index("refusal(r.table_name)"), lic.index("r.license"))
        # a table not public is held before the download and the plain words are tested
        cell = page[page.index('data-held={openNames.has(r.table_name) ? "part" : "whole"}'):]
        self.assertLess(cell.index('data-held="unsettled"'), cell.index("/api/download?table="))

    def test_m5_no_held_publisher_is_called_public(self):
        ds = src("site", "lib", "datasources.ts")
        self.assertIn("if (s.license) e.licenses.add(sourceLicense(s, verdicts));", ds)
        self.assertIn("publishers(DOCS.sources, cat.ok ? cat.data : [], DOCS.license_verdicts ?? [])", src("site", "app", "data", "page.tsx"))
        got = node_json(
            'const ds = await import("@/lib/datasources"); const { DOCS } = await import("@/lib/markdown");'
            "console.log(JSON.stringify(ds.publishers(DOCS.sources, [], DOCS.license_verdicts ?? []).map((p) => [p.publisher, p.licenses])));")
        labels = dict((p, set(l)) for p, l in got)
        for name in ("Amazon Web Services", "Google", "Microsoft", "Equinix"):
            self.assertIn(name, labels)
            self.assertNotIn("public", labels[name], name)
        nyiso = [p for p in labels if "(NYISO)" in p or p == "NYISO"]
        self.assertTrue(nyiso)
        for p in nyiso:
            self.assertNotIn("public", labels[p], p)
        # a publisher whose verdict is "may be public" keeps its label
        self.assertIn("public", labels.get("EIA", {"public"}))

    def test_m9_the_list_of_every_method_note_is_not_drawn(self):
        page = src("site", "app", "data", "page.tsx")
        self.assertNotIn("Every method note", page)
        self.assertNotIn("Object.entries(DOCS.methods)", page)
        self.assertIn("data-notes-by-tool={byTool.length}", page)   # the notes by tool stay

    def test_m11_no_row_links_redivis_until_release(self):
        page = src("site", "app", "data", "page.tsx")
        at = page.index("{cat.data.map((r) => (")
        rows = page[at:page.index("</tbody>", at)]
        self.assertNotIn("site.redivis.url", rows)
        self.assertNotIn("Redivis\n", rows.replace("\r\n", "\n"))
        self.assertIn(">Not yet released</span>", rows)

    def test_m12_the_methods_index_lists_only_open_tools(self):
        ds = src("site", "lib", "datasources.ts")
        self.assertIn("return reviewerMay(href) || isLive(href);", ds)
        self.assertIn(".filter((t) => toolOpen(t.href))", ds)
        got = node_json(
            'const ds = await import("@/lib/datasources"); const r = await import("@/lib/reviewer"); const rel = await import("@/lib/release");'
            "const t = ds.notesByTool(); console.log(JSON.stringify({ hrefs: t.map((x) => x.href),"
            " closed: t.filter((x) => !(r.reviewerMay(x.href) || rel.isLive(x.href))).map((x) => x.href),"
            " shut: t.flatMap((x) => x.methods).filter((m) => !r.reviewerMay(`/data/methods/${m}`)) }));")
        self.assertEqual(got["closed"], [])
        self.assertEqual(got["shut"], [])
        self.assertTrue(got["hrefs"])
        for gone in ("/cost-of-power/battery", "/cost-of-power/seller", "/storage", "/board", "/deals", "/play/ev"):
            if status_of(gone) == "review":
                self.assertNotIn(gone, got["hrefs"])

    def test_no_em_dash_in_what_this_session_wrote(self):
        for f in ("site/app/data/page.tsx", "site/lib/datasources.ts", "tests/test_session12410_data.py"):
            self.assertNotIn(chr(0x2014), src(*f.split("/")), f)


if __name__ == "__main__":
    unittest.main()
