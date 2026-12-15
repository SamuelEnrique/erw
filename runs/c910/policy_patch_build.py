r"""Chain 910 (session 23002): build the proposed mend of warehouse/policy/fields.py as a file OUTSIDE the repository,
so that a real `diff -u` can be printed and the module's own test run against it. warehouse/policy/fields.py is read
and never written. Usage: policy_patch_build.py <directory outside the repository>
Writes <dir>/warehouse/policy/fields.py (the mended copy). Each replacement must match the file exactly once."""
import os
import sys

SRC = os.path.join("warehouse", "policy", "fields.py")
out_dir = os.path.abspath(sys.argv[1])
assert not out_dir.startswith(os.path.abspath(".") + os.sep), "the copy is written outside the repository"

EDITS = [
    # 1. the figure: "536,903 dekatherms/day (Dth/day)"
    (r'''r"dekatherms per day|Dth/d|Bcf/d|billion cubic feet per day|MMcf/d|million cubic feet per day)\b", re.I)''',
     r'''r"dekatherms/day|Dth/day|dekatherms per day|Dth/d|Bcf/d|billion cubic feet per day|MMcf/d|million cubic feet per day)\b", re.I)'''),
    (r'''           "megawatt-hours": "MWh", "kilovolt": "kV", "kv": "kV", "dekatherms per day": "Dth/d", "dth/d": "Dth/d",''',
     r'''           "megawatt-hours": "MWh", "kilovolt": "kV", "kv": "kV", "dekatherms per day": "Dth/d", "dth/d": "Dth/d",
           "dekatherms/day": "Dth/d", "dth/day": "Dth/d",   # chain 910: "536,903 dekatherms/day (Dth/day)"'''),
    # 2. the instrument
    (r'''    ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:to|will) (?:brief|discuss|hold|host)\b")),''',
     r'''    ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}(?:to|will) (?:brief|discuss|hold|host)\b")),
    # chain 910: "NRC Schedules Public Outreach to Discuss ..." (four words stand before "to discuss")
    ("meeting", re.compile(r"^(?:media advisory: )?(?:[a-z.&']+ ){1,3}schedules\b.{0,60}\b(?:meetings?|outreach|open house|hearings?|webinars?|workshops?)\b")),'''),
    (r'''(?:extends|renews|grants\b|issues\b''', r'''(?:extends|renews|grants\b|licenses\b|authorizes\b|issues\b'''),
    (r'''|;\s*order\b(?! imposing procedures)")),''',
     r'''|;\s*order\b(?! imposing procedures)")),
    # chain 910: "Issuance of Multiple Exemptions", "...; Exemptions" with "Notice; issuance.", and a construction permit
    # issued ("...; Construction Permit and Record of Decision", "Notice; issuance.") are orders too
    ("order", re.compile(r"\bissuance of (?:multiple )?exemptions\b|;\s*exemptions\s*;\s*notice; issuance\b"
                         r"|\bconstruction permit(?: and record of decision)?\s*;\s*notice; issuance\b")),'''),
    (r'''\binterrogatories\b|\bprocedural schedule\b")),''',
     r'''\binterrogatories\b|\bprocedural schedule\b"
                          # chain 910: a certifying agency's deadline and a licensee's failure to file are notices
                          r"|\breasonable period of time\b|\bfailure to file\b")),'''),
    (r'''("meeting", re.compile(r"\bscoping sessions?\b|''', r'''("meeting", re.compile(r"\bscoping (?:comment )?sessions?\b|\bsite review\b|'''),
    (r'''\brequest (?:under|for)\b|''', r'''\brequest (?:under|for)\b(?! comments?\b)|'''),
    # 3. the status
    (r'''    if re.search(r"\bproposed termination\b", hay):
        return "proposed"''',
     r'''    # chain 910: a meeting or session called off is withdrawn; a termination the Commission has opened for comment
    # ("Notice of Termination of License ... by Implied Surrender and Soliciting Comments") is still proposed
    if re.search(r"\bcancell?ation\b|\bcancell?ed\b", hay):
        return "withdrawn"
    if re.search(r"\bproposed termination\b|\btermination of license\b.*\bsoliciting\b", hay):
        return "proposed"'''),
    # 4. the dates
    (r'''|notice of availability of the (?:final )?eis[\s:-]*$", re.I)),''',
     r'''|notice of availability of the (?:final )?eis[\s:-]*$"
                              # chain 910: a schedule's line "Issuance of Notice of Availability of the draft supplemental EIS"
                              r"|issuance of (?:the )?notice of availability (?:of|for) the (?:draft |final )?(?:supplemental )?eis[\s:-]*$", re.I)),
    # chain 910: "Commission staff plans to issue an EA by December 15, 2026" (not the date a revised schedule replaces:
    # "a Notice of Intent that informed the public that Commission staff plans to issue an ... (EA) by")
    ("review_due", re.compile(r"^(?!.*\binformed the public\b).*\bissue an? (?:ea|eis|environmental assessment)\b[^.]{0,40}\bby\s*$", re.I)),
    # chain 910: a schedule's "Issuance of Final Order--June 17, 2027", "Issuance of the License Order--October 21, 2027"
    ("decision_due", re.compile(r"issuance of (?:the )?(?:final|license) order[\s:-]*$", re.I)),'''),
    (r'''    for field, kind in (("effective_on", "effective"), ("comments_close_on", "comments_due")):''',
     r'''    # chain 910: a permit "immediately effective ... was issued on September 28, 2026"
    m = re.search(rf"\bimmediately\s+effective\b[^.]{{0,80}}\bissued\s+on\s+((?:{MONTHS})\s+\d{{1,2}},\s+20\d\d)", text)
    if m:
        d = iso(DATE.search(m.group(1)))
        if ("effective", d) not in seen:
            seen.add(("effective", d))
            out.append(("effective", d, _sentence_at(text, m.start(), m.end())))
    for field, kind in (("effective_on", "effective"), ("comments_close_on", "comments_due")):'''),
    # 5. the docket ids
    (r'''DOCKET_HEAD = re.compile(r"\b(?:Docket\s+(?:ID\s+)?Nos?\.|Project\s+Nos?\.|SATS\s+No\.|Docket\s+ID|Docket)\s*", re.I)''',
     r'''# chain 910: "OE Docket No. EA-243-E" and "ASLBP No. 27-998-01-SP-BD01" kept their labels
DOCKET_HEAD = re.compile(r"\b(?:(?:OE\s+)?Docket\s+(?:ID\s+)?Nos?\.|Project\s+Nos?\.|SATS\s+No\.|ASLBP\s+No\.|(?:OE\s+)?Docket\s+ID|"
                         r"(?:OE\s+)?Docket)\s*", re.I)'''),
    (r'''    for part in (docket or "").split(";"):
        part = DOCKET_HEAD.sub("", part.strip())''',
     r'''    for part in (docket or "").split(";"):
        if re.match(r"\s*CEQ ID\b", part, re.I):
            continue   # chain 910: the identifier of an environmental review, not a docket
        part = DOCKET_HEAD.sub("", part.strip())'''),
    (r'''            x = re.sub(r"^0+(\d{2,3}-\d)", r"\1", x)
            if x not in out:''',
     r'''            x = re.sub(r"^0+(\d{2,3}-\d)", r"\1", x)
            if re.fullmatch(r"\d{1,3}", x) and out and re.match(r"\d{2,3}-\d", out[-1]):
                x = out[-1].split("-")[0] + "-" + x   # chain 910: "50-445 and 446"
            if x not in out:'''),
    # 6. an evidence span does not end in a footnote's rule line
    (r'''    return re.sub(r"\s+", " ", text[a:b]).strip()''',
     r'''    # chain 910: a footnote's rule line, and the marks before it, are no part of the sentence
    return re.sub(r"(?:\s*\\\d+\\)*\s*-{5,}\s*$", "", re.sub(r"\s+", " ", text[a:b]).strip()).strip()'''),
]

with open(SRC, encoding="utf-8", newline="") as f:
    src = f.read()
crlf = "\r\n" in src
text = src.replace("\r\n", "\n")
for old, new in EDITS:
    assert text.count(old) == 1, (text.count(old), old[:80])
    text = text.replace(old, new)
assert chr(0x2014) not in text
dst = os.path.join(out_dir, "warehouse", "policy", "fields.py")
os.makedirs(os.path.dirname(dst), exist_ok=True)
with open(dst, "w", encoding="utf-8", newline="") as f:
    f.write(text.replace("\n", "\r\n") if crlf else text)
print(f"{len(EDITS)} replacements; wrote {dst} ({len(text)} characters; the source has {len(src)}; CRLF {crlf})")
