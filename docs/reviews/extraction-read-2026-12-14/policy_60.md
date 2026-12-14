# policy_actions: 60 rows read by hand, 14 December 2026 (chain 910, session 23002)

Table read: `warehouse/output/policy_actions.csv`, 2,230 rows, run 20261213T153646Z, restored today. Nothing under `warehouse/` was written, no request was made, no model was called. Grades: `policy_60.csv`; counts: `policy_60_tally.txt` (printed by `runs/c910/policy_tally.py` from the CSV alone).

**Who fills what (read from the code, and not what the task assumed).** A model fills three columns only: `significance`, `sector`, `why` (`warehouse/policy/score.py`; `model_id` claude-sonnet-5-5 on 1,144 rows, claude-sonnet-5 on 854, empty on 232). `body`, `instrument`, `action_status`, `dates`, `dates_evidence`, `next_step`, `next_step_date`, `next_step_evidence`, `figure_value`, `figure_unit`, `figure_evidence`, `docket_ids` and `scope` are written rules, no model (`warehouse/policy/fields.py`, `derive`). `sector_tags`, `states` and `place_words` are the connector's rules (`warehouse/connectors/policy_sources.py`). So most faults below are a rule's, and a code mend can remove them.

**What a row holds of its own text.** The table has no column of body text (`body` is the issuing body). A Register row keeps its title, its abstract or first paragraph (1,500 characters at most) and its evidence spans; a release keeps its title only (0 of 306 releases hold an abstract or first paragraph). For 17 of the 60 this machine holds the printed text (`warehouse/raw/policy_sources/fr_text`, documents to 8 October 2026), and it was read too. A date or figure past the first paragraph can be judged missed only on those 17.

## The sampling rule

1. Rows sorted by `event_date` descending, then `event_id`; the 240 rows of the three earlier audits' samples left out, so no row read here was used to write a rule.
2. 60 in proportion to each `source`, two at least: federalregister:api 49, nrc:news 5, doe:news 2, cpuc:news 2, puct:news 2. A source gives at most quota // 5 rows with `significance`, `sector` and `why` all empty (10 of the 60).
3. Inside a source, every fifth scored row from the newest, and every fifth unscored row from the newest (`runs/c910/policy_draw.py`, its docstring is the exact rule). The 60 run from 29 June to 14 December 2026: FERC 31, NRC 17, DOE 5, EPA 2, CPUC 2, PUCT 2, BLM 1; 50 scored, 10 unscored.

## The fault table

A row counts once a class. Classes 1 to 10 are those of `docs/reviews/policy-audit-2026-11-06.md`; the earlier rates are that audit's first count (before any rule, 80 rows), the fresh sample's (`-fresh.md`, 80 rows) and the third sample's (`-third.md`, 80 rows), each before its own fixes.

| # | Class | This reading | First audit | Fresh sample | Third sample |
|---|---|---|---|---|---|
| 1 | A stated date wrong or not held | 8 of 60; 8 of the 39 rows that state or hold a step (5 of 16 where the printed text was read, 3 of 23 elsewhere) | 61 of 80 | 13 of 60 rows that state a step | 9 of 52 |
| 2 | The status | 12 of 60 (9 follow a wrong instrument, 3 of their own) | 80 of 80 (no status field then) | 0 of their own (9 followed the instrument) | 2 of 80 |
| 3 | A stated figure not held | 4 of 60; 4 of the 18 rows that state or hold an own figure (4 of 8 where the printed text was read) | 17 of 80 | 2 of 12 | 2 of 15, and 2 taken wrongly |
| 4 | The sector "policy" where the text names one (a model's) | 4 of the 50 scored rows | 16 of 80 | not counted | not counted |
| 5 | The instrument | 13 of 60 (12 wrong, 1 never derived; 2 of the 12 are loans read as announcements, a judgment) | 14 of 80 | 9 of 80 | 6 of 80 |
| 6 | The place (`states`) | 6 of 60 (4 missed, 1 too wide, 1 that stands nowhere in the row) | 6 of 80 | 0 of 80 | 0 of 80 |
| 7 | One action on several rows | not graded from single rows (P034 is "the third of four consecutive weekly notifications"; `records.py` groups them) | 3 of 80 | not counted | not counted |
| 8 | The body | 1 of 60 (the row never derived) | 3 of 80 | 0 of 80 | 0 of 80 |
| 9 | Out of scope, not marked | 2 of 60 | 4 of 80 | 1 of 80 | 2 of 80 |
| 10 | Significance above its band (a model's) | 2 of the 50 scored rows; none below | 2 of 80, 1 borderline | not counted | not counted |
| 11 | New: a docket id's form (a label kept, a bare fragment) | 4 of the 47 rows with a docket id | | | |
| 12 | New: an evidence span's form (cut in mid-sentence 5, two sentences or the title run together 3, a footnote's rule line kept 2) | 10 of the 44 rows with a span | | | |
| 13 | New: a word the row's text does not hold (`why` 2, `sector_tags` 2) | 3 of 60 | | | |
| 14 | New: a row never derived (no body, instrument, status, docket ids, `fields_from`, `retrieved_at`) | 1 of 60; 24 of the table's 2,230, all BLM (23) or Interior (1), none scored | | | |

Clean on every field: 25 of 60 (20 when the spans' form counts too). Clean on the rule fields 31 of 60; on the model's three fields 42 of the 50 scored; on the connector's three 52 of 60.

Evidence spans (`runs/c910/policy_spans.py`): of 100 spans, 53 could be checked and all 53 stand word for word in the row's text (17) or the printed text held (36); 3 are the Register's record field; 44 could not be checked because the row keeps no text that could hold them. No span was found that the text does not hold. A span is graded as a span; whether its date is the action's step is graded on `dates` (P001, P021).

## The ten rows with the most faulted fields

- P004 `federalregister:2026-25260` (BLM): never derived; body, instrument, status and place empty though "Public Land Order." and "Fort Huachuca, Arizona" stand in the row.
- P045 `federalregister:2026-19907` (FERC): "536,903 dekatherms/day (Dth/day)" not held; "Issuance of Final Order--June 17, 2027" not held; scored 6 for a notice of schedule.
- P048 `federalregister:2026-19582` (FERC): no state for "Saratoga, Rensselaer, and Washington counties, New York"; "a combined capacity of 3.5 megawatts" not held.
- P049 `federalregister:2026-19446` (FERC): "Notice of Scoping Comment Sessions and Environmental Site Review" held as notice, issued; the site review of "October 14, 2026" and the comment deadline not held, so the next step is a day late.
- P013 `doe:3071d3c77ffb` (DOE): "Closes $480 Million Loan" held as announcement; "oil and gas" in the why and the tags, not in the title.
- P017 `federalregister:2026-22723` (FERC): "will convene a technical conference ... February 9, and Wednesday, February 10, 2027": no date, no next step.
- P028 `doe:24e5dd11b236` (DOE): "Authorizes Strategic Petroleum Reserve Exchange" held as announcement, announced; `states` LA stands nowhere in the row.
- P029 `federalregister:2026-21587` (NRC): "Issuance of Multiple Exemptions" held as notice; docket id "446" from "50-445 and 446"; sector policy.
- P037 `federalregister:2026-20577` (FERC): a licensee's "Failure To File" held as application, filed; a span ends in a rule line.
- P042 `federalregister:2026-20345` (NRC): a construction permit issued held as notice; "immediately effective", "issued on September 28, 2026" gives no effective date.

P055 and P057 also carry three each ("plans to issue an EA by December 15, 2026" not held; "NRC Proposes Rule" held as announcement with sector policy).

## By publisher

- **federalregister:api (49 rows, 23 clean).** FERC (31, 17 clean): dates 5, figures 4, places 3, span form 9, instrument 3, status 4, both significance faults. The date and figure misses are FERC wordings the rules do not read (a schedule's final order line, "plans to issue an EA by", "dekatherms/day", a capacity under "Summary of the Proposed Project"). NRC (12 Register rows): instrument 3, docket id form 3, dates 2, status 1, sector 1. DOE (3): a past comment date, a cancelled meeting held as scheduled, a docket id. EPA (2): Indiana added to a Kentucky plan; a "nuclear" tag with no word for it. BLM (1): never derived.
- **nrc:news (5 rows, 1 clean).** Instrument 3 and status 3 (a licence, a proposed rule and a scheduled outreach held as announcements), sector policy 2, scope 1 (medical regulations).
- **doe:news (2 rows, 0 clean).** Instrument 2 (a loan, an authorization), status 1, a place and a why that the title does not hold.
- **cpuc:news (2 rows, 1 clean).** One status (a staff proposal held as announced).
- **puct:news (2 rows, 0 clean).** A loan held as announcement, sector policy for "Electric Reliability", "in ERCOT" in a why.
- The model's own faults (8 of 50 scored rows: sector 4, significance 2, why 2) sit on releases and NRC rows for the sector, and on FERC notices of schedule for significance.

## What a code mend could remove

The patch at the end of this file is for `warehouse/policy/fields.py` only (`_sentence_at`, `INSTRUMENT_RULES`, `status`, `CLAUSE_RULES`, `dates`, `FIGURE`, `UNIT_OF`, `DOCKET_HEAD`, `docket_ids`). It is not applied. Tried in memory on all 2,230 rows, from the stored printed text where held (1,618 documents) and the row's own text elsewhere, without the Register's record (`runs/c910/policy_trial.py`; the same file built outside the repository gives the same digest of changed values, `runs/c910/policy_trial_file.py`; the file as it stands gives the table's own instrument on 2,198 of the 2,230 rows, so the trial reads as the connector does):

| Field | Rows that change | What changes |
|---|---|---|
| `instrument` | 93 | application to notice 65 (44 "Reasonable Period of Time" notices, the "request for comment" notices, 2 "Failure To File"); announcement to meeting 11; notice to order 9; announcement to order 5; notice to meeting 3 |
| `action_status` | 87 | filed to issued 63; announced to scheduled 11; announced to issued 5; issued to scheduled 3; scheduled to withdrawn 2; filed to effective 2; withdrawn to proposed 1 |
| `dates` | 35 gain a date, none loses one | a review date on 27 rows, a decision date on 7, an effective date on 2 |
| `next_step_date` | 29 | each a row that had none |
| `figure_value` | 1 | 536,903 Dth/d (P045) |
| `docket_ids` | 39 | labels taken off, one fragment completed |
| evidence spans | 92 | a rule line taken off, or a date added |

Every changed row was read in the trial's output. Two first wordings were narrowed after that reading: the plural "exemptions" moved an environmental assessment to order; "notice of availability of the draft EIS on" took the past publication of two NRC drafts, and "issue an EA by" took the date a revised schedule replaces. Of this sample's faults the patch removes: instrument 9 of 13, status 9 of 12, dates 4 of 8, figure 1 of 4, docket ids 4 of 4, span form 2 of 10. `tests/test_policy_fields.py`, run in a copy outside the repository, gives 19 passed and 3 failed with the patch and the same without it (the 3 import the connector, which the copy does not hold). `tests/test_policy_records.py`, `tests/test_session7002_policy.py`, `tests/test_audit_policy_4.py` and `scripts/check_policy.py` were not run; the docket id hunk changes ids that `records.py` reads, so they must be.

Not in the patch, with their counts in the table (`runs/c910/policy_counts.py`; a count of rows that match a wording, not of faults):

- **Dates.** A past date taken as a step (P001, P021): 57 rows hold a comment, meeting, intervention or filing date of an earlier calendar year than the document. A technical conference "will convene" (P017): 8 of the 10 titles with "technical conference" hold no date; the first day stands without its year, so a rule would take the second day. A site review's date and a deadline "set" by an earlier notice (P049).
- **Figures.** `figure` reads the title, 4,000 characters of lead, and after that only the words of a stated total. P041 and P047 state the project's flow under "Summary of the Proposed Project" past the lead; P048 says "combined capacity", which `OWN_TOTAL` does not hold.
- **Places** (`policy_sources.py`: `IN_A_COUNTY`, `county_sentence`, `states`). Lower-case "counties" (P048); "County in the city of Thompson Falls, Montana" (P050); "Hawai'i" (P022); a sentence cut at "St." (P011; 14 `place_words` begin in mid-sentence). 3 of 89 FERC hydro notices with the one-line opening hold no state. Not tried.
- **Span form** (`_sentence_at`, `figure`). A span starts 400 characters back when no sentence end is nearer (37 `figure_evidence` begin in mid-sentence); `figure` folds the blank line after the title, so the title runs into the first sentence (P025, P026); a footnote mark after a full stop hides the sentence end (P053). 71 rows hold a rule line in a span; the patch takes those off.
- **A release's instrument.** 46 of the 174 releases held as announcement have a title that says licenses, authorizes, proposes, schedules, approves, issues, orders or loan. The patch reads "licenses", "authorizes" and "schedules ... outreach"; "NRC Proposes Rule" needs `status` to give proposed for a release.
- **The row never derived.** `fill_bare` (session 7006) is written to fill such rows and has not filled these 24; the cause was not found here. First check: whether the daily run's own file holds them the same way, or the restore from the archive does.

For Samuel's ruling: whether a loan closed or announced is an award (P013, P040; at least four more DOE loan releases stand as announcements); whether a PCAST meeting and the NRC's medical rules are out of scope (P014, P058); the sector and significance faults, which change only with a rescoring (113 of the 504 scored NRC rows carry the sector policy beside the tag nuclear; 232 rows are unscored and the newest `scored_at` is 2026-11-12).

## What could not be done

- 43 of the 60 rows have no printed text on this machine: a date or a figure past the first paragraph could not be judged missed there (P022 names scoping sessions in its title and holds no meeting date; P025 and P026 are the notice type that P055 shows stating an EA date).
- Class 7 needs the table, not a row. The place mends were not tried. The cause of the 24 rows never derived was not found.

## The patch (not applied)

Built by `runs/c910/policy_patch_build.py` into a directory outside the repository and printed with `diff -u`.

```diff
--- a/warehouse/policy/fields.py
+++ b/warehouse/policy/fields.py
@@ -97,7 +97,8 @@
             continue
         break
     b = j + m.end() if m else min(len(text), j + 400)
-    return re.sub(r"\s+", " ", text[a:b]).strip()
+    # chain 910: a footnote's rule line, and the marks before it, are no part of the sentence
+    return re.sub(r"(?:\s*\\\d+\\)*\s*-{5,}\s*$", "", re.sub(r"\s+", " ", text[a:b]).strip()).strip()
 
 
 def iso(m):
@@ -131,24 +132,32 @@
     # a release that it extends, renews, grants or issues a licence is an order's, that it approves or expands an
     # authority an approval's (the release title is read; `^` is the title's start)
     ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:to|will) (?:brief|discuss|hold|host)\b")),
-    ("order", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:extends|renews|grants\b|issues\b.{0,50}\b(?:licen[cs]es?|permits?|approvals?|orders?|authorizations?))")),
+    # chain 910: "NRC Schedules Public Outreach to Discuss ..." (four words stand before "to discuss")
+    ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}schedules\b.{0,60}\b(?:meetings?|outreach|open house|hearings?|webinars?|workshops?)\b")),
+    ("order", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:extends|renews|grants\b|licenses\b|authorizes\b|issues\b.{0,50}\b(?:licen[cs]es?|permits?|approvals?|orders?|authorizations?))")),
     ("approval", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:approves|expands)\b")),
     ("lease_sale", re.compile(r"\blease sale\b|\bnotice of sale\b")),
     ("guidance", re.compile(r"\bpolicy statement\b|\bguidance\b|\bregulatory guide\b|\bdraft guide\b|\btrial guide\b|\bstaff guidance\b")),
     # session 3140 (the fresh audit): an agency's order on a petition is an order, not the petition
     ("order", re.compile(r"\bemergency orders?\b|\bauthorization for continued project operation\b|;\s*exemption\s*$|\bexemption\b.*\bissuance\b|\border no\.|\border on petition\b|;\s*order\b(?! imposing procedures)")),
+    # chain 910: "Issuance of Multiple Exemptions", "...; Exemptions" with "Notice; issuance.", and a construction permit
+    # issued ("...; Construction Permit and Record of Decision", "Notice; issuance.") are orders too
+    ("order", re.compile(r"\bissuance of (?:multiple )?exemptions\b|;\s*exemptions\s*;\s*notice; issuance\b"
+                         r"|\bconstruction permit(?: and record of decision)?\s*;\s*notice; issuance\b")),
     # an application the Commission has accepted or that was tendered is an application, whatever else its title says
     ("application", re.compile(r"\bapplication (?:accepted|tendered)\b|\bnotice of (?:intent to file )?(?:license )?application\b")),
     # session 3153: after an accepted or tendered application, which a procedural schedule may accompany
-    ("notice", re.compile(r"\bform \d+\b|\binformation collection\b|\binterrogatories\b|\bprocedural schedule\b")),
+    ("notice", re.compile(r"\bform \d+\b|\binformation collection\b|\binterrogatories\b|\bprocedural schedule\b"
+                          # chain 910: a certifying agency's deadline and a licensee's failure to file are notices
+                          r"|\breasonable period of time\b|\bfailure to file\b")),
     # session 3140: a scoping period is a review step even where its notice also names its sessions
     ("environmental_review", re.compile(r"\bscoping period\b")),
     # session 3140: a hearing's notice, a technical conference, an open house and meetings (plural) are meetings
-    ("meeting", re.compile(r"\bscoping sessions?\b|\bpublic (?:meeting|forum|hearing)s?\b|\bmeetings?\b|\bto hold\b.*\bhearing\b|\bnotice of hearing\b|\bconference\b|\bopen house\b")),
+    ("meeting", re.compile(r"\bscoping (?:comment )?sessions?\b|\bsite review\b|\bpublic (?:meeting|forum|hearing)s?\b|\bmeetings?\b|\bto hold\b.*\bhearing\b|\bnotice of hearing\b|\bconference\b|\bopen house\b")),
     ("environmental_review", re.compile(r"\benvironmental (?:assessment|impact statement|review)\b|\bscoping period\b|\bfinding of no significant impact\b|\benvironmental issues\b")),
     # session 3140: an agency proposing or issuing a general permit (EPA's NPDES permits) grants an approval
     ("approval", re.compile(r"\bgeneral permit\b|\bpermit (?:issuance|reissuance)\b|\breissuance of\b[^;]{0,60}\bpermit\b")),
-    ("application", re.compile(r"\bapplications?\b|\brequest (?:under|for)\b|\bnotice of request\b|\bnotice; receipt\b|\bamendment request\b|\bpetition for\b")),
+    ("application", re.compile(r"\bapplications?\b|\brequest (?:under|for)\b(?! comments?\b)|\bnotice of request\b|\bnotice; receipt\b|\bamendment request\b|\bpetition for\b")),
     ("approval", re.compile(r"\bapproval\b|\bapproving\b|\bapproves?\b|\bclean data determination\b")),
     ("decision", re.compile(r"\bdecisions? on\b")),
     ("award", re.compile(r"\bfunding\b|\bgrants?\b|\bawards?\b|\bselects?\b|\bselected\b|\binvestments?\b")),
@@ -187,7 +196,11 @@
     # session 3060, on the whole table: a reinstatement of a terminated lease, a land order's "withdrawal" of land from
     # entry, a meeting on a termination plan and a request ("motion to vacate", "partial vacatur" asked for) are not
     # an action withdrawn or vacated; a termination still proposed is proposed
-    if re.search(r"\bproposed termination\b", hay):
+    # chain 910: a meeting or session called off is withdrawn; a termination the Commission has opened for comment
+    # ("Notice of Termination of License ... by Implied Surrender and Soliciting Comments") is still proposed
+    if re.search(r"\bcancell?ation\b|\bcancell?ed\b", hay):
+        return "withdrawn"
+    if re.search(r"\bproposed termination\b|\btermination of license\b.*\bsoliciting\b", hay):
         return "proposed"
     if inst != "meeting" and not re.search(r"\breinstatement\b|\bpublic land order\b|\barea withdrawal\b", hay) and re.search(
             r"\bwithdraw(?:al|n|s)?\b|\bterminat(?:ion|ed|es|e)\b", hay):
@@ -231,7 +244,14 @@
 # start (or the date before it in the same sentence) and the date.
 CLAUSE_RULES = [
     # session 3141: a schedule may write its dates after two hyphens ("Issuance of EA--August 21, 2026")
-    ("review_due", re.compile(r"issuance of (?:the )?(?:ea|eis|final eis|environmental assessment)[\s:-]*$|notice of availability of the (?:final )?eis[\s:-]*$", re.I)),
+    ("review_due", re.compile(r"issuance of (?:the )?(?:ea|eis|final eis|environmental assessment)[\s:-]*$|notice of availability of the (?:final )?eis[\s:-]*$"
+                              # chain 910: a schedule's line "Issuance of Notice of Availability of the draft supplemental EIS"
+                              r"|issuance of (?:the )?notice of availability (?:of|for) the (?:draft |final )?(?:supplemental )?eis[\s:-]*$", re.I)),
+    # chain 910: "Commission staff plans to issue an EA by December 15, 2026" (not the date a revised schedule replaces:
+    # "a Notice of Intent that informed the public that Commission staff plans to issue an ... (EA) by")
+    ("review_due", re.compile(r"^(?!.*\binformed the public\b).*\bissue an? (?:ea|eis|environmental assessment)\b[^.]{0,40}\bby\s*$", re.I)),
+    # chain 910: a schedule's "Issuance of Final Order--June 17, 2027", "Issuance of the License Order--October 21, 2027"
+    ("decision_due", re.compile(r"issuance of (?:the )?(?:final|license) order[\s:-]*$", re.I)),
     ("decision_due", re.compile(r"decision deadline\W*(?:\\\d+\\)?[\s:-]*$", re.I)),
     # session 3141: a court petition's deadline ("A petition for review ... shall be filed ... no later than")
     ("review_petition_due", re.compile(r"\bpetitions? for (?:judicial )?review\b.{0,200}(?:no later than|by|before)\s*$", re.I)),
@@ -347,6 +367,13 @@
             if ("effective", d) not in seen:
                 seen.add(("effective", d))
                 out.append(("effective", d, _sentence_at(text, m.start(), m.end())))
+    # chain 910: a permit "immediately effective ... was issued on September 28, 2026"
+    m = re.search(rf"\bimmediately\s+effective\b[^.]{{0,80}}\bissued\s+on\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)", text)
+    if m:
+        d = iso(DATE.search(m.group(1)))
+        if ("effective", d) not in seen:
+            seen.add(("effective", d))
+            out.append(("effective", d, _sentence_at(text, m.start(), m.end())))
     for field, kind in (("effective_on", "effective"), ("comments_close_on", "comments_due")):
         d = (record or {}).get(field)
         if d and (kind, d) not in seen:
@@ -373,9 +400,10 @@
     # session 3126: "$100 million," keeps its scale (the guard against a cut number stood after the scale as well)
     r"\$\s?(?P<usd>\d[\d,]*(?:\.\d+)?)(?:\s*(?P<scale>thousand|million|billion)\b|(?![\d,]))"
     r"|(?P<num>\d[\d,]*(?:\.\d+)?)[\s-]?(?P<unit>megawatts?|MW|gigawatts?|GW|kilowatts?|kW|MWh|megawatt-hours|kilovolts?|kV|"
-    r"dekatherms per day|Dth/d|Bcf/d|billion cubic feet per day|MMcf/d|million cubic feet per day)\b", re.I)
+    r"dekatherms/day|Dth/day|dekatherms per day|Dth/d|Bcf/d|billion cubic feet per day|MMcf/d|million cubic feet per day)\b", re.I)
 UNIT_OF = {"megawatt": "MW", "mw": "MW", "gigawatt": "GW", "gw": "GW", "kilowatt": "kW", "kw": "kW", "mwh": "MWh",
            "megawatt-hours": "MWh", "kilovolt": "kV", "kv": "kV", "dekatherms per day": "Dth/d", "dth/d": "Dth/d",
+           "dekatherms/day": "Dth/d", "dth/day": "Dth/d",   # chain 910: "536,903 dekatherms/day (Dth/day)"
            "bcf/d": "Bcf/d", "billion cubic feet per day": "Bcf/d", "mmcf/d": "MMcf/d", "million cubic feet per day": "MMcf/d"}
 
 
@@ -465,7 +493,9 @@
 UNIT_RANK = {"MW": 0, "GW": 0, "kW": 0, "MWh": 0, "Dth/d": 0, "Bcf/d": 0, "MMcf/d": 0, "kV": 1, "USD": 2}
 
 
-DOCKET_HEAD = re.compile(r"\b(?:Docket\s+(?:ID\s+)?Nos?\.|Project\s+Nos?\.|SATS\s+No\.|Docket\s+ID|Docket)\s*", re.I)
+# chain 910: "OE Docket No. EA-243-E" and "ASLBP No. 27-998-01-SP-BD01" kept their labels
+DOCKET_HEAD = re.compile(r"\b(?:(?:OE\s+)?Docket\s+(?:ID\s+)?Nos?\.|Project\s+Nos?\.|SATS\s+No\.|ASLBP\s+No\.|(?:OE\s+)?Docket\s+ID|"
+                         r"(?:OE\s+)?Docket)\s*", re.I)
 
 
 def docket_ids(docket):
@@ -473,12 +503,16 @@
     "Docket Nos. 50-616 and 50-617" are both "50-616;50-617"."""
     out = []
     for part in (docket or "").split(";"):
+        if re.match(r"\s*CEQ ID\b", part, re.I):
+            continue   # chain 910: the identifier of an environmental review, not a docket
         part = DOCKET_HEAD.sub("", part.strip())
         for x in re.split(r"\s*(?:,|&|\band\b)\s*", part):
             x = x.strip().strip(".").upper()
             if not x or not re.search(r"\d", x):
                 continue
             x = re.sub(r"^0+(\d{2,3}-\d)", r"\1", x)
+            if re.fullmatch(r"\d{1,3}", x) and out and re.match(r"\d{2,3}-\d", out[-1]):
+                x = out[-1].split("-")[0] + "-" + x   # chain 910: "50-445 and 446"
             if x not in out:
                 out.append(x)
     return ";".join(out)
```
