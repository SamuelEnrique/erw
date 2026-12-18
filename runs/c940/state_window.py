"""Chain 940 (session 26023): rows of the generic reader whose state basis is "named in the sentence" and whose state,
by its name or its two-letter code, stands more than 150 characters from the figure. Prints each with the words between.
No request, no model.
    python -I runs/c940/state_window.py TABLE_DIR"""
import csv, glob, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
t = sys.argv[1]
NAMES = {"AL": "Alabama", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "FL": "Florida",
         "GA": "Georgia", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
         "MD": "Maryland", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska",
         "NV": "Nevada", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
         "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
         "UT": "Utah", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"}
S = {}
for f in glob.glob(os.path.join(HERE, "..", "c925", "extract", "*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        rec = json.loads(ln)
        S.setdefault(hashlib.sha1(rec["sentence"].encode("utf-8")).hexdigest(), rec["sentence"])
n = m = 0
for r in csv.DictReader(ln for ln in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#")):
    if not r["x_reader"].startswith("runs/c925/large_load_rows.py") or r.get("x_state_basis") != "named in the sentence":
        continue
    m += 1
    s = S.get(r["x_sentence_sha1"], "")
    v = r["x_value_as_written"] + " " + r["x_unit_as_written"]
    pos = [x.start() for x in re.finditer(re.escape(v), s)] or [x.start() for x in re.finditer(re.escape(r["x_value_as_written"]), s)]
    st = r["x_state"]
    pat = re.compile(r"\b" + re.escape(st) + r"\b" + ("|" + re.escape(NAMES[st]) if st in NAMES else ""))
    sp = [x.start() for x in pat.finditer(s)]
    if not pos or not sp:
        continue
    dist = min(abs(a - b) for a in pos for b in sp)
    if dist > 150:
        n += 1
        a, b = min(((a, b) for a in pos for b in sp), key=lambda p: abs(p[0] - p[1]))
        lo, hi = min(a, b), max(a, b)
        txt = re.sub(r"\s+", " ", s[max(0, lo - 30): hi + 30])
        print(f"T{n} {r['x_slug']} {r['event_date']} {r['mw']} {r['status']} st={st} dist={dist}")
        print("   " + (txt if len(txt) < 500 else txt[:230] + " ... " + txt[-230:]))
print("rows named in the sentence", m, "far", n)
