"""Chain 910, session 23015: second file of the cold reader's checks. Reads only; no request, no model call.
Run: .venv\\Scripts\\python.exe runs\\c910\\cold_read_checks2.py
"""
import csv
import os
import re
import subprocess
from collections import Counter

csv.field_size_limit(10 ** 9)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def rd(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


print("1. license_reads.csv outcomes, whole")
lr = rd("warehouse/metadata/license_reads.csv")
c = Counter(r["outcome"][:60] for r in lr)
for k, v in c.most_common(25):
    print("   ", v, "|", k)
print("   rows", len(lr), "| outcome exactly 'read':", sum(1 for r in lr if r["outcome"].strip() == "read"),
      "| begins 'read':", sum(1 for r in lr if r["outcome"].startswith("read")),
      "| begins 'not asked':", sum(1 for r in lr if r["outcome"].startswith("not asked")))
print("   distinct publisher values:", len({r["publisher"] for r in lr}),
      "| publisher values holding ' (confirm' or a label mark:", sum(1 for r in lr if re.search(r"\(confirm|#\d|again", r["publisher"])))
print("   sample publisher values (last 6):", [r["publisher"][:70] for r in lr[-6:]])

print("\n2. the first commit's counts file (88abd536d), lines C2, C3, C7")
old = git("show", "88abd536d:docs/accelerator/evidence_2026-12-14_counts.txt")
for line in old.splitlines():
    if line.startswith(("C2", "C3", "C7", "C0", "C12", "coverage.csv last", "counted on")):
        print("   ", line[:330])

print("\n3. chain 900's progress note on origin/wip/c900-notes: lines naming 11, 12, 13 December and the mend")
p = git("show", "origin/wip/c900-notes:docs/state/progress_c900.md")
print("   lines:", len(p.splitlines()))
for i, line in enumerate(p.splitlines(), 1):
    low = line.lower()
    if ("identifier" in low or "header and" in low or "read day" in low or "refused" in low or "c900-daily-mend" in low
            or "replay" in low):
        print("   ", i, "|", line[:520])

print("\n4. words the document quotes, looked for in the file it names")
checks = [
    ("docs/methods/research_typed_questions.md", "written and committed before the engine was run on any of them"),
    ("docs/methods/research_typed_questions.md", "Most refusals of answerable questions are tables the planner cannot read because they are held on Redivis and not in the live set"),
    ("docs/methods/research_typed_questions.md", "Of the sixty, 29 are now taken by a written answer with no model: 12 the general path had refused, 1 not asked (s14) and 16 it had answered at a model cost"),
    ("docs/methods/decision_record.md", "and is never sent anywhere"),
    ("docs/methods/decision_record.md", "never added across records"),
    ("docs/methods/decision_record.md", "Every figure is modeled under the record's assumptions."),
    ("docs/methods/decision_record.md", "A difference is a difference: no record calls it a saving, and none says which option to take."),
    ("docs/methods/decision_record.md", "`worked.json` is not in the daily run"),
    ("docs/methods/decision_record.md", "near 10,530 Btu per kWh"),
    ("docs/methods/decision_record.md", "no figure is typed by hand"),
    ("docs/state/c910/phase3_facts.md", "no figure is typed by hand"),
    ("docs/state/c910/phase3_counts.txt", "no figure is typed by hand"),
    ("docs/methods/battery_stack.md", "What does a grid battery of a given size and duration earn, from which streams, and does it cover its debt?"),
    ("docs/methods/battery_stack.md", "One battery does not move prices."),
    ("docs/methods/battery_stack.md", "Reserves are never called"),
    ("docs/methods/battery_stack.md", "The hub, not the node."),
    ("docs/methods/battery_stack.md", "The hub, not the node"),
    ("docs/methods/battery_earns_algorithm.md", "optimistic, not a forecast"),
    ("docs/methods/cost_of_power_seller.md", "what a merchant power plant earns selling at an ISO's main hub, month by month, and whether that covers its debt"),
    ("docs/methods/cost_of_power_seller.md", "**Merchant only.** No power purchase agreement, hedge, capacity payment or ancillary service"),
    ("docs/methods/battery_carbon.md", "not the CO2 the plant displaces"),
    ("docs/methods/cost_of_power_seller.md", "not the CO2 the plant displaces"),
    ("docs/methods/datacenter_cost.md", "what the power will cost, whether it will be there, how clean it is, and how soon it can be had"),
    ("docs/methods/datacenter_cost.md", "Wholesale energy only"),
    ("docs/methods/datacenter_cost.md", "This is the queue of generators and storage, not of loads"),
    ("docs/methods/ercot_peak_premium.md", "No cause"),
    ("docs/methods/ercot_peak_premium.md", "The page computes nothing"),
    ("docs/methods/curtailment.md", "The three ISOs' figures do not mean the same thing"),
    ("docs/methods/curtailment.md", "never add them up as if they were one measure."),
    ("docs/reviews/carbon-audit-2026-12-11.md", "the sign holds, the size does not"),
    ("docs/methods/avert_marginal.md", "not a tool for emissions accounting"),
    ("docs/methods/automated_analysis_findings.md", "they are not a test against chance"),
    ("docs/reviews/research-standard-2026-12-10.md", "Survived: 2 of 39. Put to new readers again, one held"),
    ("docs/methods/research_editor.md", "are subagents of the session, not people"),
    ("docs/methods/thesis_builder.md", "A number is written only if it appears in the cited passages of the sources its row names, or in the ERW results it names"),
    ("docs/reviews/review-2026-12-11-thesis.md", "Not cleared: nuclear restarts and uprates best 6 and 6 (try 9), datacenter time to power best 5 and 5 (try 7)"),
    ("docs/reviews/review-2026-12-11-thesis.md", "no series the warehouse holds measures either niche's own question"),
    ("docs/reviews/review-2026-12-11-thesis.md", "The fresh readers ran as this session's agents"),
    ("docs/methods/thesis.md", "The ERW does not search for companies."),
    ("docs/methods/thesis_builder.md", "No real answer of any provider has passed through"),
    ("docs/methods/thesis.md", "No real answer of any provider has passed through"),
    ("docs/methods/thesis.md", "The report is neutral: it describes the market and never argues which company or approach will win."),
    ("docs/methods/battery_carbon.md", "324,124"),
    ("docs/methods/decision_record.md", "60,612"),
    ("docs/methods/decision_record.md", "149,524"),
    ("docs/reviews/carbon-audit-2026-12-11.md", "8,500 to 12,000"),
    ("docs/reviews/carbon-audit-2026-12-11.md", "800 to 3,300"),
    ("docs/reviews/carbon-audit-2026-12-11.md", "9,900"),
    ("warehouse/chat/README.md", "list_tables"),
    ("warehouse/chat/README.md", "describe_table"),
    ("warehouse/chat/README.md", "compare"),
    ("docs/datastandard.md", "retrieved_at"),
    ("docs/datastandard.md", "vintage"),
    ("warehouse/archive/README.md", "append-only"),
    ("docs/licenses.md", "license needed"),
    ("docs/methods/research_typed_questions.md", "forecast"),
    ("docs/methods/datacenter_pays_algorithm.md", "has never been run"),
    ("docs/reviews/accelerator-2026-12-10/difference.md", "330"),
]
for path, words in checks:
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        print("   NO FILE", path)
        continue
    with open(full, encoding="utf-8", errors="replace") as f:
        text = f.read()
    n = text.count(words)
    where = ""
    if n:
        line_no = text[:text.index(words)].count("\n") + 1
        where = " (first at line " + str(line_no) + ")"
    print("   ", "FOUND" if n else "NOT FOUND", n, "|", path, "|", words[:90], where)
