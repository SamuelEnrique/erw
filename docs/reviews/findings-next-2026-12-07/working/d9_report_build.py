"""Part D, second run (chain 805): writes runs/c805/partd/d9_report.md from d9_result.csv, so that every figure of
the report's tables is the result file's and none is typed by hand. Reads d9_result.csv, d9_extract.out, d9_run.out
and d9_survey.out; writes d9_report.md only.

Run: python d9_report_build.py > d9_report_build.out 2>&1
"""
import csv
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d9_spec as S  # noqa: E402

RES = f"{S.PARTD}/d9_result.csv"
OUT = f"{S.PARTD}/d9_report.md"


def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")


def dates(s):
    d = sorted(x.strip() for x in s.split(";") if x.strip())
    if len(d) == 1:
        return d[0].replace("T", " ").replace("Z", "")
    return "; ".join(x.replace("T", " ").replace("Z", "") for x in d)


def tables(s):
    return ", ".join(f"`{x.strip()}`" for x in s.split(";"))


def main():
    raw = open(RES, encoding="utf-8").read()
    R = list(csv.DictReader([ln for ln in raw.splitlines() if not ln.startswith("#")]))
    made = re.search(r"Made (\S+Z)", raw).group(1)
    n = len(R)
    tally = {k: sum(1 for r in R if r["outcome"] == k) for k in ("same", "moved", "could not run")}
    exact = sum(1 for r in R if r["expected_equal_6_decimals"] == "yes")
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    ch = [r for r in R if r["years_differ_from_draft_csv"] not in ("none", "not compared")]
    ch_full = [r for r in R if "a FULL year" in r["changed_year_figures"]]
    ch_years = sorted(set(re.findall(r"\b(\d{4})\b", " ".join(r["years_differ_from_draft_csv"] for r in ch))))
    only_today = [r for r in R if "only in today's run" in r["years_differ_from_draft_csv"]]
    after_same = [r for r in after if r not in ch]
    newer = [r for r in R if "a newer full year" in r["newer_full_year"]]
    cant = [r for r in R if "cannot tell" in r["newer_full_year"]]
    ties = [r for r in R if "a tie in rounding" in r["note"]]
    ext = [r for r in R if r["ran_on"].startswith("extract")]
    ctl_eq = [r for r in R if r["control"] == "equal"]
    ctl_no = [r for r in ext if r["control"] != "equal"]
    tabs = sorted(set(t.strip() for r in R for t in r["tables"].split(";")))
    ondisk = sum(os.path.exists(S.table_path(t)) for t in tabs)
    big = [t for t in tabs if os.path.getsize(S.table_path(t)) > S.BIG_BYTES]
    secs = sum(float(r["seconds"]) for r in R)
    nums = lambda L: ", ".join(r["order"] for r in L) or "none"  # noqa: E731
    kinds = {"twelve": [], "ninety": [], "same count": [], "other": []}
    for r in R:
        w = r["full_year_rule"]
        kinds["twelve" if w.startswith("the script prints a year only") else "ninety" if w.startswith("at least 90") else "same count" if w.startswith("every year prints") else "other"].append(r)
    last = {}
    for r in R:
        last.setdefault(re.match(r"(\d{4}):", r["sentence_figures"]).group(1), []).append(r)
    early = [r for y, L in last.items() if y < "2025" for r in L]
    early_later = [r for r in early if r["later_years_not_full"] != "none"]
    hidden = [r for r in R if "from a variant with the window lifted" in r["newer_full_year"]]
    win_last = [r for r in R if "the last full calendar year" in r["year_window"]]
    early_none = [r for r in early if r not in early_later and r not in hidden]
    xt = open(f"{S.PARTD}/d9_extra.out", encoding="utf-8").read()
    q_rows = re.search(r"lbnl_interconnection_queue header: # Rows: [^;]*; ([^;]*);", xt).group(1)
    q_vintage = re.search(r"column vintage holds: \['([^']*)'\]", xt).group(1)
    q_regions = re.search(r"column region holds: \[([^\]]*)\]", xt).group(1).replace("'", "")
    variant = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(r"variant, order (\d+): last three years \(year, figure, rows\): [^;]*; (2024 \S+ \S+); (2025 \S+ \S+)", xt)}
    early_dates = sorted(d.strip()[:10] for r in early_none for d in r["table_file_date_utc"].split(";"))
    ex = open(f"{S.PARTD}/d9_extract.out", encoding="utf-8").read()
    ex_bytes = re.search(r"extracts on disk now: ([\d,]+) bytes", ex).group(1)
    ex_n = re.search(r"tables to read: (\d+); extracts: (\d+)", ex)
    ex_start, ex_end = re.search(r"started (\S+Z)", ex).group(1), re.search(r"finished (\S+Z)", ex).group(1)
    sv = open(f"{S.PARTD}/d9_survey.out", encoding="utf-8").read()
    shapes = re.search(r"# shapes: (\d+) over (\d+) scripts", sv)
    norisk = len(re.findall(r"risk words none", sv))
    run = open(f"{S.PARTD}/d9_run.out", encoding="utf-8").read()
    md_same = len(re.findall(r"the draft's \.md states the same sentence: yes", run))
    sha_ok = len(re.findall(r"sha256 equal: True", run))
    held_notes = len(re.findall(r"NOTE a held grid", run))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    o = []
    a = o.append
    a("# D9: the reading list's measures re-done from the tables on the data machine")
    a("")
    a(f"Chain 805, part D, second run (the method of D4, `runs/c805/partd/d4_report.md`). Written {now} (UTC) by `runs/c805/partd/d9_report_build.py` from `runs/c805/partd/d9_result.csv` (made {made} by `runs/c805/partd/d9_run.py`; its log is `runs/c805/partd/d9_run.out`). "
      "Internal review, nothing here is for publication. Only new files prefixed `d9_` were written, all under `runs/c805/partd/`; no `d4_` file was changed; no request, no model call, no git command; the tables of `C:/Users/Shared/Documents/erw/warehouse/output/` were read and never written.")
    a("")
    a(f"The drafts: the {n} rows of `C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv` (read only), drafts of `docs/findings/<family>/<slug>` in `C:/Users/Shared/Documents/erw-w2` outside the forty. \"Order\" below is that file's column `order`.")
    a("")
    a("Where a figure comes from, unless a line says otherwise: the sentence's figures are those of the list's column `sentence`; today's figures are the lines each `reproduce.py` printed on the disk table, kept in `runs/c805/partd/d9_work/<order>/out.txt` and in the column `today_figures` of `d9_result.csv`; the counts are those of `runs/c805/partd/d9_extra.out` (script `d9_extra.py`) and of the last lines of `d9_run.out`.")
    a("")
    a("## In one screen")
    a("")
    a(f"- **Same: {tally['same']} of {n}. Moved: {tally['moved']}. Could not run: {tally['could not run']}.** Tolerance, as in D4: a draft is \"same\" when each figure of its sentence, recomputed today and written with the number of decimals the sentence prints, is the sentence's own text. One addition, used once (draft {nums(ties)}): a figure the script prints, at its 6 decimals, exactly half way between two values of the sentence's last digit is the same when the draft's own `.csv` value equals it at 6 decimals and itself rounds to the sentence's text. It is set out under \"Drafts that moved\".")
    a(f"- **Every table is here.** The scripts read {len(tabs)} distinct tables; {ondisk} are on this disk; {len(big)} are over 100 MB.")
    a(f"- **Every script was read before any was run.** The {shapes.group(2)} scripts have {shapes.group(1)} shapes once their string and number literals are masked (`d9_survey.out`): each shape was read in full, and for every other script of a shape the lines that differ (its entity, variable, state or divisor). A mechanical pass over all {shapes.group(2)} found only the imports `sys`, `math`, `numpy`, `pandas`, files opened for reading only, the tables taken from the command line, and no word of a write or a request in {norisk}; the other {int(shapes.group(2)) - norisk} (orders 110 and 114) hold the word `rename`, which is pandas renaming a column. None was left out; none had to be replaced by a script of mine.")
    a(f"- **Finer than the tolerance:** {exact} of {n} equal the figures on the script's own \"# Expected\" line to 6 decimals.")
    a(f"- **What moved in the tables, and did not reach a sentence.** {len(after)} drafts rest on a table file written after the draft was computed (orders {nums(after)}). In {len(ch)} of them one year differs from the draft's `.csv`, and it is {', '.join(ch_years)} in every case: a year not full in the draft, on more observations today. In the other {len(after_same)} (orders {nums(after_same)}) no year differs. The remaining {n - len(after)} drafts rest on table files older than the draft: for them \"same\" says the script and the file give the draft's figures again, not that a newer vintage agrees.")
    a(f"- **No revision of a full year.** A full year of the draft's `.csv` changed in {len(ch_full)} drafts, in figure (6 decimals) or in observations. A year printed today that the `.csv` did not hold: {len(only_today)} drafts.")
    a(f"- **A newer full year than the sentence's last: {len(newer)} drafts. Cannot tell: {len(cant)} (orders {nums(cant)}).** The {len(cant)} are the drafts of `lbnl_interconnection_queue` whose scripts stop at 2024 by a fixed year window (`2005 <= y <= 2024`), so their output cannot show 2025. The table holds it: its header says \"{q_rows}\" (vintage \"{q_vintage}\"), and a variant of each copy with the window lifted prints a 2025 figure on more than ten rows. They are set out under \"Drafts with a newer full year\". "
      f"Of the {len(early)} drafts that end before 2025 ({'; '.join(f'{len(L)} in {y}' for y, L in sorted(last.items()) if y < '2025')}), {len(early_later)} more (orders {nums(early_later)}) print 2025 today, and it is not full: 9 of 12 months. In the other {len(early_none)} the script has no upper year and prints no year after the sentence's last. The {len(last.get('2025', []))} drafts that end in 2025 can gain no full year until 2026 is over.")
    a(f"- **The extract changes nothing: checked.** {len(ext)} drafts ran on an extract of a table over 100 MB; for {len(ctl_eq)} of them the same copy was run again on the whole disk file and printed the same output, character for character. Not checked that way: order {nums(ctl_no)} (`ercot_zone_prices_history`, 2.5 million rows held whole as text).")
    a(f"- **Held grids.** The list says none names one; a word search of each sentence and script for New York, New England, NYISO, ISO-NE, MISO and SPP found {held_notes}. One thing to know: `lbnl_interconnection_queue` holds rows of the held grids' regions (its column `region` holds {q_regions}), and the national figures of orders 54, 55, 74 and 111 are medians over all regions. No figure of one held grid is in this report or its files.")
    a("")
    a("## How it was done")
    a("")
    a(f"1. **Survey and reading.** `d9_survey.py` printed, for each draft, its files, the tables of its command line and their sizes, its imports, and any word that could mean a write or a request; then each shape of script in full (`d9_survey.out`, condensed in `d9_survey_shapes.out`). The draft's `.md` states the list's sentence, word for word, in {md_same} of {n}.")
    a(f"2. **A copy, never the original.** `d9_run.py` copies each script byte for byte into `runs/c805/partd/d9_work/<order>/` (sha256 of copy and original equal in {sha_ok} of {n}) and runs the copy inside its own process, one after another: one Python process at a time.")
    a(f"3. **Tables over 100 MB through an extract.** `d9_extract.py` read each of the {ex_n.group(1)} once in chunks of 300,000 rows and wrote {ex_n.group(2)} extracts, {ex_bytes} bytes in all at their largest (limit 500 MB), from {ex_start} to {ex_end} (`d9_extract.out`). An extract holds the rows that pass the union of the first row filters of the scripts sharing it (each script applies its own filter again), with every column. "
      "One exception: `boem_ogor_lease_production_monthly`, where order 80 keeps every row and order 22 half of them; its extract holds all rows and only the four columns the two scripts name in `usecols`. The filters are in `d9_spec.py`.")
    a(f"4. **Compared three ways**, as in D4: with the sentence, with the script's \"# Expected\" line at 6 decimals, and year by year with the draft's `.csv` at 6 decimals (figure and observations). The {n} runs took {secs:.1f} seconds in all (column `seconds`); none came near ten minutes.")
    a(f"5. **Whether a later year is full.** Four cases, by what the script and the `.csv` show (column `full_year_rule`). (a) {len(kinds['twelve'])} scripts print a year only when all twelve months are held (orders {nums(kinds['twelve'])}): a printed year is full. "
      f"(b) In {len(kinds['ninety'])} drafts the observations differ by year, and the hunt's stated rule (at least 90 percent of the fullest year's observations, and not the year under way, 2026) reproduces every `full_year` flag of the draft's `.csv`, row for row; the same rule was applied to today's observations. In no draft did that rule fail to reproduce the flags ({len(kinds['other'])}). "
      f"(c) In {len(kinds['same count'])} drafts every year prints the same count (one row a year, mostly): the output could not tell whether a later year is full. None of them printed a year after the sentence's last. "
      f"(d) A fixed year window. {len(cant) + len(win_last)} scripts keep a year only inside `lo <= y <= hi`, and order 48 loops over `range(2010, 2026)`. Where the window ends at 2025 (orders {nums(win_last)}, and 48) no later year can be full yet. Where it ends at 2024 (orders {nums(cant)}) the script's output cannot show what the table holds after 2024, so `d9_run.py` wrote a variant of the copy beside it (`d9_work/<order>/window_lifted.variant.py`, with its output in `window_lifted.out.txt`): the upper year lifted to 2100, the floor of ten rows a year lowered to one, and the rows of the year printed in place of the constant 1. The variant is not the draft's script; it gave the script's own years again, figure for figure at 6 decimals, in all {len(cant)}. A search of all {n} copies for any other upper limit on the year (`<=`, `<`, `range`, `between`, `iloc`, `max()`, `tail`, `head`) found none.")
    a("6. **The extracts were removed afterwards**, each by its own name (`d9_cleanup.py`, `d9_cleanup.out`). To run `d9_run.py` again, run `d9_extract.py` first (under a minute).")
    a("")
    a("## The drafts")
    a("")
    a("Today's figures are to 6 decimals as the script printed them. \"Expected\" is whether they equal the script's own \"# Expected\" line at 6 decimals. The table file date is the file's last write (UTC).")
    a("")
    a("| Order | Draft | Tables | On disk | Outcome | Sentence's figures | Today's figures | Expected | Years that differ from the draft's csv | Newer full year and its figure | Later years, not full | Table file date |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in R:
        a("| " + " | ".join(cell(x) for x in (
            r["order"], f"`{r['family']}/{r['slug']}`", tables(r["tables"]), r["on_disk"], r["outcome"], r["sentence_figures"], r["today_figures"],
            r["expected_equal_6_decimals"], r["years_differ_from_draft_csv"], r["newer_full_year"], r["later_years_not_full"], dates(r["table_file_date_utc"]))) + " |")
    a("")
    a("## Drafts that moved")
    a("")
    a(f"None: {tally['moved']} of {n}.")
    a("")
    for r in ties:
        a(f"**The one tie in rounding, order {r['order']}** (`{r['family']}/{r['slug']}`, table {tables(r['tables'])}, file date {dates(r['table_file_date_utc'])}). The sentence's figures: {r['sentence_figures']}. Today's: {r['today_figures']}. "
          + re.sub(r"^.*?a tie in rounding, not a move: ", "", r["note"]).split("; the script's")[0].rstrip(".") + ". "
          "The table's figure is the draft's to 6 decimals (it equals the \"# Expected\" line); only the script's rounding to 6 decimals before printing separates the two texts. A plain rule of \"today's print at the sentence's decimals\" would have called this draft moved, and it was so called in the first pass of `d9_run.py` before the rule above was written.")
        a("")
    a("### Years that changed without reaching a sentence")
    a("")
    a(f"The {len(ch)} drafts in which a year of the draft's `.csv` differs from today's run. Every one is 2026, a year the draft's `.csv` marks not full; its observations rose. Whether rows of 2026 already held on the draft's day were also revised cannot be told from one figure a year.")
    a("")
    a("| Order | Draft | Tables | Table file date | Draft computed | Year | Figure then and today | Observations then and today |")
    a("|---|---|---|---|---|---|---|---|")
    for r in ch:
        m = re.match(r"(\d{4}) \([^)]*\): (.*)", r["changed_year_figures"])
        a("| " + " | ".join(cell(x) for x in (
            r["order"], f"`{r['family']}/{r['slug']}`", tables(r["tables"]), dates(r["table_file_date_utc"]), r["draft_computed_utc"].replace("T", " ").replace("Z", ""),
            m.group(1) if m else r["years_differ_from_draft_csv"], m.group(2) if m else r["changed_year_figures"], re.sub(r"^\d{4}: ", "", r["changed_year_observations"]))) + " |")
    a("")
    a("## Drafts with a newer full year")
    a("")
    a(f"Shown full by a draft's own rule: {len(newer)} of {n}. Cannot tell: {len(cant)}.")
    a("")
    a(f"### Cannot tell: the {len(cant)} drafts whose script stops at 2024")
    a("")
    a(f"All read `lbnl_interconnection_queue` (file date {dates(cant[0]['table_file_date_utc']) if cant else ''}, written before the drafts were computed). The table's own header says \"{q_rows}\"; its column `vintage` holds \"{q_vintage}\" in every row. Each script keeps a year only when `2005 <= y <= 2024` and the year has at least ten rows, and prints 1 as the observations of every year: its output cannot show 2025, and the draft's `.csv` gives no rule of fullness beyond that (one observation a year, `full_year` 1 throughout). "
      "So, by the task's rule, \"cannot tell\". What can be said: the table holds 2025 by its own header, and the variant with the window lifted gives the figures below. The 2025 figure is the variant's, not the draft script's.")
    a("")
    a("| Order | Draft | Measure of the sentence | Sentence's last year and figure today | 2025 by the variant | Rows in 2024 | Rows in 2025 |")
    a("|---|---|---|---|---|---|---|")
    for r in cant:
        v24, v25 = variant[r["order"]]
        unit = re.search(r"\(([^)]*)\)$", r["sentence_figures"]).group(1)
        a("| " + " | ".join(cell(x) for x in (
            r["order"], f"`{r['family']}/{r['slug']}`", unit, r["today_figures"].split(";")[0], f"cannot tell: 2025, {float(v25.split()[1]):.6f}", v24.split()[2], v25.split()[2])) + " |")
    a("")
    a("The years of orders 54, 55, 64 and 74 are the year a project came online (`on_date`); the year of order 111 is the year a request entered a queue (`q_year`). Rows are the projects or requests the year's median rests on.")
    a("")
    a("### Later years printed today, not full")
    a("")
    for r in early_later:
        a(f"- Order {r['order']} (`{r['family']}/{r['slug']}`, {tables(r['tables'])}, file date {dates(r['table_file_date_utc'])}): later years today, not full: {r['later_years_not_full']}; rule: {r['full_year_rule']}.")
    a("")
    a("### By the sentence's last year")
    a("")
    a("| Sentence's last year | Drafts | The script prints a later year, not full | The script's window hides a later year the table holds (cannot tell) | No later year printed |")
    a("|---|---|---|---|---|")
    for y, L in sorted(last.items()):
        la = [r for r in L if r["later_years_not_full"] != "none"]
        hi = [r for r in L if r in hidden]
        a(f"| {y} | {len(L)} | {len(la)}{' (orders ' + nums(la) + ')' if la and len(la) <= 6 else ''}{' (each is 2026, the year under way)' if la and y == '2025' else ''} | {len(hi)}{' (orders ' + nums(hi) + ')' if hi else ''} | {len(L) - len(la) - len(hi)} |")
    a("")
    a("## What could not be done")
    a("")
    a(f"- **This is not a second source.** Each run applies the hunt's own script to the ERW's own copy of a table. For {n - len(after)} of {n} drafts the table file is older than the draft, so nothing could have moved; a newer vintage was not fetched (no request is allowed here).")
    a(f"- **No control for order {nums(ctl_no)}.** Its table would be 2.5 million rows of text held at once; its extract's filter (market `ercot_rtm` or `ercot_dam`, node `LZ_SOUTH`) is the script's own first filter.")
    a(f"- **Whether 2025 is full for orders {nums(cant)}.** The script's output cannot tell and \"cannot tell\" is what the result says. The table's header says it holds requests through the end of 2025; whether the hunt would count 2025 as a full year of this table is the hunt's to say (its scripts were written with 2024 as the last year although the table file is older than the drafts).")
    a(f"- **Fullness where every year has one observation.** For the {len(kinds['same count'])} drafts of case (c) the script's output cannot say whether a year is full. Apart from the {len(cant)} above, none of their tables gave a year after the sentence's last, so no other \"cannot tell\" had to be written.")
    a("- **The full-year rule is inferred, not read from the hunt's code.** It is the rule the price scripts' docstrings state, and it was accepted for a draft only where it reproduces every `full_year` flag of that draft's `.csv`.")
    a("- **Scripts were read by shape.** Each shape in full, each other script by its differing lines, and all by the mechanical pass. A script was not read line by line where it differs from an already read one only in literals.")
    a("- **Memory was not measured** (`psutil` is not installed). Tables over 100 MB went through extracts read in chunks of 300,000 rows; the largest object held whole was `boem_ogor_lease_production_monthly` in the control (1,131,562 rows, three or four columns of text).")
    a("- **No Stata was run** and no `.reproduce.do` was read.")
    a("- **Not done here, as not asked:** `step_or_trend` on these drafts (the list already carries `shape` and `break_year`).")
    a("")
    a("## Files")
    a("")
    a("- `runs/c805/partd/d9_survey.py`, `d9_survey.out`, `d9_survey_shapes.out`: the scripts read. `d9_peek.py`, `d9_peek.out`: the large tables' rows and variables. `d9_spec.py`: the extracts' filters. `d9_extract.py`, `d9_extract.out`. `d9_run.py`, `d9_run.out`: the runs, the comparisons, the control. `d9_extra.py`, `d9_extra.out`: the counts. `d9_cleanup.py`, `d9_cleanup.out`. `d9_report_build.py`: this file's writer.")
    a(f"- `runs/c805/partd/d9_result.csv`: one row a draft. `runs/c805/partd/d9_work/<order>/`: the script's copy and its `out.txt`, for order 1 to {n}; for orders {nums(cant)} also `window_lifted.variant.py` and `window_lifted.out.txt` (a variant, not the draft's script).")
    text = "\n".join(o) + "\n"
    bad = [c for c in (chr(0x2014), chr(0x2013)) if c in text]
    assert not bad, "a dash of the forbidden kind is in the report"
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {OUT}: {len(text.splitlines())} lines, {len(text)} characters; forbidden dashes: {len(bad)}")
    print(f"tally {tally}; exact {exact}; after {len(after)}; differ {len(ch)} {ch_years}; full changed {len(ch_full)}; newer {len(newer)}; cannot tell {len(cant)}; ties {nums(ties)}; "
          f"extract-run {len(ext)}; control equal {len(ctl_eq)}; md same {md_same}; sha ok {sha_ok}; held notes {held_notes}; kinds { {k: len(v) for k, v in kinds.items()} }")


if __name__ == "__main__":
    main()
