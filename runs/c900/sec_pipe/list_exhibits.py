"""Chain 900, part E (session 21036): the file names in each company's newest earnings 8-K (Item 2.02), to choose which
exhibit holds a large-load or data-center pipeline before sec_slides.py fetches a series. Through
warehouse/connectors/sec_edgar.py's client. Two requests a company (submissions, one index).
    python -I runs/c900/sec_pipe/list_exhibits.py NAME:CIK [NAME:CIK ...]
"""
import importlib.util
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
sec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sec)
c = sec.Client(print)
for arg in sys.argv[1:]:
    name, cik = arg.split(":")
    d = c.get(f"https://data.sec.gov/submissions/CIK{cik.zfill(10)}.json").json()
    f = d["filings"]["recent"]
    e = [(a, dt_) for fm, a, dt_, it in zip(f["form"], f["accessionNumber"], f["filingDate"], f["items"]) if fm == "8-K" and "2.02" in (it or "")]
    print(f"{name} ({d.get('name')}): {len(e)} earnings 8-Ks in the recent list; newest {e[0] if e else None}")
    if not e:
        continue
    a, dt_ = e[0]
    ix = c.get(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a.replace('-', '')}/index.json")
    items = ix.json().get("directory", {}).get("item", []) if ix.status_code == 200 else []
    for i in items:
        print(f"   {i['name']}  {i.get('size', '')}")
print(f"requests: {c.n}")
