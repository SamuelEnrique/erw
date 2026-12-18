"""Chain 940 probe (session 26023, C940-512): the generic reader's rows that leave the state blank.

A first pass most often misses a Known limit on a row whose words read right and whose state column is empty
(C940-502). This probe lists every row of the generic reader in table138 whose x_state is blank, with its settled
verdict, and asks of each whether its own sentence, or the text read before it (the extract's context), names a US
state, by full name or by a postal code standing alone in capitals. A blank state is right when the document names
no one state for the figure; a row settled right whose own sentence names a state is one to read again.

Prints: counts of blank-state rows by settled verdict and by whether a state is named; then every blank-state row
settled right whose sentence names a state, and every one settled a Known limit whose sentence and context name
none, each with its basis. No request, no model.
Usage: python -I runs/c940/probe_ids/blank_state.py [table_dir]
"""
import collections
import csv
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
tdir = sys.argv[1] if len(sys.argv) > 1 else "runs/c940/table138"
rows = [r for r in csv.DictReader(l for l in open(os.path.join(tdir, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
S = {r["event_id"]: r for r in csv.DictReader(open("docs/state/c940/settled_verdicts.csv", encoding="utf-8"))}
gen = [r for r in rows if r["event_id"] in S]

STATES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
    "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho",
    "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina",
    "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
    "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
    "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming",
}
# Codes that are also common words or abbreviations in these filings are matched by full name only.
AMBIGUOUS = {"IN", "OR", "ME", "OK", "HI", "DE", "PA", "MA", "CO", "LA", "AL", "ID", "MI", "MO", "NE", "OH", "SC", "UT", "VA", "WA"}


def named_states(text):
    found = set()
    for code, name in STATES.items():
        if re.search(r"\b" + re.escape(name) + r"\b", text):
            found.add(code)
        elif code not in AMBIGUOUS and re.search(r"(?<![A-Za-z&])" + code + r"(?![A-Za-z])", text):
            found.add(code)
    # "West Virginia" also matches "Virginia", "North Dakota" does not match "Dakota" alone; drop VA when only WV's name holds it
    if "VA" in found and "WV" in found and not re.search(r"(?<!West )\bVirginia\b", text):
        found.discard("VA")
    return found


# The extract's sentences, by sha1, with their context (the text read before).
ext = {}
for slug in {r["x_slug"] for r in gen}:
    p = os.path.join("runs/c925/extract", slug + ".jsonl")
    if not os.path.exists(p):
        continue
    for ln in open(p, encoding="utf-8"):
        d = json.loads(ln)
        ext[hashlib.sha1(d["sentence"].encode()).hexdigest()] = d

blank = [r for r in gen if not r["x_state"]]
tally = collections.Counter()
right_named, kl_none, missing = [], [], 0
for r in blank:
    d = ext.get(r["x_sentence_sha1"])
    if d is None:
        missing += 1
        sent, ctx = "", ""
    else:
        sent, ctx = d["sentence"], d.get("context", "")
    v = S[r["event_id"]]["verdict"]
    in_sent, in_ctx = named_states(sent), named_states(ctx)
    where = "sentence" if in_sent else ("context only" if in_ctx else "none")
    tally[(v, where)] += 1
    if v == "right" and in_sent:
        right_named.append((r, sorted(in_sent), sent))
    if v == "known limits" and not in_sent and not in_ctx:
        kl_none.append((r, S[r["event_id"]]["basis"]))

print(f"generic reader rows: {len(gen)}; state blank: {len(blank)}; sentence not found in the extract: {missing}")
print("blank-state rows by settled verdict and where a state is named (sentence / context only / none):")
for v in ("right", "known limits", "not sure"):
    print(f"  {v:13s} " + ", ".join(f"{w} {tally[(v, w)]}" for w in ("sentence", "context only", "none")))
print(f"\nblank-state rows settled right whose own sentence names a state: {len(right_named)}")
for r, st, sent in right_named:
    i = max(0, min(sent.find(STATES[st[0]]) if STATES[st[0]] in sent else 0, len(sent)))
    print(f"  {r['event_id']} {r['x_slug']} {r['event_date']} {r['mw']} MW named {st} | {S[r['event_id']]['basis'][:120]}")
    print(f"      ...{sent[max(0, i - 120):i + 120]}...")
print(f"\nblank-state rows settled a Known limit whose sentence and context name no state: {len(kl_none)}")
for r, b in kl_none:
    print(f"  {r['event_id']} {r['x_slug']} {r['event_date']} {r['mw']} MW | {b[:200]}")

# The listed kind "a place named only by its city gives no state" (CenterPoint's Houston, Alliant's QTS Madison site,
# WEC's Port Washington). Cities and places these companies' filings name, written by hand from the rows read; a row
# settled right that names one in its own sentence, with no state named, is printed to be read again.
CITIES = ["Houston", "Madison", "Port Washington", "Mount Pleasant", "Milwaukee", "Chicago", "Cheyenne", "Rapid City",
          "Queens", "Manhattan", "Dallas", "Fort Worth", "Columbus", "Richmond", "Phoenix", "Tucson", "Detroit", "Saline",
          "Lansing", "Grand Rapids", "Kenosha", "Racine", "Cedar Rapids", "Des Moines", "Butte", "Billings", "Bismarck",
          "Ellendale", "Harwood", "St. Louis", "Kansas City", "Omaha", "Pittsburgh", "Atlanta", "Quincy", "New Albany",
          "Big Cedar", "Port Authority Bus Terminal", "JFK", "Casa Grande", "Mesa", "Goodyear", "Louisville", "Lexington"]
city_right = []
for r in blank:
    d = ext[r["x_sentence_sha1"]]
    if S[r["event_id"]]["verdict"] != "right" or named_states(d["sentence"]):
        continue
    hit = [c for c in CITIES if re.search(r"\b" + re.escape(c) + r"\b", d["sentence"])]
    if hit:
        city_right.append((r, hit))
print(f"\nblank-state rows settled right whose own sentence names a place on the list and no state: {len(city_right)}")
for r, hit in city_right:
    print(f"  {r['event_id']} {r['x_slug']} {r['event_date']} {r['mw']} MW places {hit} | {S[r['event_id']]['basis'][:120]}")
