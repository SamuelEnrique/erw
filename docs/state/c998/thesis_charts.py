"""The data files a designer draws from, for the visuals of aipower_v3.md that charts.py does not cover.

Each file is read out of the report's own table, so its figures are the report's. Run after the report is built:
    python docs/state/c998/thesis_charts.py
"""
import csv, io, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "agent" / "aipower"
V3 = (A / "aipower_v3.md").read_text(encoding="utf-8")
V2 = (A / "aipower_v2.md").read_text(encoding="utf-8")      # only for the classes of ERCOT's study, which version 3 tells in a paragraph
SRC = json.loads((A / "sources3.json").read_text(encoding="utf-8"))
REFS = dict(re.findall(r"(?m)^- ([ST]\d+)\. (.+)$", V3))
DAY = "2026-12-24"


def table(caption, text=V3):
    """The rows of the table under a bold caption or an annex heading: a head, then lists of cells."""
    i = re.search(r"(?:\*\*|## Annex \w\. )" + re.escape(caption), text).start()
    rows = []
    for line in text[i:].split("\n")[1:]:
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


def write(word, what, head, rows, version="aipower_v3.md"):
    ids = sorted({i for r in rows for c in r for i in re.findall(r"\b[ST]\d+\b", str(c))}, key=lambda x: (x[0], int(x[1:])))
    out = io.StringIO()
    out.write(f"# {what}\n# written {DAY} by docs/state/c998/thesis_charts.py from docs/state/c998/agent/aipower/{version}\n")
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


# 2 the classes of ERCOT's first joint study
_, t = table("Loads to go through ERCOT's first joint study", V2)
rows = []
for name, a, b in t:
    for day, cell in (("2026-09-03", a), ("2026-12-10", b)):
        m = re.match(r"([\d,]+) \((\d+)\)", cell)
        rows.append([clean(name), day, m.group(1).replace(",", ""), m.group(2), "worked out" if "[a]" in cell else "as published", "S11"])
write("batchzero", "Load to go through ERCOT's first joint study, Batch Zero, by class and day (MW of load, projects); the September total is the slide's own, 125.4 GW, and its classes add to more",
      ["class", "day", "mw", "projects", "basis", "source"], rows, "aipower_v2.md")

# 4.1 the waits, in months, low and high, with the clock of each
DAYS = 30.4375
MONTHS = {"91, then 64 days": (64 / DAYS, 91 / DAYS), "55 days": (55 / DAYS, 55 / DAYS), "under four months": (None, 4), "under 14 months": (None, 14), "about 14 to 19 months": (14, 19),
          "12 to 18 months": (12, 18), "about 12 months": (12, 12), "about 10 to 19 months": (10, 19), "about two years, and up to four": (24, 48), "about three years": (36, 36),
          "687 days median (22.6 months), 825 average": (687 / DAYS, 825 / DAYS), "about 220 days late, on average": (220 / DAYS, 220 / DAYS),
          "1 to 5 years": (12, 60), "24 to 48 months": (24, 48)}
_, t = table("How long power took, or is meant to take")
rows, side = [], ""
for who, size, how, clock, basis, src in t:
    if not how:
        side = clean(who).lower()
        continue
    lo, hi = MONTHS[clean(how)]
    rows.append([side, who, size, clean(how), "" if lo is None else round(lo, 1), "" if hi is None else round(hi, 1), clock, basis, src])
write("waits", "How long power took or is meant to take, on site and from the grid; the clocks start in different places, and SpaceX's days run to computing, not to a power plant",
      ["side", "who", "size", "as_told", "months_low", "months_high", "clock", "measured_or_meant", "source"], rows)

# 3.1 what a megawatt costs
_, t = table("What a megawatt costs")
rows = []
for buys, who, size, per, src in t:
    m = re.match(r"(?:over )?([\d,]+) MW, ([\d,.]+)$", clean(size))
    note = "assumes the order is for the whole plant" if "if the order" in buys else ""
    mw, usd = (m.group(1).replace(",", ""), m.group(2).replace(",", "")) if m else ("", "")
    lo, _, hi = clean(per).replace("at most ", "").partition(" to ")
    rows.append([buys, who, mw, usd, lo, hi or lo, "its own guidance" if not m else note or ("at most" if "most" in per else "worked out: sum over size"), src])
write("cost", "What a megawatt of on-site power costs, by what the price buys (USD million a megawatt)",
      ["what_it_buys", "seller_and_buyer", "mw", "usd_million", "usd_million_per_mw_low", "usd_million_per_mw_high", "basis", "source"], rows)

# annex A: what a megawatt brings in, and what the dearer plants need
_, t = table("What one megawatt brings in a year")
rows = []
for who, basis, v, src in t:
    vals = re.findall(r"\d[\d.]*", clean(v))
    clock, _, lines = basis.partition(": ")
    parts = [f"{x.strip()}, {clock}" for x in lines.split(";")] if len(vals) > 1 else [basis]
    assert len(parts) == len(vals), (who, vals)
    rows += [["earned in a year", who, "", n, "USD million a megawatt", b, src] for b, n in zip(parts, vals)]
_, t = table("The same sum for dearer plants")
IDS = (("Gas plant with pipelines", "S279, S273, S65"), ("Bryant Ranch", "S35"), ("Fuel cell plant", "S98"))
for plant, wait, lab in t:
    ids = next(v for k, v in IDS if plant.startswith(k))
    for against, cell, other in (("rent put off, 1.65 to 2.37 a year, in value today at 10 percent", wait, "S179, S191"), ("revenue of a seller of computing, CoreWeave's, 8.6 a year", lab, "S54")):
        for part, v in zip(("low", "high"), re.findall(r"[\d.]+", clean(cell))):
            rows.append(["months that pay for the plant", plant + "; " + part, against, v, "months", "1.34 to 1.46 MW of plant for each megawatt of computing, S220, S410", ids + ", " + other])
write("earns", "What one megawatt brings in a year, and the months of rent put off, or of a seller of computing's revenue, that pay for the dearer plants behind a megawatt of computing; all worked out in the report",
      ["measure", "who_or_plant", "set_against", "value", "unit", "basis", "source"], rows)

# annex D: the capital
_, t = table("The year's deals")
rows, kind = [], ""
for who, usd, day, note, src in t:
    if not usd:
        kind = clean(who)
        continue
    value = re.search(r"valued at ([\d,]+)", note)
    rows.append([kind, who, num(usd), "up to" if "up to" in usd else "", day, note, value.group(1).replace(",", "") if value else "", src])
write("capital", "Where the capital went, 24 December 2025 to 24 December 2026 (USD million); equity, debt and orders are not to be added; rounds under 150 stand in the report's section 7",
      ["kind", "who", "usd_million", "qualifier", "date_2026", "from_whom_and_state", "value_of_the_firm_usd_million_where_told", "source"], rows)

# annex B: the investors and their companies, one row a pair
rows = []
_, t = table("Investors in three or more of the companies here")
for inv, n, which, src in t:
    rows.append([inv, n, which, src])
two = V3[V3.index("**Investors in two of the companies here**"):V3.index("## Annex C.")]
for inv, which, src in re.findall(r"(?m)^- ([^:]+): (.+) \[([^\]]+)\]$", two):
    rows += [[x.strip(), 2, which, src] for x in inv.split(";")]
write("investors", "Investors named by a company or by themselves in two or more of the report's companies, any round; companies counted, not money",
      ["investor", "companies", "which_with_round", "source"], rows)

# annex H: the four states of a megawatt
_, t = table("Three firms' megawatts, by state")
rows = []
for firm, *cells, src in t:
    for state, cell in zip(("announced or optioned", "contracted or ordered", "being built", "running"), cells):
        if cell != "-":
            rows += [[firm, state, clean(p), num(re.sub(r"^first five plants", "", p)), src] for p in cell.split(";") if re.search(r"\w", p) and "not a part of" not in p]
write("states", "Megawatts of on-site power by state, a firm a block; never to be added across states or firms (MW)",
      ["firm", "state", "as_told", "mw", "sources_of_the_firm"], rows)

# 3.2 one plant, the delay that pays for it, counted as lost and as put off
_, t = table("One bare gas plant at USD 1.4 to 2.00 million a megawatt")
rows, asks = [], ""
for who, basis, lost, off, out_, src in t:
    asks = who or asks
    for way, cell in (("lost", lost), ("put off", off)):
        m = re.fullmatch(r"([^(]+) \(([^)]+)\)", cell)
        for case, part in (("the campuses' plans", m.group(1)), ("the dear case", m.group(2))):
            v = re.findall(r"\d[\d.]*", part.replace("eight", "8"))
            open_ = "or more" in part
            rows.append([asks, basis, way, case, v[0], "" if open_ else v[1], "years" if open_ else "months", "or more" if open_ else "", out_, src])
own = re.search(r"\*\*The owner with a contract\*\* counts years, not delay: ([\d.]+) to ([\d.]+) of .+?, and ([\d.]+) to ([\d.]+) with new cores", V3)
for lo, hi, note in ((own[1], own[2], ""), (own[3], own[4], "with new engine cores every five years")):
    rows.append(["Owner with a contract", "Solaris' own estimate of operating profit, 0.44 a year", "earned", "one megawatt of plant", lo, hi, "years", note, "interest, tax, and the machine's worth afterwards", "S73, S38, S112"])
write("three_sums", "One bare gas plant at USD 1.4 to 2.00 million a megawatt, and the delay (or, for an owner, the years) that pays for it, counted as time lost and as a contract put off in value today at 10 percent; all worked out in the report",
      ["who_asks", "what_is_counted", "way_of_counting", "case", "low", "high", "unit", "note", "left_out", "source"], rows)

# 3.3 a megawatt-hour, all in
_, t = table("A megawatt-hour, all in")
rows = []
for plant, before, mid, jan, inputs, src in t:
    for what, cell in (("before gas", before), ("with gas at July 2026's price or the year's mean", mid), ("with gas at January 2026's price", jan)):
        v = re.findall(r"\d[\d.]*", cell)
        if cell == "-" or not v:
            continue
        what = "gas alone, July 2026" if cell.startswith("gas adds") else ("delivered price, October 2026" if cell == mid else "delivered price, January 2026") if src == "T6" else what
        rows.append([clean(plant), what, v[0], v[1] if len(v) > 1 else v[0], inputs, src])
write("mwh", "What a megawatt-hour of on-site gas power costs, all in, for a load that runs at 100 (low) or 80 (high) percent all year, beside a fuel cell contract and what Texas industry pays (USD a megawatt-hour); worked out in the report but for the industry's price",
      ["plant", "what_is_in_it", "low", "high", "main_inputs", "source"], rows)

# 3.4 the three returns
_, t = table("Returns told on plants of the same kind")
rows = []
for what, rate, kind, terms, src in t:
    v = re.findall(r"\d[\d.]*", rate)
    lo, hi = (v[0], v[-1]) if v else ("", "")          # "mid to high teens" is the firm's own word; no number is put on it
    rows.append([what, lo, hi, rate, kind, terms, src])
write("returns", "Returns told on on-site gas plants (percent a year); different things and not one market's price for one thing",
      ["what_is_priced", "percent_low", "percent_high", "as_told", "what_it_is", "terms", "source"], rows)

# 8 the open problems
_, t = table("Seven problems, and what would argue against a company on each")
rows = []
for named, sold, firms, missing, need, against, src in t:
    m = re.match(r"\*\*(.+?)\.\*\* (.+)", named)
    rows.append([m.group(1), m.group(2), sold, firms, missing, need, against, src])
write("problems", "Seven problems around an on-site plant for which two to seven searches each on 24 December 2026 found no young firm selling the whole answer; established firms sell parts of most; the last two columns before the source are the report's readings, not advice",
      ["problem", "who_names_it", "sold_today", "young_firms_found", "what_is_missing", "a_new_firm_would_need", "no_company_in_it_if", "source"], rows)

# 4.2 what was promised, and what is told now
_, t = table("What was promised, and what the same firm says now")
write("promises", "On-site plants whose first promise and later word can both be read on their firms' own pages; not a fair sample",
      ["plant", "mw_as_told", "first_told", "told_now_or_done", "so_far", "source"], [[clean(c) for c in r] for r in t])

# annex G: what the text of each state's law allows
_, t = table("What the text of each state's law allows")
write("states_allow", "What the text of each state's law or rule says of a datacenter's own plant, a third party's plant and a plant without the grid; a reading, not legal advice",
      ["state", "its_own_plant", "a_third_partys_plant_beside_it", "with_no_tie_to_the_grid", "source"], t)
