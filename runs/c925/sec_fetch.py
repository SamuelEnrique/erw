"""Chain 925, Part B's fetch (session 24103), to run on the data machine: it holds the SEC contact string
(SEC_USER_AGENT in .env, the SEC's form: a name and a contact address), which this chain's laptop does not.

For each filing of runs/c925/filings_worklist.csv (52 parents, 1,071 filings from 1 January 2024; largest retail
sales first): a 10-Q, 10-K, 20-F or 40-F is its primary document; an earnings 8-K (Item 2.02) is every exhibit of its
folder whose name says exhibit 99, release, earnings, presentation or slides (HTML or PDF), found from the folder's
index.json. Every request goes through warehouse/connectors/sec_edgar.py's Client (the contact string, a quarter of a
second apart, a 429 or 503 waited out, a paused host refused); each address is asked once, and a run picks up where
the last stopped. Kept on the machine, not in git: each document's text, gzipped, under runs/c925/raw/<slug>/, and
its sha256 (of the bytes as served) in the manifest.

Written to git (runs/c925/extract/): manifest.csv (every document: address, HTTP status, bytes, sha256, the count of
sentences naming data-center or large load, the count of those with a MW or GW figure) and <slug>.jsonl (each of
those sentences with its filing). No figure is read here: the reader (runs/c925/large_load_rows.py) reads them.

    .venv\\Scripts\\python.exe -I runs/c925/sec_fetch.py                     every parent (about 2,500 requests)
    .venv\\Scripts\\python.exe -I runs/c925/sec_fetch.py --slugs duke,nextera  some
    .venv\\Scripts\\python.exe -I runs/c925/sec_fetch.py --from-raw          rebuild extract/ from the kept text, no request
Chain 940 (session 26023): --from-raw first deletes the extract's .jsonl files (those of --slugs, if given) and writes
again only the filings of the work list it reads. Since chain 940 the extract holds three work lists (this one, Part B's
runs/c940/partb/worklist_b.csv and Part D's runs/c940/partd/worklist_d.csv); the default alone loses 211 sentences. For
a rebuild give all three, joined in runs/c940/worklist_all.csv (C940-274: the rebuild then gives the same sentences):
    .venv\\Scripts\\python.exe -I runs/c925/sec_fetch.py --from-raw --worklist runs/c940/worklist_all.csv
No data lock is needed: nothing is written under warehouse/.
"""
import csv
import gzip
import html
import hashlib
import importlib.util
import io
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import textutil  # noqa: E402

RAW = os.path.join(HERE, "raw")
EXTRACT = os.path.join(HERE, "extract")
EXHIBIT = re.compile(r"ex[-_]?99|dex99|exhibit[-_]?99|99[-_.]?[12]\b|release|earnings|presentation|slides", re.I)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def client():
    spec = importlib.util.spec_from_file_location("sec_c925", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
    sec = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sec)
    return sec.Client(print)


def pdf_text(b):
    import pdfplumber
    with pdfplumber.open(io.BytesIO(b)) as pdf:
        return "\n".join((p.extract_text() or "") for p in pdf.pages)


def worklist(slugs, path=None):
    order = [r["slug"] for r in csv.DictReader(ln for ln in open(os.path.join(ROOT, "docs", "state", "c925", "utility_list.csv"), encoding="utf-8") if not ln.startswith("#"))]
    # chain 940 (session 26011): --worklist PATH reads a second list of the same columns (Part B's filings)
    fl = [r for r in csv.DictReader(ln for ln in open(path or os.path.join(HERE, "filings_worklist.csv"), encoding="utf-8") if not ln.startswith("#"))]
    if slugs:
        fl = [r for r in fl if r["slug"] in slugs]
    return sorted(fl, key=lambda r: (order.index(r["slug"]) if r["slug"] in order else 999, r["filed"], r["accession"]))


def keep(slug, name, raw, text):
    d = os.path.join(RAW, slug)
    os.makedirs(d, exist_ok=True)
    with gzip.open(os.path.join(d, name + ".txt.gz"), "wt", encoding="utf-8") as f:
        f.write(text)
    return hashlib.sha256(raw).hexdigest()


def main():
    args = sys.argv[1:]
    slugs = set(args[args.index("--slugs") + 1].split(",")) if "--slugs" in args else None
    wl_path = args[args.index("--worklist") + 1] if "--worklist" in args else None
    from_raw = "--from-raw" in args
    os.makedirs(EXTRACT, exist_ok=True)
    mpath = os.path.join(EXTRACT, "manifest.csv")
    cols = ["slug", "form", "kind", "accession", "filed", "period", "doc_url", "status", "bytes", "sha256", "fetched_utc", "n_named", "n_with_figure", "exhibits"]
    done = {}
    if os.path.exists(mpath):
        for r in csv.DictReader(open(mpath, encoding="utf-8")):
            done[r["doc_url"]] = r
    if from_raw:  # the sentences are written again from the kept text
        for fn in os.listdir(EXTRACT):
            if fn.endswith(".jsonl") and (not slugs or fn[:-6] in slugs):
                os.remove(os.path.join(EXTRACT, fn))
    c = None if from_raw else client()
    refused = [0]

    def write_manifest():
        with open(mpath, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(sorted(done.values(), key=lambda r: (r["slug"], r["filed"], r["doc_url"])))
    t0 = time.time()
    for x in (worklist(slugs, wl_path) if wl_path else worklist(slugs)):
        base = x["url"].rsplit("/", 1)[0]
        docs = []
        if x["kind"] == "periodic":
            docs = [x["url"]]
        else:
            key = base + "/index.json"
            if key in done and done[key]["status"] == "200":
                docs = json.loads(done[key]["exhibits"] or "[]")
            elif not from_raw:
                ix = c.get(key)
                names = [i["name"] for i in ix.json().get("directory", {}).get("item", [])] if ix.status_code == 200 else []
                refused[0] = 0 if ix.status_code == 200 else refused[0] + 1
                if refused[0] >= 5:
                    write_manifest()
                    raise SystemExit(f"five answers in a row were not 200 (the last {ix.status_code} for {key}); stopped")
                docs = [f"{base}/{n}" for n in names if n.lower().endswith((".htm", ".html", ".pdf")) and (
                    EXHIBIT.search(n) if x["kind"] == "earnings" else  # an Item 7.01 filing names its slides as it likes
                    # chain 940 (session 26011): an Item 8.01 filing ("event"): its own body and its exhibit 99 (a release),
                    # not the underwriting agreements, indentures and opinions of a debt offering
                    ((n == x.get("primary_doc") or EXHIBIT.search(n)) and not re.search(r"-index|R\d+\.htm$|FilingSummary", n, re.I))
                    if x["kind"] == "event" else
                    (n != x.get("primary_doc") and not re.search(r"-index|R\d+\.htm$|FilingSummary", n, re.I)))]
                done[key] = dict(slug=x["slug"], form=x["form"], kind="index", accession=x["accession"], filed=x["filed"], period=x["period"],
                                 doc_url=key, status=str(ix.status_code), bytes=str(len(ix.content)), sha256="", exhibits=json.dumps(docs),
                                 fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), n_named="", n_with_figure="")
                if not docs:
                    print(f"{x['slug']} {x['filed']} 8-K: no exhibit 99 in {names}")
        for u in docs:
            name = re.sub(r"[^A-Za-z0-9.]+", "_", u.split("/data/")[-1])
            gz = os.path.join(RAW, x["slug"], name + ".txt.gz")
            if u in done and os.path.exists(gz) and not from_raw:
                continue
            if from_raw:
                if not os.path.exists(gz):
                    continue
                text, row = gzip.open(gz, "rt", encoding="utf-8").read(), done.get(u, {})
            else:
                r = c.get(u)
                row = dict(status=str(r.status_code), bytes=str(len(r.content)), fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
                if r.status_code != 200:
                    print(f"{x['slug']} {x['filed']} {u}: HTTP {r.status_code}")
                    done[u] = dict(x, doc_url=u, sha256="", n_named="", n_with_figure="", **row)
                    refused[0] += 1
                    if refused[0] >= 5:  # session 24118: five refusals in a row stop the run; nothing more is asked
                        write_manifest()
                        raise SystemExit(f"five answers in a row were not 200 (the last {r.status_code} for {u}); stopped")
                    continue
                refused[0] = 0
                # a PDF's text goes through the same cleaning, escaped first so that no "<" in it is taken for a tag
                try:
                    text = textutil.text_of(html.escape(pdf_text(r.content))) if u.lower().endswith(".pdf") else textutil.text_of(r.content)
                except Exception as e:  # a PDF the parser cannot read is listed, and the run goes on
                    print(f"{x['slug']} {x['filed']} {u}: unreadable ({type(e).__name__})")
                    done[u] = dict(x, doc_url=u, sha256="", n_named="", n_with_figure="", **dict(row, status="unreadable"))
                    continue
                row["sha256"] = keep(x["slug"], name, r.content, text)
            figs, named = textutil.large_load_sentences(text)
            done[u] = dict(slug=x["slug"], form=x["form"], kind=x["kind"], accession=x["accession"], filed=x["filed"], period=x["period"],
                           doc_url=u, status=row.get("status", "200"), bytes=row.get("bytes", ""), sha256=row.get("sha256", ""),
                           fetched_utc=row.get("fetched_utc", ""), n_named=str(named), n_with_figure=str(len(figs)))
            with open(os.path.join(EXTRACT, f"{x['slug']}.jsonl"), "a", encoding="utf-8") as f:
                for s in figs:
                    f.write(json.dumps(dict(slug=x["slug"], form=x["form"], accession=x["accession"], filed=x["filed"],
                                            period=x["period"], doc_url=u, **s), ensure_ascii=False) + "\n")
            print(f"{x['slug']:<14} {x['filed']} {x['form']:<5} {u.rsplit('/', 1)[-1]:<40} named {named:>4}, with a figure {len(figs):>3}")
        write_manifest()  # after each filing, so a stopped run loses nothing
    print(f"documents in the manifest: {len(done)}; requests this run: {c.n if c else 0}; {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
