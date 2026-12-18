"""Chain 940 (session 26023, C940-349): each row's qualifier against the sentence it came from. A word qualifier
("approximately", "up to", "more than" and the like) must stand in the sentence within 40 characters before the value
as written; a sign ("~", ">", "+") beside it; a range's lower figure before it. Rows with no qualifier are checked for
a qualifier word right before the value that the row does not carry. No request, no model.
    python -I runs/c940/probe_ids/qualifier_check.py TABLE_DIR"""
import collections, csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sent = {}
for f in glob.glob(os.path.join(HERE, "..", "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        sent.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
WORDS = r"approximately|approx\.|about|around|roughly|nearly|almost|up to|more than|over|at least|exceed\w*|greater than|in excess of|~|>|\+"
tally, odd, nosent = collections.Counter(), [], 0
for r in rows:
    if not r["mw"]:
        continue
    s = sent.get(r["x_sentence_sha1"])
    if s is None:
        nosent += 1
        continue
    v, q = r["x_value_as_written"], r["x_qualifier"]
    spots = [m.start() for m in re.finditer(r"(?<![\d.])" + re.escape(v) + r"(?![\d])", s)]
    if not spots:
        odd.append(("value not in the sentence", r, ""))
        continue
    wins = [s[max(0, p - 40):p + len(v) + 12] for p in spots]
    if q in ("", "as printed", "as stated"):
        before = [s[max(0, p - 16):p] for p in spots]
        hit = [b for b in before if re.search(r"(?i)(" + WORDS + r")\s*$", b)]
        tally["none, " + ("a word right before every place" if len(hit) == len(spots) else "a word before one place" if hit else "no word before")] += 1
        if len(hit) == len(spots):
            odd.append(("no qualifier, a word before it", r, wins[0]))
        continue
    if q.startswith("range from"):
        lo = re.match(r"range from ([\d.]+)", q).group(1)
        ok = any(lo in w for w in wins)
    elif q in ("~", ">", "+"):
        ok = any(q in w for w in wins)
    else:
        ok = any(q.lower() in w.lower() for w in wins)
    tally["qualifier " + ("found" if ok else "not found")] += 1
    if not ok:
        odd.append(("qualifier not found by the value", r, wins[0]))
print("rows with a figure:", sum(1 for r in rows if r["mw"]), "sentence not in the extract:", nosent)
for k, n in sorted(tally.items()):
    print(f"  {k}: {n}")
print("to read:", len(odd))
for why, r, w in odd:
    print(f"- {why}: {r['event_id'][5:]} {r['x_slug']} {r['event_date']} mw={r['mw']} q={r['x_qualifier']!r} | {w!r}")
