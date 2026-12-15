"""Chain 900, part E (session 21036): a company's 10-Q and 10-K main documents since a date, fetched once each through
warehouse/connectors/sec_edgar.py's client (the address from the submissions list's primaryDocument, so one request a
filing and one for the list), kept under runs/c900/sec_pipe/raw_periodic/<name>/ (not in git); then the words around a
phrase printed, oldest first, with no request.
    python -I runs/c900/sec_pipe/periodic.py <name> <CIK> <from YYYY-MM-DD> fetch
    python -I runs/c900/sec_pipe/periodic.py <name> <CIK> <from> read "<phrase regex>" [before] [after]
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING
_out = sys.stdout.write
sys.stdout.write = lambda x, _w=_out: _w(x.replace(chr(0x2014), "-"))  # _nodash: the repository holds no em dash; a filing's is printed as a hyphen
name, cik, since, cmd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw_periodic", name)
os.makedirs(RAW, exist_ok=True)
LIST = os.path.join(RAW, "filings.json")


def text_of(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))


if cmd == "fetch":
    spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
    sec = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sec)
    c = sec.Client(print)
    if os.path.exists(LIST):
        fl = json.load(open(LIST))
    else:
        d = c.get(f"https://data.sec.gov/submissions/CIK{cik.zfill(10)}.json").json()
        f = d["filings"]["recent"]
        fl = [dict(form=fm, accession=a, filed=dt_, period=pr, doc=doc)
              for fm, a, dt_, pr, doc in zip(f["form"], f["accessionNumber"], f["filingDate"], f["reportDate"], f["primaryDocument"])
              if fm in ("10-Q", "10-K") and dt_ >= since]
        print(f"{d.get('name')}: {len(fl)} 10-Q and 10-K filings from {since}")
    for x in fl:
        if x.get("file"):
            continue
        x["url"] = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{x['accession'].replace('-', '')}/{x['doc']}"
        r = c.get(x["url"])
        print(f"{x['filed']} {x['form']} ({x['period']}): {x['doc']} HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code == 200:
            x["file"] = x["accession"] + "_" + x["doc"]
            open(os.path.join(RAW, x["file"]), "wb").write(r.content)
    json.dump(fl, open(LIST, "w"), indent=1)
    print(f"requests this run: {c.n}")
else:
    phrase = sys.argv[5]
    before = int(sys.argv[6]) if len(sys.argv) > 6 else 150
    after = int(sys.argv[7]) if len(sys.argv) > 7 else 450
    for x in sorted(json.load(open(LIST)), key=lambda y: y["filed"]):
        if not x.get("file"):
            print(f"== {x['filed']} {x['form']}: not fetched")
            continue
        t = text_of(os.path.join(RAW, x["file"]))
        ms = list(re.finditer(phrase, t, re.I))
        print(f"== {x['filed']} {x['form']} ({x['period']}): {len(ms)} matches")
        last = -10**9
        for m in ms:
            if m.start() < last + after:
                continue
            print("   " + t[max(0, m.start() - before): m.start() + after])
            last = m.start()
