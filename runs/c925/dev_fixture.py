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


def main():
    out = {}
    for p in sorted(glob.glob(os.path.join(SRC, "*.out"))):
        name = os.path.basename(p)
        slug = SLUG.get(name.split("_")[0])
        if not slug:
            continue
        filed = form = ""
        for ln in open(p, encoding="utf-8", errors="replace"):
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
