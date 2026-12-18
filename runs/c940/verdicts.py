"""Chain 940 (session 26008): the eye reads' verdicts, written into each draw's kept_60.csv and dropped_60.csv (columns
verdict and note), and the share right by text kind. Verdicts were made by reading each sentence whole (runs/c940/
eye*_print.out, runs/c940/show.py for a sentence the print cut); a kept row is right only when its MW, its stage class,
its service date, its load kind and its utility and state are all what the sentence says; a dropped sentence is right
when it holds no figure of load that a reader should take, or when its figure is a row from another copy of the sentence
or from chain 900's readers.
    python -I runs/c940/verdicts.py
"""
import csv, os, re, sys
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
    "eye4": ({1: "a region's load (ERCOT's Permian), slide", 5: "service date of another clause (the total's 'through 2030')",
              6: "a pipeline total that includes projects under agreement, read as asked", 8: "a change ('Additional 1.35 GWs ... since 1Q26')",
              9: "TEEEF generation units (first of a range)", 13: "a system's load growth forecast (EV and non-EV)",
              14: "'submitted' is Oncor's forecast data to ERCOT, not a request", 15: "a system's forecast peak (slide axis)",
              16: "'with over 2GWs under agreement' read as in study", 17: "slide: not read with certainty",
              18: "a slide template's combined-company pipeline", 21: "a demand reduction in a heat event",
              22: "stage of the next bullet ('large load studies')", 23: "kind: data centers and other large load read as not data centers",
              25: "whose: Dominion VA's own figure marked another body's (merger slide footer)", 26: "generation ownership (Colstrip)",
              27: "'load commitments signed': under agreement", 28: "stage from the sentence before; the data center is served",
              31: "slide: not read with certainty", 32: "a system's peak ('prior system peak of')", 33: "stage of the next bullet",
              36: "stage inherited from Oracle's figure; the sentence gives Google's none", 38: "stage from the sentence before",
              39: "a projected total that includes load under agreement", 43: "a pipeline total that includes signed and under construction, read as asked",
              45: "a threshold ('customers of less than 20 MW')", 47: "'reached an agreement' read as in service",
              48: "kind: data centers and other large load", 49: "nuclear output and capacity prices", 52: "'reached an agreement to serve': under agreement",
              53: "a total of stages (slide)", 56: "whose: 'PJM's ... and expect' read as another body's", 58: "kind: data centers and manufacturing"},
             {}),
    "eye5": ({4: "the combined company's development plan ('large load hubs'), a merger slide", 12: "'expected to be fully online': in service read for a future 50 MW (stage of the figure before)",
              16: "a region's load forecast (ERCOT's Permian)", 17: "a threshold ('customers with demand requirements of 100 MW or greater')",
              20: "TEEEF generation units (the extract's sentence ends before the words)", 29: "a change ('increased 137%, or 2.5 GW, since 1Q26')",
              36: "stage from the sentence before; the data center is served", 37: "a threshold ('each seeking 100 megawatts or more')",
              40: "a rule's threshold ('the one megawatt exception')", 41: "'entered into an agreement with Microsoft' read as not stated: under agreement",
              43: "stage inherited from the pipeline figure ('600 MW in our five-year plan')", 44: "a slide template's combined-company pipeline",
              49: "capacity ('supported by up to ~1 GW of existing capacity')", 56: "stage of a slide column ('Pipeline') for Google's 1 GW"},
             {55: "Black Hills' 'total data center load exceeding one gigawatt' read as a threshold"}),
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
for d, t in (("eye", "table0"), ("eye2", "table5"), ("eye3", "table6"), ("eye4", "table8"), ("eye5", "table9")):
    tab = {r["event_id"]: r for r in rd(os.path.join(HERE, t, "large_load_utility_filings.csv"))}
    by = {}
    for r in csv.DictReader(open(os.path.join(HERE, d, "kept_60.csv"), encoding="utf-8")):
        k = tab[r["event_id"]]["x_text"]
        by.setdefault(k, [0, 0])
        by[k][0] += r["verdict"] == "right"
        by[k][1] += 1
    print(d, "; ".join(f"{k}: {a} of {b} right" for k, (a, b) in sorted(by.items())))
# session 26009: a wrong kept row is either not load at all (a peak, a threshold, generation, a change, ...) or load with a
# wrong field (stage, kind, whose, date); the note says which, by these words
FIELD = re.compile(r"stage|kind:|whose|service date|date of|read as|: under agreement|state from|inherited|not yet under agreement|"
                   r"'submitted'|the sentence before|slide: the LOI|not read with certainty", re.I)
for d in WRONG:
    rows = list(csv.DictReader(open(os.path.join(HERE, d, "kept_60.csv"), encoding="utf-8")))
    nl = sum(r["verdict"] == "wrong" and not FIELD.search(r["note"]) for r in rows)
    fw = sum(r["verdict"] == "wrong" and bool(FIELD.search(r["note"])) for r in rows)
    print(f"{d}: kept rows that are load: {len(rows) - nl} of {len(rows)}; of those, every field right: {len(rows) - nl - fw}")
