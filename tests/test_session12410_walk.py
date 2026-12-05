"""Session 12410 (chain 805), window 1's reviewer walk of 4 December 2026: three pages of window 2's still named the
battery tool to a reviewer.

Energy Research Warehouse (ERW). Samuel's ruling of 4 December 2026: no battery tool, page or finding is linked or named
to a reviewer. Battery data from a publisher (EIA storage capacity, CAISO's battery series, fuel rows) may stay; the
battery tool's own tables and descriptions may not. Held here:
- /data lists neither the battery tool's own tables (battery_stack_*) nor their source (erw:battery_stack), and the one
  count /start, /about and /data share (site/lib/about.ts open) leaves them out by the same rule;
- the Datacenters page's open method note (docs/methods/cost_of_power.md) no longer documents the seller's asset table
  merchant_revenue_monthly, whose variables name the battery assets; the seller's note, shut to reviewers, does;
- the open network note (docs/methods/grid_network.md) names no Batteries switch and no battery ring.

No request, no model call, nothing written. The checks that run the site's own code (through node and
scripts/alias-register.mjs) skip when node or the site's node_modules is not here.
"""
import json
import os
import re
import shutil
import subprocess
import unittest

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


def tables_line(note):
    line = next((ln for ln in src("docs", "methods", note).splitlines() if ln.startswith("Tables: ")), "")
    return set(re.findall(r"`([a-z0-9_]+)`", line))


class TheDataPageListsNoBatteryToolTable(unittest.TestCase):
    def test_the_rule_is_in_one_exported_place_and_open_reads_it(self):
        about = src("site", "lib", "about.ts")
        # chain 800: the rule moved to its own module, lib/toolheld.ts, which about.ts re-exports (test 408)
        # session 13516 (laptop audit LB34): the seller tool's own table and source too
        self.assertIn("export const TOOL_HELD_TABLE = /^battery_stack|^merchant_revenue(_monthly)?$/;", src("site", "lib", "toolheld.ts"))
        self.assertIn('export { TOOL_HELD_TABLE, tableListed, toolHeldSource };', about)   # session 13520 (LB51): tableListed too
        self.assertIn("window 1's reviewer walk", about)
        # session 13520 (laptop audit LB51): open() reads the table form of the one rule (lib/toolheld.ts tableListed)
        self.assertIn("if (!tableListed(r)) return false;", about)
        self.assertIn("if (TOOL_HELD_TABLE.test(r.table_name)) return false;", src("site", "lib", "toolheld.ts"))

    def test_the_data_page_and_its_sources_read_the_same_rule(self):
        page = src("site", "app", "data", "page.tsx")
        self.assertIn("read.data.filter((r) => tableListed(r))", page)   # session 13520 (LB51)
        # the count of the Tables section and its rows are the same filtered list
        self.assertIn("with public rows, {count(cat.data.length - open(cat.data).length)} held whole for a license", page)  # 13508 (FD12)
        ds = src("site", "lib", "datasources.ts")
        # session 13516 (LB35): through the one rule /terms reads (lib/toolheld.ts registryListed), which calls toolHeldSource
        self.assertIn("if (!registryListed(s)) continue;", ds)
        self.assertIn("return !toolHeldSource(s.source) && !heldRegistryRow(s);", src("site", "lib", "toolheld.ts"))

    def test_open_leaves_out_the_battery_tools_tables_and_keeps_battery_data(self):
        got = node_json(
            'const { open, toolHeldSource } = await import("@/lib/about");'
            'const row = (t, s) => ({ table_name: t, iso: "CAISO;ERCOT", license: "public", source_report: s ?? null });'
            'const names = [["battery_stack_monthly"], ["battery_stack_stress_daily"], ["caiso_battery_storage", "caiso:todays_outlook_storage"], ["storage_capacity", "erw:storage_capacity"], ["iso_rtm_hub_prices"]];'
            'const { tableListed } = await import("@/lib/toolheld");'
            "console.log(JSON.stringify({ kept: open(names.map(([t, s]) => row(t, s))).map((r) => r.table_name),"
            ' gas: tableListed({ table_name: "eia_gas_storage_weekly", source_report: "eia:natural-gas/stor/wkly" }),'
            ' outlets: tableListed({ table_name: "datacenter_projects", source_report: "Bloomberg;Energy-Storage.news" }),'
            ' src: ["erw:battery_stack", "caiso:todays_outlook_storage", "erw:storage_daily_cycle_caiso", undefined].map(toolHeldSource) }));')
        self.assertNotIn("battery_stack_monthly", got["kept"])
        self.assertNotIn("battery_stack_stress_daily", got["kept"])
        # session 13520 (laptop audit LB51): the battery and storage tables go with the Sources list's rows (the ruling of
        # 4 December, window2.md question 7); a natural gas storage table and a table whose outlets include
        # Energy-Storage.news stay
        for t in ("caiso_battery_storage", "storage_capacity"):
            self.assertNotIn(t, got["kept"], t)
        self.assertIn("iso_rtm_hub_prices", got["kept"])
        self.assertTrue(got["gas"])
        self.assertTrue(got["outlets"])
        self.assertEqual(got["src"], [True, False, False, False])

    def test_the_sources_list_names_no_battery_revenue_stack(self):
        got = node_json(
            'const ds = await import("@/lib/datasources"); const { DOCS } = await import("@/lib/markdown");'
            "console.log(JSON.stringify(ds.publishers(DOCS.sources, [], DOCS.license_verdicts ?? []).flatMap((p) => p.reports)));")
        self.assertFalse([r for r in got if r.startswith("The battery revenue stack")])
        # session 13516 (laptop audit LB35): /data lists the registry by the one rule /terms reads (lib/toolheld.ts
        # registryListed), which leaves out every battery, storage and shoulder row (the ruling of 4 December); CAISO's
        # battery outlook was kept here until then (first-visit /data FD38 asked it of Samuel)
        self.assertFalse([r for r in got if r.startswith("Today's Outlook: batteries trend")])


class TheDatacenterNoteDocumentsNoSellerTable(unittest.TestCase):
    def test_merchant_revenue_monthly_moved_to_the_sellers_note(self):
        self.assertNotIn("merchant_revenue_monthly", tables_line("cost_of_power.md"))
        self.assertTrue({"cost_of_power_monthly", "cost_of_power_hourly_profile", "cost_of_power_carbon"} <= tables_line("cost_of_power.md"))
        self.assertIn("merchant_revenue_monthly", tables_line("cost_of_power_seller.md"))

    def test_the_variables_the_note_page_draws_follow_it(self):
        book = json.loads(src("site", "data", "codebook_methods.json"))
        self.assertNotIn("merchant_revenue_monthly", [e["table"] for e in book["cost_of_power"]])
        self.assertIn("merchant_revenue_monthly", [e["table"] for e in book["cost_of_power_seller"]])
        self.assertNotIn("battery_2h", json.dumps(book["cost_of_power"]))
        self.assertIn("method: docs/methods/cost_of_power_seller.md", src("warehouse", "metadata", "variables", "merchant_revenue_monthly.yaml"))

    def test_the_sellers_note_stays_shut_to_a_reviewer(self):
        m = re.search(r"export const NEVER = /(.+)/([a-z]*);", src("site", "lib", "reviewer.ts"))
        never = re.compile(m.group(1).replace("\\/", "/"), re.I)
        self.assertTrue(never.search("/data/methods/cost_of_power_seller"))
        self.assertFalse(never.search("/data/methods/cost_of_power"))


class TheNetworkNoteNamesNoBatteriesSwitch(unittest.TestCase):
    def test_no_batteries_switch_or_battery_ring_is_named(self):
        note = src("docs", "methods", "grid_network.md")
        for words in ("Batteries switch", "Batteries and Prices switches", "Batteries: on", "## Batteries", "**Batteries.**",
                      "the batteries when the switch is on", "battery ring", "ERCOT's batteries)"):
            self.assertNotIn(words, note, words)
        self.assertIn("## A layer of the internal view only (session 68)", note)
        self.assertIn("The Prices switch's ring is drawn in the Network view only", note)
        # session 13510 (chain 805, the laptop audit's LB5): the layer's battery tables are no longer described here either
        self.assertNotIn("`eia930_all_storage`: ERCOT, ISO-NE, MISO and SPP, from November 2024", note)
        self.assertNotIn("caiso_battery_storage", note)

    def test_no_em_dash(self):
        for p in (("docs", "methods", "grid_network.md"), ("docs", "methods", "cost_of_power.md"), ("docs", "methods", "cost_of_power_seller.md"),
                  ("site", "lib", "about.ts"), ("site", "lib", "datasources.ts"), ("site", "app", "data", "page.tsx"), ("tests", "test_session12410_walk.py")):
            self.assertNotIn(chr(0x2014), src(*p), "/".join(p))


class TheLooseEndsAreTied(unittest.TestCase):
    """/terms lists no battery tool source, and the seller's table names its own note, so a codebook rebuild keeps it there."""

    def test_terms_leaves_out_the_battery_tools_own_source(self):
        terms = src("site", "app", "terms", "page.tsx")
        # session 13516 (LB35): the one rule with /data, lib/toolheld.ts registryListed, which calls toolHeldSource
        self.assertIn('import { registryListed } from "@/lib/toolheld";', terms)
        self.assertIn("DOCS.sources.filter(registryListed)", terms)

    def test_the_seller_table_names_the_seller_note(self):
        code = src("warehouse", "derived", "merchant_revenue.py")
        self.assertIn('METHOD_URL = "https://github.com/SamuelEnrique/erw/blob/main/docs/methods/cost_of_power_seller.md"', code)
        self.assertNotIn("docs/methods/cost_of_power.md", code)


if __name__ == "__main__":
    unittest.main()
