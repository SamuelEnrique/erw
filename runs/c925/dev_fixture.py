"""Chain 925 (session 24105): a development set for the reader, from the filing passages chain 900 already printed into
runs/c900/sec_pipe/*.out (real SEC text, read by chain 900 on 15 December; cut at both ends of each passage). Each
passage goes through textutil.large_load_sentences as one paragraph. Written to runs/c925/dev/<slug>.jsonl with
doc_url "dev:<out file>": these rows only test the reader and never go to a table. No request.
    python -I runs/c925/dev_fixture.py
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import textutil  # noqa: E402

SRC = os.path.join(HERE, "..", "c900", "sec_pipe")
SLUG = {"aep": "aep", "avista": "avista", "cnp": "centerpoint", "exelon": "exelon", "fe": "firstenergy", "idacorp": "idacorp",
        "nwe": "northwestern", "ottertail": "ottertail", "pnw": "pinnacle", "ppl": "ppl", "puget": "puget", "tep": "tep", "txnm": "txnm"}
HEAD = re.compile(r"^== (?:filed )?(\d{4}-\d{2}-\d{2}) ?(10-Q|10-K)?")
# session 24111: chain 900's reads in runs/c900/ itself (Oncor's "== 2024-05-06 (8-K, filed 2024-05-07)", Dominion's,
# AEP's, Southern's and Entergy's "== filed 2024-02-22 <address>")
ROOTS = {"oncor_read.out": "sempra", "aep_read.out": "aep", "dominion_read.out": "dominion", "southern_read.out": "southern",
         "entergy_read.out": "entergy"}
HEAD2 = re.compile(r"^== \d{4}-\d{2}-\d{2} \((8-K|10-Q|10-K), filed (\d{4}-\d{2}-\d{2})\)")


def main():
    out = {}
    files = sorted(glob.glob(os.path.join(SRC, "*.out"))) + [os.path.join(SRC, "..", n) for n in sorted(ROOTS)]
    for p in files:
        name = os.path.basename(p)
        slug = ROOTS.get(name) if os.path.dirname(os.path.abspath(p)) != os.path.abspath(SRC) else SLUG.get(name.split("_")[0])
        if not slug:
            continue
        filed = form = ""
        for ln in open(p, encoding="utf-8", errors="replace"):
            m2 = HEAD2.match(ln)
            if m2:
                filed, form = m2.group(2), m2.group(1)
                continue
            m = HEAD.match(ln)
            if m:
                filed, form = m.group(1), m.group(2) or "8-K"
                continue
            if not ln.startswith("   ") or not filed:
                continue
            text = textutil.text_of(ln.strip().replace("�", "'"))
            figs, _ = textutil.large_load_sentences(text)
            for f in figs:
                out.setdefault(slug, []).append(dict(slug=slug, form=form, accession="dev", filed=filed, period="",
                                                     doc_url=f"dev:{name}", **f))
    os.makedirs(os.path.join(HERE, "dev"), exist_ok=True)
    n = 0
    for slug, rows in out.items():
        seen, keep = set(), []
        for r in rows:  # chain 900 read some files twice; one copy of a sentence a filing
            k = (r["filed"], r["sentence"])
            if k not in seen:
                seen.add(k)
                keep.append(r)
        with open(os.path.join(HERE, "dev", f"{slug}.jsonl"), "w", encoding="utf-8") as f:
            for r in keep:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n += len(keep)
        print(f"{slug:<14} {len(keep):>4} sentences")
    print(f"{n} sentences in {len(out)} parents")


if __name__ == "__main__":
    main()
