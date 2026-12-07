"""Part D, third run (chain 805): the reproduce.py of each of the reading list's 27 new drafts, run again on the
tables of the data machine, by the method of d9_run.py.

The new drafts: the rows of d13_spec.LIST whose slug is not in d9_result.csv. For each:
  1. its reproduce.py is copied, byte for byte, to runs/c805/partd/d13_work/<order>/ (the original under docs/ is
     only read; every script's shape was read first, d13_survey.out);
  2. the copy is run in this process (runpy, sys.argv set to the table paths, stdout and stderr captured): on the
     disk table itself, or on the extract d13_extract.py made of it when the table is over 100 MB;
  3. its printed lines (year, figure, observations) are kept as d13_work/<order>/out.txt and compared with the
     figures the sentence states, with the script's own "# Expected" line and, year by year, with the draft's .csv;
  4. a year later than the sentence's last year that today's run prints is tested for fullness by the draft's own
     rule, as d9_run.py did (its full_rule, imported); a full one is reported with its figure, and "cannot tell"
     where every year prints one observation;
  5. for these short drafts, what the draft's .csv says of its years: how many are full, whether an earlier year is
     held and not full, and the thinnest full year.

Two drafts are events (one year's window against the mean of the same days in the other years): their sentence is
read as d4_run.py read the forty's events (its two regular expressions are copied here). For them a variant of the
copy (d13_work/<order>/window_hours.variant.py, NOT the draft's script: its 90 percent rule lifted, the hours the
window needs printed) shows the hours each year's window holds, to say why a year is not printed.

Tolerance, as d9_run.py: a figure is the "same" when today's value, written with the number of decimals the
sentence prints, is the sentence's own text; or, at a tie of rounding, when the draft's own .csv value equals
today's at 6 decimals and itself prints as the sentence. A draft is "same" when every figure of its sentence is;
"moved" when the script ran and at least one is not; "could not run" otherwise.

Helpers are imported from d9_run.py (its main() does not run on import); no d9_ file is changed, and no bytecode
file is written. Writes only under runs/c805/partd/ (d13_work/, d13_result.csv). No request, no lock, no model.

Run: python d13_run.py > d13_run.out 2>&1
"""
import csv
import os
import re
import shutil
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d13_spec as S  # noqa: E402
from d9_run import STD, WINDOW, as_printed, decimals, draft_csv, full_rule, mtime, now, run_copy, same6, sha, year_lines  # noqa: E402

# copied from runs/c805/partd/d4_run.py (lines 112 to 114)
EVENT = re.compile(r"was ([\d,]+) MW, ([\d.]+) percent above the mean of the same days' highest hours in the other (\d+) years held, "
                   r"(\d{4}) to (\d{4}) \(([\d,]+) MW\)")
EVENT_DAYS = re.compile(r"from \d+ \w+ (\d{4}) to")
EVENT_RULE = "    if len(s) >= 0.9 * need:\n        print(y, round(float(s['demand_mw'].max()), 6), len(s))"
EVENT_VARIANT = "    print(y, round(float(s['demand_mw'].max()), 6), len(s), need)"


def main():
    R = S.new_drafts()
    d9_cols = S.no_hash_lines(S.D9_RESULT)[0].split(",")
    print(f"# d13_run.py, started {now()}. The list: {S.LIST}. New drafts (slug not in d9_result.csv): {len(R)}. Tables: {S.TABLES} (read only).")
    print("# Tolerance: 'same' when today's figure, written with the decimals the sentence prints, is the sentence's own text (or a tie of rounding, as d9_run.py).")
    results, outputs, extract_run = [], {}, []
    for r in R:
        o = int(r["order"])
        t0 = time.time()
        base = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}"
        work = f"{S.WORK}/{o}"
        os.makedirs(work, exist_ok=True)
        copy = f"{work}/{r['slug']}.reproduce.py"
        shutil.copyfile(base + ".reproduce.py", copy)
        src = open(copy, encoding="utf-8").read()
        head, rows, computed = draft_csv(base + ".csv")
        tables, how_tables = S.usage_tables(src, head)
        on_disk = [os.path.exists(S.table_path(t)) for t in tables]
        print(f"\n== {o} {r['family']}/{r['slug']} ({r['draft_id']}, candidate {r['candidate']}, region {r['region']})")
        print(f"script: {base}.reproduce.py; copy {copy}; sha256 equal: {sha(copy) == sha(base + '.reproduce.py')}")
        held = S.HELD_WORDS.search(r["sentence"] + " " + src)
        if held:
            print(f"NOTE a held grid's name is in the sentence or the script: {held.group(0)}")
        listed = sorted(set(t.strip() for t in re.split(r"[;,]", r["tables"]) if t.strip()))
        print(f"tables ({how_tables}): {len(tables)}; the list's tables column names the same set: {listed == sorted(set(tables))}")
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
            print(f"table: {t}: on disk yes, {os.path.getsize(p):,} bytes, file date {dates[-1]}; run on {how[:330]}")
        if used_extract:
            extract_run.append(o)
        flagcol = "full_year" if (rows and "full_year" in rows[0]) else ("event_year" if (rows and "event_year" in rows[0]) else "")
        std_cols = bool(rows) and flagcol == "full_year" and all(c in rows[0] for c in ("year", "value", "n_observations"))
        yearly = bool(rows) and flagcol != "" and all(c in rows[0] for c in ("year", "value", "n_observations"))
        years = [int(float(x["year"])) for x in rows] if yearly else []
        fullset = {int(float(x["year"])) for x in rows if str(x.get("full_year")) == "1"} if std_cols else set()
        newer = [bool(computed) and bool(x) and x > computed for x in dates]
        print(f"draft csv: {base}.csv: {len(rows)} rows, years {min(years) if years else ''} to {max(years) if years else ''}, flag column {flagcol or 'none'}, "
              f"full years (full_year=1): {len(fullset) if std_cols else 'no full_year column'}; computed {computed}; a table file written after it: {'yes' if any(newer) else 'no'}")
        md = open(base + ".md", encoding="utf-8").read() if os.path.exists(base + ".md") else ""
        mdm = re.search(r"\*\*The finding\.\*\* (.*)", md)
        print(f"sentence (the list's): {r['sentence']}")
        print(f"the draft's .md states the same sentence: {'yes' if mdm and mdm.group(1).strip() == r['sentence'].strip() else 'NO: ' + (mdm.group(1).strip() if mdm else 'no finding line')}")

        missing = [t for t, ok in zip(tables, on_disk) if not ok]
        nofile = [p for p in need if not os.path.exists(p)]
        if missing or nofile or not tables:
            stdout, stderr, fail = "", "", f"table or extract missing: {missing or nofile or 'the script names no table'}"
        else:
            stdout, stderr, fail = run_copy(copy, need)
        outputs[o] = stdout
        got = year_lines(stdout)
        with open(f"{work}/out.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# {r['slug']}.reproduce.py (a copy) run {now()} by runs/c805/partd/d13_run.py on: {'; '.join(need)}\n")
            f.write(stdout)
            if stderr.strip():
                f.write("# stderr:\n" + stderr)
            if fail:
                f.write("# FAILED:\n" + fail + "\n")
        secs = time.time() - t0

        sent, today, detail, outcome, exact6 = "", "", [], "", ""
        changed, new, gone, obs, nonly = [], [], [], [], []
        newer_full, later_not_full, rule_words, window_note, odd = "", "", "", "", []
        dv0 = {int(float(x["year"])): float(x["value"]) for x in rows} if yearly else {}
        lines2 = src.splitlines()[:2]
        exp = re.search(r"^# Expected: (\d{4}) (-?[\d.]+), (\d{4}) (-?[\d.]+)", lines2[0])
        ev = EVENT.search(r["sentence"])
        m = STD.search(r["sentence"])
        unprinted = [ln for ln in stdout.splitlines() if ln.strip() and not (len(ln.split()) == 3 and re.fullmatch(r"\d{4}", ln.split()[0]))]
        if unprinted:
            detail.append(f"{len(unprinted)} line(s) of the output are not 'year figure observations'")
        if held:
            detail.append(f"held grid word in the sentence or the script: {held.group(0)}")
        if secs > 600:
            detail.append(f"took {secs:.0f} s, over the ten-minute limit")
        if fail:
            outcome = "could not run"
            detail.append(fail.strip().splitlines()[-1] if fail.strip() else "failed")
        elif ev:
            ev_year = int(EVENT_DAYS.search(r["sentence"]).group(1))
            want_peak, want_pct, want_n, y_a, y_b, want_mean = ev.group(1), ev.group(2), int(ev.group(3)), int(ev.group(4)), int(ev.group(5)), ev.group(6)
            others = [v for y, (v, _) in got.items() if y != ev_year]
            sent = f"{ev_year}: {want_peak} MW; {want_pct} percent above the mean of the other {want_n} years, {y_a} to {y_b} ({want_mean} MW)"
            if ev_year not in got or not others:
                outcome = "moved"
                detail.append(f"today's run prints no row for {ev_year}" if ev_year not in got else "no other year printed")
            else:
                peak, mean = got[ev_year][0], sum(others) / len(others)
                pct = 100 * (peak / mean - 1)
                oy = sorted(y for y in got if y != ev_year)
                today = f"{ev_year}: {peak:.6f} MW; {pct:.6f} percent above the mean of the other {len(others)} years, {min(oy)} to {max(oy)} ({mean:.6f} MW)"
                ok = (as_printed(peak, 0) == want_peak and as_printed(pct, decimals(want_pct)) == want_pct and as_printed(mean, 0) == want_mean
                      and len(others) == want_n and min(oy) == y_a and max(oy) == y_b)
                outcome = "same" if ok else "moved"
                detail.append(f"at the sentence's precision today: {ev_year}: {as_printed(peak, 0)} MW; {as_printed(pct, decimals(want_pct))} percent; mean {as_printed(mean, 0)} MW; other years {len(others)}, {min(oy)} to {max(oy)}")
                claim = re.search(r"mean of the other years, ([\d.]+) MW", " ".join(lines2))
                e_ok = bool(exp) and int(exp.group(1)) in got and int(exp.group(3)) in got and same6(got[int(exp.group(1))][0], float(exp.group(2))) and same6(got[int(exp.group(3))][0], float(exp.group(4)))
                exact6 = "yes" if (claim and same6(mean, float(claim.group(1))) and e_ok) else "no"
                if exact6 == "no":
                    detail.append(f"the script's own lines: {lines2[0][:120]} / {lines2[1][:120]}")
            # an event draft: the script prints a year only when its window holds at least 90 percent of its hours
            rule_words = "an event: the script prints a year only when its window of days holds at least 90 percent of its hours"
            later = sorted(y for y in got if years and y > max(years))
            newer_full = "; ".join(f"a newer full year: {y}, {got[y][0]:.6f}" for y in later) if later else "none"
            later_not_full = "none"
            window_note = f"an event of {ev_year}: the years after it that the run prints ({', '.join(str(y) for y in sorted(got) if y > ev_year) or 'none'}) are already among the sentence's other years"
            # the variant: hours held in each year's window, the 90 percent rule lifted
            if src.count(EVENT_RULE) == 1:
                vpath = f"{work}/window_hours.variant.py"
                with open(vpath, "w", encoding="utf-8", newline="\n") as f:
                    f.write(src.replace(EVENT_RULE, EVENT_VARIANT))
                vout, verr, vfail = run_copy(vpath, need)
                with open(f"{work}/window_hours.out.txt", "w", encoding="utf-8", newline="\n") as f:
                    f.write(f"# NOT the draft's script: a variant by runs/c805/partd/d13_run.py (the 90 percent rule lifted; columns year, highest hour, hours held, hours the window needs), run {now()}\n")
                    f.write(vout + ("# FAILED:\n" + vfail + "\n" if vfail else ""))
                vrows = [ln.split() for ln in vout.splitlines() if len(ln.split()) == 4]
                agree = (not vfail) and all(int(p[0]) in got or int(p[2]) < 0.9 * int(p[3]) for p in vrows) and all(any(int(p[0]) == y and same6(float(p[1]), got[y][0]) for p in vrows) for y in got)
                left = [f"{p[0]}: {p[2]} of {p[3]} hours" for p in vrows if int(p[0]) not in got]
                odd.append(f"years the table holds for the window: {', '.join(p[0] for p in vrows)}; printed by the script: {', '.join(str(y) for y in sorted(got))}; "
                           f"left out by its 90 percent rule: {'; '.join(left) or 'none'} (from the variant; it gives the script's own years again: {agree})")
            else:
                odd.append("no variant made (the script's two lines are not of the expected form)")
        elif not m:
            outcome = "could not run"
            detail.append("the sentence is neither of the two-year shape nor of the event shape")
        else:
            tok2, y2, tok1, y1, unit = m.group(1), int(m.group(3)), m.group(4), int(m.group(6)), m.group(2)
            sent = f"{y2}: {tok2}; {y1}: {tok1} ({unit})"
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
                detail.append(f"at the sentence's precision today: {y2}: {p2}; {y1}: {p1}")
                okf = []
                for y, v, tok, p in ((y2, v2, tok2, p2), (y1, v1, tok1, p1)):
                    if p == tok:
                        okf.append(True)
                    elif y in dv0 and same6(dv0[y], v) and as_printed(dv0[y], decimals(tok)) == tok:
                        okf.append(True)
                        detail.append(f"a tie in rounding, not a move: {y} prints {v:.6f} today (6 decimals), which rounds to {p}; the draft's .csv holds {dv0[y]!r}, equal at 6 decimals, which rounds to the sentence's {tok}")
                    else:
                        okf.append(False)
                outcome = "same" if all(okf) else "moved"
                if exp:
                    exact6 = "yes" if (same6(v1, float(exp.group(2))) and same6(v2, float(exp.group(4)))
                                       and int(exp.group(1)) == y1 and int(exp.group(3)) == y2) else "no"
                    if exact6 == "no":
                        detail.append(f"the script's own Expected line: {exp.group(1)} {exp.group(2)}, {exp.group(3)} {exp.group(4)}")
                else:
                    exact6 = "no Expected line"
            # ---- a newer full year (d9_run.full_rule)
            kind, rule_words, test = full_rule(src, rows if std_cols else [], got)
            later = sorted(y for y in got if y > y2)
            nf, cant, notf = [], [], []
            for y in later:
                t = test(y)
                if t is True:
                    nf.append(f"a newer full year: {y}, {got[y][0]:.6f}")
                elif t is None:
                    cant.append(f"cannot tell: {y}, {got[y][0]:.6f}")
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
            # ---- what the draft's .csv says of its years (these are drafts of six or seven full years)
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
                odd.append("the sentence calls its first year: " + (re.search(r"in \d{4}, (the first [^.]*)\.", r["sentence"]).group(1) if re.search(r"in \d{4}, (the first [^.]*)\.", r["sentence"]) else "no such words"))
        if yearly and not fail:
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
        tag = lambda y: ("a FULL year of the draft" if y in fullset else "not full in the draft") if std_cols else "a year of the event's file"  # noqa: E731
        ch_words = "; ".join(f"{y} ({tag(y)}): {a:.6f} then, {b:.6f} today" for y, a, b in changed)
        differ = []
        if changed:
            differ.append("changed: " + ", ".join(f"{y}{' (a full year of the draft)' if y in fullset else ''}" for y, _, _ in changed))
        if new:
            differ.append("only in today's run: " + ", ".join(str(y) for y, _ in new))
        if gone:
            differ.append("only in the draft's csv: " + ", ".join(str(y) for y, _ in gone))
        differ_words = "; ".join(differ) if differ else ("none" if yearly and not fail else "not compared")

        print(f"sentence's figures: {sent}")
        print(f"today's figures:    {today}")
        for x in detail:
            print(f"  {x}")
        print(f"OUTCOME: {outcome}; equal to the script's own expected figures at 6 decimals: {exact6 or 'not compared'}")
        print(f"year by year against the draft's csv (6 decimals): {differ_words}")
        if changed:
            print(f"  changed: {ch_words}")
            print(f"  observations of the changed years: {'; '.join(obs)}")
        if new:
            print("  only in today's run: " + "; ".join(f"{y}: {v:.6f} on {got[y][1]:g} observations" for y, v in new))
        if gone:
            print("  only in the draft's csv: " + "; ".join(f"{y}: {v:.6f}" for y, v in gone))
        if nonly:
            print(f"  same figure, other observations: {'; '.join(nonly)}")
        print(f"a newer full year than the sentence's last: {newer_full or 'not looked for'}; later years not full: {later_not_full or 'not looked for'}; the rule: {rule_words or 'none'}")
        if window_note:
            print(f"year window: {window_note}")
        for x in odd:
            print(f"short draft: {x}")
        if stderr.strip():
            print(f"stderr of the script: {stderr.strip()[:400]}")
        print(f"time {secs:.1f} s; {now()}")
        sys.stdout.flush()
        results.append({
            "order": o, "family": r["family"], "slug": r["slug"], "tables": "; ".join(dict.fromkeys(tables)),
            "on_disk": "yes" if tables and all(on_disk) else "no: " + "; ".join(missing), "outcome": outcome,
            "sentence_figures": sent, "today_figures": today, "expected_equal_6_decimals": exact6,
            "years_differ_from_draft_csv": differ_words, "newer_full_year": newer_full,
            "later_years_not_full": later_not_full, "full_year_rule": rule_words, "year_window": window_note,
            "changed_year_figures": ch_words, "changed_year_observations": "; ".join(obs),
            "only_today_figures": "; ".join(f"{y}: {v:.6f} on {got[y][1]:g} observations" for y, v in new),
            "same_figure_other_observations": "; ".join(nonly) or "none",
            "points": len(rows), "first_year": min(years) if years else "", "last_year": max(years) if years else "", "full_years": len(fullset) if std_cols else "",
            "table_file_date_utc": "; ".join(dict.fromkeys(dates)), "draft_computed_utc": computed,
            "table_written_after_draft": "yes" if any(newer) else "no",
            "ran_on": "extract of the disk table" if used_extract else "the disk table itself", "control": "",
            "seconds": f"{secs:.1f}", "candidate": r["candidate"], "region": r["region"], "draft_id": r["draft_id"],
            "note": "; ".join(detail + ["short draft: " + x for x in odd]),
        })

    print("\n== control: the same copy run on the disk tables themselves, for the extract-run drafts (not those on a table held out in d13_spec.NO_CONTROL_TABLES)")
    by_order = {x["order"]: x for x in results}
    ok_n, done_n = 0, 0
    for o in extract_run:
        x = by_order[o]
        tabs = [t.strip() for t in x["tables"].split(";")]
        if any(t in S.NO_CONTROL_TABLES for t in tabs):
            x["control"] = "not run (the table is too large to hold whole)"
            print(f"control {o} {x['slug']}: not run: {tabs} would be held whole as text (7.9 million rows)")
            continue
        t0 = time.time()
        stdout, stderr, fail = run_copy(f"{S.WORK}/{o}/{x['slug']}.reproduce.py", [S.table_path(t) for t in tabs])
        same = (not fail) and stdout == outputs[o]
        done_n += 1
        ok_n += bool(same)
        x["control"] = "equal" if same else ("FAILED" if fail else "DIFFERENT")
        print(f"control {o} {x['slug']}: output on the {len(tabs)} disk table(s) equal to the output on the extract(s), character for character: {same}"
              + (f" FAILED {fail.strip().splitlines()[-1]}" if fail else "") + f"; {len(stdout.splitlines())} lines; {time.time() - t0:.1f} s")
        sys.stdout.flush()
    print(f"control: {ok_n} of {done_n} equal; extract-run drafts {len(extract_run)}; without a control {len(extract_run) - done_n}")

    cols = list(results[0].keys())
    print(f"columns equal to d9_result.csv's, in order: {cols == d9_cols}")
    path = f"{S.PARTD}/d13_result.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("# Part D, third run (chain 805): the 27 drafts that entered the reading list (findings-next-2026-12-07/reading_list.csv) at 00:48 UTC on 7 December 2026,\n")
        f.write(f"# each reproduce.py run again on the tables of C:/Users/Shared/Documents/erw/warehouse/output (read only). Made {now()} by runs/c805/partd/d13_run.py; log runs/c805/partd/d13_run.out.\n")
        f.write("# One row a draft; order is the list's new order; the columns are those of d9_result.csv. outcome: same (today's figures, at the decimals the sentence prints, are the sentence's), moved, or could not run.\n")
        f.write("# newer_full_year: a year after the sentence's last year that today's run prints and that is full by the draft's own rule (full_year_rule), with its figure; 'cannot tell' where the output cannot say.\n")
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    tally = {}
    for x in results:
        tally[x["outcome"]] = tally.get(x["outcome"], 0) + 1
    pick = lambda cond: ", ".join(str(x["order"]) for x in results if cond(x)) or "none"  # noqa: E731
    print(f"\n== tally over {len(results)} drafts: {tally}")
    print("moved: " + pick(lambda x: x["outcome"] == "moved"))
    print("could not run: " + pick(lambda x: x["outcome"] == "could not run"))
    print("not equal to the script's expected figures at 6 decimals: " + pick(lambda x: x["expected_equal_6_decimals"] != "yes"))
    print("a year differs from the draft's csv: " + pick(lambda x: x["years_differ_from_draft_csv"] not in ("none", "not compared")))
    print("a FULL year of the draft changed: " + pick(lambda x: "a FULL year" in x["changed_year_figures"]))
    print("same figure, other observations: " + pick(lambda x: x["same_figure_other_observations"] != "none"))
    print("a newer full year: " + pick(lambda x: "a newer full year" in x["newer_full_year"]))
    print("cannot tell whether a later year is full: " + pick(lambda x: "cannot tell" in x["newer_full_year"]))
    print("a year window in the script: " + pick(lambda x: x["year_window"] != ""))
    print("table file written after the draft: " + pick(lambda x: x["table_written_after_draft"] == "yes"))
    print("ties in rounding: " + pick(lambda x: "a tie in rounding" in x["note"]))
    print("a held grid's word (the list's own rule, review.py HELD_WORDS) in a sentence or script: " + pick(lambda x: "held grid word" in x["note"]))
    print(f"seconds, summed: {sum(float(x['seconds']) for x in results):.1f}; slowest: {max(results, key=lambda x: float(x['seconds']))['order']} at {max(float(x['seconds']) for x in results):.1f} s")
    print(f"result table: {path}")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
