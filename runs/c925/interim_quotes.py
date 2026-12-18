"""Chain 925 (session 24117): an interim extract while the data machine's fetch (row C925-1) waits. The SEC passages
the large-load research pass quoted (docs/research/large_load/utilities_2026-11-26.csv; each quote matched against
the cached text of its document by docs/research/large_load/verify_quotes.py, session 5300, read 13 and 26 November
2026) are written in the extract's own form, one line a sentence that names data-center or large load beside a MW or
GW figure, to runs/c925/interim/<slug>.jsonl. Each passage's parent comes from the CIK in its address
(runs/c925/parents.csv, runs/c925/registrants.csv); its form and filing date from the work list by its accession
(runs/c925/filings_worklist.csv). A passage whose accession is not in the work list (filed before 2024, or not a 10-Q,
10-K or earnings 8-K) is left out and listed. No manifest is written, so no parent is called "none named" from these.
No request.
    python -I runs/c925/interim_quotes.py
then: python -I runs/c925/build_table.py --dir runs/c925/interim --out runs/c925/table_interim --reader-note "..."
The fetch's extract, when it comes, replaces this: the interim rows are passages, the fetch reads whole documents.
"""
import csv
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import textutil  # noqa: E402

SRC = os.path.join(ROOT, "docs", "research", "large_load", "utilities_2026-11-26.csv")
OUT = os.path.join(HERE, "interim")
PART = re.compile(r"\s*(https://www\.sec\.gov/Archives/edgar/data/(\d+)/(\d{18})/\S+?)(?:\s+\(read [^)]*\))?(?:\s+[^:\"]*)?: \"(.{20,900})\"\s*$")


def read(p):
    csv.field_size_limit(10 ** 8)
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cik = {}
    for f, k in (("parents.csv", "parent_cik"), ("registrants.csv", "cik")):
        for r in read(os.path.join(HERE, f)):
            if r[k] and r["slug"]:
                cik.setdefault(str(int(r[k])), r["slug"])
    wl = {r["accession"].replace("-", ""): r for r in read(os.path.join(HERE, "filings_worklist.csv"))}
    out, left, seen = {}, [], set()
    for r in read(SRC):
        for k, v in r.items():
            for part in (v or "").split(" | "):
                m = PART.match(part)
                if not m or not re.search(r"\d\s*(MW|GW|megawatt|gigawatt)", m.group(4), re.I):
                    continue
                url, c, acc, quote = m.groups()
                w = wl.get(acc)
                if c not in cik or not w:
                    left.append((r["row_id"], url, "CIK not in the list" if c not in cik else "accession not in the work list"))
                    continue
                for f in textutil.large_load_sentences(textutil.text_of(quote))[0]:
                    key = (url, f["sentence"])
                    if key in seen:
                        continue
                    seen.add(key)
                    out.setdefault(cik[c], []).append(dict(slug=cik[c], form=w["form"], accession=w["accession"], filed=w["filed"],
                                                           period=w["period"], doc_url=url, **f))
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for slug, rows in sorted(out.items()):
        with open(os.path.join(OUT, f"{slug}.jsonl"), "w", encoding="utf-8") as f:
            for x in rows:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
        print(f"{slug:<14} {len(rows):>3} sentences")
    for x in sorted(set(left)):
        print("left out:", *x)
    print(f"{sum(len(v) for v in out.values())} sentences of {len(out)} parents; {len(set(left))} passages left out")


if __name__ == "__main__":
    main()
