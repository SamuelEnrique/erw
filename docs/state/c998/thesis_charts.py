"""The data files a designer draws from, for the visuals of aipower_v1.md that charts.py does not cover.

Each file is read out of the report's own table, so its figures are the report's. Run after the report is built:
    python docs/state/c998/thesis_charts.py
"""
import csv, io, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "agent" / "aipower"
TEXT = (A / "aipower_v1.md").read_text(encoding="utf-8")
SRC = json.loads((A / "sources1.json").read_text(encoding="utf-8"))
REFS = dict(re.findall(r"(?m)^- ([ST]\d+)\. (.+)$", TEXT))
DAY = "2026-12-24"


def table(caption):
    """The rows of the table under a bold caption: a head, then lists of cells."""
    i = TEXT.index("**" + caption)
    rows = []
    for line in TEXT[i:].split("\n")[1:]:
        if line.startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif rows:
            break
    return rows[0], rows[2:]


def num(s):
    """The first number of a cell, or an empty cell."""
    m = re.search(r"\d[\d,]*(?:\.\d+)?", s or "")
    return m.group(0).replace(",", "") if m else ""


def clean(s):
    return re.sub(r"\s*\[a\]", "", s).replace("*", "").strip()


def write(word, what, head, rows):
    ids = sorted({i for r in rows for c in r for i in re.findall(r"\b[ST]\d+\b", str(c))}, key=lambda x: (x[0], int(x[1:])))
    out = io.StringIO()
    out.write(f"# {what}\n# written {DAY} by docs/state/c998/thesis_charts.py from docs/state/c998/agent/aipower/aipower_v1.md\n")
    out.write("# figures as in the report; a figure worked out there is named so in its column or its note\n")
    for i in ids:
        out.write(f"# {i}: {SRC[i]['url'] if i in SRC else REFS[i]}\n")
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    for r in rows:
        assert len(r) == len(head), (word, r)
        w.writerow(r)
    p = HERE / "charts" / f"aipower_2026_{word}.csv"
    p.write_text(out.getvalue(), encoding="utf-8", newline="\n")
    print(p.name, len(rows), "rows")


# 2.2 the classes of ERCOT's first joint study
_, t = table("Loads to go through ERCOT's first joint study")
rows = []
for name, a, b in t:
    for day, cell in (("2026-09-03", a), ("2026-12-10", b)):
        m = re.match(r"([\d,]+) \((\d+)\)", cell)
        rows.append([clean(name), day, m.group(1).replace(",", ""), m.group(2), "worked out" if "[a]" in cell else "as published", "S11"])
write("batchzero", "Load to go through ERCOT's first joint study, Batch Zero, by class and day (MW of load, projects); the September total is the slide's own, 125.4 GW, and its classes add to more",
      ["class", "day", "mw", "projects", "basis", "source"], rows)

# 2.4 the waits, in months, low and high, with the clock of each
DAYS = 30.4375
MONTHS = {"55 days": (55 / DAYS, 55 / DAYS), "122 days": (122 / DAYS, 122 / DAYS), "under four months": (None, 4), "under 14 months": (None, 14),
          "8 months": (8, 8), "22 months": (22, 22), "12 to 18 months": (12, 18), "about 10 to 19 months": (10, 19), "about two years": (24, 24),
          "about three years": (36, 36), "687 days median (22.6 months), 825 average": (687 / DAYS, 825 / DAYS), "about 220 days late, on average": (220 / DAYS, 220 / DAYS),
          "1 to 5 years": (12, 60), "24 to 48 months": (24, 48), "3 to 5 years": (36, 60), "2 to 4, 4 to 8, 8 years or more": (24, None)}
_, t = table("How long power took, or is meant to take")
rows, side = [], ""
for who, size, how, clock, basis, src in t:
    if not how:
        side = clean(who).lower()
        continue
    lo, hi = MONTHS[clean(how)]
    rows.append([side, who, size, clean(how), "" if lo is None else round(lo, 1), "" if hi is None else round(hi, 1), clock, basis, src])
write("waits", "How long power took or is meant to take, on site and from the grid; the clocks start in different places, and ERCOT's 220 days is a delay, not a wait",
      ["side", "who", "size", "as_told", "months_low", "months_high", "clock", "measured_or_meant", "source"], rows)

# 3.1 what a megawatt costs
_, t = table("What a megawatt costs")
rows = []
for buys, who, size, per, src in t:
    m = re.match(r"(?:over )?([\d,]+) MW, ([\d,.]+)$", clean(size))
    mw, usd = (m.group(1).replace(",", ""), m.group(2).replace(",", "")) if m else ("", "")
    lo, _, hi = clean(per).replace("at most ", "").partition(" to ")
    rows.append([buys, who, mw, usd, lo, hi or lo, "its own guidance" if not m else "at most" if "most" in per else "worked out: sum over size", src])
write("cost", "What a megawatt of on-site power costs, by what the price buys (USD million a megawatt)",
      ["what_it_buys", "seller_and_buyer", "mw", "usd_million", "usd_million_per_mw_low", "usd_million_per_mw_high", "basis", "source"], rows)

# 3.2 what a megawatt brings in, and the months of rent that pay for a plant
_, t = table("What one megawatt brings in a year")
rows = [["earned in a year", who, "", num(clean(v)), "USD million a megawatt", basis, src] for who, basis, v, src in t]
_, t = table("Months of rent from one megawatt of computing")
for plant, high, low in t:
    for rent, cell in (("highest rent, 2.37", high), ("lowest rent, 1.65", low)):
        vals = re.findall(r"[\d.]+", clean(cell))
        ids = next(v for k, v in (("Bare gas plant, Solaris", "S38"), ("Bare gas plant,", "S73, S187"), ("Gas plant with pipelines", "S208, S273, S65"),
                                  ("Bryant Ranch", "S35"), ("Fuel cell plant", "S98")) if plant.startswith(k))
        for part, v in zip(("low price", "high price") if len(vals) == 2 else ("one price",), vals):
            rows.append(["months of rent that pay for the plant", plant + "; " + part, rent, v, "months", "1.37 MW of plant for each megawatt of computing",
                         ids + ", S48, " + ("S179" if high == cell else "S191")])
write("earns", "What one megawatt brings in a year, and the months of a datacenter's rent that pay for the plant behind a megawatt of computing; all worked out in the report",
      ["measure", "who_or_plant", "rent", "value", "unit", "basis", "source"], rows)

# 4 the capital
_, t = table("Where the capital went")
rows, kind = [], ""
for who, usd, day, note, src in t:
    if not usd:
        kind = clean(who)
        continue
    parts = usd.split(" and ")
    for p in parts:
        rows.append([kind, who, num(p), "up to" if "up to" in usd else "", day, note, src])
write("capital", "Where the capital went, 24 December 2025 to 24 December 2026 (USD million); equity, debt and orders are not to be added",
      ["kind", "who", "usd_million", "qualifier", "date_2026", "from_whom_and_state", "source"], rows)

# 5 the investors and their companies, one row a pair
rows = []
_, t = table("Investors in three or more of the companies here")
for inv, n, which, src in t:
    name, _, k = inv.partition(" (")
    rows.append([name, k.rstrip(")"), n, which, src])
_, t = table("Investors in two")
rows += [[x.strip(), "", 2, which, src] for inv, which, src in t for x in inv.split(";")]
write("investors", "Investors named by a company or by themselves in two or more of the report's companies, any round; companies counted, not money",
      ["investor", "kind", "companies", "which_with_round_and_date", "source"], rows)

# 7.2 the four states of a megawatt
_, t = table("The same firms' megawatts, by state")
rows = []
for firm, *cells, src in t:
    for state, cell in zip(("announced or optioned", "contracted or ordered", "being built", "running"), cells):
        if cell != "-":
            rows += [[firm, state, clean(p), num(re.sub(r"^first five plants|.*TensorWave ended", "", p)), src] for p in cell.split(";") if re.search(r"\w", p)]
write("states", "Megawatts of on-site power by state, a firm a block; never to be added across states or firms (MW)",
      ["firm", "state", "as_told", "mw", "sources_of_the_firm"], rows)
