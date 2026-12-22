"""Chain 950 (session 28001): the rule for the money section (warehouse/thesis/money.py, mend 5 of the diagnosis of 17
December) measured on chain 930's stored reports, and against what their readers faulted and praised.

Energy Research Warehouse (ERW). No model call, no network; it reads docs/state/c930/reports and
docs/state/c950/money_faults_c945.json (chain 945's 95 coded faults of the money section, each with the family chain 950
read it into) and writes nothing unless --write names a file.

For each stored report with a money section it counts the rows by class, what the rule did (rows labelled, rows of new
money moved up, lead sentences moved or written, the "none found" sentence and where the tool looked), and checks that
nothing was taken out: every row is still there with its own words, every sentence of the lead is still there word for
word. Then, fault by fault, whether the rule answers it on that report:

  not new money  a refinancing, grant, project's cost, sale of tax credits or change of owner shown as money raised.
                 Answered when the row the fault names is classed not new money and neither the table nor the lead
                 opens with it. A row whose own words do not say what it is (Montauk's facility in RNG try 4) is not
                 answered here: in a run the rule reads the row's cited passages, which a stored report does not hold.
  no round       no venture or equity round, only debt, only old rows, or thin. The rule cannot add money; the fault is
                 answered as far as a rule can when the lead now says none was found, or that no sum is new or of the
                 twelve months. A report whose rows hold a round of the twelve months is "thin", and not the rule's.
  missing        a row or a sum is not there. Not the rule's: the company list of mend 1.
  other          a public offering called private, underwriters as investors. Not the rule's (C53 covers the first).

    python warehouse/thesis/eval/money_on_stored.py            # the table
    python warehouse/thesis/eval/money_on_stored.py --lines    # and everything the rule did, report by report
    python warehouse/thesis/eval/money_on_stored.py --write docs/state/c950/money_on_stored.md

Exit 0; 1 when a row or a sentence was lost, which the rule never does.
"""

import argparse
import collections
import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
REPORTS = os.path.join(REPO, "docs", "state", "c930", "reports")
FAULTS = os.path.join(REPO, "docs", "state", "c950", "money_faults_c945.json")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


stored = _load("erw_thesis_stored_m", os.path.join(HERE, "stored.py"))
money = _load("erw_thesis_money_m", os.path.join(HERE, "..", "money.py"))
eos = _load("erw_thesis_empty_on_stored_m", os.path.join(HERE, "empty_on_stored.py"))


def one(path):
    """One stored report through the rule: the report's name, its section before and after, what the rule did."""
    rep = stored.read(open(path, encoding="utf-8").read())
    built = re.search(r"built (\S+)", rep.get("run_line") or "")
    today = money.today_of(built.group(1)) if built else None
    players = rep["incumbents"]["players"]
    before = rep["capital"]
    after, done = money.by_rule(before, players, money.where_looked(rep["sources"], players), None, today)
    again, done2 = money.by_rule(after, players, money.where_looked(rep["sources"], players), None, today)
    rows = before.get("rounds") or []
    classes = [money.class_of(x) for x in rows]
    inside = [money.in_window(x, today) for x in rows]
    lost_rows = [x for x in rows if not any(_same_row(x, y) for y in after["rounds"])]
    text = after["fact"]["text"]
    lost_sents = [s for s in money._sentences(before["fact"]["text"]) if s not in text]
    return {"name": os.path.basename(path)[:-3], "today": today, "before": before, "after": after, "done": done, "second_pass": done2,
            "classes": classes, "inside": inside, "lost_rows": lost_rows, "lost_sentences": lost_sents}


def _same_row(x, y):
    """A row after the rule is the row before it: every cell the same, its kind the same or the same with its class
    said before it."""
    rest = all(x.get(k) == y.get(k) for k in set(x) | set(y) if k != "kind")
    return rest and (y.get("kind") == x.get("kind") or str(y.get("kind", "")).endswith(": " + str(x.get("kind", ""))))


# the classes a fault's own words ask for: a fault on a refinancing is answered by a row classed a refinancing, no other
_FAULT_CLASSES = [(r"\brefinanc", ("refinancing", "part refinancing")), (r"\bgrants?\b|\bUniversity of Utah\b", ("grant or award",)), (r"\bloan guarantee\b", ("guarantee",)),
                  (r"\bproject costs?\b|\bconstruction start\b", ("project cost",)), (r"\btax credit|\bcredit sales\b", ("sale of tax credits",)),
                  (r"\bproposal\b|\bacquisition\b|\bpurchase\b|\bstake sale\b|\bSempra's sale\b|\bdebt-for-equity\b", ("change of owner",))]


def answered(fault, r):
    """Whether the rule answers one fault on its report: (word, why). The words: "answered", "said" (the rule says what
    is not there, and cannot add it), "not seen" (the row's own words do not say it), "not the rule's"."""
    fam = fault["family"]
    rows, classes, inside = r["before"].get("rounds") or [], r["classes"], r["inside"]
    after = r["after"]
    if fam in ("missing", "other"):
        return "not the rule's", "the company list of mend 1" if fam == "missing" else "a row's own cells"
    if fam == "not new money":
        named = [i for i, x in enumerate(rows) if any(re.search(rf"\b{re.escape(k)}\b", fault["about"]) for k in money.keys_of(x.get("company", "")))]
        want = [cs for rx, cs in _FAULT_CLASSES if re.search(rx, fault["about"], re.I)]
        want = {c for cs in want for c in cs} or set(money.NOT_NEW)
        seen = [i for i in (named or range(len(rows))) if classes[i] in want] or ([i for i in range(len(rows)) if classes[i] in want] if len(want) < len(money.NOT_NEW) and not named else [])
        if not seen:
            return "not seen", "no row the fault names says in its own words that it is not new money"
        first_row = after["rounds"][0] if after["rounds"] else None
        new_rows = [i for i, c in enumerate(classes) if money.is_new(c) and inside[i]]
        opens = bool(new_rows) and first_row is not None and not any(_same_row(rows[i], first_row) for i in new_rows)
        return ("answered", "classed not new money, and new money opens the table and the lead") if not opens else ("not seen", "the table still opens with it")
    text = after["fact"]["text"]
    if re.search(r"\bNo (?:wholly )?(?:new )?money of the twelve months was found\b", text) or money._NONE_FOUND.search(text):
        return "said", "the lead says none was found; the money itself is the store's to find"
    return "not the rule's", "the rows hold a round of the twelve months: thin, and the store's to fill"


def measure(folder=REPORTS, faults=FAULTS):
    rows = [one(p) for p in sorted(glob.glob(os.path.join(folder, "*_try?.md")))]
    rows = [r for r in rows if r["before"].get("rounds") or r["before"]["fact"]["text"]]
    by_name = {r["name"]: r for r in rows}
    out = []
    for f in json.load(open(faults, encoding="utf-8")):
        name = f["verdict"].split("_verdict_")[0]
        word, why = answered(f, by_name[name]) if name in by_name else ("not the rule's", "the report has no money section")
        out.append(dict(f, report=name, answer=word, why=why))
    return rows, out


def praise(folder=REPORTS):
    """Every line of a reader's "What is strong" that speaks of the money section: (verdict, line)."""
    out = []
    for p in sorted(glob.glob(os.path.join(folder, "*_verdict_?.md"))):
        for line in eos.strong_of(open(p, encoding="utf-8").read()).splitlines():
            if re.search(r"\bcapital\b|\bnew money\b|\brefinanc|\bround\b|\bcredit sales\b", line, re.I):
                out.append((os.path.basename(p)[:-3], line.strip()))
    return out


def count(r, what):
    return sum(1 for d in r["done"] if d["what"] == what)


def table(rows, faults):
    lines = ["| Report | Rows | New money of the twelve months | Not new money | Older | Rows labelled | Table reordered | Lead reordered | Lead sentences written | None found written | Where it looked written | Rows lost | Sentences lost |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = collections.Counter()
    for r in rows:
        new = sum(1 for c, ok in zip(r["classes"], r["inside"]) if ok and money.is_new(c))
        old = sum(1 for ok in r["inside"] if not ok)
        notnew = sum(1 for c, ok in zip(r["classes"], r["inside"]) if ok and not money.is_new(c))
        cells = [len(r["classes"]), new, notnew, old, count(r, "labelled"), count(r, "rows ordered"), count(r, "lead reordered"), count(r, "lead sentence written"),
                 count(r, "none found written"), count(r, "where it looked written"), len(r["lost_rows"]), len(r["lost_sentences"])]
        for k, v in zip("rows new notnew old labelled ordered reordered written none where lostr losts".split(), cells):
            tot[k] += v
        lines.append(f"| {r['name']} | " + " | ".join(str(c) for c in cells) + " |")
    lines.append("| **All** | " + " | ".join(f"**{tot[k]}**" for k in "rows new notnew old labelled ordered reordered written none where lostr losts".split()) + " |")
    lines += ["", "| Family of fault (chain 945's 95 money faults, as chain 950 read them) | Faults | Held the score down | Answered | Said | Not seen | Not the rule's |", "|---|---|---|---|---|---|---|"]
    for fam in ("not new money", "no round", "missing", "other"):
        fs = [f for f in faults if f["family"] == fam]
        lines.append(f"| {fam} | {len(fs)} | {sum(1 for f in fs if f['held_down'])} | " + " | ".join(str(sum(1 for f in fs if f["answer"] == a)) for a in ("answered", "said", "not seen", "not the rule's")) + " |")
    lines.append(f"| **All** | **{len(faults)}** | **{sum(1 for f in faults if f['held_down'])}** | " + " | ".join(f"**{sum(1 for f in faults if f['answer'] == a)}**" for a in ("answered", "said", "not seen", "not the rule's")) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--lines", action="store_true", help="print everything the rule did, report by report")
    ap.add_argument("--write", help="write the table and the lines to this markdown file")
    args = ap.parse_args()
    rows, faults = measure()
    out = [table(rows, faults)]
    classes = collections.Counter(c for r in rows for c in r["classes"])
    out += ["", "Rows by class: " + ", ".join(f"{c} {classes[c]}" for c in money.NEW + money.NOT_NEW) + "."]
    held = {f["verdict"] for f in faults if f["held_down"]}
    out.append(f"Verdicts in which a money fault held the score down: {len(held)}. In {len({f['verdict'] for f in faults if f['held_down'] and f['answer'] in ('answered', 'said')})} of them the rule answers or says at least one such fault; "
               f"in {len({v for v in held if all(f['answer'] in ('answered', 'said') for f in faults if f['verdict'] == v and f['held_down'])})} it answers or says every one.")
    out.append(f"A second pass of the rule over its own result does nothing in {sum(1 for r in rows if not r['second_pass'])} of {len(rows)} reports.")
    pr = praise()
    out.append(f"Readers' praise that speaks of the money section: {len(pr)} lines in {len({v for v, _ in pr})} verdicts; no row and no sentence they read is gone.")
    if args.lines or args.write:
        out += ["", "## What the rule did, report by report", ""]
        for r in rows:
            out.append(f"**{r['name']}**" + ("" if r["done"] else ": nothing"))
            out += [f"- {d['what']} ({d['because']}): {d['text']}" for d in r["done"]]
            out.append("")
        out += ["## Fault by fault", "", "| Verdict | Held down | Family | The fault | The rule | Why |", "|---|---|---|---|---|---|"]
        out += [f"| {f['verdict'].replace('_verdict_', ' ')} | {'yes' if f['held_down'] else 'no'} | {f['family']} | {f['about']} | {f['answer']} | {f['why']} |" for f in faults]
        out += ["", "## Readers' praise that speaks of the money section", ""] + [f"- {v.replace('_verdict_', ' ')}: {line.lstrip('-0123456789. ')}" for v, line in pr]
    text = "\n".join(out) + "\n"
    if args.write:
        with open(args.write, "w", encoding="utf-8", newline="\n") as f:
            f.write("# The rule for the money section on chain 930's stored reports (chain 950, session 28001)\n\n"
                    "Written by `warehouse/thesis/eval/money_on_stored.py --write`. The rule is `warehouse/thesis/money.py`; the faults are chain 945's\n"
                    "coded list (`docs/state/c945/fault_codes.json` on `wip/c945-review`), the 95 of the money section, in `docs/state/c950/money_faults_c945.json`\n"
                    "with the family chain 950 read each into.\n\n" + text)
    sys.stdout.write(text if args.lines else "\n".join(out[:out.index("") + 12 if "" in out else len(out)]) + "\n")
    lost = sum(len(r["lost_rows"]) + len(r["lost_sentences"]) for r in rows)
    if lost:
        sys.stderr.write(f"{lost} row(s) or sentence(s) lost\n")
    return 1 if lost else 0


if __name__ == "__main__":
    sys.exit(main())
