"""Chain 925, Part A (session 24101): for each parent CIK of runs/c925/parents.csv, data.sec.gov's submissions list,
asked once, to check the CIK names the company written beside it, and to list the filings Part B reads: every 10-Q,
10-K (and 20-F, 40-F) and every 8-K whose items include 2.02 (a 6-K names no item and is not taken), filed from 1 January 2024.

Requests: data.sec.gov only, a quarter of a second apart at least (the SEC connector's pace), one at a time. This laptop
holds no SEC contact string (the SEC's form: a name and a contact address), and the owner's address is not put in a
request from here, so the agent is a generic client name; www.sec.gov refused that agent (HTTP 403) at about 10:38 UTC
on 15 December 2026 and is not asked by this script. Any answer but 200 stops the run: nothing is asked again.
Each list is kept under runs/c925/cache/submissions/ (not in git); the work list is written to
runs/c925/filings_worklist.csv.
    python -I runs/c925/check_ciks.py            fetch what is not kept, then write the work list
    python -I runs/c925/check_ciks.py --offline  only what is kept
"""
import csv
import json
import os
import re
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache", "submissions")
UA = "ERW-research-client/1.0 (Energy Research Warehouse; generic client name)"
SINCE = "2024-01-01"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
last = [0.0]
log = []


def get(url):
    w = 0.25 - (time.time() - last[0])
    if w > 0:
        time.sleep(w)
    r = requests.get(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip, deflate"}, timeout=60)
    last[0] = time.time()
    log.append((time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), url, r.status_code, len(r.content)))
    if r.status_code != 200:
        raise SystemExit(f"{url}: HTTP {r.status_code}; stopped, nothing asked again")
    return r


def submissions(cik, offline):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, f"CIK{int(cik):010d}.json")
    if not os.path.exists(p):
        if offline:
            return None
        open(p, "wb").write(get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json").content)
    d = json.load(open(p, encoding="utf-8"))
    rows = [d["filings"]["recent"]]
    # a heavy filer's older filings are in further files the list names
    if rows[0]["filingDate"] and min(rows[0]["filingDate"]) > SINCE:
        for f in d["filings"].get("files", []):
            if f.get("filingTo", "") < SINCE:
                continue
            q = os.path.join(CACHE, f["name"])
            if not os.path.exists(q):
                if offline:
                    continue
                open(q, "wb").write(get(f"https://data.sec.gov/submissions/{f['name']}").content)
            rows.append(json.load(open(q, encoding="utf-8")))
    return d, rows


def words(s):
    return set(re.findall(r"[a-z]+", s.lower())) - {"inc", "corp", "co", "the", "company", "corporation", "llc", "group", "de", "new", "plc"}


def main():
    offline = "--offline" in sys.argv
    ps = [r for r in csv.DictReader(ln for ln in open(os.path.join(HERE, "parents.csv"), encoding="utf-8") if not ln.startswith("#"))]
    # session 24110: operating companies that file apart from their parent (runs/c925/registrants.csv), after the parents
    ps += [dict(slug=r["slug"], parent_cik=r["cik"], parent=r["name"], registrant=r["incorporated"])
           for r in csv.DictReader(ln for ln in open(os.path.join(HERE, "registrants.csv"), encoding="utf-8") if not ln.startswith("#"))]
    seen, out, checks, have = set(), [], [], set()
    for p in ps:
        if not p["parent_cik"] or p["parent_cik"] in seen:
            continue
        seen.add(p["parent_cik"])
        res = submissions(p["parent_cik"], offline)
        if res is None:
            checks.append((p["slug"], p["parent_cik"], p["parent"], "(not asked)", "", 0, 0))
            continue
        d, parts = res
        ok = bool(words(d.get("name", "")) & words(p["parent"])) or bool(set(d.get("tickers", [])) & {p["slug"].upper()})
        if p.get("registrant"):  # an operating company: every word of its written name, and its state of incorporation
            ok = words(re.sub(r"\(.*?\)", "", p["parent"])) <= words(d.get("name", "")) and d.get("stateOfIncorporation", "") == p["registrant"]
        n_per = n_ern = 0
        for f in parts:
            for fm, a, fd, rd, doc, it in zip(f["form"], f["accessionNumber"], f["filingDate"], f["reportDate"], f["primaryDocument"], f["items"]):
                if fd < SINCE:
                    continue
                kind = ""
                if fm in ("10-Q", "10-K", "20-F", "40-F"):
                    kind, n_per = "periodic", n_per + 1
                elif fm == "8-K" and "2.02" in (it or ""):  # a 6-K names no item, so a foreign issuer's is not taken
                    kind, n_ern = "earnings", n_ern + 1
                elif fm == "8-K" and "7.01" in (it or ""):  # session 24117: Regulation FD slides (an investor day, EEI)
                    kind, n_ern = "fd", n_ern + 1
                if kind and p.get("registrant") and (not ok or a in have):
                    continue  # a registrant whose name or state differs adds nothing; a combined filing is listed once
                if kind:
                    have.add(a)
                    out.append(dict(slug=p["slug"], cik=str(int(p["parent_cik"])), sec_name=d.get("name", ""), form=fm, kind=kind,
                                    accession=a, filed=fd, period=rd, primary_doc=doc, items=it,
                                    url=f"https://www.sec.gov/Archives/edgar/data/{int(p['parent_cik'])}/{a.replace('-', '')}/{doc}"))
        checks.append((p["slug"], p["parent_cik"], p["parent"], d.get("name", "") + (" /" + d.get("stateOfIncorporation", "") if p.get("registrant") else ""),
                       "name agrees" if ok else "NAME DIFFERS", n_per, n_ern))
    for c in checks:
        print(f"{c[0]:<14} CIK {c[1]:>8}  written: {c[2]:<50} SEC: {c[3]:<45} {c[4]:<13} periodic {c[5]:>3}  8-K (2.02 or 7.01) {c[6]:>3}")
    out.sort(key=lambda r: (r["slug"], r["filed"], r["accession"]))
    with open(os.path.join(HERE, "filings_worklist.csv"), "w", newline="", encoding="utf-8") as f:
        f.write("# Chain 925, Part A: the filings Part B reads, from data.sec.gov's submissions lists (asked "
                + time.strftime("%Y-%m-%d", time.gmtime()) + " by runs/c925/check_ciks.py). url is built from the list's accession and primary document; it was not asked from this laptop.\n")
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} filings in the work list; requests this run: {len(log)}")
    for t, u, s, n in log:
        print(f"  {t} {s} {n:>8} {u}")


if __name__ == "__main__":
    main()
