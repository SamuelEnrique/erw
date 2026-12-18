"""Chain 940 probe: the listed kinds of Known limit, by company, as rules a first pass can read.

An eye read's first pass marks each kept row before it looks up any settled verdict. Eye read 377
(C940-639) showed the pass marking listed Known limits right from a wrong memory of the review's lists.
This script gathers the rules themselves: every distinct reason a hand-settled Known limit gives after
"listed" in docs/state/c940/settled_verdicts.csv, grouped by the company whose rows it settled, with
the number of rows each settles. It prints no event id and lists no row; a rule names its examples
only as its basis words them. Reading it before a first pass is reading the rules, not looking up the
verdict of a drawn row. The Known limits settled by eye reads alone carry no worded reason and are
only counted.

Since C940-643 it adds the dropped side: each distinct reason after "listed" among the dropped
sentences settled as Known limits in docs/state/c940/settled_dropped.csv, by company, after a blind
read of eye read 379 marked one right from its head (PG&E's deck of 24 April 2025).

Since C940-649 it ends with the rules of the kept rows settled right or not sure by hand, by verdict
and company: eye read 382's first pass marked the merger slide's 132 GW a Known limit, a row settled
right by hand (C940-299), and the sheet held only the rules of Known limits.

Usage: python -I runs/c940/probe_ids/listed_kinds_digest.py [settled_verdicts.csv [settled_dropped.csv]] > out.md
"""
import collections
import csv
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1] if len(sys.argv) > 1 else "docs/state/c940/settled_verdicts.csv"
dropped_path = sys.argv[2] if len(sys.argv) > 2 else "docs/state/c940/settled_dropped.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8")))


def first_clause(rule):
    """The rule's first clause: up to the first semicolon outside parentheses."""
    depth, cut = 0, len(rule)
    for i, ch in enumerate(rule):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == ";" and depth == 0:
            cut = i
            break
    return rule[:cut].rstrip(" ,.")


def rule_of(basis):
    """The rule a hand-settled basis words, or None for a basis not settled by hand.

    Since C940-647 every form is read: "listed: ...", "listed (C940-316): ...", "listed since
    C940-297: ...", "listed, and Q7's default (a Known limit): ..." and a basis that names the rule
    after its first colon without the word "listed" (the blind second read of eye read 100).
    Before, only the first two forms were matched, and FirstEnergy's 14,365 MW, listed since
    C940-297, was left off the sheet (eye read 381, C940-646).
    """
    basis = re.sub(r"\s+", " ", basis).strip()
    if not basis.startswith("settled by hand: "):
        return None
    text = basis[len("settled by hand: "):]
    m = re.match(r"listed(?: \([^)]*\))?: (.*)", text) or re.match(r"[^:]*?: (.*)", text)
    return first_clause(m.group(1) if m else text)


table_path = "runs/c940/table138/large_load_utility_filings.csv"
written, form_of = {}, {}
with open(table_path, encoding="utf-8") as fh:
    for t in csv.DictReader(line for line in fh if not line.startswith("#")):
        written[t["event_id"]] = (t["x_value_as_written"] + " " + t["x_unit_as_written"]).strip()
        # since C940-663: the form, the filer and the state as read part the rows of one day that share
        # a figure (AES's 8-K and 10-Q of 1 August 2024; WEC Energy Group's and Wisconsin Electric's 10-Qs)
        form_of[t["event_id"]] = f"{t['x_form']}, {t['parties']}, {t['x_state'] or 'no state'}"
covers = collections.defaultdict(list)


def cover(slug, rule, r):
    """Since C940-654: the figure as written and the filing date of each row a rule settles."""
    covers[(slug, rule)].append(f"{written.get(r['event_id'], r['mw'] + ' MW')} ({r['filed']} {form_of.get(r['event_id'], '')})")


def covers_line(slug, rule):
    c = collections.Counter(covers[(slug, rule)])
    items = sorted(c, key=lambda s: (s.split(" (")[-1], s))
    return "  - covers: " + "; ".join(f"{s} x{c[s]}" if c[s] > 1 else s for s in items)


by_slug = collections.defaultdict(collections.Counter)
other = collections.Counter()
for r in rows:
    if r["verdict"] != "known limits":
        continue
    rule = rule_of(r["basis"])
    if rule is None:
        other["by eye reads"] += 1
        continue
    by_slug[r["slug"]][rule] += 1
    cover(r["slug"], rule, r)

total_listed = sum(sum(c.values()) for c in by_slug.values())
print("# Listed kinds of Known limit, by company")
print()
print(f"From `{path}`: {total_listed} Known limits settled by hand, each with the rule its basis words, "
      f"{sum(other.values())} others ({', '.join(f'{k} {v}' for k, v in sorted(other.items()))}).")
print("Each line is a rule as its basis words it, with the number of rows it settles. No row is listed; a rule names its examples as its basis does.")
print("Since C940-654 each rule is followed by the figures it covers, as written, with the filing date: "
      "a figure of the same deck that is not among them is read for itself (eye read 386 stretched two rules).")
print()
for slug in sorted(by_slug, key=lambda s: -sum(by_slug[s].values())):
    c = by_slug[slug]
    print(f"## {slug} ({sum(c.values())})")
    print()
    for rule, k in c.most_common():
        print(f"- {k}: {rule}")
        print(covers_line(slug, rule))
    print()

# Since C940-655: the Known limits settled by eye reads alone, which have no rule a basis words
# (WEC's Cloverleaf copies among them), by company: each figure as written, its filing date and
# the words before it in the row's text, so a first pass can know them.
import hashlib
import json

sha_of, slug_of = {}, {}
with open(table_path, encoding="utf-8") as fh:
    for t in csv.DictReader(line for line in fh if not line.startswith("#")):
        sha_of[t["event_id"]], slug_of[t["event_id"]] = t["x_sentence_sha1"], t["x_slug"]
need = {r["event_id"] for r in rows if r["verdict"] == "known limits" and rule_of(r["basis"]) is None}
want = {sha_of[e] for e in need if e in sha_of}
sentence_of = {}
for slug in sorted({slug_of[e] for e in need if e in slug_of}):
    with open(f"runs/c925/extract/{slug}.jsonl", encoding="utf-8") as fh:
        for line in fh:
            d = json.loads(line)
            h = hashlib.sha1(d["sentence"].encode("utf-8")).hexdigest()
            if h in want:
                sentence_of[h] = re.sub(r"\s+", " ", d["sentence"])
texts = {e: sentence_of.get(sha_of.get(e, ""), "") for e in need}
by_eye = collections.defaultdict(list)
for r in rows:
    if r["verdict"] == "known limits" and rule_of(r["basis"]) is None:
        text = texts.get(r["event_id"], "")
        figure = written.get(r["event_id"], r["mw"] + " MW")
        number = figure.split(" ")[0]
        unit = figure.split(" ")[-1][:2] if " " in figure else ""
        m = (re.search(r"(?<![\d.,$])" + re.escape(number) + r"\s*" + re.escape(unit), text, re.I) if unit else None) \
            or re.search(r"(?<![\d.,$])" + re.escape(number) + r"(?![\d.,])", text)
        i = m.start() if m else -1
        window = text[max(0, i - 90):i + len(number) + 40].strip() if i >= 0 else text[:120]
        by_eye[r["slug"]].append((r["filed"] + " " + form_of.get(r["event_id"], ""), figure, window))
print("# Known limits settled by eye reads alone, by company")
print()
print(f"{sum(len(v) for v in by_eye.values())} rows whose basis is the eye reads' agreement, with no rule "
      "worded: each figure as written, its filing date and the words around it in its sentence (`runs/c925/extract/`).")
print()
for slug in sorted(by_eye, key=lambda s: -len(by_eye[s])):
    print(f"## {slug} ({len(by_eye[slug])})")
    print()
    for filed, figure, window in sorted(by_eye[slug]):
        print(f"- {figure} ({filed}): \"...{window}...\"")
    print()

dropped = list(csv.DictReader(open(dropped_path, encoding="utf-8")))
d_by_slug = collections.defaultdict(collections.Counter)
d_cover = collections.defaultdict(list)
d_other = 0
for r in dropped:
    if r["verdict"] != "known limits":
        continue
    rule = rule_of(r["basis"])
    if rule is None:
        d_other += 1
        continue
    d_by_slug[r["slug"]][rule] += 1
    # since C940-676: each sentence's filing date and document, so a blind read of a dropped
    # sentence can tell a listed copy from another copy of the same words (eye read 401's D8 and D44)
    d_cover[(r["slug"], rule)].append(f"{r['filed']} {r['doc_url'].rsplit('/', 1)[-1]}")

print("# The dropped side: sentences settled as Known limits")
print()
print(f"From `{dropped_path}`: {sum(sum(c.values()) for c in d_by_slug.values())} dropped sentences settled "
      f"by hand as Known limits, {d_other} others. A sentence here was rightly a row, or its figure is "
      "one the reading should have kept; a blind read marks it a Known limit.")
print()
for slug in sorted(d_by_slug, key=lambda s: -sum(d_by_slug[s].values())):
    c = d_by_slug[slug]
    print(f"## {slug} ({sum(c.values())})")
    print()
    for rule, k in c.most_common():
        print(f"- {k}: {rule}")
        print("  - sentences in: " + "; ".join(sorted(d_cover[(slug, rule)])))
    print()

by_verdict = {"right": collections.defaultdict(collections.Counter),
              "not sure": collections.defaultdict(collections.Counter)}
for r in rows:
    basis = re.sub(r"\s+", " ", r["basis"]).strip()
    if r["verdict"] in by_verdict and basis.startswith("settled by hand: "):
        rule = first_clause(basis[len("settled by hand: "):])
        by_verdict[r["verdict"]][r["slug"]][rule] += 1
        cover(r["slug"], ("v", r["verdict"], rule), r)

print("# Kept rows settled right or not sure by hand")
print()
print("A first pass that would mark one of these a Known limit, or right while a question is open, "
      "reads its rule here. Rows settled right by eye reads alone are not listed; those settled not sure "
      "by eye reads alone are in the last part.")
print()
for verdict in ("right", "not sure"):
    groups = by_verdict[verdict]
    print(f"## {verdict} ({sum(sum(c.values()) for c in groups.values())})")
    print()
    for slug in sorted(groups, key=lambda s: -sum(groups[s].values())):
        for rule, k in groups[slug].most_common():
            print(f"- {slug}, {k}: {rule}")
            if k <= 12:
                print(covers_line(slug, ("v", verdict, rule)))
    print()

# Since C940-670: rows settled not sure by eye reads alone. Eye read 398 met one of them, AES's
# 10-Q copy of its 310 MW (1 August 2024), whose 8-K copy of that day is on the not-sure list by
# hand above; the first pass read it under Q6 with no key on a list. Each is listed here with its
# key, so the lookup of runs/c940/probe_ids/eye_keys.py finds it.
eye_ns = [r for r in rows if r["verdict"] == "not sure" and not re.sub(r"\s+", " ", r["basis"]).strip().startswith("settled by hand: ")]
print(f"# Kept rows settled not sure by eye reads alone ({len(eye_ns)})")
print()
print("The eye reads agreed on each; no rule is worded. A first pass reads the open question its figure falls under.")
print()
for r in sorted(eye_ns, key=lambda r: (r["slug"], r["filed"])):
    print(f"- {r['slug']}: {written.get(r['event_id'], r['mw'] + ' MW')} ({r['filed']} {form_of.get(r['event_id'], '')})")
print()
