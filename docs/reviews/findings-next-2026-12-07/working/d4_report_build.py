"""Part D, item D4 (chain 805): writes runs/c805/partd/d4_report.md from d4_result.csv, so that every figure of the
report's tables is the result file's and none is typed by hand. Reads d4_result.csv and d4_extract.out; writes
d4_report.md only.

Run: python d4_report_build.py > d4_report_build.out 2>&1
"""
import csv
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_spec as S  # noqa: E402

RES = f"{S.PARTD}/d4_result.csv"
OUT = f"{S.PARTD}/d4_report.md"


def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")


def dates(s):
    d = sorted(x.strip() for x in s.split(";") if x.strip())
    if len(d) == 1:
        return d[0].replace("T", " ").replace("Z", "")
    return f"{d[0][:10]} to {d[-1][:10]} ({len(d)} files)"


def tables(s):
    t = [x.strip() for x in s.split(";")]
    if len(t) == 7 and t[0].startswith("eia930_subba_demand_hourly_"):
        return "`eia930_subba_demand_hourly_2019` to `_2025` (7 files)"
    return ", ".join(f"`{x}`" for x in t)


def main():
    lines = [ln for ln in open(RES, encoding="utf-8").read().splitlines() if not ln.startswith("#")]
    R = list(csv.DictReader(lines))
    made = re.search(r"Made (\S+Z)", open(RES, encoding="utf-8").read()).group(1)
    n = len(R)
    tally = {k: sum(1 for r in R if r["outcome"] == k) for k in ("same", "moved", "could not run")}
    exact = sum(1 for r in R if r["equal_to_expected_6_decimals"] == "yes")
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    before = [r for r in R if r["table_written_after_draft"] == "no"]
    ch = [r for r in R if r["years_changed"] not in ("", "none")]
    ch_years = sorted(set(y.strip() for r in ch for y in r["years_changed"].split(";")))
    after_same = [r for r in after if r["years_changed"] in ("", "none")]
    held = [r for r in R if r["held_grid"] != "no"]
    yearly = [r for r in R if r["full_years"] not in ("", "0")]
    steps = [r for r in R if r["step_or_trend"].startswith("step")]
    under8 = [r for r in yearly if int(r["full_years"]) < 8]
    seven = [r for r in under8 if int(r["full_years"]) == 7]
    six = [r for r in under8 if int(r["full_years"]) == 6]
    two = sum(1 for r in R if r["compares"].startswith("two single years"))
    ev = sum(1 for r in R if r["compares"].startswith("one event year"))
    su = sum(1 for r in R if r["compares"].startswith("a summary"))
    tabs = sorted(set(t.strip() for r in R for t in r["table"].split(";")))
    ondisk = sum(os.path.exists(S.table_path(t)) for t in tabs)
    extract_run = sum(1 for r in R if r["ran_on"].startswith("extract"))
    secs = sum(float(r["seconds"]) for r in R)
    nums = lambda L: ", ".join(r["number"] for r in L)  # noqa: E731
    ex = open(f"{S.PARTD}/d4_extract.out", encoding="utf-8").read()
    ex_start = re.search(r"started (\S+Z)", ex).group(1)
    ex_end = re.search(r"finished (\S+Z)", ex).group(1)
    ex_n = re.search(r"tables to read: (\d+); extracts: (\d+)", ex)
    r10 = next(r for r in R if r["number"] == "10")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    o = []
    a = o.append
    a("# D4: the forty's measures re-done from the tables on the data machine")
    a("")
    a(f"Chain 805, part D, item D4. Written {now} (UTC) by `runs/c805/partd/d4_report_build.py` from `runs/c805/partd/d4_result.csv` (made {made} by `runs/c805/partd/d4_run.py`; its log is `runs/c805/partd/d4_run.out`). "
      "Internal review, nothing here is for publication. Nothing outside `runs/c805/partd/` was written; no request, no model call, no git change (one `git status` run by mistake is named under \"What could not be done\"); the tables of `C:/Users/Shared/Documents/erw/warehouse/output/` were read and never written.")
    a("")
    a("The open item this answers, from `docs/reviews/analysis-model-audit-2026-11-26.md` (\"Not covered, or left open\"): \"28 of the forty's tables are not on this machine: their claims are re-done from their CSVs, their measures not from the tables.\"")
    a("")
    a("Where a figure comes from, unless a line says otherwise: the sentence's figures are those of `docs/reviews/findings-shortlist-2026-11-19.md` (\"The sentence\"); today's figures are the lines each `reproduce.py` printed on the disk table, kept in `runs/c805/partd/d4_work/<n>/out.txt` and in the column `today_figures` of `d4_result.csv`; the counts are those of `runs/c805/partd/d4_extra.out` (script `d4_extra.py`) and of the last lines of `d4_run.out`.")
    a("")
    a("## In one screen")
    a("")
    a(f"- **Same: {tally['same']} of {n}. Moved: {tally['moved']}. Could not run: {tally['could not run']}.** Tolerance, stated once: a draft is \"same\" when each figure of its sentence, recomputed today and written with the number of decimals the sentence prints, is the sentence's own text.")
    a(f"- **Every table is here.** The forty's scripts read {len(tabs)} distinct tables; {ondisk} of them are on this disk (`d4_extra.out`). All {n} `reproduce.py` were read before any was run: each takes the tables' CSV paths on its command line, imports only `sys`, `math`, `numpy` and `pandas`, opens files for reading only, writes nothing and makes no request. None had to be replaced by a script of mine.")
    a(f"- **Finer than the tolerance:** {exact} of {n} also equal the figures on the script's own first lines (\"# Expected\", \"# The claim\") to 6 decimals.")
    a(f"- **What moved in the tables, and did not reach a sentence.** {len(after)} drafts rest on a table file written after the draft was computed (drafts {nums(after)}). In {len(ch)} of them one year changed, and it is {', '.join(ch_years)} in every case: the year still filling, on more observations today than then. In the other {len(after_same)} (drafts {nums(after_same)}) no year changed. "
      f"The remaining {len(before)} drafts (drafts {nums(before)}) rest on table files older than the draft: for them \"same\" says the script and the file give the draft's figures again, not that a newer vintage agrees.")
    a("- **No publisher's revision is visible.** In no draft did a full year change, in its figure (6 decimals) or in the observations it rests on, and no draft's script prints a year today that its `.csv` did not hold. No sentence uses a year that moved.")
    a(f"- **Held grid: {len(held)} drafts, {nums(held)}** (EIA-930 rows for New York and for New England, the two the audit's finding 2 names). They were run and compared; no figure of them is printed here, in `d4_result.csv`, in `d4_run.out` or in their `out.txt`.")
    a(f"- **Finding 6 (no step-or-trend flag).** `step_or_trend`, copied from `warehouse/analysis/findings/findings_common.py` into `d4_run.py`, on each draft's `.csv` (the years and values of its rows with `full_year` equal to 1): a step fits better than a line in {len(steps)} of {len(yearly)} yearly drafts (drafts {nums(steps)}). That is the audit's count and the audit's list (`docs/reviews/analysis-model-audit-2026-11-26/a8.out.txt`).")
    a(f"- **Finding 7 (few years).** {len(under8)} of the {len(yearly)} yearly drafts have under eight full years in their `.csv`: {len(seven)} have seven (drafts {nums(seven)}) and {len(six)} have six (drafts {nums(six)}). {sum(1 for r in under8 if r in steps)} of the {len(under8)} are a step by the engine's rule (drafts {nums([r for r in under8 if r in steps])}). The tables on this disk add no full year to any of them.")
    a(f"- **What the sentences compare.** {two} compare two single years (the first and the last full year); {ev} set one event year against the mean of the other years; {su} is a summary over filings. None states a trend in its words; the five tests behind each use the years between.")
    a(f"- **One difference from the sheet's own run.** For draft 10 the sheet records that the old laptop's run printed 46.5676 for 2025 against the draft's own 46.6193 (`docs/reviews/findings-shortlist-2026-11-19.md`, draft 10, \"The figure\"). This disk gives {r10['today_figures']} (`d4_work/10/out.txt`), the draft's own figure. The laptop's copy of one of its two tables differed from this machine's; which one is not on this disk to say.")
    a("")
    a("## How it was done")
    a("")
    a("1. **Read first.** Each of the forty `docs/findings/<family>/<slug>.reproduce.py` was read in full before a run. All share one shape: a first line with the expected figures, the table names in the docstring, a reader that counts the leading `#` lines and skips them by count, and `print` of one line a year (year, figure, observations). Draft 18 prints four summary lines; drafts 21 and 22 print one line a year of the event's window.")
    a("2. **A copy, never the original.** `d4_run.py` copies each script byte for byte into `runs/c805/partd/d4_work/<n>/` (the sha256 of copy and original is compared and printed) and runs the copy inside its own process with the table paths as arguments, one after another, so only one Python process ran at a time.")
    a(f"3. **Large tables through an extract.** The scripts read with `dtype=str`; a table of 0.1 to 1.2 GB held whole as text would pass the memory budget. For the {ex_n.group(1)} tables over 100 MB, `d4_extract.py` read the disk file once in chunks of 300,000 rows and copied, with every column, the rows that pass the script's own first row filter (the entity, the variable, the market and node, or the region, as written in each script; listed in `d4_spec.py`) into {ex_n.group(2)} small files. {extract_run} drafts ran on such an extract, {n - extract_run} on the disk file itself. "
      f"The extraction took from {ex_start} to {ex_end} (`d4_extract.out`); the forty runs took {secs:.1f} seconds in all (column `seconds`). No draft came near the ten-minute limit.")
    a("4. **The extract changes nothing: checked.** For the 10 extract-run drafts whose tables are small enough to read whole (1, 2, 7, 14, 26, 28, 29, 30, 31, 37) the same copy was run again on the disk file itself: 10 of 10 printed the same output, character for character (`d4_run.out`, \"control\").")
    a("5. **Compared three ways.** With the sentence (the outcome above); with the script's own expected figures at 6 decimals; and year by year with the draft's `.csv` at 6 decimals, figure and observations, which is what shows a filling year or a revision.")
    a("6. **Held grids.** The driver compares drafts 8 and 9 in memory and writes their `out.txt` with each figure replaced by a note; the year and the count of hours stay. The two script copies in `d4_work/8/` and `d4_work/9/` are byte copies of the files under `docs/` and so carry, as those do, the expected figures on their first line.")
    a("7. **The extracts were removed afterwards** (`d4_cleanup.py`, `d4_cleanup.out`): they are copies of table rows, two of them of held grids, and 443 MB on a drive 98 percent full. To run `d4_run.py` again, run `d4_extract.py` first (about a minute).")
    a("")
    a("## The forty")
    a("")
    a("Today's figures are to 6 decimals as the script printed them. \"Points\" are the rows of the draft's own `.csv`. \"Step or trend\" is the engine's `step_or_trend` on the draft's full years. The table file date is the file's last write (UTC).")
    a("")
    a("| No | Draft | Table | On disk | Outcome | Sentence's figures | Today's figures | Points, first to last year | Full years | The sentence compares | Step or trend | Held grid | Table file date |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in R:
        pts = f"{r['points']}, {r['first_year']} to {r['last_year']}" if r["first_year"] else f"{r['points']} filings, no years"
        a("| " + " | ".join(cell(x) for x in (
            r["number"], f"`{r['family']}/{r['slug']}`", tables(r["table"]), r["on_disk"], r["outcome"], r["sentence_figures"], r["today_figures"], pts,
            r["full_years"] or "not a yearly series", r["compares"], r["step_or_trend"], r["held_grid"], dates(r["table_file_date_utc"]))) + " |")
    a("")
    a("## Drafts that moved")
    a("")
    a(f"None. {tally['moved']} of {n} drafts state a figure that today's table no longer gives at the sentence's precision, and {n - exact} differ from their script's expected figures at 6 decimals.")
    a("")
    a("### Years that changed without reaching a sentence")
    a("")
    a(f"The {len(ch)} drafts in which a year of the draft's `.csv` differs from today's run. Each is the year under way, which no sentence uses as a figure (draft 21's event is January and February 2026, and its window's figure is unchanged). In every row the year is filling: its observations rose, and no full year moved. Whether rows of 2026 already held on the draft's day were also revised cannot be told from one figure a year.")
    a("")
    a("| No | Draft | Table | Table file date | Draft computed | Year | Figure then and today | Observations then and today |")
    a("|---|---|---|---|---|---|---|---|")
    for r in ch:
        a("| " + " | ".join(cell(x) for x in (
            r["number"], f"`{r['family']}/{r['slug']}`", tables(r["table"]), dates(r["table_file_date_utc"]), r["draft_computed_utc"].replace("T", " ").replace("Z", ""),
            r["years_changed"], re.sub(r"^\d{4}: ", "", r["changed_year_figures"]), re.sub(r"^\d{4}: ", "", r["changed_year_observations"]))) + " |")
    a("")
    a("Observations are what each script counts: hours for drafts 4, 5, 8, 9, 11 and 19; days for 6, 16, 17 and 20; months for 31; days a reactor for 39.")
    a("")
    a("## What could not be done")
    a("")
    a("- **This is not a second source.** Each run applies the hunt's own script to the ERW's own copy of a table, on the machine whose run files the audit asks for (its data requests name the desktop). It closes the open item (the measure from the table, for all forty) and says nothing more about whether a table agrees with its publisher.")
    a(f"- **Which 28 the audit meant.** The audit does not list them, and its evidence folder (`docs/reviews/analysis-model-audit-2026-11-26/`) holds no list. All {len(tabs)} tables and all {n} drafts were done here, so the item is closed whichever they were.")
    a(f"- **For {len(before)} drafts the table cannot have moved.** Their table files are older than the draft (column `table_written_after_draft`). A newer vintage of those sources was not fetched: no request is allowed here.")
    a("- **Whether a year is full was not recomputed.** The scripts print a year's figure and observations, not the hunt's full-year flag (at least 90 percent of the fullest year, and not the year under way). That no draft gained a full year rests on two facts of `d4_result.csv`: no script printed a year its `.csv` lacks, and no full year's observations changed.")
    a("- **`step_or_trend` was run on the draft's `.csv`, not on today's output.** Today's full years equal the `.csv`'s at 6 decimals in every draft, so the inputs are the same to that precision; it was not run a second time. For drafts 21 and 22, whose `.csv` has no `full_year` column, it was run on all 8 rows and is printed in `d4_run.out` only, marked as outside the audit's use; for draft 18 (no years) it was not applied.")
    a("- **Draft 18's names.** Its script prints the median, lowest, highest and count, not the filings. Beside it, `d4_extra.py` read the 11 rows of `utility_large_load_tariffs` with `min_bill_pct`: their values and effective dates equal the draft's `.csv`, the two utilities the sentence names hold the lowest and the highest value (the lowest, 75, is shared with one other filing), and the effective years run 2025 to 2027 (`d4_extra.out`, part 1).")
    a("- **Draft 7 and SPP.** Omaha Public Power District's retail sales (EIA-861M) are a utility's figures, not a grid's, and the draft is not marked. It is said here because the utility sits in SPP's footprint and the desk may read the rule more widely. The same holds for no other draft that was seen.")
    a("- **Memory was not measured** (`psutil` is not installed in the interpreter). The design keeps it low: chunks of 300,000 rows of text during extraction, then tables of at most 100 MB or extracts of at most 418,272 rows.")
    a("- **No Stata was run** and no `.reproduce.do` was read: the item asked for the Python.")
    a("- **The count of files.** The folder holds 732 files ending in `.csv` among 739 entries (`d4_extra.out`, its last lines); the other seven are `.gitkeep`, `README.md` and five folders. The task's \"738 CSV files\" is the count a plain listing gives (it leaves `.gitkeep` out).")
    a("- **Two slips of mine.** (1) One `git status` was run by mistake in `C:/Users/Shared/Documents/erw` at 00:23 UTC on 7 December, in the same command that listed this folder; the rules of this part say no git there. It is a query: no file of the working tree, no commit and no branch was touched, though git may refresh the cached file times of its own index when it runs. "
      "(2) `d4_run.py` was patched once through a shell heredoc, which the rules forbid for Python holding a backslash. The patch was checked line by line afterwards and the driver was run again in full twice; the later changes were made with the editor.")
    a("")
    a("## Files")
    a("")
    a("- `runs/c805/partd/d4_spec.py`: what each script reads and each extract's filter. `d4_extract.py`, `d4_extract.out`: the extracts. `d4_run.py`, `d4_run.out`: the forty runs, the comparisons, the control. `d4_extra.py`, `d4_extra.out`: draft 18's filings and the counts. `d4_cleanup.py`, `d4_cleanup.out`: the extracts removed. `d4_report_build.py`: this file's writer.")
    a("- `runs/c805/partd/d4_result.csv`: one row a draft. `runs/c805/partd/d4_work/<n>/`: the script's copy and its `out.txt`, for n from 1 to 40.")
    text = "\n".join(o) + "\n"
    bad = [c for c in (chr(0x2014), chr(0x2013)) if c in text]
    assert not bad, "a dash of the forbidden kind is in the report"
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {OUT}: {len(text.splitlines())} lines, {len(text)} characters; forbidden dashes: {len(bad)}")
    print(f"tally {tally}; exact {exact}; after {len(after)}; changed {len(ch)} {ch_years}; held {nums(held)}; steps {len(steps)} of {len(yearly)}; under eight {len(under8)}")


if __name__ == "__main__":
    main()
