#!/usr/bin/env python3
"""Ten of the context benchmark's questions answered through the connector, as a client does it: this script starts the server, speaks to
it over standard input and output, does the arithmetic a client would do, and sets each answer beside the benchmark's key. No model.
Usage: python connector/ten_questions.py [--write docs/benchmark/connector_ten.json]"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); K = json.load(open(os.path.join(H, "..", "docs", "benchmark", "keys.json"), encoding="utf-8"))["keys"]
P = subprocess.Popen([sys.executable, os.path.join(H, "erw_mcp.py")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8"); N = [0]
def ask(method, **params):
    N[0] += 1; P.stdin.write(json.dumps({"jsonrpc": "2.0", "id": N[0], "method": method, "params": params}) + "\n"); P.stdin.flush(); return json.loads(P.stdout.readline())["result"]
SRC = []
def call(tool, **a):
    r = ask("tools/call", name=tool, arguments=a)["structuredContent"]
    if "refused" in r: raise SystemExit(f"refused: {r['refused']}")
    s = r["source"]; SRC.append({"table": s["table"], "publisher": "; ".join(p["publisher"] for p in s["publishers"]), "license": s["table_license"], "terms_read": s["publishers"][0]["terms_read"], "vintage": s["vintage"], "retrieved": s["retrieved"]["last"], "missing": r.get("steps_missing_in_the_window")}); return r
def f(t, e, v, a, b=None, agg="value", tz="UTC"): return call("get_figure", table=t, entity=e, variable=v, start=a, end=b or a, aggregate=agg, timezone=tz)["figure"]
C = "America/Chicago"; Q = {
 "r01": lambda: f("eia930_all_demand", "eia930:ERCO", "demand_mw", "2026-12-15", agg="mean", tz=C) / 1e3,
 "r20": lambda: f("caiso_curtailment_daily", "caiso:ISO", "curtailed_solar_mwh", "2026-11-01", "2026-11-30", "sum") / 1e3,
 "r38": lambda: f("ercot_peak_premium_monthly", "ercot:HB_HUBAVG", "peak_minus_midday_median", "2026-11-01"),
 "r45": lambda: call("count_rows", table="ercot_interconnection_queue", where=[{"column": "queue_date", "op": "gte", "value": "2026-11-01"}, {"column": "queue_date", "op": "lte", "value": "2026-11-30"}])["figure"],
 "j02": lambda: f("storage_daily_cycle", "eia930:ERCO", "mwh_discharged", "2026-12-15") / f("eia930_all_demand", "eia930:ERCO", "demand_mw", "2026-12-15", agg="sum", tz=C) * 100,
 "j10": lambda: f("eia_retail_sales_monthly", "eia:retail_sales:VA:COM", "retail_sales", "2026-09-01") * f("eia_retail_electricity_prices", "eia:retail_price:VA:COM", "retail_price", "2026-09-01") / 1e6,
 "j30": lambda: call("count_rows", table="spp_interconnection_queue", where=[{"column": "status", "value": "active"}, {"column": "fuel_technology", "op": "in", "value": ["Wind", "Wind - Wind", "wind - wind"]}], sum_of="capacity_mw")["sum"] / call("count_rows", table="eia860m_operating_generators", where=[{"column": "balancing_authority", "value": "SWPP"}, {"column": "technology_group", "value": "wind"}], sum_of="capacity_mw")["sum"] * 100,
 "v07": lambda: f("eia_retail_sales_monthly", "eia:retail_sales:TX:ALL", "retail_sales", "2025-01-01", "2025-12-31", "sum") / 1e6,
 "v14": lambda: f("eia_retail_electricity_prices", "eia:retail_price:MD:RES", "retail_price", "2026-03-01") / 10,
 "v28": lambda: f("state_generation_mix_monthly", "eia:TX", "net_generation_solar_mwh", "2025-08-01") / 1e6}
i = ask("initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={"name": "ten_questions", "version": "1"}); P.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n'); out, bad = [], 0
for q, fn in Q.items():
    SRC.clear(); v = fn(); k = K[q]; ok = abs(v - k["key"]) <= k["tolerance"]; bad += not ok; out.append({"id": q, "answer": float(f"{v:.6g}"), "key": k["key"], "unit": k["unit"], "within_tolerance": ok, "sources": list(SRC)}); print(q, f"{v:.6g}", "key", k["key"], k["unit"], "ok" if ok else "DIFFERS", "|", "; ".join(f"{s['table']}, {s['publisher']}, retrieved {s['retrieved'][:10]}" for s in SRC))
for t in ("nyiso_dam_zone_prices", "iso_dam_hub_prices"): print(t, "->", ask("tools/call", name="describe_table", arguments={"table": t})["structuredContent"]["refused"])
P.stdin.close(); P.wait(10)
if "--write" in sys.argv: json.dump({"server": i["serverInfo"], "answers": out}, open(sys.argv[sys.argv.index("--write") + 1], "w", encoding="utf-8", newline="\n"), indent=1)
sys.exit(1 if bad else 0)
