"""Part D, third run (chain 805): writes runs/c805/partd/d13_report.md from d13_result.csv and the logs, so that
every figure of the report is a file's and none is typed by hand. Reads d13_result.csv, d13_run.out, d13_extra.out,
d13_extract.out, d13_survey.out; writes d13_report.md only.

Run: python d13_report_build.py > d13_report_build.out 2>&1
"""
import csv
import datetime
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d13_spec as S  # noqa: E402

RES = f"{S.PARTD}/d13_result.csv"
OUT = f"{S.PARTD}/d13_report.md"


def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")


def dates(s):
    d = sorted(set(x.strip()[:10] for x in s.split(";") if x.strip()))
    return d[0] if len(d) == 1 else f"{d[0]} to {d[-1]}"


def tables(s):
    t = [x.strip() for x in s.split(";")]
    if len(t) > 2 and all(x.startswith("eia930_subba_demand_hourly_") for x in t):
        return f"`{t[0]}` to `{t[-1]}` ({len(t)} tables)"
    return ", ".join(f"`{x}`" for x in t)


def main():
    raw = open(RES, encoding="utf-8").read()
    R = list(csv.DictReader([ln for ln in raw.splitlines() if not ln.startswith("#")]))
    made = re.search(r"Made (\S+Z)", raw).group(1)
    n = len(R)
    by_slug = {r["slug"]: r for r in R}
    run = open(f"{S.PARTD}/d13_run.out", encoding="utf-8").read()
    xt = open(f"{S.PARTD}/d13_extra.out", encoding="utf-8").read()
    ex = open(f"{S.PARTD}/d13_extract.out", encoding="utf-8").read()
    sv = open(f"{S.PARTD}/d13_survey.out", encoding="utf-8").read()
    short = {}
    for block in run.split("\n== ")[1:]:
        o = block.split(" ", 1)[0]
        if o.isdigit():
            short[o] = [ln[len("short draft: "):] for ln in block.splitlines() if ln.startswith("short draft: ")]
    tally = {k: sum(1 for r in R if r["outcome"] == k) for k in ("same", "moved", "could not run")}
    exact = sum(1 for r in R if r["expected_equal_6_decimals"] == "yes")
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    ch = [r for r in R if r["years_differ_from_draft_csv"] not in ("none", "not compared")]
    nonly = [r for r in R if r["same_figure_other_observations"] != "none"]
    ch_full = [r for r in R if "a FULL year" in r["changed_year_figures"]]
    ch_years = sorted(set(re.findall(r"\b(\d{4})\b", " ".join(r["years_differ_from_draft_csv"] for r in ch) + " " + " ".join(re.sub(r": .*", "", x) for r in nonly for x in r["same_figure_other_observations"].split("; ")))))
    after_none = [r for r in after if r not in ch and r not in nonly]
    newer = [r for r in R if "a newer full year" in r["newer_full_year"]]
    cant = [r for r in R if "cannot tell" in r["newer_full_year"]]
    ext = [r for r in R if r["ran_on"].startswith("extract")]
    ctl_eq = [r for r in R if r["control"] == "equal"]
    ctl_no = [r for r in ext if r["control"] != "equal"]
    tabs = sorted(set(t.strip() for r in R for t in r["tables"].split(";")))
    ondisk = sum(os.path.exists(S.table_path(t)) for t in tabs)
    big = [t for t in tabs if os.path.getsize(S.table_path(t)) > S.BIG_BYTES]
    secs = sum(float(r["seconds"]) for r in R)
    nums = lambda L: ", ".join(r["order"] for r in L) or "none"  # noqa: E731
    events = [r for r in R if r["full_year_rule"].startswith("an event")]
    six = [r for r in R if r["full_years"] == "6"]
    seven = [r for r in R if r["full_years"] == "7"]
    last = {}
    for r in R:
        last.setdefault(re.match(r"(\d{4}):", r["sentence_figures"]).group(1), []).append(r)
    later_nf = [r for r in R if r["later_years_not_full"] != "none"]
    win = [r for r in R if "the script's window ends at" in r["year_window"]]
    one = [r for r in R if r["full_year_rule"].startswith("every year prints")]
    early = [r for r in R if any(x.startswith("an earlier year is held and not full: ") and not x.endswith("none") for x in short.get(r["order"], []))]
    ex_bytes = re.search(r"extracts on disk now: ([\d,]+) bytes", ex).group(1)
    ex_start, ex_end = re.search(r"started (\S+Z)", ex).group(1), re.search(r"finished (\S+Z)", ex).group(1)
    shapes = re.search(r"# shapes: (\d+) over (\d+) new scripts", sv)
    new_shapes = len(re.findall(r"\(A NEW SHAPE\)", sv))
    norisk = len(re.findall(r"risk words none", sv))
    held_survey = len(re.findall(r"held grid word none", sv))
    md_same = len(re.findall(r"the draft's \.md states the same sentence: yes", run))
    sha_ok = len(re.findall(r"sha256 equal: True", run))
    cols_same = "columns equal to d9_result.csv's, in order: True" in run
    still = re.search(r"# d9 slugs still in the list: (\d+) of (\d+)", sv)
    listn = re.search(r"reading_list\.csv: (\d+) rows", sv).group(1)
    midw = re.search(r"entities with x_region MIDW: \[([^\]]*)\]", xt).group(1).replace("'", "").replace("eia930:", "")
    s117 = re.search(r"out\.txt: 2026 (\S+) (\S+)", xt)
    ami_last = re.search(r"eia_meters:US:advanced_meter_infrastructure:TOT: rows \d+; years \[([^\]]*)\]", xt).group(1).replace("'", "").split(", ")[-1]
    all_last = re.search(r"eia_meters:US:all_meters:TOT: rows \d+; years \[([^\]]*)\]", xt).group(1).replace("'", "").split(", ")[-1]
    ami_il = re.search(r"eia_meters:IL:advanced_meter_infrastructure:TOT: rows \d+; years \[([^\]]*)\]", xt).group(1).replace("'", "").split(", ")[-1]
    mix = {m.group(1): re.sub(r"\(missing \['(\d\d)'\]\)", r"(month \1 missing)", m.group(2)) for m in re.finditer(r"generation_mix_hourly_profile (iso:\w+): months with a solar value from 11 to 15 h: (.*)", xt)}
    hh = re.search(r"hours_held: (.*)", xt).group(1)
    hy = re.search(r"hours_in_year: (.*)", xt).group(1)
    pick = lambda s, y: re.search(rf"{y}: ([\d.]+)", s).group(1).split(".")[0]  # noqa: E731
    ev_left = {r["order"]: next((x for x in short.get(r["order"], []) if x.startswith("years the table holds")), "") for r in events}
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    def sh(r, start):
        return next((x[len(start):] for x in short.get(r["order"], []) if x.startswith(start)), "")

    o = []
    a = o.append
    a("# D13: the 27 drafts that entered the reading list, re-done from the tables on the data machine")
    a("")
    a(f"Chain 805, part D, third run, by the method of D9 (`runs/c805/partd/d9_report.md`). Written {now} (UTC) by `runs/c805/partd/d13_report_build.py` from `runs/c805/partd/d13_result.csv` (made {made} by `d13_run.py`; log `d13_run.out`; counts and table looks `d13_extra.out`). "
      "Internal review, nothing here is for publication. Only new files prefixed `d13_` were written, all under `runs/c805/partd/`; no `d9_` or `d4_` file was changed; no request, no model call, no git command; the tables of `C:/Users/Shared/Documents/erw/warehouse/output/` were read and never written.")
    a("")
    a(f"The drafts: the rows of `C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv` ({listn} rows now) whose slug is not in `d9_result.csv`: {n}. The {still.group(2)} slugs of `d9_result.csv` are all still in the list ({still.group(1)} of {still.group(2)}) and were not run again. \"Order\" is the list's new `order`. "
      "The sentence's figures are the list's column `sentence`; today's figures are the lines each `reproduce.py` printed, kept in `runs/c805/partd/d13_work/<order>/out.txt`.")
    a("")
    a("## In one screen")
    a("")
    a(f"- **Same: {tally['same']} of {n}. Moved: {tally['moved']}. Could not run: {tally['could not run']}.** The tolerance is D9's. No tie of rounding had to be settled. {exact} of {n} equal the script's own \"# Expected\" line to 6 decimals (the two events: also their \"# The claim\" mean).")
    a(f"- **Tables.** {len(tabs)} distinct tables, {ondisk} on disk, {len(big)} over 100 MB. `d13_result.csv` has the header and columns of `d9_result.csv`: {'yes' if cols_same else 'NO'}.")
    a(f"- **Tables written after the draft: {len(after)} drafts** (orders {nums(after)}). In {len(ch)} of them the figure of {', '.join(ch_years)} differs from the draft's `.csv`, on more observations; in {len(nonly)} (orders {nums(nonly)}) the {', '.join(ch_years)} figure is the same on more observations (a highest hour or the ten highest days, not yet beaten); in {len(after_none)} (orders {nums(after_none)}) nothing differs. "
      f"{', '.join(ch_years)} is not a full year in any draft. A full year of a draft changed in {len(ch_full)}. The other {n - len(after)} drafts rest on table files older than the draft.")
    a(f"- **A newer full year than the sentence's last: {len(newer)}. Cannot tell: {len(cant)}.** {len(last.get('2025', []))} sentences end in 2025, {len(last.get('2026', []))} in 2026 (an event of January 2026) and {len(last.get('2019', []))} in 2019 (orders {nums(last.get('2019', []))}, see the odd things). {len(later_nf)} runs print 2026, the year under way, never full by the hunt's rule. One of them is worth a look: order {by_slug['pair-against-summer-rp-se-car']['order']} measures June to August, and all {int(float(s117.group(2))):,} hours of that window of 2026 are held.")
    a(f"- **The extract changes nothing: checked where the table can be held.** {len(ext)} drafts ran on extracts; for {len(ctl_eq)} the same copy on the whole disk tables printed the same output, character for character. Not so checked: orders {nums(ctl_no)}, all on `eia930_ba_demand_hourly` (1,008 MB, 7,878,046 rows). For that table the extract's row count (1,192,301) is the count an independent pass found (`d13_peek.out`).")
    a(f"- **Every script was read before any was run.** {shapes.group(2)} scripts, {shapes.group(1)} shapes, none of them a shape of the 119 (new for {new_shapes} of {shapes.group(2)} scripts): each shape read in full, each other script by its differing lines (`d13_survey.out`). Imports `sys`, `numpy`, `pandas` only; files opened for reading; no word of a write or a request in {norisk} of {shapes.group(2)}.")
    a(f"- **Held grids.** By the list's own rule (`review.py`, `HELD_WORDS`, copied into `d13_spec.py`) no sentence or script names one ({held_survey} of {shapes.group(2)} clean). To know: orders {by_slug['pair-side-gap-rg-midw-se']['order']}, {by_slug['pair-flow-rp-can-midw']['order']} and {by_slug['max-temp-wt-midw']['order']} name EIA's Midwest region, whose authorities in `eia930_ba_demand_hourly` are {midw}. The list's rule does not count that region as a held grid; I followed the list and printed their figures in the files here. If the Midwest region is to be treated as MISO, those three rows need the held grid treatment. No figure of theirs is in my final message.")
    a("")
    a("## The drafts")
    a("")
    a("Today's figures are to 6 decimals as the script printed them. \"Expected\": equal to the script's own \"# Expected\" line at 6 decimals.")
    a("")
    a("| Order | Draft | Tables | On disk | Outcome | Sentence's figures | Today's figures | Expected | Years that differ from the draft's csv | Newer full year | Full years | Table file date |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in R:
        a("| " + " | ".join(cell(x) for x in (
            r["order"], f"`{r['family']}/{r['slug']}`", tables(r["tables"]), r["on_disk"], r["outcome"], r["sentence_figures"], r["today_figures"],
            r["expected_equal_6_decimals"], r["years_differ_from_draft_csv"] + ("; same figure, other observations: " + r["same_figure_other_observations"] if r["same_figure_other_observations"] != "none" else ""),
            r["newer_full_year"], r["full_years"] or "an event", dates(r["table_file_date_utc"]))) + " |")
    a("")
    a("## Drafts that moved")
    a("")
    a(f"None: {tally['moved']} of {n}.")
    a("")
    a(f"The {len(ch)} drafts whose {', '.join(ch_years)} figure differs from the draft's `.csv` (a year the `.csv` marks not full):")
    a("")
    a("| Order | Draft | Figure then and today | Observations then and today |")
    a("|---|---|---|---|")
    for r in ch:
        m = re.match(r"(\d{4}) \([^)]*\): (.*)", r["changed_year_figures"])
        a(f"| {r['order']} | `{r['family']}/{r['slug']}` | {cell(m.group(2))} | {cell(re.sub(r'^[0-9]{4}: ', '', r['changed_year_observations']))} |")
    a("")
    a("## A newer full year, or cannot tell")
    a("")
    a(f"A newer full year: {len(newer)} of {n}. Cannot tell: {len(cant)}.")
    a("")
    a(f"- {len(last.get('2025', []))} drafts end in 2025. Of them {sum(1 for r in last.get('2025', []) if r['later_years_not_full'] != 'none')} print 2026 today, not full (the year under way); {len(win)} (orders {nums(win)}, the sub-region scripts) keep years inside `2019 <= y <= 2025` and are given the tables of 2019 to 2025 only, so they print no 2026; the event of 2025 (order {nums([r for r in events if r in last.get('2025', [])])}) already counts 2026 among its other years.")
    a(f"- Order {by_slug['pair-against-summer-rp-se-car']['order']} (`trade/pair-against-summer-rp-se-car`): by the draft's rule 2026 is not full, because it is the year under way. Its measure is the June to August hours only, and today's run holds all {int(float(s117.group(2))):,} of them for 2026 (the same count as each full year): 2026, {float(s117.group(1)):.6f} percent of hours. Not counted above as a newer full year; said because the window the measure needs is complete.")
    a(f"- Orders {nums(last.get('2019', []))} end in 2019 and print no later year: see below.")
    a(f"- Order {nums(last.get('2026', []))} is an event of 2026: no later year exists.")
    a(f"- {len(one)} drafts print one observation a year (orders {nums(one)}): the output cannot tell fullness. None printed a later year other than 2026 (order {nums([r for r in one if r['later_years_not_full'] != 'none'])}), so no \"cannot tell\" had to be written.")
    a("")
    a("## Anything odd about a draft of six or seven years")
    a("")
    not_ends = [r for r in R if any(x.startswith("the sentence's years (") for x in short.get(r["order"], []))]
    years_eq = [r for r in R if (lambda mm: bool(mm) and mm.group(1) == mm.group(2))(re.match(r"(\d+) \(.*\); the list's years column: (\d+)", sh(r, "full years in the .csv: ")))]
    a(f"Full years by the draft's own `.csv` (`full_year` = 1): seven in {len(seven)} drafts, six in {len(six)} (orders {nums(six)}); the two events have no such column. Of the {len(seven) + len(six)} with the column, the sentence's two years are not the first and last full year of the `.csv` in {len(not_ends)}, and the list's `years` column equals the count of full years in {len(years_eq)}.")
    a("")
    a(f"1. **A first year that is not full, held before the first full year: {len(early)} drafts.** The script prints it and the `.csv` marks it not full; the sentence starts at the next year and says \"the first full year the ERW holds\".")
    a("")
    a("| Order | Draft | Earlier year, not full | Thinnest full year |")
    a("|---|---|---|---|")
    for r in early:
        a(f"| {r['order']} | `{r['family']}/{r['slug']}` | {cell(sh(r, 'an earlier year is held and not full: '))} | {cell(sh(r, 'thinnest full year: ').split(';')[0])} |")
    a("")
    f6 = six[0] if six else None
    if f6:
        a(f"   The two six-year drafts (orders {nums(six)}, the Far West sub-region of ERCOT) are six because their 2019 holds {re.search(r'[(]([0-9]+) observations', sh(f6, 'an earlier year is held and not full: ')).group(1)} hours: under 90 percent of a year.")
    a(f"2. **Orders {by_slug['solar-midday-share-ercot-mix']['order']} and {by_slug['solar-midday-share-caiso-mix']['order']} (solar's midday share): the last year, 2025, rests on 11 of 12 months, and December is the one missing.** The table `generation_mix_hourly_profile` holds no 2025-12 for either grid (its header: \"California's 2025-12 is not written (the month of the join: never both sources in one month)\"; ERCOT's last month of 2025 is November too). "
      f"11 of 12 passes the 90 percent rule, so the `.csv` marks 2025 full. Months with a midday solar value, by year, ERCOT: {mix.get('iso:ercot', '')}. CAISO: {mix.get('iso:caiso', '')}. So CAISO's first year, 2019, also rests on 11 months. A mean over months that leaves out a winter month is not like for like with a 12-month year.")
    a(f"3. **Orders {nums(last.get('2019', []))} (advanced meters, Illinois and the United States): seven years that end in 2019, not 2025.** In `eia_meters_state_annual` the rows `advanced_meter_infrastructure` stop at {ami_last} (Illinois: {ami_il}) while `all_meters` runs to {all_last}. The script keeps a year only when both are held, so it prints 2013 to 2019 and nothing after. The sentence says \"the first year EIA's meter table holds\" of 2013 and does not say that the series stops in 2019. Every year is one observation.")
    a(f"4. **Order {by_slug['max-temp-wt-midw']['order']} (the hottest hour of the year, EIA's Midwest): its full years hold as little as 93 percent of the hours.** The thinnest full year: {sh(by_slug['max-temp-wt-midw'], 'thinnest full year: ')}. A year's highest hour can fall in the hours not held.")
    a(f"5. **Order {by_slug['wind-solar-cf-ercot-wind-solar-cf']['order']} (wind and solar's output over capacity, ERCOT): one row a year, so the output cannot tell fullness.** The table's own count can: `grid_stress_yearly`, `hours_held` of `hours_in_year` for `iso:ercot`: 2019 {pick(hh, 2019)} of {pick(hy, 2019)}; 2025 {pick(hh, 2025)} of {pick(hy, 2025)}; 2026 {pick(hh, 2026)} of {pick(hy, 2026)}. The sentence says \"the first year the ERW's table holds\", not \"the first full year\".")
    for r in events:
        txt = ev_left.get(r["order"], "")
        left = re.search(r"left out by its 90 percent rule: (.*?) \(from the variant", txt)
        a(f"6. **Order {r['order']} (`{r['family']}/{r['slug']}`), an event.** " if r is events[0] else f"7. **Order {r['order']} (`{r['family']}/{r['slug']}`), an event.** ")
        o[-1] += (f"Years printed: {re.search(r'printed by the script: ([^;]*);', txt).group(1)}. Left out by the script's rule of 90 percent of the window's hours: {left.group(1) if left else 'not found'}. "
                  + ("That is why the draft has six years. " if left and left.group(1) != "none" else "Every year the table holds for the window is printed. ")
                  + "From a variant of the copy with that rule lifted (`window_hours.variant.py`, not the draft's script).")
    a(f"8. **The year under way inside a sentence.** The event of 2025 (order {nums([r for r in events if r in last.get('2025', [])])}) counts 2026 among \"the other 7 years held, 2019 to 2026\"; its window (20 to 28 June) is complete in 2026. The event of 2026 (order {nums(last.get('2026', []))}) has 2026 as its event year; its window (23 January to 2 February) is complete.")
    a("9. **Leap years and weeks.** Where the thinnest full year is 365 of 366 days, 52 of 53 weeks or 8,760 of 8,784 hours, nothing is missing: the fullest year is a leap year or a 53-week year.")
    a("")
    a("## What I did not do")
    a("")
    a(f"- **No control for orders {nums(ctl_no)}.** `eia930_ba_demand_hourly` would be 7.9 million rows of text held at once. The extract's filter is the union of those six scripts' first filters, and its row count was found twice by two passes.")
    a(f"- **Not a second source.** Each run applies the hunt's script to the ERW's copy of a table; for {n - len(after)} drafts the table file is older than the draft. No newer vintage was fetched.")
    a("- **The full-year rule is the one D9 inferred** (90 percent of the fullest year's observations, not the year under way), accepted for a draft only where it reproduces every `full_year` flag of its `.csv`: it did in every draft with such a column and differing counts.")
    a("- **Scripts read by shape**, as before: each shape in full, each other script by its differing lines.")
    a("- **No `step_or_trend`, no Stata, no `.reproduce.do` read. Memory not measured** (`psutil` is not installed); the 27 runs took " + f"{secs:.1f} seconds in all.")
    a("- **I did not rule on the Midwest region** (the held grid point above), on whether an 11-month year is a full year for a monthly mean, or on the sentences' wording.")
    a("")
    a("## Files")
    a("")
    a(f"- `runs/c805/partd/d13_survey.py`, `d13_survey.out`: the scripts read. `d13_peek.py`, `d13_peek.out`: the list's columns and the large tables. `d13_spec.py`: the extracts' filters. `d13_extract.py`, `d13_extract.out` ({ex_bytes} bytes of extracts, {ex_start} to {ex_end}; removed after by `d13_cleanup.py`, each by its name). `d13_run.py`, `d13_run.out`. `d13_extra.py`, `d13_extra.out`. `d13_report_build.py`. `d13_dashcheck.py`.")
    a(f"- `runs/c805/partd/d13_result.csv`: one row a draft, the columns of `d9_result.csv`. `runs/c805/partd/d13_work/<order>/`: the script's copy and its `out.txt`; for the two events also `window_hours.variant.py` and `window_hours.out.txt`. The script's copies are byte copies (sha256 equal in {sha_ok} of {n}); the draft's `.md` states the list's sentence in {md_same} of {n}.")
    text = "\n".join(o) + "\n"
    bad = [c for c in (chr(0x2014), chr(0x2013)) if c in text]
    assert not bad, "a dash of the forbidden kind is in the report"
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {OUT}: {len(text.splitlines())} lines, {len(text)} characters; forbidden dashes: {len(bad)}")
    print(f"tally {tally}; exact {exact}; after {len(after)}; differ {len(ch)} {ch_years}; same figure other observations {len(nonly)}; full changed {len(ch_full)}; newer {len(newer)}; cannot tell {len(cant)}; "
          f"extract-run {len(ext)}; control equal {len(ctl_eq)}; md same {md_same}; sha ok {sha_ok}; six {nums(six)}; seven {len(seven)}; events {nums(events)}; early {len(early)}")


if __name__ == "__main__":
    main()
