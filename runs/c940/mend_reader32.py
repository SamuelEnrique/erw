"""Chain 940 (session 26023): mend 32 of runs/c925/large_load_rows.py, from reading the "asked" pipeline rows (135 of
table31, runs/c940/stage_read_asked_pipeline.out; 122 right). Two narrow rules:
- "Corning Inc. ~450 MW a Online" (CMS's slides of 30 October 2025, S18): "Online" after a figure and a footnote
  letter set apart is in service, as mend 26 made "450 MW Onlineb" (the figure's own words begin after "MW");
- "Google 1.0 GW (upside to plan) Additional Pipeline ~5 GW" (DTE's slides, five decks of 2026, S32 to S40): a figure
  followed by "(upside to plan)" does not take the next label's "Pipeline", unless it is the pipeline's own figure
  ("Additional Pipeline 5-6 GW (upside to plan)"); it has no stage of its own words (the same
  slides keep Google's 1 GW under agreement from "executed 1 GW agreement with Google").
- mend 31's "submitted ... contracts" rule also reads the words after the figure: "Executed agreement with Google to
  serve 1 GW data center ...; contracts submitted to MPSC for approval" (DTE, four decks of 2026) is under agreement.
  Those rows were hidden by the build's merge of a document's rows of the same MW and stage until the label rule
  above freed the "asked" key.
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader32.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('r"(?:^\\s*|(?<=MW ))online[a-d]?\\b"),',
     'r"(?:^\\s*|(?<=MW ))(?:[a-d]\\s+)?online[a-d]?\\b"),'),
    ('        if stage_words.lower() == "submitted" and sc:\n',
     '        if re.match(r"\\s*\\(upside to plan\\)", after, re.I) and not re.search(r"pipeline\\s*~?\\s*(?:\\d+(?:\\.\\d+)?\\s*[-\\u2013]\\s*)?$", before, re.I):\n'
     '            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (stage_read pipeline S32): DTE\'s "Google 1.0 GW (upside to plan)"\n'
     '        if stage_words.lower() == "submitted" and sc:\n'),
    ('        sc = re.search(r"\\bsubmitted (?:\\w+ ){0,2}contracts?\\b", s[max(0, a - 200):a], re.I)\n',
     '        sc = re.search(r"\\bsubmitted (?:\\w+ ){0,2}contracts?\\b", s[max(0, a - 200):a], re.I) or \\\n'
     '            re.search(r"\\bcontracts? submitted\\b", s[b:b + 250], re.I)  # 26023: "Executed agreement with Google to serve 1 GW ...; contracts submitted to MPSC"\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 32: {len(EDITS)} edits")
