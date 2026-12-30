"""One call to the ERW connector over standard input and output, as an AI client makes it. Copied to the work folder; SERVER is the connector's address.
ask.py tools | ask.py NAME 'ARGUMENTS AS JSON'"""
import json, os, subprocess, sys, time
SERVER = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "server.txt"), encoding="utf-8").read().strip()
m = [("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "benchmark", "version": "1"}})]
try: m.append(("tools/list", {}) if sys.argv[1:] == ["tools"] else ("tools/call", {"name": sys.argv[1], "arguments": json.loads(sys.argv[2] if len(sys.argv) > 2 else "{}")}))
except (IndexError, ValueError) as e: sys.exit(f"Usage: ask.py tools, or ask.py NAME 'ARGUMENTS AS JSON' ({e})")
t = time.time(); p = subprocess.run([sys.executable, "-B", SERVER], input="".join(json.dumps({"jsonrpc": "2.0", "id": i, "method": a, "params": b}) + "\n" for i, (a, b) in enumerate(m)), capture_output=True, encoding="utf-8")
r = [json.loads(l) for l in p.stdout.splitlines()]; sys.stdout.reconfigure(encoding="utf-8")
if len(r) < 2: sys.exit("The connector did not answer: " + p.stderr[-300:])
x = r[1]
if "error" in x: print("error:", x["error"]["message"])
elif sys.argv[1] == "tools":
    print(r[0]["result"]["instructions"])
    for y in x["result"]["tools"]: print(json.dumps({"name": y["name"], "description": y["description"], "arguments": y["inputSchema"]["properties"], "required": y["inputSchema"]["required"]}, ensure_ascii=False))
else: print(x["result"]["content"][0]["text"])
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls.jsonl"), "a", encoding="utf-8") as h: h.write(json.dumps({"at": round(t), "s": round(time.time() - t, 1), "args": sys.argv[1:], "error": "error" in x or x["result"].get("isError", False)}) + "\n")
