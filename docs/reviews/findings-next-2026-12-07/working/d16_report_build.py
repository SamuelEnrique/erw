"""Part D, fourth run (chain 805): writes runs/c805/partd/d16_report.md from d16_result.csv and the logs. No figure
of a held area draft is in any of the files it reads, and none is written. Reads d16_result.csv, d16_run.out,
d16_extract.out, d16_survey.out, d16_public.out, d16_cleanup.out; writes d16_report.md only.

Run: python d16_report_build.py > d16_report_build.out 2>&1
"""
import csv
import datetime
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402

OUT = f"{S.PARTD}/d16_report.md"


def cell(x):
    return str(x).replace("|", "/").replace("\n", " ")


def main():
    raw = open(f"{S.PARTD}/d16_result.csv", encoding="utf-8").read()
    R = list(csv.DictReader([ln for ln in raw.splitlines() if not ln.startswith("#")]))
    made = re.search(r"Made (\S+Z)", raw).group(1)
    run = open(f"{S.PARTD}/d16_run.out", encoding="utf-8").read()
    ex = open(f"{S.PARTD}/d16_extract.out", encoding="utf-8").read()
    sv = open(f"{S.PARTD}/d16_survey.out", encoding="utf-8").read()
    pb = open(f"{S.PARTD}/d16_public.out", encoding="utf-8").read()
    cl = open(f"{S.PARTD}/d16_cleanup.out", encoding="utf-8").read()
    n = len(R)
    tally = {k: sum(1 for r in R if r["outcome"] == k) for k in ("same", "moved", "could not run")}
    held = [r for r in R if r["sentence_figures"] == S.NOT_PRINTED]
    exact = sum(1 for r in R if r["expected_equal_6_decimals"] == "yes")
    after = [r for r in R if r["table_written_after_draft"] == "yes"]
    nums = lambda L: ", ".join(r["order"] for r in L) or "none"  # noqa: E731
    cols_same = "columns equal to d9_result.csv's, in order: True" in run
    listn = re.search(r"reading_list\.csv: (\d+) rows", sv).group(1)
    gone = re.search(r"no longer in the list: (\[[^\]]*\])", sv).group(1)
    held_rows = re.search(r"# rows with held_area in notes: (.*)", sv).group(1)
    ex_bytes = re.search(r"extracts on disk now: ([\d,]+) bytes", ex).group(1)
    second = re.findall(r"their sum equals the extract's rows: (True|False)", ex)
    a_line = re.search(r"A\. wrote .*", pb).group(0)
    lines_eq = re.search(r"lines equal byte for byte: (\d+); lines changed: (\d+); rows changed (\d+); fields changed (\d+)", pb)
    b_hits = re.findall(r"   line (\d+) \(([^)]*)\), (\S+) \(order (\d+) in d13\): (.*)", pb)
    b_none = re.findall(r"   line (\d+) names (\S+) \(order \d+\) and holds no figure", pb)
    b_other = re.findall(r"^   (d13_\S+): (\d+) line\(s\)$", pb, flags=re.M)
    c_total = re.search(r"C\. files read: (\d+); lines holding a figure of a held area draft: (\d+)", pb)
    c_files = re.findall(r"^   (d16_\S+): (\d+) line\(s\) hold", pb, flags=re.M)
    c_why = re.search(r"C\. figures looked for: (\d+) forms", pb).group(1)
    removed_copies = re.findall(r"removed the held area draft's script copy (\S+): sha256 (\w+), equal", cl)
    after_path = f"{S.PARTD}/d16_public_after.out"
    c_after = re.search(r"C\. files read: (\d+); lines holding a figure of a held area draft: (\d+)", open(after_path, encoding="utf-8").read()) if os.path.exists(after_path) else None
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    o = []
    a = o.append
    a("# D16: the three drafts that entered the reading list at 01:01 UTC, re-done from the tables on the data machine")
    a("")
    a(f"Chain 805, part D, fourth run, by the method of D9 and D13. Written {now} (UTC) by `runs/c805/partd/d16_report_build.py` from `runs/c805/partd/d16_result.csv` (made {made} by `d16_run.py`; log `d16_run.out`). Internal review. "
      "Only new files were written, all under `runs/c805/partd/`: those prefixed `d16_`, and `d13_result_public.csv` as asked; no `d4_`, `d9_` or existing `d13_` file was changed; no request, no model call, no git command; the tables of `C:/Users/Shared/Documents/erw/warehouse/output/` were read and never written.")
    a("")
    a(f"The list (`C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/reading_list.csv`) has {listn} rows now. Its rows not yet run are exactly the three named; the slugs already run that are no longer in it: {gone}. Rows with `held_area` in `notes`: {held_rows}.")
    a("")
    a("## In one screen")
    a("")
    a(f"- **Same: {tally['same']} of {n}. Moved: {tally['moved']}. Could not run: {tally['could not run']}.** {exact} of {n} equal the script's own \"# Expected\" line to 6 decimals. Tolerance as D9.")
    a(f"- **Held area: {len(held)} drafts (orders {nums(held)}).** Their figures were compared and none is written: not in `d16_result.csv` (the four columns say \"{S.NOT_PRINTED}\", and so does every other place a figure would stand), not in the log, not in `d16_work/<order>/out.txt` (each line keeps its year and its observations). "
      "The list does not repeat the sentence of a held area draft (its `sentence` column says \"(not repeated here: the draft holds it)\"), so for these two the sentence compared is the finding line of the draft's own `.md`.")
    a(f"- **A check that none slipped through.** `d16_public.py` looked for {c_why} printed forms of the two drafts' values (their `.csv`, their `.md`, their script's first line, and today's values from one more run in memory) in the {c_total.group(1)} files of this run: {c_total.group(2)} lines, all in {', '.join('`' + f + '`' for f, _ in c_files) or 'no file'}"
      + (f". Those are the byte copies of the two scripts, whose first line states the draft's figures; `d16_cleanup.py` removed both copies afterwards, each only after its sha256 was found equal to the original's ({len(removed_copies)} removed). " if c_files else ". ")
      + (f"The same search after the cleanup (`d16_public_after.out`; without today's values, the extracts being gone): {c_after.group(2)} lines in {c_after.group(1)} files, a build of this report among them." if c_after else "The search after the cleanup is in `d16_public_after.out`."))
    a(f"- **Tables written after the draft:** {len(after)} (orders {nums(after)}); in each the 2026 figure differs from the draft's `.csv`, on more observations, and no full year changed. A newer full year: {sum(1 for r in R if 'a newer full year' in r['newer_full_year'])}; cannot tell: {sum(1 for r in R if 'cannot tell' in r['newer_full_year'])}.")
    a(f"- **No control for the two held area drafts.** Their tables are 1,110 MB and 1,232 MB; the extracts ({ex_bytes} bytes, removed after) hold the rows of the two authorities for the one variable each script reads, and the extract's row count was found a second way in the same pass: {' and '.join(second)}.")
    a(f"- **Scripts read first** (`d16_survey.out`): two shapes, both new; imports `sys`, `numpy`, `pandas`; no word of a write or a request. `d16_result.csv` has the columns of `d9_result.csv`: {'yes' if cols_same else 'NO'}.")
    a("")
    a("## The drafts")
    a("")
    a("| Order | Draft | Tables | On disk | Outcome | Sentence's figures | Today's figures | Expected | Years that differ from the draft's csv | Newer full year | Later years, not full | Full years | Ran on |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in R:
        a("| " + " | ".join(cell(x) for x in (
            r["order"], f"`{r['family']}/{r['slug']}`", ", ".join(f"`{t.strip()}`" for t in r["tables"].split(";")), r["on_disk"], r["outcome"], r["sentence_figures"], r["today_figures"],
            r["expected_equal_6_decimals"], r["years_differ_from_draft_csv"] + (f" (observations, {r['changed_year_observations']})" if r["changed_year_observations"] else ""),
            r["newer_full_year"], r["later_years_not_full"], r["full_years"], r["ran_on"])) + " |")
    a("")
    for r in R:
        notes = [x for x in r["note"].split("; years of the draft: ")[1:]]
        a(f"- Order {r['order']} (`{r['slug']}`): " + "; ".join(notes) + ".")
    a("")
    a("## `d13_result_public.csv`")
    a("")
    a(f"Written by `d16_public.py` (`d16_public.out`): {lines_eq.group(1)} of its lines are those of `d13_result.csv` byte for byte and {lines_eq.group(2)} are changed, the rows of `pair-side-gap-rg-midw-se`, `pair-flow-rp-can-midw` and `max-temp-wt-midw`.")
    a("")
    a(f"**One more change than asked.** {lines_eq.group(4)} fields differ, five a row, not four: the four columns named, and the `note` column. In `d13_result.csv` the `note` of each of those rows begins \"at the sentence's precision today:\" followed by the sentence's two figures; a copy that kept it would still state them. "
      f"In the public copy that clause reads \"at the sentence's precision today: {S.NOT_PRINTED}\"; the rest of `note` (years, counts of observations, percents of hours held) is unchanged. If the four columns alone are wanted, say so and the clause goes back. After the change no figure of the three drafts is left in their rows (checked by `d16_public.py`).")
    a("")
    a("## Does `d13_report.md` state a figure of the three Midwest drafts")
    a("")
    a(f"Yes, on {len(b_hits)} lines (their orders in D13 were 122, 133 and 142). It was not edited.")
    a("")
    a("| Line of `d13_report.md` | Where | Draft | What the line states |")
    a("|---|---|---|---|")
    for ln, where, slug, order, what in b_hits:
        a(f"| {ln} | {cell(where)} | `{slug}` (order {order} in D13) | {cell(what)} |")
    a("")
    a(f"Lines that name one of the three and state no figure of its measure (years, counts of observations, percents of hours, or words): {', '.join(sorted(set(x for x, _ in b_none), key=int))}.")
    a("")
    a("Not asked, said so that it is known: other `d13_` files hold figures of the three as well, by their making: `d13_result.csv`, `d13_run.out`, `d13_survey.out` (it prints each sentence and each script's first line), and under `d13_work/` the three drafts' folders (the script's byte copy and its `out.txt`). "
      f"A search by figure found at least: {'; '.join(f'`{f}` {c} line(s)' for f, c in b_other) or 'none'}. None was changed.")
    a("")
    a("## What I did not do")
    a("")
    a("- No control run on the whole tables for the two held area drafts (too large to hold); no second source; no newer vintage fetched.")
    a("- The byte copies of the two held area scripts are not kept (removed after the run, sha256 equal to the originals, which are untouched); `d16_run.py` makes them again.")
    a("- `d16_survey.out` prints the two held area scripts' code with their comment lines left out, and their `.csv` years, counts and flags, never a value.")
    a("- `hosting-pay-pay518-ny` names New York the state on a Census table; its row of the list has no `held_area` note, so its figures are printed.")
    a("- No `step_or_trend`, no Stata; memory not measured.")
    a("")
    a("## Files")
    a("")
    a("- `runs/c805/partd/d16_spec.py`, `d16_survey.py`, `d16_survey.out`, `d16_shape.py`, `d16_shape.out` (the two sentences' words, every figure masked), `d16_extract.py`, `d16_extract.out`, `d16_run.py`, `d16_run.out`, `d16_result.csv`, `d16_public.py`, `d16_public.out`, `d16_public_after.out`, `d16_debug.py` (prints to the terminal only), `d16_cleanup.py`, `d16_cleanup.out`, `d16_report_build.py`, `d16_dashcheck.py`.")
    a("- `runs/c805/partd/d13_result_public.csv`. `runs/c805/partd/d16_work/<order>/out.txt` for the three; the script's copy for `hosting-pay-pay518-ny` only.")
    text = "\n".join(o) + "\n"
    bad = [c for c in (chr(0x2014), chr(0x2013)) if c in text]
    assert not bad, "a dash of the forbidden kind is in the report"
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {OUT}: {len(text.splitlines())} lines, {len(text)} characters; forbidden dashes: {len(bad)}")
    print(f"tally {tally}; held {nums(held)}; exact {exact}; after {nums(after)}; d13_report lines with a figure: {[x[0] for x in b_hits]}; c before {c_total.group(2)} in {[f for f, _ in c_files]}; c after {c_after.group(2) if c_after else 'not yet run'}")


if __name__ == "__main__":
    main()
