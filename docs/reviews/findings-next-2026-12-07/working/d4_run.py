"""Part D, item D4 (chain 805): each of the forty's reproduce.py run again on the tables of the data machine.

For each draft of docs/reviews/findings-shortlist-2026-11-19.md:
  1. its reproduce.py is copied, byte for byte, to runs/c805/partd/d4_work/<n>/ (the original under docs/ is only read);
  2. the copy is run in this process (runpy, sys.argv set to the table paths, stdout and stderr captured): on the
     disk table itself, or on the extract d4_extract.py made of it (d4_spec.py says which and why);
  3. its printed lines (year, figure, observations) are kept as d4_work/<n>/out.txt and compared with the figures
     the sentence states, with the script's own "# Expected" line and, year by year, with the draft's .csv;
  4. findings_common.step_or_trend, COPIED below as a pure function (nothing of the warehouse is imported), is
     run on the draft's .csv: the years and values of the rows whose full_year is 1, in the file's order.

Tolerance, stated once: a figure is the "same" when today's value, written with the number of decimals the
sentence prints (the builder's own format, f"{x:,.{d}f}"), is the sentence's own text. A draft is "same" when every
figure of its sentence is; "moved" when the script ran and at least one is not; "could not run" otherwise.
Beside it, not as the outcome: whether today's figures equal the script's "# Expected" line to 6 decimals, and
which years of the draft's .csv differ from today's at 6 decimals.

A draft that rests on a held grid (d4_spec.HELD) is run and compared, and no figure of it is printed anywhere:
not here, not in its out.txt, not in the result table.

Writes only under runs/c805/partd/. No request, no lock, no model, no git.

Run: python d4_run.py > d4_run.out 2>&1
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

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d4_spec as S  # noqa: E402

try:
    import psutil
    PROC = psutil.Process()
except Exception:  # noqa: BLE001
    PROC = None

CONTROL = [1, 2, 7, 14, 26, 28, 29, 30, 31, 37]   # extract-run drafts whose tables are small enough to read whole


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rss():
    return f"{PROC.memory_info().rss / 1e6:.0f} MB" if PROC else "not measured (no psutil)"


# ---------------------------------------------------------------------------------------------------------------------
# COPIED from warehouse/analysis/findings/findings_common.py (lines 342 to 367 of the worktree's copy, 7 December
# 2026), unchanged but for this comment. A pure function of two lists; the module itself is not imported (it holds
# writers).
# ---------------------------------------------------------------------------------------------------------------------
def step_or_trend(years, values):
    """Session 361: a one-step fit (two levels, the break at the year that fits best, at least two years on each side)
    against a straight line, by the Bayesian information criterion (the step counts three parameters, the line two).
    None under four years. Returns {"step_better", "break_year", "before", "after", "bic_step", "bic_line", "words"}."""
    n = len(values)
    if n < 4:
        return None
    x = np.array([float(y) for y in years])
    v = np.array([float(a) for a in values])
    A = np.c_[np.ones(n), x]
    b = np.linalg.lstsq(A, v, rcond=None)[0]
    sse_line = float(((v - A @ b) ** 2).sum())
    best = None
    for k in range(2, n - 1):
        s = float(((v[:k] - v[:k].mean()) ** 2).sum() + ((v[k:] - v[k:].mean()) ** 2).sum())
        if best is None or s < best[0]:
            best = (s, k)
    sse_step, k = best
    bic = lambda sse, p: n * np.log(max(sse, 1e-12) / n) + p * np.log(n)  # noqa: E731
    bs, bl = float(bic(sse_step, 3)), float(bic(sse_line, 2))
    step = bs < bl
    first_after = str(years[k])
    words = (f"a step, not a trend: the years before {first_after} average {v[:k].mean():.4g} and the years from {first_after} {v[k:].mean():.4g}, "
             f"and two levels fit them better than a straight line" if step else "a trend: a straight line fits the years better than one step")
    return {"step_better": bool(step), "break_year": first_after, "before": float(v[:k].mean()), "after": float(v[k:].mean()),
            "bic_step": round(bs, 4), "bic_line": round(bl, 4), "words": words}


# ---------------------------------------------------------------------------------------------------------------------
# the sheet
# ---------------------------------------------------------------------------------------------------------------------
def sheet():
    text = open(S.SHEET, encoding="utf-8").read()
    out = {}
    parts = re.split(r"^### (\d+)\. ", text, flags=re.M)
    for i in range(1, len(parts), 2):
        no, body = int(parts[i]), parts[i + 1]
        title = body.split("\n", 1)[0].strip()
        sentence = re.search(r"^- \*\*The sentence:\*\* (.*)$", body, re.M).group(1).strip()
        path = re.search(r"docs/findings/([a-z_]+)/([a-z0-9-]+)\.reproduce\.py", body)
        tables = re.findall(r"`([a-z0-9_]+)` \(", re.search(r"^- \*\*Tables and license:\*\* (.*)$", body, re.M).group(1))
        out[no] = {"no": no, "title": title, "sentence": sentence, "family": path.group(1), "slug": path.group(2), "sheet_tables": tables}
    return out


STD = re.compile(r"(?:was|were) (-?[\d,]+(?:\.\d+)?) ([^,]*?) in (\d{4}), against (-?[\d,]+(?:\.\d+)?) ([^,]*?) in (\d{4})")
EVENT = re.compile(r"was ([\d,]+) MW, ([\d.]+) percent above the mean of the same days' highest hours in the other (\d+) years held, "
                   r"(\d{4}) to (\d{4}) \(([\d,]+) MW\)")
EVENT_DAYS = re.compile(r"from \d+ \w+ (\d{4}) to")
SUMMARY = re.compile(r"is (\d+) percent at the median of the (\d+) filings .*?from (\d+) percent .*? to (\d+) percent")


def decimals(tok):
    return len(tok.split(".")[1]) if "." in tok else 0


def as_printed(x, d):
    s = f"{x:,.{d}f}"
    return s[1:] if s.startswith("-") and float(s.replace(",", "")) == 0 else s


def draft_csv(path):
    head, rows = [], []
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    k = 0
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
    """The copied script run in this process; returns (stdout, stderr, error text or '')."""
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


def main():
    forty = sheet()
    assert sorted(forty) == list(range(1, 41)), sorted(forty)
    print(f"# d4_run.py, started {now()}. The sheet: {S.SHEET} ({len(forty)} drafts). Tables: {S.TABLES} (read only).")
    print("# Tolerance: 'same' when today's figure, written with the decimals the sentence prints, is the sentence's own text.")
    print(f"# Held grid drafts (no figure printed): {S.HELD}")
    results, outputs = [], {}
    for no in range(1, 41):
        d = forty[no]
        held = no in S.HELD
        t0 = time.time()
        base = f"{S.ROOT}/docs/findings/{d['family']}/{d['slug']}"
        work = f"{S.WORK}/{no}"
        os.makedirs(work, exist_ok=True)
        copy = f"{work}/{d['slug']}.reproduce.py"
        shutil.copyfile(base + ".reproduce.py", copy)
        entries = S.SPEC[no]
        tables = [e[0] for e in entries]
        on_disk = [os.path.exists(S.table_path(t)) for t in tables]
        print(f"\n== {no} {d['family']}/{d['slug']}: {d['title']}")
        print(f"script: {base}.reproduce.py; copy {copy}; sha256 equal: {sha(copy) == sha(base + '.reproduce.py')}")
        print("script reads: the CSV paths of its command line only (open for reading, pandas.read_csv); writes nothing; no request (read by hand before the run)")
        if sorted(set(tables)) != sorted(set(d["sheet_tables"])):
            print(f"NOTE the sheet's tables {d['sheet_tables']} are not the script's {tables}")
        dates = []
        for (t, lab, flt), ok in zip(entries, on_disk):
            p = S.table_path(t)
            if ok:
                dates.append(mtime(p))
                how = "the disk file itself" if lab is None else f"extract {os.path.basename(S.extract_path(t, lab))} (rows passing {flt})"
                print(f"table: {t}: on disk yes, {os.path.getsize(p):,} bytes, file date {dates[-1]}; run on {how}")
            else:
                dates.append("")
                print(f"table: {t}: NOT on disk")
        head, rows, computed = draft_csv(base + ".csv")
        yearly = bool(rows) and "year" in rows[0]
        years = [int(float(r["year"])) for r in rows] if yearly else []
        flag = "full_year" if (rows and "full_year" in rows[0]) else ("event_year" if (rows and "event_year" in rows[0]) else "")
        full = [(int(float(r["year"])), float(r["value"])) for r in rows if yearly and str(r.get("full_year")) == "1"]
        newer = [bool(computed) and bool(x) and x > computed for x in dates]
        print(f"draft csv: {base}.csv: {len(rows)} rows" + (f", years {min(years)} to {max(years)}, full years (full_year=1): {len(full)}" if yearly else ", one row a filing, no years")
              + f"; computed {computed}; a table file written after it: {'yes' if any(newer) else 'no'}")
        print(f"sentence: {d['sentence'] if not held else '[held grid: the sentence holds figures, not printed]'}")

        # ---- run
        missing = [t for t, ok in zip(tables, on_disk) if not ok]
        need = [S.arg_path(e) for e in entries]
        nofile = [p for p in need if not os.path.exists(p)]
        if missing or nofile:
            stdout, stderr, fail = "", "", f"table or extract missing: {missing or nofile}"
        else:
            stdout, stderr, fail = run_copy(copy, need)
        outputs[no] = stdout
        got = year_lines(stdout)
        with open(f"{work}/out.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# {d['slug']}.reproduce.py (a copy) run {now()} by runs/c805/partd/d4_run.py on: {'; '.join(need)}\n")
            if held:
                f.write(f"# held grid ({S.HELD[no]}): the figure of each line is not printed; the year and the observations are\n")
                for ln in stdout.splitlines():
                    p = ln.split()
                    f.write((f"{p[0]} [held grid: figure not printed] {p[2]}\n") if len(p) == 3 else "[held grid: line not printed]\n")
            else:
                f.write(stdout)
            if stderr.strip():
                f.write("# stderr:\n" + stderr)
            if fail:
                f.write("# FAILED:\n" + fail + "\n")
        secs = time.time() - t0

        # ---- compare
        sent, today, detail, outcome, compares, exact6 = "", "", [], "", "", ""
        changed, new, gone, obs, nonly = [], [], [], [], []
        exp = re.search(r"^# Expected: (\d{4}) (-?[\d.]+), (\d{4}) (-?[\d.]+)", open(copy, encoding="utf-8").readline())
        if fail:
            outcome = "could not run"
            detail.append(fail.strip().splitlines()[-1] if fail.strip() else "failed")
        elif no == 18:
            m = SUMMARY.search(d["sentence"])
            want = {"median": m.group(1), "filings": m.group(2), "lowest": m.group(3), "highest": m.group(4)}
            have = {ln.split()[0]: float(ln.split()[1]) for ln in stdout.splitlines() if len(ln.split()) == 2}
            ok = all(k in have and as_printed(have[k], 0) == want[k] for k in want)
            sent = "; ".join(f"{k} {want[k]}" for k in ("median", "lowest", "highest", "filings"))
            today = "; ".join(f"{k} {have.get(k)}" for k in ("median", "lowest", "highest", "filings"))
            outcome = "same" if ok else "moved"
            compares = f"a summary over {want['filings']} filings (median, lowest, highest), no years"
            e18 = re.findall(r"(median|lowest|highest|filings) ([\d.]+)", open(copy, encoding="utf-8").readline())
            exact6 = "yes" if e18 and all(k in have and same6(have[k], float(v)) for k, v in e18) else "no"
        elif EVENT.search(d["sentence"]):
            m = EVENT.search(d["sentence"])
            ev_year = int(EVENT_DAYS.search(d["sentence"]).group(1))
            want_peak, want_pct, want_n, y_a, y_b, want_mean = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), int(m.group(5)), m.group(6)
            others = [v for y, (v, _) in got.items() if y != ev_year]
            sent = f"{ev_year}: {want_peak} MW; {want_pct} percent above the mean of the other {want_n} years, {y_a} to {y_b} ({want_mean} MW)"
            compares = f"one event year ({ev_year}) against the mean of the other {want_n} years held ({y_a} to {y_b}), not a trend"
            if ev_year not in got or not others:
                outcome = "moved"
                detail.append(f"today's run prints no row for {ev_year}" if ev_year not in got else "no other year printed")
            else:
                peak, mean = got[ev_year][0], sum(others) / len(others)
                pct = 100 * (peak / mean - 1)
                oy = sorted(y for y in got if y != ev_year)
                today = f"{ev_year}: {peak:.6f} MW; {pct:.6f} percent above the mean of the other {len(others)} years, {min(oy)} to {max(oy)} ({mean:.6f} MW)"
                ok = (as_printed(peak, 0) == want_peak and as_printed(pct, decimals(want_pct)) == want_pct
                      and as_printed(mean, 0) == want_mean and len(others) == want_n)
                outcome = "same" if ok else "moved"
                claim = re.search(r"mean of the other years, ([\d.]+) MW", "".join(open(copy, encoding="utf-8").readlines()[:2]))
                exact6 = "yes" if claim and same6(mean, float(claim.group(1))) else "no"
        else:
            m = STD.search(d["sentence"])
            tok2, y2, tok1, y1 = m.group(1), int(m.group(3)), m.group(4), int(m.group(6))
            unit = m.group(2)
            sent = f"{y2}: {tok2}; {y1}: {tok1} ({unit})"
            compares = f"two single years ({y1} and {y2}), the first and last of {len(full)} full years"
            if y1 not in got or y2 not in got:
                outcome = "moved"
                detail.append("today's run prints no row for " + ", ".join(str(y) for y in (y1, y2) if y not in got))
                today = "; ".join(f"{y}: {got[y][0]:.6f}" if y in got else f"{y}: no row" for y in (y2, y1))
            else:
                v2, v1 = got[y2][0], got[y1][0]
                today = f"{y2}: {v2:.6f}; {y1}: {v1:.6f}"
                p2, p1 = as_printed(v2, decimals(tok2)), as_printed(v1, decimals(tok1))
                outcome = "same" if (p2 == tok2 and p1 == tok1) else "moved"
                detail.append(f"at the sentence's precision today: {y2}: {p2}; {y1}: {p1}")
                if exp:
                    exact6 = "yes" if (same6(v1, float(exp.group(2))) and same6(v2, float(exp.group(4)))
                                       and int(exp.group(1)) == y1 and int(exp.group(3)) == y2) else "no"
                    if exact6 == "no":
                        detail.append(f"the script's own Expected line: {exp.group(1)} {exp.group(2)}, {exp.group(3)} {exp.group(4)}")
        # ---- year by year against the draft's csv
        if yearly and not fail:
            dv = {int(float(r["year"])): float(r["value"]) for r in rows}
            dn = {int(float(r["year"])): float(r["n_observations"]) for r in rows if r.get("n_observations") not in (None, "")}
            for y in sorted(set(dv) | set(got)):
                if y in dv and y in got:
                    if not same6(dv[y], got[y][0]):
                        changed.append((y, dv[y], got[y][0]))
                        obs.append(f"{y}: {dn[y]:g} then, {got[y][1]:g} today" if y in dn else f"{y}: not in the draft's csv, {got[y][1]:g} today")
                    elif y in dn and abs(dn[y] - got[y][1]) > 1e-6:
                        nonly.append(f"{y}: {dn[y]:g} then, {got[y][1]:g} today")
                elif y in got:
                    new.append((y, got[y][0]))
                else:
                    gone.append((y, dv[y]))
        fmt_ch = lambda L: "none" if not L else "; ".join((f"{y}" if held else f"{y}: {a:.6f} then, {b:.6f} today") for y, a, b in L)  # noqa: E731
        fmt_1 = lambda L: "none" if not L else "; ".join((f"{y}" if held else f"{y}: {a:.6f}") for y, a in L)  # noqa: E731

        # ---- step or trend, on the draft's csv
        if full and len(full) >= 4:
            st = step_or_trend([y for y, _ in full], [v for _, v in full])
            st_short = f"step (break {st['break_year']})" if st["step_better"] else "trend"
            st_long = (f"step_or_trend(years, values) on the {len(full)} rows with full_year=1 of the draft's csv ({full[0][0]} to {full[-1][0]}): "
                       f"step_better {st['step_better']}, break_year {st['break_year']}, bic_step {st['bic_step']}, bic_line {st['bic_line']}"
                       + ("" if held else f", before {st['before']:.6g}, after {st['after']:.6g}"))
        elif flag == "event_year":
            st = step_or_trend(years, [float(r["value"]) for r in rows])
            st_short = "not a yearly claim (event); on all 8 rows: " + (f"step (break {st['break_year']})" if st["step_better"] else "trend")
            st_long = (f"step_or_trend(years, values) on ALL {len(rows)} rows of the draft's csv, the event year among them (the file has no full_year column; the audit's a8 left "
                       f"the events out): step_better {st['step_better']}, break_year {st['break_year']}, bic_step {st['bic_step']}, bic_line {st['bic_line']}")
        else:
            st_short, st_long = "not applied (no years)", "step_or_trend not applied: the draft's csv has one row a filing, no years"

        print(f"sentence's figures: {sent if not held else '[held grid: not printed]'}")
        print(f"today's figures:    {today if not held else '[held grid: not printed]'}")
        if not held:
            for x in detail:
                print(f"  {x}")
        elif fail:
            print(f"  {detail}")
        print(f"compares: {compares}")
        print(f"OUTCOME: {outcome}; equal to the script's own expected figures at 6 decimals: {exact6 or 'not compared'}")
        if yearly and not fail:
            print(f"year by year against the draft's csv (6 decimals): changed: {fmt_ch(changed)} | only in today's run: {fmt_1(new)} | only in the draft's csv: {fmt_1(gone)}")
            print(f"observations of the changed years: {'; '.join(obs) or 'none changed'} | years whose figure is the same and whose observations differ: {'; '.join(nonly) or 'none'}")
        print(st_long)
        if stderr.strip():
            print(f"stderr of the script: {stderr.strip()[:400]}")
        print(f"time {secs:.1f} s; memory of this process after it {rss()}; {now()}")
        sys.stdout.flush()
        results.append({
            "number": no, "family": d["family"], "slug": d["slug"], "table": "; ".join(dict.fromkeys(tables)),
            "on_disk": "yes" if all(on_disk) else "no: " + "; ".join(missing), "outcome": outcome,
            "sentence_figures": "not printed (held grid)" if held else sent,
            "today_figures": "not printed (held grid)" if held else today,
            "points": len(rows), "first_year": min(years) if years else "", "last_year": max(years) if years else "",
            "step_or_trend": st_short, "held_grid": f"held grid: {S.HELD[no]}" if held else "no",
            "full_years": len(full) if flag == "full_year" else "", "compares": compares,
            "table_file_date_utc": "; ".join(dict.fromkeys(dates)), "draft_computed_utc": computed,
            "table_written_after_draft": "yes" if any(newer) else "no",
            "equal_to_expected_6_decimals": exact6,
            "years_changed": ("; ".join(str(y) for y, _, _ in changed) or "none") if yearly and not fail else "",
            "changed_year_figures": ("not printed (held grid)" if held and changed else "; ".join(f"{y}: {a:.6f} then, {b:.6f} today" for y, a, b in changed)) if yearly and not fail else "",
            "changed_year_observations": "; ".join(obs) if yearly and not fail else "",
            "same_figure_other_observations": ("; ".join(nonly) or "none") if yearly and not fail else "",
            "years_only_today": ("; ".join(str(y) for y, _ in new) or "none") if yearly and not fail else "",
            "years_only_in_draft": ("; ".join(str(y) for y, _ in gone) or "none") if yearly and not fail else "",
            "ran_on": "extract of the disk table" if any(e[1] for e in entries) else "the disk table itself",
            "seconds": f"{secs:.1f}",
            "note": "" if held else "; ".join(detail),
        })

    # ---- control: the extract changes nothing
    print("\n== control: the same copy run on the disk table itself, for the extract-run drafts whose tables are small enough to read whole")
    ctl = {}
    for no in CONTROL:
        d = forty[no]
        copy = f"{S.WORK}/{no}/{d['slug']}.reproduce.py"
        t0 = time.time()
        stdout, stderr, fail = run_copy(copy, [S.table_path(e[0]) for e in S.SPEC[no]])
        ctl[no] = (not fail) and stdout == outputs[no]
        print(f"control {no} {d['slug']}: output on the disk table equal to the output on the extract, character for character: {ctl[no]}"
              + (f" FAILED {fail.strip().splitlines()[-1]}" if fail else "") + f"; {len(stdout.splitlines())} lines; {time.time() - t0:.1f} s; memory {rss()}")
        sys.stdout.flush()
    print(f"control: {sum(ctl.values())} of {len(ctl)} equal")

    # ---- the result table
    cols = list(results[0].keys())
    path = f"{S.PARTD}/d4_result.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("# Part D, item D4 (chain 805): the forty shortlisted drafts (docs/reviews/findings-shortlist-2026-11-19.md), each reproduce.py run again\n")
        f.write(f"# on the tables of C:/Users/Shared/Documents/erw/warehouse/output (read only). Made {now()} by runs/c805/partd/d4_run.py; log runs/c805/partd/d4_run.out.\n")
        f.write("# One row a draft. outcome: same (today's figures, at the decimals the sentence prints, are the sentence's), moved, or could not run.\n")
        f.write("# points, first_year, last_year: the rows of the draft's own .csv. step_or_trend: findings_common.step_or_trend (copied) on the draft's .csv rows with full_year=1.\n")
        f.write("# held_grid: a draft resting on ISO-NE, MISO, NYISO or SPP; no figure of it is in this file.\n")
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    tally = {}
    for r in results:
        tally[r["outcome"]] = tally.get(r["outcome"], 0) + 1
    print(f"\n== tally over {len(results)} drafts: {tally}")
    print("same: " + ", ".join(str(r["number"]) for r in results if r["outcome"] == "same"))
    print("moved: " + (", ".join(str(r["number"]) for r in results if r["outcome"] == "moved") or "none"))
    print("could not run: " + (", ".join(str(r["number"]) for r in results if r["outcome"] == "could not run") or "none"))
    print("not equal to the script's expected figures at 6 decimals: " + (", ".join(str(r["number"]) for r in results if r["equal_to_expected_6_decimals"] == "no") or "none"))
    print("a year of the draft's csv changed: " + (", ".join(f"{r['number']} ({r['years_changed']})" for r in results if r["years_changed"] not in ("", "none")) or "none"))
    print("a year only in today's run: " + (", ".join(f"{r['number']} ({r['years_only_today']})" for r in results if r["years_only_today"] not in ("", "none")) or "none"))
    print("a year only in the draft's csv: " + (", ".join(f"{r['number']} ({r['years_only_in_draft']})" for r in results if r["years_only_in_draft"] not in ("", "none")) or "none"))
    steps = [r["number"] for r in results if r["step_or_trend"].startswith("step")]
    print(f"step_or_trend on the draft's full years: a step fits better in {len(steps)} of {sum(1 for r in results if r['step_or_trend'] in ('trend',) or r['step_or_trend'].startswith('step'))}: {steps}")
    under8 = [(r["number"], r["full_years"]) for r in results if r["full_years"] != "" and int(r["full_years"]) < 8]
    print(f"under eight full years (draft's csv): {under8}")
    print(f"held grid: {[r['number'] for r in results if r['held_grid'] != 'no']}")
    print(f"result table: {path}")
    print(f"# finished {now()}")


if __name__ == "__main__":
    main()
