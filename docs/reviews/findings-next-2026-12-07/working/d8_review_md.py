"""Chain 805 (s14505, part D): docs/reviews/findings-next-2026-12-07.md of the part D worktree (erw-w2d), the review
file of the next findings for Samuel. Every number is read from a file: the tool's two CSV files, the draft audit's
inventory, each draft's own files (its yearly CSV, its limits line), the shortlist's order and the reading list's runs
on today's tables (d9_result.csv, d13_result_public.csv and d16_result.csv; the public copy of d13's result leaves
out the figures of three drafts on EIA's Midwest region). A draft that names a held grid's area is listed
by its name and place only: this file repeats no sentence and no figure of it.
"""
import csv
import io
import os
import re
import sys

R = "C:/Users/Shared/Documents/erw-w2d/"
W = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
sys.path.insert(0, R + "warehouse/analysis/findings/deep")
import review  # noqa: E402

GH = "https://github.com/SamuelEnrique/erw/blob/main/"
NL = chr(10)


def table(path):
    lines = io.open(path, encoding="utf-8", newline="").read().splitlines()
    k = 0
    while lines[k].startswith("#"):
        k += 1
    return list(csv.DictReader(lines[k:]))


def num(v):
    a = abs(v)
    if a >= 1000:
        return f"{v:,.0f}"
    if a >= 100:
        return f"{v:.1f}"
    if a >= 1:
        return f"{v:.2f}"
    return f"{v:.3g}"


def by_year(r):
    y = review.read_yearly(R + f"docs/findings/{r['family']}/{r['slug']}.csv")
    full = review.claim_years(y, int(r["first_year"]), int(r["last_year"]))
    if len(full) <= 12:
        keep = full
    else:
        keep = [f for i, f in enumerate(full) if i == 0 or i == len(full) - 1 or f[0] % 5 == 0]
    return ", ".join(f"{a}: {num(v)}" for a, v, _ in keep)


def limits(r):
    """The draft's own "Its limits." paragraph, or an empty string."""
    text = io.open(R + f"docs/findings/{r['family']}/{r['slug']}.md", encoding="utf-8").read()
    m = re.search(r"^\*\*Its limits\.\*\* (.+)$", text, re.M)
    return m.group(1).strip() if m else ""


allrows = table(R + "docs/reviews/findings-next-2026-12-07/all_drafts.csv")
listed = table(R + "docs/reviews/findings-next-2026-12-07/reading_list.csv")
inv = {r["slug"]: r for r in csv.DictReader(io.open(R + "docs/reviews/findings-audit-2026-11-19/inventory.csv", encoding="utf-8", newline=""))}
runs, run_files = {}, []
for name in ("d9_result.csv", "d13_result_public.csv", "d16_result.csv"):
    if os.path.exists(W + name):
        run_files.append(name)
        for r in table(W + name):
            runs.setdefault(r["slug"], r)
short = io.open(R + "docs/reviews/findings-shortlist-2026-11-19.md", encoding="utf-8").read()
rank = {}
for m in re.finditer(r"^### (\d+)\. (.*)$", short, re.M):
    seg = short[m.end(): m.end() + 3000]
    s = re.search(r"docs/findings/[a-z_0-9]+/([a-z0-9-]+)\.png", seg)
    if s:
        rank.setdefault(s.group(1), int(m.group(1)))
assert len(rank) == 40, len(rank)

has = lambda r, k: k in r["flags"].split(";")  # noqa: E731
noted = lambda r, k: k in r["notes"].split(";")  # noqa: E731
held = lambda r: noted(r, "held_area")  # noqa: E731
forty = [r for r in allrows if r["in_forty"] == "yes"]
rest = [r for r in allrows if r["in_forty"] == "no"]
clean40 = [r for r in forty if not r["flags"]]
clean = [r for r in rest if not r["flags"]]
c = review.counts([dict(r) for r in allrows])
nc = review.note_counts([dict(r) for r in allrows])
ln = {k: sum(1 for r in listed if noted(r, k)) for k in review.NOTES}
ran = [r for r in listed if r["slug"] in runs]
not_ran = [r for r in listed if r["slug"] not in runs]
out_same = [r for r in ran if runs[r["slug"]]["outcome"] == "same"]
out_moved = [r for r in ran if runs[r["slug"]]["outcome"] == "moved"]
out_not = [r for r in ran if runs[r["slug"]]["outcome"] not in ("same", "moved")]
cannot = [r for r in ran if runs[r["slug"]]["newer_full_year"].startswith("cannot tell")]
newer = [r for r in ran if runs[r["slug"]]["newer_full_year"] not in ("", "none") and r not in cannot]
n_new = sum(1 for r in ran if runs[r["slug"]]["table_written_after_draft"] == "yes")
n_old = len(ran) - n_new
full_changed = [r for r in ran if not re.fullmatch(r"none|changed: 2026", runs[r["slug"]]["years_differ_from_draft_csv"])]
groups = {g: [r for r in listed if r["known"] == g] for g in ("new as far as found", "known in part", "known")}
assert sum(len(v) for v in groups.values()) == len(listed), [len(v) for v in groups.values()]
p001 = sum(1 for r in listed if float(r["p_trend"]) < 0.001)
held_other = [r for r in listed if held(r) and "eia930" not in r["tables"]]
held_all = [r for r in allrows if held(r)]
held_by = {"EIA's tables alone": 0, "FERC Form 714's filed forecasts": 0, "the ERW's regional weather table": 0, "another table": 0}
for r in held_all:
    ts = r["tables"].split(";")
    if all(t.startswith("eia930") for t in ts):
        held_by["EIA's tables alone"] += 1
    elif any("ferc714" in t for t in ts):
        held_by["FERC Form 714's filed forecasts"] += 1
    elif any("region_weather" in t for t in ts):
        held_by["the ERW's regional weather table"] += 1
    else:
        held_by["another table"] += 1
assert sum(held_by.values()) == len(held_all)
held_split = ", ".join(f"{v} on {k}" for k, v in held_by.items() if v)
held_other = [r for r in listed if held(r) and not all(t.startswith("eia930") for t in r["tables"].split(";"))]
unranked = [r for r in listed if r["rank_sum"] == ""]
mixed = {}
for r in allrows:
    if r["known"]:
        mixed.setdefault(r["candidate"], set()).add(r["known"])
mixed_listed = sorted({r["candidate"] for r in groups["new as far as found"] if len(mixed.get(r["candidate"], ())) > 1})

L = []
A = L.append
A("# The next findings to read: the hunt's drafts outside the forty (7 December 2026)")
A("")
A("Written by chain 805 (session 14505, part D) on lab-desktop, 7 December 2026 UTC, for Samuel. Nothing here is approved, posted or sent: each line is a draft of the findings hunt until Samuel approves it at `/internal/findings`, having run its Stata file himself (the ruling of 12 October 2026). The order is the hunt's own reading order (`warehouse/analysis/findings/deep/rank.py`: consequence, novelty, strength), not a judgement of which finding is better. No table was written, no page a reviewer sees was touched, no model was asked.")
A("")
A("## In one screen")
A("")
A(f"- **What was done.** The audit of 26 November ([`analysis-model-audit-2026-11-26.md`]({GH}docs/reviews/analysis-model-audit-2026-11-26.md)) found what the hunt's five tests let through. Its findings are now checks that a script runs over every draft's own yearly file: `warehouse/analysis/findings/deep/review.py` (branch `wip/c805-partd`, tests `tests/test_session14505_review.py`). A flag names what to look at before a sentence is used. It does not say the figure is wrong, it changes no draft's state, and a draft with no flag is not approved.")
A(f"- **Your rulings of 29 November and your answers of 30 November hold here** ([`rulings-decided-2026-11-29.md`]({GH}docs/reviews/rulings-decided-2026-11-29.md), Automated Analysis; [`for-samuel-2026-11-30.md`]({GH}docs/reviews/for-samuel-2026-11-30.md), answer 4). No floor of eight years: a draft of fewer than eight full years is on the list with a note, {ln['short']} of them. Tight hours stay by net load: the flag says how the hours are chosen and asks nothing. The test against chance was left: no check here is one. A draft that names a held grid's area carries a note and is on the list ({ln['held_area']} of them): EIA's own figures for New York, New England and the Midwest are public by your answer 4, and {len(held_other)} of the listed {'rests' if len(held_other) == 1 else 'rest'} on a table that is not EIA's ({', '.join(sorted({'`' + t + '`' for r in held_other for t in r['tables'].split(';') if not t.startswith('eia930')}))}), which no answer names. Each is listed by name with its count of years, its strength and its p; this file repeats no sentence and no yearly value of one. The statistics block you ruled in (the step-or-trend shape and the hunt's count of claims on each deep draft's card) is the lasting place for the shape; on 7 December no card of the 549 held it (the open-items file, item 8), so the same rule is read here from each draft's yearly file.")
A(f"- **The counts.** {len(allrows)} drafts in `docs/findings`. Of the sheet's forty, {len(clean40)} carry no flag and {len(forty) - len(clean40)} carry at least one. Of the other {len(rest)}, {len(clean)} carry no flag; at two regions a candidate (the builder's own rule) that is the list below: **{len(listed)} drafts**.")
t = "- **Against today's tables.** " + (f"All {len(listed)}" if not not_ran else f"{len(ran)} of the {len(listed)}") + f" were run again from the tables on the data machine, each with its own `reproduce.py`: {len(out_same)} give the sentence's figures at the sentence's decimals (one of them by a rule added for a rounding tie), {len(out_moved) or 'none'} moved, {len(out_not) or 'none'} could not be run."
if not_ran:
    t += f" The other {len(not_ran)} have not been run again yet."
t += f" {len(newer) or 'None'} " + ("has" if len(newer) <= 1 else "have") + " a newer full year in today's table than the sentence uses" + (f"; for {len(cannot)} (drafts of the interconnection queue table, whose scripts stop at 2024 while the table now holds requests through 2025) the script's output cannot say" if cannot else "")
t += f". The run is weaker than it sounds: for {n_old} of the {len(ran)} the table's file is older than the draft, so nothing could have moved; in the other {n_new} " + ("no full year changed" if not full_changed else f"a full year changed in {len(full_changed)}") + ". (`findings-next-2026-12-07/working/`: " + ", ".join(f"`{n}`" for n in run_files) + ".)"
A(t)
A(f"- **Already printed by a publisher?** By the draft audit's search of 19 November: {len(groups['new as far as found'])} of the {len(listed)} were not found printed (\"new as far as found\"), {len(groups['known in part'])} are known in part, {len(groups['known'])} are known. The list is given in those three groups. The verdict is of a search, region by region: one candidate can be \"new\" in one state and \"known\" in the next.")
A(f"- **What the list is not.** It is not a test against chance. The hunt of 19 November tested 2,277 claims over 26 families and 1,418 passed (`whole_hunt.py --chain 502`, the count your ruling put on the cards); among the 23 families tested by the five tests, 2,140 were tested and 1,360 passed, 63.6 percent (the open-items file, item 1). A straight line's p under 0.05, the nearest thing here to a test, is passed by 58 percent of random walks of 11 years (the audit's finding 1); the list's drafts run from {min(int(r['years']) for r in listed)} to {max(int(r['years']) for r in listed)} years. {p001} of the {len(listed)} have a p under 0.001. And a rerun is the hunt's own script on the ERW's own copy of a table: not a second source.")
A("")
A("## The checks")
A("")
A("Each is a pure function of the draft's yearly file (the full years from the claim's first to its last), its candidate and its words. The thresholds are named constants at the top of `review.py`. A draft with any flag is left off the list below and stays a draft on the review page, as it was.")
A("")
A("| Flag | What it is | Of the forty | Of the other 509 |")
A("|---|---|---:|---:|")
names = {"audit": "Draft audit", "license": "License", "battery": "Battery or storage word", "no_claim": "Yearly file", "event": "An event study",
         "step": "A step", "spike": "A year alone", "flat": "Typical move near zero", "gaps": "Years missing", "no_trend": "Years do not follow", "clock": "Clock hours", "net_load": "Net load"}
src = {"audit": "the audit of 19 November: not checked, held, or withdrawn", "license": "the inventory's license column: a table that needs a license or is internal",
       "battery": "this chain's rule for what a reviewer is shown, kept here by my choice; no ruling takes these drafts off a list of yours (for your ruling, 3)",
       "no_claim": "the claim's first or last year is not a full year of the file",
       "event": "one event against other years, not a yearly series: no check of a trend reads it, so it is neither passed nor failed here",
       "step": "finding 6: `findings_common.step_or_trend`, the weekly hunt's own rule and the statistics block's",
       "spike": "new: the moves into and out of one year are each over 3 typical moves and point opposite ways",
       "flat": "new: 40 percent or more of the yearly moves are zero, so the strength divides by almost nothing",
       "gaps": "new: a year inside the window is not a full year of the file", "no_trend": "new: `findings_common.trend_p` above 0.05; the two end years differ, the years between follow no line",
       "clock": "finding 4: a plain mean of clock hours. The measure is a circular mean since 29 November; the stored draft moves when the hunt next runs",
       "net_load": "finding 3: the hours are chosen by demand less wind less solar, as the method note defines them (ruled 29 November to stay so)"}
assert set(names) == set(review.FLAGS) == set(src), set(review.FLAGS) ^ set(names)
for key in review.FLAGS:
    A(f"| {names[key]} | {src[key]} | {c[key][0]} | {c[key][1]} |")
A("")
A("Four notes stand beside a draft and keep none off the list:")
A("")
A("| Note | What it is | Of the forty | Of the other 509 | Of the list |")
A("|---|---|---:|---:|---:|")
nsrc = {"short": ("Under eight years", "finding 7's count. Not a floor: \"A floor of eight years? No\" (ruled 29 November)"),
        "one_a_year": ("One observation a year", "a yearly table, where the test \"sample large enough\" cannot fail (finding 3, \"also\")"),
        "held_area": ("A held grid's area", f"the words name a held grid, or the region of one (New York, New England, the Midwest, Central) on EIA's tables or the regional weather table. Of the {len(held_all)}: {held_split}. EIA's figures are public by your answer 4 of 30 November, which names the first three regions and no other publisher. Listed by name; no sentence and no yearly value repeated here"),
        "big_year": ("One year larger than the change", "one yearly move is larger than the whole change the sentence states")}
assert set(nsrc) == set(review.NOTES)
for key in review.NOTES:
    A(f"| {nsrc[key][0]} | {nsrc[key][1]} | {nc[key][0]} | {nc[key][1]} | {ln[key]} |")
A("")
A("## What the checks say of the sheet's forty")
A("")
A(f"{len(clean40)} of the forty carry no flag. The other {len(forty) - len(clean40)}, by their number on the sheet ([`findings-shortlist-2026-11-19.md`]({GH}docs/reviews/findings-shortlist-2026-11-19.md)). A draft with a battery or storage word is named by its number only.")
A("")
A("| Sheet | Draft | Flags | Years | Straight line's p |")
A("|---:|---|---|---|---:|")
for r in sorted(forty, key=lambda r: rank[r["slug"]]):
    if not r["flags"]:
        continue
    fl = "; ".join(names[k].lower() for k in r["flags"].split(";"))
    name = "(a battery or storage word: see the sheet)" if has(r, "battery") else f"`{r['family']}/{r['slug']}`"
    ev = has(r, "event")
    yrs = "not a yearly series" if ev else (f"{r['years']}, {r['first_year']} to {r['last_year']}" if r["years"] else "not read")
    p = "" if (ev or not r["p_trend"]) else ("under 0.001" if float(r["p_trend"]) < 0.001 else f"{float(r['p_trend']):.3f}")
    A(f"| {rank[r['slug']]} | {name} | {fl} | {yrs} | {p} |")
A("")
n40 = [str(rank[r["slug"]]) for r in sorted(forty, key=lambda r: rank[r["slug"]]) if held(r)]
A(f"Noted on the forty: under eight years on {nc['short'][0]} (the audit's nine); a held grid's area in EIA's rows on {nc['held_area'][0]} (drafts {' and '.join(n40)}, public by your answer 4); one year larger than the whole change on {nc['big_year'][0]}. All forty give their sentence's figures again from today's tables (40 of 40; the open-items file, item 3); draft 6 does so by its stored script, the plain mean the code no longer uses.")
A("")
A("## The list")
A("")
A("Each entry: the sentence as the draft holds it; the figure by year from the draft's own yearly file (every year when twelve or fewer, else the first, the years ending in 0 or 5, and the last); the draft's own limits; the table; the strength in typical yearly moves; the straight line's p; the notes; what today's table gives. The draft, its chart, its Stata and Python files are at `docs/findings/<family>/<slug>` with the endings `.md`, `.png`, `.reproduce.do` and `.reproduce.py`; the review is at `/internal/findings`, where each draft carries the line \"Read again\" on the branch `wip/c805-partd` (not landed).")
if unranked:
    A("")
    A(f"The last {len(unranked)} of the list ({unranked[0]['order']} to {unranked[-1]['order']}) have no consequence score on file, so they stand after the ranked drafts, by strength.")
A("")

def held_line(r):
    if "eia930" in r["tables"]:
        return "Its sentence and figures are in the draft: it names a held grid's area on EIA's rows (public by your answer 4 of 30 November); this file repeats none."
    return f"Its sentence and figures are in the draft: it names a held grid's area on `{r['tables'].replace(';', '`, `')}`, which is no grid's own figure and which no answer of yours names; this file repeats none."


def today(r):
    d = runs.get(r["slug"])
    if d is None:
        return "not run again yet"
    if d["outcome"] == "same":
        t = "the sentence's figures again"
    elif d["outcome"] == "moved":
        t = "moved" if held(r) else "moved: today " + d["today_figures"]
    else:
        t = "could not be run"
    n = d["newer_full_year"]
    if n.startswith("cannot tell"):
        t += "; the table now holds 2025 and the script stops at 2024"
    elif n not in ("", "none"):
        t += "; a newer full year in the table" + ("" if held(r) else f": {n}")
    return t


def note_words(r):
    w = []
    if noted(r, "short"):
        w.append("under eight years")
    if noted(r, "one_a_year"):
        w.append("one observation a year")
    if noted(r, "big_year"):
        w.append(f"the move into {r['largest_move_year']} is {float(r['largest_move_share']) * 100:.0f} percent of the whole change")
    if held(r):
        w.append("a held grid's area")
    return w


def pw(r):
    p = float(r["p_trend"])
    return "under 0.001" if p < 0.001 else f"{p:.3f}"


def entry(r):
    A(f"**{r['order']}. {inv[r['slug']]['title']}** (`{r['family']}/{r['slug']}`, `{r['draft_id']}`)")
    A("")
    if held(r):
        A(f"- {held_line(r)}")
    else:
        A(f"- {r['sentence']}")
        A(f"- By year: {by_year(r)}.")
        lim = limits(r)
        if lim:
            A(f"- Its limits, in the draft's words: {lim}")
    w = note_words(r)
    A(f"- Table `{r['tables'].replace(';', '`, `')}`; {r['years']} full years; {float(r['strength']):.1f} typical yearly moves; straight line's p {pw(r)}" + ("; noted: " + ", ".join(w) if w else "") + ".")
    A(f"- Today's table: {today(r)}.")
    A("")


def rows(rs):
    A("| List | Draft | The sentence | Years | Moves | p | Noted | Today |")
    A("|---:|---|---|---:|---:|---:|---|---|")
    for r in rs:
        sent = "(a held grid's area: see the draft)" if held(r) else r["sentence"].replace("|", "/")
        A(f"| {r['order']} | `{r['family']}/{r['slug']}` | {sent} | {r['years']} | {float(r['strength']):.1f} | {pw(r)} | {'; '.join(note_words(r))} | {today(r)} |")
    A("")


g = groups["new as far as found"]
A(f"### A. Not found printed, by the draft audit's search ({len(g)})")
A("")
t = "\"New as far as found\" is the draft audit's verdict of 19 November (its part C): its search found no publisher printing the figure. It is a statement about a search, not about the world"
if mixed_listed:
    t += f"; for {len(mixed_listed)} of the candidates below the same measure is \"known\" or \"known in part\" in another region"
A(t + ".")
A("")
for r in g:
    entry(r)
g = groups["known in part"]
FULL = 15
A(f"### B. Known in part ({len(g)})")
A("")
A(f"A publisher prints something near it (another cut, another year, a wider region). The first {min(FULL, len(g))} in full, the other {max(0, len(g) - FULL)} as rows.")
A("")
for r in g[:FULL]:
    entry(r)
if g[FULL:]:
    rows(g[FULL:])
g = groups["known"]
A(f"### C. Known ({len(g)})")
A("")
A("By the draft audit's search a publisher prints the figure. Rows only. No figure was compared with a publisher's on 7 December.")
A("")
rows(g)
if out_moved or out_not or newer or cannot:
    A("## Where today's table differs from the draft")
    A("")
    for r in out_moved:
        A(f"- **Moved:** {r['order']}, `{r['family']}/{r['slug']}`" + ("." if held(r) else f": the sentence says {runs[r['slug']]['sentence_figures']}; today {runs[r['slug']]['today_figures']}."))
    for r in out_not:
        A(f"- **Could not be run:** {r['order']}, `{r['family']}/{r['slug']}`: {runs[r['slug']]['note']}.")
    for r in cannot:
        A(f"- **The table has moved on:** {r['order']}, `{r['family']}/{r['slug']}`: the sentence ends in {r['last_year']} and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output ({runs[r['slug']]['newer_full_year'].split('(')[0].replace('cannot tell: ', 'a variant with the window lifted gives ').strip()}).")
    for r in newer:
        A(f"- **A newer full year:** {r['order']}, `{r['family']}/{r['slug']}`: the sentence ends in {r['last_year']}" + ("." if held(r) else f"; today's table holds {runs[r['slug']]['newer_full_year']}."))
    A("")
CARE = [
    (["wind-solar-cf-ercot-wind-solar-cf"],
     "divides by the installed capacity of `grid_stress_yearly`. The open-items file (item 2) found that capacity short for ERCOT's solar from 2020 on (output above 100 percent of it in up to 380 hours a year; no such hour for wind). A capacity that is short raises the later years' figure, so it would understate a fall, not make one; by how much was not tested."),
    (["request-size-us-type-wind-size"],
     "is a median of request sizes that stands at or within 1 MW of 200 MW in seven of the eight years from 2017 to 2024 (250 MW in 2023): the values sit at round sizes, the change the sentence states had happened by 2017, and the year the window ends in decides the figure. The table now holds 2025."),
    (["hosting-jobs-jobs518-ca"],
     "by the draft's own limit the industry's definition widened with the 2022 codes; 36 percent of the 2012 to 2023 change is the one move into 2023 (the cold read's count from the draft's file)."),
    (["solar-midday-share-ercot-mix", "solar-midday-share-caiso-mix"],
     "the sentence's last year, 2025, rests on 11 of 12 months: December 2025 is not in `generation_mix_hourly_profile` for either grid (found by the rerun)."),
    (["ami-share-ami-il", "ami-share-ami-us"],
     "the series ends in 2019 because the table's advanced meter rows stop there, while its all-meters rows run to 2024; the sentence does not say so, the draft's limits line does, and these two stand in section B's rows, where no limits are printed (found by the rerun)."),
    (["util-commercial-price-u861-13756-in", "util-commercial-price-u861-15500-wa"],
     "the measure is revenue over sales in nominal dollars, not a tariff; the title, \"What commercial customers pay\", says more than the measure."),
    (["months-by-region-pjm-lbnl-months", "sub-p99-pjm-sub-dom", "sub-night-share-pjm-sub-bc", "sub-night-share-pjm-sub-ce"],
     "name PJM or one of its zones (EIA's and LBNL's rows). PJM is not on the hunt's list of held grids, and the method note says PJM is drafted; it is on the site's list of grids a reviewer is not shown (`site/lib/reviewer.ts`). The sheet's draft 1 is of the same kind."),
    (["months-by-region-us-lbnl-months", "months-by-type-us-type-wind-months", "months-by-type-us-type-solar-months", "request-size-us-type-wind-size"],
     "are national medians over every region's requests in LBNL's table, the held grids' regions among them. No single grid's figure is in them."),
]
by_slug = {r["slug"]: r for r in listed}
care = [([by_slug[s] for s in slugs if s in by_slug], words) for slugs, words in CARE]
care = [(rs, words) for rs, words in care if rs]
if care:
    A("## Read with care: seen by a reader, not caught by a check")
    A("")
    A("None of these carries a flag, and each is on the list above. The reader went through section A as it stood before the drafts of under eight years entered; of the ten that entered it then, only those named below were read this way.")
    A("")
    for rs, words in care:
        A("- **" + ", ".join(r["order"] for r in rs) + "** (" + ", ".join(f"`{r['slug']}`" for r in rs) + "): " + words)
    A("")
A("## What the checks do not do")
A("")
A("- **They do not test against chance.** See \"What the list is not\" above. Which test against chance the hunt should carry was left open on 29 November; nothing here settles it.")
A("- **They do not read the table.** A check reads the draft's yearly file. A fault in how the year's figure was made from the table (a filter, a unit, a double count) passes every check here; the draft audit of 19 November read the scripts for that, once.")
A("- **They do not know the subject.** A series can pass every check and still be a definition at work, as finding 3 was, and as the section above shows for drafts on this list. Two flags (clock hours, net load) name the two cases the audit found; a third of the same kind would not be caught.")
A(f"- **They do not read an event study.** {c['event'][0] + c['event'][1]} drafts are one event against other years; they are neither passed nor failed here and are on no list of this file.")
A("- **They do not find a second source.** \"Known\" and \"known in part\" are the draft audit's; nothing was searched on 7 December.")
A("- **The thresholds are choices.** Three typical moves, a p of 0.05, forty percent of moves at zero: each is one line of `review.py` and each moves the list.")
A("")
A("## For Samuel's ruling")
A("")
A("1. **Whether the line \"Read again\" stays beside each draft at `/internal/findings`.** Built on `wip/c805-partd` (one line a draft, hover for what was measured; it stops no approval and changes no state). Default: not landed until you say; it touches the internal view only. Once the statistics block is written to the cards (the open-items file, item 8), the shape is said twice; the line's other flags and its notes are said nowhere else.")
A(f"2. **The forty.** {len(forty) - len(clean40)} carry a flag, 12 of them the step the audit named. Default: the sheet stays as it is, with the flags shown.")
A(f"3. **Drafts with a battery or storage word** ({c['battery'][0] + c['battery'][1]}). They are off this list by this chain's rule for what a reviewer is shown, which no ruling extends to a list of yours. Default: off, and counted above.")
A("4. **The three thresholds** named above. Default: as written.")
A("5. **Which of the list go to a Stata run.** The list is an order to read in. Default: none is sent anywhere.")
A("")
A("## Files")
A("")
A("- `warehouse/analysis/findings/deep/review.py`: the checks, the notes and the two lists. `tests/test_session14505_review.py`: 19 tests. `site/scripts/test-findings-review-render.mjs`: 25 checks.")
A("- `docs/reviews/findings-next-2026-12-07/all_drafts.csv`: all 549 drafts, one row each, with every measure, flag and note. A row on a licensed table, a held grid's area or a battery word repeats no sentence and no yearly value; its count of years, its strength and its p are kept.")
A("- `docs/reviews/findings-next-2026-12-07/reading_list.csv`: the list above, one row each.")
A("- `docs/reviews/findings-next-2026-12-07/consequence_2026-11-19.csv`: the consequence each draft of 19 November was given, copied from its card on the data machine.")
A("- `docs/reviews/findings-next-2026-12-07/working/`: the working papers and scripts of 7 December (each number's script and output), the two cold reads of this file among them (`d10_report.md`, `d17_report.md`).")
A("- `site/data/findings_review.json`: what the internal page draws; no sentence and no figure in it.")
text = NL.join(L) + NL
assert chr(0x2014) not in text and chr(0x2013) not in text, "a dash"
the_list = text.split("## The list")[1].split(NL + "## ")[0]
assert "### C. Known" in the_list
for r in listed:
    if held(r):
        assert r["sentence"] == review.NOT_REPEATED, r["slug"]
assert not review.BATTERY_WORDS.search(the_list), "a battery or storage word in the list"
for line in the_list.splitlines():
    if review.HELD_NAMES.search(line):
        assert "see the draft" in line or line.startswith("**") or "Its sentence and figures are in the draft" in line, line[:200]
io.open(R + "docs/reviews/findings-next-2026-12-07.md", "w", encoding="utf-8", newline=NL).write(text)
print(f"written: {len(L)} lines; forty flagged {len(forty) - len(clean40)}; listed {len(listed)}; ran {len(ran)}: same {len(out_same)}, moved {len(out_moved)}, not run {len(out_not)}, newer year {len(newer)}, cannot tell {len(cannot)}; not run again yet {len(not_ran)}; groups {[len(v) for v in groups.values()]}; p under 0.001: {p001}; notes on the list {ln}; unranked {len(unranked)}; mixed candidates {len(mixed_listed)}")
