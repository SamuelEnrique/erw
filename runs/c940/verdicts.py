"""Chain 940 (session 26008): the eye reads' verdicts, written into each draw's kept_60.csv and dropped_60.csv (columns
verdict and note), and the share right by text kind. Verdicts were made by reading each sentence whole (runs/c940/
eye*_print.out, runs/c940/show.py for a sentence the print cut); a kept row is right only when its MW, its stage class,
its service date, its load kind and its utility and state are all what the sentence says; a dropped sentence is right
when it holds no figure of load that a reader should take, or when its figure is a row from another copy of the sentence
or from chain 900's readers.
    python -I runs/c940/verdicts.py
"""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
WRONG = {  # draw -> {kept n: note}, {dropped n: note}
    "eye": ({2: "an ESA request the sentence says was approved: under agreement", 4: "a sensitivity (+1 GW of new load reduces ...)",
             7: "demand response, a resource", 14: "date of a change ('in 2025 alone')", 16: "what generation can serve",
             17: "an earlier value ('from our previously disclosed pipeline')", 19: "an earlier value ('from 1 GW+')",
             20: "a change ('+500 MW since 1Q26')", 24: "a threshold ('studies > 500MW')", 27: "an earlier value ('since Nov. 2025 (11.7 GW)')",
             28: "a figure subtracted in a footnote; another company's", 30: "in service by the sentence before ('began to provide power')",
             31: "a region's forecast peak", 34: "Oil + Gas is not data centers", 37: "a threshold ('>500MW'), and a study date",
             42: "a threshold band ('between 5 and 49 megawatts')", 45: "an earlier value", 46: "non-binding agreements: asked",
             49: "a threshold ('projects of over 25 MW')", 51: "approved contract: under agreement",
             55: "stage words of another footnote"},
            {18: "AES's 310 MW retail supply agreement for data centers missed", 22: "FirstEnergy's '3 GW of potential load' (WV) missed: a deck chain 900's reader read",
             34: "WEC's 'potential to add an incremental 2.2 GWs' missed", 36: "PSE&G's 9,400 MW inquiries, slide columns run together",
             37: "Ameren's load growth of 2.9, 5 and 6 GW by year missed", 39: "PSE&G's 9,400 MW inquiries missed"}),
    "eye2": ({1: "EV fast-charging capacity, not large load", 5: "plan load given another heading's stage ('Upside Opportunities')",
              9: "stage words of the figure before (Oracle's, not Google's)", 10: "a combined heat and power project",
              13: "service date of another clause", 15: "slide columns: load kind of another column", 20: "negotiations read as under agreement",
              22: "a system's forecast peak", 24: "date of a deal, not of service", 25: "a system's peak ('peak demand is 31 GW')",
              26: "generation projects placed in service", 29: "state from a project's name ('Ready Wyoming')", 30: "a threshold ('projects of over 25 MW')",
              31: "a system's forecast peak (slide row)", 34: "ownership of generation (Colstrip capacity)", 35: "generation additions table",
              39: "TEEEF generation units", 43: "a system's forecast peak", 44: "generation backlog", 47: "date of a plan span ('in 2025-2029')",
              52: "'Energized in 2029+' read as in service", 54: "a total of two stages (slide)", 55: "battery storage", 58: "a system's peak"},
             {35: "CMS's 'Switch ~230 MW contracted' missed (a 'Battery Park' beside it)"}),
    "eye3": ({1: "generation projects placed in service", 3: "a threshold ('500 MWs or more')", 6: "'load agreements signed': under agreement",
              10: "slide label: 'Eligible as Studied Load' read as asked", 11: "a contract submitted for approval: under agreement",
              13: "generation ownership (slide)", 15: "slide: the LOI stage printed after the next figure", 16: "the combined company's pipeline, not Dominion's",
              17: "a wind PPA", 19: "a threshold ('500 MWs or more')", 24: "a threshold ('requests of 500 MW+')", 33: "'Large Load Contracts': under agreement",
              36: "a slide template's combined-company pipeline", 38: "'signed in 2025': under agreement", 39: "'approved agreement': under agreement",
              40: "'backed by customer agreements': under agreement", 44: "generation serving data centers", 47: "plan load given another heading's stage",
              48: "the combined company's opportunity, not FPL's", 50: "slide: the LOI stage printed after the next figure",
              53: "'expect 1.5 GW to be contracted': not yet under agreement", 55: "a system's forecast peak (slide row with axis)",
              57: "slide: a project's TSA status not read with certainty", 58: "a system's projected peak (table)"},
             {9: "CMS's 'Switch ~230 MW contracted' missed", 15: "MDU's ESA increased 'from 225 MW to 350 MW': 350 missed",
              30: "Alliant's '2.1 gigawatts of contracted peak data center demand' missed", 43: "NiSource's Alphabet contract 'increasing to 300 MW' missed"}),
}
rd = lambda p: [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]
for d, (kw, dw) in WRONG.items():
    for fn, wrong in (("kept_60.csv", kw), ("dropped_60.csv", dw)):
        p = os.path.join(HERE, d, fn)
        rows = list(csv.DictReader(open(p, encoding="utf-8")))
        for r in rows:
            n = int(r["n"])
            r["verdict"], r["note"] = ("wrong", wrong[n]) if n in wrong else ("right", "")
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{d}/{fn}: {sum(r['verdict'] == 'right' for r in rows)} of {len(rows)} right")
# the share by text kind, for each draw's kept rows, from the table it was drawn from
for d, t in (("eye", "table0"), ("eye2", "table5"), ("eye3", "table6")):
    tab = {r["event_id"]: r for r in rd(os.path.join(HERE, t, "large_load_utility_filings.csv"))}
    by = {}
    for r in csv.DictReader(open(os.path.join(HERE, d, "kept_60.csv"), encoding="utf-8")):
        k = tab[r["event_id"]]["x_text"]
        by.setdefault(k, [0, 0])
        by[k][0] += r["verdict"] == "right"
        by[k][1] += 1
    print(d, "; ".join(f"{k}: {a} of {b} right" for k, (a, b) in sorted(by.items())))
