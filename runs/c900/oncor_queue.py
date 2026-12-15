"""Chain 900, part E (session 21015): Oncor's large commercial and industrial (LC&I) interconnection queue as its own
quarterly and annual SEC filings state it, one dated copy a filing. INTERNAL: Texas's large-load figures stay in the
warehouse and the internal view; the rows go to warehouse/output/analysis_internal/oncor_lci_queue.csv (outside
coverage, the live set and every release, read by no page).

The SEC is asked through warehouse/connectors/sec_edgar.py's own client (its contact string from .env, never written
here; a quarter of a second between requests; a 429 or 503 waited out). Step by step, each its own call:

    python runs/c900/oncor_queue.py robots      read www.sec.gov's robots file and print the rules for /Archives/edgar
    python runs/c900/oncor_queue.py list        Oncor's filings (data.sec.gov submissions), 10-Q and 10-K from 2022
    python runs/c900/oncor_queue.py fetch       each filing's primary document once, saved under runs/c900/raw_oncor/
    python runs/c900/oncor_queue.py read        no request: every sentence of each saved filing that names the LC&I
                                                queue, printed with its filing; then the rows, under the data lock

A figure is taken only from a sentence in Oncor's words; the sentence is kept in the row (x_sentence). Nothing filled.
"""
import csv
import datetime as dt
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
sec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sec)

CIK = "0001193311"  # Oncor Electric Delivery Company LLC (the CIK of the source row held in utility_large_load_queue_totals)
HERE = os.path.join(ROOT, "runs", "c900")
RAW = os.path.join(HERE, "raw_oncor")
OUT = os.path.join(ROOT, "warehouse", "output", "analysis_internal", "oncor_lci_queue.csv")
log = print


def robots():
    c = sec.Client(log)
    r = c.get("https://www.sec.gov/robots.txt")
    print(f"robots: HTTP {r.status_code}, {len(r.content)} bytes")
    os.makedirs(RAW, exist_ok=True)
    open(os.path.join(RAW, "sec_robots.txt"), "wb").write(r.content)
    for ln in r.text.splitlines():
        if re.match(r"\s*(user-agent|disallow|allow|crawl-delay)", ln, re.I):
            print("  " + ln.strip())


def listing():
    c = sec.Client(log)
    r = c.get(f"https://data.sec.gov/submissions/CIK{CIK}.json")
    print(f"submissions: HTTP {r.status_code}")
    d = r.json()
    f = d["filings"]["recent"]
    out = []
    for form, acc, date, rep, doc, items in zip(f["form"], f["accessionNumber"], f["filingDate"], f["reportDate"], f["primaryDocument"], f["items"]):
        # the earnings releases: 8-K with Item 2.02 (results of operations), whose Exhibit 99.1 states the queue
        if form == "8-K" and "2.02" in (items or "") and date >= "2022-01-01":
            out.append(dict(form=form, accession=acc, filed=date, period=rep, doc="", url="",
                            index=f"https://www.sec.gov/Archives/edgar/data/{int(CIK)}/{acc.replace('-', '')}/index.json"))
        if form in ("10-Q", "10-K") and date >= "2022-01-01":
            out.append(dict(form=form, accession=acc, filed=date, period=rep, doc=doc,
                            url=f"https://www.sec.gov/Archives/edgar/data/{int(CIK)}/{acc.replace('-', '')}/{doc}"))
    os.makedirs(RAW, exist_ok=True)
    json.dump(out, open(os.path.join(RAW, "filings.json"), "w"), indent=1)
    print(f"{d.get('name')}: {len(out)} filings of 10-Q and 10-K from 2022")
    for x in out:
        print(f"  {x['filed']} {x['form']} period {x['period']} {x['doc']}")


def fetch():
    c = sec.Client(log)
    fl = json.load(open(os.path.join(RAW, "filings.json")))
    for x in fl:
        path = os.path.join(RAW, x["accession"] + ".htm")
        if os.path.exists(path):
            continue
        if x["form"] == "8-K" and not x["url"]:
            ix = c.get(x["index"])
            names = [i["name"] for i in ix.json().get("directory", {}).get("item", [])] if ix.status_code == 200 else []
            ex = [n for n in names if re.search(r"ex-?99(\.|_)?0?1?\b|dex991|ex991", n, re.I) and n.lower().endswith((".htm", ".html"))]
            print(f"{x['filed']} 8-K index: HTTP {ix.status_code}; exhibit {ex[:1]}")
            if not ex:
                continue
            x["doc"] = ex[0]
            x["url"] = x["index"].rsplit("/", 1)[0] + "/" + ex[0]
        r = c.get(x["url"])
        print(f"{x['filed']} {x['form']}: HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code == 200:
            open(path, "wb").write(r.content)
    json.dump(fl, open(os.path.join(RAW, "filings.json"), "w"), indent=1)
    print(f"requests this run: {c.n}")


def text_of(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s)


def sentences(t):
    """The sentences that name the LC&I queue, each with the one after it when that one begins "Those requests",
    "These requests" or "Of those" (the queue's split by kind is stated there since 2025)."""
    parts = [x.strip() for x in re.split(r"(?<=[.;])\s+(?=[A-Z(])", t)]
    out = []
    for i, x in enumerate(parts):
        if re.search(r"LC&I|large commercial and industrial", x, re.I) and re.search(r"queue", x, re.I):
            out.append(x)
            if i + 1 < len(parts) and re.match(r"(Those|These) requests|Of those", parts[i + 1]):
                out.append(parts[i + 1])
    return out


MONTHS = {m: k for k, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], 1)}
QEND = {"first": "03-31", "second": "06-30", "third": "09-30", "fourth": "12-31"}


def as_of(sent):
    """The day a sentence states its figure for, in its own words, or None."""
    m = re.search(r"\b(?:[Aa]t|[Aa]s of)\s+(" + "|".join(MONTHS) + r")\s+(\d{1,2}),\s*(\d{4})", sent)
    if m:
        return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"
    m = re.search(r"at the end of the (first|second|third|fourth) quarter of (\d{4})", sent)
    if m:
        return f"{m.group(2)}-{QEND[m.group(1)]}"
    m = re.search(r"at the end of (\d{4})\b", sent)
    if m:
        return f"{m.group(1)}-12-31"
    return None


# each figure: (variable, unit, pattern); the first group is the number, a group named 'over' marks "over"/"more than"
FIGS = [
    ("lci_requests_in_queue", "count", re.compile(r"(?:LC&I interconnection queue (?:had|included)|Of the)\s+(?P<over>over\s+|more than\s+)?(\d[\d,]*)\s+(?:active LC&I transmission POI\s+)?requests", re.I)),
    ("generation_and_lci_requests_in_queue", "count", re.compile(r"had (?:a total of\s+)?(?P<over>)(\d[\d,]*)\s+active generation and (?:large commercial and industrial|LC&I)", re.I)),
    ("data_center_gw_in_queue", "GW", re.compile(r"(?P<over>approximately\s+|over\s+)?(\d[\d,]*)\s+(?:gigawatts|GW)\s+from data centers", re.I)),
    ("other_industrial_gw_in_queue", "GW", re.compile(r"(?P<over>approximately\s+|over\s+)?(\d[\d,]*)\s+(?:gigawatts|GW)\s+of load from (?:diverse|various other) industrial", re.I)),
    ("lci_queue_gw", "GW", re.compile(r"queue of customer requests[^.]*?exceeded\s+(?P<over>)(\d[\d,]*)\s+gigawatts", re.I)),
]


def read():
    fl = json.load(open(os.path.join(RAW, "filings.json")))
    rows, retrieved = [], dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for x in sorted(fl, key=lambda y: y["period"]):
        path = os.path.join(RAW, x["accession"] + ".htm")
        if not os.path.exists(path):
            print(f"{x['filed']} {x['form']}: not saved")
            if not x.get("url"):
                pass
            continue
        ss = sentences(text_of(path))
        last_day = None
        print(f"== {x['period']} ({x['form']}, filed {x['filed']}): {len(ss)} sentence(s)")
        for s in ss:
            print("   " + s[:700])
            day, borrowed = as_of(s), ""
            if day is None and last_day:
                day, borrowed = last_day, "dated by the sentence before it in the same release"
            if as_of(s):
                last_day = as_of(s)
            for var, unit, pat in FIGS:
                for mm in pat.finditer(s):
                    if day is None:
                        print(f"     (no date in the sentence: {var} not written)")
                        continue
                    q = (mm.group("over") or "").strip().lower()
                    rows.append(dict(entity="oncor:lci_queue", variable=var, ts_utc=f"{day}T00:00:00Z", value=mm.group(2).replace(",", ""),
                                     unit=unit, x_qualifier=q, x_date_note=borrowed, freq="P3M", geo="US-TX", source="sec:edgar", source_url=x["url"],
                                     retrieved_at=retrieved, vintage=f"{x['filed']}T00:00:00Z", x_form=x["form"] + (" Exhibit 99.1" if x["form"] == "8-K" else ""),
                                     x_match=mm.group(0)[:160], x_sentence=s[:900]))
    seen, keep = set(), []
    for r in rows:  # one row a figure and day: the first filing that states it
        k = (r["variable"], r["ts_utc"])
        if k not in seen:
            seen.add(k)
            keep.append(r)
    rows = sorted(keep, key=lambda r: (r["variable"], r["ts_utc"]))
    for r in rows:
        print(f"  {r['ts_utc'][:10]} {r['variable']} {r['x_qualifier'] + ' ' if r['x_qualifier'] else ''}{r['value']} {r['unit']} ({r['x_form']}, filed {r['vintage'][:10]})")
    if "--write" in sys.argv:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        head = ["# Energy Research Warehouse (ERW): Oncor's LC&I interconnection queue as its 10-Q and 10-K filings state it (INTERNAL: outside coverage, the live set and every release; read by no page)",
                "# Shape: series-like, one row a figure matched in a sentence of a filing, dated the filing's period end; x_match is the words matched, x_sentence the sentence. A figure is Oncor's words; which figures are the queue's is read by a person from x_sentence.",
                f"# Retrieved: {retrieved} (UTC) by runs/c900/oncor_queue.py (chain 900, session 21015) from filings saved under runs/c900/raw_oncor/, through warehouse/connectors/sec_edgar.py's client",
                "# Source: sec:edgar Oncor Electric Delivery Company LLC, Forms 10-Q and 10-K, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001193311",
                "# License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher). Held internal by chain 900's line: Texas's large-load figures stay in the warehouse and the internal view."]
        with open(OUT, "w", newline="", encoding="utf-8") as f:
            f.write("\n".join(head) + "\n")
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["entity"], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{OUT}: {len(rows)} rows")


if __name__ == "__main__":
    {"robots": robots, "list": listing, "fetch": fetch, "read": read}[sys.argv[1]]()
