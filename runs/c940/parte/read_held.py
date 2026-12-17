"""Chain 940, Part E (session 26017): the commission documents the ERW already holds on the data machine
(warehouse/raw/large_load_statements/W3/text/, read by the October research pass for waits and a few figures), read
again for load figures by the same reader as the SEC table (runs/c925/large_load_rows.py, as mended by this chain).
No request. Only the five states read in Part E (docs/state/c940/part_e_sites.csv): Pennsylvania's docket
M-2025-3054271, PG&E's application A.24-11-007 and its decision at the CPUC, Texas's project 58481.

Each row keeps the document's address (documents.csv of W3), the company that filed it, and the reader's stage, words
and found-again test as the SEC table's rows; a document filed by a body that is not one utility (a commission's own
order, a customer's or a trade group's comments) is read too, its rows marked "another body's".

    python -I runs/c940/parte/read_held.py W3_DIR OUT.csv [--next]
"""
import csv
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
C925 = os.path.join(HERE, "..", "..", "c925")
sys.path.insert(0, C925)
spec = importlib.util.spec_from_file_location("llr", os.path.join(C925, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
import textutil  # noqa: E402

# the company of each filer, as the SEC table names it (the parent's slug for its state and grid)
FILER = [(r"^PPL Electric", "ppl", "PPL Electric Utilities Corp"), (r"^PECO", "exelon", "PECO Energy Co"),
         (r"^FirstEnergy Pennsylvania", "firstenergy", "FirstEnergy Pennsylvania Electric Co"),
         (r"^Pacific Gas and Electric", "pge", "Pacific Gas & Electric Co."),
         (r"^Oncor", "sempra", "Oncor Electric Delivery"), (r"^AEP Texas and CenterPoint", "", "")]
STATE = {"pa_puc": "PA", "pgande": "CA", "texas": "TX"}
# session 26023: Part E's next states (Missouri and Arizona; West Virginia, Wisconsin and Maryland not read), with
# --next: the held documents of Missouri's EFIS and Arizona's eDocket; the filer read from the title when the row of
# documents.csv names two companies
STATE_NEXT = {"missouri": "MO", "evergy": "MO", "aps": "AZ", "im": "IN", "xcel": "CO", "entergy": "LA"}  # IN, CO, LA later in 26023
FILER_NEXT = [(r"\bAmeren\b", "ameren", "Union Electric Co - (MO)"), (r"\bEvergy\b", "evergy", "Evergy Metro Inc"),
              (r"^Arizona Public Service", "pinnacle", "Arizona Public Service Co"),
              (r"^Indiana Michigan Power", "aep", "Indiana Michigan Power Co"),
              (r"^Public Service Company of Colorado", "xcel", "Public Service Co of Colorado"),
              (r"^Entergy Louisiana", "entergy", "Entergy Louisiana LLC")]


def main():
    w3, out = sys.argv[1], sys.argv[2]
    global STATE
    nxt = "--next" in sys.argv[3:]
    if nxt:
        STATE = STATE_NEXT
    docs = {}
    alld = list(csv.DictReader(open(os.path.join(w3, "documents.csv"), encoding="utf-8")))  # IURC's addresses share a last part
    for r in alld:
        u = r["document_url"]
        key = u.rsplit("/", 1)[-1].split("?")[0].lower()
        docs[key] = r
    ops, ul, par = R.companies()
    rows = []
    for fn in sorted(os.listdir(os.path.join(w3, "text"))):
        grp = fn.split("__")[0]
        if grp not in STATE or fn.endswith(".html.txt"):
            continue
        name = fn.split("__", 1)[1][:-4]  # the document's own file name
        key = re.sub(r"^(?:cpuc_supdoc_|cpuc_)", "", name).lower()
        if nxt:
            key = re.sub(r"^(?:efis_|azcc_|iurc_)", "", key)
            key = key[:-4] if key.startswith(tuple("0123456789")) and key.endswith(".pdf") else key
            # IURC's portal addresses are SharePoint ids: the text file is matched to documents.csv by its title
            byt = {"46097_public_ex1": "46097: Public Exhibit No. 1", "46097_semiannual_feb2026": "large load customers, February 2026",
                   "46217_petitioners_ex8": "Exhibit No. 8"}
            # LPSC's and Colorado's addresses end alike (ViewFile, efi.show_document): matched by the file id or the witness
            m_id = re.match(r"lpsc_([a-z0-9]+)\.pdf$", key)
            if m_id:
                hit = next((v for v in alld if m_id.group(1) in v["document_url"].lower()), None)
                if hit is not None:
                    docs[key] = hit
            if key.startswith("copuc_26al-0137e_he104"):
                byt[key] = "Roychowdhury"
            if key in byt:
                hit = next((v for v in alld if byt[key] in v["document_title"]), None)
                if hit is not None:
                    docs[key] = hit
        d = docs.get(key) or next((v for k, v in docs.items() if k.endswith(key)), None)
        if d is None:
            print("no address for", fn)
            continue
        ent = d["entity"]
        if grp == "texas" and ent.startswith("AEP Texas and CenterPoint"):  # one row of documents.csv names both
            ent = "CenterPoint Energy Houston Electric" if "CenterPoint" in d["document_title"] else "AEP Texas"
        slug, company = next(((s, c) for p, s, c in FILER if re.search(p, ent) and s), ("", ""))
        if nxt:
            who = d["document_title"] if ent.startswith("Ameren Missouri and Evergy") else ent
            slug, company = next(((s, c) for p, s, c in FILER_NEXT if re.search(p, who)), ("", ""))
        if ent == "CenterPoint Energy Houston Electric":
            slug, company = "centerpoint", "CenterPoint Houston Electric"
        if ent == "AEP Texas":
            slug, company = "aep", "AEP Texas"
        text = open(os.path.join(w3, "text", fn), encoding="utf-8", errors="replace").read()
        figs, named = textutil.large_load_sentences(text)
        for f in figs:
            rec = dict(slug=slug or "other", form="commission filing", accession=key, filed=d.get("opened_at", "")[:10],
                       period="", doc_url=d["document_url"], sentence=f["sentence"], context=f["context"])
            try:
                got, skipped = R.rows_of(rec, ops, ul, par)
            except Exception as exc:  # a filer the company list does not hold
                print("not read by the SEC reader:", fn, type(exc).__name__, str(exc)[:80])
                break
            for x in got:
                rows.append(dict(state=STATE[grp], filer=ent, company=company or "(not one utility)", document=d["document_title"][:160],
                                 link=d["document_url"], mw=x["mw"], status=x["status"], value_as_written=x["x_value_as_written"],
                                 unit=x["x_unit_as_written"], measure_words=x["x_measure_words"], stage_words=x["x_stage_words"],
                                 load_kind=x["x_load_kind"], whose=x["x_whose"] if company else "another body's (the filer is not one utility)",
                                 service_date_words=x["x_service_date_words"], sentence_sha1=x["x_sentence_sha1"], text_file=fn))
    with open(out, "w", newline="", encoding="utf-8") as fh:
        fh.write("# Chain 940, Part E: load figures in the commission documents the ERW holds (warehouse/raw/large_load_statements/W3/text on the data machine), "
                 "read by runs/c925/large_load_rows.py; written by runs/c940/parte/read_held.py. No request. Internal.\n")
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print(len(rows), "rows;", dict(Counter((r["state"], r["company"]) for r in rows)))


if __name__ == "__main__":
    main()
