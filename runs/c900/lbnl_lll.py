"""Chain 900, part E (session 21022): Berkeley Lab's large-load reviews (eta-publications.lbl.gov), read for any
utility's dated large-load queue figure. Commands:
    robots          the host's robots file, saved and printed; no other request
    fetch URL...    each file once, two seconds apart, saved in runs/c900/raw_lbnl/ with manifest.csv (no redirect
                    beyond 5; a redirect to another host is refused)
    text            the text of each saved PDF (pdfplumber), to raw_lbnl/<name>.txt
"""
import csv
import datetime as dt
import hashlib
import os
import sys
import time
from urllib.parse import urlparse

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw_lbnl")
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-research/0.1; +https://github.com/SamuelEnrique/erw)"}
HOST = "eta-publications.lbl.gov"


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def robots():
    r = requests.get(f"https://{HOST}/robots.txt", headers=UA, timeout=60, allow_redirects=False)
    print(r.status_code, r.headers.get("location", ""))
    open(os.path.join(RAW, "robots.txt"), "wb").write(r.content)
    print(r.text[:4000])


def fetch(urls):
    s = requests.Session()
    s.max_redirects = 5
    with open(os.path.join(RAW, "manifest.csv"), "a", newline="", encoding="utf-8") as m:
        w = csv.writer(m)
        for u in urls:
            assert urlparse(u).netloc == HOST, u
            time.sleep(2)
            r = s.get(u, headers=UA, timeout=300)
            if urlparse(r.url).netloc != HOST:
                print("refused: redirected to", r.url)
                continue
            name = os.path.basename(urlparse(u).path)
            print(u, r.status_code, len(r.content), r.headers.get("last-modified", ""))
            if r.status_code == 200:
                open(os.path.join(RAW, name), "wb").write(r.content)
                w.writerow([now(), u, hashlib.sha256(r.content).hexdigest(), len(r.content),
                            r.headers.get("last-modified", "")])


def text():
    import pdfplumber
    for f in sorted(os.listdir(RAW)):
        if f.endswith(".pdf"):
            with pdfplumber.open(os.path.join(RAW, f)) as rd:
                out = []
                for i, p in enumerate(rd.pages, 1):
                    out.append(f"\n=== page {i} ===\n" + (p.extract_text() or ""))
                n = len(rd.pages)
            open(os.path.join(RAW, f[:-4] + ".txt"), "w", encoding="utf-8").write("".join(out))
            print(f, n, "pages")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "robots":
        robots()
    elif c == "fetch":
        fetch(sys.argv[2:])
    elif c == "text":
        text()
