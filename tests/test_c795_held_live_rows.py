"""Chain 795, Samuel's yes of 30 November 2026 to item 2 of docs/reviews/for-samuel-2026-11-30.md, place two: the rows of a held
grid, or of a held publisher, in the live set are stored with a license that row-level security serves to nobody
(warehouse/supabase/load.py, held_mask). On fixtures only: no table is read, nothing is asked of the database."""

import os
import sys
import unittest

import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "supabase"))
sys.path.insert(0, os.path.join(ROOT, "warehouse"))
import held_public as hp  # noqa: E402
import load  # noqa: E402

AT = "2026-12-01T00:00:00Z"


def series(*rows):
    out = []
    for r in rows:
        x = {c: "" for c in load.SERIES_COLS}
        x.update(variable="lmp_rtm", ts_utc="2026-11-01T00:00:00Z", value="1", unit="USD/MWh", freq="PT1H", retrieved_at="2026-11-02T00:00:00Z")
        x.update(r)
        out.append(x)
    return pd.DataFrame(out, columns=load.SERIES_COLS)


def things(ids):
    out = []
    for i in ids:
        x = {c: "" for c in load.ENTITY_COLS}
        x.update(entity_id=i, entity_type="t", name="made up")
        out.append(x)
    return pd.DataFrame(out, columns=load.ENTITY_COLS)


def events(rows):
    out = []
    for r in rows:
        x = {c: "" for c in load.EVENT_COLS}
        x.update(event_date="2026-11-01", event_type="t", **r)
        out.append(x)
    return pd.DataFrame(out, columns=load.EVENT_COLS)


def licenses(name, df, shape):
    return [r["license"] for r in load.records(name, df, shape, "public", AT)]


class TheRule(unittest.TestCase):
    def test_a_table_not_held_is_as_before(self):
        df = series(dict(entity="nyiso:N.Y.C."), dict(entity="ercot:HB_NORTH"))
        self.assertIsNone(load.held_rule("t_table"))
        self.assertEqual(licenses("t_table", df, "series"), ["public", "public"])
        self.assertEqual(load.digest_of("t_table", df, "public"), load.rows_sha256(df, "public"))

    def test_a_table_that_mixes_grids_keeps_its_public_rows(self):
        df = series(dict(entity="miso:INDIANA.HUB", market="miso_rtm", source="miso:rt_lmp_final"), dict(entity="ercot:HB_NORTH", market="ercot_rtm"),
                    dict(entity="spp:SPPNORTH_HUB", market="spp_rtm"), dict(entity="caiso:TH_SP15_GEN-APND", market="caiso_rtm"))
        self.assertEqual(licenses("iso_rtm_hub_prices", df, "series"), ["internal", "public", "public", "public"])

    def test_a_held_grids_own_table_is_held_whole(self):
        self.assertEqual(licenses("isone_dam_zone_prices", series(dict(entity="isone:.Z.MAINE")), "series"), ["internal"])
        self.assertEqual(licenses("nyiso_interconnection_queue", things(["nyiso_queue:1630"]), "entities"), ["internal"])

    def test_eias_public_figures_of_a_held_grid_stay_public(self):
        df = series(dict(entity="eia930:NYIS", variable="demand_mean"), dict(entity="nyiso:N.Y.C.", variable="rt_mean"))
        self.assertEqual(licenses("event_window_daily", df, "series"), ["public", "internal"])
        df = series(dict(entity="iso:nyiso", variable="carbon_free_share_pct"), dict(entity="iso:nyiso", variable="flat_cost_usd_per_mwh"), dict(entity="iso:nyiso", variable="shift10_cost_change_pct"),
                    dict(entity="iso:ercot", variable="flat_cost_usd_per_mwh"))
        self.assertEqual(licenses("clean_energy_summary", df, "series"), ["public", "internal", "internal", "public"])
        df = series(dict(entity="nyiso:N.Y.C.", variable="grid_carbon_intensity"), dict(entity="nyiso:N.Y.C.", variable="rtm_mean"))
        self.assertEqual(licenses("hub_price_comparison", df, "series"), ["public", "internal"])
        # a plant of EIA's list inside a held grid is EIA's row; a position of the grid's own queue is the grid's
        self.assertEqual(licenses("energy_projects", things(["eia860m:1234", "miso_queue:J1", "isone_queue:22"]), "entities"), ["public", "internal", "internal"])

    def test_pjm_decides_none_of_these_tables_and_its_rows_stay(self):
        df = series(dict(entity="iso:pjm", variable="carbon_free_share_pct"), dict(entity="iso:pjm", variable="x"), dict(entity="iso:miso", variable="x"))
        self.assertEqual(licenses("ai_power_regions", df, "series"), ["public", "public", "internal"])
        self.assertEqual(licenses("iso_queue_statistics", series(dict(entity="pjm:2020"), dict(entity="nyiso:2020")), "series"), ["public", "internal"])
        self.assertEqual(licenses("grid_stress_days", series(dict(entity="iso:pjm")), "series"), ["public"])

    def test_the_rule_by_grid_is_the_sites(self):
        import json
        import shutil
        import subprocess
        if not shutil.which("node"):
            self.skipTest("node is not on this machine")
        ids = ["nyiso:N.Y.C.", "iso:nyiso", "iso:pjm", "pjm:x", "eia930:NYIS", "eia930:MISO", "noaa:KNYC", "miso_queue:J1", "isone_load_queue:3", "eia860m:12", "us:total", "isone:.H.INTERNAL_HUB", "spp:SPPNORTH_HUB", ""]
        tables = ["iso_rtm_hub_prices", "event_window_daily", "energy_projects", "ai_power_regions", "iso_queue_statistics", "isone_dam_zone_prices", "price_board_latest"]
        js = ("import { licenseHeldRow } from './lib/license.ts'; const a = " + json.dumps([tables, ids]) +
              "; console.log(JSON.stringify(Object.fromEntries(a[0].map((t) => [t, a[1].map((i) => licenseHeldRow(t, i))]))));")
        r = subprocess.run(["node", "--import", "./scripts/alias-register.mjs", "--input-type=module", "-e", js], cwd=os.path.join(ROOT, "site"), capture_output=True, text=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        site = json.loads(r.stdout.strip().splitlines()[-1])
        for t in tables:
            self.assertEqual([held for held in load.held_mask(t, [dict(entity=i) for i in ids])], site[t], t)

    def test_a_table_decided_by_the_press_is_held_whole(self):
        self.assertEqual(licenses("energy_deals", events([dict(event_id="deal:abc")]), "events"), ["internal"])
        self.assertEqual(licenses("news_index", events([dict(event_id="news:abc")]), "events"), ["internal"])

    def test_the_two_publishers_held_by_their_ids(self):
        df = events([dict(event_id="puct:58481:1"), dict(event_id="fr:2026-1", source="federalregister:documents")])
        self.assertEqual(licenses("policy_actions", df, "events"), ["internal", "public"])
        df = events([dict(event_id="policyread:puct:58481:1"), dict(event_id="policyread:doe:24e5")])
        self.assertEqual(licenses("policy_reads", df, "events"), ["internal", "public"])
        df = events([dict(event_id="erw_tax:la:oil", status="held"), dict(event_id="erw_tax:tx:oil", status="held")])
        self.assertEqual(licenses("impact_tax_rules", df, "events"), ["internal", "public"])

    def test_every_held_table_the_loader_loads_has_a_rule(self):
        held = hp.held_tables(ROOT)
        loaded = [t for t, k in held.items() if k == "license needed" and load.live_rule(t)]
        self.assertGreater(len(loaded), 30)
        self.assertTrue(all(load.held_rule(t) for t in loaded))

    def test_the_held_license_is_one_the_anon_rule_does_not_serve(self):
        with open(os.path.join(ROOT, "warehouse", "supabase", "migrations", "002_rls.sql"), encoding="utf-8") as f:
            self.assertIn("for select to anon, authenticated using (license = 'public');", f.read())
        with open(os.path.join(ROOT, "warehouse", "supabase", "migrations", "001_shapes.sql"), encoding="utf-8") as f:
            self.assertEqual(f.read().count(f"check (license in ('public', '{load.HELD_ROW_LICENSE}'))"), 7)   # no migration is needed


class TheHash(unittest.TestCase):
    def test_a_hold_is_a_change(self):
        df = series(dict(entity="nyiso:N.Y.C."))
        self.assertNotEqual(load.digest_of("nyiso_dam_zone_prices", df, "public"), load.rows_sha256(df, "public"))
        pub = series(dict(entity="ercot:HB_NORTH"))
        self.assertEqual(load.digest_of("iso_rtm_hub_prices", pub, "public"), load.rows_sha256(pub, "public"))   # no held row: the old hash stands

    def test_the_first_load_writes_the_held_rows_and_no_other(self):
        df = series(dict(entity="miso:INDIANA.HUB"), dict(entity="ercot:HB_NORTH"))
        as_they_were = [dict(r, license="public") for r in load.records("iso_rtm_hub_prices", df, "series", "public", AT)]

        class Conn:
            def execute(self, sql, params=None):
                return list(as_they_were)
        write, gone = load.value_diff(None, "iso_rtm_hub_prices", df, "series", "public", AT, Conn())
        self.assertEqual(([(r["entity"], r["license"]) for r in write], gone), ([("miso:INDIANA.HUB", "internal")], []))


class Table:
    def __init__(self, log):
        self.log, self.call = log, {}

    def update(self, what):
        self.call["update"] = what
        return self

    def eq(self, c, v):
        self.call[c] = v
        return self

    def in_(self, c, v):
        self.call[c] = v
        return self

    def execute(self):
        self.log.append(self.call)


class ARefusedTable(unittest.TestCase):
    """datacenter_projects, energy_deals and news_index are older here than live and the loader writes none of their rows
    (held_reason): their live rows' license is set in place, and no other column."""

    def setUp(self):
        self.log = []
        log = self.log

        class Client:
            def table(self, _):
                return Table(log)
        self.client = Client()

    def conn(self, rows):
        class Conn:
            def execute(self, sql, params=None):
                return list(rows)
        return Conn()

    def test_events(self):
        rows = [dict(table_name="energy_deals", event_id=f"deal:{i}", license="public" if i else "internal", extra={}) for i in range(3)]
        n = load.relicense(self.client, "events", "energy_deals", "public", self.conn(rows))
        self.assertEqual((n, self.log), (2, [{"update": {"license": "internal"}, "table_name": "energy_deals", "event_id": ["deal:1", "deal:2"]}]))

    def test_series_and_a_row_freed(self):
        rows = [dict(entity="miso:INDIANA.HUB", variable="lmp_rtm", ts_utc=AT, license="public"), dict(entity="ercot:HB_NORTH", variable="lmp_rtm", ts_utc=AT, license="internal")]
        n = load.relicense(self.client, "series", "iso_rtm_hub_prices", "public", self.conn(rows))
        self.assertEqual(n, 2)
        self.assertEqual({(c["entity"], c["update"]["license"]) for c in self.log}, {("miso:INDIANA.HUB", "internal"), ("ercot:HB_NORTH", "public")})

    def test_a_table_not_held_is_not_touched(self):
        self.assertEqual((load.relicense(self.client, "series", "t_table", "public", self.conn([])), self.log), (0, []))


class TheGridsLists(unittest.TestCase):
    def test_a_held_table_keeps_its_place_when_the_public_key_reads_no_row(self):
        sys.path.insert(0, os.path.join(ROOT, "warehouse", "chat"))
        import grid_tables as gt
        kept = gt.held_before()
        self.assertEqual(kept["nyiso"]["nyiso_dam_zone_prices"], "name")
        self.assertIn("iso_trader_daily", kept["isone"])
        self.assertNotIn("eia930_all_demand", kept["nyiso"])      # not held: the probe alone says

        class Nothing:
            def prefixed(self, *a):
                return False

            def one(self, *a, **k):
                return False
        cat = [dict(table_name=t, in_live_set="yes", license="public", columns='["entity","variable","ts_utc","value"]') for t in ("iso_trader_daily", "eia930_all_demand")]
        out, _ = gt.build(Nothing(), [dict(slug="nyiso", ba="NYIS", iso="NYISO", tables=[])], cat, log=lambda *a: None, kept=kept)
        self.assertEqual(out["grids"]["nyiso"]["tables"], ["iso_trader_daily"])


class TheCheck(unittest.TestCase):
    def test_the_live_set_holds_no_table_of_a_held_license_to_a_reader(self):
        self.assertEqual({t for t, k in hp.live_set_finds(ROOT).items() if k == "license needed"}, set())

    def test_the_known_list_says_the_same(self):
        self.assertEqual([x for x in hp.read_csv_rows(os.path.join(ROOT, "warehouse", "metadata", "held_public_known.csv"))
                          if x["where"] == "the live set" and x["held"] == "license needed"], [])


if __name__ == "__main__":
    unittest.main()
