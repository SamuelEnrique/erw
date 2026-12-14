"""Chain 910 (session 23002): the counts of docs/reviews/extraction-read-2026-12-14/policy_60.csv.

Prints, from the file alone: the grades of each field; the fault classes (the numbered classes of
docs/reviews/policy-audit-2026-11-06.md, and the classes this reading adds); the rows clean on every field; the
classes by publisher and by agency; the rows with the most faulted fields. Its output is saved as
docs/reviews/extraction-read-2026-12-14/policy_60_tally.txt (run: policy_tally.py > that file)."""
import pandas as pd

PATH = "docs/reviews/extraction-read-2026-12-14/policy_60.csv"
FIELDS = ["body", "instrument", "action_status", "dates", "dates_evidence", "next_step", "next_step_date",
          "next_step_evidence", "figure_value", "figure_unit", "figure_evidence", "docket_ids", "scope", "significance",
          "sector", "why", "sector_tags", "states", "place_words"]
BAD = {"wrong", "missed", "unsupported", "too_high", "too_low"}
RULE = ["body", "instrument", "action_status", "dates", "dates_evidence", "next_step", "next_step_date", "next_step_evidence",
        "figure_value", "figure_unit", "figure_evidence", "docket_ids", "scope"]
MODEL = ["significance", "sector", "why"]
PUBLISHER = ["sector_tags", "states", "place_words"]

df = pd.read_csv(PATH, comment="#", dtype=str, keep_default_na=False)
n = len(df)
print(f"rows {n}; scored (a model's significance, sector and why filled) {int((df.scored == 'yes').sum())}; "
      f"text seen: {df.text_seen.value_counts().to_dict()}")
print(f"by publisher: {df.source.value_counts().to_dict()}")
print(f"by agency: {df.agency.value_counts().to_dict()}")

print("\nGRADES BY FIELD (who fills it: rule = warehouse/policy/fields.py, model = warehouse/policy/score.py, "
      "connector = warehouse/connectors/policy_sources.py)")
print(f"{'field':20s} {'filled by':10s} {'ok':>3s} {'wrong':>5s} {'missed':>6s} {'unsupp':>6s} {'high':>4s} {'low':>3s} {'na':>3s}")
for c in FIELDS:
    v = df[c].value_counts().to_dict()
    who = "rule" if c in RULE else "model" if c in MODEL else "connector"
    print(f"{c:20s} {who:10s} {v.get('ok', 0):3d} {v.get('wrong', 0):5d} {v.get('missed', 0):6d} {v.get('unsupported', 0):6d} "
          f"{v.get('too_high', 0):4d} {v.get('too_low', 0):3d} {v.get('na', 0):3d}")
print(f"{'span_form':20s} {'rule':10s} " + ", ".join(f"{k} {v}" for k, v in df.span_form.value_counts().to_dict().items()))

full = df.text_seen == "row and printed text"
scored = df.scored == "yes"
CLASSES = [
    ("1 a stated date (dates wrong or missed)", df.dates.isin(["wrong", "missed"]), df.dates != "na", "rows that state or hold a dated step"),
    ("2 the status (action_status wrong or missed)", df.action_status.isin(["wrong", "missed"]), None, ""),
    ("3 a stated figure (figure_value wrong, missed or unsupported)", df.figure_value.isin(["wrong", "missed", "unsupported"]),
     df.figure_value != "na", "rows that state or hold an own figure"),
    ("4 the sector (a model's; wrong)", df.sector == "wrong", scored, "scored rows"),
    ("5 the instrument (wrong or missed)", df.instrument.isin(["wrong", "missed"]), None, ""),
    ("6 the place (states wrong, missed or unsupported)", df.states.isin(["wrong", "missed", "unsupported"]), None, ""),
    ("8 the body (wrong or missed)", df.body.isin(["wrong", "missed"]), None, ""),
    ("9 out of scope, not marked (scope missed)", df.scope == "missed", None, ""),
    ("10 significance above its band (a model's; too_high)", df.significance == "too_high", scored, "scored rows"),
    ("10b significance below its band (too_low)", df.significance == "too_low", scored, "scored rows"),
    ("11 NEW a docket id's form (docket_ids wrong)", df.docket_ids == "wrong", df.docket_ids != "na", "rows with a docket id"),
    ("12 NEW an evidence span's form (cut, joined, rule line)", ~df.span_form.isin(["ok", "na"]), df.span_form != "na", "rows with an evidence span"),
    ("13 NEW a word the row's text does not hold (why or sector_tags unsupported)", (df.why == "unsupported") | (df.sector_tags == "unsupported"), None, ""),
    ("14 NEW a row never derived (body and instrument missed)", (df.body == "missed") & (df.instrument == "missed"), None, ""),
]
print("\nFAULT CLASSES (a row counts once a class)")
masks = {}
for name, mask, base, base_words in CLASSES:
    masks[name] = mask
    line = f"{name}: {int(mask.sum())} of {n}"
    if base is not None:
        line += f"; of the {int(base.sum())} {base_words}: {int((mask & base).sum())}"
    print(line)
    if mask.any():
        print("     rows: " + " ".join(df.n[mask]))

print("\nCLASS 2 SPLIT: status faults that follow a wrong instrument, and those of their own")
c2, c5 = masks[CLASSES[1][0]], masks[CLASSES[4][0]]
print(f"  with the instrument also faulted: {int((c2 & c5).sum())} ({' '.join(df.n[c2 & c5])}); the status alone: {int((c2 & ~c5).sum())} ({' '.join(df.n[c2 & ~c5])})")

print("\nCLASSES 1 AND 3 BY WHAT THE READER COULD SEE (a date or figure past the first paragraph can be judged missed only where the printed text is held)")
for name in (CLASSES[0][0], CLASSES[2][0]):
    col = "dates" if name.startswith("1") else "figure_value"
    for label, sub in (("row and printed text", full), ("row or title only", ~full)):
        base = sub & (df[col] != "na")
        print(f"  {name.split(' (')[0]} | {label}: {int((masks[name] & sub).sum())} faulted of {int(base.sum())} rows that state or hold one ({int(sub.sum())} rows)")

anyfield = df[FIELDS].isin(BAD).any(axis=1)
print(f"\nCLEAN ROWS: clean on every field {int((~anyfield).sum())} of {n}; clean on every field and every span's form "
      f"{int((~anyfield & df.span_form.isin(['ok', 'na'])).sum())} of {n}")
for label, cols in (("rule fields (fields.py)", RULE), ("model fields (score.py), scored rows only", MODEL), ("connector fields", PUBLISHER)):
    sub = df[scored] if cols == MODEL else df
    bad = sub[cols].isin(BAD).any(axis=1)
    print(f"  clean on the {label}: {int((~bad).sum())} of {len(sub)}")
print(f"  clean on every field, scored rows: {int((~anyfield & scored).sum())} of {int(scored.sum())}; unscored rows: {int((~anyfield & ~scored).sum())} of {int((~scored).sum())}")

print("\nCLASSES BY PUBLISHER (source) AND BY AGENCY (faulted rows of rows)")
short = [(name.split(" (")[0].replace("NEW ", ""), m) for name, m in masks.items() if m.any()]
for key in ("source", "agency"):
    for val, sub in df.groupby(key):
        parts = [f"{name}: {int(m[sub.index].sum())}" for name, m in short if m[sub.index].any()]
        print(f"  {key} {val} ({len(sub)} rows; clean {int((~anyfield[sub.index]).sum())}): " + ("; ".join(parts) if parts else "no class"))

print("\nROWS WITH THE MOST FAULTED FIELDS")
df["faults"] = df[FIELDS].isin(BAD).sum(axis=1) + (~df.span_form.isin(["ok", "na"])).astype(int)
for _, r in df.sort_values(["faults", "n"], ascending=[False, True]).head(12).iterrows():
    print(f"  {r.n} {r.event_id} {r.agency} faults {r.faults}: " + ", ".join(f"{c}={r[c]}" for c in FIELDS if r[c] in BAD)
          + (f", span_form={r.span_form}" if r.span_form not in ("ok", "na") else ""))
