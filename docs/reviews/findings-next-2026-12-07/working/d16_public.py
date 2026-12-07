"""Part D, fourth run (chain 805): the public copy of d13_result.csv, and two scans for figures of held area drafts.

A. Writes runs/c805/partd/d13_result_public.csv: d13_result.csv with, for the rows whose slug is one of the three
   Midwest drafts, the columns sentence_figures, today_figures, changed_year_figures and only_today_figures set to
   "not printed (held area)". ONE MORE CHANGE THAN ASKED, said here and in the report: in the note column of those
   three rows the clause "at the sentence's precision today: <the two figures>" is replaced by
   "at the sentence's precision today: not printed (held area)", because it states the sentence's two figures.
   Every other byte of the file is the original's (checked: every other line equal, and each changed row equal to
   the original row in every other field). d13_result.csv itself is only read.
B. Reads d13_report.md and the other d13_ files and names where a figure of those three drafts stands (line numbers
   and kinds of figure; no figure is printed here). Nothing of d13_ is changed.
C. Reads every d16_ file and everything under d16_work (but the extracts) and counts the lines that hold a figure of
   the two ba-co2-intensity drafts: the values of each draft's .csv and of its .md, in the forms a file would
   print them, and, while the extracts are still on disk, today's values from one more run of the copy in memory.

Writes d13_result_public.csv only. Run: python d16_public.py > d16_public.out 2>&1
"""
import csv
import io
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d16_spec as S  # noqa: E402
from d9_run import draft_csv, now, run_copy, year_lines  # noqa: E402

MIDW = ["pair-side-gap-rg-midw-se", "pair-flow-rp-can-midw", "max-temp-wt-midw"]
FOUR = ["sentence_figures", "today_figures", "changed_year_figures", "only_today_figures"]
NP = S.NOT_PRINTED
CLAUSE = re.compile(r"at the sentence's precision today: .*?(?=; short draft:|$)")


def one_line(fields):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerow(fields)
    return buf.getvalue()


def has(token, line):
    return re.search(r"(?<![\d.,])" + re.escape(token) + r"(?![\d])", line) is not None


def part_a():
    src = f"{S.PARTD}/d13_result.csv"
    out = f"{S.PARTD}/d13_result_public.csv"
    raw = open(src, "rb").read().decode("utf-8")
    lines = raw.splitlines(keepends=True)
    k = next(i for i, ln in enumerate(lines) if not ln.startswith("#"))
    cols = next(csv.reader([lines[k]]))
    new, changed_rows, fields_changed, tokens = list(lines), 0, 0, {}
    for i in range(k + 1, len(lines)):
        row = next(csv.reader([lines[i]]))
        assert len(row) == len(cols), (i, len(row))
        assert one_line(row) == lines[i], f"line {i + 1} does not come back byte for byte from the csv writer"
        d = dict(zip(cols, row))
        if d["slug"] not in MIDW:
            continue
        toks = {"sentence": re.findall(r"\d{4}: ([\d,.]+\d)", d["sentence_figures"]), "today": re.findall(r"\d{4}: (-?[\d.]+)", d["today_figures"]),
                "changed": re.findall(r"(-?\d+\.\d{6})", d["changed_year_figures"]), "order": d["order"]}
        tokens[d["slug"]] = toks
        before = dict(d)
        for c in FOUR:
            d[c] = NP
        d["note"] = CLAUSE.sub("at the sentence's precision today: " + NP, d["note"], count=1)
        diff = [c for c in cols if d[c] != before[c]]
        assert set(diff) <= set(FOUR + ["note"]), diff
        new[i] = one_line([d[c] for c in cols])
        changed_rows += 1
        fields_changed += len(diff)
        left = [t for kind in ("sentence", "today", "changed") for t in toks[kind] if has(t, new[i])]
        print(f"A. row of {d['slug']} (line {i + 1} of the file): fields changed {diff}; a figure of the draft left in the row: {len(left)}")
    with open(out, "wb") as f:
        f.write("".join(new).encode("utf-8"))
    back = open(out, "rb").read().decode("utf-8").splitlines(keepends=True)
    same_lines = sum(1 for a, b in zip(lines, back) if a == b)
    print(f"A. wrote {out} at {now()}: {len(back)} lines ({len(lines)} in d13_result.csv); lines equal byte for byte: {same_lines}; lines changed: {len(lines) - same_lines}; "
          f"rows changed {changed_rows}; fields changed {fields_changed} (the four columns in each row, and note in each row); bytes {len(''.join(new).encode('utf-8')):,} against {len(raw.encode('utf-8')):,}")
    print(f"A. d13_result.csv read only: its bytes now equal the bytes read: {open(src, 'rb').read().decode('utf-8') == raw}")
    return tokens


def part_b(tokens):
    rep = open(f"{S.PARTD}/d13_report.md", encoding="utf-8").read().splitlines()
    print(f"B. d13_report.md: {len(rep)} lines. Lines that state a figure of one of the three drafts (the line names the draft by slug or by its order in d13, and holds a figure of it):")
    hits = 0
    for n, ln in enumerate(rep, 1):
        for slug, t in tokens.items():
            named = slug in ln or re.search(rf"(\| {t['order']} \||[Oo]rders? [\d, and]*\b{t['order']}\b)", ln)
            if not named:
                continue
            kinds = [kind for kind in ("sentence", "today", "changed") if any(has(x, ln) for x in t[kind])]
            if kinds:
                hits += 1
                words = {"sentence": "the sentence's two figures", "today": "today's two figures at 6 decimals", "changed": "the 2026 figure then and today"}
                where = "the table under 'The drafts'" if ln.startswith("| ") and len(ln.split("|")) > 10 else ("the table under 'Drafts that moved'" if ln.startswith("| ") else "prose")
                print(f"   line {n} ({where}), {slug} (order {t['order']} in d13): " + "; ".join(words[x] for x in kinds))
            else:
                print(f"   line {n} names {slug} (order {t['order']}) and holds no figure of its measure (years, counts of observations or words only)")
    print(f"B. lines of d13_report.md that state a figure of the three: {hits}")
    print("B. other d13_ files: lines that hold a 6-decimal figure of the three, or the sentence's figures on a line naming the draft (counts only):")
    files = [f"{S.PARTD}/{x}" for x in sorted(os.listdir(S.PARTD)) if x.startswith("d13_") and os.path.isfile(f"{S.PARTD}/{x}")]
    for root, _, names in os.walk(f"{S.PARTD}/d13_work"):
        files += [f"{root}/{x}".replace("\\", "/") for x in names]
    for p in files:
        if p.endswith("d13_report.md"):
            continue
        text = open(p, encoding="utf-8", errors="replace").read().splitlines()
        c = 0
        for ln in text:
            for slug, t in tokens.items():
                six = t["today"] + t["changed"]
                raw = [repr(float(x)) for x in six]          # the form a script prints (no trailing zeros)
                own = f"/d13_work/{t['order']}/" in p        # the draft's own folder: its script copy and its out.txt
                if any(has(x, ln) for x in six) or ((own or slug in ln) and any(has(x, ln) for x in t["sentence"] + raw)):
                    c += 1
                    break
        if c:
            print(f"   {p[len(S.PARTD) + 1:]}: {c} line(s)")
    print("   (a script's byte copy under d13_work holds its own '# Expected' line; an out.txt holds the script's output; d13_result_public.csv is counted above if any figure is left in it.")
    print("    The counts are a floor: a line that states a sentence without naming the draft, as d13_survey.out and d13_run.out do, is not counted.)")


def forms(v):
    out = {f"{v:.6f}", repr(v), f"{v:.1f}", f"{v:.2f}", f"{v:.3f}", f"{v:.4f}", f"{v:,.1f}", f"{v:,.2f}", f"{round(v, 6)!r}"}
    whole = f"{v:,.0f}"
    if len(whole.replace(",", "")) >= 4:
        out |= {whole, whole.replace(",", "")}
    return {x for x in out if len(x.replace(",", "").replace(".", "").replace("-", "")) >= 4}


def part_c():
    toks, why = set(), []
    for r in S.the_three():
        if not S.held(r):
            continue
        base = f"{S.ROOT}/docs/findings/{r['family']}/{r['slug']}"
        _, rows, _ = draft_csv(base + ".csv")
        for x in rows:
            toks |= forms(float(x["value"]))
        md = open(base + ".md", encoding="utf-8").read()
        for ln in md.splitlines():
            if ln.startswith("**The finding.**") or ln.startswith("**The figure by full year**") or ln.startswith("**Its strength.**"):
                for m in re.finditer(r"(?<![\w.])-?\d[\d,]*\.\d+", ln):
                    toks.add(m.group(0))
        first = open(base + ".reproduce.py", encoding="utf-8").read().splitlines()[0].split("; tolerance")[0]  # not the tolerance every script states
        for m in re.finditer(r"-?\d+\.\d+", first):
            toks.add(m.group(0))
        copy =f"{S.WORK}/{r['order']}/{r['slug']}.reproduce.py"
        usage = re.search(r"python \{this file\} (.*)", open(base + ".reproduce.py", encoding="utf-8").read())
        need = [S.extract_path(t) for t in re.findall(r"<([a-z0-9_]+)\.csv>", usage.group(1))]
        if os.path.exists(copy) and all(os.path.exists(p) for p in need):
            stdout, _, fail = run_copy(copy, need)
            for y, (v, _) in year_lines(stdout).items():
                toks |= forms(v)
            why.append(f"{r['slug']}: today's values included (one more run in memory{', FAILED' if fail else ''})")
        else:
            why.append(f"{r['slug']}: today's values NOT included (the copy or the extracts are no longer on disk); the .csv's and the .md's are")
    toks = {t for t in toks if not re.fullmatch(r"(19|20)\d\d(\.0)?", t)}
    print(f"C. figures looked for: {len(toks)} forms of the two held area drafts' values; " + "; ".join(why))
    files = [f"{S.PARTD}/{x}" for x in sorted(os.listdir(S.PARTD)) if x.startswith("d16_") and os.path.isfile(f"{S.PARTD}/{x}")]
    for root, _, names in os.walk(S.WORK):
        if "_extracts" in root.replace("\\", "/"):
            continue
        files += [f"{root}/{x}".replace("\\", "/") for x in names]
    total = 0
    for p in files:
        c = 0
        for ln in open(p, encoding="utf-8", errors="replace").read().splitlines():
            if any(has(t, ln) for t in toks):
                c += 1
        total += c
        if c:
            print(f"   {p[len(S.PARTD) + 1:]}: {c} line(s) hold one of those forms")
    print(f"C. files read: {len(files)}; lines holding a figure of a held area draft: {total}")


def main():
    print(f"# d16_public.py, {now()}")
    tokens = part_a()
    part_b(tokens)
    part_c()


if __name__ == "__main__":
    main()
