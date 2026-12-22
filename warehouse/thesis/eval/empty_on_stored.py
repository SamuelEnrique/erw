"""Chain 950 (session 28000): the empty-line check (warehouse/thesis/empty_lines.py) measured on the reports chain 930
stored and its readers judged (docs/state/c930/reports/).

Energy Research Warehouse (ERW). No model call, no network. For each stored report: the lines the check takes out, by
rule, and for each line whether a reader of that report called it useful. "Called useful" is read off the two verdicts:
the section "What is strong" whole, and any sentence elsewhere with a word of praise (useful, strong, sharp, original,
best, keep, valuable, telling), is searched for the line's own marks (a document's number, a company or an agency it
names with a word of the line beside it, the name of its section). A hit is printed with the reader's sentence. Each
hit of the stored reports was then read by a person's eye (chain 950) and is in READ below with the reader's own words
and what they say: none calls the line useful. The script exits 1 when a line taken out is named in a reader's praise
and is not in READ, so a new rule or a new report cannot take out a praised line unseen.

Usage: python warehouse/thesis/eval/empty_on_stored.py [--reports DIR] [--lines] [--write FILE.md]
"""

import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import empty_lines as el  # noqa: E402
import stored  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
REPORTS = os.path.join(ROOT, "docs", "state", "c930", "reports")
PRAISE = re.compile(r"\b(?:useful|sharp(?:est)?|original|valuable|strongest|the best|worth keeping|keep (?:it|this|them|the))\b", re.I)
NOT_PRAISE = re.compile(r"\b(?:not|least|nothing|no|never|hardly|little|less|should drop|restates?|filler|pad(?:s|ded|ding)?)\b", re.I)
OTHER_PART = {"Policy": r"\b(?:polic(?:y|ies)\s+(?:paragraph|lead|sentence)|trends?|risks?|open questions?|compan(?:y|ies)|capital|timeline|twelve months|scope|terms?)\b",
              "The last twelve months": r"\b(?:polic(?:y|ies)|trends?|risks?|open questions?|capital|scope)\b"}
_SECTION_NAMES = {"Companies lead": r"compan(?:y|ies)[^.]{0,40}\b(?:lead|sentence|opening|intro\w*|paragraph)", "Policy lead": r"policy[^.]{0,30}\b(?:lead|sentence|opening|paragraph)",
                  "Policy": None, "Policy why": None, "The last twelve months": None}


# Each line the check takes out that a reader's praise names, read in its verdict (chain 950, 18 December 2026):
# (report, the line's first words) -> what the reader's sentence says of it.
READ = {
    ("curt_try3", "2026-02-26 California Public Utilities Commission: Decision 26-02-057"):
        "Reader a lists \"the D.26-02-057 orders\" under \"Every figure I could check traces exactly\": the figures are right. The same "
        "reader's fault 7 says of this line that the decision \"is new resource procurement, which the report's Scope puts out of bounds\" "
        "and \"mentions curtailment once in its 4,854 lines\". Called accurate, and called outside the niche: not called useful.",
    ("tc_try5", "2026-12-03 Congress and the President: Bipartisan American Affordability and Jobs Act of 2026 (H.R. 2347)"):
        "Reader a praises \"The Policy paragraph on H.R. 2347\", the section's lead, which stays whole. The line taken out is the list's "
        "line under it, whose why the twelve months' line of 3 December already says; reader b of the same report writes that Policy "
        "\"repeats the timeline\". The praised paragraph is kept: the line taken out was not called useful.",
}


def strong_of(verdict):
    """The words of a verdict's "What is strong" section."""
    m = re.search(r"^##\s*(?:\d+\.\s*)?What is strong[^\n]*\n(.*?)(?=^## |\Z)", verdict, re.S | re.M)
    return m.group(1).strip() if m else ""


def _sents(block):
    """A block of a verdict in sentences, each bullet and each table row read on its own."""
    for line in block.splitlines():
        line = line.strip(" \t-*|")
        if line:
            yield from el.sentences(line)


def praise_sentences(verdict):
    """Every sentence of the verdict a reader may have praised a line in: [(sentence, where)]. Its strong section whole
    ("strong"), and each sentence elsewhere that holds a word of praise and no word that turns it ("elsewhere")."""
    strong = strong_of(verdict)
    out = [(s, "strong") for s in _sents(strong)]
    rest = verdict.replace(strong, " ") if strong else verdict
    out += [(s, "elsewhere") for s in _sents(rest) if len(s) <= 500 and PRAISE.search(s) and not NOT_PRAISE.search(s)]
    return out


def marks(item):
    """What names a taken line in a reader's sentence: its documents' numbers, and its capitalised names of two words or
    more (an agency, a company, an act)."""
    text = item["text"]
    names = {n.strip() for n in re.findall(r"(?:[A-Z][A-Za-z0-9&'.-]+(?:\s+(?:of|the|and|for|on|to)\s+|\s+)){1,5}[A-Z][A-Za-z0-9&'.-]+", text)}
    return el.designators(text), {n for n in names if len(n) >= 8}


def called_useful(item, verdicts):
    """The readers' sentences that praise the line taken out: [(verdict name, sentence)]."""
    nums, names = marks(item)
    hits = []
    sect = _SECTION_NAMES.get(item["section"])
    other = OTHER_PART.get(item["section"])
    for vname, text in verdicts:
        for s, where in praise_sentences(text):
            if sect:      # a lead: the reader's sentence names the section's lead, sentence or opening
                if re.search(sect, s, re.I):
                    hits.append((vname, where, s))
            elif nums & el.designators(s) or (any(n in s for n in names) and el.covered(item["text"], s) >= 0.5):
                # a sentence about another part of the report (a trend, a risk, the Policy paragraph) praises that part
                hits.append((vname, where + (", of another part" if other and re.search(other, s, re.I) else ""), s))
    return hits


def read_as(name, item):
    """What a person read of a line taken out that a reader's praise names, or "" when no one has read it yet."""
    return next((v for (n, head), v in READ.items() if n == name and item["text"].startswith(head)), "")


def measure(folder=REPORTS):
    """One row a stored report: its name, whether readers judged it, what the check takes out, what a reader praised."""
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "*_try?.md"))):
        name = os.path.basename(f)[:-3]
        with open(f, encoding="utf-8") as fh:
            rep = stored.read(fh.read())
        verdicts = []
        for v in sorted(glob.glob(os.path.join(folder, name + "_verdict_?.md"))):
            with open(v, encoding="utf-8") as fh:
                verdicts.append((os.path.basename(v)[:-3], fh.read()))
        _, taken, left = el.take_out(rep)
        for t in taken:
            t["praised"] = called_useful(t, verdicts)
        rows.append({"name": name, "read": len(verdicts), "taken": taken, "left": left, "unread": len(rep["unread"]),
                     "lines": _lines(rep)})
    return rows


def _lines(rep):
    """How many lines of the kinds the check reads a report holds: its two leads' sentences, its Policy lines and the
    lines of its twelve months."""
    return (len(el.sentences(rep["incumbents"]["fact"]["text"])) + len(el.sentences(rep["policy"]["fact"])) + len(rep["policy"]["actions"])
            + len(rep["timing"]["changed"]))


def table(rows):
    out = ["| Report | Read by | Lines checked | Taken out | Counts its table | No link to the niche | Why is its title | Second telling | Named in a reader's praise | One act still in two sections |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    tot = [0] * 8
    for r in rows:
        by = [sum(1 for t in r["taken"] if t["rule"] == k) for k in el.RULES]
        praised = sum(1 for t in r["taken"] if t["praised"])
        vals = [r["lines"], len(r["taken"]), *by, praised, len(r["left"])]
        tot = [a + b for a, b in zip(tot, vals)]
        out.append(f"| {r['name']} | {r['read']} | " + " | ".join(str(v) for v in vals) + " |")
    out.append(f"| All {len(rows)} | {sum(r['read'] for r in rows)} | " + " | ".join(str(v) for v in tot) + " |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reports", default=REPORTS)
    ap.add_argument("--lines", action="store_true", help="print every line taken out")
    ap.add_argument("--write", help="write the table and every line taken out to this markdown file")
    a = ap.parse_args()
    rows = measure(a.reports)
    doc = [table(rows), ""]
    for r in rows:
        if not r["taken"] and not r["left"]:
            continue
        doc.append(f"### {r['name']}")
        for t in r["taken"]:
            doc.append(f"- Taken out ({t['rule'].replace('_', ' ')}; {t['section']}): {t['text']}")
            doc.append(f"  - Why: {t['because']}.")
            for v, where, s in t["praised"]:
                doc.append(f"  - NAMED by {v} ({where}): {s}")
            if t["praised"]:
                doc.append(f"  - Read: {read_as(r['name'], t) or 'NOT YET READ'}")
        for x in r["left"]:
            doc.append(f"- Left, one act in two sections: Policy: {x['policy']} / the twelve months: {x['twelve_months']}")
        doc.append("")
    text = "\n".join(doc)
    sys.stdout.reconfigure(encoding="utf-8")
    print(text if a.lines else table(rows))
    if a.write:
        with open(a.write, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    named = [(r["name"], t) for r in rows for t in r["taken"] if t["praised"]]
    unseen = [(n, t) for n, t in named if not read_as(n, t)]
    print(f"{len(named)} line(s) taken out are named in a reader's praise; {len(named) - len(unseen)} read and not called useful; {len(unseen)} not yet read",
          file=sys.stderr)
    return 1 if unseen else 0


if __name__ == "__main__":
    sys.exit(main())
