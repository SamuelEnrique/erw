"""Session 4109 (chain 229, the licensing sweep): no table reaches the public site while its verdict is not public.

Energy Research Warehouse (ERW). A table's verdict is the one word of docs/licenses.md, "Every table", as the package
ships it (package/src/erw/data/tables.csv: public, internal or unsettled). A table reaches a visitor by four routes:

    the live set      every row loaded with the license "public" is readable with the anon key (row-level security,
                      warehouse/supabase/migrations/002_rls.sql), whatever page reads it; the pages mask only a table
                      held "license needed" (site/lib/license.ts, warehouse/metadata/license_status.csv)
    downloads         /api/download refuses a held table and any table whose verdict is not public (site/lib/packages.ts)
    release v1        the tables Redivis's version 1 holds (docs/redivis/release-v1/tables.csv, in_v1 = yes)
    findings cards    the cards' figures are computed into static files (site/data/findings/<card>.json and the charts and
                      CSV files under site/public/findings/), which the site's proxy serves by address whatever the
                      review curtain says (site/proxy.ts's matcher skips any path with a file extension, since session 5101 except .rsc)

A table held "license needed" is shown as those words, so it does not count as reaching the site through the live set.
The findings cards built from a table that is not public when this test was written are named in CARDS_WAITING: each
waits for the owner's ruling (archive/sessions/SESSION_4109_REPORT.md), the list only shrinks, and a card named there is shut to
a visitor, its page, its pictures and its file (session 30080; until then no page drawing the cards could open at all).
"""

import csv
import glob
import json
import os
import re
import sys
import unittest

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import licenses as L  # noqa: E402

# card: the tables of it that are not public, as found on 13 November 2026 (session 4109)
CARDS_WAITING = {
    # chain 805 (L10): gas_sets_price left the list; it no longer reads isone_zone_prices_history
    "siting_flexible": {"texas_transmission_matrix"},     # the PUCT's transmission charge matrices, internal
    "siting_gigawatt": {"texas_transmission_matrix"},
}


def rows(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def verdicts():
    return {r["table"]: r["verdict"] for r in rows("package", "src", "erw", "data", "tables.csv")}


def held():
    return {r["table"] for r in rows("warehouse", "metadata", "license_status.csv") if r["status"] == "license needed" and not r["permission"]}


def flags():
    return {r["table"]: r["license"] for r in rows("warehouse", "metadata", "coverage.csv")}


def shown(table, v, h, fl):
    """May the table's figures reach a visitor? Its verdict is public, or it is held (drawn as "license needed")."""
    return fl.get(table) == "public" and (v.get(table) == "public" or table in h)


class TheLiveSet(unittest.TestCase):
    def test_every_public_row_loaded_is_of_a_table_public_or_held(self):
        with open(os.path.join(ROOT, "warehouse", "supabase", "live_set.yaml"), encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
        pats = list(cfg.get("full") or [])
        for k in ("recent", "select"):
            pats += list((cfg.get(k) or {}).keys())
        v, h, fl = verdicts(), held(), flags()
        loaded = [t for t in fl if any(re.search(p, t) for p in pats)]
        self.assertGreater(len(loaded), 50)
        bad = [t for t in loaded if fl[t] == "public" and not shown(t, v, h, fl)]
        self.assertEqual(bad, [], "flagged public and loaded, so anon-readable, but its verdict is not public and it is not held")

    def test_row_level_security_serves_public_rows_only(self):
        with open(os.path.join(ROOT, "warehouse", "supabase", "migrations", "002_rls.sql"), encoding="utf-8") as f:
            sql = f.read()
        for t in ("series", "entities", "events", "catalogue"):
            self.assertIn(f"create policy public_rows on public.{t} for select to anon, authenticated using (license = 'public');", sql)


class Downloads(unittest.TestCase):
    def test_the_route_refuses_a_held_table_and_any_verdict_not_public_before_it_reads(self):
        with open(os.path.join(ROOT, "site", "app", "api", "download", "route.ts"), encoding="utf-8") as f:
            src = f.read()
        held_at = src.index("if (licenseNeeded(table)) return text(")
        refused_at = src.index("if (refused) return text(refused, 403);")
        read_at = src.index("cat[0].license !== \"public\"")
        self.assertLess(held_at, read_at)
        self.assertLess(refused_at, read_at)


class ReleaseOne(unittest.TestCase):
    def test_every_table_in_version_1_is_public(self):
        v = verdicts()
        for r in rows("docs", "redivis", "release-v1", "tables.csv"):
            if r["in_v1"] == "yes" and r["shape"] != "metadata":
                self.assertEqual(v.get(r["table"]), "public", r["table"])


class FindingsCards(unittest.TestCase):
    def cards(self):
        out = {}
        for p in glob.glob(os.path.join(ROOT, "site", "data", "findings", "*.json")):
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            if isinstance(d, dict) and "tables" in d:
                out[d.get("id") or os.path.basename(p)[:-5]] = list(d["tables"])
        return out

    def test_a_card_is_built_only_from_tables_public_or_held_unless_it_waits_for_a_ruling(self):
        v, h, fl = verdicts(), held(), flags()
        cards = self.cards()
        self.assertGreater(len(cards), 10)
        found = {c: {t for t in ts if not shown(t, v, h, fl)} for c, ts in cards.items()}
        found = {c: ts for c, ts in found.items() if ts}
        for c, ts in found.items():
            self.assertIn(c, CARDS_WAITING, f"card {c} draws {sorted(ts)}, not public; its files are served by address")
            self.assertLessEqual(ts, CARDS_WAITING[c], c)

    def test_the_list_of_cards_waiting_only_shrinks(self):
        v, h, fl = verdicts(), held(), flags()
        cards = self.cards()
        for c, ts in CARDS_WAITING.items():
            if c in cards:
                still = {t for t in cards[c] if not shown(t, v, h, fl)}
                self.assertTrue(still, f"{c} is built only from public tables now: take it off CARDS_WAITING")

    def test_a_card_that_waits_is_shut_page_picture_and_file(self):
        """Session 30080: a visitor and a reviewer are drawn no card that waits, so a page of the library may open without them."""
        with open(os.path.join(ROOT, "site", "lib", "reviewer.ts"), encoding="utf-8") as f:
            never = re.compile(re.search(r"export const NEVER = /(.*)/i;", f.read()).group(1), re.I)
        with open(os.path.join(ROOT, "site", "proxy.ts"), encoding="utf-8") as f:
            held = re.compile(re.search(r"export const HELD_FILES = /(.*)/i;", f.read()).group(1), re.I)
        with open(os.path.join(ROOT, "site", "lib", "researchhide.ts"), encoding="utf-8") as f:
            self.assertIn("return !heldWords(c.id, c.card_id, c.title, c.tables ?? []);", f.read())   # NEVER decides what /research draws
        with open(os.path.join(ROOT, "site", "app", "research", "page.tsx"), encoding="utf-8") as f:
            self.assertIn("loadCards().filter((c) => inside || cardShown(c));", f.read())
        with open(os.path.join(ROOT, "site", "app", "page.tsx"), encoding="utf-8") as f:
            self.assertNotIn("loadCards", f.read())   # the home page draws no card
        with open(os.path.join(ROOT, "site", "lib", "release.ts"), encoding="utf-8") as f:
            rel = f.read()
        for c in CARDS_WAITING:
            self.assertTrue(never.search(c), c)
            self.assertRegex(rel, rf'(?m)^\s*"/research/card/{c}"\s*:\s*"review"')
            files = [os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "site", "public", "findings", c + "*"))]
            self.assertTrue(files, c)
            for name in files:
                self.assertTrue(held.search("/findings/" + name), name)

    def test_no_card_of_the_library_is_opened_by_a_line_of_its_own(self):
        with open(os.path.join(ROOT, "site", "lib", "release.ts"), encoding="utf-8") as f:
            src = f.read()
        self.assertNotRegex(src, r'"/research/[^"]*"\s*:\s*"live"')


GRID_PREFIX = {"ISO-NE": "isone", "MISO": "miso", "NYISO": "nyiso", "PJM": "pjm", "SPP": "spp", "CAISO": "caiso", "ERCOT": "ercot"}


class HeldGridFiles(unittest.TestCase):
    """Files under site/public/ are served by address whatever the review curtain says. A grid whose own terms do not
    allow the ERW (its verdict is not "may be public") has its prices held "license needed"; warehouse/derived/board_page.py
    writes no new file for it, but 138 files written before the hold stay (the page-file keeper never thins a page). They
    are listed in tests/fixtures/chain229_held_grid_public_files.txt and wait for the owner's ruling; the list only
    shrinks, and no new file of a held grid may appear."""

    def held_prefixes(self):
        v = {r["key"]: r["verdict"] for r in rows("warehouse", "metadata", "license_verdicts.csv")}
        return {GRID_PREFIX[g] for g in GRID_PREFIX if v.get(g) != L.PUBLIC}

    def test_no_new_public_file_of_a_held_grid(self):
        import subprocess
        pre = self.held_prefixes()
        self.assertTrue({"nyiso", "isone"} <= pre)
        out = subprocess.run(["git", "ls-files", "site/public"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        if not out:
            self.skipTest("not a git checkout")
        files = {f for f in out if re.search(r"/(" + "|".join(sorted(pre)) + r")[-_][^/]*$", f)}
        with open(os.path.join(ROOT, "tests", "fixtures", "chain229_held_grid_public_files.txt"), encoding="utf-8") as f:
            known = {ln.strip() for ln in f if ln.strip()}
        self.assertEqual(sorted(files - known), [], "a held grid's prices in a file the site serves by address")


class TheListForTheRuling(unittest.TestCase):
    """Session 4174: scripts/held_public_files.py lists the held grids' public files for the owner's ruling and deletes nothing."""

    def test_it_lists_the_fixtures_files_and_has_no_way_to_delete(self):
        import importlib.util, subprocess
        spec = importlib.util.spec_from_file_location("held_public_files", os.path.join(ROOT, "scripts", "held_public_files.py"))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if not subprocess.run(["git", "ls-files", "site/public"], cwd=ROOT, capture_output=True, text=True).stdout:
            self.skipTest("not a git checkout")
        listed, _ = m.files()
        with open(os.path.join(ROOT, "tests", "fixtures", "chain229_held_grid_public_files.txt"), encoding="utf-8") as f:
            known = {ln.strip() for ln in f if ln.strip()}
        self.assertEqual(set(listed) - known, set())
        with open(os.path.join(ROOT, "scripts", "held_public_files.py"), encoding="utf-8") as f:
            src = f.read()
        for call in ("os.remove", "os.unlink", "shutil.rmtree", "unlink(", "git rm"):
            self.assertNotIn(call, src)


if __name__ == "__main__":
    unittest.main()
