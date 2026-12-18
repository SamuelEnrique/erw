"""Chain 940 (session 26023): every row's mw against its figure as written (x_value_as_written, x_unit_as_written).
A number word (one to ten) is read as its number; GW, gigawatt(s) multiply by 1000. Reads only.
python -I runs/c940/mw_as_written.py TABLE_DIR"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
W = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
f = sys.argv[1].rstrip("/") + "/large_load_utility_filings.csv"
bad = []; n = 0
for r in csv.DictReader(l for l in open(f, encoding="utf-8") if not l.startswith("#")):
    if not r["mw"]:
        continue
    n += 1
    v = r["x_value_as_written"]; u = (r["x_unit_as_written"] or "").lower()
    m = re.search(r"[\d,.\u00bd]+", v)
    if m:
        try:
            x = float(m.group(0).replace(",", "").replace("\u00bd", ".5"))
        except ValueError:
            bad.append((r, "not read")); continue
    elif v and v.lower().split()[0] in W:
        x = W[v.lower().split()[0]]
    else:
        bad.append((r, "no number")); continue
    mult = 1000 if (u.startswith("g") or "gw" in v.lower() or "gigawatt" in v.lower()) else 1
    if abs(x * mult - float(r["mw"])) > 0.5:
        bad.append((r, f"{x} x {mult}"))
print(n, "rows with a figure;", len(bad), "whose mw is not the figure as written")
for r, why in bad:
    print(" ", r["x_slug"], r["event_date"], r["mw"], repr(r["x_value_as_written"]), repr(r["x_unit_as_written"]), why)
