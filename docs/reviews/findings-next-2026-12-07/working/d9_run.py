"""Part D, second run (chain 805): each reproduce.py of the reading list run again on the tables of the data machine.

The list: d9_spec.LIST (119 drafts outside the forty). For each draft, as d4_run.py did for the forty:
  1. its reproduce.py is copied, byte for byte, to runs/c805/partd/d9_work/<order>/ (the original under docs/ is
     only read; every script's shape was read first, d9_survey.out);
  2. the copy is run in this process (runpy, sys.argv set to the table paths, stdout and stderr captured): on the
     disk table itself, or on the extract d9_extract.py made of it when the table is over 100 MB;
  3. its printed lines (year, figure, observations) are kept as d9_work/<order>/out.txt and compared with the
     figures the sentence states, with the script's own "# Expected" line and, year by year, with the draft's .csv;
  4. a year later than the sentence's last year that today's run prints is tested for fullness by the draft's own
     rule, as far as the script or the .csv shows it (see full_rule below); a full one is reported with its figure.
     Where the script's own year window ends before 2025 its output cannot show a later year: a variant of the
     copy with the window lifted (d9_work/<order>/window_lifted.variant.py, not the draft's script) is run to
     see whether the table holds one; a later year it finds is reported as "cannot tell".

Tolerance, stated once: a figure is the "same" when today's value, written with the number of decimals the
sentence prints (the builder's own format, f"{x:,.{d}f}"), is the sentence's own text. A draft is "same" when both
figures of its sentence are; "moved" when the script ran and at least one is not; "could not run" otherwise.

Writes only under runs/c805/partd/ (d9_work/, d9_result.csv). No request, no lock, no model, no git.

Run: python d9_run.py > d9_run.out 2>&1
"""
import contextlib
import csv
import datetime
import gc
import hashlib
import io
import os
import re
import runpy
import shutil
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d9_spec as S  # noqa: E402

STD = re.compile(r"(?:was|were) (-?[\d,]+(?:\.\d+)?) ([^,]*?) in (\d{4}), against (-?[\d,]+(?:\.\d+)?) ([^,]*?) in (\d{4})")
WINDOW = re.compile(r"if (\d{4}) <= y <= (\d{4})")
ONLY_TWELVE = re.compile(r"months\.min\(\) < 12|\['size'\] == 12|'months'\] == 12")
HELD_WORDS = re.compile(r"new york|new england|nyiso|iso-ne|isone|\bmiso\b|midcontinent|\bspp\b|southwest power pool", re.I)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def decimals(tok):
    return len(tok.split(".")[1]) if "." in tok else 0


def as_printed(x, d):
    s = f"{x:,.{d}f}"
    return s[1:] if s.startswith("-") and float(s.replace(",", "")) == 0 else s


def draft_csv(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    k = 0
    head = []
    while k < len(lines) and lines[k].startswith("#"):
        head.append(lines[k])
        k += 1
    rows = list(csv.DictReader(lines[k:]))
    computed = next((m.group(1) for m in (re.search(r"Computed (\S+Z)", h) for h in head) if m), "")
    return head, rows, computed


def mtime(path):
    return datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def run_copy(script, args):
    out, err, fail = io.StringIO(), io.StringIO(), ""
    old = sys.argv
    sys.argv = [script] + list(args)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            runpy.run_path(script, run_name="__main__")
    except BaseException as e:  # noqa: BLE001
        if isinstance(e, KeyboardInterrupt):
            raise
        fail = "".join(traceback.format_exception(type(e), e, e.__traceback__))[-1500:]
    finally:
        sys.argv = old
    gc.collect()
    return out.getvalue(), err.getvalue(), fail


def year_lines(text):
    got = {}
    for ln in text.splitlines():
        p = ln.split()
        if len(p) == 3 and re.fullmatch(r"\d{4}", p[0]):
            got[int(p[0])] = (float(p[1]), float(p[2]))
    return got


def same6(a, b):
    return abs(a - b) <= 5.1e-7 + 1e-9 * abs(a)


def full_rule(src, rows, got):
    """How a year's fullness can be told for this draft. Returns (kind, words, test) where test(year) is True, False
    or None (cannot tell) for a year of today's run.
      twelve: the script itself prints a year only when every month is held: a printed year is full.
      ninety: the .csv's own full_year flags are reproduced, row for row, by the hunt's stated rule (at least 90
              percent of the fullest year's observations, and not the year under way); the same rule is applied
              to today's observations.
      none:   every year prints the same count of observations, or the rule above does not reproduce the .csv's
              flags: cannot tell (the year under way is never full)."""
    under_way = S.YEAR_UNDER_WAY
    if ONLY_TWELVE.search(src):
        return "twelve", "the script prints a year only when all twelve months are held", (lambda y: True)
    ns_today = [n for _, n in got.values()]
    flags = [(int(float(r["year"])), float(r["n_observations"]), str(r.get("full_year"))) for r in rows
             if r.get("n_observations") not in (None, "") and r.get("full_year") not in (None, "")]
    if len(set(ns_today)) <= 1 or not flags:
        return "none", "every year prints the same count of observations", (lambda y: False if y >= under_way else None)
    top = max(n for _, n, _ in flags)
    ok = all(((n >= 0.9 * top) and y != under_way) == (f == "1") for y, n, f in flags)
    if not ok:
        return "none", "the 90 percent rule does not reproduce the .csv's own full_year flags", (lambda y: False if y >= under_way else None)
    top_today = max(ns_today)
    return ("ninety", f"at least 90 percent of the fullest year's observations ({top_today:g} today) and not {under_way}, the rule that reproduces every full_year flag of the .csv",
            (lambda y: (got[y][1] >= 0.9 * top_today) and y != under_way))


def main():
    R = S.reading_list()
    print(f"# d9_run.py, started {now()}. The list: {S.LIST} ({len(R)} drafts). Tables: {S.TABLES} (read only).")
    print("# Tolerance: 'same' when today's figure, written with the decimals the sentence prints, is the sentence's own text.")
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
        tables = S.usage_tables(src)
        on_disk = [os.path.exists(S.table_path(t)) for t in tables]
        print(f"\n== {o} {r['family']}/{r['slug']} ({r['draft_id']}, candidate {r['candidate']}, region {r['region']})")
        print(f"script: {base}.reproduce.py; copy {copy}; sha256 equal: {sha(copy) == sha(base + '.reproduce.py')}")
        held = HELD_WORDS.search(r["sentence"] + " " + src)
        if held:
            print(f"NOTE a held grid's name is in the sentence or the script: {held.group(0)}")
        listed = sorted(set(t.strip() for t in re.split(r"[;,]", r["tables"]) if t.strip()))
        if listed != sorted(set(tables)):
            print(f"NOTE the list's tables {listed} are not the script's {tables}")
        need, dates, how, used_extract = [], [], [], False
        for t, ok in zip(tables, on_disk):
            p = S.table_path(t)
            if not ok:
                print(f"table: {t}: NOT on disk")
                dates.append("")
                need.append(p)
                continue
            dates.append(mtime(p))
            name = S.extract_for(o, t) if os.path.getsize(p) > S.BIG_BYTES else None
            if os.path.getsize(p) > S.BIG_BYTES and name is None:
                print(f"NOTE {t} is over 100 MB and has no extract planned")
            if name:
                used_extract = True
                need.append(S.extract_path(name))
                e = S.EXTRACT[name]
                how.append(f"extract {os.path.basename(S.extract_path(name))} (rows passing {e[2] or 'no filter: every row'}; columns {'all' if e[3] is None else e[3]})")
            else:
                need.append(p)
                how.append("the disk file itself")
            print(f"table: {t}: on disk yes, {os.path.getsize(p):,} bytes, file date {dates[-1]}; run on {how[-1][:300]}")
        if used_extract:
            extract_run.append(o)
        head, rows, computed = draft_csv(base + ".csv")
        std_cols = bool(rows) and all(c in rows[0] for c in ("year", "value", "n_observations", "full_year"))
        if not std_cols:
            print(f"NOTE the draft's csv has other columns: {list(rows[0].keys()) if rows else 'no rows'}")
        years = [int(float(x["year"])) for x in rows] if rows and "year" in rows[0] else []
        fullset = {int(float(x["year"])) for x in rows if str(x.get("full_year")) == "1"} if std_cols else set()
        newer = [bool(computed) and bool(x) and x > computed for x in dates]
        print(f"draft csv: {base}.csv: {len(rows)} rows, years {min(years) if years else ''} to {max(years) if years else ''}, full years (full_year=1): {len(fullset)}; computed {computed}; "
              f"a table file written after it: {'yes' if any(newer) else 'no'}")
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
            f.write(f"# {r['slug']}.reproduce.py (a copy) run {now()} by runs/c805/partd/d9_run.py on: {'; '.join(need)}\n")
            f.write(stdout)
            if stderr.strip():
                f.write("# stderr:\n" + stderr)
            if fail:
                f.write("# FAILED:\n" + fail + "\n")
        secs = time.time() - t0

        sent, today, detail, outcome, exact6 = "", "", [], "", ""
        changed, new, gone, obs, nonly = [], [], [], [], []
        newer_full, later_not_full, rule_words, window_note = "", "", "", ""
        m = STD.search(r["sentence"])
        exp = re.search(r"^# Expected: (\d{4}) (-?[\d.]+), (\d{4}) (-?[\d.]+)", src.splitlines()[0])
        if secs > 600:
            detail.append(f"took {secs:.0f} s, over the ten-minute limit")
        if fail:
            outcome = "could not run"
            detail.append(fail.strip().splitlines()[-1] if fail.strip() else "failed")
        elif not m:
            outcome = "could not run"
            detail.append("the sentence is not of the two-year shape")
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
                # A tie at the sentence's last digit: the script prints 6 decimals, and a value like 404.74999999999994
                # prints as 404.75, which then rounds up where the draft's unrounded value rounded down. Such a figure
                # is the same when the draft's own .csv value equals today's at 6 decimals and itself prints as the sentence.
                dv0 = {int(float(x["year"])): float(x["value"]) for x in rows} if std_cols else {}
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
            # ---- a newer full year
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
            # ---- a script whose own year window ends before the last full calendar year cannot print a later year:
            # its output says nothing of what the table holds after the window. A variant of the copy, said to be a
            # variant (the upper year lifted, the floor of ten rows a year lowered to one, the rows of the year
            # printed in place of the constant 1), is run to see whether the table holds a later year at all.
            win = WINDOW.search(src)
            if win and int(win.group(2)) < S.YEAR_UNDER_WAY - 1:
                lo, ub = win.group(1), int(win.group(2))
                var = src
                ok_var = var.count(win.group(0)) == 1 and var.count("len(s) >= 10") == 1 and var.rstrip().endswith(", 1)")
                if ok_var:
                    var = var.replace(win.group(0), f"if {lo} <= y <= 2100").replace("len(s) >= 10", "len(s) >= 1")
                    var = var.rstrip()[:-len(", 1)")] + ", len(s))\n"
                    vpath = f"{work}/window_lifted.variant.py"
                    with open(vpath, "w", encoding="utf-8", newline="\n") as f:
                        f.write(var)
                    vout, verr, vfail = run_copy(vpath, need)
                    with open(f"{work}/window_lifted.out.txt", "w", encoding="utf-8", newline="\n") as f:
                        f.write(f"# NOT the draft's script: a variant by runs/c805/partd/d9_run.py (year window lifted from {ub} to 2100, floor of ten rows lowered to one, third column the rows of the year), run {now()}\n")
                        f.write(vout + ("# FAILED:\n" + vfail + "\n" if vfail else ""))
                    vgot = year_lines(vout)
                    agree = (not vfail) and all(y in vgot and same6(vgot[y][0], got[y][0]) and vgot[y][1] >= 10 for y in got)
                    vlater = sorted(y for y in vgot if y > ub)
                    if vfail or not agree:
                        newer_full = f"cannot tell: the script prints no year after {ub}, and the variant did not reproduce its years"
                        window_note = f"the script's window ends at {ub}; variant failed or disagreed"
                    elif not vlater:
                        window_note = (f"the script's window ends at {ub}, so its output cannot show a later year; a variant of the copy with the window lifted "
                                       f"(it gives the script's own {len(got)} years again) finds no row of a later year in the table")
                    else:
                        over = [y for y in vlater if vgot[y][1] >= 10]
                        words = "; ".join(f"{y}: {vgot[y][0]:.6f} on {vgot[y][1]:g} rows" for y in vlater)
                        if over:
                            newer_full = "; ".join(f"cannot tell: {y}, {vgot[y][0]:.6f} (from a variant with the window lifted, {vgot[y][1]:g} rows; the script itself prints no year after {ub})" for y in over)
                        window_note = (f"the script's window ends at {ub}, so its output cannot show a later year; a variant of the copy with the window lifted "
                                       f"(it gives the script's own {len(got)} years again) finds in the table: {words}; "
                                       f"{'of them ' + ', '.join(str(y) for y in over) + ' pass' if over else 'none passes'} the script's floor of ten rows a year")
                else:
                    newer_full = f"cannot tell: the script prints no year after {ub}"
                    window_note = f"the script's window ends at {ub}; no variant made (its lines are not of the expected form)"
            elif win:
                window_note = f"the script's window ends at {win.group(2)}, the last full calendar year: no later year can be full yet"
        if std_cols and not fail:
            dv = {int(float(x["year"])): float(x["value"]) for x in rows}
            dn = {int(float(x["year"])): float(x["n_observations"]) for x in rows if x.get("n_observations") not in (None, "")}
            for y in sorted(set(dv) | set(got)):
                if y in dv and y in got:
                    if not same6(dv[y], got[y][0]):
                        changed.append((y, dv[y], got[y][0]))
                        obs.append(f"{y}: {dn[y]:g} then, {got[y][1]:g} today" if y in dn else f"{y}: {got[y][1]:g} today")
                    elif y in dn and abs(dn[y] - got[y][1]) > 1e-6:
                        nonly.append(f"{y}: {dn[y]:g} then, {got[y][1]:g} today")
                elif y in got:
                    new.append((y, got[y][0]))
                else:
                    gone.append((y, dv[y]))
        ch_words = "; ".join(f"{y} ({'a FULL year of the draft' if y in fullset else 'not full in the draft'}): {a:.6f} then, {b:.6f} today" for y, a, b in changed)
        differ = []
        if changed:
            differ.append("changed: " + ", ".join(f"{y}{' (a full year of the draft)' if y in fullset else ''}" for y, _, _ in changed))
        if new:
            differ.append("only in today's run: " + ", ".join(str(y) for y, _ in new))
        if gone:
            differ.append("only in the draft's csv: " + ", ".join(str(y) for y, _ in gone))
        differ_words = "; ".join(differ) if differ else ("none" if std_cols and not fail else "not compared")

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
            "points": len(rows), "first_year": min(years) if years else "", "last_year": max(years) if years else "", "full_years": len(fullset),
            "table_file_date_utc": "; ".join(dict.fromkeys(dates)), "draft_computed_utc": computed,
            "table_written_after_draft": "yes" if any(newer) else "no",
            "ran_on": "extract of the disk table" if used_extract else "the disk table itself", "control": "",
            "seconds": f"{secs:.1f}", "candidate": r["candidate"], "region": r["region"], "draft_id": r["draft_id"],
            "note": "; ".join(detail),
        })

    print("\n== control: the same copy run on the disk table itself, for the extract-run drafts (not those on a table held out in d9_spec.NO_CONTROL_TABLES)")
    by_order = {x["order"]: x for x in results}
    ok_n, done_n = 0, 0
    for o in extract_run:
        x = by_order[o]
        tabs = [t.strip() for t in x["tables"].split(";")]
        if any(t in S.NO_CONTROL_TABLES for t in tabs):
            x["control"] = "not run (the table is too large to hold whole)"
            print(f"control {o} {x['slug']}: not run: {tabs} would be held whole as text (2.5 million rows)")
            continue
        t0 = time.time()
        stdout, stderr, fail = run_copy(f"{S.WORK}/{o}/{x['slug']}.reproduce.py", [S.table_path(t) for t in tabs])
        same = (not fail) and stdout == outputs[o]
        done_n += 1
        ok_n += bool(same)
        x["control"] = "equal" if same else ("FAILED" if fail else "DIFFERENT")
        print(f"control {o} {x['slug']}: output on the disk table equal to the output on the extract, character for character: {same}"
              + (f" FAILED {fail.strip().splitlines()[-1]}" if fail else "") + f"; {len(stdout.splitlines())} lines; {time.time() - t0:.1f} s")
        sys.stdout.flush()
    print(f"control: {ok_n} of {done_n} equal; extract-run drafts {len(extract_run)}; without a control {len(extract_run) - done_n}")

    cols = list(results[0].keys())
    path = f"{S.PARTD}/d9_result.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("# Part D, second run (chain 805): the 119 drafts of the reading list (findings-next-2026-12-07/reading_list.csv), each reproduce.py run again\n")
        f.write(f"# on the tables of C:/Users/Shared/Documents/erw/warehouse/output (read only). Made {now()} by runs/c805/partd/d9_run.py; log runs/c805/partd/d9_run.out.\n")
        f.write("# One row a draft. outcome: same (today's figures, at the decimals the sentence prints, are the sentence's), moved, or could not run.\n")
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
    print("a newer full year: " + pick(lambda x: "a newer full year" in x["newer_full_year"]))
    print("cannot tell whether a later year is full: " + pick(lambda x: "cannot tell" in x["newer_full_year"]))
    print("a year window in the script: " + pick(lambda x: x["year_window"] != ""))
    print("table file written after the draft: " + pick(lambda x: x["table_written_after_draft"] == "yes"))
    print("notes: " + pick(lambda x: "the list's first_year" in x["note"]))
    print(f"seconds, summed: {sum(float(x['seconds']) for x in results):.1f}; slowest: {max(results, key=lambda x: float(x['seconds']))['order']} at {max(float(x['seconds']) for x in results):.1f} s")
    print(f"result table: {path}")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
