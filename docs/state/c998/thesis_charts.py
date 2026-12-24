"""The data files a designer draws from, for the visuals of aipower_v4_after.md that charts.py does not cover.

Each file is read out of the report's own table, so its figures are the report's. Run after the report is built:
    python docs/state/c998/thesis_charts.py
"""
import csv, io, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "agent" / "aipower"
V4 = (A / "aipower_v4_after.md").read_text(encoding="utf-8")
PAIRS = (A / "funders4.md").read_text(encoding="utf-8")      # the investors in two companies, which version 4 leaves to the data file
V2 = (A / "aipower_v2.md").read_text(encoding="utf-8")      # only for the classes of ERCOT's study, which version 4 tells in a paragraph
SRC = json.loads((A / "sources4.json").read_text(encoding="utf-8"))
REFS = dict(re.findall(r"(?m)^- ([ST]\d+)\. (.+)$", V4))
DAY = "2026-12-24"


def table(caption, text=V4):
    """The rows of the table under a bold caption or an annex heading: a head, then lists of cells."""
    i = text.index(caption) if caption.startswith("|") else re.search(r"(?:\*\*|## Annex \w\. )" + re.escape(caption), text).start()
    rows = []
    for line in text[i:].split("\n")[0 if caption.startswith("|") else 1:]:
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


def write(word, what, head, rows, version="aipower_v4_after.md"):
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
IDS = (("Gas plant with pipelines", "S279, S273, S65"), ("Fuel cell plant", "S98"))
for plant, wait, lab in t:
    ids = next(v for k, v in IDS if plant.startswith(k))
    for against, cell, other in (("rent put off, 1.65 to 2.37 a year, in value today at 10 percent", wait, "S179, S191"), ("revenue of a seller of computing, CoreWeave's, 8.6 a year", lab, "S54")):
        for part, v in zip(("low", "high"), re.findall(r"[\d.]+", clean(cell))):
            rows.append(["months that pay for the plant", plant + "; " + part, against, v, "months", "1.34 to 1.46 MW of plant for each megawatt of computing, S220, S410", ids + ", " + other])
write("earns", "What one megawatt brings in a year, and the months of rent put off, or of a seller of computing's revenue, that pay for the dearer plants behind a megawatt of computing; all worked out in the report",
      ["measure", "who_or_plant", "set_against", "value", "unit", "basis", "source"], rows)

# annex G: the capital
_, t = table("Large deals of the year")
rows, kind = [], ""
for who, usd, day, note, src in t:
    if not usd:
        kind = clean(who)
        continue
    rows.append([kind, who, num(usd), "up to" if "up to" in usd else "", day, note, src])
write("capital", "Large deals of the year, a selection: where the capital went, 24 December 2025 to 24 December 2026 (USD million); equity, debt and orders are not to be added; rounds under 150 stand in the report's section 8",
      ["kind", "who", "usd_million", "qualifier", "date_2026", "from_whom_and_state", "source"], rows)

# annex B: the investors and their companies, one row a pair
rows = []
_, t = table("Investors in three or more of the companies here")
for inv, n, which, src in t:
    rows.append([inv, n, which, src])
pairs = [[c.strip() for c in l.strip().strip("|").split("|")] for l in PAIRS.split("\n") if re.match(r"\| [^|]+ \| \d+ \|", l)]
three = {p[0] for p in pairs if int(p[1]) >= 3}
assert three == {re.sub(r" and its arm .*", "", r[0]) for r in rows}, "annex B is not the investors' list"
assert all(int(p[1]) == int(r[1]) for r in rows for p in pairs if p[0] == re.sub(r" and its arm .*", "", r[0])), "a count of annex B is not the list's"
two = {}
for inv, n, firm, when, part, src, *_ in pairs:
    if n == "2":
        two.setdefault(inv, []).append((f"{firm}: {when}", src))
rows += [[inv, 2, "; ".join(w for w, _ in x), ", ".join(dict.fromkeys(s for _, s in x))] for inv, x in two.items()]
write("investors", "Investors named by a company or by themselves in two or more of the report's companies, any round; companies counted, not money",
      ["investor", "companies", "which_with_round", "source"], rows)

# 3.1 one plant, the delay that pays for it, counted as lost and as put off
_, t = table("Months of delay that pay for a bare gas plant")
rows, asks = [], ""
for who, basis, lost, off, out_, src in t:
    asks = who or asks
    for way, cell in (("the time is lost", lost), ("the contract only starts later", off)):
        v = re.findall(r"\d[\d.]*", cell.replace("eight", "8"))
        open_ = "or more" in cell
        rows.append([asks, basis, way, v[0], "" if open_ else v[1], "years" if open_ else "months", "or more" if open_ else "", out_, src])
write("three_sums", "Months of delay that pay for a bare gas plant at USD 1.4 to 2.00 million a megawatt, from the day it would start, on the campuses' own plans; a contract that starts later is counted in today's value at 10 percent a year; the plant is worth nothing at the end; worked out in the report",
      ["who_asks", "what_the_delay_costs", "way_of_counting", "low", "high", "unit", "note", "left_out", "source"], rows)

# annex A: the same with a share of the plant's cost back
_, t = table("Months from the order until the grid at which rent pays for the plant")
rows = []
for share, *cells in t:
    pc = {"nothing": 0, "a fifth": 20, "half": 50, "four fifths": 80}.get(share) or num(share) or 0
    for case, cell in zip(("the campuses' plans", "the dear case, with spare machines"), cells):
        lo, hi = re.findall(r"\d+", cell)
        rows.append([pc, share, case, lo, hi, "S73, S38, S179, S191, S190" + (", S587" if pc == "37" else "")])
write("worth", "Months from the order until the grid arrives at which a landlord's earlier rent pays for a gas plant, by the share of its cost that comes back on that day; the shares are cases and not forecasts; worked out in the report",
      ["percent_of_cost_back", "as_told", "case", "months_low", "months_high", "source"], rows)

# 3.1 the same by how long the plant takes to build
_, t = table("Months from the order until rent covers a bare plant that is worth nothing at the end")
rows = [[build, whose, *re.findall(r"\d+", cell), src] for build, whose, cell, src in t]
write("build", "Months from the order until a landlord's earlier rent covers a bare gas plant that is worth nothing at the end, by how long the plant takes to build; worked out in the report",
      ["building_takes", "whose_time", "months_low", "months_high", "source"], rows)

# 3.2 what used machines have fetched
_, t = table("What such machines have fetched")
rows = []
for what, size, per, know, src in t:
    m = re.match(r"(?:over |about )?([\d,]+(?: to [\d,]+)?) MW, ([\d,.]+)$", size)
    lo, _, hi = clean(per).replace("at most ", "").partition(" to ")
    rows.append([what, m[1], m[2], lo, hi or lo, "asked" if "asked" in know else "at most" if "most" in per else "paid", know, src])
write("used", "What turbines, used, never fired or of an age the page leaves open, and working gas plants have fetched, or are offered at (USD million a megawatt); different things, sold in different years; worked out in the report from sum and size",
      ["what_was_sold", "mw", "usd_million", "usd_million_per_mw_low", "usd_million_per_mw_high", "kind", "what_to_know", "source"], rows)

# 3.3 a megawatt-hour, all in
_, t = table("A megawatt-hour for a load that runs all year")
rows = []
for plant, before, mid, jan, inputs, src in t:
    for what, cell in (("before gas", before), ("with gas at July 2026's price or the year's mean", mid), ("with gas at January 2026's price", jan)):
        v = re.findall(r"\d[\d.]*", cell)
        if cell == "-" or not v:
            continue
        what = "gas alone, July 2026" if cell.startswith("gas adds") else ("delivered price, October 2026" if cell == mid else "delivered price, January 2026") if src == "T6" else what
        rows.append([clean(plant), what, v[0], v[1] if len(v) > 1 else v[0], inputs, src])
write("mwh", "What a megawatt-hour of on-site gas power costs, all in, for a load that runs at 100 (low) or 80 (high) percent all year, beside two signed contracts and what Texas industry pays (USD a megawatt-hour); worked out in the report but for the industry's price",
      ["plant", "what_is_in_it", "low", "high", "what_it_is", "source"], rows)

# 3.4 the three returns
_, t = table("Returns on plants of this kind")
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

# annex E: what the text of each state's law allows
_, t = table("What the text of each state's law allows")
write("states_allow", "What the text of each state's law or rule says of a datacenter's own plant, a third party's plant and a plant without the grid; a reading, not legal advice",
      ["state", "its_own_plant", "a_third_partys_plant_beside_it", "with_no_tie_to_the_grid", "source"], t)

# 2 what runs, is being built and is planned
_, t = table("A selection: what runs")
rows = []
for site, mw, machine, state, word, src in t:
    group = "runs" if re.search(r"\bruns?\b|\bran\b|available|powers it", state) else "in place, as backup" if "in place" in state else "being built" if "being built" in state else "planned"
    rows.append([group, site, num(mw) if re.match(r"(about )?[\d,]", mw) and "machines" not in mw and " and " not in mw else "", mw, machine, state, word, src])
write("running", "On-site power for datacenters, a selection: what is shown running, and some of what is being built and planned, and by whose word; runs means that a page says the plant gives a site power, as its main supply or beside the grid; megawatts in different states are not to be added, and other plants may run",
      ["group", "site", "mw", "mw_as_told", "machine", "state", "by_whose_word", "source"], rows)

# 4 the lease clauses
_, t = table("What nine companies' filings say of a late utility")
write("clauses", "What the filings of nine companies say happens when a datacenter is late because the utility is; a reading, not legal advice, and no sample of all leases",
      ["parties", "if_the_utility_is_late", "what_is_owed_or_allowed", "source"], t)

# 6.1 orders and whole plants
_, t = table("Signed orders and whole plants, and when they run")
write("orders", "Signed orders and whole plants for on-site power, and when they are to run, by the word of maker, seller or owner",
      ["order", "mw", "ordered_or_told", "delivered", "fully_running", "source"], t)

# 8 the startups by how far each has got
_, t = table("| Company | What it sells")
rows, rung = [], ""
for name, sells, cust, last, stands, ask in t:
    if not sells:
        rung = clean(name).split(":")[0]
        continue
    m = re.match(r"(.+?) \[(.+)\]$", name)
    rows.append([rung, m[1], sells, cust, last, stands, ask, m[2]])
write("startups", "The report's 34 startups by how far each has got by its own pages; an order of progress and not of merit",
      ["how_far", "company", "what_it_sells", "customer_it_names", "last_round_usd", "where_it_stands", "a_hard_question", "source"], rows)

# version 3's file of waits is no longer drawn from the report; a row whose page stands on a host closed by its terms leaves it
from closed import shut
p = HERE / "charts" / "aipower_2026_waits.csv"
lines = p.read_text(encoding="utf-8").split("\n")
gone = {m[1] for l in lines if (m := re.match(r"# (S\d+): (\S+)", l)) and shut(m[2])}
kept = [l for l in lines if not (re.match(r"# (S\d+): ", l) and l[2:].split(":")[0] in gone) and not (l[:1] != "#" and set(re.findall(r"\bS\d+\b", l)) & gone)]
if gone:
    p.write_text("\n".join(kept), encoding="utf-8", newline="\n")
    print(p.name, len(lines) - len(kept), "lines taken out")
