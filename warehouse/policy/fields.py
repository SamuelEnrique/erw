#!/usr/bin/env python3
"""The precise fields of a policy action (session 3056, chain 166): body, instrument, status, every dated step the
document states, the next step, and the action's own figure, each kept with the words it was read from.

Energy Research Warehouse (ERW), platform tool 12. warehouse/connectors/policy_sources.py calls derive() for each
action it builds, with the Federal Register's record of the document (or none, for a news release) and the
document's text (the printed text of a Register document, read once; a release's title and summary). No model is
called and nothing is guessed: a field the record and the text do not state is empty. The audit these fields answer
is docs/reviews/policy-audit-2026-11-06.md (classes 1 to 5 and 8); the fixture is tests/fixtures/policy/.

The columns, added beside the table's own (no column the Digest or the page reads changes its name or meaning):

  body                the issuing body at the level a reader filters by: FERC, NRC, DOE, EPA, IRS, Treasury, BOEM,
                      BLM, OSMRE, BSEE, Interior, PUCT, CPUC, or "<State> Governor" for a governor's release listed
                      on a commission's page (`agency` keeps the connector's short name)
  instrument          one of INSTRUMENTS: what the document is, read from its title and action line (`action_type`
                      keeps the Register's category)
  action_status       one of STATUSES, as of the document's date
  dates               every dated step the text states, as "kind=YYYY-MM-DD" joined by "; " (kinds: KINDS)
  dates_evidence      the words each date stands in, in the same order, joined by " | "
  next_step           the first dated step on or after the document's date, as words ("comments due")
  next_step_date      its date (YYYY-MM-DD)
  next_step_evidence  the words it stands in
  figure_value        the action's own figure, a number (USD as dollars), only from the title or the document's
                      opening paragraph and only with one of the units of FIGURE_UNITS
  figure_unit         MW, GW, kW, MWh, kV, Dth/d, Bcf/d, MMcf/d or USD
  figure_evidence     the sentence it stands in
  docket_ids          the docket and project numbers, one form each ("50-616", never "050-616"), joined by ";"
  scope               "" for an energy action, or "out of scope: <why>" (session 3129, OUT_OF_SCOPE below)
  fields_from         what the fields were read from: "record and text", "text", "record and summary", "summary",
                      "record", or "title" (a release: its title and its feed's summary are its text)
"""

import re

FIELD_COLS = ["body", "instrument", "action_status", "dates", "dates_evidence", "next_step", "next_step_date",
              "next_step_evidence", "figure_value", "figure_unit", "figure_evidence", "docket_ids", "fields_from", "scope"]

INSTRUMENTS = ["rule", "proposed_rule", "order", "guidance", "approval", "lease_sale", "award", "application",
               "complaint", "environmental_review", "meeting", "decision", "notice", "announcement"]
STATUSES = ["proposed", "final", "effective", "stayed", "vacated", "withdrawn", "filed", "open", "scheduled", "issued",
            "announced"]
KINDS = ["effective", "expires", "comments_due", "intervention_due", "review_due", "decision_due", "meeting",
         "filing_due", "review_petition_due"]   # session 3141: a filing's deadline; a court petition's deadline
KIND_WORDS = {"effective": "takes effect", "expires": "ends", "comments_due": "comments due",
              "intervention_due": "interventions or hearing requests due", "review_due": "environmental document due",
              "decision_due": "decision due", "meeting": "meeting or session", "filing_due": "filings due",
              "review_petition_due": "petitions for judicial review due"}
FIGURE_UNITS = ["MW", "GW", "kW", "MWh", "kV", "Dth/d", "Bcf/d", "MMcf/d", "USD"]

# The Register's agency names (its record's `agencies`) and the body each is filed under. A department is the body
# only when no bureau of it is named.
BODIES = {"Federal Energy Regulatory Commission": "FERC", "Nuclear Regulatory Commission": "NRC",
          "Environmental Protection Agency": "EPA", "Internal Revenue Service": "IRS",
          "Ocean Energy Management Bureau": "BOEM", "Land Management Bureau": "BLM",
          "Surface Mining Reclamation and Enforcement Office": "OSMRE",
          "Safety and Environmental Enforcement Bureau": "BSEE", "Reclamation Bureau": "Reclamation",
          "Fish and Wildlife Service": "FWS", "Indian Affairs Bureau": "BIA", "Geological Survey": "USGS",
          "National Park Service": "NPS", "Energy Department": "DOE", "Interior Department": "Interior",
          "Treasury Department": "Treasury"}
DEPARTMENTS = {"DOE", "Interior", "Treasury"}
# Without the record (a row read before this session): the docket's own prefix names the bureau
DOCKET_BODY = [(re.compile(r"\bBOEM-"), "BOEM"), (re.compile(r"\b(?:SATS No\.|OSM-)"), "OSMRE"), (re.compile(r"\bBSEE-"), "BSEE")]
GOVERNOR = re.compile(r"^\s*Governor\s+[A-Z][a-z]+", re.I)
GOVERNOR_STATE = {"PUCT": "Texas", "CPUC": "California"}

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
# session 3125: a release writes "Tue., Oct. 13, 2026"; the abbreviated months are read too (longest first)
MONTHS_ABBR = r"Sept\.?|Jan\.?|Feb\.?|Mar\.?|Apr\.?|Jun\.?|Jul\.?|Aug\.?|Sep\.?|Oct\.?|Nov\.?|Dec\.?"
DATE = re.compile(rf"\b({MONTHS}|{MONTHS_ABBR})\s+(\d{{1,2}}),\s+(20\d\d)\b")
MONTH_NO = {m: i for i, m in enumerate(MONTHS.split("|"), 1)}
MONTH_NO.update({m[:3]: i for m, i in list(MONTH_NO.items())})
MONTH_NO["Sept"] = 9
# a full stop that ends a sentence: not the stop of p.m., a.m., No., Nos., U.S., Inc., Co., Corp., L.P., e.g., i.e., St.
ABBREV = re.compile(r"(?:\b[ap]\.m|\bNos?|\bU\.S|\bInc|\bCo|\bCorp|\bL\.P|\bLtd|\be\.g|\bi\.e|\bSt|\bNo|\bDr|\bMr|\bMs|\b[A-Z])$")


def _sentences_end(text, start, end):
    """The offset of the last sentence end in text[start:end] (after its stop), or start."""
    best = start
    for m in re.finditer(r"\.\)?\s+(?=[A-Z\[(\"`])|\n\s*\n", text[start:end]):
        stop = start + m.start()
        if text[stop] == "." and ABBREV.search(text[max(0, stop - 8):stop]):
            continue
        best = start + m.end()
    return best


def _sentence_at(text, i, j):
    """The sentence that holds text[i:j], at most 400 characters, whitespace folded."""
    a = _sentences_end(text, max(0, i - 400), i)
    m = None
    for m in re.finditer(r"\.(?:\s+|$)|\n\s*\n", text[j:j + 400]):
        stop = j + m.start()
        if text[stop:stop + 1] == "." and ABBREV.search(text[max(0, stop - 8):stop]):
            m = None
            continue
        break
    b = j + m.end() if m else min(len(text), j + 400)
    # chain 910: a footnote's rule line, and the marks before it, are no part of the sentence
    return re.sub(r"(?:\s*\\\d+\\)*\s*-{5,}\s*$", "", re.sub(r"\s+", " ", text[a:b]).strip()).strip()


def iso(m):
    return f"{m.group(3)}-{MONTH_NO[m.group(1).rstrip('.')]:02d}-{int(m.group(2)):02d}"


def body(agency, record=None, docket="", title="", parties=""):
    """The issuing body (above): the record's most specific agency, else the docket's bureau, else a governor's
    release on a commission's page, else the connector's agency."""
    names = [BODIES.get(n) for n in (record or {}).get("agencies") or []]
    names = [n for n in names if n]
    if "FERC" in names:
        return "FERC"
    named = [n for n in names if n not in DEPARTMENTS]
    if named:
        return named[0]
    for pat, b in DOCKET_BODY:
        if pat.search(docket or ""):
            return b
    if agency in GOVERNOR_STATE and (GOVERNOR.search(title or "") or "Governor" in (parties or "")):
        return f"{GOVERNOR_STATE[agency]} Governor"
    return names[0] if names else agency


# The instrument rules, in order: the first that matches is the instrument. `hay` is the title and the Register's
# action line, lower case; for a release, its opening words too (a release names its order in its first sentence).
INSTRUMENT_RULES = [
    ("complaint", re.compile(r"\bv\.\s|\bcomplaint\b")),
    # session 3153 (the third sample): an agency's information collection and a revised procedural schedule are
    # notices, not applications; a release that an agency will brief, discuss, hold or host something is a meeting's;
    # a release that it extends, renews, grants or issues a licence is an order's, that it approves or expands an
    # authority an approval's (the release title is read; `^` is the title's start)
    ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:to|will) (?:brief|discuss|hold|host)\b")),
    # chain 910: "NRC Schedules Public Outreach to Discuss ..." (four words stand before "to discuss")
    ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}schedules\b.{0,60}\b(?:meetings?|outreach|open house|hearings?|webinars?|workshops?)\b")),
    ("order", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:extends|renews|grants\b|licenses\b|authorizes\b|issues\b.{0,50}\b(?:licen[cs]es?|permits?|approvals?|orders?|authorizations?))")),
    ("approval", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:approves|expands)\b")),
    ("lease_sale", re.compile(r"\blease sale\b|\bnotice of sale\b")),
    ("guidance", re.compile(r"\bpolicy statement\b|\bguidance\b|\bregulatory guide\b|\bdraft guide\b|\btrial guide\b|\bstaff guidance\b")),
    # session 3140 (the fresh audit): an agency's order on a petition is an order, not the petition
    ("order", re.compile(r"\bemergency orders?\b|\bauthorization for continued project operation\b|;\s*exemption\s*$|\bexemption\b.*\bissuance\b|\border no\.|\border on petition\b|;\s*order\b(?! imposing procedures)")),
    # chain 910: "Issuance of Multiple Exemptions", "...; Exemptions" with "Notice; issuance.", and a construction permit
    # issued ("...; Construction Permit and Record of Decision", "Notice; issuance.") are orders too
    ("order", re.compile(r"\bissuance of (?:multiple )?exemptions\b|;\s*exemptions\s*;\s*notice; issuance\b"
                         r"|\bconstruction permit(?: and record of decision)?\s*;\s*notice; issuance\b")),
    # an application the Commission has accepted or that was tendered is an application, whatever else its title says
    ("application", re.compile(r"\bapplication (?:accepted|tendered)\b|\bnotice of (?:intent to file )?(?:license )?application\b")),
    # session 3153: after an accepted or tendered application, which a procedural schedule may accompany
    ("notice", re.compile(r"\bform \d+\b|\binformation collection\b|\binterrogatories\b|\bprocedural schedule\b"
                          # chain 910: a certifying agency's deadline and a licensee's failure to file are notices
                          r"|\breasonable period of time\b|\bfailure to file\b")),
    # session 3140: a scoping period is a review step even where its notice also names its sessions
    ("environmental_review", re.compile(r"\bscoping period\b")),
    # session 3140: a hearing's notice, a technical conference, an open house and meetings (plural) are meetings
    ("meeting", re.compile(r"\bscoping (?:comment )?sessions?\b|\bsite review\b|\bpublic (?:meeting|forum|hearing)s?\b|\bmeetings?\b|\bto hold\b.*\bhearing\b|\bnotice of hearing\b|\bconference\b|\bopen house\b")),
    ("environmental_review", re.compile(r"\benvironmental (?:assessment|impact statement|review)\b|\bscoping period\b|\bfinding of no significant impact\b|\benvironmental issues\b")),
    # session 3140: an agency proposing or issuing a general permit (EPA's NPDES permits) grants an approval
    ("approval", re.compile(r"\bgeneral permit\b|\bpermit (?:issuance|reissuance)\b|\breissuance of\b[^;]{0,60}\bpermit\b")),
    ("application", re.compile(r"\bapplications?\b|\brequest (?:under|for)\b(?! comments?\b)|\bnotice of request\b|\bnotice; receipt\b|\bamendment request\b|\bpetition for\b")),
    ("approval", re.compile(r"\bapproval\b|\bapproving\b|\bapproves?\b|\bclean data determination\b")),
    ("decision", re.compile(r"\bdecisions? on\b")),
    ("award", re.compile(r"\bfunding\b|\bgrants?\b|\bawards?\b|\bselects?\b|\bselected\b|\binvestments?\b")),
]
PERMIT_APPROVAL = next(p for k, p in INSTRUMENT_RULES if k == "approval" and "general permit" in p.pattern)
RULE_APPROVAL = [p for k, p in INSTRUMENT_RULES if k == "approval"][-1]
MONEY_WORD = re.compile(r"\$\s?\d")


def instrument(action_type, title, status_line="", lead=""):
    hay = f"{title} ; {status_line}".lower()
    if action_type == "press_release":
        hay += " ; " + (lead or "")[:700].lower()
    if action_type in ("rule", "proposed_rule"):
        # a Register rule is a rule, or the approval of a state's program or plan that the Register files as one
        return "approval" if RULE_APPROVAL.search(hay) or PERMIT_APPROVAL.search(hay) else action_type
    for name, pat in INSTRUMENT_RULES:
        if (name == "approval" and pat is RULE_APPROVAL) or (name == "award" and action_type != "press_release"):
            continue   # a program's approval is read only of a Register rule (above); an award only of a release
        if name == "award":
            # session 3140: an award's words in the title, or beside a sum of money; a feature story that names a
            # program is no award
            t = (title or "").lower()
            if not (pat.search(t) or (MONEY_WORD.search(hay) and pat.search(hay))):
                continue
        if pat.search(hay):
            return name
    if re.search(r"\border\b", (status_line or "").lower()) and not re.search(r"order imposing procedures", (status_line or "").lower()):
        return "order"
    return "announcement" if action_type == "press_release" else "notice"


def status(inst, action_type, title, status_line, event_date, dates):
    """The action's status as of its document (STATUSES)."""
    hay = f"{title} ; {status_line}".lower()
    # session 3060, on the whole table: a reinstatement of a terminated lease, a land order's "withdrawal" of land from
    # entry, a meeting on a termination plan and a request ("motion to vacate", "partial vacatur" asked for) are not
    # an action withdrawn or vacated; a termination still proposed is proposed
    # chain 910: a meeting or session called off is withdrawn; a termination the Commission has opened for comment
    # ("Notice of Termination of License ... by Implied Surrender and Soliciting Comments") is still proposed
    if re.search(r"\bcancell?ation\b|\bcancell?ed\b", hay):
        return "withdrawn"
    if re.search(r"\bproposed termination\b|\btermination of license\b.*\bsoliciting\b", hay):
        return "proposed"
    if inst != "meeting" and not re.search(r"\breinstatement\b|\bpublic land order\b|\barea withdrawal\b", hay) and re.search(
            r"\bwithdraw(?:al|n|s)?\b|\bterminat(?:ion|ed|es|e)\b", hay):
        return "withdrawn"
    if re.search(r"\bvacat(?:ur|ed|es|e)\b", hay) and not re.search(r"\bmotion to vacate\b|\bvacate in part\b|\bpartial vacatur\b", hay):
        return "vacated"
    if re.search(r"\bstay of\b|\bstayed\b|;\s*stay\b|\badministrative stay\b", hay):
        return "stayed"
    eff = [d for k, d, _ in dates if k == "effective"]
    if inst in ("rule", "approval", "proposed_rule"):
        if action_type == "proposed_rule" or re.search(r"\bproposed\b", (status_line or "").lower()) or \
                (action_type == "notice" and re.match(r"\s*(?:notice of )?proposed\b", (title or "").lower())):
            return "proposed"   # session 3140: "Proposed Reissuance of NPDES General Permit" is proposed
        return "effective" if eff and min(eff) <= event_date else "final"
    if inst in ("guidance", "lease_sale"):
        return "proposed" if re.search(r"\bdraft\b|\bproposed\b|\btrial\b", hay) else ("final" if inst == "lease_sale" else "issued")
    if inst == "environmental_review":
        if re.search(r"\bscoping\b|\bintent to prepare\b", hay):
            return "open"
        if re.search(r"\bschedule\b", hay):
            return "scheduled"
        return "issued"
    if inst in ("application", "complaint"):
        return "filed"
    if inst == "meeting":
        return "scheduled"
    if inst in ("award", "announcement"):
        return "announced"
    # session 3153: a notice of a proposal ("Proposed Reinstatement of ... Lease") is proposed; one of a schedule is
    # scheduled
    if inst == "notice" and re.match(r"\s*(?:notice of )?proposed\b", (title or "").lower()):
        return "proposed"
    if inst == "notice" and re.search(r"\bschedule\b", hay):
        return "scheduled"
    if inst == "notice" and eff and min(eff) <= event_date:
        return "effective"
    return "issued"


# What the words before a date say of it, in the order they are tried. The clause is the text between the sentence's
# start (or the date before it in the same sentence) and the date.
CLAUSE_RULES = [
    # session 3141: a schedule may write its dates after two hyphens ("Issuance of EA--August 21, 2026")
    ("review_due", re.compile(r"issuance of (?:the )?(?:ea|eis|final eis|environmental assessment)[\s:-]*$|notice of availability of the (?:final )?eis[\s:-]*$"
                              # chain 910: a schedule's line "Issuance of Notice of Availability of the draft supplemental EIS"
                              r"|issuance of (?:the )?notice of availability (?:of|for) the (?:draft |final )?(?:supplemental )?eis[\s:-]*$", re.I)),
    # chain 910: "Commission staff plans to issue an EA by December 15, 2026" (not the date a revised schedule replaces:
    # "a Notice of Intent that informed the public that Commission staff plans to issue an ... (EA) by")
    ("review_due", re.compile(r"^(?!.*\binformed the public\b).*\bissue an? (?:ea|eis|environmental assessment)\b[^.]{0,40}\bby\s*$", re.I)),
    # chain 910: a schedule's "Issuance of Final Order--June 17, 2027", "Issuance of the License Order--October 21, 2027"
    ("decision_due", re.compile(r"issuance of (?:the )?(?:final|license) order[\s:-]*$", re.I)),
    ("decision_due", re.compile(r"decision deadline\W*(?:\\\d+\\)?[\s:-]*$", re.I)),
    # session 3141: a court petition's deadline ("A petition for review ... shall be filed ... no later than")
    ("review_petition_due", re.compile(r"\bpetitions? for (?:judicial )?review\b.{0,200}(?:no later than|by|before)\s*$", re.I)),
    # session 3125: a water quality certification's deadline ("Reasonable Period of Time to Act on the Certification
    # Request: One year, August 27, 2027")
    ("decision_due", re.compile(r"reasonable period of time to act on the certification request:\s*(?:[a-z]+ )?(?:years?|months?)?\W*$", re.I)),
    # session 3152 (the third sample): an agency's own deadline for its final rule ("Final rules ... must be issued no
    # later than"); a hearing already scheduled ("the public hearing scheduled for Wednesday, May 27, 2026, ...")
    ("decision_due", re.compile(r"\bmust be issued\b.{0,40}(?:no later than|by|before)\s*$", re.I)),
    ("meeting", re.compile(r"\bhearings? (?:is |are |was )?scheduled for\s*$", re.I)),
    # session 3125: an event's date under its own heading ("When: Tue., Oct. 13, 2026"; "Scoping Session / Date:")
    ("meeting", re.compile(r"^\W*when:\s*$", re.I)),
    # session 3141: "commenting on the PAD", and the answers a notice asks for, are comments
    ("comments_due", re.compile(r"\bcomment(?:s|ing)?\b|\banswers?\b", re.I)),
    # session 3152: objections, and requests for hearings, are a party's like interventions
    ("intervention_due", re.compile(r"\bintervene\b|\bintervention\b|\bprotests?\b|\brequests? for (?:a )?hearings?\b|\bhearing request|"
                                    r"\brequesting a (?:public )?hearing\b|\bobjections?\b", re.I)),
    # session 3141: a filing the action asks of someone ("Final amendments to the application must be filed ... on or
    # before"; a reporting deadline extended "to" a date); session 3152: compliance filings and a compliance date, a
    # payment's due date
    ("filing_due", re.compile(r"\bmust be filed\b|\bshall be filed\b|\breporting deadline\b|\bdeadline\b[^.]{0,120}\bto\s*$|"
                              r"\bfilings?\b|\bcompliance\b|\bdue date\b", re.I)),
    ("effective", re.compile(r"\b(?:is|are|will be|becomes?|shall be) effective(?: on| as of)?\s*$|\beffective date is\s*$|\bfor a period effective\s*$|\bin effect beginning(?: on)?\s*$|\btakes? effect(?: on)?\s*$", re.I)),
    ("meeting", re.compile(r"\b(?:scoping|public) (?:session|meeting)s?\b[^.]{0,120}$|\bhearing (?:will be held|is scheduled)\b[^.]{0,60}$"
                           # session 3152: a hearing someone will hold too ("EPA will hold an online (i.e., virtual) public hearing on")
                           r"|\b(?:will|to) (?:also )?hold\b.{0,120}\b(?:meetings?|hearings?)\b.{0,100}$", re.I)),
]
# A date in these words is not a step of the action: a filing's or a signature's own date.
NOT_A_STEP = re.compile(r"(?:\bdated|\bdate filed|\bfiled on|\bsigned on|\bsubmitted on|\bopening of this docket on|\bas of)\W*$", re.I)
# A deadline's words end right before its date (its hour taken out): "must be filed by", "on or before", "is", ":"
DEADLINE_END = re.compile(r"(?:\bdue(?: on| by)?|\bby|\bbefore|\bno later than|\blater than|\buntil|\bis|\bshortened to|\bperiod to|:)\s*$", re.I)
WEEKDAY = r"Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|Mon\.|Tue\.|Tues\.|Wed\.|Thu\.|Thurs\.|Fri\.|Sat\.|Sun\."
# session 3141: an hour with or without minutes or "p.m." ("2 p.m., Paris time"; "5:00 Eastern Time")
# session 7001 (policy faults row 7): a time zone without "Time" ("by 5:00 p.m. Eastern on November 16, 2026")
HOUR_ETC = re.compile(rf"\s*(?:\d{{1,2}}:\d\d(?:\s*[ap]\.?m\.?)?,?|\d{{1,2}}\s*[ap]\.?m\.?,?|Eastern (?:Standard |Daylight )?Time|E[DS]?T|"
                      rf"(?:Eastern|Central|Mountain|Pacific)(?: (?:Standard|Daylight|Prevailing))?|"
                      rf"[A-Z][a-z]+ time|on|at|,|{WEEKDAY})\s*$")


def dates(text, record=None):
    """[(kind, date, evidence)] of every dated step the record and the text state, in the text's order, each (kind,
    date) once. The record's effective_on and comments_close_on are taken with the sentence that states them (or
    the record's own field name when no sentence does)."""
    out, seen, last = [], set(), None
    # a page mark, with the line breaks around it, can stand between a deadline's words and its date
    text = re.sub(r"\s*\[\[Page \d+\]\]\s*", " ", text or "")
    for m in DATE.finditer(text):
        before = text[max(0, m.start() - 300):m.start()]
        # the clause: from the sentence's start, or from the date before it in the same sentence
        cut = _sentences_end(text, max(0, m.start() - 300), m.start()) - max(0, m.start() - 300)
        clause = before[cut:]
        whole = re.sub(r"\s+", " ", clause)   # session 3141: the sentence to this date, other dates and all
        prev = list(DATE.finditer(clause))
        if prev:
            clause = clause[prev[-1].end():]
        clause = re.sub(r"\s+", " ", clause)
        if NOT_A_STEP.search(clause):
            continue
        # session 3141: a date being replaced ("June 4, 2026'' to read, ``This RG is effective on August 18, 2026.''")
        if re.match(r"""[\s,.'"`]{0,6}to read\b""", text[m.end():m.end() + 24]):
            continue
        # the hour of a deadline stands between its words and its date ("by 5:00 p.m. Eastern Time on")
        clause_w = HOUR_ETC.sub("", clause)
        while clause_w != clause:
            clause, clause_w = clause_w, HOUR_ETC.sub("", clause_w)
        kind = None
        # session 3125: a date under a heading of its own ("Evening Scoping Session" / "Date: Tuesday, ..."): the
        # heading is the line before, which a blank line keeps out of the clause
        if re.fullmatch(r"\W*date:\s*", clause, re.I) and re.search(
                r"\b(?:session|meeting|hearing|forum)\b[^\n]{0,40}\n\s*\n?\s*date:\s*\S*\s*$", text[max(0, m.start() - 160):m.start()], re.I):
            kind = "meeting"
        for k, pat in CLAUSE_RULES:
            if k in ("comments_due", "intervention_due", "filing_due"):
                hits = list(pat.finditer(clause))
                # the date is these words' only when it follows them closely and a deadline's words end the clause
                # (session 3141: a filing's deadline too, which may end "to" a date)
                ends = DEADLINE_END.search(clause) or (k == "filing_due" and re.search(r"\bto\s*$", clause))
                if hits and len(clause) - hits[0].end() <= 200 and ends:
                    kind = k
                    break
            elif pat.search(clause):
                kind = k
                break
        # session 3125: a list of meetings ("Tue., Oct. 13, 2026 at 1 p.m. (Virtual) Tue., Oct. 27, 2026"): a date that
        # follows a meeting's date by no more than its hour and its place is a meeting too
        if kind is None and last and last[0] == "meeting" and m.start() - last[1] < 60 and \
                re.fullmatch(r"\s*(?:at\s+)?[\d:\s]*(?:[ap]\.?m\.?)?\s*(?:\([^)]{0,30}\))?\s*(?:and)?\s*", clause, re.I):
            kind = "meeting"
        if kind is None and re.fullmatch(r"\W*through\s*", clause) and last and last[0] == "effective" \
                and m.start() - last[1] < 40:
            kind = "expires"   # "effective September 17, 2026, through September 16, 2027"
        # session 3141: a deadline moved "from March 31, 2026, to October 30, 2026": the new date is the filing's
        if kind is None and re.fullmatch(r"\W*to\s*", clause) and re.search(r"\bdeadline\b", whole, re.I):
            kind = "filing_due"
        if kind is None:
            continue
        last = (kind, m.end())
        d = iso(m)
        # session 3152: a filing's deadline is no step of its own on a date another step already holds ("the filing
        # deadline is extended until ... November 2", the comments' deadline), nor a date a party asks for ("In the
        # Request, Texas LNG asks ... to February 10, 2032")
        if kind == "filing_due" and (any(x == d for _, x in seen) or re.search(r"\b(?:requested|requests that|asks|seeks|in the request|anticipates|expects|plans to)\b", whole, re.I)):
            continue
        if (kind, d) in seen:
            continue
        seen.add((kind, d))
        out.append((kind, d, _sentence_at(text, m.start(), m.end())))
    # the exemption or order "effective upon issuance": the date it was issued is its effective date
    if re.search(r"\beffective\s+upon\s+issuance\b", text, re.I):
        m = re.search(rf"\bissued\s+on\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)", text)
        if m:
            d = iso(DATE.search(m.group(1)))
            if ("effective", d) not in seen:
                seen.add(("effective", d))
                out.append(("effective", d, _sentence_at(text, m.start(), m.end())))
    # chain 910: a permit "immediately effective ... was issued on September 28, 2026"
    m = re.search(rf"\bimmediately\s+effective\b[^.]{{0,80}}\bissued\s+on\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)", text)
    if m:
        d = iso(DATE.search(m.group(1)))
        if ("effective", d) not in seen:
            seen.add(("effective", d))
            out.append(("effective", d, _sentence_at(text, m.start(), m.end())))
    for field, kind in (("effective_on", "effective"), ("comments_close_on", "comments_due")):
        d = (record or {}).get(field)
        if d and (kind, d) not in seen:
            seen.add((kind, d))
            out.append((kind, d, f"the Federal Register's record: {field} {d}"))
    return out


NEXT_ORDER = {k: i for i, k in enumerate(["comments_due", "intervention_due", "filing_due", "review_petition_due", "meeting",
                                          "review_due", "decision_due", "effective", "expires"])}


def next_step(steps, event_date):
    """The first step on or after the document's date: (words, date, evidence), or ("", "", "")."""
    ahead = sorted((d, NEXT_ORDER[k], k, e) for k, d, e in steps if d >= event_date)
    if not ahead:
        return "", "", ""
    d, _, k, e = ahead[0]
    return KIND_WORDS[k], d, e


SCALE = {"thousand": 1e3, "million": 1e6, "billion": 1e9}
FIGURE = re.compile(
    # session 3126: "$100 million," keeps its scale (the guard against a cut number stood after the scale as well)
    r"\$\s?(?P<usd>\d[\d,]*(?:\.\d+)?)(?:\s*(?P<scale>thousand|million|billion)\b|(?![\d,]))"
    r"|(?P<num>\d[\d,]*(?:\.\d+)?)[\s-]?(?P<unit>megawatts?|MW|gigawatts?|GW|kilowatts?|kW|MWh|megawatt-hours|kilovolts?|kV|"
    r"dekatherms/day|Dth/day|dekatherms per day|Dth/d|Bcf/d|billion cubic feet per day|MMcf/d|million cubic feet per day)\b", re.I)
UNIT_OF = {"megawatt": "MW", "mw": "MW", "gigawatt": "GW", "gw": "GW", "kilowatt": "kW", "kw": "kW", "mwh": "MWh",
           "megawatt-hours": "MWh", "kilovolt": "kV", "kv": "kV", "dekatherms per day": "Dth/d", "dth/d": "Dth/d",
           "dekatherms/day": "Dth/d", "dth/day": "Dth/d",   # chain 910: "536,903 dekatherms/day (Dth/day)"
           "bcf/d": "Bcf/d", "billion cubic feet per day": "Bcf/d", "mmcf/d": "MMcf/d", "million cubic feet per day": "MMcf/d"}


def lead_of(text, action_type):
    """The document's opening paragraph, where its own figure is stated: for a Register document the SUMMARY (else
    the paragraph after its heading), for a release its opening 700 characters."""
    t = text or ""
    if action_type == "press_release":
        return t[:700]
    m = re.search(r"SUMMARY:(.*?)(?:DATES:|ADDRESSES:|FOR FURTHER INFORMATION|SUPPLEMENTARY INFORMATION)", t, re.S)
    if m:
        # and the opening of its SUPPLEMENTARY INFORMATION, where a notice of intent says what is proposed
        s = re.search(r"SUPPLEMENTARY INFORMATION:(.{0,900})", t, re.S)
        return m.group(1) + ("\n" + re.sub(r"\[\[Page \d+\]\]", " ", s.group(1)) if s else "")
    # a notice without a summary (FERC's): the opening of the text after its docket heading, page marks taken out
    m = re.search(r"\[(?:Docket|Project)[^\]]*\]", t)
    body_ = t[m.end():] if m else t
    body_ = re.sub(r"\[\[Page \d+\]\]", " ", body_)
    # session 3142 (the fresh audit): a FERC notice describes its project in the paragraphs after its first, so 4,000
    # characters, not 1,800 ("one 120,000 Dth/d vaporization system" stood at 3,863)
    return body_[:4000]


def not_a_total(src, m):
    """Session 3154 (the third sample): a figure that is no single total of the action: a rate ("$20 per acre",
    "$1.99 per MMBtu") or one end of a range ("$446 to $1,090 million dollars")."""
    after = src[m.end():m.end() + 40]
    before = src[max(0, m.start() - 12):m.start()]
    return bool(re.match(r"\s*(?:per\b|/\s*[a-z])", after, re.I)
                # a range's second end carries a dollar sign or a scale ("to $1,090 million"); "$96 Million to 67
                # Early Career Scientists" is no range
                or re.match(r"\s*(?:to|-)\s*(?:\$\s?\d|[\d,.]+\s*(?:thousand|million|billion)\b)", after, re.I)
                or re.search(r"\$?\d[\d,.]*\s*(?:to|-)\s*$", before, re.I))


def figure(title, text, action_type):
    """(value, unit, evidence) of the action's own figure: the first figure with a unit in the title, else in the
    opening paragraph; (None, "", "") when neither states one."""
    for src in (title or "", lead_of(text, action_type)):
        src = re.sub(r"[ \t]*\n[ \t]*", " ", src)
        found = []
        for m in FIGURE.finditer(src):
            if m.group("usd"):
                v = float(m.group("usd").replace(",", "")) * SCALE.get((m.group("scale") or "").lower(), 1)
                unit = "USD"
            else:
                v = float(m.group("num").replace(",", ""))
                u = m.group("unit").lower()
                unit = UNIT_OF.get(u) or UNIT_OF.get(u.rstrip("s"))
            if v and not not_a_total(src, m):
                found.append((UNIT_RANK[unit], m.start(), v, unit, m))
        if found:
            # session 3142: a figure that follows the words of a stated total ("for a total installed capacity of
            # 2,980 kW") comes before the units listed ahead of it ("five 596-kilowatt units")
            totals = [t.end() for t in OWN_TOTAL.finditer(src)]
            after_total = [f for f in found if any(0 <= f[1] - e <= 80 for e in totals)]
            # a size (capacity, energy, flow) before a voltage, a voltage before a sum of money; then the first
            _, _, v, unit, m = min(after_total or found, key=lambda x: (x[0], x[1]))
            return (int(v) if v == int(v) else v), unit, _sentence_at(src, m.start(), m.end())
    # session 3126: where neither states one, a figure of the text's first 9,000 characters, only in a sentence that
    # states the action's own total ("for a total installed capacity of 2,980 kW", "Total planned funding is up to $100
    # million", "the ... project will receive up to $50 million"), never a figure of context
    body_ = re.sub(r"\s*\[\[Page \d+\]\]\s*", " ", (text or "")[:9000])
    body_ = re.sub(r"[ \t]*\n[ \t]*", " ", body_)
    for s in OWN_TOTAL.finditer(body_):
        sent = _sentence_at(body_, s.start(), s.end())
        hits = []
        for m in FIGURE.finditer(sent):
            if m.start() < sent.lower().find(s.group(0).lower()):
                continue   # the figure stands after the words that make it the action's own
            if m.group("usd"):
                v, unit = float(m.group("usd").replace(",", "")) * SCALE.get((m.group("scale") or "").lower(), 1), "USD"
            else:
                u = m.group("unit").lower()
                v, unit = float(m.group("num").replace(",", "")), UNIT_OF.get(u) or UNIT_OF.get(u.rstrip("s"))
            if v and not not_a_total(sent, m):
                hits.append((m.start(), v, unit))
        if hits:
            _, v, unit = hits[0]
            return (int(v) if v == int(v) else v), unit, sent
    return None, "", ""


OWN_TOTAL = re.compile(r"\btotal (?:installed |nameplate |generating |planned |authorized )?(?:capacity|funding)\b|\bproject will receive up to\b", re.I)


UNIT_RANK = {"MW": 0, "GW": 0, "kW": 0, "MWh": 0, "Dth/d": 0, "Bcf/d": 0, "MMcf/d": 0, "kV": 1, "USD": 2}


# chain 910: "OE Docket No. EA-243-E" and "ASLBP No. 27-998-01-SP-BD01" kept their labels
DOCKET_HEAD = re.compile(r"\b(?:(?:OE\s+)?Docket\s+(?:ID\s+)?Nos?\.|Project\s+Nos?\.|SATS\s+No\.|ASLBP\s+No\.|(?:OE\s+)?Docket\s+ID|"
                         r"(?:OE\s+)?Docket)\s*", re.I)


def docket_ids(docket):
    """The docket and project numbers of a docket field, one form each: "Docket Nos. 050-616 and 050-617" and
    "Docket Nos. 50-616 and 50-617" are both "50-616;50-617"."""
    out = []
    for part in (docket or "").split(";"):
        if re.match(r"\s*CEQ ID\b", part, re.I):
            continue   # chain 910: the identifier of an environmental review, not a docket
        part = DOCKET_HEAD.sub("", part.strip())
        for x in re.split(r"\s*(?:,|&|\band\b)\s*", part):
            x = x.strip().strip(".").upper()
            if not x or not re.search(r"\d", x):
                continue
            x = re.sub(r"^0+(\d{2,3}-\d)", r"\1", x)
            if re.fullmatch(r"\d{1,3}", x) and out and re.match(r"\d{2,3}-\d", out[-1]):
                x = out[-1].split("-")[0] + "-" + x   # chain 910: "50-445 and 446"
            if x not in out:
                out.append(x)
    return ";".join(out)


def derive(row, text="", record=None):
    """The fields of FIELD_COLS for one action. row: the connector's row (agency, action_type, title, status,
    docket, event_date, parties); text: the document's text ("" when none was read); record: the Register's record
    of it (its agencies, effective_on, comments_close_on) or None."""
    action_type, title, line = row.get("action_type", ""), row.get("title", ""), row.get("status", "")
    if action_type == "press_release":
        line = ""
    hay_text = text or row.get("abstract", "") or row.get("first_paragraph", "")
    steps = dates(hay_text, record)
    inst = instrument(action_type, title, line, hay_text)
    nxt = next_step(steps, row.get("event_date", "")[:10])
    v, unit, ev = figure(title, hay_text, action_type)
    src = ("record and text" if record and text else "text" if text else
           ("record and summary" if record else "summary") if (row.get("abstract") or row.get("first_paragraph")) else
           "record" if record else "title")
    return {"body": body(row.get("agency", ""), record, row.get("docket", ""), title, row.get("parties", "")),
            "instrument": inst,
            "action_status": status(inst, action_type, title, line, row.get("event_date", "")[:10], steps),
            "dates": "; ".join(f"{k}={d}" for k, d, _ in steps),
            "dates_evidence": " | ".join(e.replace("|", "/") for _, _, e in steps),
            "next_step": nxt[0], "next_step_date": nxt[1], "next_step_evidence": nxt[2],
            "figure_value": "" if v is None else str(v), "figure_unit": unit, "figure_evidence": ev,
            "docket_ids": docket_ids(row.get("docket", "")), "fields_from": src, "scope": scope(title)}


# Session 3129 (chain 169, the audit's class 9): documents the connector keeps that are no energy action, by a written
# list: an agency's personnel boards, a laboratory's security boundary, electronic reporting rules, a fellowship. They are
# marked, never dropped (whether to leave them out is the owner's ruling); the monitor shows the mark.
OUT_OF_SCOPE = [
    (re.compile(r"\bperformance review boards?\b|\bsenior executive service\b", re.I), "an agency's personnel board"),
    (re.compile(r"\b229 boundary\b", re.I), "a laboratory's security boundary"),
    (re.compile(r"\bcross-media electronic reporting\b", re.I), "electronic reporting rules"),
    (re.compile(r"\bfellowships?\b|\bscholarships?\b", re.I), "a fellowship or scholarship"),
    # session 3142 (the fresh audit, r28): an inventory of Native American remains held by an agency's office
    (re.compile(r"\bnotice of inventory completion\b|\bnative american graves\b|\bnagpra\b", re.I), "an inventory under the Native American Graves Protection and Repatriation Act"),
    # session 3154 (the third sample): a pesticide's tolerance; an official sworn in
    (re.compile(r"\brequirement for a tolerance\b|\bpesticide\b|\btolerances?\b.{0,40}\bexemption\b", re.I), "a pesticide's tolerance"),
    (re.compile(r"\bsworn in\b|\bswearing-in\b", re.I), "an official sworn in"),
]


def scope(title):
    """"" for an energy action, else "out of scope: <why>" by OUT_OF_SCOPE."""
    for pat, why in OUT_OF_SCOPE:
        if pat.search(title or ""):
            return f"out of scope: {why}"
    return ""
