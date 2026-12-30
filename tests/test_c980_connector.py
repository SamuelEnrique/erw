"""Chain 980 part G: the ERW connector (connector/erw_mcp.py), with a small made-up live set and no network."""
import json, os, subprocess, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "connector"))
import erw_mcp as M

def row(e, v, ts, x, u="MW", f="PT1H", ret="2026-12-21T15:00:00+00:00"): return {"table_name": "eia930_all_demand", "entity": e, "variable": v, "ts_utc": ts, "value": x, "unit": u, "freq": f, "source": "eia:930", "vintage": None, "retrieved_at": ret, "extra": None}
CAT = [dict(table_name=t, interval=i, license=l, sector="power", iso=None, ts_min="2026-11-16", ts_max="2026-12-20", n_rows=9) for t, i, l in (
    ("eia930_all_demand", "PT1H", "public"), ("ercot_interconnection_queue", "snapshot", "public"), ("nyiso_dam_zone_prices", "PT1H", "public"), ("clean_energy_hourly", "PT1H", "public"), ("a_table_not_public", "PT1H", "internal"))]
SER = [row("eia930:ERCO", "demand_mw", f"2026-12-15T{h:02d}:00:00+00:00", 100 + h) for h in range(24) if h != 5] + [row("eia930:ERCO", "mixed", "2026-12-15T00:00:00+00:00", 1), row("eia930:ERCO", "mixed", "2026-12-15T01:00:00+00:00", 1, "GW")]
ENT = [{"entity_id": f"ercot_queue:{i}", "status": s, "capacity_mw": m, "vintage": "2026-12-21", "retrieved_at": "2026-12-21T15:40:39+00:00", "extra": {"queue_date": d}} for i, (s, m, d) in enumerate((("active", 100, "2026-11-02"), ("active", 50.5, "2026-10-30"), ("completed", None, "2026-11-30")))]

class Live:
    def __init__(self): self.asked = []
    def __call__(self, path, params):
        self.asked.append((path, params)); q = {}
        for k, v in params: q.setdefault(k, []).append(v)
        r = {"catalogue": CAT, "series": SER, "entities": ENT}[path]
        if path == "series":
            for k in ("entity", "variable"): r = [x for x in r if k not in q or x[k] == q[k][0][3:]]
            for v in q.get("ts_utc", []): op, t = v.split(".", 1); r = [x for x in r if (x["ts_utc"][:19] >= t[:19] if op == "gte" else x["ts_utc"][:19] < t[:19])]
        o = int(q.get("offset", ["0"])[0]); return [dict(x) for x in r[o:o + int(q["limit"][0])]]

class Connector(unittest.TestCase):
    def setUp(self): self.live = Live(); self.w = M.Warehouse(self.live)
    def call(self, tool, **a): return M.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": a}}, self.w)
    def got(self, tool, **a): r = self.call(tool, **a)["result"]; self.assertFalse(r["isError"], r); self.assertEqual(json.loads(r["content"][0]["text"]), r["structuredContent"]); return r["structuredContent"]
    def refused(self, tool, **a): r = self.call(tool, **a)["result"]; self.assertTrue(r["isError"]); self.assertEqual(list(r["structuredContent"]), ["refused"]); return r["structuredContent"]["refused"]
    D = dict(table="eia930_all_demand", entity="eia930:ERCO", variable="demand_mw", start="2026-12-15")

    def test_a_figure_carries_its_table_publisher_license_and_vintage(self):
        r = self.got("get_figure", **{**self.D, "aggregate": "max"}); s = r["source"]
        self.assertEqual((r["figure"], r["unit"], r["at_utc"]), (123.0, "MW", ["2026-12-15T23:00"])); self.assertEqual(s["table"], "eia930_all_demand"); self.assertEqual(s["publishers"][0]["publisher"], "EIA")
        self.assertEqual(s["publishers"][0]["license"], "may be public"); self.assertRegex(s["publishers"][0]["terms_read"], r"^2026-\d\d-\d\d$"); self.assertIn("retrieval stands for it", s["vintage"]); self.assertEqual(s["retrieved"]["last"], "2026-12-21T15:00:00+00:00")
    def test_a_missing_hour_is_said(self):
        r = self.got("get_figure", **{**self.D, "aggregate": "sum"}); self.assertEqual((r["rows_used"], r["steps_missing_in_the_window"]), (23, 1)); self.assertIn("not in the live set", r["warning"])
    def test_a_local_day_is_asked_for_in_utc(self):
        self.refused("get_figure", **{**self.D, "start": "2026-12-17", "timezone": "America/Chicago"}); p = dict((k + v[:3], v) for k, v in self.live.asked[-1][1]); self.assertEqual((p["ts_utcgte"], p["ts_utclt."]), ("gte.2026-12-17T06:00:00Z", "lt.2026-12-18T06:00:00Z"))
    def test_one_value_is_one_row(self): self.assertIn("23 rows match, not one", self.refused("get_figure", **self.D))
    def test_two_units_make_no_figure(self): self.assertIn("more than one unit", self.refused("get_figure", **{**self.D, "variable": "mixed", "aggregate": "sum"}))
    def test_nothing_held_is_said(self): self.assertIn("holds no demand_mw", self.refused("get_figure", **{**self.D, "start": "2020-01-01"}))
    def test_a_held_table_is_refused_by_name_and_never_read(self):
        for tool, a in (("get_figure", {**self.D, "table": "nyiso_dam_zone_prices"}), ("describe_table", {"table": "nyiso_dam_zone_prices"}), ("count_rows", {"table": "nyiso_dam_zone_prices"})):
            t = self.refused(tool, **a); self.assertIn("nyiso_dam_zone_prices is held: license needed. NYISO", t)
        self.assertEqual(self.live.asked, [])
    def test_a_table_held_for_some_grids_is_refused_whole_and_for_them(self):
        self.assertIn("license needed", self.refused("describe_table", table="clean_energy_hourly")); self.assertIn("license needed", self.refused("describe_table", table="clean_energy_hourly", entity="nyiso:x")); self.assertIn("MISO is paused", self.refused("describe_table", table="clean_energy_hourly", entity="miso:x")); self.assertEqual(self.live.asked, [])
    def test_a_table_that_is_not_public_is_not_described(self):
        for t in ("a_table_not_public", "no_such_table"): self.assertIn("is not a public table", self.refused("describe_table", table=t))
        self.assertNotIn("a_table_not_public", json.dumps(self.got("find_tables")))
    def test_held_tables_are_listed_as_held(self): self.assertEqual({x["table"]: x["status"][:4] for x in self.got("find_tables")["tables"]}["nyiso_dam_zone_prices"], "held")
    def test_an_entity_with_no_rows_is_said(self): self.assertIn("holds no rows of eia930:XXX", self.refused("describe_table", table="eia930_all_demand", entity="eia930:XXX"))
    def test_a_name_cannot_carry_a_query(self): self.assertIn("Give the table's name", self.refused("describe_table", table="series&select=*"))
    def test_rows_are_counted_and_added(self):
        r = self.got("count_rows", table="ercot_interconnection_queue", where=[{"column": "queue_date", "op": "gte", "value": "2026-11-01"}], sum_of="capacity_mw"); self.assertEqual((r["figure"], r["sum"], r["rows_without_it"], r["source"]["vintage"]), (2, 100.0, 1, "2026-12-21"))
        self.assertEqual(self.got("count_rows", table="ercot_interconnection_queue", where=[{"column": "status", "op": "in", "value": ["active"]}])["figure"], 2); self.assertIn("no column", self.refused("count_rows", table="ercot_interconnection_queue", where=[{"column": "zzz", "value": 1}]))
    def test_the_values_of_a_column_are_listed_as_written(self):
        """chain 997: a reader counted Wind and missed Wind - Wind, because nothing showed the three spellings"""
        was = [dict(x) for x in ENT]; F = ("Wind", "Wind - Wind", "wind - wind")
        try:
            for i, f in enumerate(F): ENT.append({**was[0], "entity_id": f"w{i}", "extra": {"fuel_technology": f}})
            r = self.got("list_values", table="ercot_interconnection_queue", column="fuel_technology", contains="WIND"); self.assertEqual({x["value"]: x["rows"] for x in r["values"]}, dict.fromkeys(F, 1)); self.assertEqual((r["values_found"], r["rows_without_a_value"], r["rows_in_table"]), (3, len(was), len(was) + 3)); self.assertEqual(r["source"]["table"], "ercot_interconnection_queue")
            self.assertEqual(self.got("count_rows", table="ercot_interconnection_queue", where=[{"column": "fuel_technology", "op": "in", "value": [x["value"] for x in r["values"]]}])["figure"], 3)
        finally: ENT[:] = was
        self.assertEqual(self.got("list_values", table="ercot_interconnection_queue", column="status")["rows_without_a_value"], 0); self.assertIn("no column", self.refused("list_values", table="ercot_interconnection_queue", column="nope"))
        self.assertIn("is a series", self.refused("list_values", table="eia930_all_demand", column="entity")); self.assertIn("is held: license needed", self.refused("list_values", table="nyiso_dam_zone_prices", column="entity")); self.assertIn("is not a public table", self.refused("list_values", table="a_table_not_public", column="x"))
    def test_a_wrong_entity_is_answered_with_the_near_ones(self):
        for e in ("ERCO", "US-ERCO"): self.assertIn("Entities with ERCO in their name: eia930:ERCO.", self.refused("describe_table", table="eia930_all_demand", entity=e))
        self.assertNotIn("in their name", self.refused("describe_table", table="eia930_all_demand", entity="eia930:XXX")); self.assertIn("license needed", self.refused("describe_table", table="nyiso_dam_zone_prices", entity="J"))
    def test_too_many_rows_make_no_figure(self):
        was, M.MAX_ROWS = M.MAX_ROWS, 0
        try: self.w._cat = {r["table_name"]: r for r in CAT}; SER_ = [dict(x) for x in SER]; self.live.__class__.__call__, old = (lambda s, p, q: [SER_[0]] * 1000), self.live.__class__.__call__; self.assertIn("no figure is given from a part", self.refused("get_figure", **self.D))
        finally: M.MAX_ROWS = was; Live.__call__ = old
    def test_the_protocol(self):
        h = lambda m, **p: M.handle({"jsonrpc": "2.0", "id": 7, "method": m, "params": p}, self.w)
        self.assertEqual(h("initialize", protocolVersion="2025-06-18")["result"]["protocolVersion"], "2025-06-18"); self.assertEqual(h("initialize", protocolVersion="1999-01-01")["result"]["protocolVersion"], M.VERSIONS[0]); self.assertIsNone(M.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}, self.w))
        t = h("tools/list")["result"]["tools"]; self.assertEqual({x["name"] for x in t}, set(M.TOOLS)); self.assertTrue(all(x["inputSchema"]["additionalProperties"] is False for x in t)); self.assertEqual(h("no/such")["error"]["code"], -32601); self.assertEqual(self.call("no_tool")["error"]["code"], -32602); self.assertEqual(self.call("get_figure", table="x")["error"]["code"], -32602); self.assertEqual(M.handle([], self.w)["error"]["code"], -32600)
    def test_a_client_can_start_it(self):
        p = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "connector", "erw_mcp.py")], input='{"jsonrpc":"2.0","id":1,"method":"ping"}\nnot json\n{"jsonrpc":"2.0","method":"notifications/initialized"}\n', capture_output=True, text=True, timeout=30); a = [json.loads(x) for x in p.stdout.splitlines()]
        self.assertEqual((a[0]["result"], a[1]["error"]["code"], len(a), p.returncode), ({}, -32700, 2, 0))
if __name__ == "__main__": unittest.main()
