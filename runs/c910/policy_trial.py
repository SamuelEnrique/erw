"""Chain 910 (session 23002): a trial in memory of the mends proposed in docs/reviews/extraction-read-2026-12-14/policy_60.md.

Nothing is written under warehouse/ and no file of the repository is changed: warehouse/policy/fields.py is loaded
twice (as it stands, and with the proposed patterns set on the second copy in memory), and every row of
warehouse/output/policy_actions.csv is derived with both: from its stored printed text where this machine holds one
(warehouse/raw/policy_sources/fr_text, 1,618 of the table's documents), else from its own abstract or first paragraph.
The record of the Register (effective_on, comments_close_on) is not held here, so both copies run without it and the
comparison is of the same inputs. Prints each changed value, for reading one by one. No request, no model."""
import importlib.util
import os
import re
import sys

import pandas as pd

ROOT = os.getcwd()


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "warehouse", "policy", "fields.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


pf0, pf1 = load("fields_as_it_stands"), load("fields_with_the_mends")

# ---- the mends, set on the second copy ------------------------------------------------------------------------
# 1. the figure: "536,903 dekatherms/day (Dth/day)"
pf1.FIGURE = re.compile(pf1.FIGURE.pattern.replace("dekatherms per day|Dth/d|", "dekatherms/day|Dth/day|dekatherms per day|Dth/d|"), re.I)
pf1.UNIT_OF = dict(pf1.UNIT_OF, **{"dekatherms/day": "Dth/d", "dth/day": "Dth/d"})


# 2. the instrument
def swap(rules, name, old, new):
    hit = [i for i, (k, p) in enumerate(rules) if k == name and old in p.pattern]
    assert len(hit) == 1, (name, old, hit)
    k, p = rules[hit[0]]
    rules[hit[0]] = (k, re.compile(p.pattern.replace(old, new)))


R = list(pf1.INSTRUMENT_RULES)
# (a first wording, "exemptions?" in the plural everywhere, moved an EA "..., Finding of No Significant Impact, and
# Exemptions" from environmental_review to order; narrowed to a title that is the exemptions' own)
swap(R, "order", r"\bexemption\b.*\bissuance\b", r"\bexemption\b.*\bissuance\b|\bissuance of (?:multiple )?exemptions\b|;\s*exemptions\s*;\s*notice; issuance\b"
                                                r"|\bconstruction permit(?: and record of decision)?\s*;\s*notice; issuance\b")
swap(R, "order", r"(?:extends|renews|grants\b|", r"(?:extends|renews|grants\b|licenses\b|authorizes\b|")
swap(R, "notice", r"\bprocedural schedule\b", r"\bprocedural schedule\b|\breasonable period of time\b|\bfailure to file\b")
swap(R, "meeting", r"\bscoping sessions?\b", r"\bscoping (?:comment )?sessions?\b|\bsite review\b")
swap(R, "application", r"\brequest (?:under|for)\b", r"\brequest (?:under|for)\b(?! comments?\b)")
first_meeting = [i for i, (k, p) in enumerate(R) if k == "meeting"][0]
R.insert(first_meeting + 1, ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}schedules\b.{0,60}\b(?:meetings?|outreach|open house|hearings?|webinars?|workshops?)\b")))
pf1.INSTRUMENT_RULES = R

# 3. the status: a cancelled meeting is withdrawn; a termination the Commission has opened for comment is proposed
status0 = pf1.status


def status1(inst, action_type, title, status_line, event_date, dates):
    hay = f"{title} ; {status_line}".lower()
    if re.search(r"\bcancell?ation\b|\bcancell?ed\b", hay):
        return "withdrawn"
    if re.search(r"\btermination of license\b.*\bsoliciting\b", hay):
        return "proposed"
    return status0(inst, action_type, title, status_line, event_date, dates)


pf1.status = status1

# 4. the dates: "plans to issue an EA by", a schedule's draft or final supplemental EIS, "Issuance of (the) Final
#    Order--" and "License Order--"; a permit "immediately effective ... issued on"
C = list(pf1.CLAUSE_RULES)
k, p = C[0]
assert k == "review_due"
# (a first wording read any "notice of availability of the draft EIS on <date>" and took the past publication of two
# NRC drafts as a step; narrowed to a schedule's own line, "Issuance of Notice of Availability ..."; and "issue an EA
# by" took the superseded date of a revised schedule, "a Notice of Intent that informed the public that ... by": left out)
C[0] = (k, re.compile(p.pattern.replace(r"notice of availability of the (?:final )?eis[\s:-]*$",
                                         r"notice of availability of the (?:final )?eis[\s:-]*$"
                                         r"|issuance of (?:the )?notice of availability (?:of|for) the (?:draft |final )?(?:supplemental )?eis[\s:-]*$"), re.I))
assert C[0][1].pattern != p.pattern
C.insert(1, ("review_due", re.compile(r"^(?!.*\binformed the public\b).*\bissue an? (?:ea|eis|environmental assessment)\b[^.]{0,40}\bby\s*$", re.I)))
C.insert(2, ("decision_due", re.compile(r"issuance of (?:the )?(?:final|license) order[\s:-]*$", re.I)))
pf1.CLAUSE_RULES = C
dates0 = pf1.dates
IMMEDIATE = re.compile(rf"\bimmediately\s+effective\b[^.]{{0,80}}\bissued\s+on\s+((?:{pf1.MONTHS})\s+\d{{1,2}},\s+20\d\d)")


def dates1(text, record=None):
    out = dates0(text, record)
    t = re.sub(r"\s*\[\[Page \d+\]\]\s*", " ", text or "")
    m = IMMEDIATE.search(t)
    if m:
        d = pf1.iso(pf1.DATE.search(m.group(1)))
        if not any(k == "effective" and x == d for k, x, _ in out):
            out.append(("effective", d, pf1._sentence_at(t, m.start(), m.end())))
    return out


pf1.dates = dates1

# 5. the docket ids: a label kept ("CEQ ID: ...", "ASLBP No. ...", "OE Docket No. ..."), a bare "446" after "50-445 and"
pf1.DOCKET_HEAD = re.compile(r"\b(?:(?:OE\s+)?Docket\s+(?:ID\s+)?Nos?\.|Project\s+Nos?\.|SATS\s+No\.|ASLBP\s+No\.|(?:OE\s+)?Docket\s+ID|(?:OE\s+)?Docket)\s*", re.I)


def docket_ids1(docket):
    out = []
    for part in (docket or "").split(";"):
        if re.match(r"\s*CEQ ID\b", part, re.I):
            continue   # the identifier of an environmental review, not a docket
        part = pf1.DOCKET_HEAD.sub("", part.strip())
        for x in re.split(r"\s*(?:,|&|\band\b)\s*", part):
            x = x.strip().strip(".").upper()
            if not x or not re.search(r"\d", x):
                continue
            x = re.sub(r"^0+(\d{2,3}-\d)", r"\1", x)
            if re.fullmatch(r"\d{1,3}", x) and out and re.match(r"\d{2,3}-\d", out[-1]):
                x = out[-1].split("-")[0] + "-" + x   # "50-445 and 446"
            if x not in out:
                out.append(x)
    return ";".join(out)


pf1.docket_ids = docket_ids1

# 6. an evidence span does not end in a footnote's rule line
sentence0 = pf1._sentence_at
pf1._sentence_at = lambda text, i, j: re.sub(r"(?:\s*\\\d+\\)*\s*-{5,}\s*$", "", sentence0(text, i, j)).strip()

# ---- the trial ---------------------------------------------------------------------------------------------------
df = pd.read_csv("warehouse/output/policy_actions.csv", comment="#", dtype=str, keep_default_na=False)
TEXTS = "warehouse/raw/policy_sources/fr_text"
SHOW = ["instrument", "action_status", "dates", "next_step_date", "figure_value", "docket_ids"]
changed = {c: [] for c in SHOW}
span_changed = same_as_table = with_text = 0
for r in df.to_dict("records"):
    text = ""
    path = os.path.join(TEXTS, f"{r['fr_document_number']}.txt") if r["fr_document_number"] else ""
    if path and os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
        with_text += 1
    a, b = pf0.derive(r, text, None), pf1.derive(r, text, None)
    same_as_table += a["instrument"] == r["instrument"]
    span_changed += (a["dates_evidence"], a["next_step_evidence"], a["figure_evidence"]) != (b["dates_evidence"], b["next_step_evidence"], b["figure_evidence"])
    for c in SHOW:
        if a[c] != b[c]:
            changed[c].append((r["event_id"], r["event_date"][:10], r["title"][:88], a[c], b[c]))
import hashlib   # noqa: E402  the digest policy_trial_file.py prints for the mended file, to set beside this one
print("digest of every changed value:", hashlib.sha256("\n".join(sorted(
    f"{e}|{c}|{y}" for c in SHOW for e, _, _, _, y in changed[c])).encode("utf-8")).hexdigest()[:16])
print(f"rows {len(df)}; derived from a stored printed text {with_text}; the copy as it stands gives the table's own instrument on {same_as_table}")
print(f"rows whose evidence spans change (a rule line taken off, or a date added): {span_changed}")
for c in SHOW:
    print(f"\n== {c}: {len(changed[c])} rows change")
    kinds = {}
    for _, _, _, x, y in changed[c]:
        key = f"{x} -> {y}" if c in ("instrument", "action_status") else "changed"
        kinds[key] = kinds.get(key, 0) + 1
    if c in ("instrument", "action_status"):
        for key, v in sorted(kinds.items(), key=lambda kv: -kv[1]):
            print(f"   {v:4d}  {key}")
    for e, d, t, x, y in sorted(changed[c], key=lambda z: z[1], reverse=True):
        if c == "dates":
            gained = [p for p in y.split("; ") if p and p not in x.split("; ")]
            lost = [p for p in x.split("; ") if p and p not in y.split("; ")]
            print(f"   {e} {d} | {t} | gained {gained} lost {lost}")
        else:
            print(f"   {e} {d} | {t} | {x[:60]} -> {y[:60]}")
