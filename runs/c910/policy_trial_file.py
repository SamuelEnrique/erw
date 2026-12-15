"""Chain 910 (session 23002): the mended copy of fields.py (built outside the repository by policy_patch_build.py)
against the file as it stands, on every row of the table, as runs/c910/policy_trial.py does with its mends set in
memory. Prints the rows that change by field and a digest of every changed value, to set beside the trial's.
Usage: policy_trial_file.py <path of the mended fields.py>. Read only; no request, no model."""
import hashlib
import importlib.util
import os
import sys

import pandas as pd


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


pf0 = load("fields_as_it_stands", os.path.join("warehouse", "policy", "fields.py"))
pf1 = load("fields_mended_file", sys.argv[1])
df = pd.read_csv("warehouse/output/policy_actions.csv", comment="#", dtype=str, keep_default_na=False)
TEXTS = "warehouse/raw/policy_sources/fr_text"
SHOW = ["instrument", "action_status", "dates", "next_step_date", "figure_value", "docket_ids"]
n = {c: 0 for c in SHOW}
lines = []
for r in df.to_dict("records"):
    text = ""
    path = os.path.join(TEXTS, f"{r['fr_document_number']}.txt") if r["fr_document_number"] else ""
    if path and os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    a, b = pf0.derive(r, text, None), pf1.derive(r, text, None)
    for c in SHOW:
        if a[c] != b[c]:
            n[c] += 1
            lines.append(f"{r['event_id']}|{c}|{b[c]}")
print("rows that change:", n)
print("digest of every changed value:", hashlib.sha256("\n".join(sorted(lines)).encode("utf-8")).hexdigest()[:16])
