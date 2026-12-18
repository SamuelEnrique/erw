"""Chain 940 (session 26023): each figure left out as a repeat in its document: is a row of that document with the same
value kept? Reads only."""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T = sys.argv[1]
rows = list(csv.DictReader(l for l in open(T + "/large_load_utility_filings.csv", encoding="utf-8") if not l.startswith("#")))
have = {}
for r in rows:
    have.setdefault((r["x_slug"], r["source_url"]), set()).add(float(r["mw"]) if r["mw"] else None)
WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
n = miss = 0
for r in csv.DictReader(l for l in open(T + "/not_taken.csv", encoding="utf-8") if not l.startswith("#")):
    if not r["why"].startswith("a repeat"):
        continue
    n += 1
    w = r["figure"].replace(",", "").lower()
    num = re.match(r"([\d.]+|[a-z]+)", w).group(1)
    num = float(WORDS.get(num, num)) if re.fullmatch(r"[\d.]+", WORDS.get(num, num)) else None
    mw = num * (1000 if re.search(r"gw|gigawatt", w) else 1) if num is not None else None
    if mw not in have.get((r["slug"], r["doc_url"]), set()):
        miss += 1
        print("NO ROW", r["slug"], r["filed"], r["figure"], r["doc_url"][-50:])
print("repeats", n, "with no kept row of the same value in the document", miss)
