"""Chain 910 (session 23058): the statuses each queue table holds, with their projects and MW (solar alone, then all), and the report
dates. csv module only. Usage: queue_status.py <tables folder>"""
import csv
import os
import sys

for table, region in (("caiso_interconnection_queue", None), ("ercot_interconnection_queue", None), ("lbnl_interconnection_queue", "SPP"),
                      ("lbnl_interconnection_queue", "CAISO")):
    path = os.path.join(sys.argv[1], table + ".csv")
    if not os.path.exists(path):
        print(table, "not held")
        continue
    by, vint = {}, set()
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            if region and r.get("region") != region:
                continue
            tech = (r.get("fuel_technology") or r.get("type_clean") or "").lower()
            solar = "solar" in tech or "photovoltaic" in tech
            try:
                mw = float(r.get("capacity_mw") or 0)
            except ValueError:
                mw = 0.0
            k = r["status"]
            a = by.setdefault(k, [0, 0.0, 0, 0.0])
            a[0] += 1
            a[1] += mw
            if solar:
                a[2] += 1
                a[3] += mw
            vint.add(r.get("vintage"))
    print(table, region or "", "| reports:", ", ".join(sorted(v for v in vint if v))[:120])
    for k, (n, mw, ns, mws) in sorted(by.items()):
        print(f"   {k}: {n} projects {mw:,.1f} MW | solar-named {ns} projects {mws:,.1f} MW")
