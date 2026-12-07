"""Chain 805 (s14505, part D): docs/reviews/findings-next-2026-12-07.md of the part D worktree (erw-w2d), the review
file of the next findings for Samuel. Every number is read from a file: the tool's two CSV files, the draft audit's
inventory, each draft's yearly CSV, the shortlist's order and the reading list's run on today's tables (d9_result.csv).
"""
import csv
import io
import re
import sys

R = "C:/Users/Shared/Documents/erw-w2d/"
W = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
sys.path.insert(0, R + "warehouse/analysis/findings/deep")
import review  # noqa: E402

GH = "https://github.com/SamuelEnrique/erw/blob/main/"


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
    return ", ".join(f"{a}: {num(v)}" for a, v, _ in keep), len(full) > 12


allrows = table(R + "docs/reviews/findings-next-2026-12-07/all_drafts.csv")
listed = table(R + "docs/reviews/findings-next-2026-12-07/reading_list.csv")
inv = {r["slug"]: r for r in csv.DictReader(io.open(R + "docs/reviews/findings-audit-2026-11-19/inventory.csv", encoding="utf-8", newline=""))}
d9 = {r["slug"]: r for r in table(W + "d9_result.csv")}
short = io.open(R + "docs/reviews/findings-shortlist-2026-11-19.md", encoding="utf-8").read()
rank = {}
for m in re.finditer(r"^### (\d+)\. (.*)$", short, re.M):
    seg = short[m.end(): m.end() + 3000]
    s = re.search(r"docs/findings/[a-z_0-9]+/([a-z0-9-]+)\.png", seg)
    if s:
        rank.setdefault(s.group(1), int(m.group(1)))
assert len(rank) == 40, len(rank)
assert len(listed) == len(d9) == 119, (len(listed), len(d9))

forty = [r for r in allrows if r["in_forty"] == "yes"]
rest = [r for r in allrows if r["in_forty"] == "no"]
clean40 = [r for r in forty if not r["flags"]]
clean = [r for r in rest if not r["flags"]]
c = {}
for key in review.FLAGS:
    c[key] = (sum(1 for r in forty if key in r["flags"].split(";")), sum(1 for r in rest if key in r["flags"].split(";")))
out_same = sum(1 for r in listed if d9[r["slug"]]["outcome"] == "same")
out_moved = [r for r in listed if d9[r["slug"]]["outcome"] == "moved"]
out_not = [r for r in listed if d9[r["slug"]]["outcome"] not in ("same", "moved")]
cannot = [r for r in listed if d9[r["slug"]]["newer_full_year"].startswith("cannot tell")]
newer = [r for r in listed if d9[r["slug"]]["newer_full_year"] not in ("", "none") and r not in cannot]
groups = {g: [r for r in listed if r["known"] == g] for g in ("new as far as found", "known in part", "known")}
n_new = sum(1 for r in listed if d9[r["slug"]]["table_written_after_draft"] == "yes")
n_old = len(listed) - n_new
assert all(d9[r["slug"]]["years_differ_from_draft_csv"] in ("none", "changed: 2026") for r in listed)
one_obs = sum(1 for r in listed if r["one_observation_a_year"] == "yes")
p001 = sum(1 for r in listed if float(r["p_trend"]) < 0.001)

L = []
A = L.append
A("# The next findings to read: the hunt's drafts outside the forty (7 December 2026)")
A("")
A("Written by chain 805 (session 14505, part D) on lab-desktop, 7 December 2026 UTC, for Samuel. Nothing here is approved, posted or sent: each line is a draft of the findings hunt until Samuel approves it at `/internal/findings`, having run its Stata file himself (the ruling of 12 October 2026). The order is the hunt's own reading order (`warehouse/analysis/findings/deep/rank.py`: consequence, novelty, strength), not a judgement of which finding is better. No table was written, no page a reviewer sees was touched, no model was asked.")
A("")
A("## In one screen")
A("")
A(f"- **What was done.** The audit of 26 November ([`analysis-model-audit-2026-11-26.md`]({GH}docs/reviews/analysis-model-audit-2026-11-26.md)) found what the hunt's five tests let through. Its findings are now checks that a script runs over every draft's own yearly file: `warehouse/analysis/findings/deep/review.py` (branch `wip/c805-partd`, tests `tests/test_session14505_review.py`). A flag names what to look at before a sentence is used. It does not say the figure is wrong, and a draft with no flag is not approved.")
A(f"- **The counts.** {len(allrows)} drafts in `docs/findings`. Of the sheet's forty, {len(clean40)} carry no flag and {len(forty) - len(clean40)} carry at least one. Of the other {len(rest)}, {len(clean)} carry no flag; at two regions a candidate (the builder's own rule) that is the list below: **{len(listed)} drafts**.")
A(f"- **Against today's tables.** Each of the {len(listed)} was run again from the tables on the data machine with its own `reproduce.py`: {out_same} give the sentence's figures at the sentence's decimals, {len(out_moved)} moved, {len(out_not)} could not be run. {len(newer)} have a newer full year in today's table than the sentence uses" + (f"; for {len(cannot)} (the drafts of the interconnection queue table, whose scripts stop at 2024 while the table now holds requests through 2025) the script's output cannot say" if cannot else "") + f". The run is weaker than it sounds: for {n_old} of the {len(listed)} the table's file is older than the draft, so nothing could have moved; in the other {n_new} the only year that differs from the draft's file is 2026, still filling. (`runs/c805/partd/d9_result.csv` on the data machine; copied to `findings-next-2026-12-07/working/`.)")
A(f"- **Already printed by a publisher?** By the draft audit of 19 November: {len(groups['new as far as found'])} of the {len(listed)} were not found printed anywhere (\"new as far as found\"), {len(groups['known in part'])} are known in part, {len(groups['known'])} are known. The list is given in those three groups.")
A(f"- **What the list is not.** It is not a test against chance. The hunt of 19 November tested 2,140 claims with the five tests and 1,360 passed (63.6 percent); it kept one draft for every 7.3 claims tested (the audit's data request 1, answered in [`analysis-model-audit-2026-12-07-open-items.md`]({GH}docs/reviews/analysis-model-audit-2026-12-07-open-items.md)). A straight line's p under 0.05, the one check here that asks about the years between, is passed by 58 percent of series that only wander (the audit's finding 1). {p001} of the {len(listed)} have a p under 0.001. And a rerun is the hunt's own script on the ERW's own copy of a table: not a second source.")
A("")
A("## The checks")
A("")
A("Each is a pure function of the draft's yearly file (the full years from the claim's first to its last), its candidate and its words. The thresholds are named constants at the top of `review.py`.")
A("")
A("| Flag | What it is | Of the forty | Of the other 509 |")
A("|---|---|---:|---:|")
names = {"audit": "Draft audit", "license": "License", "held_grid": "Held grid", "battery": "Battery or storage word", "no_claim": "Yearly file", "short": "Few years",
         "step": "A step", "spike": "A year alone", "flat": "Typical move near zero", "gaps": "Years missing", "no_trend": "Years do not follow", "clock": "Clock hours", "net_load": "Net load"}
src = {"audit": "the audit of 19 November: not checked, held, or withdrawn", "license": "the inventory's license column", "held_grid": "finding 2; EIA's rows for New York and New England count",
       "battery": "the review's rule for what a reviewer sees; kept here for one list", "no_claim": "the claim's first or last year is not a full year of the file",
       "short": "finding 7: fewer than 8 full years", "step": "finding 6: `findings_common.step_or_trend`, the weekly hunt's own rule",
       "spike": "new: the moves into and out of one year are each over 3 typical moves and point opposite ways",
       "flat": "new: 40 percent or more of the yearly moves are zero, so the strength divides by almost nothing",
       "gaps": "new: a year inside the window is not a full year of the file", "no_trend": "new: `findings_common.trend_p` above 0.05; the two end years differ, the years between follow no line",
       "clock": "finding 4: a plain mean of clock hours", "net_load": "finding 3: the hours are chosen by demand less wind less solar"}
for key in review.FLAGS:
    A(f"| {names[key]} | {src[key]} | {c[key][0]} | {c[key][1]} |")
A("")
A(f"One more is a note and not a flag: {sum(1 for r in allrows if r['one_observation_a_year'] == 'yes')} drafts rest on one observation a year (a yearly table), where the test \"sample large enough\" cannot fail (finding 3, \"also\"); {one_obs} of the {len(listed)} listed are such.")
A("")
A("## What the checks say of the sheet's forty")
A("")
A(f"{len(clean40)} of the forty carry no flag. The other {len(forty) - len(clean40)}, by their number on the sheet ([`findings-shortlist-2026-11-19.md`]({GH}docs/reviews/findings-shortlist-2026-11-19.md)). A held grid's draft is named by its number only.")
A("")
A("| Sheet | Draft | Flags | Years | Straight line's p |")
A("|---:|---|---|---|---:|")
for r in sorted(forty, key=lambda r: rank[r["slug"]]):
    if not r["flags"]:
        continue
    fl = "; ".join(names[k].lower() for k in r["flags"].split(";"))
    held = "held_grid" in r["flags"].split(";") or "battery" in r["flags"].split(";")
    name = "(held grid or battery word: see the sheet)" if held else f"`{r['family']}/{r['slug']}`"
    yrs = f"{r['years']}, {r['first_year']} to {r['last_year']}" if r["years"] else "not read"
    p = "" if not r["p_trend"] else ("under 0.001" if float(r["p_trend"]) < 0.001 else f"{float(r['p_trend']):.3f}")
    A(f"| {rank[r['slug']]} | {name} | {fl} | {yrs} | {p} |")
A("")
A("All forty give their sentence's figures again from today's tables (40 of 40; the open-items file, item 3).")
A("")
A("## The list")
A("")
A("Each entry: the sentence as the draft holds it; the figure by year from the draft's own yearly file (every year when twelve or fewer, else the first, the years ending in 0 or 5, and the last); the table; the strength in typical yearly moves; the straight line's p; what today's table gives. The draft, its chart, its Stata and Python files are at `docs/findings/<family>/<slug>` with the endings `.md`, `.png`, `.reproduce.do` and `.reproduce.py`; the review is at `/internal/findings`, where each draft now carries the line \"Read again\" (branch `wip/c805-partd`, not landed).")
A("")


def today(r):
    d = d9[r["slug"]]
    t = "the sentence's figures again" if d["outcome"] == "same" else ("moved: today " + d["today_figures"] if d["outcome"] == "moved" else "could not be run")
    n = d["newer_full_year"]
    if n.startswith("cannot tell"):
        t += "; the table now holds 2025 and the script stops at 2024"
    elif n not in ("", "none"):
        t += f"; a newer full year in the table: {n}"
    return t


def entry(r):
    vals, cut = by_year(r)
    p = float(r["p_trend"])
    A(f"**{r['order']}. {inv[r['slug']]['title']}** (`{r['family']}/{r['slug']}`, `{r['draft_id']}`)")
    A("")
    A(f"- {r['sentence']}")
    A(f"- By year: {vals}.")
    one = "; one observation a year" if r["one_observation_a_year"] == "yes" else ""
    A(f"- Table `{r['tables'].replace(';', '`, `')}`; {r['years']} full years; {float(r['strength']):.1f} typical yearly moves; straight line's p {'under 0.001' if p < 0.001 else f'{p:.3f}'}{one}.")
    A(f"- Today's table: {today(r)}.")
    A("")


def rows(rs):
    A("| List | Draft | The sentence | Years | Moves | p | Today |")
    A("|---:|---|---|---:|---:|---:|---|")
    for r in rs:
        p = float(r["p_trend"])
        A(f"| {r['order']} | `{r['family']}/{r['slug']}` | {r['sentence']} | {r['years']} | {float(r['strength']):.1f} | {'under 0.001' if p < 0.001 else f'{p:.3f}'} | {today(r)} |")
    A("")


g = groups["new as far as found"]
A(f"### A. Not found printed by any publisher ({len(g)})")
A("")
A("\"New as far as found\" is the draft audit's verdict of 19 November (its part C): a search found no publisher printing the figure. It is a statement about a search, not about the world.")
A("")
for r in g:
    entry(r)
g = groups["known in part"]
FULL = 15
A(f"### B. Known in part ({len(g)})")
A("")
A(f"A publisher prints something near it (another cut, another year, a wider region). The first {FULL} in full, the other {len(g) - FULL} as rows.")
A("")
for r in g[:FULL]:
    entry(r)
rows(g[FULL:])
g = groups["known"]
A(f"### C. Known ({len(g)})")
A("")
A("A publisher prints the figure. Rows only; their use is as a check that the warehouse says what the publisher says.")
A("")
rows(g)
if out_moved or out_not or newer or cannot:
    A("## Where today's table differs from the draft")
    A("")
    for r in out_moved:
        A(f"- **Moved:** {r['order']}, `{r['family']}/{r['slug']}`: the sentence says {d9[r['slug']]['sentence_figures']}; today {d9[r['slug']]['today_figures']}.")
    for r in out_not:
        A(f"- **Could not be run:** {r['order']}, `{r['family']}/{r['slug']}`: {d9[r['slug']]['note']}.")
    for r in cannot:
        A(f"- **The table has moved on:** {r['order']}, `{r['family']}/{r['slug']}`: the sentence ends in {r['last_year']} and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output ({d9[r['slug']]['newer_full_year'].split('(')[0].replace('cannot tell: ', 'a variant with the window lifted gives ').strip()}).")
    for r in newer:
        A(f"- **A newer full year:** {r['order']}, `{r['family']}/{r['slug']}`: the sentence ends in {r['last_year']}; today's table holds {d9[r['slug']]['newer_full_year']}.")
    A("")
A("## What the checks do not do")
A("")
A("- **They do not test against chance.** See \"What the list is not\" above. No draft says how many claims were tried beside it; the count by family is in the open-items file.")
A("- **They do not read the table.** A check reads the draft's yearly file. A fault in how the year's figure was made from the table (a filter, a unit, a double count) passes every check here; the draft audit of 19 November read the scripts for that, once.")
A("- **They do not know the subject.** A series can pass every check and still be a definition at work, as finding 3 was. Two flags (clock hours, net load) name the two cases the audit found; a third of the same kind would not be caught.")
A("- **They do not find a second source.** \"Known\" and \"known in part\" are the draft audit's; nothing was searched on 7 December.")
A("- **The thresholds are choices.** Eight years, three typical moves, a p of 0.05, forty percent of moves at zero: each is one line of `review.py` and each moves the list.")
A("")
A("## For Samuel's ruling")
A("")
A("1. **Whether the flags stay beside each draft at `/internal/findings`.** Built on `wip/c805-partd` (one line a draft, hover for what was measured; it stops no approval). Default: not landed until you say; it touches the internal view only.")
A("2. **Whether a flag should stop Approve.** Today the draft audit's verdict does (not checked, withdrawn, held). Default: the new flags stop nothing.")
A(f"3. **The forty.** {len(forty) - len(clean40)} carry a flag, 12 of them the step the audit named. Default: the sheet stays as it is, with the flags shown.")
A("4. **The thresholds** named above. Default: as written.")
A("5. **Which of the list go to a Stata run.** The list is an order to read in. Default: none is sent anywhere.")
A("")
A("## Files")
A("")
A("- `warehouse/analysis/findings/deep/review.py`: the checks and the two lists. `tests/test_session14505_review.py`: 18 tests. `site/scripts/test-findings-review-render.mjs`: 20 checks.")
A("- `docs/reviews/findings-next-2026-12-07/all_drafts.csv`: all 549 drafts, one row each, with every measure and flag (a held grid's row repeats no sentence and no figure).")
A("- `docs/reviews/findings-next-2026-12-07/reading_list.csv`: the list above, one row each.")
A("- `docs/reviews/findings-next-2026-12-07/consequence_2026-11-19.csv`: the consequence each draft of 19 November was given, copied from its card on the data machine.")
A("- `docs/reviews/findings-next-2026-12-07/working/`: the working papers and scripts of 7 December (each number's script and output).")
A("- `site/data/findings_review.json`: what the internal page draws; no sentence and no figure in it.")
text = "\n".join(L) + "\n"
assert chr(0x2014) not in text and chr(0x2013) not in text, "a dash"
assert not review.HELD_WORDS.search(text.split("## The list")[1].split("## What the checks do not do")[0]), "a held grid's name in the list"
io.open(R + "docs/reviews/findings-next-2026-12-07.md", "w", encoding="utf-8", newline="\n").write(text)
print(f"written: {len(L)} lines; forty flagged {len(forty) - len(clean40)}; listed {len(listed)}; same {out_same}, moved {len(out_moved)}, not run {len(out_not)}, newer year {len(newer)}, cannot tell {len(cannot)}; groups {[len(v) for v in groups.values()]}; p under 0.001: {p001}")
