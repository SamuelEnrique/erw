"""Chain 940 (session 26023): mend 21 of runs/c925/large_load_rows.py, from a scan of the generic reader's "not stated"
rows with a stage word within 100 characters (runs/c940/notstated_scan.py on table20: 23 rows):
- AEP's "AEP has secured customer agreements with firm financial commitments to add 24 gigawatts" and "Customer
  agreements are secured for 24 gigawatts": customer agreements are under agreement;
- NiSource's "... increases to 788 MW commencing in 2031 (the "Microsoft Contract")": a contract the filing names as a
  defined term is under agreement;
- NorthWestern's "Load: 50 MW expected to grow to 250 MW ... Agreement Status: Letter of Intent": the first figure of
  a growth pair takes the stage of the second when it has none of its own (basis "the figure after it").
Each edit must match once; nothing else changes.
    python -I runs/c940/mend_reader21.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "c925", "large_load_rows.py")
s = open(P, encoding="utf-8").read()
EDITS = [
    ('                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)\n',
     '                        r"\\bcommitments from customers\\b|"  # session 26023 (eye7 K30, AEP)\n'
     '                        r"\\bcustomer agreements?\\b|"  # session 26023 (notstated_scan N1, N2: AEP\'s 24 GW)\n'
     '                        r"\\(the [\\"\\u201c]?[A-Z][\\w&.-]*(?: [A-Z][\\w&.-]*)? (?:Contract|Agreement)[\\"\\u201d]?\\)|"  # 26023 (N18: "(the \\"Microsoft Contract\\")")\n'),
    ('    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]\n    for i, m in enumerate(figs):\n',
     '    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]\n    spans = []  # session 26023: each row\'s figure, for the growth pairs below\n    for i, m in enumerate(figs):\n'),
    ('        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]\n        out.append(dict(\n',
     '        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]\n        spans.append((a, b))\n        out.append(dict(\n'),
    ('            x_found_again="yes" if not miss else "no: " + ";".join(miss)))\n    return out, skipped\n',
     '            x_found_again="yes" if not miss else "no: " + ";".join(miss)))\n'
     '    for k in range(len(out) - 1):  # session 26023 (notstated_scan N19 to N22): "Load: 50 MW expected to grow to 250 MW ... Letter of Intent"\n'
     '        if out[k]["status"] == "not stated" and out[k + 1]["status"] != "not stated" and re.fullmatch(\n'
     '                r"\\s*(?:expected to grow|growing|grows?|with growth of up) to\\s*(?:approximately\\s+|about\\s+|up to\\s+)?", s[spans[k][1]:spans[k + 1][0]], re.I):\n'
     '            out[k].update(status=out[k + 1]["status"], x_stage_words=out[k + 1]["x_stage_words"], x_stage_basis="the figure after it")\n'
     '    return out, skipped\n'),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"edit matches {n} times: {old[:80]!r}")
    s = s.replace(old, new)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"mend 21: {len(EDITS)} edits")
