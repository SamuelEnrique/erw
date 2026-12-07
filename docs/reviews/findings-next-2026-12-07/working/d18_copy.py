"""Chain 805 (s14505, part D): copy the papers of the second and third reruns (d13_, d16_) into the branch's working
folder, leaving out what states a figure of a draft on a held grid's area. d13_report.md is copied as
d13_report_public.md with its table lines that state such a figure replaced; d13_result.csv, d13_run.out,
d13_survey.out and d16_survey.out are not copied (d13_result_public.csv is). Then every copied file is searched for a
figure of those drafts: the values of the raw result's figure columns for the three Midwest drafts, and the finding
line's figures of the two carbon drafts, each as a whole number on a line that names the draft.
"""
import csv
import io
import os
import re

S = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
D = "C:/Users/Shared/Documents/erw-w2d/docs/reviews/findings-next-2026-12-07/working/"
R = "C:/Users/Shared/Documents/erw-w2d/"
NL = chr(10)
HELD = {"pair-side-gap-rg-midw-se": "trade", "pair-flow-rp-can-midw": "trade", "max-temp-wt-midw": "weather",
        "ba-co2-intensity-ba-isne": "authorities", "ba-co2-intensity-ba-miso": "authorities"}
SKIP = {"d13_result.csv", "d13_run.out", "d13_survey.out", "d13_report.md", "d16_survey.out"}
MAX = 400_000
NUM = r"-?\d[\d,]*(?:\.\d+)?"


def read(path):
    return io.open(path, encoding="utf-8", errors="replace", newline="").read()


def values(text):
    """The figures of a 'YYYY: value; YYYY: value' field or of a sentence, years and small counts left out."""
    out = set()
    for m in re.findall(NUM, text):
        plain = m.replace(",", "").rstrip(".")
        if re.fullmatch(r"(19|20)\d\d", plain) or len(plain.replace("-", "").replace(".", "")) < 2:
            continue
        out.add(m.rstrip(",."))
        out.add(plain)
    return out


forms = {s: set() for s in HELD}
lines = read(S + "d13_result.csv").splitlines()
k = 0
while lines[k].startswith("#"):
    k += 1
for r in csv.DictReader(lines[k:]):
    if r["slug"] in HELD:
        for col in ("sentence_figures", "today_figures", "changed_year_figures", "only_today_figures"):
            forms[r["slug"]] |= values(r[col])
for s, fam in HELD.items():
    md = read(R + f"docs/findings/{fam}/{s}.md")
    m = re.search(r"^\*\*The finding\.\*\* (.+)$", md, re.M) or re.search(r"^(?!#)(?=.*\d{4})(.+ in (?:19|20)\d\d.+)$", md, re.M)
    if m:
        forms[s] |= values(m.group(1))
    y = read(R + f"docs/findings/{fam}/{s}.csv").splitlines()
    for row in y:
        if not row.startswith("#"):
            for cell in row.split(","):
                if re.fullmatch(r"-?\d+\.\d{3,}", cell):
                    forms[s].add(cell)
                    forms[s].add(cell[: cell.index(".") + 7])
print("forms looked for, by draft:", {s[:14]: len(v) for s, v in forms.items()})


def states(line, s):
    """Does the line name draft s (or, for the report's tables, any draft) and hold one of its figures as a whole number?"""
    for f in forms[s]:
        if re.search(r"(?<![\d.,])" + re.escape(f) + r"(?![\d])", line):
            return True
    return False


def names(line, s):
    return s in line or (s.endswith("midw-se") and "rg_midw_se" in line) or (s.endswith("can-midw") and "rp_can_midw" in line) or (s.startswith("max-temp") and "wt_midw" in line)


rep = read(S + "d13_report.md").split(NL)
changed = []
for i, line in enumerate(rep):
    if line.startswith("|"):
        for s in HELD:
            if names(line, s) and states(line, s):
                cells = line.split("|")
                rep[i] = "|".join(cells[:3] + [" figures not printed (a held grid's area on EIA's rows) "] + [" "] * (len(cells) - 5) + cells[-1:])
                changed.append(i + 1)
                break
io.open(D + "d13_report_public.md", "w", encoding="utf-8", newline="").write(NL.join(rep))
print("d13_report_public.md written; table lines replaced:", changed)

copied, left = [], []
for name in sorted(os.listdir(S)):
    if not (name.startswith("d13_") or name.startswith("d16_") or name == "d18_copy.py"):
        continue
    p = S + name
    if os.path.isdir(p) or name in SKIP or os.path.getsize(p) > MAX or not name.endswith((".py", ".out", ".md", ".csv")):
        left.append(name)
        continue
    io.open(D + name, "w", encoding="utf-8", newline="").write(read(p))
    copied.append(name)
print("copied:", len(copied), "left:", len(left), left)

SECRET = re.compile("|".join(["sb_" + "secret", "service" + "_role", "sk-" + "ant-", "gh" + "p_", "eyJ" + "hbGci"]))
bad = 0
for name in copied + ["d13_report_public.md"]:
    t = read(D + name)
    if chr(0x2014) in t or chr(0x2013) in t:
        print("  a dash in", name)
        bad += 1
    if SECRET.search(t):
        print("  a secret's shape in", name)
        bad += 1
    for s in HELD:
        hits = [i + 1 for i, line in enumerate(t.split(NL)) if names(line, s) and states(line, s)]
        if hits:
            print("  a figure of", s, "in", name, "lines", hits[:8])
            bad += 1
print("bad:", bad)
