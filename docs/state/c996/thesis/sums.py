"""Next-generation geothermal in the United States, thesis of 24 December 2026: the data files and the sums.

  python docs/state/c996/thesis/sums.py --write   writes every data file under docs/state/c996/thesis/charts/
  python docs/state/c996/thesis/sums.py           reads the data files and prints every worked-out figure and count

Run from the repository root. The data files come from the checked startup records
(docs/state/c996/store/startups_checked.json), from five ERW tables and from figures on cited pages, entered
below with their source ids. Nothing is estimated or filled in.
"""
import collections
import csv
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(HERE, "charts")
STORE = os.path.join(HERE, "..", "store", "startups_checked.json")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
DAY = "2026-12-24"
P = "geothermal_2026_"

TABLES = {
    "T1": "geothermal_additions_annual",
    "T2": "lbnl_interconnection_queue",
    "T3": "nlr_atb_electricity_costs",
    "T4": "eia860m_operating_generators",
    "T5": "eia860m_planned_generators",
}

# ---------------------------------------------------------------- scope and segments
# scope: core or edge, and for an edge company why it is at the edge
SEG = collections.OrderedDict([
    ("Zanskar", ("Find the resource", "core", "")),
    ("Ignis Energy", ("Find the resource", "core", "")),
    ("TLS Geothermics", ("Find the resource", "edge", "French parent; rounds in euros; hidden hydrothermal targets")),
    ("GA Drilling", ("Drill and measure", "core", "")),
    ("Hephae Energy Technology", ("Drill and measure", "core", "")),
    ("Eden GeoPower", ("Drill and measure", "core", "")),
    ("Ozark Integrated Circuits", ("Drill and measure", "edge", "grants only; no venture round on an open page")),
    ("Teverra", ("Drill and measure", "edge", "grants and contracts only; no venture round on an open page")),
    ("Fervo Energy", ("Build and run the wells: enhanced", "core", "")),
    ("400C Energy", ("Build and run the wells: enhanced", "edge", "a federal selection only; no round on an open page")),
    ("AlterG Resources", ("Build and run the wells: enhanced", "edge", "a federal selection only; no investor named on an open page")),
    ("Mazama Energy", ("Build and run the wells: superhot", "core", "")),
    ("Quaise Energy", ("Build and run the wells: superhot", "core", "")),
    ("XGS Energy", ("Build and run the wells: closed loop", "core", "")),
    ("Eavor Technologies", ("Build and run the wells: closed loop", "core", "")),
    ("Rodatherm Energy", ("Build and run the wells: closed loop", "core", "")),
    ("GreenFire Energy", ("Build and run the wells: closed loop", "core", "")),
    ("Critical Energy", ("Convert and store", "core", "")),
    ("Sage Geosystems", ("Convert and store", "core", "")),
    ("Quidnet Energy", ("Convert and store", "edge", "stores pressure, not heat; Hunt Consolidated has acquired its technology")),
    ("Gradient Geothermal", ("Reuse old wells", "edge", "a federal selection only; no venture round on an open page")),
    ("Geothermix", ("Reuse old wells", "edge", "a federal selection only; no site of its own found")),
    ("ICE Thermal Harvesting", ("Reuse old wells", "edge", "no item on its news page after October 2023")),
    ("CeraPhi Energy", ("Reuse old wells", "edge", "British; US work is unnamed consulting")),
    ("Controlled Thermal Resources", ("Minerals beside power", "edge", "a hydrothermal field; lithium beside power")),
    ("Bedrock Energy", ("Heat for buildings", "edge", "ground-source heat, not power")),
    ("Dandelion Energy", ("Heat for buildings", "edge", "ground-source heat, not power")),
    ("Darcy Solutions", ("Heat for buildings", "edge", "ground-source heat, not power")),
    ("Dig Energy", ("Heat for buildings", "edge", "ground-source heat, not power")),
])

# place in short, and the group it is counted in
PLACE = {
    "Fervo Energy": ("Houston, Texas", "Texas"), "Sage Geosystems": ("Houston, Texas", "Texas"),
    "XGS Energy": ("Palo Alto, California", "California"), "Mazama Energy": ("not given", "not given"),
    "Quaise Energy": ("Houston, Texas", "Texas"), "Eavor Technologies": ("Calgary, Alberta, Canada", "outside the US"),
    "Rodatherm Energy": ("Calgary, Alberta, and Salt Lake City, Utah", "two countries"),
    "GreenFire Energy": ("Oklahoma City, Oklahoma", "one company in the state"),
    "Zanskar": ("Salt Lake City, Utah", "Utah"), "GA Drilling": ("Bratislava, Slovakia", "outside the US"),
    "Eden GeoPower": ("Somerville, Massachusetts", "one company in the state"),
    "Teverra": ("Atlanta", "one company in the state"),
    "Ozark Integrated Circuits": ("Fayetteville, Arkansas", "one company in the state"),
    "Dig Energy": ("not given", "not given"), "400C Energy": ("Denver, Colorado", "Colorado"),
    "Hephae Energy Technology": ("Spring, Texas", "Texas"), "Bedrock Energy": ("Austin, Texas", "Texas"),
    "Dandelion Energy": ("Mount Kisco, New York", "one company in the state"),
    "Darcy Solutions": ("New Brighton, Minnesota", "one company in the state"),
    "Gradient Geothermal": ("Denver, Colorado", "Colorado"),
    "Controlled Thermal Resources": ("Imperial, California", "California"),
    "CeraPhi Energy": ("Great Yarmouth, United Kingdom", "outside the US"),
    "Geothermix": ("Austin, Texas", "Texas"), "ICE Thermal Harvesting": ("Houston, Texas", "Texas"),
    "Critical Energy": ("not given", "not given"), "Ignis Energy": ("Houston, Texas", "Texas"),
    "Quidnet Energy": ("Houston, Texas", "Texas"),
    "TLS Geothermics": ("Reno, Nevada (US subsidiary of a French company)", "one company in the state"),
    "AlterG Resources": ("Salt Lake City, Utah", "Utah"),
}
FOUNDED = {
    "Fervo Energy": 2017, "Sage Geosystems": 2020, "Quaise Energy": 2018, "Eavor Technologies": 2017,
    "GreenFire Energy": 2014, "Zanskar": 2018, "GA Drilling": 2008, "Eden GeoPower": 2017,
    "Ozark Integrated Circuits": 2011, "Hephae Energy Technology": 2020, "Bedrock Energy": 2022,
    "Dandelion Energy": 2017, "Darcy Solutions": 2018, "CeraPhi Energy": 2020, "ICE Thermal Harvesting": 2021,
    "Critical Energy": 2024, "Ignis Energy": 2021, "TLS Geothermics": 2012,
}
ORIGIN = {  # what the pages say the company came out of
    "Quaise Energy": ("spun out of the MIT Plasma Science and Fusion Center", "S216"),
    "Dandelion Energy": ("left X, Alphabet's laboratory, as an independent company", "S266"),
    "Darcy Solutions": ("a University of Minnesota spin-out, established by geologists", "S273, S274"),
    "Mazama Energy": ("incubated by Khosla Ventures", "S213"),
    "Gradient Geothermal": ("formed from Transitional Energy and X Machina Sustainable Technologies", "S276"),
    "AlterG Resources": ("a team drawn from oil and gas, geothermal development and capital formation", "S303"),
    "Teverra": ("formerly named Petrolern", "S248"),
}

# ---------------------------------------------------------------- the rounds, classed
# (company, position among its rounds) -> (class, USD million or None, counted in the venture total, note)
VE, FD, SI, GR, PF, LE, DE = ("venture equity", "Form D offering", "strategic investment", "grant or award",
                              "project finance", "listed equity", "debt")
CLASS = {
    ("Fervo Energy", 0): (FD, 26.323996, ""),
    ("Fervo Energy", 1): (FD, 138.220593, ""),
    ("Fervo Energy", 2): (DE, 10.0, "a note that converted into Series D-2 stock in February 2024"),
    ("Fervo Energy", 3): (VE, 368.3, "gross"),
    ("Fervo Energy", 4): (PF, 175.0, "project-level preferred equity: 100.0 and 75.0"),
    ("Fervo Energy", 5): (VE, 462.0, "gross"),
    ("Fervo Energy", 6): (PF, 421.4, "a credit facility, at its commitment"),
    ("Fervo Energy", 7): (LE, 2173.5, "80,500,000 shares at USD 27.00"),
    ("Sage Geosystems", 0): (VE, 12.0, "the page says financing and names no series"),
    ("Sage Geosystems", 1): (VE, 97.0, "the page says over USD 97 million: counted at 97"),
    ("XGS Energy", 0): (VE, None, "an investor's initial investment; kind and sum not on the page"),
    ("XGS Energy", 1): (VE, None, "sum not on the page"),
    ("Mazama Energy", 0): (VE, 135.0, "new capital that includes a Series B; the Series B alone is not stated"),
    ("Quaise Energy", 0): (VE, 21.0, ""),
    ("Quaise Energy", 1): (SI, None, "sum not on the page"),
    ("Quaise Energy", 2): (VE, 35.0, "one investor's part of the Series B; the whole round's sum is not on an open page"),
    ("Eavor Technologies", 0): (VE, 40.0, "the page gives USD 40 million"),
    ("Eavor Technologies", 1): (SI, None, "sum not on the page"),
    ("Eavor Technologies", 2): (SI, None, "a commitment of up to about C$138 million: Canadian dollars, not converted"),
    ("Rodatherm Energy", 0): (VE, 38.0, ""),
    ("Rodatherm Energy", 1): (GR, None, "$8 million; the page does not name the currency"),
    ("GreenFire Energy", 0): (VE, None, "sum not on the page"),
    ("GreenFire Energy", 1): (SI, None, "sum not on the page"),
    ("Zanskar", 0): (VE, None, "sum not on the round's page"),
    ("Zanskar", 1): (VE, 30.0, ""),
    ("Zanskar", 2): (VE, 115.0, ""),
    ("Zanskar", 3): (PF, 40.0, "a non-recourse development capital facility"),
    ("GA Drilling", 0): (SI, 8.0, ""),
    ("Eden GeoPower", 0): (GR, 3.796672, "a selection"),
    ("Eden GeoPower", 1): (GR, 3.51745, "to a team led by Idaho National Laboratory, of which the company is a member"),
    ("Eden GeoPower", 2): (VE, 12.0, ""),
    ("Eden GeoPower", 3): (GR, 1.4, "a selection"),
    ("Ozark Integrated Circuits", 0): (GR, 1.1, "a selection for award negotiation"),
    ("400C Energy", 0): (GR, 7.8, "up to this sum; a selection for award negotiation"),
    ("Hephae Energy Technology", 0): (FD, 6.345377, ""),
    ("Hephae Energy Technology", 1): (FD, 17.800464, "includes USD 6,300,469.75 from the conversion of SAFEs"),
    ("Bedrock Energy", 0): (FD, 5.349997, ""),
    ("Bedrock Energy", 1): (VE, 8.5, "a headline on the company's news page; kind not stated"),
    ("Bedrock Energy", 2): (VE, 12.0, ""),
    ("Bedrock Energy", 3): (VE, 24.0, "the release says financing and names no series"),
    ("Dandelion Energy", 0): (FD, 1.04, ""), ("Dandelion Energy", 1): (FD, 3.556107, ""),
    ("Dandelion Energy", 2): (FD, 16.075953, ""), ("Dandelion Energy", 3): (FD, 11.999994, ""),
    ("Dandelion Energy", 4): (FD, 30.999942, ""), ("Dandelion Energy", 5): (FD, 69.70381, ""),
    ("Darcy Solutions", 0): (GR, 5.0, "nearly USD 5 million of federal research awards to 3 October 2024"),
    ("Gradient Geothermal", 0): (GR, 2.5, "a selection; the amount subject to negotiation"),
    ("Controlled Thermal Resources", 0): (SI, 100.0, "the page says over USD 100 million"),
    ("Controlled Thermal Resources", 1): (LE, None, "a merger with a listed shell, agreed and not closed; no sum raised given"),
    ("Controlled Thermal Resources", 2): (DE, 245.0, "convertible notes expected to total about this at closing"),
    ("CeraPhi Energy", 0): (VE, None, "more than GBP 2.7 million: pounds, not converted"),
    ("CeraPhi Energy", 1): (GR, None, "over GBP 2 million: pounds, not converted"),
    ("Geothermix", 0): (GR, 2.5, "a selection; the amount subject to negotiation"),
    ("ICE Thermal Harvesting", 0): (VE, None, "sum not on the page"),
    ("ICE Thermal Harvesting", 1): (GR, 1.7, "a selection; the amount subject to negotiation"),
    ("ICE Thermal Harvesting", 2): (PF, 150.0, "a committed facility"),
    ("Ignis Energy", 0): (VE, 13.6, ""),
    ("Quidnet Energy", 0): (GR, 10.0, "a selection"),
    ("Quidnet Energy", 1): (SI, 10.0, ""),
    ("TLS Geothermics", 0): (VE, None, "seed from friends and family; no sum"),
    ("TLS Geothermics", 1): (VE, None, "EUR 200 thousand: euros, not converted"),
}
HEPHAE_SAFE = 6.30046975  # USD million of the 2026 filing that is converted SAFEs, S259

ALIAS = {
    "Breakthrough Energy Ventures Select Fund I, L.P.": "Breakthrough Energy Ventures",
    "DCVC Climate Select L.P.": "DCVC", "DCVC Climate Select, L.P.": "DCVC",
    "Congruent Continuity Fund I, LP": "Congruent Continuity Fund I",
    "Technology Impact Growth Fund II, L.P.": "Technology Impact Growth Fund II",
    "Energy Climate Capital I, LLC": "Energy Climate Capital I",
    "Devon Technology Ventures Holdings, L.L.C.": "Devon Technology Ventures",
    "Centaurus": "Centaurus Capital",
    "Nabors": "Nabors Industries",
    "Grantham Foundation for the Protection of the Environment": "Grantham Foundation",
    "Grantham Foundation for the Protection of The Environment": "Grantham Foundation",
    "ClearSky Fund IV": "ClearSky",
    "Obvious": "Obvious Ventures",
    "Ormat": "Ormat Technologies",
    "U.S. Department of Energy": "US Department of Energy",
    "Department of Energy": "US Department of Energy",
    "Geothermal Technologies Office": "US Department of Energy",
    "Chubu Electric Power Co., Inc.": "Chubu Electric Power",
}
# investors that a checked record names for a round whose investors field is empty
EXTRA_LINKS = [
    ("Aligned Climate Capital", "XGS Energy", "2025-02", "initial investment", "S210"),
    ("Aligned Climate Capital", "Darcy Solutions", "undated", "Series B, co-lead (the company's release carries no date)", "S272"),
    ("B\u00fcetigen", "Darcy Solutions", "undated", "Series B, co-lead (the company's release carries no date)", "S272"),
]
KIND = {  # what kind of money, where a page read says
    "Nabors Industries": ("a listed drilling contractor (NYSE: NBR)", "S218"),
    "Helmerich & Payne": ("an oilfield services provider, as Fervo's prospectus calls it", "S201"),
    "Centaurus Capital": ("an investment firm founded by John Arnold", "S214"),
    "US Department of Energy": ("a government", "S215"),
    "ARPA-E": ("a government agency for advanced energy research", "S242"),
    "Grantham Foundation": ("a foundation, by its name; no page of its own was read", ""),
    "TechEnergy Ventures": ("not stated on the pages read", ""),
    "Safar Partners": ("not stated on the pages read; its own site could not be read", ""),
    "Aligned Climate Capital": ("an investor with a portfolio page of its own; kind not stated there", "S210"),
}

# ---------------------------------------------------------------- figures from cited pages
FERVO_SPLIT = 0.7194           # reverse stock split, S201
FERVO_SERIES = [               # series, when sold, issue price a share (USD), carrying value (USD thousand), S201
    ("Series A", "not given in the passage read", 0.77, 11250),
    ("Series A-1", "not given in the passage read", 0.05, 1897),
    ("Series B", "not given in the passage read", 1.15, 28324),
    ("Series C-1", "not given in the passage read", 2.53, 110100),
    ("Series C-2", "not given in the passage read", 2.03, 12665),
    ("Series C-3", "not given in the passage read", 1.69, 18021),
    ("Series D-1", "February 2024", 2.53, 232753),
    ("Series D-2", "February 2024", 2.15, 12025),
    ("Series D-3", "December 2024", 5.28, 133873),
    ("Series D-4", "not given in the passage read", 4.49, 592),
    ("Series E-1", "December 2025", 8.17, 461442),
]
FERVO_PREF_TOTAL = 1022942     # USD thousand, S201
FERVO_PREF_SHARES = 279995     # thousand, S201
FERVO_CONV_SHARES = 201428559  # Class A shares from the conversion, S201
FERVO_PRICES = [("offering price", "2026-05-14", 27.00, "S202"), ("lowest close", "2026-11-05", 7.79, "S106"),
                ("close", "2026-12-23", 17.64, "S106")]
FERVO_SHARES = (287225439, 7795412)   # Class A and Class B on 5 November 2026, S202
IPO_SHARES, IPO_PRICE = 80500000, 27.00

CONTRACTS = [  # seller, buyer, MW, term, what it is, where it stands, source, counted in the niche's sum
    ("Fervo Energy", "Google", 396, "15 years", "power contract, take-or-pay, signed 26 August 2026", "eight blocks under construction; first power expected in the middle of 2028", "S14, S202", "yes"),
    ("Fervo Energy", "Shell, Southern California Edison, NV Energy for Google, Clean Power Alliance and others", 658, "15 years on average", "power contracts signed before the Google contract", "33 MW delivering since 30 September 2026; timing of some Phase II contracts under renegotiation", "S14, S201, S202", "yes"),
    ("Zanskar", "NV Energy, for Amazon's data centers", 100, "not given on the pages open to us", "power that Amazon and NV Energy say they are adding", "NV Energy's agreements with large customers wait for Nevada's commission", "S235, S42", "yes"),
    ("Quaise Energy", "Google", 50, "not published", "power contract, from as early as 2030", "a rig was drilling at Project Obsidian in August 2026", "S144, S218", "yes"),
    ("XGS Energy", "Meta", 150, "not given", "agreement to develop, two phases, fully operational by 2030", "development under way in early 2026", "S212, S211", "no"),
    ("Sage Geosystems", "Meta", 150, "not given", "partnership for up to 150 MW", "first plant, with Ormat in Nevada, to be completed in 2027", "S136, S208", "no"),
    ("Fervo Energy", "Google", 600, "not given", "an option Fervo will offer, about 600 MW", "not a contract", "S14", "no"),
    ("Rodatherm Energy", "Fulcrum Point Holdings", 10, "not given", "memorandum of understanding, 10 MW at first", "pilot loop running; power slated for the first quarter of 2027", "S227", "no"),
    ("Ormat Technologies (incumbent)", "NV Energy, for Google", 150, "15 years after the last project", "portfolio agreement for up to 150 MW", "needs Nevada's commission", "S50", "no"),
]
GOOGLE_REV = (11.9, 7.2)   # USD billion of contracted revenue after and before the Google contract, S14
COST = [  # label, USD per kW, basis, source
    ("Fervo, GeoBlocks 1 to 3, expected total cost", 7000, "reported 9 November 2026", "S14"),
    ("Fervo, the eight blocks for Google", 5500, "a target", "S14"),
    ("Fervo, long term", 3000, "a target", "S14"),
]
WELLS = [  # company, well or project, year, depth in feet, kind of depth, temperature, days, what it is, source
    ("Fervo Energy", "Project Red, its pilot", "", 7500, "vertical", "about 350 F", "", "built", "S201"),
    ("Fervo Energy", "Cape Station Phase I, Utah", "", 9000, "vertical", "about 400 F", "", "built", "S201"),
    ("Fervo Energy", "Sawtooth 7, its 3.0 design", "2026", 19500, "measured", "460 F", "21", "drilled", "S38"),
    ("Mazama Energy", "Newberry, Oregon, first well", "2025", 10350, "not stated", "629 F (331 C)", "", "reservoir created", "S214"),
    ("Mazama Energy", "Newberry, Project Athena", "2026", 10350, "not stated", "target 750 F (400 C)", "15", "drilling on", "S214"),
    ("Rodatherm Energy", "pilot near Milford, Utah", "2026", 9000, "as deep as", "not given", "", "loop running, no power yet", "S227"),
    ("Quaise Energy", "Project Obsidian, Oregon", "2026", None, "", "265 to 365 C at the bottom of the hole", "", "drilling", "S215, S218"),
    ("GreenFire Energy", "Sierra Army Depot, California", "2026", None, "", "target 204 C", "", "selected, to be drilled", "S215"),
]
CAPITAL = [  # category, who, USD million, date, where it stands, source, in the niche's total
    ("listed shares", "Fervo Energy, initial public offering", 2173.5, "2026-05-14", "completed; gross", "S202", "yes"),
    ("project debt", "Fervo Energy, credit facility for Cape Station Phase I", 421.4, "2026-03-06", "at its commitment; USD 287.5 million outstanding on 30 September 2026", "S201, S202", "yes"),
    ("project debt", "Zanskar, development capital facility", 40.0, "2026-04-16", "closed; structured to grow to USD 100 million", "S234", "yes"),
    ("venture rounds", "Sage Geosystems, Series B", 97.0, "2026-01-21", "the page says over USD 97 million", "S209", "yes"),
    ("venture rounds", "Zanskar, Series C", 115.0, "2026-01", "closed", "S234", "yes"),
    ("venture rounds", "Quaise Energy, Series B, the part of one investor", 35.0, "2026-08-27", "the whole round's sum is not on an open page", "S218", "yes"),
    ("venture rounds", "Mazama Energy, new capital with a Series B", 135.0, "2026-09-17", "the Series B alone is not stated", "S214", "yes"),
    ("venture rounds", "Bedrock Energy, financing (heat for buildings)", 24.0, "2026-11-16", "closed", "S263", "yes"),
    ("Form D offerings", "Hephae Energy Technology, less converted SAFEs", round(17.800464 - HEPHAE_SAFE, 1), "2026-06-30", "first sale; USD 17.8 million sold, USD 6.3 million of it converted SAFEs", "S259", "yes"),
    ("federal commitment, not closed", "Department of Energy to Fervo Energy, a loan of up to this sum", 4800.0, "2026-12-16", "conditional; not closed", "S1, S2", "no"),
    ("grants and awards", "Department of Energy, 21 projects selected, up to this sum for the first budget period", 99.0, "2026-09-21", "selections, not awards", "S27", "no"),
    ("convertible debt", "Controlled Thermal Resources, notes held by strategic investors", 245.0, "2026-10-01", "the date is the release's; expected to convert when its merger closes", "S280", "no"),
    ("incumbent, outside the niche", "Ormat Technologies, convertible notes due 2031", 1000.0, "2026-03-20", "completed", "S47", "no"),
    ("incumbent, outside the niche", "Ormat Technologies, 7,117,438 shares at USD 84.30", 600.0, "2026-12-08", "priced", "S3", "no"),
]
OPEN_DATES = [  # date, question, source
    ("2027-01-01", "Do GeoBlocks 2 and 3 of Cape Station reach commercial operation by the date in their contract?", "S14"),
    ("2027-01-16", "Does Plum Acquisition Corp. IV merge with Controlled Thermal Resources or extend its deadline?", "S138"),
    ("2027-03-31", "Does Rodatherm's pilot near Milford make power in the first quarter of 2027?", "S227"),
    ("2027-03-31", "What does Nevada's commission decide on the agreements behind Zanskar's 100 MW and Ormat's up to 150 MW?", "S42, S51"),
    ("2027-09-30", "Does Fervo elect the expansion's part of the federal loan by the date set, and does the loan close?", "S148"),
    ("2027-12-31", "Does Mazama's Project Ceres demonstrate power in 2027, and does Sage's plant with Ormat in Nevada finish?", "S214, S208"),
    ("2028-06-30", "Does first power reach Google from Cape Station in the middle of 2028, with transmission for all 396 MW?", "S14, S202"),
    ("2029-03-31", "Does Controlled Thermal Resources' 50 MW Stage 1 reach commercial operation in the first quarter of 2029?", "S278"),
    ("2030-12-31", "Do Quaise's 50 MW, Zanskar's 100 MW and XGS Energy's 150 MW stand by 2030?", "S144, S235, S212"),
]
BELIEFS = [  # short name, settles when
    ("An engineered reservoir holds its heat and its water for a contract's life", "Fervo's reports on its first blocks through 2027"),
    ("The cost of a kilowatt falls from about USD 7,000 to USD 5,500 by 2028", "the cost Fervo reports for the eight blocks that serve Google, due in 2028"),
    ("Buyers pay a premium for firm power, for 15 years", "a published contract price, or Google's answer on the option of about 600 MW"),
    ("Wires arrive when the plant does", "first power to Google in the middle of 2028"),
    ("Hotter rock gives more power a well", "Mazama's power demonstration in 2027"),
    ("The value collects in the developer, not the toolmaker", "the first sale of a toolmaker in the niche, or a developer's first profit"),
    ("Federal support outlasts the build", "the closing of the loan to Fervo; 30 September 2027"),
    ("There is an exit after Fervo's", "16 January 2027, the deadline of the shell that would list Controlled Thermal Resources"),
]


# ---------------------------------------------------------------- reading
def table_rows(name):
    with open(OUT + name + ".csv", encoding="utf-8", newline="") as f:
        lines = f.readlines()
    i = 0
    while lines[i].startswith("#"):
        i += 1
    return lines[:i], list(csv.DictReader(lines[i:]))


def table_meta(name):
    head, _ = table_rows(name) if name != "nlr_atb_electricity_costs" else (atb_head(), None)
    return [h.strip() for h in head]


def atb_head():
    head = []
    with open(OUT + "nlr_atb_electricity_costs.csv", encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            head.append(line)
    return head


def store():
    with open(STORE, encoding="utf-8") as f:
        return json.load(f)


def write(name, header, rows, notes):
    os.makedirs(CH, exist_ok=True)
    path = os.path.join(CH, P + name + ".csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        for n in notes:
            f.write("# " + n + "\n")
        f.write("# Written " + DAY + " by docs/state/c996/thesis/sums.py --write\n")
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])
    return path


def read(name):
    path = os.path.join(CH, P + name + ".csv")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    i = 0
    while lines[i].startswith("#"):
        i += 1
    return list(csv.DictReader(lines[i:]))


def year_of(date):
    return date[:4] if date[:4].isdigit() else ""


# ---------------------------------------------------------------- writing the data files
def build():
    d = store()
    ups = {s["name"]: s for s in d["startups"]}
    assert list(ups) and set(ups) == set(SEG), set(ups) ^ set(SEG)

    # the rounds, classed
    rc = []
    for name in SEG:
        s = ups[name]
        for i, r in enumerate(s.get("rounds", [])):
            cls, usd, note = CLASS[(name, i)]
            inv = "; ".join(ALIAS.get(x, x) for x in r.get("investors", []))
            counted = "yes" if (cls == VE and usd is not None) else "no"
            rc.append([name, SEG[name][1], r["date"], r["kind"], cls, usd, counted, r.get("lead", ""), inv, note, r["sid"]])
    assert len(rc) == len(CLASS) == sum(len(s.get("rounds", [])) for s in d["startups"])
    write("rounds_class", ["company", "scope", "date", "kind_as_the_page_words_it", "class", "usd_million",
                           "in_venture_total", "lead", "investors", "note", "source"], rc,
          ["Every round of the 29 companies of the thesis, with the class this thesis gives it.",
           "Classes: venture equity, Form D offering, strategic investment, grant or award, project finance, listed equity, debt.",
           "usd_million is empty where the page gives no sum or a sum in another currency; in_venture_total is yes for a venture equity round with a sum in USD.",
           "Source: the checked startup records of 24 December 2026; each row's source id is in the thesis's references."])

    # by year and by company
    years = collections.OrderedDict()
    for r in rc:
        y = year_of(r[2])
        years.setdefault(y, {"ve": 0.0, "ve_n": 0, "ve_fervo": 0.0, "fd": 0.0, "fd_n": 0, "nosum": 0})
        if r[4] == VE and r[5] is not None:
            years[y]["ve"] += r[5]
            years[y]["ve_n"] += 1
            if r[0] == "Fervo Energy":
                years[y]["ve_fervo"] += r[5]
        elif r[4] == VE:
            years[y]["nosum"] += 1
        elif r[4] == FD:
            years[y]["fd"] += r[5]
            years[y]["fd_n"] += 1
    rows = []
    for y in sorted(years):
        v = years[y]
        rows.append([y, round(v["ve"], 1), v["ve_n"], round(v["ve_fervo"], 1), round(v["ve"] - v["ve_fervo"], 1),
                     v["nosum"], round(v["fd"], 1), v["fd_n"]])
    write("rounds_year", ["year", "venture_equity_usd_million", "rounds_counted", "of_which_fervo_usd_million",
                          "without_fervo_usd_million", "venture_rounds_with_no_usd_sum", "form_d_usd_million",
                          "form_d_offerings"], rows,
          ["Venture equity rounds with a sum in USD on an open page, by year of the round, and Form D offerings by year of first sale.",
           "The 29 companies of the thesis; from charts/geothermal_2026_rounds_class.csv.",
           "A Form D gives a sum sold and a date of first sale, not the investors; Hephae's filing of 2026 includes USD 6.3 million of converted SAFEs."])
    comp = collections.OrderedDict()
    for name in SEG:
        comp[name] = {"ve": 0.0, "n": 0, "nosum": 0, "fd": 0.0, "last": ""}
    for r in rc:
        c = comp[r[0]]
        if r[4] == VE and r[5] is not None:
            c["ve"] += r[5]
            c["n"] += 1
        elif r[4] == VE:
            c["nosum"] += 1
        elif r[4] == FD:
            c["fd"] += r[5]
        if r[4] in (VE, FD):
            c["last"] = r[2]
    rows = [[n, SEG[n][0], SEG[n][1], round(c["ve"], 1), c["n"], c["nosum"], round(c["fd"], 1), c["last"]]
            for n, c in comp.items()]
    write("rounds_company", ["company", "segment", "scope", "venture_equity_usd_million", "rounds_counted",
                             "venture_rounds_with_no_usd_sum", "form_d_usd_million", "latest_round_or_offering"], rows,
          ["Venture equity with a sum in USD on an open page, and Form D offerings, by company, on the whole gathered history.",
           "From charts/geothermal_2026_rounds_class.csv. A company with 0 has no such round on a page read, which is not the same as no money."])

    # investors in two or more companies
    links = collections.OrderedDict()
    for r in rc:
        for inv in [x for x in r[8].split("; ") if x]:
            links.setdefault(inv, []).append((r[0], r[2], r[4], r[10]))
    for inv, co, date, kind, sid in EXTRA_LINKS:
        links.setdefault(inv, []).append((co, date, kind, sid))
    rows = []
    for inv, ls in links.items():
        cos = []
        for l in ls:
            if l[0] not in cos:
                cos.append(l[0])
        if len(cos) >= 2:
            k = KIND.get(inv, ("not stated on the pages read", ""))
            rows.append([inv, len(cos), len(ls), "; ".join(cos),
                         "; ".join("%s %s (%s)" % (l[0], l[1], l[2]) for l in ls),
                         k[0], ", ".join(sorted(set(l[3] for l in ls) | ({k[1]} if k[1] else set())))])
    rows.sort(key=lambda r: (-r[1], -r[2], r[0]))
    write("investors_multi", ["investor", "companies", "rounds_or_awards", "which_companies", "which_rounds",
                              "kind_of_money", "sources"], rows,
          ["Investors and funders that a round's own page names in two or more of the 29 companies.",
           "From charts/geothermal_2026_rounds_class.csv, after the alias table of sums.py; Aligned Climate Capital is added from its own portfolio page and a company's undated release.",
           "A round on a closed host is not counted, so the list is a floor."])

    # the map, the origins, the cards
    write("map_segments", ["company", "segment", "scope", "why_at_the_edge"],
          [[n, v[0], v[1], v[2]] for n, v in SEG.items()],
          ["The 29 companies of the thesis, each in one segment of the chain, core or edge.",
           "Segments and scope are this thesis's own; the reason for the edge is from each company's checked record."])
    rows = []
    for n in SEG:
        o = ORIGIN.get(n, ("not given on its pages", ""))
        rows.append([n, SEG[n][1], PLACE[n][0], PLACE[n][1], FOUNDED.get(n, ""), o[0], o[1]])
    write("origins_place", ["company", "scope", "place", "place_group", "founded", "came_out_of", "source_of_origin"], rows,
          ["Place and year founded of the 29 companies, and what a page says each came out of.",
           "From the checked startup records of 24 December 2026; an empty year is not given on the pages read."])
    cells = ["place", "founded", "founders", "problem", "solution", "people", "raised_total", "status", "us_work"]
    rows = []
    for n in SEG:
        row = [n, SEG[n][0], SEG[n][1]]
        for c in cells:
            v = ups[n]["cells"].get(c)
            row += [v["value"], v["sid"], v.get("as_of", "")] if isinstance(v, dict) else ["not given on its pages", "", ""]
        rows.append(row)
    head = ["company", "segment", "scope"]
    for c in cells:
        head += [c, c + "_source", c + "_as_of"]
    write("startups_card", head, rows,
          ["The profile of each of the 29 companies: every field as it was read on its page, with the page's source id and date.",
           "From the checked startup records of 24 December 2026."])

    # T1: additions by year, with the year under way from T4
    _, t1 = table_rows(TABLES["T1"])
    by = collections.OrderedDict()
    for r in t1:
        by.setdefault(r["ts_utc"][:4], {})[r["variable"]] = float(r["value"])
    rows = [[y, v["added_mw"], int(v["units"]), "T1"] for y, v in by.items()]
    _, t4 = table_rows(TABLES["T4"])
    geo = [r for r in t4 if r["energy_source"] == "GEO"]
    new26 = [r for r in geo if r["operating_year"] == "2026"]
    rows.append(["2026 to November", round(sum(float(r["nameplate_mw"]) for r in new26), 1), len(new26), "T4"])
    write("additions_annual", ["year", "added_nameplate_mw", "units", "table"], rows,
          ["Geothermal generating units started in the United States by year, nameplate MW, 2001 to 2025, and the year under way.",
           "Sources: ERW table geothermal_additions_annual (T1), built from EIA-860M; 2026 from eia860m_operating_generators (T4), the list as of November 2026.",
           "https://www.eia.gov/electricity/data/eia860m/"])

    # T4: the fleet by operator
    ops = collections.defaultdict(lambda: [0.0, 0])
    for r in geo:
        ops[r["operator"]][0] += float(r["net_summer_mw"] or 0)
        ops[r["operator"]][1] += 1
    rows = [[k, round(v[0], 1), v[1]] for k, v in sorted(ops.items(), key=lambda x: -x[1][0])]
    write("fleet_operators", ["operator", "net_summer_mw", "units"], rows,
          ["Operating geothermal generators in the United States by operator name, net summer MW, as of November 2026.",
           "Source: ERW table eia860m_operating_generators (T4), EIA-860M, https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx"])
    sts = collections.defaultdict(lambda: [0.0, 0])
    for r in geo:
        sts[r["state"]][0] += float(r["net_summer_mw"] or 0)
        sts[r["state"]][1] += 1
    write("fleet_states", ["state", "net_summer_mw", "units"],
          [[k, round(v[0], 1), v[1]] for k, v in sorted(sts.items(), key=lambda x: -x[1][0])],
          ["Operating geothermal generators in the United States by state, net summer MW, as of November 2026.",
           "Source: ERW table eia860m_operating_generators (T4), EIA-860M, https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx"])
    _, t5 = table_rows(TABLES["T5"])
    pl = [r for r in t5 if r["energy_source"] == "GEO"]
    write("planned_units", ["plant", "operator", "state", "nameplate_mw", "status", "planned_operation"],
          [[r["name"], r["operator"], r["state"], float(r["nameplate_mw"]), r["eia_status_label"], r["planned_operation_date"][:7]] for r in pl],
          ["Planned geothermal generators in the United States, as of November 2026.",
           "Source: ERW table eia860m_planned_generators (T5), EIA-860M, https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx"])

    # T2: grid requests by year of entry
    _, t2 = table_rows(TABLES["T2"])
    g = [r for r in t2 if r["type_clean"] == "Geothermal" and r["region"] in ("West", "CAISO")]
    groups = [("2001 to 2005", 2001, 2005), ("2006 to 2010", 2006, 2010), ("2011 to 2015", 2011, 2015),
              ("2016 to 2020", 2016, 2020), ("2021 to 2024", 2021, 2024), ("2025", 2025, 2025)]
    rows = []
    for label, a, b in groups:
        sel = [r for r in g if r["q_year"] and a <= int(float(r["q_year"])) <= b]
        mw = lambda st: round(sum(float(r["capacity_mw"] or 0) for r in sel if r["status"] in st), 1)
        rows.append([label, len(sel), round(sum(float(r["capacity_mw"] or 0) for r in sel), 1), mw(("operating",)),
                     mw(("withdrawn",)), mw(("active", "suspended", "")),
                     len([r for r in sel if r["status"] == "operating"]), len([r for r in sel if r["status"] == "withdrawn"])])
    nve = [r for r in g if r["q_year"] and int(float(r["q_year"])) == 2025 and r["lbnl_entity"] == "NVE"]
    write("queue_entered", ["entered", "requests", "mw_requested", "mw_operating", "mw_withdrawn", "mw_still_open",
                            "requests_operating", "requests_withdrawn"], rows,
          ["Requests for a grid connection whose type is geothermal alone, in the West and CAISO, by the year they entered, as each stood at the end of 2025.",
           "Still open is active, suspended or of unknown status. One operating request of 13.0 MW has no year of entry and is left out.",
           "Of the 2025 requests, %d for %.1f MW are at NV Energy." % (len(nve), sum(float(r["capacity_mw"]) for r in nve)),
           "Source: ERW table lbnl_interconnection_queue (T2), Berkeley Lab and GridTracker, Queued Up: 2026 Edition (CC BY 4.0), https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx"])

    # T3: cost a kW, reported, targeted and modelled
    want = {"hydroflash": "NLR baseline 2026, conventional flash plant", "nfegsbinary": "NLR baseline 2026, near-field enhanced binary plant",
            "deepegsbinary": "NLR baseline 2026, deep enhanced binary plant"}
    got, low = {}, None
    with open(OUT + TABLES["T3"] + ".csv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(itertools.dropwhile(lambda l: l.startswith("#"), f)):
            if not r["entity"].startswith("nlr_atb_2025:geothermal:"):
                continue
            key = r["entity"].split(":")[2]
            if r["ts_utc"][:4] == "2026" and r["entity"].endswith(":moderate") and key in want:
                got[(key, r["variable"])] = float(r["value"])
            if r["variable"] == "capex" and (low is None or float(r["value"]) < low[0]):
                low = (float(r["value"]), r["entity"], r["ts_utc"][:4])
    rows = [[a, b, c, s, "", ""] for a, b, c, s in COST]
    for key, label in want.items():
        rows.append([label, round(got[(key, "capex")]), "modelled, moderate case, dollars of 2023, no tax credit", "T3",
                     round(got[(key, "lcoe")], 1), round(got[(key, "fixed_om")], 1)])
    rows.append(["NLR baseline, lowest geothermal capital cost in any case and year to 2060 (%s, %s)" % (low[1].split(":")[2], low[2]),
                 round(low[0]), "modelled, advanced case, dollars of 2023", "T3", "", ""])
    write("cost_kw", ["what", "usd_per_kw", "basis", "source", "modelled_cost_usd_per_mwh", "modelled_fixed_operating_cost_usd_per_kw_year"], rows,
          ["What a kilowatt of new geothermal plant costs: reported, targeted and modelled.",
           "Sources: Fervo Energy's third quarter 2026 release (S14); ERW table nlr_atb_electricity_costs (T3), NLR 2025 Electricity Annual Technology Baseline, https://atb.nrel.gov/electricity/"])

    # figures entered from cited pages
    write("wells_ladder", ["company", "well_or_project", "year", "depth_feet", "kind_of_depth", "temperature", "days_to_depth", "what_it_is", "source"],
          [list(w) for w in WELLS],
          ["Depth, temperature and drilling days that companies of the niche and the Department of Energy give for their wells.",
           "Each figure is the company's or the agency's own, on the page of its source id; none was measured by a third party on a page read."])
    rows = []
    for name, when, price, carry in FERVO_SERIES:
        rows.append([name, when, price, round(price / FERVO_SPLIT, 2), carry, "S201"])
    for label, date, price, sid in FERVO_PRICES:
        rows.append([label, date, "", price, "", sid])
    write("fervo_shareprice", ["series_or_price", "when", "issue_price_usd", "price_on_listed_share_basis_usd", "carrying_value_usd_thousand", "source"], rows,
          ["Fervo Energy: the price a share of each series of preferred stock, set on the basis of the listed share, and the share's price since the listing.",
           "The listed-share basis divides the issue price by 0.7194, the reverse stock split of the prospectus (S201); each preferred share converted into one share before the split.",
           "Sources: Fervo Energy's prospectus (S201), https://www.sec.gov/Archives/edgar/data/1853868/000162828026034849/fervoenergy-424b4.htm ; closing prices from Stock Analysis (S106), https://stockanalysis.com/stocks/frvo/history/"])
    write("capital_category", ["category", "who", "usd_million", "date", "where_it_stands", "source", "in_niche_total"],
          [list(c) for c in CAPITAL],
          ["Money raised or committed in the twelve months from 24 December 2025 to 24 December 2026, by category.",
           "in_niche_total is yes for money raised or committed by one of the 29 companies with a sum in USD on an open page; a commitment not closed, a selection and the incumbent's issues are shown and not added."])
    write("contracts_buyers", ["seller", "buyer", "mw", "term", "what_it_is", "where_it_stands", "source", "in_niche_sum"],
          [list(c) for c in CONTRACTS],
          ["Power contracts, agreements and options between companies of the niche and named buyers, with the incumbent's one agreement of 2026 for comparison.",
           "in_niche_sum is yes for a contract or announced purchase with a named buyer and a capacity; an agreement to develop, a partnership, an option and a memorandum are shown and not added."])
    write("beliefs_table", ["belief", "what_would_settle_it"], [list(b) for b in BELIEFS],
          ["The beliefs a backer of the niche would have to hold, and the dated fact that would settle each. The evidence for and against is in the thesis."])
    write("open_dates", ["date", "question", "source"], [list(o) for o in OPEN_DATES],
          ["The open questions of the niche that carry a date, in order of date."])

    # the scoreboard of page 1
    s = sums(quiet=True)
    rows = [
        ["companies in the thesis", 29, "count", "the checked startup records"],
        ["of them core", s["core"], "count", "charts/geothermal_2026_map_segments.csv"],
        ["venture equity rounds with a sum in USD", s["ve_total"], "USD million", "charts/geothermal_2026_rounds_class.csv"],
        ["of it Fervo Energy", s["ve_fervo"], "USD million", "charts/geothermal_2026_rounds_class.csv"],
        ["raised or committed in the twelve months, the niche", s["cap_total"], "USD million", "charts/geothermal_2026_capital_category.csv"],
        ["contracted to named buyers, the niche", s["mw_niche"], "MW", "charts/geothermal_2026_contracts_buyers.csv"],
        ["in operation at Fervo Energy", 36, "MW", "S14"],
        ["built in the United States, 2001 to 2025", s["added_total"], "MW nameplate", "T1"],
        ["cost of the first blocks", 7000, "USD per kW", "S14"],
    ]
    write("niche_scoreboard", ["what", "value", "unit", "source"], rows,
          ["The niche in nine numbers, each from a data file of this thesis, an ERW table or a cited page."])


# ---------------------------------------------------------------- the sums
def sums(quiet=False):
    out = {}
    lines = []

    def p(label, value, how=""):
        lines.append("%-68s %s%s" % (label, value, ("   [" + how + "]") if how else ""))

    seg = read("map_segments")
    out["core"] = len([r for r in seg if r["scope"] == "core"])
    p("companies / core / edge", "%d / %d / %d" % (len(seg), out["core"], len(seg) - out["core"]))
    for s, n in collections.Counter(r["segment"] for r in seg).items():
        p("  segment: " + s, n)
    rc = read("rounds_class")
    p("rounds in the class file", len(rc))
    for c, n in collections.Counter(r["class"] for r in rc).items():
        p("  class: " + c, n)
    ve = [r for r in rc if r["in_venture_total"] == "yes"]
    out["ve_total"] = round(sum(float(r["usd_million"]) for r in ve), 1)
    out["ve_fervo"] = round(sum(float(r["usd_million"]) for r in ve if r["company"] == "Fervo Energy"), 1)
    p("venture equity rounds with a USD sum: count, USD million", "%d, %.1f" % (len(ve), out["ve_total"]))
    p("  of it Fervo, and its share", "%.1f, %.1f%%" % (out["ve_fervo"], 100 * out["ve_fervo"] / out["ve_total"]), "368.3 + 462.0")
    p("  companies with at least one counted round", len(set(r["company"] for r in ve)))
    core_ve = round(sum(float(r["usd_million"]) for r in ve if r["scope"] == "core"), 1)
    p("  core companies, edge companies", "%.1f, %.1f" % (core_ve, out["ve_total"] - core_ve))
    nosum = [r for r in rc if r["class"] == "venture equity" and r["in_venture_total"] == "no"]
    p("venture equity rounds left out for want of a USD sum", len(nosum), "; ".join("%s %s" % (r["company"], r["date"]) for r in nosum))
    fd = [r for r in rc if r["class"] == "Form D offering"]
    fdsum = sum(float(r["usd_million"]) for r in fd)
    p("Form D offerings: count, USD million sold", "%d, %.1f" % (len(fd), fdsum))
    p("  less Hephae's converted SAFEs", "%.1f" % (fdsum - HEPHAE_SAFE), "%.1f - %.1f" % (fdsum, HEPHAE_SAFE))
    for co in ("Dandelion Energy", "Fervo Energy", "Hephae Energy Technology", "Bedrock Energy"):
        p("  Form D, " + co, "%.1f" % sum(float(r["usd_million"]) for r in fd if r["company"] == co))
    p("Hephae, 2026 filing less converted SAFEs", "%.1f" % (17.800464 - HEPHAE_SAFE))
    p("Hephae, both filings without the SAFEs twice", "%.1f" % (6.345377 + 17.800464 - HEPHAE_SAFE))
    fervo_rounds = 26.323996 + 138.220593 + 368.3 + 462.0
    p("Fervo, two Forms D and Series D and E", "%.1f" % fervo_rounds, "26.3 + 138.2 + 368.3 + 462.0")
    for r in read("rounds_year"):
        p("  year %s: venture USD m / rounds / Fervo / without Fervo / no sum / Form D / offerings" % r["year"],
          " / ".join([r["venture_equity_usd_million"], r["rounds_counted"], r["of_which_fervo_usd_million"],
                      r["without_fervo_usd_million"], r["venture_rounds_with_no_usd_sum"], r["form_d_usd_million"], r["form_d_offerings"]]))
    rcomp = read("rounds_company")
    p("companies with no counted venture round and no Form D", len([r for r in rcomp if float(r["venture_equity_usd_million"]) == 0 and float(r["form_d_usd_million"]) == 0]))
    for r in sorted(rcomp, key=lambda r: -float(r["venture_equity_usd_million"])):
        if float(r["venture_equity_usd_million"]) > 0:
            p("  " + r["company"], "%s in %s rounds; %s without a sum" % (r["venture_equity_usd_million"], r["rounds_counted"], r["venture_rounds_with_no_usd_sum"]))

    bseg = collections.OrderedDict()
    for r in rcomp:
        key = "Build and run the wells" if r["segment"].startswith("Build") else r["segment"]
        bseg[key] = bseg.get(key, 0.0) + float(r["venture_equity_usd_million"])
    for k, v in bseg.items():
        if v:
            p("  venture equity by segment: " + k, "%.1f (%.1f%%)" % (v, 100 * v / out["ve_total"]))

    inv = read("investors_multi")
    p("investors and funders in two or more companies", len(inv))
    for r in inv:
        p("  " + r["investor"], "%s companies, %s rounds or awards: %s" % (r["companies"], r["rounds_or_awards"], r["which_companies"]))

    org = read("origins_place")
    for g, n in collections.Counter(r["place_group"] for r in org).most_common():
        p("  place group: " + g, n)
    p("  Houston", len([r for r in org if r["place"].startswith("Houston")]))
    yrs = [int(r["founded"]) for r in org if r["founded"]]
    p("founding year given / not given", "%d / %d" % (len(yrs), len(org) - len(yrs)))
    p("  founded to 2014 / 2017 to 2018 / 2020 to 2022 / 2024", "%d / %d / %d / %d" % (
        len([y for y in yrs if y <= 2014]), len([y for y in yrs if 2017 <= y <= 2018]),
        len([y for y in yrs if 2020 <= y <= 2022]), len([y for y in yrs if y == 2024])))
    cards = read("startups_card")
    for c in ("people", "raised_total", "founders", "founded", "place", "status"):
        p("  cards with %s given" % c, len([r for r in cards if r[c] != "not given on its pages"]))

    add = read("additions_annual")
    hist = [r for r in add if r["table"] == "T1"]
    out["added_total"] = round(sum(float(r["added_nameplate_mw"]) for r in hist), 1)
    top = max(hist, key=lambda r: float(r["added_nameplate_mw"]))
    p("units started 2001 to 2025: MW, units, largest year", "%.1f, %d, %s (%s)" % (
        out["added_total"], sum(int(r["units"]) for r in hist), top["added_nameplate_mw"], top["year"]))
    p("  2026 to November", "%s MW in %s unit(s)" % (add[-1]["added_nameplate_mw"], add[-1]["units"]))
    con = read("contracts_buyers")
    out["mw_niche"] = sum(int(r["mw"]) for r in con if r["in_niche_sum"] == "yes")
    fervo_mw = sum(int(r["mw"]) for r in con if r["in_niche_sum"] == "yes" and r["seller"] == "Fervo Energy")
    p("contracted to named buyers, the niche, MW", out["mw_niche"], "396 + 658 + 100 + 50")
    p("  Fervo's MW and share", "%d, %.1f%%" % (fervo_mw, 100.0 * fervo_mw / out["mw_niche"]))
    p("  the sum against 2001 to 2025 additions", "%.1f%%" % (100.0 * out["mw_niche"] / out["added_total"]))
    p("  396 MW against the largest year", "%.2f times" % (396 / float(top["added_nameplate_mw"])))
    google = 396 + 50
    p("  Google's MW in the sum, without its part of the 658", "%d, %.1f%%" % (google, 100.0 * google / out["mw_niche"]), "396 + 50")
    fl = read("fleet_operators")
    tot = sum(float(r["net_summer_mw"]) for r in fl)
    top4 = sum(float(r["net_summer_mw"]) for r in fl[:4])
    p("fleet: units, operators, net summer MW", "%d, %d, %.1f" % (sum(int(r["units"]) for r in fl), len(fl), tot))
    p("  four largest operators, MW and share", "%.1f, %.1f%%" % (top4, 100 * top4 / tot), " + ".join(r["net_summer_mw"] for r in fl[:4]))
    p("  niche contracts against the fleet", "%.1f%%" % (100.0 * out["mw_niche"] / tot))
    p("  each of the four as a share of the fleet", "; ".join("%.1f%%" % (100 * float(r["net_summer_mw"]) / tot) for r in fl[:4]))
    p("  Nevada agreements waiting, MW", 100 + 150, "100 + 150")
    fst = read("fleet_states")
    p("  fleet by state", "; ".join("%s %s MW in %s" % (r["state"], r["net_summer_mw"], r["units"]) for r in fst))
    two = sum(float(r["net_summer_mw"]) for r in fst[:2])
    p("  two largest states, MW and share", "%.1f, %.1f%%" % (two, 100 * two / tot))
    pl = read("planned_units")
    p("planned units: count, MW, of it Cape Station", "%d, %.1f, %.1f" % (len(pl), sum(float(r["nameplate_mw"]) for r in pl),
                                                                          sum(float(r["nameplate_mw"]) for r in pl if r["plant"].startswith("Cape"))))
    q = read("queue_entered")
    old = q[:4]
    req = sum(float(r["mw_requested"]) for r in old)
    opm = sum(float(r["mw_operating"]) for r in old)
    wd = sum(float(r["mw_withdrawn"]) for r in old)
    p("grid requests 2001 to 2020: count, MW, operating, withdrawn", "%d, %.1f, %.1f (%.1f%%), %.1f (%.1f%%)" % (
        sum(int(r["requests"]) for r in old), req, opm, 100 * opm / req, wd, 100 * wd / req))
    p("  2025: requests, MW, and against the fleet", "%s, %s, %.2f times" % (q[-1]["requests"], q[-1]["mw_requested"], float(q[-1]["mw_requested"]) / tot))
    for r in q:
        p("  entered " + r["entered"], "%s requests, %s MW; operating %s, withdrawn %s, open %s" % (
            r["requests"], r["mw_requested"], r["mw_operating"], r["mw_withdrawn"], r["mw_still_open"]))

    cap = read("capital_category")
    inn = [r for r in cap if r["in_niche_total"] == "yes"]
    out["cap_total"] = round(sum(float(r["usd_million"]) for r in inn), 1)
    p("twelve months, the niche, raised or committed, USD million", out["cap_total"], " + ".join(r["usd_million"] for r in inn))
    for c in collections.OrderedDict((r["category"], 0) for r in inn):
        v = sum(float(r["usd_million"]) for r in inn if r["category"] == c)
        p("  " + c, "%.1f (%.1f%%), %d rows" % (v, 100 * v / out["cap_total"], len([r for r in inn if r["category"] == c])))
    fv = sum(float(r["usd_million"]) for r in inn if r["who"].startswith("Fervo"))
    p("  Fervo's part and share", "%.1f, %.1f%%" % (fv, 100 * fv / out["cap_total"]), "2,173.5 + 421.4")
    p("  federal commitment against the niche's total", "%.2f times" % (4800 / out["cap_total"]))
    p("Fervo offering, gross", "%.1f" % (IPO_SHARES * IPO_PRICE / 1e6), "80,500,000 x 27.00")
    p("Ormat share sale, gross", "%.1f" % (7117438 * 84.30 / 1e6), "7,117,438 x 84.30")
    p("Ormat, both issues", "%.1f" % (1000 + 7117438 * 84.30 / 1e6), "1,000 + 600.0")
    p("venture equity without Fervo, all years", "%.1f" % (out["ve_total"] - out["ve_fervo"]), "1,423.4 - 830.3")
    p("Form D offerings, 2017 to 2020", "%.1f" % sum(float(r["usd_million"]) for r in fd if r["date"][:4] in ("2017", "2018", "2019", "2020")))

    fs = read("fervo_shareprice")
    ser = [r for r in fs if r["issue_price_usd"]]
    px = {r["series_or_price"]: float(r["price_on_listed_share_basis_usd"]) for r in fs if not r["issue_price_usd"]}
    p("Fervo preferred: sum of carrying values, USD thousand", sum(int(r["carrying_value_usd_thousand"]) for r in ser), "prospectus total %d" % FERVO_PREF_TOTAL)
    grp = collections.OrderedDict()
    for r in ser:
        grp.setdefault(r["series_or_price"].split("-")[0], 0)
        grp[r["series_or_price"].split("-")[0]] += int(r["carrying_value_usd_thousand"])
    p("  by series, USD million", "; ".join("%s %.1f" % (k, v / 1000.0) for k, v in grp.items()))
    p("  preferred shares x 0.7194, thousand", "%.0f" % (FERVO_PREF_SHARES * FERVO_SPLIT), "the prospectus gives %d shares for the conversion" % FERVO_CONV_SHARES)
    for r in ser:
        b = float(r["price_on_listed_share_basis_usd"])
        p("  %s: listed-share basis; x at 27.00; at 7.79; at 17.64" % r["series_or_price"],
          "%.2f; %.1f; %.2f; %.2f" % (b, px["offering price"] / b, px["lowest close"] / b, px["close"] / b), "%s / 0.7194" % r["issue_price_usd"])
    sh = sum(FERVO_SHARES)
    p("Fervo shares, both classes", sh, "287,225,439 + 7,795,412")
    for label, v in px.items():
        p("  value of all shares at the %s, USD million" % label, "%.1f" % (sh * v / 1e6))
    p("  fall from 27.00 to 7.79; from 27.00 to 17.64", "%.1f%%; %.1f%%" % (100 * (1 - 7.79 / 27), 100 * (1 - 17.64 / 27)))

    added = GOOGLE_REV[0] - GOOGLE_REV[1]
    gwh = 396 * 8760 * 15 / 1000.0
    p("Google contract: revenue added, USD billion", "%.1f" % added, "11.9 - 7.2")
    p("  energy at full output over 15 years, GWh", "%.0f" % gwh, "396 x 8,760 x 15")
    p("  floor price, USD per MWh", "%.1f" % (added * 1e9 / (gwh * 1000)))
    kwy = added * 1e9 / (396000 * 15)
    p("  revenue a kW a year at full output, USD", "%.0f" % kwy)
    p("  that as a share of 7,000 and of 5,500", "%.1f%%, %.1f%%" % (100 * kwy / 7000, 100 * kwy / 5500))
    p("  years of gross revenue to equal 7,000 and 5,500", "%.1f, %.1f" % (7000 / kwy, 5500 / kwy))
    ck = read("cost_kw")
    mod = [r for r in ck if r["modelled_fixed_operating_cost_usd_per_kw_year"]]
    for r in ck:
        p("  cost a kW: " + r["what"][:60], r["usd_per_kw"])
    egs = [r for r in mod if "enhanced" in r["what"]]
    p("  7,000 below the two modelled enhanced plants", "; ".join("%.1f%%" % (100 * (1 - 7000 / float(r["usd_per_kw"]))) for r in egs))
    p("  modelled fixed operating cost as a share of the revenue a kW", "; ".join("%.1f%%" % (100 * float(r["modelled_fixed_operating_cost_usd_per_kw_year"]) / kwy) for r in egs))
    p("  cost of blocks 1 to 3 at 7,000 a kW, USD million", "%.0f" % (99000 * 7000 / 1e6), "99 MW x 7,000")
    p("  cost of the 400 MW at 5,500 and at 7,000, USD million", "%.0f, %.0f" % (400000 * 5500 / 1e6, 400000 * 7000 / 1e6))
    # Coso, from Ormat's release of 2 December 2026 (S7): base price 340, revenue 60.7, EBITDA 14 (USD million), 105 MW average net output
    p("Coso: price over 2025 EBITDA; revenue a MWh; price a kW of average output", "%.1f times; %.1f; %.0f" % (
        340 / 14.0, 60.7e6 / (105 * 8760), 340e6 / 105000), "340 / 14; 60.7 million / (105 x 8,760); 340 million / 105,000")
    p("open questions with a date", len(read("open_dates")))
    p("beliefs", len(read("beliefs_table")))
    p("wells in the ladder", len(read("wells_ladder")))
    if not quiet:
        print("\n".join(lines))
    return out


if __name__ == "__main__":
    if "--write" in sys.argv:
        # the scoreboard needs the other files first
        try:
            build()
        except FileNotFoundError:
            raise
        print("data files written to", CH)
    else:
        sums()
