"""Chain 940 probe: every quoted string in the large-load review's items, looked up in the extract.

Reads docs/reviews/review-2026-12-17-large-load.md, takes the items from --first to --last
(C940-NNN numbers), and finds each double-quoted string of 8 characters or more. Each is
looked up, whitespace made single, in the extract's sentences and contexts
(runs/c925/extract/*.jsonl). A quote that is not found is printed with its item, so a
misquote in a review item can be fixed. No model, no network, no write but stdout.

Usage: python -I runs/c940/probe_ids/review_quotes.py --first 554 --last 574
"""
import argparse
import glob
import json
import re
import sys

REVIEW = "docs/reviews/review-2026-12-17-large-load.md"
EXTRACT = "runs/c925/extract/*.jsonl"


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def items(text, first, last):
    """Yield (number, item text) for each item C940-first to C940-last."""
    heads = list(re.finditer(r"^- \*\*C940-(\d+)", text, re.M))
    for k, h in enumerate(heads):
        n = int(h.group(1))
        if first <= n <= last:
            end = heads[k + 1].start() if k + 1 < len(heads) else len(text)
            body = text[h.start():end]
            cut = body.find("\n## ")
            yield n, body if cut < 0 else body[:cut]


def quotes(body):
    """Double-quoted strings of 8 characters or more, not code spans."""
    body = re.sub(r"`[^`]*`", "", body)
    # pair every quote first, short ones too ("b"), so a short quote does not shift the pairs
    return [q for q in re.findall(r'"([^"\n]*?)"', body) if len(q) >= 8]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", type=int, required=True)
    ap.add_argument("--last", type=int, required=True)
    a = ap.parse_args()
    hay = []
    for f in sorted(glob.glob(EXTRACT)):
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                hay.append(norm(r.get("sentence", "")))
                hay.append(norm(r.get("context", "")))
    big = "\n".join(hay)
    text = open(REVIEW, encoding="utf-8").read()
    total = found = 0
    for n, body in sorted(items(text, a.first, a.last)):
        for q in quotes(body):
            total += 1
            # a quote may join two pieces of one sentence with " ... "
            parts = [norm(p) for p in q.split("...") if norm(p)]
            if all(p in big for p in parts):
                found += 1
            else:
                miss = [p for p in parts if p not in big]
                print(f"C940-{n}: not found: \"{q}\"  (missing piece: \"{miss[0]}\")")
    print(f"items C940-{a.first} to C940-{a.last}: {total} quotes, {found} found in the extract, {total - found} not found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
