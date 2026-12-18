"""Chain 940, Part E (session 26014): the same facts as large_load_utility_filings (load asking, studied, signed or
served, by utility), from the state commission dockets of Part E's five states (docs/state/c940/part_e_sites.csv), set
beside the SEC table. No sum across utilities, stages or documents (Samuel's ruling of 14 October).

Sources, in order:
  1. what the ERW already holds from those dockets: large_load_statements' rows whose document is on a commission's
     host (each read and checked against its sentence by that table's connector), the MW rows only;
  2. Part E's own reads (runs/c940/parte/new_facts.csv, written by hand from documents requested by
     runs/c940/parte/probe.py after the site's robots file and terms were read), when there are any.

Each commission figure is set beside the SEC table's figures for the same company and stage class: the nearest
filing by date. Result: "the same figure" (within 0.5 MW), "another figure" (both given, with their dates), or "no SEC
figure of this stage" (the company's SEC filings give none, or it files none).

    python -I runs/c940/parte/commission_facts.py TABLE.csv OUT.csv [ERW_ROOT]
"""
import csv
import os
import re
import sys
from datetime import date

csv.field_size_limit(10 ** 8)
HOSTS = {"interchange.puc.texas.gov": "TX", "www.puc.texas.gov": "TX", "www.puc.pa.gov": "PA", "documents.dps.ny.gov": "NY",
         "dps.ny.gov": "NY", "docs.cpuc.ca.gov": "CA", "www.cpuc.ca.gov": "CA", "publicaccess.bpu.state.nj.us": "NJ", "www.nj.gov": "NJ",
         "services.psc.ga.gov": "GA", "psc.ga.gov": "GA",  # Georgia: the next state after New Jersey's search refused (26017)
         "efis.psc.mo.gov": "MO", "www.in.gov": "IN", "iurc.portal.in.gov": "IN",
         "www.dora.state.co.us": "CO", "lpscpubvalence.lpsc.louisiana.gov": "LA"}  # CO, LA after Oregon (26023)  # Indiana after Missouri (26023)  # Missouri: Part E's next states (26023); Arizona read, no figure; WV, WI, MD not read
# large_load_statements' stage classes, as that table numbers them, to this table's
STAGE = {"1": "asked", "2": "in study", "3": "in study", "4": "under agreement", "5": "under construction or energized", "none": "not stated", "": "not stated"}
# a commission row's company, to the SEC table's parties (a parent's figure is never matched to one company's)
COMPANY = [(r"^Oncor", "Oncor Electric Delivery"), (r"^Pacific Gas and Electric", "Pacific Gas & Electric Co."),
           (r"^El Paso Electric", "(El Paso Electric files nothing with the SEC from 2024)"),
           (r"^National Grid|^Niagara Mohawk", "National Grid (Niagara Mohawk Power)"),
           (r"^PPL Electric", "PPL Electric Utilities Corp"), (r"^PECO", "PECO Energy Co"), (r"^Duquesne", "(Duquesne Light: no SEC-filing parent known to the ERW)"),
           (r"^Public Service Electric|^PSE&G", "Public Service Elec & Gas Co"), (r"^Jersey Central", "Jersey Central Power & Light Co"),
           (r"^Atlantic City Electric", "Atlantic City Electric Co"), (r"^Southern California Edison", "Southern California Edison Co"),
           (r"^San Diego Gas", "San Diego Gas & Electric Co"), (r"^CenterPoint", "CenterPoint Houston Electric"), (r"^AEP Texas", "AEP Texas"), (r"^Georgia Power", "Georgia Power Co"),
           (r"^Ameren Missouri", "Union Electric Co - (MO)"),
           (r"^Evergy", "(Evergy's SEC rows are the parent's, Evergy Inc: not matched to one company)"),
           (r"^Northern Indiana|NIPSCO", "Northern Indiana Pub Serv Co"), (r"^AES Indiana", "AES Indiana"),
           (r"^Indiana Michigan Power", "Indiana Michigan Power Co"),
           (r"^Hoosier Energy|^Wabash Valley", "(a cooperative: files nothing with the SEC)"),
           (r"^Public Service Company of Colorado|^Public Service Co\.? of Colorado", "Public Service Co of Colorado"),
           (r"^Entergy Louisiana", "Entergy Louisiana LLC")]


def read(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))] if os.path.exists(p) else []


def company(name):
    for pat, to in COMPANY:
        if re.search(pat, name):
            return to
    return ""


def main():
    table, out = sys.argv[1], sys.argv[2]
    erw = sys.argv[3] if len(sys.argv) > 3 else "C:/Users/Shared/Documents/erw"
    here = os.path.dirname(os.path.abspath(__file__))
    sec = [r for r in read(table) if r["mw"] and r["status"] != "none named" and r["x_whose"].startswith("the company's")]
    facts = []
    for r in read(os.path.join(erw, "warehouse", "output", "large_load_statements.csv")):
        host = re.sub(r"^https?://", "", r["source_url"]).split("/")[0]
        if host not in HOSTS or r.get("row_kind") != "mw" or not r["mw"]:
            continue
        facts.append(dict(state=HOSTS[host], company=r["entity"], doc_date=r["event_date"], mw=r["mw"], quantity_as_written=r["quantity_as_written"],
                          stage=STAGE.get(r["stage_class"].split(" ")[0], "not stated"), stage_class_held=r["stage_class"],
                          load_kind=r["load_type_as_worded"][:80], document=r["document_title"][:120], page=r.get("page", ""),
                          link=r["source_url"], from_=f"large_load_statements {r['event_id']}"))
    for r in read(os.path.join(here, "new_facts.csv")):
        facts.append(dict(r, from_="Part E's read: runs/c940/parte/new_facts.csv"))
    sheet = []
    for f in sorted(facts, key=lambda f: (f["state"], f["company"], f["doc_date"], -float(f["mw"]))):
        to = company(f["company"])
        same = [r for r in sec if to and r["parties"] == to and (r["status"] == f["stage"] or
                                                               (f["stage"] == "under construction or energized" and r["status"] in ("under agreement", "in service")))]
        if not to or to.startswith("("):
            res, near = "no SEC figure of this stage", None
            note = to or "a body that is not one utility (the grid operator, a commission, or several utilities together)"
        elif not same:
            res, near, note = "no SEC figure of this stage", None, f"the SEC table holds no {f['stage']} figure for {to}"
        else:
            d0 = date.fromisoformat(f["doc_date"][:10])
            near = min(same, key=lambda r: (abs((date.fromisoformat(r["event_date"]) - d0).days), -float(r["mw"])))
            exact = [r for r in same if abs(float(r["mw"]) - float(f["mw"])) < 0.5]
            if exact:
                near = min(exact, key=lambda r: abs((date.fromisoformat(r["event_date"]) - d0).days))
                res, note = "the same figure", ""
            else:
                res, note = "another figure", "the nearest SEC filing by date of the same stage; the two count what their words say"
        sheet.append(dict(state=f["state"], company=f["company"], sec_company=to, stage=f["stage"], commission_mw=f["mw"],
                          commission_as_written=f["quantity_as_written"], commission_date=f["doc_date"], commission_document=f["document"],
                          commission_page=f["page"], commission_link=f["link"], load_kind=f["load_kind"], held_in=f["from_"],
                          sec_mw=near["mw"] if near else "", sec_status=near["status"] if near else "", sec_filed=near["event_date"] if near else "",
                          sec_link=near["source_url"] if near else "", result=res, note=note))
    with open(out, "w", newline="", encoding="utf-8") as fh:
        fh.write("# Chain 940, Part E: load figures from the state commission dockets of Texas, Pennsylvania, New York, California, New Jersey (none obtained), Georgia, Missouri, Arizona (none obtained), Indiana and Colorado "
                 "(docs/state/c940/part_e_sites.csv), each beside the SEC table's figure for the same company and stage. One row a figure, never a sum. "
                 "Built by runs/c940/parte/commission_facts.py; internal (Texas's terms need written permission to copy; Pennsylvania's and New Jersey's state a copyright).\n")
        w = csv.DictWriter(fh, fieldnames=list(sheet[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(sheet)
    from collections import Counter
    print(f"{len(sheet)} commission figures; by state {dict(Counter(x['state'] for x in sheet))}; results {dict(Counter(x['result'] for x in sheet))}")


if __name__ == "__main__":
    main()
