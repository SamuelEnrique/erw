"""Chain 997, session 41301: the connector reads the warehouse's public table files beside the live set, and never a held one. No network."""
import json, os, sys, tempfile, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "connector")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erw_mcp as M
from test_c980_connector import Live
COLS = "entity,variable,ts_utc,value,unit,freq,geo,market,node,source,source_url,retrieved_at,vintage"

def line(e, v, t, x, u="pct", f="P1D", n=""): return f"{e},{v},{t},{x},{u},{f},US,,{n},s:r,https://pub/x,2026-12-23T00:00:00Z,"
FILES = {
 "nrc_reactor_status": [line(f"nrc:{e}", "power_pct", f"2026-12-0{d}T00:00:00Z", x, n=n) for d in (1, 2) for e, n, x in (("a_1", '"Alpha, Unit 1"', 100.0), ("b_1", "Beta 1", 40.0 * d), ("c_1", "Gamma 1", ""))],
 "ercot_zone_load_hourly": [line("ercot:COAST", "load", f"2026-07-0{1 + h // 24}T{h % 24:02d}:00:00Z", 1000 + h, "MW", "PT1H") for h in range(48)],
 "eia_gas_storage_weekly": [line("eia:X", "working_gas", "2026-12-04T00:00:00Z", 900, "bcf", "P1W"), line("eia:X", "working_gas", "2026-12-11T00:00:00Z", 880, "bcf", "P1W"), line("eia:X", "other", "2026-12-11T00:00:00Z", 1, "pct", "P1W"), line("miso:Z", "working_gas", "2026-12-11T00:00:00Z", 5, "bcf", "P1W")],
 "eia860_wind_generators": None,
 "nyiso_dam_zone_prices": [line("nyiso:N.Y.C.", "lmp", "2026-12-01T05:00:00Z", 77, "USD/MWh", "PT1H")],
 "pjm_dam_hub_prices": [line("pjm:WH", "lmp", "2026-12-01T05:00:00Z", 77, "USD/MWh", "PT1H")],
}

class Files(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.live = Live()
        for n, rows in FILES.items():
            with open(os.path.join(t.name, n + ".csv"), "w", encoding="utf-8") as f:
                f.write("# Energy Research Warehouse (ERW): a table\n# Series: X = the Lower 48\n# Run log: warehouse/output/logs/x.log\n")
                f.write("\n".join([COLS] + rows) if rows else 'entity_id,name,state,capacity_mw,vintage,retrieved_at\n1,"Wind\nFarm, One",TX,100,2025,2026-10-01T00:00:00Z\n2,Two,TX,50,2025,2026-10-01T00:00:00Z\n3,Three,IA,70,2025,2026-10-01T00:00:00Z'); f.write("\n")
        self.w = M.Warehouse(self.live, files=t.name)
    def call(self, tool, **a): return M.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": a}}, self.w)["result"]
    def got(self, tool, **a): r = self.call(tool, **a); self.assertFalse(r["isError"], r); return r["structuredContent"]
    def refused(self, tool, **a): r = self.call(tool, **a); self.assertTrue(r["isError"], r); return r["structuredContent"]["refused"]

    def test_the_five_tables_are_found_and_public(self):
        have = self.w.public()
        for t in ("ercot_zone_load_hourly", "eia_gas_storage_weekly", "nrc_reactor_status", "eia_product_spot_prices", "eia_power_plant_fuel_costs"): self.assertIn(t, have); self.assertFalse(M.hold.license_needed(t))
        self.assertIn("nrc_reactor_status", [x["table"] for x in self.got("find_tables", words="reactor status")["tables"]])
    def test_a_figure_from_a_file_says_so_and_carries_its_publisher(self):
        r = self.got("get_figure", table="eia_gas_storage_weekly", entity="eia:X", variable="working_gas", start="2026-12-11")
        self.assertEqual((r["figure"], r["unit"], r["read_from"], r["source"]["publishers"][0]["publisher"]), (880, "bcf", "the warehouse's table file", "EIA")); self.assertEqual(r["source"]["retrieved"]["last"], "2026-12-23T00:00:00Z")
    def test_a_local_day_from_a_file(self):
        r = self.got("get_figure", table="ercot_zone_load_hourly", entity="ercot:COAST", variable="load", start="2026-07-01", aggregate="max", timezone="America/Chicago")
        self.assertEqual((r["figure"], r["rows_used"], r["steps_missing_in_the_window"], r["at_utc"]), (1028, 24, 0, ["2026-07-02T04:00"]))
    def test_a_file_describes_its_series_and_its_codes(self):
        r = self.got("describe_table", table="nrc_reactor_status"); self.assertEqual(r["series_found"], 3); self.assertEqual(r["series"][0]["name"], "Alpha, Unit 1")
        self.assertEqual(r["notes_of_the_file"], ["Series: X = the Lower 48"]); self.assertIn("reactor", r["a_row_is"])
        self.assertIn("nrc:b_1", self.refused("describe_table", table="nrc_reactor_status", entity="B"))
    def test_rows_across_entities_on_one_day(self):
        r = self.got("read_table", table="nrc_reactor_status", where=[{"column": "ts_utc", "value": "2026-12-01"}, {"column": "value", "op": "lt", "value": 100}], columns=["node", "value"])
        self.assertEqual((r["rows_that_match"], r["rows"]), (1, [{"node": "Beta 1", "value": "40.0"}])); self.assertEqual(r["source"]["publishers"][0]["publisher"], "NRC")
        g = self.got("read_table", table="nrc_reactor_status", aggregate="mean", of="value", by="node"); self.assertEqual([(x["node"], x["figure"], x["rows"]) for x in g["groups"]], [("Alpha, Unit 1", 100, 2), ("Beta 1", 60, 2)])
    def test_two_units_make_no_figure(self): self.assertIn("more than one variable or unit", self.refused("read_table", table="eia_gas_storage_weekly", aggregate="sum", of="value"))
    def test_a_grid_that_is_paused_is_left_out_of_every_table(self): self.assertEqual({x["entity"] for x in self.got("read_table", table="eia_gas_storage_weekly")["rows"]}, {"eia:X"})
    def test_a_table_of_things(self):
        self.assertEqual(self.got("read_table", table="eia860_wind_generators", where=[{"column": "state", "value": "TX"}], aggregate="sum", of="capacity_mw")["figure"], 150)
        self.assertEqual(self.got("count_rows", table="eia860_wind_generators", where=[{"column": "state", "value": "TX"}])["figure"], 2); self.assertEqual(self.got("list_values", table="eia860_wind_generators", column="state")["values_found"], 2)
    def test_a_held_table_is_refused_though_its_file_is_here(self):
        for t in ("nyiso_dam_zone_prices", "pjm_dam_hub_prices"):
            for tool, a in (("read_table", {}), ("read_table", {"where": [{"column": "entity", "value": "nyiso:N.Y.C."}]}), ("describe_table", {}), ("get_figure", {"entity": "nyiso:N.Y.C.", "variable": "lmp", "start": "2026-12-01"}), ("list_values", {"column": "entity"})):
                r = self.refused(tool, table=t, **a); self.assertNotIn("77", r)
    def test_no_held_or_internal_table_is_listed_or_opened(self):
        names, n = [], 0
        while True:
            r = self.got("read_table", limit=200, offset=n); names += [x["table"] for x in r["tables"]]; n += 200
            if n >= r["found"]: break
        self.assertTrue(names); internal = {r["table"] for r in M._csv("coverage.csv") if r["license"] != "public"}
        self.assertFalse(set(names) & internal); self.assertFalse([t for t in names if M.hold.license_needed(t)])
        for t in sorted(internal)[:40]:
            with open(os.path.join(self.w.files, t + ".csv"), "w") as f: f.write(COLS + "\n" + line("x:y", "v", "2026-12-01T00:00:00Z", 77) + "\n")
            self.assertNotIn("77", self.refused("read_table", table=t))
    def test_the_list_names_publisher_and_license(self):
        for x in self.got("read_table", words="gas storage weekly")["tables"]: self.assertTrue(x["publisher"] and x["license"])
    def test_a_column_that_is_not_there(self): self.assertIn("has no column", self.refused("read_table", table="nrc_reactor_status", where=[{"column": "mw", "value": 1}]))
    def test_a_public_table_with_no_file_here_says_so(self): self.assertIn("not on this computer", self.refused("describe_table", table="eia_power_plant_fuel_costs"))

if __name__ == "__main__": unittest.main()
