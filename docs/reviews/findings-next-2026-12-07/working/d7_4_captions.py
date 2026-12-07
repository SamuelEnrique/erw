"""D7, item 4: the two drafts' sentences against their own figures.

Reads (read only) the files of the two drafts in C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/ (caption, CSV, card
JSON), the run files of the three Saturdays before, runs/hunt/state.json and runs/weekly_hunt.log. Prints: every number
of each caption and of the card's sentence and boxes beside the CSV's figure at the printed decimals; what each text
says and does not say about the step, the q-value and the round; words of cause, forecast or advice; and how many
Saturdays raised the same two drafts.
"""
import csv
import io
import json
import re

HUNT = "C:/Users/Shared/Documents/erw/runs/hunt/"
DAY = HUNT + "2026-12-05/"
DRAFTS = (("scan-hunt-b0e45172c6b7", "stress_day_imports|caiso"), ("scan-hunt-cff83bb684c8", "stress_day_imports|ercot"))
CAUSE = ["because", "due to", "caused", "causes", "driven", "drives", "led to", "leads to", "thanks to", "as a result", "explains", "owing to", "reflects"]
FORECAST = ["will ", "forecast", "expect", "projected", "on track", "next year", "by 2030", "is set to", "likely"]
ADVICE = ["should", "must", "recommend", "need to", "ought", "consider "]


def f1(x):
    return f"{x:,.1f}"


for did, key in DRAFTS:
    print("=" * 110)
    print(did, key)
    with io.open(DAY + did + ".csv", encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    rd = list(csv.DictReader([ln for i, ln in enumerate(lines) if i >= 4 and ln]))
    s = {int(r["year"]): (float(r["value"]), float(r["n_observations"]), r["full_year"]) for r in rd}
    full = [y for y in s if s[y][2] == "1"]
    v = [s[y][0] for y in full]
    cap = io.open(DAY + did + "_caption.txt", encoding="utf-8").read()
    card = json.load(io.open(DAY + did + ".json", encoding="utf-8"))
    first, last, change = v[0], v[-1], v[-1] - v[0]
    print("\n the CSV's full years:", {y: round(s[y][0], 4) for y in full}, "| the year under way:", {y: (round(s[y][0], 4), int(s[y][1])) for y in s if y not in full})
    print(" yearly moves between neighbouring full years:", [round(b - a, 3) for a, b in zip(v, v[1:])],
          "| moves down:", sum(1 for a, b in zip(v, v[1:]) if b < a), "of", len(v) - 1, "| moves up:", sum(1 for a, b in zip(v, v[1:]) if b > a))
    print(" full years below the first year's value:", sum(1 for a in v[1:] if a < v[0]), "of", len(v) - 1)
    print("\n the caption, line by line:")
    for i, ln in enumerate(cap.split("\n"), 1):
        print(f"   {i:2d} | {ln}")
    print("\n caption's numbers against the CSV:")
    m = re.search(r"(\d{4}): (-?[\d.,]+) percent of demand\. (\d{4}): (-?[\d.,]+) percent of demand\. A change of ([+-])([\d.,]+) percent of demand\.", cap)
    y0, a, y1, b, sg, c = m.groups()
    print(f"   first: caption {y0}: {a} | CSV {full[0]}: {first!r} -> {f1(first)} | {'same' if (int(y0), a) == (full[0], f1(first)) else 'DIFFERS'}")
    print(f"   last: caption {y1}: {b} | CSV {full[-1]}: {last!r} -> {f1(last)} | {'same' if (int(y1), b) == (full[-1], f1(last)) else 'DIFFERS'}")
    print(f"   change: caption {sg}{c} | CSV {change!r} -> {'+' if change > 0 else '-'}{f1(abs(change))} | {'same' if sg + c == ('+' if change > 0 else '-') + f1(abs(change)) else 'DIFFERS'}")
    print(f"   the caption's own two printed figures subtracted: {float(b) - float(a):+.1f}; the change it prints: {sg}{c}"
          f"{'' if abs((float(b) - float(a)) - float(sg + c)) < 1e-9 else '  <- the printed change is not the printed last minus the printed first'}")
    print(f"   the last figure in full {last!r}, printed {f1(last)}: the printed figure is {float(f1(last)) / last:.2f} times the figure")
    m = re.search(r"1\. More than one year: (\d+) of the (\d+) full years after (\d{4}) lie (above|below)", cap)
    held = sum(1 for x in v[1:] if (x < v[0]) == (change < 0) and x != v[0])
    print(f"   test 1: caption {m.group(1)} of {m.group(2)} {m.group(4)} | CSV {held} of {len(v) - 1} | {'same' if (int(m.group(1)), int(m.group(2))) == (held, len(v) - 1) else 'DIFFERS'}")
    m = re.search(r"2\. Another window: from (\d{4}) to (\d{4}) the change is (-?[\d.,]+), from (\d{4}) to (\d{4}) it is (-?[\d.,]+)\.", cap)
    w1, w2 = v[-1] - v[1], v[-2] - v[0]
    print(f"   test 2: caption {m.group(3)} and {m.group(6)} | CSV {w1!r} -> {f1(w1)}, {w2!r} -> {f1(w2)} | {'same' if (m.group(3), m.group(6)) == (f1(w1), f1(w2)) else 'DIFFERS'}")
    m = re.search(r"3\. The sample: (\d{4}) holds ([\d,]+) and (\d{4}) holds ([\d,]+) observations; the floor is ([\d,]+)\.", cap)
    print(f"   test 3: caption {m.group(2)} and {m.group(4)}, floor {m.group(5)} | CSV {s[full[0]][1]:.0f} and {s[full[-1]][1]:.0f} | "
          f"{'same' if (float(m.group(2)), float(m.group(4))) == (s[full[0]][1], s[full[-1]][1]) else 'DIFFERS'}")
    low = cap.lower()
    print("\n caption: words of cause", [w for w in CAUSE if w in low], "| of forecast", [w for w in FORECAST if w in low], "| of advice", [w for w in ADVICE if w in low])
    print(" caption says 'step':", "step" in low, "| says 'trend':", "trend" in low, "| names a q-value:", "q-value" in low or "false discovery" in low,
          "| says how many claims the hunt tested:", "claims" in low, "| says the tests number:", re.findall(r"checked (\w+) ways", low),
          "| names tests 4 and 5:", "half the change" in low or "typical yearly move" in low)
    print(" caption names the year under way's figure:", str(max(s)) in cap, "| says a day is EIA's Eastern day:", "eastern" in low, "| says how many days are stress days:", bool(re.search(r"\b1[89] days", low)))
    print("\n the card (JSON):")
    print("   title:", card["title"])
    print("   subtitle:", card["subtitle"])
    sub = card["subtitle"].lower()
    print("   subtitle says 'step':", "step" in sub, "| words of cause", [w for w in CAUSE if w in sub], "| forecast", [w for w in FORECAST if w in sub], "| advice", [w for w in ADVICE if w in sub])
    for c0 in card["callouts"]:
        print("   box:", c0["label"], "|", c0["before"]["period"], "=", c0["before"]["text"], "|", c0["after"]["period"], "=", c0["after"]["text"])
    nm = card["numbers"]
    print(f"   numbers: typical_move {nm['typical_move']!r} (box prints {card['callouts'][1]['before']['text']}), strength {nm['strength']} (box prints {card['callouts'][1]['after']['text']})")
    print("   tests in the card:", len(card["hunt"]["tests"]), "passed", sum(1 for t in card["hunt"]["tests"] if t["passed"]), "| the box's label:", card["callouts"][2]["label"],
          "| the box prints:", card["callouts"][2]["after"]["text"])
    fn = card["footnote"]
    print("   footnote, its last sentences:", fn[fn.find("The claim states a change"):])
    st = card["statistics"]
    print("   statistics.shape:", {k: st["shape"][k] for k in ("step_better", "break_year", "before", "after", "bic_step", "bic_line")})
    print("   statistics.round:", {k: st["round"][k] for k in ("claims_tested", "claims_passing", "claims_with_a_trend_p", "p_trend", "q_bh")})
    b = int(st["shape"]["break_year"])
    before, after = [s[y][0] for y in full if y < b], [s[y][0] for y in full if y >= b]
    print(f"   the two levels from the CSV: before {b} mean {sum(before) / len(before):.4f} over {len(before)} years; from {b} mean {sum(after) / len(after):.4f} over {len(after)} years; "
          f"moves inside the second level: {[round(y - x, 3) for x, y in zip(after, after[1:])]}")
    print("   where the words 'a step, not a trend' are: footnote", "a step, not a trend" in fn, "| subtitle", "step" in sub, "| caption", "step" in low,
          "| callouts", any("step" in json.dumps(c0).lower() for c0 in card["callouts"]), "| title", "step" in card["title"].lower(),
          "| chart labels", "step" in json.dumps(card["chart"]).lower())
    fl = fn.lower()
    print("   footnote: words of cause", [w for w in CAUSE if w in fl], "| forecast", [w for w in FORECAST if w in fl], "| advice", [w for w in ADVICE if w in fl])

print("\n" + "=" * 110)
print("The same two drafts on earlier Saturdays (their files in runs/hunt/<day>/), and the hunt's memory")
for day in ("2026-11-07", "2026-11-14", "2026-11-21", "2026-11-28", "2026-12-05"):
    try:
        h = json.load(io.open(HUNT + day + "/hunt.json", encoding="utf-8"))
    except OSError as exc:
        print(day, "no hunt.json:", exc)
        continue
    rows = {r["key"]: r for r in h["results"]}
    out = [day, f"claims {h['claims']}", f"passed {h['passed']}", f"drafts {h['drafts']}", f"loaded {h['loaded']}", f"tested {h['multiple_comparisons']['claims_tested']}"]
    for did, key in DRAFTS:
        r = rows[key]
        out.append(f"{key.split('|')[1]}: {r.get('first_year')} to {r.get('last_year')}, change {r.get('change'):.6f}, drafted {r['drafted']}, id {r.get('draft_id')}, reason {r['reason'][:60]}")
    print(" | ".join(out))
a = json.load(io.open(HUNT + "2026-11-28/hunt.json", encoding="utf-8"))
b = json.load(io.open(HUNT + "2026-12-05/hunt.json", encoding="utf-8"))
ka, kb = {r["key"] for r in a["results"]}, {r["key"] for r in b["results"]}
gone = sorted(ka - kb)
print("rows of 28 November not in 5 December:", len(gone), "| by pattern:", {p: sum(1 for k in gone if k.split('|')[0] == p) for p in sorted({k.split('|')[0] for k in gone})},
      "| regions (a held grid's name only, no figure):", sorted({k.split("|")[1].split("_")[0] for k in gone}))
print("rows of 5 December not in 28 November:", sorted(kb - ka))
state = json.load(io.open(HUNT + "state.json", encoding="utf-8"))
for did, key in DRAFTS:
    print("state.json", key, state.get(key))
log = io.open("C:/Users/Shared/Documents/erw/runs/weekly_hunt.log", encoding="utf-8", errors="replace").read().split("\n")
for ln in log:
    if "added to scanner_drafts" in ln or re.match(r"hunt \d", ln):
        print("  log:", ln)
