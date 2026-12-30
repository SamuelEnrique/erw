"""Session 5171: where the site redirects to, and which files its server reads
(docs/reviews/security-faults-2026-11-13.md, "The fresh pass", session 5171).

Energy Research Warehouse (ERW). No network, no model, no build: the source is read.

    a redirect goes to a path the code names on this site, never to an address a request supplied
    a file is read from the disk by a name the site holds in a list, or one bounded by a pattern with no path in it;
    the files of the site's server that read the disk are listed here, so a new one is read before it lands

    python -m unittest tests.test_session5171 -v
"""

import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def site_files():
    out = [os.path.join(SITE, "proxy.ts")]
    for d in ("app", "components", "lib"):
        for base, dirs, names in os.walk(os.path.join(SITE, d)):
            dirs[:] = [x for x in dirs if x != "_retired"]
            out += [os.path.join(base, n) for n in names if n.endswith((".ts", ".tsx"))]
    return sorted(out)


def rel(f):
    return os.path.relpath(f, SITE).replace(os.sep, "/")


def code_lines(text):
    return [line for line in text.splitlines() if not line.lstrip().startswith(("//", "*", "/*"))]


class ARedirectGoesWhereTheCodeSays(unittest.TestCase):
    def test_every_answer_that_redirects_names_a_path_of_this_site(self):
        seen = 0
        for f in site_files():
            for line in code_lines(open(f, encoding="utf-8").read()):
                for m in re.finditer(r"(?:NextResponse|Response)\.redirect\(\s*(.{0,60})", line):
                    seen += 1
                    self.assertRegex(m.group(1), r"""^new URL\(\s*["'`]/""", f"{rel(f)}: a redirect whose address does not begin with a path of this site: {m.group(1)[:50]}")
                    self.assertIn("req.url)", line, f"{rel(f)}: a redirect not resolved against this request's own address")
        # a floor, so the scan cannot pass by finding nothing (seven once the old unlock link is retired: its GET redirects no more)
        self.assertGreaterEqual(seen, 6)

    def test_every_page_that_redirects_names_a_path_of_this_site(self):
        seen = {}
        for f in site_files():
            t = open(f, encoding="utf-8").read()
            if not re.search(r"""import \{[^}]*\b(?:redirect|permanentRedirect)\b[^}]*\} from ["']next/navigation["']""", t):
                continue
            for line in code_lines(t):
                for m in re.finditer(r"\b(?:redirect|permanentRedirect)\(\s*(.{0,40})", line):
                    seen.setdefault(rel(f), []).append(m.group(1))
        # chain 805 (session 12405): /ask is a page again, no longer a redirect into the Grid tool
        # chain 805 (session 12405): /data/methods, the methods index release.ts names, goes to the Data page's notes by tool
        # chain 1012 (session 44118): /thesis/paper, the address of the Thesis Builder's new front page, goes to "/thesis?look=paper",
        # a path the code names; nothing of the request is in it
        self.assertEqual(sorted(seen), ["app/data/methods/page.tsx", "app/play/battery/page.tsx", "app/thesis/paper/page.tsx"], "a page now redirects: read where to, then list it here")
        self.assertTrue(all(a.startswith('"/play/battery?mode=normal"') for a in seen["app/play/battery/page.tsx"]))
        self.assertTrue(all(a.startswith('"/data#methods"') for a in seen["app/data/methods/page.tsx"]))
        self.assertTrue(all(a.startswith('"/thesis?look=paper"') for a in seen["app/thesis/paper/page.tsx"]))

    def test_no_destination_is_read_from_the_address(self):
        for f in site_files():
            t = "\n".join(code_lines(open(f, encoding="utf-8").read()))
            # ("to" is not in the list: the price board reads a range's end by that name, a date)
            self.assertNotRegex(t, r"""(?:searchParams|sp|q|params)\.get\(\s*["'](?:next|return|returnTo|return_to|redirect|redirect_to|continue|dest|destination|url|goto)["']""",
                                f"{rel(f)} reads a destination from the address")


# The files of the site's server that read the disk, each with the line that decides the name it reads.
READS_THE_DISK = {
    "app/attention/page.tsx": 'path.join(process.cwd(), "data", "attention.json")',
    "app/grid/prices-map/route.ts": 'path.join(process.cwd(), "data", "regions", "prices_map.json")',   # session 8013: one fixed file of the data machine's
    # chain 800, session 13124 (row LA86): the internal view's form of the same fixed file
    "app/internal/full/grid/prices-map/route.ts": 'path.join(process.cwd(), "data", "regions", "prices_map.json")',
    "app/cost-of-power/seller/model.ts": "HUBS.grids[iso]",                                   # a file the site's own index names (window P1's file)
    "app/play/ev/page.tsx": 'path.join(process.cwd(), "data", "ev_prices.json")',
    # chain 825 (the laptop's row FV12): the internal Research page's stored answers, one fixed file no visitor's words reach
    "app/internal/research/page.tsx": 'path.join(process.cwd(), "data", "research", "answers.json")',
    # chain 840 (part B): the sixty test questions' record, one fixed file no visitor's words reach
    "app/internal/research/Sixty.tsx": 'path.join(process.cwd(), "data", "research", "sixty_c840.json")',
    "app/internal/research/Twenty.tsx": 'path.join(process.cwd(), "data", "research", "twenty_c840.json")',   # chain 840 (part D2): the same, for the twenty
    "app/severance/finder/download/route.ts": "const f = `${outDir()}/${FLAGS}`;",
    "app/severance/lease/real/page.tsx": r"if (!fs.existsSync(idx) || !/^[OG]-[0-9A-Z]{2}-\d{1,6}$/.test(lease)) return null;",
    "lib/chat/pagefiles.ts": 'path.join(process.cwd(), "data", "resources", "manifest.json")',   # the Ask engine's (window P3's file): its names come from the manifest and the tools' indexes
    "lib/companydata.ts": "if (!/^[a-z0-9-]{1,80}$/.test(id)) return null;",
    # session 8004 (chain 501's desk): the whole country's page files under data/regions/. Every caller names a fixed
    # file or one built from a code the site holds (countrydemand.placeOf: /^(ba-)?([a-z0-9]{2,8})$/ and the index;
    # the region codes; the event pages' own names), so no visitor's words reach a path
    "lib/countryfiles.ts": 'return process.env.ERW_REGIONS_DIR ?? path.join(process.cwd(), "data", "regions");',
    "lib/regionsdata.ts": 'return regionsFile("ba_boundaries.json");',
    "lib/datacenterdata.ts": "const g = INDEX.grids[grid];",
    # session 10402 (chain 720): the equities page files under data/equities/. A series' file is the one the list names
    # for an id the address names (the id is looked up in the list: lib/equities.ts picksOf, never used as a path), and a
    # name that is not a plain .json file name, or one under series/, is refused, as is any "..".
    "lib/equitiesfiles.ts": r'if (!/^(series\/)?[A-Za-z0-9][A-Za-z0-9._-]*\.json$/.test(rel) || rel.includes("..")) return null;',
    "lib/finder.ts": "const f = `${outDir()}/${SUMMARY}`;",
    "lib/findings.ts": "if (!/^[a-z0-9_.-]+$/i.test(cardId) || !fs.existsSync(f)) return null;",
    "lib/howsoondata.ts": None,
    # session 8901 (chain 507, part C): the problem sets' page files (the pf| key). Every caller names a fixed file under
    # data/ (lib/problemsets/*.ts); the name is refused unless it is a .json path under data/ with no "..", "." or empty step
    "lib/pagefile.ts": "if (!parsePf(`pf|${file}|`)) throw new Error(`not a page file under site/data: ${file}`);",
    "lib/policyweekdata.ts": None,
    # session 10401 (chain 720): the ERW forecast's page files under data/predict/. A place's file is the one the index
    # names for a place the address names (the place is looked up in the index, never used as a path), the two ledgers
    # are two fixed names, and a name that is not a plain .json file name is refused
    # session 11803: a demo's film, by one of three names of the list in the same file; recorded.json is a fixed name
    "lib/demos.ts": "const d = demoOf(id);",
    "lib/predictfiles.ts": r"if (!/^[a-z0-9][a-z0-9_-]*\.json$/.test(name)) return null;",
    "lib/problemEditions.ts": r"if (!/^\d{4}-\d{2}-\d{2}$/.test(date) || !editions().includes(date)) return null;",
    "lib/problems.ts": 'path.join(process.cwd(), "data", "merchant_snapshot.json")',
    "lib/resourcesdata.ts": 'if (!/^[A-Za-z0-9._-]+$/.test(file) || file.includes("..")) return null;',
    "lib/rulesdata.ts": None,
    # session 8014 (chain 581, parts B and C): every state's page file under data/states/, read by a two-letter code the
    # index names (the index itself a fixed file); no visitor's words reach a path
    # chain 800, session 13000 (laptop row LA48, written in session 13062): the Network view's stories under
    # public/network/, read by an event the address names only when it is a plain word and one of the files present
    "lib/stories.ts": "if (!EVENT.test(event) || !storyEvents().includes(event)) return null;",
    "lib/states.ts":"if (!index || !CODE.test(c) || !index.states.some((r) => r.state.toLowerCase() === c)) return null;",
}


class AFileIsReadByANameTheSiteHolds(unittest.TestCase):
    def test_the_files_that_read_the_disk_are_the_listed_ones(self):
        reads = sorted(rel(f) for f in site_files() if re.search(r"""from ["'](?:node:)?fs(?:/promises)?["']""", open(f, encoding="utf-8").read()))
        self.assertEqual([r for r in reads if r not in READS_THE_DISK], [], "a file of the site's server now reads the disk: read how it names what it reads, then list it in READS_THE_DISK")

    def test_each_name_is_decided_as_listed(self):
        for name, line in READS_THE_DISK.items():
            p = os.path.join(SITE, *name.split("/"))
            if line is None or not os.path.exists(p):
                continue
            self.assertIn(line, open(p, encoding="utf-8").read(), f"{name}: the line that decided the file's name is gone")

    def test_a_card_or_a_layer_cannot_name_a_folder(self):
        # the two patterns that allow a dot allow no slash, so "..", even where it passes, names no other folder
        self.assertNotRegex("^[a-z0-9_.-]+$", r"[/\\]")
        self.assertNotRegex("^[A-Za-z0-9._-]+$", r"[/\\]")
        self.assertIn('file.includes("..")', src("site", "lib", "resourcesdata.ts"))

    def test_the_three_fixed_files_take_no_name_from_a_request(self):
        for name in ("lib/howsoondata.ts", "lib/policyweekdata.ts", "lib/rulesdata.ts"):
            t = open(os.path.join(SITE, *name.split("/")), encoding="utf-8").read()
            for line in code_lines(t):
                if re.search(r"fs\.(?:readFileSync|statSync|existsSync)\(", line):
                    self.assertRegex(line, r"fs\.(?:readFileSync|statSync|existsSync)\(\s*at\b", f"{name}: {line.strip()[:80]}")
            self.assertNotRegex(t, r"searchParams|params\b.*\bat\b", name)


class TheRecords(unittest.TestCase):
    def test_the_list(self):
        self.assertIn("**Session 5171 (chain 247), redirects and file reads.**", src("docs", "reviews", "security-faults-2026-11-13.md"))

    def test_no_em_or_en_dash(self):
        t = src("tests", "test_session5171.py")
        self.assertNotIn(chr(0x2014), t)
        self.assertNotIn(chr(0x2013), t)


if __name__ == "__main__":
    unittest.main()
