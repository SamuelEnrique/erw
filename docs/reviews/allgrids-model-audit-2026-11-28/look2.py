"""Session 11415: the Northwest's members, and the words of three opened places as drawn."""
import json
import os
import re
import sys

WT, DRAWN = sys.argv[1], sys.argv[2]
D = os.path.join(WT, "site", "data", "siting", "regions")
idx = json.load(open(os.path.join(D, "index.json"), encoding="utf-8"))
F = {p["id"]: json.load(open(os.path.join(D, p["file"]), encoding="utf-8")) for p in idx["places"]}
P = {p["id"]: p for p in idx["places"]}
for rid in ("region-nw", "region-sw", "region-cal", "region-se", "region-car", "region-fla", "region-midw", "region-cent"):
    print(rid, "members", P[rid]["members"])
for pid in ("ba-bpat", "ba-pace", "ba-psco", "ba-nevp", "ba-azps", "ba-srp", "ba-ldwp"):
    pk = F[pid]["sections"]["tightness"]["peak_mw"]
    nulls = [m for m, v in zip(pk["trend"]["months"], pk["trend"]["v"]) if v is None]
    print(pid, P[pid]["region"], "peak", pk["v"], "months null", nulls, "years", pk["years"]["v"])
dr = json.load(open(DRAWN, encoding="utf-8"))
for q in ("view=allgrids&sropen=op-ercot", "view=allgrids&sropen=op-isone"):
    w = dr[q]["allWords"]
    i = w.find("What is waiting to connect")
    print("\n", q, "queue words:", w[i:i + 400])
    j = w.find("What is spare")
    print("   spare words:", w[j:j + 300])
    for t in dr[q]["allTips"]:
        if "negative" in t.lower() or "Hours of negative" in t or ("curtail" in t.lower() and "license" in t.lower()):
            print("   tip:", t[:300])
    for t in dr[q]["allTips"]:
        if t.startswith("Active requests") or "Queued Up" in t:
            print("   queue tip:", t[:300])
            break
    k = w.find("How tight")
    print("   tight words:", w[k:k + 500])
for t in dr["view=allgrids&sropen=op-ercot"]["allTips"]:
    if "by month" in t:
        print("trend hover:", t[:420])
