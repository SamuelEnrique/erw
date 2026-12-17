"""Chain 925, Parts B and C (session 24105): the rows of large_load_utility_filings, read by code from the sentences
sec_fetch.py kept (runs/c925/extract/<slug>.jsonl and manifest.csv). No request, no model.

One row a figure: each MW or GW figure in a kept sentence whose own words say it is load (data-center or large load,
a request, a pipeline, demand, a campus), not generation, transmission, a peak or a threshold. For each:
- mw: the figure as written, GW times 1,000 (the one conversion); the figure and unit as written are kept beside it.
- stage: the filing's own words nearest the figure (in the sentence; if none, in the one or two sentences before it,
  said so), and one of four classes by a written word list: asked, in study, under agreement, in service; or blank
  ("not stated") when no word of the lists is there. "Under construction" is classed under agreement.
- the date stated for service: the first phrase after the figure that names a year ("by 2030", "beginning in late
  2027", "through 2032"), in its words, with its year; blank when none.
- utility: the operating company the sentence (or its context) names, else the parent; state: a state the sentence
  names, else the named company's or the parent's one state in EIA-861; grid: an ISO or RTO the sentence names, else
  the balancing authority EIA-861 gives the company (or the parent, when it has one).
- found again: code finds the figure as written, the stage words and the date words again in the sentence's text
  (`x_found_again` = yes, or which one it could not).
Nothing is summed: not across utilities, stages, filings or quarters (Samuel's ruling of 14 October). A parent whose
documents name no data-center or large load with a figure is one row saying so. The sentences themselves are not
written to the table (facts with a link, no quoted text); stage, measure and date words are a few words each.

    python -I runs/c925/large_load_rows.py [--dir runs/c925/extract] [--csv OUT] [--audit OUT]
"""
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import textutil  # noqa: E402

FIG = re.compile(textutil.FIG.pattern.replace(r"(MWs?|GWs?|megawatts?|gigawatts?)\b", r"(MWs?|GWs?|megawatts?|gigawatts?)(?:\b|(?=[bc]\s)|(?=\d[,;.]?\s))"), re.I)  # mend 109: "~195 MWb signed YTD"; mend 110: "~2,100 MW2, will"; not "MWa", average megawatts (PGE's "119 MWa")
assert FIG.pattern != textutil.FIG.pattern
QUAL = re.compile(r"(approximately|about|around|roughly|nearly|almost|over|more than|in excess of|up to|at least|"
                  r"exceeding|exceeded|exceeds|~|>|<|less than)\s*$", re.I)
QUAL_APART = re.compile(r"\b(approximately|about|around|roughly|nearly|almost|over|more than|in excess of|up to|at least)\s+"
                        r"(?:another|an additional|a further)\s*$", re.I)  # mend 136 (session 26023, C940-331)
NEWS_HDR = re.compile(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December) "
                      r"\d{1,2}, 20\d\d\s+[A-Z]{2}:")  # session 26023: a dated headline of a news list ("January 6, 2026 IL:")
STAGES = [  # (class, pattern); the nearest match to the figure wins
    ("in service", r"energi[sz]ed|placed in service|in service(?![- ]dates?)|currently served|currently serv(?:e|es|ing)|"
                   r"now serv(?:e|es|ing)|began (?:to )?(?:provide|providing|serve|serving|deliver\w*) (?:power|service|electricity)|already (?:connected|interconnected|energized)|existing (?:interconnected )?large load|"
                   r"(?:came|brought) online|(?:is|are|currently|now|already) online|operational|"
                   r"(?:^\s*|(?<=MW ))(?:[a-d]\s+)?online[a-d]?\b"),  # session 26023 (top_read T18: "450 MW Onlineb", CMS: the word just after the figure)
    ("under agreement", r"(?:signed|executed|contracted|definitive|binding)(?: \w+){0,3} (?:agreements?|contracts?|ESAs?|LOAs?)|"
                        r"electric service agreements?|energy (?:supply )?(?:service )?agreements?|\bE?S?S?As?\b(?=\W)|"
                        r"letters? of agreement|\bLOAs?\b|transmission security agreements?|\bTSAs?\b|development agreements?|"
                        r"construction agreements?|facilities extension agreements?|reimbursement agreements?|contracted|data cent\w* (?:supply |service )?agreements?|"
                        r"under contract|\bcommitted|under construction|agreement to serve|not yet (?:served|energized|in service)|"
                        # session 26002: "approved and moving forward" (DTE, K51), "retail supply agreement" (AES, D18)
                        r"approved and (?:in plan|moving forward)|(?:agreements?|contracts?|ESAs?) (?:\w+ ){0,3}approved|"
                        r"(?:retail|power) supply agreements?|"
                        # session 26008: eye read 3
                        r"(?:load|service|supply|customer) (?:agreements?|contracts?|commitments?) (?:\w+ ){0,2}signed|\bload commitments?\b|"
                        r"\bcommitments from customers\b|"  # session 26023 (eye7 K30, AEP)
                        r"\b(?:signed|executed)(?:\s+or\s+awarded)?\s+(?:~\s*|approximately\s+|about\s+)?[\d.,]+\+?\s*(?:GW|MW|gigawatts?|megawatts?)s?\s+of\s+(?:\w+\s+){0,2}(?:agreements?|contracts?)\b|"  # mend 117 (AES)
                        r"\bcommitments with customer protections\b|"  # session 26023 (stage_read S30, Exelon)
                        r"\breceived (?:\w+ ){0,2}approval (?:[\w,]+ ){0,8}?for the addition of (?:a )?new load\b|"  # 26023 (mend 48: Otter Tail)
                        r"\bcustomer agreements?\b|"  # session 26023 (notstated_scan N1, N2: AEP's 24 GW)
                        r"\(the [\"\u201c]?[A-Z][\w&.-]*(?: [A-Z][\w&.-]*)? (?:Contract|Agreement)[\"\u201d]?\)|"  # 26023 (N18: "(the \"Microsoft Contract\")")
                        r"under agreement|reached (?:an )?agreement|\bapproved and construction (?:started|underway|initiated)\b|entered into (?:an? |the )?(?:[\w-]+ ){0,2}agreements? with|\bsigned (?=in (?:19|20)\d\d|YTD)|"
                        r"large[- ]load contracts?|backed by (?:\w+ ){0,2}(?:agreements?|contracts?)|"
                        r"approved (?:\w+ )?(?:agreements?|contracts?)|data cent\w* contracts?|"
                        r"agreements? in (?:\w+ ){0,2}approval process|(?:have|has) contracts? with"),
    ("in study", r"stud(?:y|ies|ied)|engineering|being evaluated|under evaluation|analysis and design|cluster"),
    ("asked", r"\bprogress(?:ing)? towards? (?:(?:the )?(?:completion|execution|signing) of )?(?:\w+ )?(?:definitive )?agreements?|"  # mend 53
              r"(?<!agreement )requests?|requested|requesting|seeking|inquir\w+|pipeline|negotiat\w+|discussions|applications?|prospective|"
              # mend 127 (C940-276): a financial interest is no stage (AEP's release of 6 May 2025, "the minority interest
              # transmission transaction" the sentence before its 20 GW)
              r"(?<!minority )(?<!noncontrolling )(?<!non-controlling )(?<!equity )(?<!ownership )interest(?!\s+(?:rates?|expense|income|payments?|costs?)\b)|"
              r"potential(?! (?:power )?(?:demand|load) of)(?! to (?:\w+ )?(?:impact|affect))|"
              r"letters? of intent|\bLOIs?\b|memorand\w+ of understanding|\bMOUs?\b|(?:non-binding )?term sheets?|queue|opportunit\w+|advanced stages of planning|"
              r"eligible|submitted|non-?binding (?:\w+ ){0,2}agreements?|"
              r"proposed(?= (?:[\d.,]+\s*(?:MW|GW|megawatts?|gigawatts?)|data|campus|project|facilit|load))"),
]
STAGES = [(c, re.compile(p, re.I)) for c, p in STAGES]
STAGES[1] = ("under agreement", re.compile(STAGES[1][1].pattern.replace(r"\bE?S?S?As?\b(?=\W)|", r"\bE?SS?As?\b|"), re.I))
LOAD = re.compile(r"\bload\b|loads\b|(?<!-)\bdemand(?! response)(?!\s*-\s*side)|inquir\w*|data[- ]cent|hyperscal|customers?|requests?|pipeline|campus|facilit|(?:load|power|energy|service|electric) requirements?|"
                  r"\binterest\b|opportunit|\bprojects?\b|growth|LC&I|commercial and industrial|service provided|capacity commitment", re.I)
NOT_LOAD = re.compile(r"generat\w*|solar|wind|batter\w*|storage|nuclear|natural gas|gas[- ]fired|combined[- ]cycle|combustion|"
                      r"turbine|plant|resources?(?! to serve)|renewable|transmission capacity|transmission lines?|\bkV\b|peak(?! data[- ]cent)|"
                      r"nameplate|PPA|power purchase|capacity (?:of|from)|reactor|SMR|fuel cell|"
                      r"threshold|minimum|demand response|\bCCGTs?\b|\bRFPs?\b|requests? for proposals|backlog|"
                      r"combined heat and power|\bCHP\b|\bTEEEF\b|emergency (?:electric )?energy facilit\w*|temporary emergency|charging|"
                      r"NextEra Energy Resources|new projects placed (?:into|in) service|\bownership\b|existing capacity|\binitiative\b|\bequipment\b|supply energy|commercial operations?|demand\s*-\s*side", re.I)
THRESH_AFTER = re.compile(r"\s*(?:\(\s*(?:MW|GW)s?\s*\))?\s*(?:or|and) (?:greater|more|larger|above|higher)\b", re.I)
THRESH_BEFORE = re.compile(r"(?:demanding|exceeding|threshold of|defined as|definition of|loads? (?:over|above)|(?:greater|larger) than)\b[^.]{0,15}$", re.I)
THRESH_NOUN = re.compile(r"(?:loads?|customers?|projects?|facilit\w+|requests?|sites?)\s+(?:(?:of|over|above|at|with|using|requiring|needing)\s*)?$", re.I)
CHANGE_BEFORE = re.compile(r"(?:increase|decrease|growth|rise|reduction|addition|increased|decreased|grew|added|up|down)\s+(?:of|by)\s*"
                           r"(?:approximately|about|over|more than|nearly|~)?\s*$", re.I)
DATE = re.compile(r"\b(by|beginning in|beginning|starting in|starting|begin in|in|through|targeted (?:for|in)|expected (?:in|by)|"
                  r"as early as|online (?:in|by)|in-service dates? (?:of|in)|by the end of|before)\s+"
                  r"((?:(?:early|mid|late|the end of|year-end|fall|spring|summer|winter|the first half of|the second half of|"
                  r"first half of|second half of|the (?:first|second|third|fourth) quarter of|(?:first|second|third|fourth) quarter of)[- ]|Q[1-4] )?"
                  r"((?:19|20)\d\d))\b", re.I)
OTHER = re.compile(r"(?:\b(?:PJM|ERCOT|MISO|SPP|CAISO|NYISO|ISO-NE|EPRI|EIA|DOE|NERC|FERC|LBNL|Berkeley Lab|McKinsey|Goldman|BloombergNEF|analysts?|the industry|industry)"
                   r"(?:'s)?\s+(?:[\w-]+\s+){0,3}?(?:forecast|project|estimat|expect|report|predict|anticipat)\w*|according to|nationwide|nationally|"
                   r"across the (?:country|United States|U\.S\.)|in the United States|U\.S\. data cent|"
                   r"the combined company|Combining the coast\s*-\s*to\s*-\s*coast|NextEra Energy \+ Dominion)", re.I)
YEARF = re.compile(r"\b((?:20)\d\d)F\b")
# session 26023 (mend 116): a chart legend naming two parents' companies together, the merger slide's
COMBINED_LEGEND = re.compile(r"\bNextEra Energy Resources\s+Dominion VA\s+FPL\b")
CLAUSE_END = re.compile("[;\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023]|\\.(?=\\s+[A-Z])")


def clause_of(s, a, b):
    """Session 26023 (mend 46): the figure's own clause, as whose_of reads it."""
    ends = [m.end() for m in CLAUSE_END.finditer(s, max(0, a - 600), a)]
    lo = max([a - 200, 0] + ends[-1:])
    while ends and ends[-1] == lo and re.match(r"\s*Includ(?:es|ing)\b", s[lo:a]):
        ends.pop()
        lo = max([a - 600, 0] + ends[-1:])
    m = CLAUSE_END.search(s, b, min(len(s), b + 200))
    return s[lo:m.start() if m else min(len(s), b + 200)]


def whose_of(s, a, b):
    """Session 26023 (mend 45): another body's words count only within the figure's own clause."""
    ends = [m.end() for m in CLAUSE_END.finditer(s, max(0, a - 600), a)]
    lo = max([a - 200, 0] + ends[-1:])
    while ends and ends[-1] == lo and re.match(r"\s*Includ(?:es|ing)\b", s[lo:a]):
        ends.pop()  # a sub-item ("Includes 24 GW demand in the Permian Basin") is read with the clause above it
        lo = max([a - 600, 0] + ends[-1:])
    m = CLAUSE_END.search(s, b, min(len(s), b + 200))
    hi = m.start() if m else min(len(s), b + 200)
    o = OTHER.search(s[lo:hi])
    return ("another body's, by the sentence: " + o.group(0)[:60]) if o else "the company's"
ISO = [("PJM", r"\bPJM\b"), ("ERCOT", r"\bERCOT\b"), ("MISO", r"\bMISO\b"), ("SPP", r"\bSPP\b|Southwest Power Pool"),
       ("CAISO", r"\bCAISO\b|California ISO"), ("NYISO", r"\bNYISO\b"), ("ISO-NE", r"ISO[- ]NE\b|ISO New England")]
STATES = {"Alabama": "AL", "Arizona": "AZ", "Arkansas": "AR", "California": "CA", "Colorado": "CO", "Connecticut": "CT",
          "Delaware": "DE", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN",
          "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
          "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO", "Montana": "MT",
          "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
          "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA",
          "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT",
          "Vermont": "VT", "Virginia": "VA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"}
# session 26023 (mend 95): Washington the state, not Port Washington, Washington Parish or County, or Washington, D.C.
WA_NAME = re.compile(r"(?<!Port )(?<!George )(?<!Mount )\bWashington\b(?!\s+(?:Parish|County|Post|Gas|Water|Street|Avenue)\b|,?\s*D\.?\s?C\b)")
# the names a filing uses for an operating company, beside EIA-861's (utility number -> words); written by hand
ALIASES = {"4110": ["ComEd", "Commonwealth Edison"], "14940": ["PECO"], "1167": ["BGE", "Baltimore Gas and Electric"],
           "15270": ["Pepco", "Potomac Electric Power"], "5027": ["Delmarva", "DPL"], "963": ["ACE", "Atlantic City Electric"],
           "7140": ["Georgia Power"], "195": ["Alabama Power"], "12686": ["Mississippi Power"],
           "14006": ["AEP Ohio", "Ohio Power", "OPCo"], "733": ["Appalachian Power", "APCo"], "9324": ["Indiana Michigan Power", "I&M"],
           "15474": ["Public Service Company of Oklahoma", "PSO"], "17698": ["SWEPCO", "SWEPCo", "Southwestern Electric Power"],
           "22053": ["Kentucky Power", "KPCo"], "19876": ["Dominion Energy Virginia", "Dominion VA", "Virginia Power", "Virginia Electric and Power"],
           "17539": ["Dominion Energy South Carolina", "DESC"], "6452": ["FPL", "Florida Power & Light"],
           "5416": ["Duke Energy Carolinas"], "3046": ["Duke Energy Progress"], "6455": ["Duke Energy Florida"],
           "15470": ["Duke Energy Indiana"], "3542": ["Duke Energy Ohio"], "19446": ["Duke Energy Kentucky"],
           "17609": ["SCE", "Southern California Edison"], "14328": ["Pacific Gas and Electric", "PG&E"],
           "11241": ["Entergy Louisiana"], "814": ["Entergy Arkansas"], "55937": ["Entergy Texas"], "12685": ["Entergy Mississippi"],
           "13478": ["Entergy New Orleans"], "14354": ["PacifiCorp", "Rocky Mountain Power", "Pacific Power"],
           "12341": ["MidAmerican"], "13407": ["Nevada Power"], "17166": ["Sierra Pacific"],
           "13781": ["NSP-Minnesota", "Northern States Power Company, a Minnesota"], "15466": ["PSCo", "Public Service Company of Colorado"],
           "17718": ["SPS", "Southwestern Public Service"], "13780": ["NSP-Wisconsin"],
           "10000": ["Evergy Metro", "Evergy Missouri Metro", "Evergy Kansas Metro"], "22500": ["Evergy Kansas Central"],
           "12698": ["Evergy Missouri West"], "20847": ["We Energies", "Wisconsin Electric"], "20860": ["WPS", "Wisconsin Public Service"],
           "54913": ["NSTAR Electric"], "4176": ["CL&P", "Connecticut Light and Power"], "15472": ["PSNH", "Public Service Company of New Hampshire"],
           "13756": ["NIPSCO", "Northern Indiana Public Service"], "13511": ["NYSEG"], "16183": ["RG&E"], "3266": ["CMP", "Central Maine Power"],
           "19497": ["United Illuminating"], "803": ["APS", "Arizona Public Service"], "56697": ["Ameren Illinois"], "19436": ["Ameren Missouri", "Union Electric"],
           "14063": ["OG&E", "Oklahoma Gas and Electric"], "66101": ["FirstEnergy Pennsylvania", "FE PA", "Penn Power", "Met-Ed", "Penelec", "West Penn"],
           "13998": ["Ohio Edison"], "9726": ["JCP&L", "Jersey Central"], "3755": ["CEI", "Cleveland Electric"], "12796": ["Mon Power", "Monongahela Power"],
           "18997": ["Toledo Edison"], "15263": ["Potomac Edison"], "5109": ["DTE Electric"], "15477": ["PSE&G", "Public Service Electric and Gas"],
           "4254": ["Consumers Energy", "Consumers"], "14715": ["PPL Electric"], "10171": ["Kentucky Utilities", "KU"], "11249": ["LG&E", "Louisville Gas and Electric"],
           "13214": ["Rhode Island Energy", "Narragansett"], "9417": ["IPL", "Interstate Power and Light"], "20856": ["WPL", "Wisconsin Power and Light"],
           "9191": ["Idaho Power"], "15473": ["PNM", "Public Service Company of New Mexico"], "20169": ["Avista"], "24211": ["TEP", "Tucson Electric"],
           "3265": ["Cleco Power"], "5701": ["El Paso Electric", "EPE"], "12647": ["Minnesota Power"], "19547": ["Hawaiian Electric"],
           "14232": ["Otter Tail Power"], "17633": ["SIGECO", "Southern Indiana Gas"], "16609": ["SDG&E", "San Diego Gas"],
           "12199": ["Montana-Dakota"], "11479": ["MGE", "Madison Gas and Electric"], "3461": ["Cheyenne Light", "Wyoming Electric"], "19545": ["Black Hills Power", "South Dakota Electric"],  # mend 88: Black Hills's names
           "18454": ["Tampa Electric"], "4922": ["AES Ohio", "Dayton Power"], "9273": ["AES Indiana", "Indianapolis Power"],
           "15500": ["Puget Sound Energy", "PSE"], "15248": ["PGE", "Portland General"], "12825": ["NorthWestern"], "4226": ["CECONY", "Con Edison of New York"],
           "13573": ["Niagara Mohawk"], "11804": ["Massachusetts Electric"]}
# operating companies with no EIA-861 retail sales (Texas's wires utilities), named in their parents' filings
TEXAS = {"centerpoint": ("CenterPoint Houston Electric", ["Houston Electric", "CenterPoint Houston"], "TX", "ERCOT"),
         "sempra": ("Oncor Electric Delivery", ["Oncor"], "TX", "ERCOT"),
         "aep": ("AEP Texas", ["AEP Texas"], "TX", "ERCOT"),
         "txnm": ("Texas-New Mexico Power", ["TNMP", "Texas-New Mexico Power"], "TX", "ERCOT")}


def read_csv(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]


_FILERS = {}


def filers():
    """{CIK: name} of the operating companies that file apart from their parent (runs/c925/registrants.csv)."""
    if not _FILERS:
        _FILERS.update({r["cik"]: r["name"] for r in read_csv(os.path.join(HERE, "registrants.csv"))})
    return _FILERS


def companies():
    """slug -> [(name, [aliases], states, bas, utility_number)] from parents.csv and utility_list.csv / EIA-861."""
    par = read_csv(os.path.join(HERE, "parents.csv"))
    ul = {r["slug"]: r for r in read_csv(os.path.join(ROOT, "docs", "state", "c925", "utility_list.csv"))}
    ops = {}
    op_states = {r["eia_utility_number"]: ([x for x in r["states"].split(";") if x], [x for x in r["balancing_authorities"].split(";") if x])
                 for r in read_csv(os.path.join(ROOT, "docs", "state", "c925", "operating_companies.csv"))}
    for r in par:
        if not r["slug"]:
            continue
        st, ba = op_states.get(r["eia_utility_number"], ([], []))
        ops.setdefault(r["slug"], []).append((r["eia_name"], ALIASES.get(r["eia_utility_number"], []), st, ba, r["eia_utility_number"]))
    for slug, (name, al, st, grid) in TEXAS.items():
        ops.setdefault(slug, []).append((name, al, [st], [grid], ""))
    return ops, ul, {r["slug"]: r for r in par if r["slug"]}


def segments(s, figs, i):
    """The text a figure owns: after it up to the next figure, and before it back to the one before (200 characters
    at most each way)."""
    m = figs[i]
    after = s[m.end(): figs[i + 1].start() if i + 1 < len(figs) else len(s)][:200]
    b0 = figs[i - 1].end() if i > 0 else 0
    before = s[b0: m.start()][-200:]
    # session 26005: a footnote's marker ends the figure's words ("... ERCOT system (9) Refers to capital investment
    # opportunities", CenterPoint's endnotes): the next note is not this figure's
    fa = FOOTNOTE.search(after)
    if fa:
        after = after[:fa.start()]
    fb = list(FOOTNOTE.finditer(before))
    if fb:
        before = before[fb[-1].start():]
    return before, after


FOOTNOTE = re.compile(r"\s\(\d{1,2}\)\s+(?=(?:Refers|Represents|Based|Source|Includes|Excludes|Reflects|Assumes|As of|Related)\b)")


NONDC = re.compile(r"non-?\s?data[- ]?cent\w*|oil\s*(?:\+|&|and)\s*gas|other than data|other large[- ]loads?|other industrial|industrial sectors|"  # session 26023 (mend 72): not a bare "industrial load"
                   r"crypto\w*|bitcoin|mining|manufactur\w*|hydrogen|\bLNG\b|oil and gas|semiconductor|electrification", re.I)
DC = re.compile(r"(?<!non-)(?<!non )data[- ]?cent\w*|hyperscal\w*|\bAI\b|artificial intelligence|colocation", re.I)


def load_kind(before, after, s, ctx):
    """Which load the figure is, by its own words: the words after it first (100 characters), then before it, then the
    sentence. Other load is looked for before data centers, so 'non-data center customers' is not read as data centers."""
    lab = re.search(r"(" + NONDC.pattern + r"|utility\s*(?:\+|&|and)\s*government)[\s~+>]*$", before[-30:], re.I)  # session 26023 (mend 67)
    if not lab and REQ_TABLE.search(s):  # session 26023 (mend 76): "Utility + Government 93 3 GW", a row of "Active Requests Load"
        lab = re.search(r"(" + NONDC.pattern + r"|utility\s*(?:\+|&|and)\s*government|\bOther)\s+(?!(?:19|20)\d\d\b)\d{1,4}\s+$", before[-34:], re.I)  # mend 98: "Other"
    if lab:  # a slide label of other load right before the figure is its own, before the words after it
        return f"not data centers (the label right before it: {lab.group(1)})"
    glab = re.search(r"\b(government|utility|crypto\w*|oil\s*(?:\+|&|and)\s*gas|other large[- ]loads?)\s*:\s*\d[\d,]*\s+requests?\s+totaling(?:\s+to)?\s*[~]?$",
                     before[-60:], re.I)  # session 26023 (mend 73): "Government: 4 requests totaling to"
    if glab:
        return f"not data centers (the label right before it: {glab.group(1)})"
    dlab = re.search(r"(?<!non-)(?<!non )\b(data\s?cen\s?ters?(?:\s*/\s*IT)?)\s+(?:\d{1,4}\s+)?[~]?$", before[-30:], re.I)
    if dlab:  # session 26023 (mend 69): a data center label right before the figure, with the row's count between
        return f"data centers (the label right before it: {dlab.group(1)})"
    for side, t in (("after", after[:100]), ("before", before[-100:])):
        t = re.sub(r"\bexclud(?:es|ing)\s+(?:other large[- ]loads?|other load)", " ", t, flags=re.I)  # session 26023 (mend 44)
        if side == "after":  # session 26023 (mend 83): "Oil + Gas 114 4 GW" after the figure is the next row of a table
            t = re.sub(r"(?:Data\s?Cen\s?ter\s*/\s*IT|Oil\s*(?:\+|&|and)\s*Gas|Utility\s*(?:\+|&|and)\s*Government|Manufacturing|Crypto\w*)"
                       r"\s+(?!(?:19|20)\d\d\b)\d{1,4}\s*(?:\d[\d,.]*\s*(?:GW|MW)s?\b|$)", " ", t, flags=re.I)
        if side == "after":  # mend 108: "~95GWs in large load studies Cumulative Data Center Demand"
            ll = re.match(r"\s*\+?\s*(?:(?:of|in|for|additional|incremental|new|total|the)\s+){0,4}large[- ]loads?\b", t, re.I)
            d0 = DC.search(t)
            if ll and d0 and d0.start() > ll.end() + 40:
                t = t[:ll.end() + 40]
        nd, dc = NONDC.search(t), DC.search(t)
        ind = list(re.finditer(r"\bindustrial (?:load|customers|growth)", t, re.I))  # session 26023 (mend 72)
        if dc and ind:
            if side == "before" and max(x.start() for x in DC.finditer(t)) > ind[-1].end():
                return f"data centers (the words {side} it, nearest)"
            return f"data centers and other load (the words {side} it)"
        if side == "before" and nd and dc and not nd.group(0).lower().startswith("non"):
            if max(m.start() for m in DC.finditer(t)) > max(m.end() for m in NONDC.finditer(t)):
                return f"data centers (the words {side} it, nearest)"  # session 26023 (mend 44): Pinnacle's 640 MW
        if nd and dc and not nd.group(0).lower().startswith("non"):  # session 26008
            return f"data centers and other load (the words {side} it)"
        if NONDC.search(t):
            return f"not data centers (the words {side} it: {NONDC.search(t).group(0)})"
        if DC.search(t):
            return f"data centers (the words {side} it)"
    if DC.search(s):
        return "large load; the sentence names data centers"
    if DC.search(ctx):  # session 26023 (mend 89): the label says where data centers are named
        return "large load; the text read before it names data centers"
    if NONDC.search(ctx):  # mend 112: "potential customer interest from this industry", cryptocurrency mining before it
        return f"not data centers (the text read before it: {NONDC.search(ctx).group(0)})"
    return "large load; data centers not named in the sentence or the text read before it"


NEG = re.compile(r"(?:\b(?:without|absent|lacking|not (?:yet )?(?:have |under |in )?)\s*(?:any |a |an )?|\bnon-?\s*)$", re.I)
# session 26002 (Samuel's ruling on AEP's Piketon campus, 10-Q of 28 October 2026): agreements to build transmission
# lines are not agreements for service; their words are not the load's stage
FOR_LINES = re.compile(r"^[^.;]{0,80}?\btransmission lines?\b", re.I)


FUTURE = re.compile(r"\b(?:expected to|scheduled to|planned to|plans? to|will|to be|anticipated to|intends? to)\s+(?:\w+\s+){0,2}?(?:be\s+)?(?:\w+\s+)?$", re.I)


_FILED = [0]  # the year of the filing being read (set by rows_of), for words of service dated after it


def negated(text, mm):
    """'requests without signed agreements': stage words the sentence denies are not the figure's stage; nor are words of
    service in the future ('expected to be operational')."""
    pre = text[max(0, mm.start() - 30):mm.start()]
    if STAGES[1][1].fullmatch(mm.group(0)) and FOR_LINES.search(text[mm.end():]):
        return True
    fy = re.match(r"\s+(by|in)\s+(?:YE\s*)?((?:19|20)\d\d)(\+)?", text[mm.end():mm.end() + 20], re.I)
    if STAGES[0][1].fullmatch(mm.group(0)) and fy and (fy.group(1).lower() == "by" or fy.group(3) or int(fy.group(2)) > _FILED[0]):
        return True  # session 26007: "~5GWs Energized by 2029" is not in service yet
    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\b(?:to be|expect(?:ed|s)? to)\s+$", pre, re.I):
        return True  # session 26008
    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\bsubject to\b[^.;]{0,80}?\b(?:the )?(?:execution|negotiation|signing) of\s+(?:\w+\s+){0,2}$",
                                                         text[max(0, mm.start() - 120):mm.start()], re.I):
        return True  # session 26015: "subject to ... the execution of definitive agreements" (Avista)
    if STAGES[1][1].fullmatch(mm.group(0)) and re.search(r"\b(?:progress(?:ing)?|work(?:ing)?|mov(?:e|es|ing)|steps?) towards?\s+"
                                                         r"(?:(?:the\s+)?(?:completion|execution|signing) of\s+)?(?:\w+\s+)?$",
                                                         text[max(0, mm.start() - 70):mm.start()], re.I):
        return True  # session 26023 (eye7 K41): "progress toward definitive agreements" (Black Hills)
    if re.match(r"opportunit", mm.group(0), re.I) and re.match(r"\s+(?:with|based on)\b", text[mm.end():mm.end() + 12], re.I):
        return True  # session 26023 (top_read T6, T32): "growth opportunities with a total of 7.6 GW ... secured under ESAs"
    if re.fullmatch(r"stud(?:y|ies|ied)", mm.group(0), re.I) and re.match(r"\s+Load\s*:", text[mm.end():mm.end() + 10]):
        return True  # session 26023 (T53): "Study Load: 75 MW" labels a size (NorthWestern)
    if re.fullmatch(r"stud(?:y|ies|ied)", mm.group(0), re.I) and re.search(r"\bbase(?: load)? or\s+$", pre, re.I):
        return True  # session 26023 (stage_read S1): "eligible as base load or studied load" is a class, not a study
    if re.search(r"\bnot (?:yet )?been (?:secured|signed|executed|contracted|covered)\s+(?:through|under|by|with|in)\s+(?:any |an? |the )?$",
                 text[max(0, mm.start() - 50):mm.start()], re.I):
        return True  # mend 111: "1.2 gigawatts of demand that has not been secured through electric service agreements"
    return bool(NEG.search(pre)) or (bool(FUTURE.search(pre)) and bool(STAGES[0][1].fullmatch(mm.group(0))))


SEP = re.compile(r",|;|\band\b|\bincluding\b|\bwith\b|\bwhile\b|\bwhereas\b", re.I)


def fig_bullets(s):
    """session 26009: where a slide's bullet begins another figure's item (a number first, a MW or GW figure in it)."""
    out = []
    bs = list(re.finditer("(?:" + BULLET.pattern + ")", s))
    for k, b in enumerate(bs):
        end = bs[k + 1].start() if k + 1 < len(bs) else min(len(s), b.end() + 200)
        if re.match(r"\s*[\d~+$]", s[b.end():]) and FIG.search(s[b.end():end]):
            out.append(b.start())
    return out


BULLET_SYM = re.compile("[\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023]")  # session 26015


def other_bullets(text):
    """mend 129 (C940-277): how many bullet marks text, from a figure on, passes that begin another statement; a bullet that
    begins with a field's label ("\u25aa Agreement Status: Letter of Intent", NorthWestern's cards) is the same item."""
    return sum(1 for m in BULLET_SYM.finditer(text) if not re.match(r"\s*[A-Z][\w/&-]*(?: [\w/&-]+){0,3}:", text[m.end():]))


def in_fig_bullet(s, end, fb):
    """Whether the text ending at end sits in a bullet item that begins with a MW or GW figure (session 26015)."""
    bs = [b for b in fb if b < end]
    return bool(bs) and not BULLET_SYM.search(s, max(bs) + 1, end)


REQ_TABLE = re.compile(r"\bActive\s+R\s?equests\s+Load\b")  # session 26023 (mend 76): Oncor's table heading
REQ_ROW = re.compile(r"(?:Data\s?Cen\s?ter\s*/\s*IT|Oil\s*\+\s*Gas|Utility\s*\+\s*Government|Manufacturing|Other)\s+(?!(?:19|20)\d\d\b)\d{1,4}\s+$")


def stage_of(before, after, s, ctx, pos=None, others=(), prev_fig=False, next_fig=False, inherit=None, exclude=()):
    """The stage words that belong to the figure: the closer of the first after it and the last before it, both inside
    its own segment (after it on a tie); else the nearest in the sentence; else the last in the sentences before it."""
    # words between two figures: the earlier figure's up to the last separator, the later one's after it
    # ("11.4 GW under signed ESAs and 8.5 GW", "10 GW of already energized load, and 21 GW", "in 2027, with signed ESAs for 400 MW")
    pv = re.search(r"((?:\d[\d.,]*\s*(?:GW|MW)s?\s+)*)$", s[:pos]) if pos is not None else None  # session 26023 (mend 74): values, then their labels in order
    nx = re.match(r"\d[\d.,]*\s*(?:GW|MW)s?((?:\s+\d[\d.,]*\s*(?:GW|MW)s?)*)\s+((?:(?:Studied Load|Energized)\b\s*)+)", s[pos:]) if pos is not None else None
    if nx:
        k0 = len(re.findall(r"\d[\d.,]*\s*(?:GW|MW)", pv.group(1))) if pv else 0
        labs = re.findall(r"Studied Load|Energized", nx.group(2))
        n = k0 + 1 + len(re.findall(r"\d[\d.,]*\s*(?:GW|MW)", nx.group(1)))
        if n >= 2 and len(labs) == n:
            lab = labs[k0]
            return ("in study" if lab == "Studied Load" else "in service"), lab, "the chart's label in its place"
    if "under agreement" not in exclude:  # session 26023 (mend 84): "executed 1 GW agreement with Google"
        ex = re.search(r"\b(executed|signed)\s+(?:an?\s+)?(?:~\s*|approximately\s+|about\s+)?$", before, re.I)
        ag = re.match(r"\s*(?:\(\s*(?:GW|MW)s?\s*\)\s*)?(?:(?:data[- ]center|electric service|energy|power|customer)\s+)?(agreements?|contracts?|ESAs?)\b", after, re.I)
        if ex and ag:
            lit = ag.group(1)
            if pos is not None:  # the words as written, figure included, so they can be found again in the sentence
                a1 = s.find(after, pos)
                span = s[pos - (len(before) - ex.start()):a1 + ag.end()] if a1 >= 0 else ""
                if span.startswith(ex.group(1)) and span.endswith(ag.group(1)):
                    lit = span
            return "under agreement", lit, "the sentence"
    lr = re.match(r"\s*((?:(?:Studied Load|Energized)\b\s*){2,})", before)
    if lr and pos is not None and re.search(r"\d[\d.,]*\s*(?:GW|MW)s?\s*$", s[:pos - len(before)]):
        before = before[lr.end():]  # the labels of the values before them, used there: not this figure's
    fb = fig_bullets(s)  # session 26009
    a0 = s.find(after, pos or 0) if after else -1
    cuts = [b - a0 for b in fb if a0 >= 0 and a0 <= b < a0 + len(after)]
    if cuts:
        after = after[:min(cuts)]
    cut_a = [mm.start() for mm in SEP.finditer(after)] if next_fig else []
    cut_b = [mm.end() for mm in SEP.finditer(before)] if prev_fig else []
    aft = [(mm.start(), cls, mm.group(0)) for cls, p in STAGES if cls not in exclude for mm in p.finditer(after) if not negated(after, mm)
           and not (cut_a and mm.start() >= cut_a[-1])
           and other_bullets(after[:mm.start()]) < 2]  # mend 129: not words two bullets on ("26 GW by 2040 ... \u2022 Home to robust data center pipeline")
    bef = [(len(before) - mm.end(), cls, mm.group(0)) for cls, p in STAGES if cls not in exclude for mm in p.finditer(before) if not negated(before, mm)
           and not (cut_b and mm.start() < cut_b[-1]) and not (prev_fig and not cut_b)]
    a, b = (min(aft) if aft else None), (min(bef) if bef else None)
    if a or b:
        h = a if (a and (not b or a[0] <= b[0])) else b
        if a and b and h is a and BULLET_SYM.search(after[:a[0]]) and not BULLET_SYM.search(before[len(before) - b[0]:]):
            h = b  # session 26023 (eye8 K45): the stage of the figure's own bullet, not the next bullet's
        elif a and b and h is b and BULLET_SYM.search(before[len(before) - b[0]:]) and not BULLET_SYM.search(after[:a[0]]):
            h = a  # session 26023 (eye9 K19, K33): the stage of the figure's own bullet, not the bullet's before it
        return h[1], h[2], "the sentence"
    tail = before[cut_b[-1]:] if cut_b else before
    if pos is not None and REQ_ROW.search(s[:pos]) and REQ_TABLE.search(s[:pos]) and "asked" not in exclude:
        return "asked", REQ_TABLE.search(s[:pos]).group(0), "the table's heading"  # session 26023 (mend 76): a row of the table
    if inherit and inherit[0] != "not stated" and inherit[2] != "the chart's label in its place" and not (pos is not None and BULLET_SYM.search(before) and in_fig_bullet(s, pos - len(before), fb)) and \
            not re.search(r"\b(?:load|demand)\b[^.;]{0,40}\b(?:is|are|will|expected)\b", tail, re.I) and \
            not (inherit[0] == "in service" and re.match(r"\s*(?:[\w-]+\s+){0,3}?(?:expected|scheduled|planned|anticipated|will)\b", after, re.I)):  # 26008, 26010  # "175 MW ... with growth of up to 1,100 MW": the figure before it's stage
        return inherit[0], inherit[1], ("the sentence before" if inherit[2] == "the sentence before" else "the figure before it")
    hits = [(mm.start(), cls, mm.group(0)) for cls, p in STAGES if cls not in exclude for mm in p.finditer(s) if not negated(s, mm)
            # session 24113: stage words nearer another figure of the sentence are that figure's, not this one's
            and (pos is None or all(abs(mm.start() - pos) < abs(mm.start() - o)
                                  or any(min(mm.start(), o) < f < max(mm.start(), o) for f in fb) for o in others))  # session 26013
            and not (pos is not None and cut_b and mm.start() < pos - len(before) + cut_b[-1])  # session 26010
            and not (pos is not None and mm.start() > pos and other_bullets(s[pos:mm.start()]) >= 2)  # mend 129
            and (pos is None or (abs(mm.start() - pos) <= 250  # session 26002; and not across a footnote's marker (26005)
                                 and not any(min(mm.start(), pos) < f.start() < max(mm.start(), pos) for f in FOOTNOTE.finditer(s))
                                 and not any(min(mm.start(), pos) < f < max(mm.start(), pos) for f in fb)))]  # session 26009
    used = [(vm.start(2), vm.end(2)) for vm in re.finditer(r"((?:\d[\d.,]*\s*(?:GW|MW)s?\s+){2,})((?:(?:Studied Load|Energized)\b\s*){2,})", s)
            if len(re.findall(r"\d[\d.,]*\s*(?:GW|MW)", vm.group(1))) == len(re.findall(r"Studied Load|Energized", vm.group(2)))]
    hits = [h for h in hits if not any(u0 <= h[0] < u1 for u0, u1 in used)]  # mend 74: labels a chart's values have taken
    if hits:
        h = min(hits, key=lambda h: abs(h[0] - pos)) if pos is not None else min(hits)  # the nearest
        return h[1], h[2], "the sentence"
    hits = [(mm.end(), cls, mm.group(0)) for cls, p in STAGES if cls not in exclude for mm in p.finditer(ctx) if not negated(ctx, mm)]
    if hits:
        h = max(hits)
        return h[1], h[2], "the sentence before"
    return "not stated", "", ""


def measure_words(before, after):
    """A few words beside the figure that say what it measures: after it when they begin with "of", else the last words
    before it, else the first after it."""
    m = re.match(r"\s*(?:\(\s*(?:MW|GW)s?\s*\))?\s*of\s+((?:[\w&'-]+ ?){1,8})", after)
    if m:
        return m.group(1).strip(), "after"
    bw = re.findall(r"[A-Za-z&'-]+", before)[-8:]
    if bw:
        return " ".join(bw), "before"
    return " ".join(re.findall(r"[A-Za-z&'-]+", after)[:8]), "after, not of"


THRESH_GT = re.compile(r"(?:stud(?:y|ies)|loads?|customers?|requests?|projects?|sites?|facilit\w+|cent(?:er|re)s?)\s*(?:>|>=|\u2265)\s*$", re.I)  # 26015: "data centers > 100 MW"
THRESH_BAND = re.compile(r"\bbetween\s+[\d.,]+\s*(?:MWs?|GWs?|megawatts?|gigawatts?)?\s*(?:and|to|-)\s*$", re.I)
# "from 1 GW+", "from our previously disclosed pipeline of more than 1 GW"; not "from data centers and approximately 19 GW"
EARLIER_FROM = re.compile(r"\bfrom\s+(?:(?:our|the|its|a)\s+(?:previously\s+\w+\s+)?(?:[\w&-]+\s+){0,2}of\s+)?"
                          r"(?:more than|over|approximately|about|nearly|~)?\s*$", re.I)
THRESH_PAREN = re.compile(r"(?:customers?|loads?|stud(?:y|ies)|facilit\w+|users?|rates?|tariffs?|class|projects?)\s*\(\s*(?:>|>=|\u2265|over|above)?\s*$", re.I)
THRESH_WORD = re.compile(r"\bthreshold\b[^.;]{0,60}$|\bmaximum (?:monthly )?(?:demand|load) (?:of|above|over)\s*$|"
                         r"customers? with (?:a )?(?:peak |maximum )?(?:demand|loads?) (?:of|over|above|greater than|exceeding)\s*$", re.I)
THRESH_PLUS = re.compile(r"\s*\+\s*\)?\s*(?:large[- ])?(?:loads?|customers?|users?|facilities)\b", re.I)
PER = re.compile(r"\b(?:for each|for every|per)\s*(?:~\s*)?$", re.I)
RESOURCE_NOUN = re.compile(r"(?:generat\w*|solar|wind|batter\w*|storage|nuclear|gas|turbines?|CCGTs?)\s+(?:[\w-]+\s+)?"
                           r"(?:projects?|facilit\w*|plants?)\b", re.I)
LESS = re.compile(r"\bless\s+(?:approximately\s+|about\s+|~\s*)?$", re.I)
PEAK = re.compile(r"\bpeak (?:system )?(?:load|demand)\s*(?:(?:is|was)\s+)?(?:(?:to reach|of|reached|reaching|at|to)\s*)?"
                  r"(?:approximately|about|nearly|over|more than|~)?\s*$", re.I)
PEAK_AFTER = re.compile(r"\s*(?:[-\d.,\s~]*\s)?(?:\S+\s+){0,2}?(?:Current |Forecasted |Projected )?Peak (?:Load|Demand)\b")
PEAK2 = re.compile(r"\b(?:system|record|all-time|summer|winter) peak(?: (?:load|demand))?\s*(?:(?:is|was)|(?:(?:is|was)\s+)?(?:of|at|to|reached))\s*"
                   r"(?:approximately|about|nearly|over|more than|~)?\s*$", re.I)
RUN_GAP = re.compile(r"[\s~\'E\d]{0,16}")  # between two figures of one slide row: years, "E", "~"
EXTRA_LARGE = re.compile(r"(?:projects?|customers?|users?|loads?|facilit\w+) of (?:over|above|more than|greater than)\s*$", re.I)
SENSITIVITY = re.compile(r"^\s*(?:=|(?:\(\s*(?:MW|GW)s?\s*\)\s*)?of (?:new |incremental |additional )?(?:data center )?load "
                         r"(?:reduces|provides|would|could|lowers|drives|equals|creates))", re.I)
REACH = re.compile(r"(?:capable of|able to|sufficient to|enough to)\s+(?:support|serv)\w*\s+(?:about|approximately|up to|~)?\s*$", re.I)
GROWTH_OF = re.compile(r"\b(?:load|demand|sales) growth of\s*(?:approximately|about|~|over|more than|nearly|up to)?\s*$", re.I)
ADD_BEFORE = re.compile(r"\b(?:to add|adding|add|adds|will add|would add)\s+(?:an?\s+)?(?:incremental|additional)?\s*"
                        r"(?:up to\s+|approximately\s+|about\s+|over\s+)?$", re.I)
RANGE_LOW = re.compile(r"(?<![\d.,])(\d+(?:\.\d+)?)\s*[-\u2013]\s*~?$")


UNDER_AGREEMENT = re.compile(r"\s*under\s+(?:Electric Service Agreements?|(?:Construction|Substation Engineering) Letters? of "
                             r"Authorization)")  # session 26023 (mend 64)


def is_load(words, before, after, prev=False):
    """Is the figure load? Not when it is a threshold ("75 MW or greater", "demanding over 20 MW") or a change from an
    earlier figure ("an increase of 1 GW"); else by the words beside it: after it when they begin with "of", else the
    first six words after and the last twelve before; else any load word in its own segment with no other word."""
    # session 26002: "studies >500MW" (K24, K37), "loads between 5 and 49 megawatts" (K42)
    # session 26004: "large load customers (30+ GW)", "Large load studies (>500 MW)", "50 MW+ loads", "Lowers the threshold
    # for large load tariffs to customers with 25 MW", "a maximum monthly demand of 100 MW"
    if THRESH_GT.search(before) or THRESH_BAND.search(before) or THRESH_PAREN.search(before) or THRESH_WORD.search(before) \
            or THRESH_PLUS.match(after) or (EXTRA_LARGE.search(before) and re.match(r"\s*[.)]?\s*$", after)) \
            or (re.match(r"\s*\+", after) and re.search(r"(?:requests?|stud(?:y|ies)|customers?|loads?) of\s*$", before, re.I)
                and not re.search(r"\badditional\s+(?:large[- ])?(?:load\s+)?requests?\s+of\s*$", before, re.I)):  # mend 81
        # session 26007: "future extra-large projects of over 25 MW." (APS, eye2 K30)
        return False, "a threshold, not load"
    if re.match(r"\s*of\s+(?:power|load|demand|capacity)\s+(?:or|and)\s+(?:greater|more|larger|above|higher)\b", after, re.I):
        return False, "a threshold, not load"  # session 26023 (mend 118): "requesting 20 megawatts of power or more" (PG&E)
    if re.search(r"\badditional\s+(?:large[- ])?load\s+requests?\s+of\s*(?:approximately\s+|about\s+|over\s+|~\s*)?$", before, re.I):
        return True, ""  # session 26023 (mend 81): "additional load requests of 2.5 GW+", not the next bullet's "Generation"
    if re.search(r"\b(?:capacity )?requests? (?:over|above|exceeding|greater than)\s*$|\(\s*[<>]\s*$", before, re.I):  # 26023: any requests, "(<75MW)"
        return False, "a threshold, not load"  # session 26023 (eye7 K53, Portland)
    if re.match(r"\s*(?:of\s+)?distribution(?:-level)?(?:\s*(?:&|and)\s*lower)?\b", after, re.I):  # mend 130 (C940-280): "2 GWs of
        return False, "not large load: demand at distribution level"  # distribution-level and lower (<75MW) transmission demand growth"
    if re.search(r"(?:customers?|loads?|users?|facilit\w+|operations) (?:of )?(?:less|fewer|smaller) than\s*$", before, re.I):
        return False, "a threshold, not load"  # session 26009
    if re.search(r"\b(?:reduced|lowered|cut|curtailed|decreased)\b[^.;]{0,30}\bby\s*(?:approximately |about |~)?$", before, re.I):
        return False, "a change from an earlier figure"  # session 26009
    if LESS.search(before):  # "ESA of 10.4 GW ..., less ~6 GW coincident demand" (K28)
        return False, "a figure the filing subtracts"
    if PER.search(before):  # "~$250M of transmission network upgrades for each 1 GW" (FirstEnergy)
        return False, "a rate per quantity of load, not load stated"
    if re.search(r"\btransmission\b[^.;]{0,140}?\b(?:to enable|expected to support|supporting)\s+(?:approximately\s+|about\s+|up to\s+|~\s*)?$", before, re.I):
        return False, "what transmission can carry, not load"  # session 26023 (inherit_read I47, I49; eye8 K33); mend 128 (C940-276):
        # "transmission projects expected to require more than $7 billion ..., supporting approximately 16 GW" (Sempra, 6 August 2026)
    if re.search(r"\bsubstations?\b[^.;]{0,60}?\b(?:accommodating|to accommodate)\s+(?:approximately\s+|about\s+|up to\s+|~\s*)?$", before, re.I):
        return False, "what transmission can carry, not load"  # session 26023 (mend 82, eye42 K29)
    if re.search(r"\bpeak (?:hourly )?(?:load|demand) record (?:of|at)\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        return False, "a peak, not large load"  # session 26023 (inherit_read I44, I48): "peak demand record of 85 GW"
    if re.search(r"\brecord (?:of|at)\s*(?:approximately\s+|about\s+|~\s*)?$|\bpeak (?:load|demand)\b[^.;]{0,30}\bto\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        return False, "a peak, not large load"  # session 26023 (whose_read W13, W21, W22: a record; "peak load to quadruple to")
    if re.search(r"\bERCOT\b[^.;]{0,40}\bload increasing to\b[^.;]{0,20}$", before):
        return False, "another body's forecast, not the company's load"  # session 26023 (W15, W17)
    if re.search(r"\b(?:double|triple|quadruple)\b[^.;]{0,10}\bthe current\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        return False, "an earlier value the filing compares with"  # session 26023 (W14: "nearly double the current 24 GW")
    if re.search(r"\bdata centers in the U\.?S\.?(?=\W)[^;]{0,120}$", before):
        return False, "a national figure, not the company's load"  # session 26023 (stage_read S9: AES's 90 GW)
    if re.search(r"\bload in excess of\s*$", before, re.I):
        return False, "a threshold, not load"  # session 26023 (top_read T35: "adding load in excess of 75 MWs", Evergy)
    if re.search(r"/MW-Day\s*$", before, re.I):
        return False, "not load: capacity cleared in an auction"  # session 26023 (T70: "$270/MW-Day 3,500 MW", PSEG)
    if re.search(r"\bProjected (?:Hourly )?Peak (?:Day )?Demand\b[^.;]{0,120}$", before, re.I):
        return False, "a peak, not large load"  # session 26023 (T25: "Projected Hourly Peak Demand CECONY 12,610 MW")
    if re.search(r"\b(?:CCGTs?|generation|developments?)\b[^.;]{0,60}\bthat could (?:support|serve)\s+(?:up to\s*)?~?\s*$", before, re.I):
        return False, "what generation can serve, not load"  # session 26023 (stage_read S40: DTE's CCGT developments)
    if REACH.search(before):  # "generation additions ... capable of supporting about 2.4 GW of this demand" (K16)
        return False, "what generation can serve, not load"
    if SENSITIVITY.match(after) or re.search(r"\b(?:benefits?|savings?|reductions?)\b[^.;]{0,80}\bassociated with (?:connecting|adding|serving)\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        # session 26023 (slide_stage S1): "charge reductions associated with connecting 10 gigawatts" (CenterPoint)
        return False, "a sensitivity (what a quantity of load would do), not load stated"
    pk = PEAK.search(before) or PEAK2.search(before)
    if PEAK_AFTER.match(after) and not re.search(r"data[- ]cent|large[- ]load", before[-40:], re.I):
        return False, "a peak, not large load"  # "~42GW Current Peak Load" (CenterPoint's slides)
    # the peak of data centers, large loads or customers, or an added peak, is load; a slide's "Data Centers Current Peak
    # Load ~21GW" is the system's (session 26007: only the words just before "peak" count)
    if pk and not re.search(r"(?:data[- ]cent\w*|large[- ]loads?|customers?'?|additional|incremental|contracted)\s+(?:coincident\s+)?$", before[:pk.start()], re.I):
        return False, "a peak, not large load"  # "ERCOT forecasts Permian Basin peak load to reach 26.4 GW" (K31)
    if (prev or re.match(r"\s*(?:\+\s*)?(?:[\w&-]+\s+){0,4}to\s", after)) and EARLIER_FROM.search(before):
        return False, "an earlier value the filing compares with"  # "to 3 GW+ ... from 1 GW+" (K17, K19)
    if re.search(r"\+\s*$", before) and re.match(r"\s*(?:\(\s*(?:MW|GW)s?\s*\)\s*)?since\b", after, re.I):
        return False, "a change from an earlier figure"  # "+500 MW since 1Q26" (K20)
    projected = re.search(r"\b(?:total|projecting|projected|expect\w*|forecast\w*|pipeline)\b[^.;]{0,50}\bexceeding\s*$", before, re.I)
    if (THRESH_AFTER.match(after) and re.search(r"(?:customers?|loads?|users?|facilit\w+|projects?|requests?)\b[^.;\d]{0,45}$", before, re.I)) \
            or re.match(r"\s*exception\b", after, re.I):  # session 26010
        return False, "a threshold, not load"
    if (THRESH_AFTER.match(after) and THRESH_NOUN.search(before)) or (THRESH_BEFORE.search(before) and not projected) or \
            (re.match(r"\s*(?:or|and) (?:higher|greater|above)\b", after) and re.search(r"\bdemand (?:of )?$", before)):
        return False, "a threshold, not load"
    if re.search(r"\bfor a total of\s*(?:up to\s*|approximately\s*|about\s*|~\s*)?$", before, re.I):  # session 26005, WEC
        return False, "a total (the filing's own, of what it lists)"  # "add an incremental 2.2 GWs, for a total of up to 3.5 GWs"
    if re.search(r"\bcontracted\s*(?:\+|and|&)\s*pipeline\b[^.;]{0,60}$", before, re.I):  # session 26005: FirstEnergy
        return False, "a total of two stages (the filing's)"  # "WV data center demand (contracted + pipeline) increased to 4.3 GW"
    if re.search(r"\btotal\b[^.]{0,40}\+[^.]{0,60}$", before, re.I):  # "Total (pipeline + contracted) data center demand of"
        return False, "a total of two stages (the filing's)"
    if re.search(r"\bTotal\b(?! of)[\w :&]{0,25}[:~+]?\s*$", before):  # a slide's "Total Demand 24.8 GW", "OH Total +1,550 MW"
        return False, "a total (the filing's own, of what it lists)"
    if re.search(r"(?:\bsince\b[^()]{0,30}\(\s*~?|\bvs\.?\s*~?|\bversus\s+~?|\bcompared (?:with|to)\s+~?|"
                 r"\b(?:increased|grew|rose|up|decreased|fell|down) from\s+(?:approximately |about |~)?)$", before, re.I) and \
            not re.match(r"\s*(?:vs\.?|versus)\s", after):  # "(11,130 MW vs. 6,115 MW)": the first is the newer
        return False, "an earlier value the filing compares with"  # "has increased over 30% since February 2025 (2.9 GW)"
    if GROWTH_OF.search(before) and DATE.match(after.lstrip(" ,")):
        return True, ""  # "estimated total load growth of 2.9 gigawatts by 2030" (D37): load to come, by a date
    if CHANGE_BEFORE.search(before) or (re.search(r"\b(?:up|down)\s+(?:approximately|about|over|more than|nearly|~)?\s*$", before)
                                        and re.match(r"\s*(?:\(\s*(?:MW|GW)s?\s*\)\s*)?(?:since|from|over|compared|versus|vs\b|year)", after)):
        return False, "a change from an earlier figure"
    if re.match(r"[^.;]{0,40}?\b(?:began|begin|begins|commenced|entered) commercial operations?\b", after, re.I):
        return False, "not load: a facility's commercial operation"  # session 26021 (Part D, PNM)
    if re.search(r"\brequirements?\s+(?:in excess of|to exceed)\s*$", before, re.I):  # session 26021 (Part D, Idaho Power)
        return False, "a threshold, not load"
    tail8 = " ".join(re.findall(r"[A-Za-z&'-]+", before)[-9:])
    if re.search(r"\b(?:totaling|totalling|aggregated to|aggregating)\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I) \
            and NOT_LOAD.search(tail8) and not re.search(r"\bload|demand|data[- ]cent|customers?\b", tail8, re.I):
        return False, "not load: " + NOT_LOAD.search(tail8).group(0)  # session 26021 (Part D, PNM)
    op = before.rfind("(")
    if op >= 0 and ")" not in before[op:] and len(before) - op <= 40:
        head = " ".join(re.findall(r"[A-Za-z&'-]+", before[:op])[-5:])
        if NOT_LOAD.search(head) and not re.search(r"\bload|demand|data[- ]cent|customers?\b", head, re.I):
            return False, "not load: " + NOT_LOAD.search(head).group(0)  # session 26021 (Part D, CMS)
    if re.search(r"\boption\b[^.;]{0,80}\b(?:halve|reduce|lower)\b[^.;]{0,80}\bto\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        return False, "not load: an option to reduce a contract's capacity"  # session 26023 (eye8 K9, NiSource)
    if re.search(r"\bacquisition of\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):  # session 26020 (eye6 K39)
        return False, "not load: an acquisition of a resource"
    if re.search(r"(?:\bPPAs?|power purchase agreements?|backlog|^\s*of new agreements)\b[^.;]{0,40}\bincluding\s*(?:approximately\s+|about\s+|over\s+|more than\s+|~\s*)?$", before, re.I):
        return False, "not load: part of a generation backlog"  # session 26020 (eye6 K51); 26023 "including over" (NextEra)
    if re.match(r"\s*(?:\(\w+\)\s*)?of (?:new )?renewables\b", before, re.I):
        return False, "not load: continues a figure of generation"  # session 26023 (gen_rows G20, G21: AES's PPAs)
    if re.match(r"\s*(?:\(\w+\)\s*)?of new (?:generation )?capacity to (?:our|its|the) (?:operating )?portfolio", after, re.I) \
            or re.search(r"\bcompleted (?:the )?construction of\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        return False, "not load: generation added or built"  # session 26023 (G2, G13: AES)
    if re.search(r"\bgeneration additions\b[^.;]{0,160}$", before, re.I):
        return False, "not load: generation additions"  # session 26023 (eye9 K15, K34, K55: DTE)
    if re.search(r"(?:^|[.;:]\s*|\b)Assumes\s+(?:an?\s+)?$", before):
        return False, "a hypothetical, not load"  # session 26023 (G30: "Assumes 5,000 MW project")
    if re.search(r"\bexceed\w*\b[^.;]{0,40}\bby\s*(?:over\s+|more than\s+|approximately\s+|about\s+|~\s*)?$", before, re.I):
        return False, "a margin over a capability, not load"  # session 26020 (eye6 K37)
    if re.match(r"\s*(?:\(\s*(?:MW|GW)s?\s*\)\s*)?(?:by (?:19|20)\d\d\s*,?\s*)?driven by\b[^.;]{0,120}?(?:data[- ]cent|hyperscal)", after, re.I):
        return True, ""  # session 26020 (eye6 D46): "600 MW by 2030 driven by ... Meta's new AI data center"
    if re.search(r"\beconomic development pipeline\b[^.;]{0,140}?\b(?:grew|grow|increased|rose) to\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
        return True, ""  # session 26023 (the scan of left-out figures): PPL's Kentucky pipeline
    if re.search(r"\b(?:owns|owned|own)\s*(?:approximately\s+|about\s+|~\s*)?$", before):  # session 26008
        return False, "not load: ownership of a resource"
    if re.search(r"NextEra Energy Resources(?:'s?)?\s+(?:\w+\s+){0,4}$", before):  # session 26008
        return False, "not load: a generation developer's capacity"
    if re.match(r"\s*[A-Z][\w-]*\b[^.;\u2022]{0,45}\b(?:Solar|Wind) Energy Center\b", after):
        return False, "a generation project, not load"  # session 26023 (eye read 11: Oncor's Samson Solar)
    if re.match(r"\s*of other innovative structures\b", after, re.I):
        return False, "power sold, not load"  # session 26023 (AES's 10-K of 2022, a Known limit)
    if re.search(r"(?:\bgigawatts?|^)\s*of (?:wind|solar) energy\b[^.;]{0,40}$", before, re.I):  # the figure before ends the before-text
        return False, "a label of generation output, not load"  # session 26023 (Portland's wind label)
    if re.match(r"\s*(?:Not included in plan|Visible opportunity beyond the plan)\b", after, re.I) and \
            re.search(r"\b(?:storage|Fast-to-deploy|COD)\b", before, re.I):
        return False, "storage capacity, not load"  # session 26023 (Part F F14, F52: Exelon's storage slide)
    if re.match(r"\s*of new (?:agreements|contracts) with (?:data center )?hyperscalers\b[^.;]{0,80}\bPower Purchase Agreements?\b", after, re.I):
        return False, "a power sale, not load"  # session 26023 (stage_read_under_agreement S4: AES, 1 August 2024)
    if re.match(r"\s*average capacity\b", after, re.I):
        return False, "an average size, not load"  # session 26023 (stage_read_under_agreement S345: Portland's ~130 MW)
    if re.search(r"\bNew (?:&|and) Expanding Load\b[^.;]{0,30}$", before, re.I):
        return True, ""  # session 26023 (eye10 D41): "New & Expanding Load YTD 2022 ~200 MW" (CMS)
    if re.match(r"\s*(?:\(\s*(?:MW|GW)s?\s*\)\s*)?of (?:additional|incremental|new) peak (?:demand|load)\b", after, re.I):
        return True, ""  # session 26023 (eye10 D38): "4 GW of additional peak demand" is added load (PPL)
    if UNDER_AGREEMENT.match(after):
        return True, ""  # session 26023 (mend 64): Dominion's "10.4 GW under Electric Service Agreements"
    mw, where = words
    if where == "after":
        nl, ld = NOT_LOAD.search(mw), LOAD.search(mw)
        if nl and not (ld and ld.start() < nl.start()):
            return False, "not load: " + nl.group(0)
        if ld:
            return True, ""
    bm = BULLET.search(after)  # mend 131 (C940-285): the words after a figure end at the next bullet; FirstEnergy's
    lead = " ".join(re.findall(r"[A-Za-z&'-]+", after[:bm.start()] if bm else after)[:6])  # "~6 GW ■ Expect order for WV Maidsville CCGT"
    nl, ld = NOT_LOAD.search(lead), LOAD.search(lead)
    if nl and not (ld and ld.start() < nl.start()):
        return False, "not load: " + nl.group(0)
    if ld:
        return True, ""
    near_before = " ".join(re.findall(r"[A-Za-z&'-]+", before)[-12:])
    if re.match(r"\s*(?:contracted|under contract|signed)\b", after, re.I) and \
            not NOT_LOAD.search(" ".join(re.findall(r"[A-Za-z&'-]+", before)[-4:])) and not NOT_LOAD.search(after[:40]):
        return True, ""  # session 26023 (mend 80): "Switch ~230 MW contracted", not the battery park two bullets before
    if RESOURCE_NOUN.search(" ".join(re.findall(r"[A-Za-z&'-]+", before)[-6:])):
        return False, "not load: a resource project"  # "Proposed battery storage project up to 500 MW" (Exelon)
    nb, lb = list(NOT_LOAD.finditer(near_before)), list(LOAD.finditer(near_before))
    if nb and (not lb or nb[-1].start() > lb[-1].start()):
        return False, "not load: " + nb[-1].group(0)
    if lb or LOAD.search(lead):
        return True, ""
    near = before[-80:] + " " + after[:80]  # session 26002: words 80 characters about it (AES's PPA backlog, D18)
    if LOAD.search(near) and not NOT_LOAD.search(near):
        return True, ""
    return False, "no load word beside the figure"


BULLET = re.compile("[\u25a0\u27a2\u2022\u25aa\u25e6\u25cf\u2023]|(?:^|\\s)- ")
LIST_LABEL = re.compile(r"\b(" + "|".join(sorted(set(STATES.values()))) + r"): (?=[A-Z])")  # session 26023 (mend 57): "IL: Tract plans ..."
COMMISSION = {"NDPSC": "ND", "SDPUC": "SD", "PUCT": "TX", "IURC": "IN", "PUCO": "OH", "KCC": "KS", "NCUC": "NC", "PSCW": "WI",
              "IPUC": "ID", "WUTC": "WA", "OPUC": "OR", "CPUC": "CA", "NMPRC": "NM", "GPSC": "GA", "FPSC": "FL", "LPSC": "LA",
              "KPSC": "KY", "PAPUC": "PA", "NJBPU": "NJ", "MDPSC": "MD", "SCPSC": "SC", "NHPUC": "NH"}  # one state each


def place(s, ctx, pos, slug, ops, ul):
    """The operating company named nearest the figure (in the sentence, else the sentences before), its state and grid."""
    best, far = None, False
    hits = []  # session 26023: every company name found in the figure's own sentence, for mend 40
    chits, bwhere, bstart = [], "", -1  # session 26023 (mend 123): the names in the text before, where the nearest is
    # session 24116: a slide's text runs its bullets together; a company counts only inside the figure's own bullet
    bl = [m.end() for m in BULLET.finditer(s)]
    labels = list(LIST_LABEL.finditer(s)) if len(LIST_LABEL.findall(s)) >= 2 else []  # mend 57: a list of news items by state
    bl = sorted(bl + [m.start() for m in labels])
    lm = [m for m in labels if m.start() <= pos]
    lab = lm[-1].group(1) if lm and (lm[-1] is not labels[-1] or len(s) - lm[-1].start() <= 120) else ""  # the last item, when short
    if bl:
        lo = max([0] + [b for b in bl if b <= pos])
        hi = min([len(s)] + [b - 1 for b in bl if b - 1 > pos])
        places = (("s", s[lo:hi], pos - lo),)
    else:
        places = (("s", s, pos), ("c", ctx, len(ctx)))
    for where, txt, p in places:
        for name, al, st, ba, num in ops.get(slug, []):
            for w in [name] + al:
                if len(w) < 3:
                    continue
                for mm in re.finditer(r"(?<![\w&])" + re.escape(w) + r"(?![\w&])", txt):
                    if where == "s":
                        hits.append((mm.start(), mm.end(), name, txt))
                    else:
                        chits.append((mm.start(), mm.end(), name, txt))
                    d = abs(mm.start() - p)
                    if best is None or d < best[0]:
                        best = (d, (name, w, st, ba), txt[max(0, p - 150):p])
                        bwhere, bstart = where, mm.start()
                        far = where == "s" and mm.start() - p > 150  # mend 88: named only well after the figure
        if best:
            break
    named = best[1] if best else None
    if named and far and len({c for nm, c in STATES.items() if re.search(r"(?<!West )\b" + nm + r"\b", s)}) >= 2:
        named = None  # mend 88: a sentence of several states; a company named only far after the figure is not its owner
    if named and len(named[2]) == 1:  # session 26023: the state a slide panel names in the possessive just before the figure
        poss = sorted((m.start(), c) for nm, c in STATES.items() for m in re.finditer(r"(?<!West )\b" + nm + r"(?:'s|\u2019s|'(?=\s))", best[2]))
        if poss and poss[-1][1] != named[2][0]:
            named = None
    joint = []  # session 26023 (mend 99): the companies named together, kept for their shared state
    if named:  # session 26023: two of the parent's companies named together own the figure together
        src = hits
        if bwhere == "c":  # mend 123: named only in the text before ("... Louisville Gas and Electric and Kentucky Utilities'
            src = [h for h in chits if h[2] != named[0] or h[0] == bstart]  # service territories"): there, at its nearest naming
        own = [h for h in src if h[2] == named[0]]
        oth = [h for h in src if h[2] != named[0]]
        for a1 in own:
            mt = [b1 for b1 in oth if (a1[1] <= b1[0] or b1[1] <= a1[0])
                  and re.fullmatch(r"[^.;\u2022]{0,40}\band\b[^.;\u2022]{0,40}", a1[3][min(a1[1], b1[1]):max(a1[0], b1[0])])]
            if mt:
                joint = [named[0]] + sorted({b1[2] for b1 in mt})
                named = None
                break
    jco = [(st, ba) for name, al, st, ba, *_ in ops.get(slug, []) if name in joint]
    jst = set.intersection(*[set(st) for st, ba in jco]) if jco else set()
    jba = {x for st, ba in jco for x in ba}
    if named and re.search(r"\btraditional electric operating companies\b", s):  # session 26023: Southern's companies together
        named = None
    s_st = re.sub(r"\b(?:primarily|mostly|largely) in (?:[A-Z][a-z]+(?: [A-Z][a-z]+)?(?:,? and |, )?)+", " ", s)  # 26023: where most of it is
    for m42 in re.finditer(r"\b(?:[A-Z][a-z]+ )?[A-Z][a-z]+ demand up \d+%\s*to\s*~?\s*[\d.,]+", s_st):  # 26023: mend 42
        if not m42.start() <= pos <= m42.end() + 1:
            s_st = s_st[:m42.start()] + " " * (m42.end() - m42.start()) + s_st[m42.end():]
    if "\u25a0" in s_st:  # session 26023 (mend 101): a state counts only inside the figure's own top-level bullet
        sq = [i for i, c in enumerate(s_st) if c == "\u25a0"]
        lo = max([0] + [i for i in sq if i <= pos])
        hi = min([len(s_st)] + [i for i in sq if i > pos])
        s_st = " " * lo + s_st[lo:hi] + " " * (len(s_st) - hi)
        sub = [i for i in range(lo, hi) if s_st[i] == "\u27a2"]  # mend 105: the heading, and the figure's own sub-bullet
        if sub and pos > sub[0]:
            a5 = max(i for i in sub if i <= pos)
            b5 = min([hi] + [i for i in sub if i > pos])
            s_st = s_st[:sub[0]] + " " * (a5 - sub[0]) + s_st[a5:b5] + " " * (len(s_st) - b5)
    sts = [code for nm, code in STATES.items() if re.search(r"(?<!West )\b" + nm + r"\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", s_st)]
    sts += ["WA"] if WA_NAME.search(s_st) else []  # mend 95
    par = ul.get(slug, {})
    pst = [x for x in par.get("states", "").split(";") if x]
    cms = sorted({st for c, st in COMMISSION.items() if re.search(r"\b" + c + r"\b", s)})
    cms = sorted(set(cms) | {code for nm, code in STATES.items() if re.search(  # session 26023 (mend 85): the full name
        r"(?<!West )\b" + nm + r"\s+(?:Public\s+(?:Service|Utilit(?:y|ies))\s+Commission|Utilities\s+Commission|Corporation\s+Commission|Board\s+of\s+Public\s+Utilities)\b", s)})
    pcs = sorted({m.group(1) for m in re.finditer(r"\b(?:in|near|at)\s+[A-Z][a-z]+(?:\s[A-Z][a-z]+)?,\s([A-Z]{2})\b", s)
                  if m.group(1) in set(STATES.values())})  # session 26023 (mend 85): "near Leola, SD"
    ccs = sorted({m.group(1) for m in re.finditer(r"\b\d[\d.,]*\s*[KM]\+?\s+([A-Z]{2})\b(?=(?:\s*(?:&|and)\s*\d[\d.,]*\s*[KM]\+?\s+[A-Z]{2})*\s+customers\b)", s)
                  if m.group(1) in set(STATES.values())})  # session 26023 (mend 87): "1.2M NJ customers"
    tot_other = False  # session 26023 (mend 93): a total takes no state named only beside another figure
    if len(sts) == 1 and re.search(r"\btotal\b[^,;.]{0,60}$", s[max(0, pos - 80):pos], re.I):
        nm = next(n for n, c in STATES.items() if c == sts[0])
        parts = [(m.start(), m.end()) for m in re.finditer(r"[^,]+", s)]
        own = next(((a1, b1) for a1, b1 in parts if a1 <= pos < b1), None)
        figs_in = lambda a1, b1: [f.start() for f in re.finditer(r"\d[\d.,]*\s*(?:MW|GW|megawatts?|gigawatts?)\b", s[a1:b1], re.I)]
        where = [(a1, b1) for a1, b1 in parts if re.search(r"(?<!West )\b" + nm + r"\b", s[a1:b1])]
        tot_other = bool(where) and own is not None and all((a1, b1) != own and figs_in(a1, b1) for a1, b1 in where)
    if len(sts) == 1 and tot_other:
        state, sb = "", "not stated (the state named is another figure's)"
    elif len(sts) == 1:
        state, sb = sts[0], "named in the sentence"
    elif not sts and len(cms) == 1:
        state, sb = cms[0], "the state commission the sentence names"
    elif not sts and not cms and len(pcs) == 1:
        state, sb = pcs[0], "the place the sentence names, with its state"
    elif not sts and not cms and not pcs and len(ccs) == 1:
        state, sb = ccs[0], "the state whose customers the sentence counts"
    elif named and len(named[2]) == 1 and (not sts or named[2][0] in sts):  # mend 53: not when the sentence names other states
        state, sb = named[2][0], "the named company's one state in EIA-861"
    elif not sts and len(joint) >= 2 and len(jst) == 1:  # session 26023 (mend 99): LG&E and KU, both Kentucky's
        state, sb = next(iter(jst)), "the companies named together, their one shared state in EIA-861"
    elif not named and len(pst) == 1 and slug not in TEXAS and (not sts or pst[0] in sts):
        state, sb = pst[0], "the parent's one state in EIA-861"
    else:
        state, sb = "", "not stated" if not sts else "several named: " + ";".join(sts)
        if not sts and not hits and not re.search(r"\b(?:operating|utility) companies\b|\b(?:our|its|the) utilities\b", s):  # mend 92
            cst = {code for nm, code in STATES.items() if re.search(r"(?<!West )\b" + nm + r"\b(?! Power| Electric| Public| Energy| Gas| Utilities| Edison)", ctx)}
            cst |= {"WA"} if WA_NAME.search(ctx) else set()  # mend 95
            cst |= {st for c, st in COMMISSION.items() if re.search(r"\b" + c + r"\b", ctx)}
            cst |= {m.group(1) for m in re.finditer(r"\b(?:in|near|at)\s+[A-Z][a-z]+(?:\s[A-Z][a-z]+)?,\s([A-Z]{2})\b", ctx)
                    if m.group(1) in set(STATES.values())}
            if len(cst) == 1:
                state, sb = cst.pop(), "the text read before it names the state"
    if not state and not sts and not cms:  # mend 132 (C940-298): "\u25a0 WV Pipeline demand increased ~6x to ~6 GW": the figure's
        bl2 = [m.end() for m in BULLET.finditer(s, 0, pos)]  # own bullet begins with one state's postal code and names no other
        item = s[bl2[-1]:pos] if bl2 else ""
        lead = re.match(r"\s*([A-Z]{2}) (?=[A-Z][a-z])", item)
        if lead and lead.group(1) in set(STATES.values()) and set(re.findall(r"\b[A-Z]{2}\b", item)) & set(STATES.values()) == {lead.group(1)}:
            state, sb = lead.group(1), "the figure's bullet begins with the state's postal code"
    if not state:  # session 26023 (mend 94): "Montana Large-Load Opportunities" heads the list the figure is in
        hd = list(re.finditer(r"(?<!West )\b(" + "|".join(STATES) + r")\s+Large[- ]Load\s+(?:Opportunities|Customers)\b", s[:pos]))
        if hd:
            state, sb = STATES[hd[-1].group(1)], "the list's heading names the state"
    aside = bool(sts) and ((named and len(named[2]) == 1 and named[2][0] not in sts) or (not named and len(pst) == 1 and pst[0] not in sts))  # mend 53
    if lab:
        state, sb = lab, "the list item's state label"  # mend 57
    isos = [n for n, p in ISO if re.search(p, s + " " + ctx)]
    code = {"SPP": "SWPP", "CAISO": "CISO", "NYISO": "NYIS", "ISO-NE": "ISNE"}  # session 26023 (mend 86): EIA-861's codes
    pba = [x for x in par.get("balancing_authorities", "").split(";") if x]
    if len(isos) == 1 and named and len(named[3]) == 1 and named[3][0] != code.get(isos[0], isos[0]) and not re.search(dict(ISO)[isos[0]], clause_of(s, pos, pos + 1)):
        grid, gb = named[3][0], "the named company's balancing authority in EIA-861 (the ISO is named in another clause)"  # session 26023 (mend 46)
    elif len(isos) == 1:  # mend 137 (session 26023, C940-333): the basis says where the ISO is named
        grid, gb = code.get(isos[0], isos[0]), ("named in the sentence" if re.search(dict(ISO)[isos[0]], s) else "named in the text read before it")
    elif named and len(named[3]) == 1 and not aside:
        grid, gb = named[3][0], "the named company's balancing authority in EIA-861"
    elif not sts and len(joint) >= 2 and len(jba) == 1 and not aside:  # session 26023 (mend 99)
        grid, gb = next(iter(jba)), "the companies named together, their one balancing authority in EIA-861"
    elif not named and len(pba) == 1 and slug not in TEXAS and not aside:  # mend 53: its one state was set aside
        grid, gb = pba[0], "the parent's one balancing authority in EIA-861"
    else:
        grid, gb = "", "not stated" if not isos else "several named: " + ";".join(code.get(x, x) for x in isos)
    return (named[0] if named else par.get("parent", slug)), ("named" if named else "the parent"), state, sb, grid, gb


def text_kind(s):
    """prose, or a table or slide flattened into text (cells, or more than one number in six words)."""
    w = re.findall(r"[A-Za-z]+", s)
    n = re.findall(r"\d[\d,.]*", s)
    return "table or slide" if (" | " in s or len(n) * 6 > max(len(w), 1)) else "prose"


def rows_of(rec, ops, ul, par):
    s, ctx, slug = rec["sentence"], rec.get("context", ""), rec["slug"]
    out, skipped = [], []
    figs = list(FIG.finditer(s))
    # chain 940 (session 26011): Central Hudson files nothing with the SEC from 2024; its parent Fortis's 40-F and 6-Ks are
    # read for it, and a figure there is Central Hudson's only when the sentence or the text before it names Central Hudson
    if slug == "cenhud" and "/1666175/" in rec.get("doc_url", "") and not re.search(r"Central Hudson", s + " " + ctx):
        for m in figs:
            skipped.append(dict(slug=slug, filed=rec["filed"], doc_url=rec["doc_url"], figure=m.group(0),
                                why="Fortis's filing: another Fortis company's (Central Hudson not named)"))
        return out, skipped
    kind = text_kind(s)
    _FILED[0] = int(rec["filed"][:4]) if re.match(r"\d{4}", rec.get("filed", "")) else 9999
    prev_taken, prev_stage = False, None
    judged = []  # first pass: is each figure load?
    for i, m in enumerate(figs):
        before, after = segments(s, figs, i)
        words = measure_words(before, after)
        ok, why = is_load(words, before, after, prev=i > 0)
        if not ok and REQ_TABLE.search(s) and re.search(  # session 26023 (mend 97): "Other 26 5 GW", a row of "Active Requests Load"
                r"(?<![\w&])(?:Data\s?Cen\s?ter\s*/\s*IT|Oil\s*(?:\+|&|and)\s*Gas|Utility\s*(?:\+|&|and)\s*Government|Manufacturing|"
                r"Crypto\w*|Other)\s+(?!(?:19|20)\d\d\b)\d{1,4}\s+[~]?$", before[-40:]):
            ok, why = True, ""
        if not ok and re.search(r"\b(?:TSAs?|transmission security agreements?)\s+(?:of|for|totaling)\s*(?:approximately\s+|about\s+|over\s+|~\s*)?$", before, re.I):
            ok, why, words = True, "", ("TSAs of", "before")  # session 26023 (mend 79): "ComEd Announces New TSAs of 6.5+ GW"
        qq = re.search(r"\bQ[1-4]\s?-\s?20\d\d\s+Q[1-4]\s?-\s?20\d\d\s+", s[:m.start()])
        if qq:  # session 26023 (mend 104): two quarters side by side; the first half of each run of values is the earlier
            at = qq.end()
            while True:
                run = re.match(r"((?:\d[\d.,]*\s*GW\s*)+)((?:(?:Studied Load|Energized|Base Load)\s*)*)", s[at:])
                if not run:
                    break
                vals = [at + v.start() for v in re.finditer(r"\d[\d.,]*\s*GW", run.group(1))]
                if len(vals) >= 2 and len(vals) % 2 == 0 and m.start() in vals:
                    if m.start() in vals[:len(vals) // 2]:
                        ok, why = False, "an earlier value the filing compares with (the chart's earlier quarter)"
                    else:
                        ok, why = True, ""
                        labs = re.findall(r"Studied Load|Energized|Base Load", run.group(2))
                        if not words[0].strip() and len(labs) >= len(vals):  # mend 138 (session 26023, C940-340): a value between
                            words = ("(the chart's label in its place) " + labs[vals.index(m.start())], "after")  # two values has no words
                at += run.end()
                if not run.group(2):
                    break
        if re.fullmatch(r"1\s*(?:GW|MW)", m.group(0)) and re.search(r"\b[A-Z][a-z]+\s*$", s[:m.start()]) and not s[m.end():].strip():
            ok, why = False, "a chart title's footnote mark and unit, not a figure"  # session 26023 (mend 55): "Large Load Pipeline 1 GW"
        if ok and (re.search(r"\bownership\b", s[max(0, m.start() - 120):m.start()], re.I) or (
                re.search(r"\bownership \(from \d+% to \d+%\)", s[max(0, m.start() - 800):m.start()], re.I) and
                re.match(r"(?:\s*[\d,.]+\s*MW)*\s+[A-Z][\w.]*(?: [A-Z][\w.]*)* & [A-Z]", s[m.end():]))):  # or the sellers named after
            ok, why = False, "not load: a plant's ownership share"  # session 26023 (mend 58): Colstrip's 222 MW and 370 MW
        if ok and re.match(r"\s*EV Load\b", s[m.end():]):  # session 26023 (mend 65): Edison's "+5.6 GW EV Load Non-EV Load"
            ok, why = False, "not load: a system load forecast (EV and non-EV load)"
        if ok and re.search(r"\b(?:increased|grew|rose|up)\b[^.;]{0,20}?\d+(?:\.\d+)?\s?%,?\s*or\s*[~+]?\s*$", s[max(0, m.start() - 60):m.start()], re.I):
            ok, why = False, "not load: a change ('increased N%, or' the figure)"  # session 26023 (mend 71)
        if not ok and why == "no load word beside the figure" and ADD_BEFORE.search(before) and \
                not NOT_LOAD.search(" ".join(re.findall(r"[A-Za-z&'-]+", after)[:6])) and \
                (textutil.KEY.search(s) or textutil.KEY.search(ctx)):
            ok, why = True, ""  # "This site has the potential to add an incremental 2.2 GWs" (D34), the paragraph names the campus
        if not ok and why == "no load word beside the figure" and \
                re.search(r"\b(?:advanced|active|ongoing) (?:discussions|negotiations) (?:on|for|regarding)\s*(?:approximately |about |~)?$", before, re.I) and \
                (textutil.KEY.search(s) or textutil.KEY.search(ctx)):
            ok, why = True, ""  # session 26023 (mend 66): "Of that, FPL is in advanced discussions on 12 GW"
        if not ok and why == "no load word beside the figure" and i > 0 and judged[i - 1][1] == "an earlier value the filing compares with" \
                and re.fullmatch(r"\s*to\s*(?:approximately |about |~)?", s[figs[i - 1].end():m.start()]):
            b0 = segments(s, figs, i - 1)[0]  # session 26008: the words before "from"
            ok2, _ = is_load(measure_words(b0, after), b0, after)
            if ok2:
                ok, why, words = True, "", ("(the figure it changes to) " + measure_words(b0, after)[0], "before")
        if not ok and why == "no load word beside the figure" and prev_taken:
            ok, words = True, ("(continues the figure before it) " + words[0], words[1])  # "with a pathway to expand to 500 MW"
        if not ok and why == "no load word beside the figure" and \
                re.search(r"\blarge load studies\b[^.;\u2022]{0,40}\bestimated at\s*\+?$", s[max(0, m.start() - 80):m.start()], re.I):
            ok, why, words = True, "", ("large load studies estimated at", "before")  # 26023 (S62; mend 18's FirstEnergy 2,700 MW)
        prev_taken = ok and not UNDER_AGREEMENT.match(after)  # mend 64: an agreement figure carries no next figure
        judged.append((ok, why, words))
    LIST_SEP = r"[^.;:\u2022]{0,80}?,\s*(?:and\s+)?(?:approximately\s+|about\s+|nearly\s+|~\s*)?"
    for i in reversed(range(len(figs) - 1)):  # session 26023 (mend 77): "Includes: ~8 GW ..., ~9 GW ..., and ~10 GW ... load"
        if judged[i][0] or judged[i][1] != "no load word beside the figure" or not judged[i + 1][0] or \
                not re.fullmatch(LIST_SEP, s[figs[i].end():figs[i + 1].start()], re.I):
            continue
        j = i
        while j > 0 and re.fullmatch(LIST_SEP, s[figs[j - 1].end():figs[j].start()], re.I):
            j -= 1
        if re.search(r"\bIncludes?:\s*(?:approximately\s+|about\s+|~\s*)?$", s[:figs[j].start()], re.I):
            judged[i] = (True, "", ("(an item of a list whose last item is load) " + judged[i][2][0], judged[i][2][1]))
    for i in reversed(range(len(figs) - 1)):  # session 26023 (mend 78): "8 GWs of capacity and ... 4 GWs of additional load"
        if judged[i][0] or judged[i][1] != "no load word beside the figure" or not judged[i + 1][0]:
            continue
        gap = s[figs[i].end():figs[i + 1].start()]
        if re.search(r"[.;:\u2022]", gap) or len(gap) > 120 or NOT_LOAD.search(gap):
            continue
        if re.match(r"\s*(?:\(\s*(?:MW|GW)s?\s*\)\s*)?of\s+additional\s+(?:new\s+)?(?:large[- ])?(?:load|demand)\b", s[figs[i + 1].end():], re.I):
            judged[i] = (True, "", ("(the next figure's \"additional load\" names it load) " + judged[i][2][0], judged[i][2][1]))
    for _ in range(2):  # session 26007: a figure beside a peak in the same slide row is a peak too, both ways
        for i in range(len(figs)):
            for j in (i - 1, i + 1):
                if 0 <= j < len(figs) and judged[j][1] == "a peak, not large load" and judged[i][1] != "a peak, not large load" and \
                        RUN_GAP.fullmatch(s[min(figs[i].end(), figs[j].end()):max(figs[i].start(), figs[j].start())]):
                    judged[i] = (False, "a peak, not large load", judged[i][2])
    for i in range(len(figs) - 1):  # session 26009
        gap = s[figs[i].end():figs[i + 1].start()]
        if judged[i][0] and re.fullmatch(r"[^.;]{0,90}?\b(?:including|with|of which)\s+(?:over\s+|approximately\s+|about\s+|nearly\s+|~\s*|\+\s*)?", gap, re.I) \
                and re.match(r"\s*(?:[\w-]+\s+){0,2}?(?:under (?:signed|agreement|agr|construction|contract)|contracted|signed|executed)",
                             s[figs[i + 1].end():figs[i + 1].end() + 60], re.I):
            judged[i] = (True, "", ("(a total; the parts given beside it are rows of their own) " + judged[i][2][0], judged[i][2][1]))
        if judged[i][0] and judged[i + 1][1].startswith("not load") and re.fullmatch(r"\s*(?:\([^)]{0,8}\)\s*)?(?:to|-|\u2013)\s*", gap):
            judged[i] = (False, judged[i + 1][1], judged[i][2])
    if re.search(r"\bUpdate to ERCOT Load Forecast\b", s):  # session 26023 (whose_read W13 to W17): a slide of ERCOT's figures
        judged = [(False, "another body's forecast, not the company's load", w) for (_, _, w) in judged]
    if re.search(r"\bCurrent peak load\b[^.]{0,40}\bForecasted peak load\b", s):  # session 26023 (stage_read S48 to S50)
        judged = [(False, "a peak, not large load", w) for (_, _, w) in judged]  # a slide of the system's peak (CenterPoint)
    taken = [i for i, (ok, _, _) in enumerate(judged) if ok]
    spans = []  # session 26023: each row's figure, for the growth pairs below
    for i, m in enumerate(figs):
        a, b = m.start(), m.end()
        before, after = segments(s, figs, i)
        ok, why, words = judged[i]
        if not ok:
            skipped.append(dict(slug=slug, filed=rec["filed"], doc_url=rec["doc_url"], figure=m.group(0), why=why))
            continue
        val = textutil.WORDNUM.get(m.group(1).lower()) or float(m.group(1).replace(",", ""))
        unit = m.group(3)
        mw = val * 1000 if unit.lower().startswith("g") else val
        q = QUAL.search(before[-25:]) or QUAL_APART.search(before[-45:])  # mend 136: "up to another 3 GW" (AES, C940-331)
        qual = (q.group(1) + (" (+)" if m.group(2) else "")) if q else ("+" if m.group(2) else "")
        rl = RANGE_LOW.search(before)
        if not rl:  # session 26023 (mend 115): "ranging from approximately 2.9 to 3.9 gigawatts", "5 to 6 GW by 2035"
            rt = re.search(r"(?<![\d.,$])(\d+(?:\.\d+)?)\s+to\s+$", before)
            if rt and not (re.search(r"\bfrom\s+(?:approximately\s+|about\s+|~\s*)?$", before[:rt.start()], re.I) and
                           not re.search(r"\brang\w*\s+from\s+(?:approximately\s+|about\s+|~\s*)?$", before[:rt.start()], re.I)):
                rl = rt
        if rl and not re.fullmatch(r"(?:19|20)\d\d", rl.group(1)):  # session 26002: "5-6 GW" (DTE, K18): the row is the upper figure; the range is said
            qual = (qual + "; " if qual else "") + f"range from {rl.group(1)} (the upper figure taken)"
        cls, stage_words, stage_basis = stage_of(
            before, after, s, ctx, a, [figs[j].start() for j in taken if j != i],  # a figure not taken claims no words
            prev_fig=i > 0 and judged[i - 1][0] and a - figs[i - 1].end() <= 200,
            next_fig=i + 1 < len(figs) and judged[i + 1][0] and figs[i + 1].start() - b <= 200,
            inherit=prev_stage, exclude=("under agreement",) if words[0].startswith("(a total;") else ())
        if cls == "asked" and re.fullmatch(r"requests?", stage_words, re.I) and re.search(r"agreement\s+$", before[:before.rfind(stage_words)] if stage_words in before else "") \
                and re.search(r"\b(?:was|were) approved\b", after):
            cls, stage_words = "under agreement", "approved"  # "an electric service agreement request ..., which was approved" (MDU, K2)
        ent = s[b:].split("\u2713")[0]  # session 26023 (T53): a slide entry's own "Agreement Status:" is its stage (NorthWestern)
        st = re.search(r"Agreement Status:\s*([^\u25aa\u2713]{0,80})", ent)
        if st:
            for c, p in STAGES:
                sm = p.search(st.group(1))
                if sm:
                    cls, stage_words, stage_basis = c, sm.group(0), "the sentence"
                    break
        prev_stage = (cls, stage_words, stage_basis)
        # (after prev_stage: the next figure does not take this stage, "~3 GW" of further opportunities)
        if re.search(r"\b20\d\dE? load growth (?:remains at|totals)\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (T19, T20): a forecast (CenterPoint)
        if stage_basis == "the figure before it" and re.search(r"(?:\bload forecast\b[^.;]{0,40}|\bexpecting\s+(?:approximately\s+|about\s+|~\s*)?)$", before, re.I):  # mend 52: "expecting 8 gigawatts"
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (eye10 K7): "load forecast, now expecting to energize 8 gigawatts"
        if stage_basis == "the figure before it" and re.match(r"\s*(?:of\s+)?(?:[\w-]+\s+){0,3}?(?:expected|anticipated|forecast(?:ed)?)\s+to\s+be\s+energized\b", after, re.I):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (mend 106): "8GWs of data center load expected to be energized"
        if re.search(r"\b(?:Pipeline|Contracted|Committed|Under [Cc]onstruction|Energized|Signed)\s+(?:Pipeline|Contracted|Committed|Under [Cc]onstruction|Energized|Signed)\s+(?:[\d,.]+\s+)*$", before):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (mend 52): a chart legend of two stage labels, then bare figures
        if re.search(r"\bCurrent plan includes:?\s+Data center load of\s*(?:approximately\s+|about\s+|~\s*)?$", before, re.I):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (stage_read S5, S6): the plan's own load (Black Hills)
        sc = re.search(r"\bsubmitted (?:\w+ ){0,2}contracts?\b", s[max(0, a - 200):a], re.I) or \
            re.search(r"\bcontracts? submitted\b", s[b:b + 250], re.I)  # 26023: "Executed agreement with Google to serve 1 GW ...; contracts submitted to MPSC"
        if re.match(r"\s*\(upside to plan\)", after, re.I) and not re.search(r"pipeline\s*~?\s*(?:\d+(?:\.\d+)?\s*[-\u2013]\s*)?$", before, re.I):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (stage_read pipeline S32): DTE's "Google 1.0 GW (upside to plan)"
        if stage_words.lower() == "submitted" and sc:
            cls, stage_words, stage_basis = "under agreement", sc.group(0), "the sentence"  # 26023 (S45): DTE, Google
        if re.match(r"\s*(?:\(not shown\)\s*)?of requests for detailed engineering\b", after, re.I):
            cls, stage_words, stage_basis = "in study", "detailed engineering", "the sentence"  # 26023 (S52): Dominion
        hdr = list(re.finditer(NEWS_HDR, s[max(0, a - 400):a]))
        if stage_words and hdr:  # session 26023 (stage_read_under_agreement S127, S131): a list of dated headlines (Exelon)
            h0 = max(0, a - 400) + hdr[-1].start()
            nxt = re.search(NEWS_HDR, s[b:])
            if stage_words.lower() not in s[h0:b + (nxt.start() if nxt else 200)].lower():
                cls, stage_words, stage_basis = "not stated", "", ""
        pbul = s.rfind("\u2022", 0, a)
        if cls == "not stated" and pbul >= 0 and re.search(r"\bnon-binding term sheet\b", s[pbul:a], re.I):
            cls, stage_words, stage_basis = "asked", "non-binding term sheet", "the sentence"  # 26023 (Part D first figures): DTE, the parent bullet
        if re.search(r"\bload growth forecast\b", s[max(0, a - 300):a], re.I) and \
                re.search(r"\bDistribution System Plan\s*(?:\+[\d.]+\s*GW\s*)?\+?\s*$", s[max(0, a - 60):a]):
            cls, stage_words, stage_basis = "not stated", "", ""  # 26023 (Part F F106): SCE's 10-year load growth forecast
        if cls == "asked" and stage_words.lower() == "submitted" and re.match(r"\s*(?:of\s+)?(?:[\w-]+\s+){0,3}forecast data\b", after, re.I):
            cls, stage_words, stage_basis = "not stated", "", ""  # session 26023 (mend 51): forecast data submitted to a planner
        if re.search(r"\bgrowing from [\d,.]+ to\s*$", before, re.I) and stage_basis == "the sentence before":
            cls, stage_words, stage_basis = "not stated", "", ""  # 26023 (Part D first figures): Con Edison's "growing from 5 to 47 MW"
        if re.search(r"\b(?:West Virginia|Ohio|Pennsylvania|Maryland|New Jersey|WV|OH|PA|MD|NJ) demand up \d+%\s*to\s*(?:~\s*)?$", before):
            cls, stage_words, stage_basis = "not stated", "", ""  # 26023 (S198): a state's demand, contracted and pipeline (FirstEnergy)
        if re.search(r"\b20\d\d Data Center Peak load\s*$", before, re.I):
            cls, stage_words, stage_basis = "in service", "Data Center Peak load", "the sentence"  # 26023 (S60, S61): FirstEnergy
        if cls != "in study" and re.search(r"\blarge load studies\b[^.;\u2022]{0,40}\bestimated at\s*\+?$", s[max(0, a - 80):a], re.I):
            cls, stage_words, stage_basis = "in study", "large load studies", "the sentence"  # 26023 (S62): FirstEnergy
        if cls != "under agreement" and re.search(r"\bapproved\s+(?:~\s*)?$", before) and re.match(r"\s*(?:[\w&.-]+\s+){0,2}(?:agreement|contract)s?\b", after, re.I):
            cls, stage_words, stage_basis = "under agreement", "approved", "the sentence"  # 26023: "the approved 1.4 GW Oracle agreement" (DTE)
        if stage_basis == "the figure before it" and ctx:  # session 26023 (mend 50): the same figure in the sentence before
            for fm50 in re.finditer(r"(?<![\d.,])" + re.escape(m.group(1)) + r"\s*" + re.escape(unit) + r"\b", ctx):
                h50 = [(mm.end(), c, mm.group(0)) for c, p in STAGES for mm in p.finditer(ctx[max(0, fm50.start() - 80):fm50.start()])]
                if h50:
                    _, cls, stage_words = max(h50)
                    stage_basis = "the same figure in the sentence before"
                    break
        date_words = year = ""
        for dm in DATE.finditer(after):
            if BULLET_SYM.search(after, 0, dm.start()):
                break  # session 26020 (eye6 K7, K25): the next bullet's date
            if dm.group(0).startswith("In ") and after[dm.end():dm.end() + 1] == ",":
                continue  # "In 2025, we ..." dates an event, not a service
            if re.search(r"\bas of\s*$", after[max(0, dm.start() - 8):dm.start()], re.I):
                continue
            if re.fullmatch(r"\s*to\s*(?:approximately\s*|about\s*|~\s*)?", after[dm.end():], re.I) or \
                    re.search(r"\b(?:its|our|their) peak demand\b[^.,;]{0,40}$", after[:dm.start()], re.I):
                continue  # session 26023 (mend 43): the date of the next figure, or of a peak
            if re.search(r"\b(?:approved|established|filed|announced|signed|executed|entered|adopted|issued|enacted|passed|ordered|"
                         r"received|submitted|launched|completed|close|closing|deal|sign|signing|target\w*)\b[^.,;]{0,30}$", after[:dm.start()], re.I):
                continue  # "approved by the PUCT in 2026" dates an event, not a service
            if dm.start() > 120 or re.match(r"\s*[-\u2013]\s*\d", after[dm.end():dm.end() + 4]):
                continue  # session 26007: "in 2025-2029 capital plan" is a span; a date 120 characters on is another clause's
            if after[dm.end():dm.end() + 6] == " alone" or re.search(r"\b(?:increased|grew|rose|declined|decreased)\b[^.;]{0,40}$", after[:dm.start()], re.I):
                continue  # "increased by ~50% in 2025 alone" dates a change, not a service (CenterPoint, K14)
            date_words, year = dm.group(0), dm.group(3)
            break
        if not date_words:
            yf = YEARF.search(after)
            if yf and yf.start() < 40 and not BULLET_SYM.search(after, 0, yf.start()):
                date_words, year = yf.group(0), yf.group(1)
        if not date_words and re.search(r"\b(?:Study\s+)?Load:\s*$", before):  # session 26023 (mend 90): an item's start date
            sd = re.match(r"[^\u25aa\u2022\u2713]{0,80}?\u25aa\s*((?:Targeted\s+)?Start\s+Date:\s*(?:(?:Early|Mid|Late)[-\s]?|"
                          r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+)?((?:19|20)\d\d))\b", s[b:b + 200])
            if sd:
                date_words, year = sd.group(1), sd.group(2)
        if not date_words:  # session 26023 (mend 91): "2035F Contracted demand of 4.3 GW"; "between now and 2032"
            fy = re.search(r"\b(((?:19|20)\d\d)F)\s+(?:[A-Za-z-]+\s+){0,2}demand\s+of\s*[+~]?\s*$", before[-60:])
            bn = re.match(r"\s*(?:megawatts|MWs?|GWs?|gigawatts)?\s*(between now and\s+((?:19|20)\d\d))\b", after)
            if fy:
                date_words, year = fy.group(1), fy.group(2)
            elif bn:
                date_words, year = bn.group(1), bn.group(2)
        if not date_words:  # session 26023 (mend 70): "growth through 2033 of +4,000MW"
            pd = re.search(r"\b((?:by|through)\s+((?:19|20)\d\d))\s+of\s*[+~]?\s*$", before[-40:], re.I)
            if pd:
                date_words, year = pd.group(1), pd.group(2)
        utility, ub, state, sb, grid, gb = place(s, ctx, a, slug, ops, ul)
        at_other = ""  # session 26023 (mend 49): "8 GW of large load at FPL" in Dominion's slides
        mo = re.match(r"\s*(?:[\w-]+\s+){0,5}?at ([A-Z][\w&.-]+(?: [A-Z][\w&.-]+){0,3})", s[b:b + 80])
        if mo:
            own = {w for name, al, *_ in ops.get(slug, []) for w in [name] + al}
            other = [(name, sl, st, ba) for sl, lst in ops.items() if sl != slug for name, al, st, ba, *_ in lst for w in [name] + al
                     if len(w) >= 3 and re.match(re.escape(w) + r"(?![\w&])", mo.group(1))]
            if other and not any(re.match(re.escape(w) + r"(?![\w&])", mo.group(1)) for w in own if len(w) >= 3):
                at_other = "another company's, by the words after it: at " + other[0][0]
                utility, ub = ul.get(slug, {}).get("parent", slug), "the parent (the figure is at another parent's company)"
                ost, oba = other[0][2], other[0][3]
                state, sb = (ost[0], "the company the figure is at, its one state in EIA-861") if len(ost) == 1 else ("", "not stated")
                grid, gb = (oba[0], "the company the figure is at, its balancing authority in EIA-861") if len(oba) == 1 else ("", "not stated")
        if not at_other:  # session 26023 (mend 64): "Dominion VA includes 10.4 GW" in NextEra's copy of the slide
            own = [w for name, al, *_ in ops.get(slug, []) for w in [name] + al if len(w) >= 3]
            near = s[max(0, a - 100):a]
            hits = [(mm.start(), name, st, ba) for sl, lst in ops.items() if sl != slug for name, al, st, ba, *_ in lst
                    for w in [name] + al if len(w) >= 3 for mm in re.finditer(r"(?<![\w&])" + re.escape(w) + r"(?![\w&])", near)]
            if hits:
                p0, oname, ost, oba = max(hits)
                if not any(re.search(r"(?<![\w&])" + re.escape(w) + r"(?![\w&])", near[p0:]) for w in own):
                    at_other = "another company's, by the words before it: " + oname
                    utility, ub = ul.get(slug, {}).get("parent", slug), "the parent (the figure is at another parent's company)"
                    state, sb = (ost[0], "the company the figure is at, its one state in EIA-861") if len(ost) == 1 else ("", "not stated")
                    grid, gb = (oba[0], "the company the figure is at, its balancing authority in EIA-861") if len(oba) == 1 else ("", "not stated")
        fm = re.search(r"/edgar/data/(\d+)/", rec["doc_url"])
        if ub == "the parent" and fm and fm.group(1) in filers():
            # session 24117: a company that files apart from its parent ("Those requests included ..." in Oncor's own release)
            fname = filers()[fm.group(1)]
            u2, ub2, st2, sb2, g2, gb2 = place(fname, "", 0, slug, ops, ul)
            utility, ub = (u2 if ub2 == "named" else fname), "the filer (it files apart from its parent)"
            if not state and st2:
                state, sb = st2, "the filer's: " + sb2
            if not grid and g2:
                grid, gb = g2, "the filer's: " + gb2
        miss = [n for n, w in (("figure", m.group(0)), ("stage", stage_words if stage_basis in ("the sentence", "the figure before it") else ""), ("date", date_words))
                if w and w not in s]
        if stage_basis == "the sentence before" and stage_words not in ctx:
            miss.append("stage")
        whose = at_other or whose_of(s, a, b)
        if not at_other and ub == "the parent" and COMBINED_LEGEND.search(s):  # session 26023 (mend 116)
            whose = "another body's, by the sentence: a chart of the combined companies (NextEra Energy Resources, Dominion VA, FPL)"
        if whose.startswith("another body's"):  # session 26023 (mend 56): the combined company's 130 GW is not FPL's
            if "EIA-861" in sb:
                state, sb = "", "not stated (another body's figure)"
            if "EIA-861" in gb:
                grid, gb = "", "not stated (another body's figure)"
        if state and not grid and gb == "not stated" and not at_other and not whose.startswith("another body's"):  # mend 96
            sba = sorted({x for name, al, st, ba, *_ in ops.get(slug, []) if state in st for x in ba})
            if len(sba) == 1:
                grid, gb = sba[0], "the parent's companies in the state, their one balancing authority in EIA-861"
        if not state and grid and gb in ("named in the sentence", "named in the text read before it") and not at_other and not whose.startswith("another body's"):  # mend 100
            gst = [set(st) for name, al, st, ba, *_ in ops.get(slug, []) if grid in ba]
            gst = set.intersection(*gst) if gst else set()
            if len(gst) == 1 and sb == "not stated":
                state, sb = next(iter(gst)), "the parent's companies in the grid named, their one state in EIA-861"
        eid = hashlib.sha1("|".join([rec["doc_url"], s, str(a)]).encode()).hexdigest()[:16]
        spans.append((a, b))
        out.append(dict(
            event_id=f"c925:{eid}", event_date=rec["filed"], event_type="filing", parties=utility, entity_ids="",
            mw=f"{mw:g}", status=cls, source="sec:edgar", source_url=rec["doc_url"],
            x_parent=par.get(slug, {}).get("parent", slug), x_parent_cik=par.get(slug, {}).get("parent_cik", ""), x_slug=slug,
            x_utility_basis=ub, x_state=state, x_state_basis=sb, x_grid=grid, x_grid_basis=gb,
            x_value_as_written=m.group(1), x_unit_as_written=unit, x_qualifier=qual,
            x_measure_words=words[0][:80], x_stage_words=stage_words, x_stage_basis=stage_basis,
            x_service_date_words=date_words, x_service_year=year, x_form=rec["form"], x_accession=rec["accession"],
            x_period=rec.get("period", ""), x_text=kind,
            x_load_kind=load_kind(before, after, s, ctx),
            x_whose=whose,
            x_sentence_sha1=hashlib.sha1(s.encode("utf-8")).hexdigest(),
            x_found_again="yes" if not miss else "no: " + ";".join(miss)))
    for k in range(1, len(out)):  # session 26023 (mend 114): the crypto customer's "option to expand service to up to 75 megawatts"
        if out[k]["x_measure_words"].startswith("(continues the figure before it)") and \
                out[k]["x_load_kind"].startswith("large load; data centers not named") and \
                re.match(r"(?:not data centers|data centers)", out[k - 1]["x_load_kind"]):
            out[k]["x_load_kind"] = out[k - 1]["x_load_kind"].split(" (")[0] + " (the figure it continues)"
    for k in range(len(out) - 1):  # session 26023 (notstated_scan N19 to N22): "Load: 50 MW expected to grow to 250 MW ... Letter of Intent"
        if out[k]["status"] == "not stated" and out[k + 1]["status"] != "not stated" and re.fullmatch(
                r"\s*(?:expected to grow|growing|grows?|with growth of up) to\s*(?:approximately\s+|about\s+|up to\s+)?", s[spans[k][1]:spans[k + 1][0]], re.I):
            out[k].update(status=out[k + 1]["status"], x_stage_words=out[k + 1]["x_stage_words"], x_stage_basis="the figure after it")
    return out, skipped


def build(d):
    ops, ul, par = companies()
    rows, skipped, seen = [], [], set()
    slugs_read = set()
    man = os.path.join(d, "manifest.csv")
    docs = read_csv(man) if os.path.exists(man) else []
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".jsonl"):
            continue
        lead = None  # session 26023 (mend 117): the last lead-in bullet of the document, for the sub-bullets after it
        for ln in open(os.path.join(d, fn), encoding="utf-8"):
            rec = json.loads(ln)
            sub = rec["sentence"].lstrip().startswith("\u25e6")
            if sub and not rec.get("context") and lead and (lead["accession"], lead.get("doc_url")) == (rec["accession"], rec.get("doc_url")):
                rec = dict(rec, context=lead["sentence"])
            elif not sub:
                lead = rec if rec["sentence"].lstrip().startswith("\u2022") else None
            k = (rec["accession"], rec["filed"], rec["sentence"])
            if k in seen:  # a combined filing prints a sentence once for each company it covers
                continue
            seen.add(k)
            slugs_read.add(rec["slug"])
            r, sk = rows_of(rec, ops, ul, par)
            rows += r
            skipped += sk
    # a parent whose documents name no data-center or large load with a figure: one row saying so
    by_slug = {}
    for x in docs:
        if x.get("kind") != "index" and x.get("status") == "200":
            by_slug.setdefault(x["slug"], []).append(x)
    with_rows = {r["x_slug"] for r in rows}
    for slug, xs in sorted(by_slug.items()):
        if slug in with_rows:
            continue
        last = max(xs, key=lambda y: y["filed"])
        named = sum(int(y["n_named"] or 0) for y in xs)
        rows.append(dict(event_id=f"c925:none:{slug}", event_date=last["filed"], event_type="filing", parties=par.get(slug, {}).get("parent", slug),
                         entity_ids="", mw="", status="none named", source="sec:edgar", source_url=last["doc_url"],
                         x_parent=par.get(slug, {}).get("parent", slug), x_parent_cik=par.get(slug, {}).get("parent_cik", ""), x_slug=slug,
                         x_utility_basis="the parent", x_state="", x_state_basis="", x_grid="", x_grid_basis="", x_value_as_written="",
                         x_unit_as_written="", x_qualifier="",
                         x_measure_words=f"no MW or GW figure of data-center or large load in {len(xs)} documents filed {min(y['filed'] for y in xs)} to {last['filed']}"
                                         + (f" ({named} sentences name it without a figure)" if named else ""),
                         x_stage_words="", x_stage_basis="", x_service_date_words="", x_service_year="", x_form=last["form"],
                         x_accession=last["accession"], x_period=last["period"], x_text="", x_found_again=""))
    rows.sort(key=lambda r: (r["x_slug"], r["event_date"], r["source_url"], r["event_id"]))
    return rows, skipped, docs


COLS = ["event_id", "event_date", "event_type", "parties", "entity_ids", "mw", "status", "source", "source_url", "x_parent",
        "x_parent_cik", "x_slug", "x_utility_basis", "x_state", "x_state_basis", "x_grid", "x_grid_basis", "x_value_as_written",
        "x_unit_as_written", "x_qualifier", "x_measure_words", "x_stage_words", "x_stage_basis", "x_service_date_words",
        "x_service_year", "x_form", "x_accession", "x_period", "x_text", "x_load_kind", "x_whose", "x_sentence_sha1", "x_found_again"]


def main():
    a = sys.argv[1:]
    d = a[a.index("--dir") + 1] if "--dir" in a else os.path.join(HERE, "extract")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    rows, skipped, docs = build(d)
    for r in rows:
        print(f"{r['x_slug']:<13} {r['event_date']} {r['parties'][:28]:<28} {r['x_state']:<3} {r['x_grid']:<6} {r['mw']:>8} "
              f"{r['status']:<16} [{r['x_stage_words'][:30]}] [{r['x_service_date_words']}] <{r['x_measure_words'][:40]}> {r['x_found_again']}")
    print(f"{len(rows)} rows; {len(skipped)} figures not taken (not load); {len(docs)} documents in the manifest")
    if "--csv" in a:
        p = a[a.index("--csv") + 1]
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(p, "w", newline="", encoding="utf-8") as f:
            f.write("# Energy Research Warehouse (ERW): large_load_utility_filings, data-center and large load as investor-owned utility parents' SEC filings state it (INTERNAL: outside coverage, the live set and every release; read by no page)\n")
            f.write("# Shape: events (docs/datastandard.md); one row a MW or GW figure of load in a filing's sentence, or one row for a parent whose filings name none. mw is the figure as written, GW times 1,000. status is asked, in study, under agreement, in service or not stated, by the word list of runs/c925/large_load_rows.py; x_stage_words are the filing's own words. Never summed across utilities, stages or filings.\n")
            f.write(f"# Retrieved: {now} (UTC) by runs/c925/large_load_rows.py (chain 925) from the sentences runs/c925/sec_fetch.py kept ({os.path.relpath(d, ROOT)}), fetched through warehouse/connectors/sec_edgar.py's client\n")
            f.write("# Source: sec:edgar, each row's source_url (10-Q, 10-K, 20-F, 40-F primary documents; Form 8-K Item 2.02 exhibits 99). License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher).\n")
            w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{p}: {len(rows)} rows")
    if "--audit" in a:
        p = a[a.index("--audit") + 1]
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["slug", "filed", "doc_url", "figure", "why"], lineterminator="\n")
            w.writeheader()
            w.writerows(skipped)
        print(f"{p}: {len(skipped)} figures not taken")


if __name__ == "__main__":
    main()
