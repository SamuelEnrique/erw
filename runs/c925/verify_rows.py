"""Chain 925 (session 24108), to run on the data machine after sec_fetch.py: each row of large_load_utility_filings that
the generic reader made is found again in the document it names, from the text kept under runs/c925/raw/: the
document's sentences are cut again by textutil, the one whose sha1 is the row's x_sentence_sha1 is found, and the figure
as written, the stage words and the date words are found in it again. Rows of chain 900's readers are checked by their
own readers. No request.
    python -I runs/c925/verify_rows.py runs/c925/table/large_load_utility_filings.csv [--raw DIR]
Prints one line a row that fails, and the counts; exit 1 if any row fails, 2 if a document's text is not kept.
"""
import csv
import gzip
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import textutil  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raw = sys.argv[sys.argv.index("--raw") + 1] if "--raw" in sys.argv else os.path.join(HERE, "raw")
    rows = [r for r in csv.DictReader(ln for ln in open(sys.argv[1], encoding="utf-8") if not ln.startswith("#"))]
    cache, ok, bad, missing = {}, 0, 0, 0
    for r in rows:
        if not r.get("x_sentence_sha1") or not r.get("x_reader", "runs/c925/large_load_rows.py").startswith("runs/c925/large_load_rows.py"):
            continue  # chain 900's readers' rows are checked by those readers
        u = r["source_url"]
        if u not in cache:
            name = re.sub(r"[^A-Za-z0-9.]+", "_", u.split("/data/")[-1])
            gz = os.path.join(raw, r["x_slug"], name + ".txt.gz")
            if not os.path.exists(gz):
                cache[u] = None
            else:
                text = gzip.open(gz, "rt", encoding="utf-8").read()
                cache[u] = {hashlib.sha1(s.encode("utf-8")).hexdigest(): s for ln in text.split("\n") for s in textutil.sentences(ln)}
        sents = cache[u]
        if sents is None:
            missing += 1
            print(f"NO TEXT  {r['event_id']} {u}")
            continue
        s = sents.get(r["x_sentence_sha1"])
        lack = ["sentence"] if s is None else [n for n, w in (("figure", r["x_value_as_written"]), ("date", r["x_service_date_words"])) if w and w not in s]
        if r["x_stage_basis"] == "the sentence" and s is not None and r["x_stage_words"] not in s:
            lack.append("stage")
        if lack:
            bad += 1
            print(f"FAILED   {r['event_id']} {u}: {';'.join(lack)}")
        else:
            ok += 1
    print(f"found again: {ok}; failed: {bad}; document text not kept: {missing}")
    sys.exit(2 if missing else 1 if bad else 0)


if __name__ == "__main__":
    main()
