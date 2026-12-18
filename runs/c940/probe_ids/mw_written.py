"""Chain 940 (session 26023), C940-391: every row's mw against the figure and unit as written (x_value_as_written,
x_unit_as_written; a figure in words counted, GW times 1,000). Prints the rows that differ and the forms met. Reads only.
    python -I runs/c940/probe_ids/mw_written.py runs/c940/table138 > runs/c940/probe_ids/mw_written138.out"""
import collections, csv, os, sys
sys.stdout.reconfigure(encoding="utf-8")
T = sys.argv[1]
R = list(csv.DictReader(l for l in open(os.path.join(T, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#")))
WORDS = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10)
none = [r for r in R if r["status"] == "none named"]
bad, units, words = [], collections.Counter(), collections.Counter()
for r in R:
    if r["status"] == "none named":
        continue
    v = r["x_value_as_written"].replace(",", "").strip().lower()
    if v in WORDS:
        words[v] += 1; v = WORDS[v]
    u = r["x_unit_as_written"].lower(); units[r["x_unit_as_written"]] += 1
    f = 1000 if u.startswith("g") else 1 if u.startswith("m") else None
    try:
        ok = f is not None and abs(float(v) * f - float(r["mw"])) < 0.5
    except ValueError:
        ok = False
    if not ok:
        bad.append((r["event_id"], r["x_value_as_written"], r["x_unit_as_written"], r["mw"]))
print(f"rows {len(R)}; none named {len(none)}; with a figure {len(R) - len(none)}; mw differing from the figure as written: {len(bad)}")
print("units as written:", dict(units)); print("figures in words:", dict(words))
for b in bad:
    print("DIFF", *b)
