"""Chain 980, Part D: the 19 parents whose SEC filings state no large-load figure: what the warehouse's PUBLIC tables hold
for them from a commission, a state agency or a grid operator. Reads large_load_public (figures without quoted text) and
nyiso_load_queue. Internal rows are counted, never written out. No request, no sum across documents. Run from anywhere:
  python docs/state/c980/large_load/beyond_sec.py <warehouse/output>"""
import csv, os, re, sys
O = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
P = [("algonquin", "Algonquin Power & Utilities Corp", r"^(liberty|empire district)"), ("avangrid", "Avangrid Inc", r"^(nyseg|new york state electric|rochester gas|central maine|united illum|avangrid)"),
     ("awr", "American States Water Co", r"^(golden state|bear valley)"), ("bhe", "Berkshire Hathaway Energy Co", r"^(pacificorp|nv energy|midamerican)"),
     ("cenhud", "Central Hudson Gas & Electric Corp", r"^central hudson"), ("chesapeake", "Chesapeake Utilities Corp", r"^chesapeake util"),
     ("edison", "Edison International", r"^(southern california edison|edison international)"), ("entergy", "Entergy Corp", r"^entergy"),
     ("eversource", "Eversource Energy", r"^(eversource|nstar)"), ("hei", "Hawaiian Electric Industries Inc", r"^hawaiian"), ("mge", "MGE Energy Inc", r"^(mge|madison gas)"),
     ("nationalgrid", "National Grid plc", r"^national grid"), ("oge", "OGE Energy Corp", r"^(og&e|oklahoma gas|oge)"), ("puget", "Puget Energy Inc", r"^puget"),
     ("tampa", "Tampa Electric Co", r"^tampa"), ("txnm", "TXNM Energy Inc", r"^(texas-new mexico|public service company of new mex|txnm)"), ("ugi", "UGI Corp", r"^ugi"),
     ("unitil", "Unitil Corp", r"^unitil"), ("xcel", "Xcel Energy Inc", r"^(xcel|public service company of colorado|southwestern public|northern states)")]
NY = {"avangrid": ("NYSEG", "RG&E"), "cenhud": ("Central Hudson",), "nationalgrid": ("NM-NG", "National Grid")}
# Each public statement read by eye against its sentence, 21 December 2026: (use it as the parent's own load?, what it is)
READ = {"00c050e1541571db": ("yes", "data-center capacity asked of SCE in 2024, as the Energy Commission's staff charted it"), "e793f7843c93b107": ("yes", "data-center capacity asked of SCE in 2025, as the Energy Commission's staff charted it"),
 "b49ba6719a2a4e62": ("yes", "data-center capacity asked of SCE, agreements, applications and inquiries together, 2025"), "0326c00e3ddc209c": ("yes", "SCE's forecast of data-center growth, not a request"),
 "de8d95ec973ef90c": ("yes", "SCE's data-center demand today (February 2025)"), "e2ba59ddf0417a88": ("yes", "SCE's near-term growth in its forecast, inside the 980 MW"), "fc4055c9f7d98ae2": ("yes", "SCE's mid-term growth in its forecast, inside the 980 MW"),
 "26fc9f0683e47623": ("no", "New York's whole queue, not National Grid's"), "5c96c82d3b0b7aa2": ("no", "load that would join another owner's lines and touch National Grid's"),
 "adb37477fb2f0e9a": ("yes", "load asking to join National Grid's lines, in New York's queue, April 2026"), "fe03dc696877beb1": ("yes", "National Grid's own queue of large loads, March 2026: 59% data centers by its words"),
 "0fa5281a95847da4": ("no", "the most load one tariff schedule would take, not a load"), "60ab0c3da3d3045a": ("yes", "load Tampa Electric plans for, no customer named"), "a1242d00a6ecd9bc": ("yes", "the same planned 1,000 MW, as a study case"),
 "b0f3ccf8ac5c5837": ("yes", "the same plan's first year, 2027, winter"), "e7c457726cb67ad2": ("yes", "the same plan's last year, 2030"), "e83163a9276db8cf": ("no", "the size each of about 24 small data centers stays under, not a total"),
 "d8c57f08043365f8": ("yes", "customers in the Colorado utility's queue that one study adds, not signed"), "ebefecc6101fe78c": ("yes", "a floor: one Utah customer's service exceeds 100 MW, its size redacted")}
def rd(f):
    L = open(os.path.join(O, f), encoding="utf-8").readlines(); i = next(k for k, l in enumerate(L) if l[0] != "#")
    return list(csv.DictReader(L[i:]))
st = [r for r in rd("large_load_statements.csv") if r["row_kind"] == "mw"]
pub = {r["statement_id"]: r for r in rd("large_load_public.csv") if r["row_kind"] == "mw"}
ny = rd("nyiso_load_queue.csv"); out, tot = [], []
for slug, parent, rx in P:
    mine = [r for r in st if re.search(rx, r["entity"].lower())]; p = [pub[r["event_id"]] for r in mine if r["event_id"] in pub]
    for r in sorted(p, key=lambda r: (r["event_date"], r["event_id"])):
        out.append([slug, r["parties"], r["event_date"], r["mw"], r["mw_low"], r["mw_high"], r["status"], r["stage_class"], r["document_title"], r["page"], r["source_url"], "large_load_public " + r["event_id"], "", *READ[r["event_id"].split(":")[1]]])
    n = 0
    for r in ny:
        if r["transmission_owner"] in NY.get(slug, ()) and r["status"] == "active" and r["record_type"] == "Load Interconnection":
            n += 1; out.append([slug, r["transmission_owner"], r["vintage"], r["capacity_mw"], "", "", "asked", "an active request in NYISO's load queue", "NYISO Interconnection Queue workbook", r["sheet"], r["source_url"], "nyiso_load_queue " + r["entity_id"], r["end_use_words"] or r["end_use"], "yes", "one active request on this owner's lines"])
    tot.append([slug, parent, sum(READ[r["event_id"].split(":")[1]][0] == "yes" for r in p), n, len(mine) - len(p)])
def w(f, head, rows):
    with open(os.path.join(HERE, f), "w", newline="", encoding="utf-8") as h:
        h.write("# Chain 980, Part D. Public rows only, each from the warehouse table and row named. Never add them: requests, forecasts and contracts, and one load can stand in two documents.\n")
        c = csv.writer(h, lineterminator="\n"); c.writerow(head); c.writerows(rows)
w("beyond_sec_rows.csv", "slug,utility,date,mw,mw_low,mw_high,status,stage,document,page,source_url,warehouse_row,end_use,the_parents_own_load,what_it_is".split(","), out)
w("beyond_sec_counts.csv", "slug,parent,public_statement_rows,nyiso_active_requests,internal_rows_not_shown".split(","), tot)
for t in tot: print(t)
print(len(out), "public rows;", sum(t[2] + t[3] > 0 for t in tot), "parents with a public figure;", sum(t[2] + t[3] == 0 and t[4] > 0 for t in tot), "internal only;", sum(sum(t[2:]) == 0 for t in tot), "none")
