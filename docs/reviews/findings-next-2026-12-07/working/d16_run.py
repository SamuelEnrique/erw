"""Part D, fourth run (chain 805): the reproduce.py of each of the three drafts that entered the reading list at
01:01 UTC on 7 December 2026, run again on the tables of the data machine, by the method of d9_run.py and d13_run.py.

For each draft (d16_spec.SLUGS, matched by slug):
  1. its reproduce.py is copied, byte for byte, to runs/c805/partd/d16_work/<order>/ (the original under docs/ is
     only read; each script was read first, d16_survey.out);
  2. the copy is run in this process (runpy, stdout and stderr captured): on the disk table itself, or on the
     extract d16_extract.py made of it when the table is over 100 MB;
  3. its printed lines (year, figure, observations) are compared with the figures the sentence states, with the
     script's own "# Expected" line and, year by year, with the draft's .csv;
  4. a year later than the sentence's last year that today's run prints is tested for fullness by the draft's own
     rule (d9_run.full_rule, imported).

A HELD AREA draft (d16_spec.held: the two ba-co2-intensity drafts, and any draft whose row of the list has held_area
in its notes) is run and compared like the others, and NO figure of it is written anywhere: not in this log, not
in d16_work/<order>/out.txt (the figure of each line is replaced), not in d16_result.csv, whose columns
sentence_figures, today_figures, changed_year_figures and only_today_figures say "not printed (held area)". Years,
counts of observations and yes or no answers are written.

Tolerance, as d9_run.py: a figure is the "same" when today's value, written with the number of decimals the
sentence prints, is the sentence's own text; or, at a tie of rounding, when the draft's own .csv value equals
today's at 6 decimals and itself prints as the sentence.

Helpers are imported from d9_run.py (its main() does not run on import); no d4_, d9_ or d13_ file is changed and no
bytecode file is written. Writes only under runs/c805/partd/ (d16_work/, d16_result.csv). No request, no lock.

Run: python d16_run.py > d16_run.out 2>&1
"""
import csv
import os
import re
import shutil
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402
from d9_run import STD, WINDOW, as_printed, decimals, draft_csv, full_rule, mtime, now, run_copy, same6, sha, year_lines  # noqa: E402

NP = S.NOT_PRINTED


def main():
    R = S.the_three()
    d9_cols = S.no_hash_lines(f"{S.PARTD}/d9_result.csv")[0].split(",")
    print(f"# d16_run.py, started {now()}. The list: {S.LIST}. Drafts: {len(R)} of {len(S.SLUGS)} named. Tables: {S.TABLES} (read only).")
    print(f"# Held area drafts (no figure written): {[r['slug'] for r in R if S.held(r)]}")
    results = []
    for r in R:
        o = int(r["order"])
        held = S.held(r)
        t0 = time.time()
        base = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}"
        work = f"{S.WORK}/{o}"
        os.makedirs(work, exist_ok=True)
        copy = f"{work}/{r['slug']}.reproduce.py"
        shutil.copyfile(base + ".reproduce.py", copy)
        src = open(copy, encoding="utf-8").read()
        head, rows, computed = draft_csv(base + ".csv")
        usage = re.search(r"python \{this file\} (.*)", src)
        tables = re.findall(r"<([a-z0-9_]+)\.csv>", usage.group(1)) if usage else []
        on_disk = [os.path.exists(S.table_path(t)) for t in tables]
        print(f"\n== {o} {r['family']}/{r['slug']} ({r['draft_id']}, candidate {r['candidate']}, region {r['region']}); held area: {'yes' if held else 'no'}; the list's notes: {r.get('notes')!r}")
        print(f"script: {base}.reproduce.py; copy {copy}; sha256 equal: {sha(copy) == sha(base + '.reproduce.py')}")
        listed = sorted(set(t.strip() for t in re.split(r"[;,]", r["tables"]) if t.strip()))
        print(f"tables: {len(tables)}; the list's tables column names the same set: {listed == sorted(set(tables))}")
        need, dates, used_extract = [], [], False
        for t, ok in zip(tables, on_disk):
            p = S.table_path(t)
            if not ok:
                print(f"table: {t}: NOT on disk")
                dates.append("")
                need.append(p)
                continue
            dates.append(mtime(p))
            big = os.path.getsize(p) > S.BIG_BYTES
            if big and t not in S.EXTRACT:
                print(f"NOTE {t} is over 100 MB and has no extract planned")
            if big and t in S.EXTRACT:
                used_extract = True
                need.append(S.extract_path(t))
                how = f"extract {os.path.basename(S.extract_path(t))} (rows passing: {S.EXTRACT[t][2]}; every column)"
            else:
                need.append(p)
                how = "the disk file itself"
            print(f"table: {t}: on disk yes, {os.path.getsize(p):,} bytes, file date {dates[-1]}; run on {how}")
        std_cols = bool(rows) and all(c in rows[0] for c in ("year", "value", "n_observations", "full_year"))
        years = [int(float(x["year"])) for x in rows] if std_cols else []
        fullset = {int(float(x["year"])) for x in rows if str(x.get("full_year")) == "1"} if std_cols else set()
        newer = [bool(computed) and bool(x) and x > computed for x in dates]
        print(f"draft csv: {base}.csv: {len(rows)} rows, years {min(years) if years else ''} to {max(years) if years else ''}, full years (full_year=1): {len(fullset)}; computed {computed}; "
              f"a table file written after it: {'yes' if any(newer) else 'no'}")
        md = open(base + ".md", encoding="utf-8").read() if os.path.exists(base + ".md") else ""
        mdm = re.search(r"\*\*The finding\.\*\* (.*)", md)
        md_same = bool(mdm) and mdm.group(1).strip() == r["sentence"].strip()
        # The list does not repeat the sentence of a held area draft (its sentence column says so in words): for such
        # a draft the sentence compared is the finding line of the draft's own .md, read here and never written.
        sentence, sentence_from = r["sentence"], "the list's sentence column"
        if held and not STD.search(sentence) and mdm:
            sentence, sentence_from = mdm.group(1).strip(), "the finding line of the draft's .md (the list's sentence column holds no figure for a held area draft: " + repr(r["sentence"].strip()) + ")"
        print(f"sentence (the list's): {NP if held else r['sentence']}")
        print(f"the sentence compared is: {sentence_from}")
        print(f"the draft's .md states the list's sentence: {'yes' if md_same else ('not compared: the list withholds it' if sentence is not r['sentence'] else 'NO')}")

        missing = [t for t, ok in zip(tables, on_disk) if not ok]
        nofile = [p for p in need if not os.path.exists(p)]
        if missing or nofile or not tables:
            stdout, stderr, fail = "", "", f"table or extract missing: {missing or nofile or 'the script names no table'}"
        else:
            stdout, stderr, fail = run_copy(copy, need)
        got = year_lines(stdout)
        with open(f"{work}/out.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# {r['slug']}.reproduce.py (a copy) run {now()} by runs/c805/partd/d16_run.py on: {'; '.join(need)}\n")
            if held:
                f.write("# held area: the figure of each line is not printed; the year and the observations are\n")
                for ln in stdout.splitlines():
                    p = ln.split()
                    f.write(f"{p[0]} [figure not printed, held area] {p[2]}\n" if len(p) == 3 and re.fullmatch(r"\d{4}", p[0]) else "[held area: line not printed]\n")
            else:
                f.write(stdout)
            if stderr.strip():
                f.write("# stderr: " + (f"{len(stderr.splitlines())} line(s), not printed (held area)\n" if held else "\n" + stderr))
            if fail:
                f.write("# FAILED:\n" + (fail.strip().splitlines()[-1][:200] if held else fail) + "\n")
        secs = time.time() - t0

        sent, today, detail, outcome, exact6 = "", "", [], "", ""
        changed, new, gone, obs, nonly = [], [], [], [], []
        newer_full, later_not_full, rule_words, window_note, odd = "", "", "", "", []
        dv0 = {int(float(x["year"])): float(x["value"]) for x in rows} if std_cols else {}
        exp = re.search(r"^# Expected: (\d{4}) (-?[\d.]+), (\d{4}) (-?[\d.]+)", src.splitlines()[0])
        m = STD.search(sentence)
        if sentence is not r["sentence"]:
            detail.append("the sentence compared is the finding line of the draft's .md: the list does not repeat a held area draft's sentence")
        unprinted =[ln for ln in stdout.splitlines() if ln.strip() and not (len(ln.split()) == 3 and re.fullmatch(r"\d{4}", ln.split()[0]))]
        if unprinted:
            detail.append(f"{len(unprinted)} line(s) of the output are not 'year figure observations'")
        if secs > 600:
            detail.append(f"took {secs:.0f} s, over the ten-minute limit")
        if fail:
            outcome = "could not run"
            detail.append(fail.strip().splitlines()[-1][:200] if fail.strip() else "failed")
        elif not m:
            outcome = "could not run"
            detail.append("the sentence is not of the two-year shape")
        else:
            tok2, y2, tok1, y1, unit = m.group(1), int(m.group(3)), m.group(4), int(m.group(6)), m.group(2)
            sent = f"{y2}: {tok2}; {y1}: {tok1} ({unit})"
            detail.append(f"the sentence compares {y2} with {y1} ({unit})")
            if str(y1) != r["first_year"] or str(y2) != r["last_year"]:
                detail.append(f"the list's first_year and last_year ({r['first_year']}, {r['last_year']}) are not the sentence's ({y1}, {y2})")
            if y1 not in got or y2 not in got:
                outcome = "moved"
                detail.append("today's run prints no row for " + ", ".join(str(y) for y in (y1, y2) if y not in got))
                today = "; ".join(f"{y}: {got[y][0]:.6f}" if y in got else f"{y}: no row" for y in (y2, y1))
            else:
                v2, v1 = got[y2][0], got[y1][0]
                today = f"{y2}: {v2:.6f}; {y1}: {v1:.6f}"
                p2, p1 = as_printed(v2, decimals(tok2)), as_printed(v1, decimals(tok1))
                if not held:
                    detail.append(f"at the sentence's precision today: {y2}: {p2}; {y1}: {p1}")
                okf = []
                for y, v, tok, p in ((y2, v2, tok2, p2), (y1, v1, tok1, p1)):
                    if p == tok:
                        okf.append(True)
                    elif y in dv0 and same6(dv0[y], v) and as_printed(dv0[y], decimals(tok)) == tok:
                        okf.append(True)
                        detail.append(f"a tie in rounding at {y}, not a move: the draft's .csv value equals today's at 6 decimals and rounds to the sentence's text"
                                      + ("" if held else f" (today {v:.6f} rounds to {p}; the .csv holds {dv0[y]!r}, which rounds to {tok})"))
                    else:
                        okf.append(False)
                detail.append(f"at the sentence's precision, today's figure is the sentence's text: {y2}: {'yes' if okf[0] else 'no'}; {y1}: {'yes' if okf[1] else 'no'}")
                outcome = "same" if all(okf) else "moved"
                if exp:
                    exact6 = "yes" if (same6(v1, float(exp.group(2))) and same6(v2, float(exp.group(4)))
                                       and int(exp.group(1)) == y1 and int(exp.group(3)) == y2) else "no"
                    if exact6 == "no" and not held:
                        detail.append(f"the script's own Expected line: {exp.group(1)} {exp.group(2)}, {exp.group(3)} {exp.group(4)}")
                else:
                    exact6 = "no Expected line"
            kind, rule_words, test = full_rule(src, rows if std_cols else [], got)
            later = sorted(y for y in got if y > y2)
            nf, cant, notf = [], [], []
            for y in later:
                t = test(y)
                fig = "figure not printed, held area" if held else f"{got[y][0]:.6f}"
                if t is True:
                    nf.append(f"a newer full year: {y}, {fig}")
                elif t is None:
                    cant.append(f"cannot tell: {y}, {fig}")
                else:
                    notf.append(f"{y} ({got[y][1]:g} observations)")
            newer_full = "; ".join(nf + cant) if (nf or cant) else "none"
            later_not_full = "; ".join(notf) if notf else "none"
            win = WINDOW.search(src)
            if win and int(win.group(2)) < S.YEAR_UNDER_WAY - 1:
                newer_full = f"cannot tell: the script prints no year after {win.group(2)}"
                window_note = f"the script's window ends at {win.group(2)}: its output cannot show a later year"
            elif win:
                window_note = f"the script's window ends at {win.group(2)}, the last full calendar year: no later year can be full yet"
            if std_cols:
                ns = {int(float(x["year"])): float(x["n_observations"]) for x in rows}
                fy = sorted(fullset)
                top = max(ns.values())
                odd.append(f"full years in the .csv: {len(fy)} ({fy[0]} to {fy[-1]}); the list's years column: {r.get('years')}")
                early = [f"{y} ({ns[y]:g} observations)" for y in sorted(ns) if y < fy[0]]
                odd.append("an earlier year is held and not full: " + ("; ".join(early) if early else "none"))
                gaps = [y for y in range(fy[0], fy[-1] + 1) if y not in fullset]
                if gaps:
                    odd.append(f"a year between the first and last full year is not full: {gaps}")
                if len(set(ns.values())) > 1:
                    thin = min(fy, key=lambda y: ns[y])
                    odd.append(f"thinnest full year: {thin}, {ns[thin]:g} of the fullest year's {top:g} observations ({100 * ns[thin] / top:.1f} percent); "
                               f"the sentence's first year {y1}: {ns.get(y1, float('nan')):g} ({100 * ns.get(y1, float('nan')) / top:.1f} percent); its last year {y2}: {ns.get(y2, float('nan')):g} ({100 * ns.get(y2, float('nan')) / top:.1f} percent)")
                else:
                    odd.append("every year prints one observation: whether a year is full cannot be read from the script's output")
                if y1 != fy[0] or y2 != fy[-1]:
                    odd.append(f"the sentence's years ({y1}, {y2}) are not the first and last full year of the .csv ({fy[0]}, {fy[-1]})")
        if std_cols and not fail:
            dn = {int(float(x["year"])): float(x["n_observations"]) for x in rows if x.get("n_observations") not in (None, "")}
            for y in sorted(set(dv0) | set(got)):
                if y in dv0 and y in got:
                    if not same6(dv0[y], got[y][0]):
                        changed.append((y, dv0[y], got[y][0]))
                        obs.append(f"{y}: {dn[y]:g} then, {got[y][1]:g} today" if y in dn else f"{y}: {got[y][1]:g} today")
                    elif y in dn and abs(dn[y] - got[y][1]) > 1e-6:
                        nonly.append(f"{y}: {dn[y]:g} then, {got[y][1]:g} today")
                elif y in got:
                    new.append((y, got[y][0]))
                else:
                    gone.append((y, dv0[y]))
        ch_words = "; ".join(f"{y} ({'a FULL year of the draft' if y in fullset else 'not full in the draft'}): {a:.6f} then, {b:.6f} today" for y, a, b in changed)
        new_words = "; ".join(f"{y}: {v:.6f} on {got[y][1]:g} observations" for y, v in new)
        differ = []
        if changed:
            differ.append("changed: " + ", ".join(f"{y}{' (a full year of the draft)' if y in fullset else ''}" for y, _, _ in changed))
        if new:
            differ.append("only in today's run: " + ", ".join(str(y) for y, _ in new))
        if gone:
            differ.append("only in the draft's csv: " + ", ".join(str(y) for y, _ in gone))
        differ_words = "; ".join(differ) if differ else ("none" if std_cols and not fail else "not compared")
        full_changed = [y for y, _, _ in changed if y in fullset]

        print(f"sentence's figures: {NP if held else sent}")
        print(f"today's figures:    {NP if held else today}")
        for x in detail:
            print(f"  {x}")
        print(f"OUTCOME: {outcome}; equal to the script's own expected figures at 6 decimals: {exact6 or 'not compared'}")
        print(f"year by year against the draft's csv (6 decimals): {differ_words}; a full year of the draft changed: {full_changed or 'none'}")
        if changed:
            print(f"  changed: {NP + ' for ' + ', '.join(str(y) for y, _, _ in changed) if held else ch_words}")
            print(f"  observations of the changed years: {'; '.join(obs)}")
        if new:
            print("  only in today's run: " + (NP + " for " + ", ".join(f"{y} ({got[y][1]:g} observations)" for y, _ in new) if held else new_words))
        if gone:
            print("  only in the draft's csv: " + ", ".join(str(y) for y, _ in gone))
        if nonly:
            print(f"  same figure, other observations: {'; '.join(nonly)}")
        print(f"a newer full year than the sentence's last: {newer_full or 'not looked for'}; later years not full: {later_not_full or 'not looked for'}; the rule: {rule_words or 'none'}")
        if window_note:
            print(f"year window: {window_note}")
        for x in odd:
            print(f"years of the draft: {x}")
        if stderr.strip():
            print(f"stderr of the script: {str(len(stderr.splitlines())) + ' line(s), not printed (held area)' if held else stderr.strip()[:400]}")
        print(f"time {secs:.1f} s; {now()}")
        sys.stdout.flush()
        results.append({
            "order": o, "family": r["family"], "slug": r["slug"], "tables": "; ".join(dict.fromkeys(tables)),
            "on_disk": "yes" if tables and all(on_disk) else "no: " + "; ".join(missing), "outcome": outcome,
            "sentence_figures": NP if held else sent, "today_figures": NP if held else today, "expected_equal_6_decimals": exact6,
            "years_differ_from_draft_csv": differ_words, "newer_full_year": newer_full,
            "later_years_not_full": later_not_full, "full_year_rule": rule_words, "year_window": window_note,
            "changed_year_figures": NP if held else ch_words, "changed_year_observations": "; ".join(obs),
            "only_today_figures": NP if held else new_words,
            "same_figure_other_observations": "; ".join(nonly) or "none",
            "points": len(rows), "first_year": min(years) if years else "", "last_year": max(years) if years else "", "full_years": len(fullset) if std_cols else "",
            "table_file_date_utc": "; ".join(dict.fromkeys(dates)), "draft_computed_utc": computed,
            "table_written_after_draft": "yes" if any(newer) else "no",
            "ran_on": "extract of the disk table" if used_extract else "the disk table itself",
            "control": ("not run (the tables are too large to hold whole)" if used_extract else ""),
            "seconds": f"{secs:.1f}", "candidate": r["candidate"], "region": r["region"], "draft_id": r["draft_id"],
            "note": "; ".join((["held area: no figure of this draft is written"] if held else []) + detail + ["years of the draft: " + x for x in odd]),
        })

    cols = list(results[0].keys())
    print(f"\ncolumns equal to d9_result.csv's, in order: {cols == d9_cols}")
    path = f"{S.PARTD}/d16_result.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("# Part D, fourth run (chain 805): the three drafts that entered the reading list (findings-next-2026-12-07/reading_list.csv) at 01:01 UTC on 7 December 2026,\n")
        f.write(f"# each reproduce.py run again on the tables of C:/Users/Shared/Documents/erw/warehouse/output (read only). Made {now()} by runs/c805/partd/d16_run.py; log runs/c805/partd/d16_run.out.\n")
        f.write("# One row a draft; order is the list's new order; the columns are those of d9_result.csv. outcome: same (today's figures, at the decimals the sentence prints, are the sentence's), moved, or could not run.\n")
        f.write("# A held area draft (EIA's rows for the area of a held grid): its figures were compared and none is in this file: sentence_figures, today_figures, changed_year_figures and only_today_figures say 'not printed (held area)'.\n")
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    tally = {}
    for x in results:
        tally[x["outcome"]] = tally.get(x["outcome"], 0) + 1
    print(f"== tally over {len(results)} drafts: {tally}")
    for x in results:
        print(f"{x['order']} {x['slug']}: {x['outcome']}; expected at 6 decimals {x['expected_equal_6_decimals']}; years that differ: {x['years_differ_from_draft_csv']}; "
              f"newer full year: {x['newer_full_year']}; table written after the draft: {x['table_written_after_draft']}; ran on {x['ran_on']}")
    print(f"seconds, summed: {sum(float(x['seconds']) for x in results):.1f}")
    print(f"result table: {path}")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
