"""Chain 910 (session 23002): how often the wordings behind the sample's faults stand in the whole table
(warehouse/output/policy_actions.csv, read only) and in this machine's stored printed texts. Counts only; each is
a count of rows that match a pattern, not a count of faults: a row must still be read to be called one."""
import html
import os
import re

import pandas as pd

df = pd.read_csv("warehouse/output/policy_actions.csv", comment="#", dtype=str, keep_default_na=False)
df["day"] = df.event_date.str.slice(0, 10)
T = df.title.str.lower()
S = df.status.str.lower()
lead = (df.abstract + " " + df.first_paragraph)
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"


def show(label, mask, cols=("event_id", "day", "instrument", "action_status", "title"), n=6):
    print(f"\n== {label}: {int(mask.sum())} rows")
    for _, r in df[mask].sort_values("day", ascending=False).head(n).iterrows():
        print("   ", " | ".join(str(r[c])[:90] for c in cols))


bare = df.instrument == ""
show("1 no derived field at all (instrument empty)", bare, ("event_id", "day", "agency", "action_type", "retrieved_at", "title"), 24)
print("   of them: retrieved_at empty", int((bare & (df.retrieved_at == "")).sum()), "; text_status empty",
      int((bare & (df.text_status == "")).sum()), "; scored", int((bare & (df.significance != "")).sum()))
show("2 status line 'request for comment', instrument application, title without application/request/petition",
     S.str.contains("request for comment") & (df.instrument == "application") & ~T.str.contains("application|request|petition"))
show("3 a flow written 'dekatherms/day', 'Dth/day' or 'dekatherms a day' in the abstract or first paragraph, figure empty",
     lead.str.contains(r"\d[\d,]*\s*(?:dekatherms?/day|Dth/day|dekatherms? a day)", regex=True) & (df.figure_value == ""),
     ("event_id", "day", "figure_value", "title"))
show("3b the same wording, figure filled",
     lead.str.contains(r"\d[\d,]*\s*(?:dekatherms?/day|Dth/day|dekatherms? a day)", regex=True) & (df.figure_value != ""),
     ("event_id", "day", "figure_value", "figure_unit", "title"))
show("4 'Hawai' in the title, abstract or first paragraph, states without HI",
     (df.title + lead).str.contains("Hawai") & ~df.states.str.contains("HI"), ("event_id", "day", "states", "title"))
stub = df.first_paragraph.str.startswith("Take notice that the following hydroelectric application has been filed") & (df.first_paragraph.str.len() < 140)
show("5 FERC hydro notices whose first paragraph is the one opening line, states empty", stub & (df.states == ""),
     ("event_id", "day", "place_words", "title"))
print("   the same opening line, states filled:", int((stub & (df.states != "")).sum()))
noi = T.str.contains("notice of intent to prepare an environmental assessment")
show("6 'Notice of Intent To Prepare an Environmental Assessment', dates empty", noi & (df.dates == ""), ("event_id", "day", "dates", "title"))
print("   the same title, dates filled:", int((noi & (df.dates != "")).sum()))
ev = df.dates_evidence + " " + df.next_step_evidence + " " + df.figure_evidence + " " + df.place_words
show("7a an evidence span that holds a rule line '-----'", ev.str.contains("-----"), ("event_id", "day", "title"))
show("7b figure_evidence that begins in mid-sentence (a lower-case letter, a stop or a comma first)",
     df.figure_evidence.str.match(r"^[a-z.,;)]"), ("event_id", "day", "figure_evidence"))
show("7c place_words that begin in mid-sentence", df.place_words.str.match(r"^[a-z.,;)']"), ("event_id", "day", "place_words"))
show("7d dates_evidence span that begins in mid-sentence", df.dates_evidence.str.match(r"^[a-z.,;)]"), ("event_id", "day", "dates_evidence"))
show("8a docket_ids with a label kept ('CEQ ID', 'ASLBP NO', 'OE ')", df.docket_ids.str.contains(r"CEQ ID|ASLBP|(?:^|;)OE ", regex=True),
     ("event_id", "day", "docket_ids"))
show("8b docket_ids with a bare fragment of one to three digits", df.docket_ids.str.contains(r"(?:^|;)\d{1,3}(?:;|$)", regex=True),
     ("event_id", "day", "docket", "docket_ids"))
rel = df.action_type == "press_release"
show("9 releases read as announcement whose title says licenses, authorizes, proposes, schedules, approves, issues, orders or loan",
     rel & (df.instrument == "announcement") & T.str.contains(r"\b(?:licenses|authorizes|proposes|schedules|approves|issues|orders|loans?)\b", regex=True),
     ("event_id", "day", "title"), 12)
print("   releases:", int(rel.sum()), "; read as announcement:", int((rel & (df.instrument == "announcement")).sum()))
show("10 title or status line says cancel, action_status scheduled", (T + " " + S).str.contains("cancel") & (df.action_status == "scheduled"))


def stale(row):
    for part in row["dates"].split("; "):
        if "=" in part:
            k, d = part.split("=")
            if k in ("comments_due", "meeting", "intervention_due", "filing_due") and d < row["day"][:4] + "-01-01" and d[:4] < row["day"][:4]:
                return True
    return False


show("11 a comment, meeting, intervention or filing date of an earlier calendar year than the document", df.apply(stale, axis=1),
     ("event_id", "day", "dates", "title"))
show("12 title 'exemptions' (plural), instrument notice", T.str.contains(r"\bexemptions\b", regex=True) & (df.instrument == "notice"))
show("14 'technical conference' in the title, dates empty", T.str.contains("technical conference") & (df.dates == ""), ("event_id", "day", "first_paragraph"))
print("   'technical conference' in the title, dates filled:", int((T.str.contains("technical conference") & (df.dates != "")).sum()))
show("16a 'scoping comment sessions' or 'site review' in the title, instrument notice", T.str.contains("scoping comment session|site review") & (df.instrument == "notice"))
show("16b 'failure to file' in the title, instrument application", T.str.contains("failure to file") & (df.instrument == "application"))
show("16c 'reasonable period of time' in the title, instrument application", T.str.contains("reasonable period of time") & (df.instrument == "application"))
show("16d 'construction permit' or 'license' with status line 'issuance', instrument notice",
     T.str.contains("construction permit|operating license|combined license") & S.str.contains("issuance") & (df.instrument == "notice"))
show("17 sector policy on an NRC row tagged nuclear", (df.sector == "policy") & (df.agency == "NRC") & df.sector_tags.str.contains("nuclear"), ("event_id", "day", "title"))
print("   NRC rows scored:", int(((df.agency == "NRC") & (df.sector != "")).sum()))
print("\n== scored rows", int((df.significance != "").sum()), "; unscored", int((df.significance == "").sum()),
      "; newest scored_at", df.scored_at.max(), "; sector policy", int((df.sector == "policy").sum()))
print("   releases with an abstract or first paragraph kept:", int((rel & (lead.str.strip() != "")).sum()), "of", int(rel.sum()))

# the stored printed texts: wordings the date rules do not read
TEXTS = "warehouse/raw/policy_sources/fr_text"
hold = {r.fr_document_number: r for r in df.itertuples() if r.fr_document_number}
pats = {"A 'plans to issue an EA by <date>'": re.compile(rf"issue an? (?:EA|environmental assessment)[^.]{{0,40}}\bby\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)"),
        "B 'Issuance of (the) Final/License Order--<date>'": re.compile(rf"Issuance of (?:the )?(?:Final|License) Order\W+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)"),
        "C 'draft/final supplemental EIS <date>' in a schedule": re.compile(rf"Notice of Availability (?:of|for) the (?:draft|final) supplemental EIS\W+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)"),
        "D 'convene a technical conference ... <date>'": re.compile(rf"convene a (?:technical|staff-led|public)[^.]{{0,160}}?((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)"),
        "E 'immediately effective ... issued on <date>'": re.compile(rf"immediately effective[^.]{{0,80}}issued on\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)", re.S),
        "F 'site review ... on <weekday>, <date>'": re.compile(rf"site review[^.]{{0,80}}\bon\s+\w+day,\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)", re.S)}
MONTH_NO = {m: i for i, m in enumerate(MONTHS.split("|"), 1)}
found = {k: [0, 0] for k in pats}
n = 0
for name in os.listdir(TEXTS):
    doc = name[:-4]
    if doc not in hold:
        continue
    n += 1
    with open(os.path.join(TEXTS, name), encoding="utf-8", errors="replace") as f:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", f.read())))
    for k, pat in pats.items():
        m = pat.search(text)
        if not m:
            continue
        mm = re.match(rf"({MONTHS})\s+(\d{{1,2}}),\s+(20\d\d)", m.group(1))
        d = f"{mm.group(3)}-{MONTH_NO[mm.group(1)]:02d}-{int(mm.group(2)):02d}"
        found[k][0] += 1
        found[k][1] += d in hold[doc].dates
print(f"\n== stored printed texts of rows in the table: {n}")
for k, (a, b) in found.items():
    print(f"   {k}: {a} texts; the date held in `dates` on {b}, not held on {a - b}")
