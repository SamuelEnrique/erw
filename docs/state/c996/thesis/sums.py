"""Next-generation geothermal in the United States, thesis of 24 December 2026, version 2: the data files and the sums.

  python docs/state/c996/thesis/sums.py --write   writes every data file under docs/state/c996/thesis/charts/
  python docs/state/c996/thesis/sums.py           reads the data files and prints every worked-out figure and count

Run from the repository root. The data files come from the checked startup records
(docs/state/c996/store/startups_checked.json), from five ERW tables and from figures on cited pages, entered
below with their source ids. Nothing is estimated or filled in. The one file of press reports
(geothermal_2026_rounds_reported.csv) belongs to the annex, not to the thesis, and is written from the block
marked ANNEX at the end of the entries.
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
TABLE_NOTES = {
    "T1": ("ERW table geothermal_additions_annual", "Geothermal generating units started in the United States by year, 2001 to 2025, derived from EIA-860M", "https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx", "2026-11-25"),
    "T2": ("ERW table lbnl_interconnection_queue", "Requests for a grid connection through the end of 2025, Berkeley Lab and GridTracker, Queued Up: 2026 Edition (CC BY 4.0)", "https://eta-publications.lbl.gov/sites/default/files/2026-05/lbnl_ix_queue_data_file_thru2025.xlsx", "2026-10-02"),
    "T3": ("ERW table nlr_atb_electricity_costs", "Projected costs by technology and year, 2023 to 2060, dollars of 2023, National Laboratory of the Rockies, 2025 Electricity Annual Technology Baseline v1.0.0", "https://atb.nrel.gov/electricity/", "2026-10-21"),
    "T4": ("ERW table eia860m_operating_generators", "Operating generators of the United States as of November 2026, EIA-860M", "https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx", "2026-12-23"),
    "T5": ("ERW table eia860m_planned_generators", "Planned generators of the United States as of November 2026, EIA-860M", "https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx", "2026-12-23"),
}

# ---------------------------------------------------------------- scope and segments
# One scope rule (pages 1 and 2 of the thesis): a company is in the niche when its product or project makes
# geothermal power from a resource that conventional practice could not find or could not use (an engineered
# reservoir, a closed loop, a hidden system found by a new method), or is a tool, a service or a plant that such a
# project buys. Core: that, with work in the United States and private money on a page read. Edge: one of the tests
# fails, and the reason is given.
FIND, TOOL, EGS, OTHER, HOT, LOOP, CONV, REUSE, MIN, HEAT = (
    "Find the resource", "Drill, complete and measure", "Build and run the wells: enhanced",
    "Build and run the wells: design not stated", "Build and run the wells: superhot",
    "Build and run the wells: closed loop", "Convert and store", "Reuse old wells", "Minerals beside power",
    "Heat for buildings")
SEG = collections.OrderedDict([
    ("Zanskar", (FIND, "core", "")),
    ("Ignis Energy", (FIND, "core", "")),
    ("TLS Geothermics", (FIND, "edge", "French parent; money in euros; no private money in USD on a page read")),
    ("GA Drilling", (TOOL, "core", "")),
    ("Hephae Energy Technology", (TOOL, "core", "")),
    ("Eden GeoPower", (TOOL, "core", "")),
    ("TerraFerno", (TOOL, "edge", "Canadian; no US office, project or customer on a page read")),
    ("TerraWave Energy", (TOOL, "edge", "an Israeli company by its site's terms; no US office or project on a page read")),
    ("Ozark Integrated Circuits", (TOOL, "edge", "public awards only; no private money on a page read")),
    ("Teverra", (TOOL, "edge", "grants and contracts only; no private money on a page read")),
    ("Fervo Energy", (EGS, "core", "")),
    ("400C Energy", (EGS, "edge", "a federal selection only; no private money on a page read")),
    ("AlterG Resources", (EGS, "edge", "a federal selection only; no investor named on a page read")),
    ("Criterion Energy Partners", (OTHER, "edge", "one page read, its investor's release of 2022; its own site does not answer")),
    ("Mazama Energy", (HOT, "core", "")),
    ("Quaise Energy", (HOT, "core", "")),
    ("XGS Energy", (LOOP, "core", "")),
    ("Eavor Technologies", (LOOP, "core", "")),
    ("Rodatherm Energy", (LOOP, "core", "")),
    ("GreenFire Energy", (LOOP, "core", "")),
    ("Critical Energy", (CONV, "core", "")),
    ("Sage Geosystems", (CONV, "core", "")),
    ("Quidnet Energy", (CONV, "edge", "stores pressure, not heat; Hunt Consolidated has acquired its technology")),
    ("Gradient Geothermal", (REUSE, "edge", "heat from oil and gas wells; a federal selection only")),
    ("Geothermix", (REUSE, "edge", "heat from oil and gas wells; a federal selection only; no site of its own found")),
    ("ICE Thermal Harvesting", (REUSE, "edge", "heat from oil and gas wells; no item on its news page after October 2023")),
    ("CeraPhi Energy", (REUSE, "edge", "British; heat, not power; US work is unnamed consulting")),
    ("Controlled Thermal Resources", (MIN, "edge", "a conventional hydrothermal field; lithium beside power")),
    ("EnergySource Minerals", (MIN, "edge", "lithium from the brine of an existing plant; no venture round on a page read")),
    ("Bedrock Energy", (HEAT, "edge", "ground-source heat, not power")),
    ("Dandelion Energy", (HEAT, "edge", "ground-source heat, not power")),
    ("Darcy Solutions", (HEAT, "edge", "ground-source heat, not power")),
    ("Dig Energy", (HEAT, "edge", "ground-source heat, not power")),
])
# the companies with a full card in the thesis: the core, and six at the edge with the fullest record
FULL = [n for n, v in SEG.items() if v[1] == "core"] + [
    "TerraFerno", "TerraWave Energy", "400C Energy", "Quidnet Energy", "Controlled Thermal Resources", "Bedrock Energy"]

# place in short, the group it is counted in, country, state, domain
PLACE = {
    "Fervo Energy": ("Houston, Texas", "Texas", "US", "TX", "fervoenergy.com"),
    "Sage Geosystems": ("Houston, Texas", "Texas", "US", "TX", "sagegeosystems.com"),
    "XGS Energy": ("Palo Alto, California", "California", "US", "CA", "xgsenergy.com"),
    "Mazama Energy": ("not settled by the pages read", "not given", "US", "", "mazamaenergy.com"),
    "Quaise Energy": ("Houston, Texas", "Texas", "US", "TX", "quaise.com"),
    "Eavor Technologies": ("Calgary, Alberta, Canada", "outside the US", "CA", "", "eavor.com"),
    "Rodatherm Energy": ("Calgary, Alberta, and Salt Lake City, Utah", "two countries", "CA and US", "UT", "rodatherm.com"),
    "GreenFire Energy": ("Oklahoma City, Oklahoma", "one company in the state", "US", "OK", "greenfireenergy.com"),
    "Zanskar": ("Salt Lake City, Utah", "Utah", "US", "UT", "zanskar.com"),
    "GA Drilling": ("Bratislava, Slovakia; an office in Houston", "outside the US", "SK", "", "gadrilling.com"),
    "Eden GeoPower": ("Somerville, Massachusetts", "one company in the state", "US", "MA", "edengeopower.com"),
    "Teverra": ("Atlanta", "one company in the state", "US", "GA", "teverra.com"),
    "Ozark Integrated Circuits": ("Fayetteville, Arkansas", "one company in the state", "US", "AR", "ozarkic.com"),
    "Dig Energy": ("not given", "not given", "US", "", "dig.energy"),
    "400C Energy": ("Denver, Colorado", "Colorado", "US", "CO", "400cenergy.com"),
    "Hephae Energy Technology": ("Spring, Texas", "Texas", "US", "TX", "hephaeet.com"),
    "Bedrock Energy": ("Austin, Texas", "Texas", "US", "TX", "bedrockenergy.com"),
    "Dandelion Energy": ("Mount Kisco, New York", "one company in the state", "US", "NY", "dandelionenergy.com"),
    "Darcy Solutions": ("New Brighton, Minnesota", "one company in the state", "US", "MN", "darcysolutions.com"),
    "Gradient Geothermal": ("Denver, Colorado", "Colorado", "US", "CO", "gradientgeothermal.com"),
    "Controlled Thermal Resources": ("Imperial, California", "California", "US", "CA", "cthermal.com"),
    "CeraPhi Energy": ("Great Yarmouth, United Kingdom", "outside the US", "GB", "", "ceraphi.com"),
    "Geothermix": ("Austin, Texas", "Texas", "US", "TX", ""),
    "ICE Thermal Harvesting": ("Houston, Texas", "Texas", "US", "TX", "ice-th.com"),
    "Critical Energy": ("not given on a page open to us", "not given", "US", "", "criticalenergy.com"),
    "Ignis Energy": ("Houston, Texas", "Texas", "US", "TX", "ignisenergy.com"),
    "Quidnet Energy": ("Houston, Texas", "Texas", "US", "TX", "quidnetenergy.com"),
    "TLS Geothermics": ("Reno, Nevada (US subsidiary of a French company)", "one company in the state", "FR and US", "NV", "tls-geothermics.com"),
    "AlterG Resources": ("Salt Lake City, Utah", "Utah", "US", "UT", "altergresources.com"),
    "TerraFerno": ("Calgary, Alberta, Canada", "outside the US", "CA", "", "terraferno.com"),
    "TerraWave Energy": ("not given; its terms name an Israeli company", "not given", "IL", "", "terrawave.energy"),
    "Criterion Energy Partners": ("not given", "not given", "US", "", "criterionep.com"),
    "EnergySource Minerals": ("Carlsbad, California", "California", "US", "CA", "esminerals.com"),
}
FOUNDED = {
    "Fervo Energy": 2017, "Sage Geosystems": 2020, "Quaise Energy": 2018, "Eavor Technologies": 2017,
    "GreenFire Energy": 2014, "Zanskar": 2018, "GA Drilling": 2008, "Eden GeoPower": 2017,
    "Ozark Integrated Circuits": 2011, "Hephae Energy Technology": 2020, "Bedrock Energy": 2022,
    "Dandelion Energy": 2017, "Darcy Solutions": 2018, "CeraPhi Energy": 2020, "ICE Thermal Harvesting": 2021,
    "Critical Energy": 2024, "Ignis Energy": 2021, "TLS Geothermics": 2012, "TerraFerno": 2024,
    "TerraWave Energy": 2024,
}
ORIGIN = {  # what a page says the founders did before, or what the company came out of
    "Fervo Energy": ("oil and gas, and the national laboratories: Tim Latimer was a drilling engineer at BHP Billiton; Jack Norbeck worked at Lawrence Berkeley National Laboratory, the U.S. Geological Survey and Idaho National Laboratory", "oil and gas; national laboratory", "S201"),
    "Quaise Energy": ("a university: spun out of the MIT Plasma Science and Fusion Center", "university", "S218"),
    "Eden GeoPower": ("a university: started by Paris Smalls in 2017 while a doctoral student at MIT", "university", "S245"),
    "Rodatherm Energy": ("oil and gas: Curtis Cook spent three decades building oil and gas companies and founded Vesta Energy, a Canadian shale oil company", "oil and gas", "S229"),
    "Teverra": ("oil and gas: Hamed Soroush held positions at Dong Energy, Shell, Weatherford, Senergy, GMI and CSIRO; the company was formerly named Petrolern", "oil and gas", "S251, S252"),
    "Critical Energy": ("aerospace: Spencer Jackson spent seven years at SpaceX on the Falcon Heavy, Starship and Raptor engine programmes", "aerospace", "S291"),
    "Ignis Energy": ("oil and gas services: its chief executive, Richard Calleri, is also chief executive of Geolog; its chief operating officer, Marcus Oesterberg, joined Baker Hughes in 1995 (neither is called a founder)", "oil and gas", "S341"),
    "GA Drilling": ("energy and IT: Igor Kocis is called a serial entrepreneur in energy and IT", "other", "S240"),
    "Dandelion Energy": ("a corporate laboratory: left X, Alphabet's laboratory, as an independent company", "corporate laboratory", "S270"),
    "Darcy Solutions": ("a university: a University of Minnesota spin-out, established by geologists", "university", "S277, S278"),
    "Mazama Energy": ("a venture firm: incubated by Khosla Ventures", "venture firm", "S215"),
    "Gradient Geothermal": ("formed from Transitional Energy and X Machina Sustainable Technologies", "other", "S280"),
    "AlterG Resources": ("a team drawn from oil and gas, geothermal development and capital formation", "oil and gas", "S308"),
}
STAGE = {  # the latest named round as its page words it, and how far the product or project is
    "Zanskar": ("Series C", "plant operating"), "Ignis Energy": ("Series A", "exploration drilling"),
    "TLS Geothermics": ("investment of 2022, in euros", "exploration"),
    "GA Drilling": ("round, series not named", "field tests"),
    "Hephae Energy Technology": ("Form D offerings; series not on a page open to us", "product, standing not on a page open to us"),
    "Eden GeoPower": ("seed", "pilot"), "TerraFerno": ("no round on a page open to us", "before first trial"),
    "TerraWave Energy": ("raise, kind not stated", "laboratory and first field test"),
    "Ozark Integrated Circuits": ("public awards only", "product"), "Teverra": ("grants and contracts only", "services"),
    "Fervo Energy": ("listed", "first block in commercial operation"),
    "400C Energy": ("federal selection only", "before first well"),
    "AlterG Resources": ("federal selection only", "before first well"),
    "Criterion Energy Partners": ("strategic investment, 2022", "not known since 2022"),
    "Mazama Energy": ("Series B", "pilot wells"), "Quaise Energy": ("Series B", "first well drilling"),
    "XGS Energy": ("Series B", "project in development"),
    "Eavor Technologies": ("equity round of 2023", "first plant delivering, in Germany"),
    "Rodatherm Energy": ("Series A", "pilot loop running"), "GreenFire Energy": ("Series A", "before first well"),
    "Critical Energy": ("no round with a sum on a page open to us", "demonstration unit"),
    "Sage Geosystems": ("Series B", "first storage facility"),
    "Quidnet Energy": ("Series B, then a strategic investment", "technology acquired"),
    "Gradient Geothermal": ("federal selection only", "pilot"), "Geothermix": ("federal selection only", "before first unit"),
    "ICE Thermal Harvesting": ("initial round, 2021", "pilot, 2023"), "CeraPhi Energy": ("private investment, in pounds", "first conversions"),
    "Controlled Thermal Resources": ("strategic investment; merger with a listed shell agreed", "not built"),
    "EnergySource Minerals": ("strategic investment, 2022", "project in development"),
    "Bedrock Energy": ("Series A, then a financing", "commercial projects"),
    "Dandelion Energy": ("Form D offerings; series not on a page open to us", "commercial"),
    "Darcy Solutions": ("Series B", "commercial projects"), "Dig Energy": ("no round with a sum on a page open to us", "first commercial project"),
}
FURTHEST = {  # megawatts contracted, or the furthest project, in a few words
    "Zanskar": "100 MW for Amazon through NV Energy (hydrothermal); one plant running",
    "Ignis Energy": "second of five gradient wells drilling, Nevada",
    "TLS Geothermics": "six exploration projects in Nevada",
    "GA Drilling": "field tests in Norway, 2026; partner in a Utah well re-entry",
    "Hephae Energy Technology": "tools rated above 210 C",
    "Eden GeoPower": "pilot test in Oman, 2023",
    "TerraFerno": "working toward a first trial, 2025",
    "TerraWave Energy": "one-metre laser bore through basalt, September 2026",
    "Ozark Integrated Circuits": "federal selection for a flow instrument",
    "Teverra": "Defense project at Fort Wainwright, Alaska",
    "Fervo Energy": "1,054 MW contracted; 36 MW operating",
    "400C Energy": "federal selection: well re-entry at Salt Cove, Utah",
    "AlterG Resources": "federal field test, Nevada",
    "Criterion Energy Partners": "a first-of-a-kind project in Texas, as of 2022",
    "Mazama Energy": "second well at Newberry, Oregon; power demonstration due 2027",
    "Quaise Energy": "50 MW contracted to Google; rig drilling in Oregon",
    "XGS Energy": "150 MW agreement with Meta, New Mexico (not a power contract)",
    "Eavor Technologies": "plant delivering at Geretsried, Germany; Air Force contract in Texas",
    "Rodatherm Energy": "pilot loop running near Milford, Utah; a 10 MW memorandum",
    "GreenFire Energy": "federal selection: a well at Sierra Army Depot, California",
    "Critical Energy": "demonstration unit, over 50 kW in testing",
    "Sage Geosystems": "3 MW storage facility in Texas; partnership with Meta for up to 150 MW",
    "Quidnet Energy": "35 MWh discharged for CPS Energy, June 2025",
    "Gradient Geothermal": "pilot with Chord Energy, North Dakota",
    "Geothermix": "federal funding proposed for one unit at a gas well",
    "ICE Thermal Harvesting": "pilot with CNX Resources, 2023",
    "CeraPhi Energy": "gas-well conversion in the United Kingdom, 2023",
    "Controlled Thermal Resources": "50 MW first stage targeted for early 2029",
    "EnergySource Minerals": "lithium project in Imperial County, California",
    "Bedrock Energy": "borehole fields in five states",
    "Dandelion Energy": "home systems across the United States",
    "Darcy Solutions": "more than 80 projects built or contracted",
    "Dig Energy": "first commercial project, Boston, September 2026",
}

# ---------------------------------------------------------------- the rounds, classed
# The seven classes, each in one line:
VE, FD, SI, GR, PF, LE, DE = ("venture equity", "Form D offering", "strategic investment", "grant or award",
                              "project finance", "listed equity", "debt")
CLASS_DEF = collections.OrderedDict([
    (VE, "money for a stake in a private company, in a round, a raise or one named investor's cheque, with or without a sum, whoever the investor is"),
    (FD, "a sale of securities notified to the SEC on Form D: a sum sold and a date of first sale, no series and no investor"),
    (SI, "a stake or a commitment by one named company or state fund whose page gives no sum in USD; never in a total"),
    (GR, "public money that buys no shares: a grant, an award, a selection for negotiation, or funding an agency announces"),
    (PF, "money raised at the level of a project: project preferred equity or a project credit facility"),
    (LE, "shares sold to the public, or a merger agreed with a listed shell"),
    (DE, "a note or convertible note of the company itself"),
])
# One rule for a corporate investor's cheque, Nabors's included: with a sum in USD on its page it is venture
# equity and is counted; with no sum in USD it is a strategic investment and is in no total.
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
    ("XGS Energy", 0): (VE, 20.0, "a capital raise, by a headline on an investor's portfolio page; no investor named"),
    ("XGS Energy", 1): (VE, None, "an investor's initial investment; kind and sum not on the page"),
    ("XGS Energy", 2): (VE, None, "sum not on the page"),
    ("Mazama Energy", 0): (VE, 135.0, "new capital that includes a Series B; the Series B alone is not stated"),
    ("Quaise Energy", 0): (VE, 21.0, ""),
    ("Quaise Energy", 1): (SI, None, "sum not on the page"),
    ("Quaise Energy", 2): (VE, 35.0, "one investor's part of the Series B"),
    ("Eavor Technologies", 0): (VE, 40.0, "the page gives USD 40 million"),
    ("Eavor Technologies", 1): (SI, None, "sum not on the page"),
    ("Eavor Technologies", 2): (VE, None, "$182 million; the page does not say whether US or Canadian dollars"),
    ("Eavor Technologies", 3): (SI, None, "a commitment of up to about C$138 million: Canadian dollars, not converted"),
    ("Rodatherm Energy", 0): (VE, 38.0, ""),
    ("Rodatherm Energy", 1): (GR, None, "$8 million of funding announced by a public agency; the page names neither the currency nor the kind"),
    ("GreenFire Energy", 0): (VE, None, "sum not on the page"),
    ("GreenFire Energy", 1): (SI, None, "sum not on the page"),
    ("Zanskar", 0): (VE, None, "sum not on the round's page"),
    ("Zanskar", 1): (VE, 30.0, ""),
    ("Zanskar", 2): (VE, 115.0, ""),
    ("Zanskar", 3): (PF, 40.0, "a non-recourse development capital facility"),
    ("GA Drilling", 0): (VE, 8.0, "one corporate investor's cheque, with a sum"),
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
    ("Controlled Thermal Resources", 0): (VE, 100.0, "one corporate investor's cheque; the page says over USD 100 million: counted at 100"),
    ("Controlled Thermal Resources", 1): (LE, None, "a merger with a listed shell, agreed and not closed; no sum raised given"),
    ("Controlled Thermal Resources", 2): (DE, 245.0, "convertible notes expected to total about this at closing"),
    ("CeraPhi Energy", 0): (VE, None, "more than GBP 2.7 million: pounds, not converted"),
    ("CeraPhi Energy", 1): (GR, None, "over GBP 2 million: pounds, not converted"),
    ("Geothermix", 0): (GR, 2.5, "a selection; the amount subject to negotiation"),
    ("ICE Thermal Harvesting", 0): (VE, None, "sum not on the page"),
    ("ICE Thermal Harvesting", 1): (GR, 1.7, "a selection; the amount subject to negotiation"),
    ("ICE Thermal Harvesting", 2): (PF, 150.0, "a committed facility"),
    ("Ignis Energy", 0): (VE, 13.6, ""),
    ("Quidnet Energy", 0): (VE, 10.0, ""),
    ("Quidnet Energy", 1): (GR, 10.0, "a selection"),
    ("Quidnet Energy", 2): (VE, 10.0, "one corporate investor's cheque, with a sum"),
    ("TLS Geothermics", 0): (VE, None, "seed from friends and family; no sum"),
    ("TLS Geothermics", 1): (VE, None, "EUR 200 thousand: euros, not converted"),
    ("Criterion Energy Partners", 0): (SI, None, "sum not on the page"),
    ("EnergySource Minerals", 0): (SI, None, "sum not on the page"),
}
# rounds added to the checked records' own: from the facts read on Fervo's prospectus, and rows held back for one
# word, stated here as the page gives them
# company, date ("" = undated on its page), kind as the page words it, class, USD million, lead, investors, note, source
EXTRA_ROUNDS = [
    ("Fervo Energy", "", "Series A and A-1 preferred stock, at carrying value (the prospectus's table of preferred stock gives no date of sale)", VE, 13.147, "", "", "carrying value, net of issue costs: 11,250 + 1,897 thousand", "S201"),
    ("Fervo Energy", "", "Series B preferred stock, at carrying value (no date of sale in the table)", VE, 28.324, "", "", "carrying value, net of issue costs", "S201"),
    ("Fervo Energy", "", "Series C-1, C-2 and C-3 preferred stock, at carrying value (no date of sale in the table)", VE, 140.786, "", "", "carrying value, net of issue costs: 110,100 + 12,665 + 18,021 thousand", "S201"),
    ("Quaise Energy", "2026-06-30", "Form D offering of Quaise Energy, Inc. (formerly Quaise, Inc.): equity, first sale 30 June 2026; USD 133,791,666 sold of USD 144,065,031 offered at the notice signed 14 July 2026; USD 179,265,022 sold of USD 180,065,017 offered at the amendment signed 2 September 2026; no series and no investor named", FD, 179.265022, "", "", "the sum sold at the amendment", "S336, S337"),
    ("GA Drilling", "", "investment round of USD 44.1 million: USD 24.7 million of fresh money and USD 19.4 million of SAFE conversion; the page gives the round no date and names no investor", VE, 44.1, "", "", "the page says the round ranks among the largest European funding rounds of 2025 and tells of February 2026 as past", "S338"),
    ("Darcy Solutions", "", "Series B of about USD 15 million (the company's release carries no date)", VE, 15.0, "Aligned Climate Capital and B\u00fcetigen", "Aligned Climate Capital; B\u00fcetigen", "counted at 15", "S276"),
    ("TerraWave Energy", "2026-12", "a raise of USD 22 million, by the headlines of press coverage that the company lists in its own newsroom, dated 3 to 7 December 2026; the page does not say equity or seed and names no investor", VE, 22.0, "", "", "a headline on the company's own page; kind not stated", "S339"),
    ("TLS Geothermics", "2022", "investment by the French institutional investors NORIA and ADEME Investissement, under the page's heading 'Seed funding & Series A'", VE, None, "", "NORIA; ADEME Investissement", "EUR 13.3 million: euros, not converted", "S304"),
]
HEPHAE_SAFE = 6.30046975  # USD million of the 2026 filing that is converted SAFEs, S263
# rows that carry a sum and are still kept out of the first tier, so that no dollar is counted twice
NOT_IN_TIER = {
    ("Fervo Energy", "2021-03-18"): "may be the same money as the prospectus's Series B, which is counted",
    ("Fervo Energy", "2022-08-08"): "may be the same money as the prospectus's Series C, which is counted",
    ("Bedrock Energy", "2022-07-22"): "may be part of the USD 8.5 million its news page lists for 2023",
    ("Quaise Energy", "2026-08-27"): "part of the Series B by its own page; the Form D offering of the same months is counted, and no page read says whether one holds the other",
}

ALIAS = {
    "Breakthrough Energy Ventures Select Fund I, L.P.": "Breakthrough Energy Ventures",
    "DCVC Climate Select L.P.": "DCVC", "DCVC Climate Select, L.P.": "DCVC",
    "Congruent Continuity Fund I, LP": "Congruent Ventures",
    "Technology Impact Growth Fund II, L.P.": "Capricorn Investment Group",
    "Energy Climate Capital I, LLC": "Energy Climate Capital I",
    "Devon Technology Ventures Holdings, L.L.C.": "Devon Energy",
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
    "BDC": "BDC Capital", "Eversource Energy": "Eversource",
}
# The one rule of the investors' table: an investor counts for a company when (1) a round's page names it, or
# (2) its own portfolio page lists the company. For a public funder the second door is the agency's own list or
# the company's own filing or page that names the award.
# investor, company, date, what, source, basis
EXTRA_LINKS = [
    ("Underground Ventures", "GA Drilling", "", "listed in its portfolio", "S241", "portfolio page"),
    ("Underground Ventures", "Hephae Energy Technology", "", "listed in its portfolio", "S241", "portfolio page"),
    ("Underground Ventures", "Critical Energy", "", "listed in its portfolio", "S241", "portfolio page"),
    ("Underground Ventures", "TerraFerno", "", "listed in its portfolio", "S241", "portfolio page"),
    ("Aligned Climate Capital", "XGS Energy", "2025-02", "listed in its portfolio; initial investment February 2025", "S211", "portfolio page"),
    ("Valo Ventures", "XGS Energy", "", "listed in its portfolio", "S214", "portfolio page"),
    ("Khosla Ventures", "Mazama Energy", "", "says it incubated the company", "S215", "portfolio page"),
    ("Lowercarbon Capital", "Zanskar", "", "listed on its own page", "S234", "portfolio page"),
    ("US Department of Energy", "Fervo Energy", "2024-07-01", "a reimbursement-type grant of USD 23.1 million; two selections of about USD 20.0 million in all, not signed", "S202", "agency list or filing"),
    ("US Department of Energy", "Quaise Energy", "2026-09-21", "a field demonstration on the Department's list of projects", "S217", "agency list or filing"),
    ("US Department of Energy", "Mazama Energy", "2026-09-17", "Project Ceres, which the Department supports", "S216", "agency list or filing"),
    ("US Department of Energy", "GreenFire Energy", "2026-09-21", "a well on the Department's list of projects", "S217", "agency list or filing"),
    ("US Department of Energy", "TLS Geothermics", "2026-09-21", "a confirmation well on the Department's list of projects", "S217", "agency list or filing"),
    ("US Department of Energy", "AlterG Resources", "2026-09-21", "one of five field tests on the Department's list", "S217", "agency list or filing"),
    ("US Department of Energy", "Zanskar", "2026-09-21", "named on the Department's list of projects", "S217", "agency list or filing"),
    ("US Department of Energy", "XGS Energy", "2026-09-21", "named on the Department's list of projects", "S217", "agency list or filing"),
    ("US Department of Energy", "Ignis Energy", "2026-09", "its Mount Augustine project, which its page says the Department selected", "S296", "agency list or filing"),
    ("US Department of Energy", "Teverra", "2019", "small-business research grants since 2019, by its own page", "S253", "agency list or filing"),
]
KIND = {  # what kind of money, in the investor's own words where a page read gives them
    "Nabors Industries": ("a drilling contractor: 'a global provider of drilling and drilling-related services for land-based and offshore oil and natural gas wells', in its annual report", "S332"),
    "Helmerich & Payne": ("a drilling contractor: it 'provides drilling solutions and technologies for oil and gas exploration and production companies', in its annual report", "S329"),
    "Underground Ventures": ("a venture firm with a portfolio page of six companies, all in drilling, tools or plant for the subsurface", "S241"),
    "Centaurus Capital": ("an investment firm founded by John Arnold", "S216"),
    "US Department of Energy": ("a government department", "S217"),
    "ARPA-E": ("the Department of Energy's agency for advanced energy research", "S246"),
    "Grantham Foundation": ("a foundation; no page of its own was read", ""),
    "TechEnergy Ventures": ("not stated on the pages read", ""),
    "Safar Partners": ("not stated on the pages read; its own site could not be read", ""),
    "Aligned Climate Capital": ("an investor with a portfolio page of its own", "S211"),
    "Breakthrough Energy Ventures": ("a venture firm; held 6.8% of Fervo before its offering", "S201"),
    "Evok Innovations": ("a venture firm, by the two rounds' pages", ""),
    "Khosla Ventures": ("a venture firm", "S215"),
    "Lowercarbon Capital": ("a venture firm", "S234"),
}

# ---------------------------------------------------------------- figures from cited pages
FERVO_SPLIT = 0.7194           # reverse stock split, S201
FERVO_SERIES = [               # series, when sold, issue price a share (USD), carrying value (USD thousand), shares (thousand), S201
    ("Series A", "not given in the passage read", 0.77, 11250, 14542),
    ("Series A-1", "not given in the passage read", 0.05, 1897, 2453),
    ("Series B", "not given in the passage read", 1.15, 28324, 24596),
    ("Series C-1", "not given in the passage read", 2.53, 110100, 43482),
    ("Series C-2", "not given in the passage read", 2.03, 12665, 5018),
    ("Series C-3", "not given in the passage read", 1.69, 18021, 10676),
    ("Series D-1", "February 2024", 2.53, 232753, 92344),
    ("Series D-2", "February 2024", 2.15, 12025, 4767),
    ("Series D-3", "December 2024", 5.28, 133873, 25468),
    ("Series D-4", "not given in the passage read", 4.49, 592, 112),
    ("Series E-1", "December 2025", 8.17, 461442, 56537),
]
FERVO_PREF_TOTAL = 1022942     # USD thousand, S201
FERVO_PREF_SHARES = 279995     # thousand, S201
FERVO_CONV_SHARES = 201428559  # Class A shares from the conversion, S201
FERVO_PRICES = [("offering price, completed 14 May 2026", "2026-05-14", 27.00, "S202"),
                ("lowest close of the period the data vendor's page shows (14 October to 23 December 2026)", "2026-11-05", 7.79, "S106"),
                ("close on the day the lock-up ended", "2026-11-09", 11.38, "S106"),
                ("close", "2026-12-23", 17.64, "S106")]
FERVO_SHARES = (287225439, 7795412)   # Class A and Class B on 5 November 2026, S202
IPO_SHARES, IPO_PRICE = 80500000, 27.00
SHARES_AFTER_IPO = 294062333          # both classes, with the underwriters' option, S201
# shares before the split, thousand: (preferred, common), S201
FERVO_COUNTS = [("1 January 2024", 100768, 12341, 2.53, "the Series C-1 price, the last before the Series D"),
                ("31 December 2024", 223458, 12470, 5.2812, "the Series D-3 price of December 2024"),
                ("31 December 2025", 279995, 13146, 8.1716, "the Series E-1 price of December 2025")]
FERVO_CASH, FERVO_DEBT, FERVO_NCI = 1916.477, 317.483, 106.408 + 113.045   # USD million, 30 September 2026, S202
FERVO_DILUTIVE = 33322   # thousand shares under options, units and the purchase plan, 30 September 2026, S202
STACK = [  # layer, item, USD million, where it stands, source
    ("corporate equity", "Series A and A-1 preferred stock, carrying value", 13.147, "converted into Class A shares at the offering", "S201"),
    ("corporate equity", "Series B preferred stock, carrying value", 28.324, "converted", "S201"),
    ("corporate equity", "Series C preferred stock, carrying value", 140.786, "converted", "S201"),
    ("corporate equity", "Series D preferred stock, carrying value (gross proceeds USD 368.3 million; D-2 and D-4 came from a note and a SAFE)", 379.243, "converted", "S201"),
    ("corporate equity", "Series E-1 preferred stock, carrying value (gross proceeds USD 462.0 million)", 461.442, "converted", "S201"),
    ("corporate equity", "Series E-2, on Centaurus Capital's exercise of its warrant, cash paid", 18.75, "exercised 13 May 2026; no warrants remain", "S202"),
    ("corporate equity", "initial public offering, gross (net USD 2,031.2 million)", 2173.5, "completed 14 May 2026", "S202"),
    ("corporate debt", "Mercuria credit facility, commitment (USD 30.0 million drawn)", 100.0, "matures 20 November 2027", "S202"),
    ("project equity", "Catalyst, preferred units of Cape Phase I (distributions owed about USD 139.0 million through 2041)", 100.0, "outstanding", "S201, S202"),
    ("project equity", "Centaurus, junior preferred units of Cape Phase I (distributions owed about USD 122.0 million, then a royalty of USD 5.00 per MWh)", 75.0, "outstanding", "S201, S202"),
    ("project debt", "XRC facility", 145.6, "repaid in April 2026", "S202"),
    ("project debt", "Project Granite facility, commitments (USD 287.5 million of loans and USD 17.9 million of letters of credit drawn; USD 82.7 million and USD 33.4 million undrawn)", 421.4, "SOFR plus 3.0%; matures 31 March 2031", "S202"),
    ("public money", "Department of Energy grant, reimbursement-type", 23.1, "term to 31 July 2027", "S202"),
    ("public money", "two Department of Energy selections, about this sum in all", 20.0, "no agreement signed on 30 September 2026", "S202"),
    ("federal loan, not closed", "conditional commitment: USD 4,300 million for eligible project costs and up to USD 500 million for capitalised interest", 4800.0, "conditional; the agency's own page gives USD 4.3 billion", "S1, S2"),
]

CONTRACTS = [  # seller, buyer, MW, term, what it is, where it stands, source, counted in the niche's sum
    ("Fervo Energy", "Google", 396, "15 years", "power contract, take-or-pay, signed 26 August 2026; four tranches of 99 MW from 2028", "eight blocks under construction; first power expected in the middle of 2028", "S14, S202", "yes"),
    ("Fervo Energy", "Shell, Southern California Edison, NV Energy for Google, Clean Power Alliance, Desert Community Energy and Calchoice", 658, "15 years, on similar terms", "power contracts signed before the Google contract; Shell's is 31 MW", "33 MW delivering since 30 September 2026; delivery under some Phase II contracts being renegotiated toward the early 2030s", "S14, S201, S202", "yes"),
    ("Zanskar", "NV Energy, for Amazon's data centers", 100, "not given on the pages open to us", "power that Amazon and NV Energy say they are adding; a hydrothermal resource found by a new method", "NV Energy's agreements with large customers wait for Nevada's commission", "S238, S42", "yes"),
    ("Quaise Energy", "Google", 50, "not published", "power contract, from as early as 2030", "a rig was drilling at Project Obsidian in August 2026", "S144, S220", "yes"),
    ("XGS Energy", "Meta", 150, "not given", "agreement to develop, two phases, fully operational by 2030", "development under way in early 2026", "S213, S212", "no"),
    ("Sage Geosystems", "Meta", 150, "not given", "partnership for up to 150 MW", "first plant, with Ormat in Nevada, to be completed in 2027", "S136, S209", "no"),
    ("Fervo Energy", "Google", 604, "not given", "at least 604 MW more that Fervo agreed to offer", "not a contract", "S202", "no"),
    ("Rodatherm Energy", "Fulcrum Point Holdings", 10, "not given", "memorandum of understanding, 10 MW at first", "pilot loop running; power slated for the first quarter of 2027", "S230", "no"),
    ("Quidnet Energy", "CPS Energy", "", "15 years", "commercial agreement for a storage project; megawatts not given", "35 MWh discharged in June 2025", "S301", "no"),
    ("Eavor Technologies", "US Air Force", "", "not given", "contract of October 2023 to supply Joint Base San Antonio; megawatts not given", "not reported since on the pages read", "S224", "no"),
    ("Ormat Technologies (incumbent)", "NV Energy, for Google", 150, "15 years after the last project", "portfolio agreement for up to 150 MW", "needs Nevada's commission", "S50", "no"),
]
GOOGLE_REV = (11.9, 7.2)   # USD billion of contracted revenue after and before the Google contract, S14
CF_ILLUSTRATIVE = 0.83     # the capacity factor of the prospectus's illustrative project, S201
PRICE_ILLUSTRATIVE = 115.0 # USD per MWh, the same illustration
OM_ILLUSTRATIVE = 160.0    # USD per kW-year, the same illustration
PTC_ILLUSTRATIVE = 30.0    # USD per MWh, the same illustration
ITC_RATE = 0.30            # section 48E at the alternative rate, S335
LOAN_ELIGIBLE, LOAN_MW = 4300.0, 1000.0   # USD million of eligible project costs for 1 GW, S1
GRANITE_MARGIN, SWAP_RATE = 3.0, 3.9445   # per cent, S202
COST = [  # label, USD per kW, basis, source
    ("Fervo, GeoBlocks 1 to 3, expected total cost", 7000, "reported 9 November 2026; wellfield, surface facilities and plant equipment", "S14, S202"),
    ("Fervo, the eight blocks for Google", 5500, "a target", "S14"),
    ("Fervo, long term", 3000, "a target", "S14"),
    ("Department of Energy, estimated overnight cost of enhanced geothermal, 2021", 27800, "the liftoff report of March 2024", "S324"),
    ("Department of Energy, the same, 2023", 14700, "the liftoff report of March 2024", "S324"),
    ("Department of Energy, target for 2030, upper end", 5000, "the liftoff report: USD 4,700 to 5,000", "S324"),
    ("Department of Energy, target for 2035", 3700, "the Enhanced Geothermal Shot", "S324"),
    ("Coso, an old field, base price per kW of average output", 3238, "agreed purchase, not closed; batteries and leases included", "S7"),
    ("Blue Mountain, an old plant of 20 MW, price per kW", 4435, "purchase closed 18 June 2025", "S51"),
]
WELLS = [  # company, well or project, year, depth in feet, kind of depth, temperature, days, what it is, source
    ("Fervo Energy", "Project Red, Nevada: two horizontal wells", "2022 to 2023", 7500, "vertical", "about 350 F", "71 and 58", "built; online in 2023", "S201, S323"),
    ("Fervo Energy", "Cape Station, Utah: first horizontal well", "2023", 9000, "vertical", "about 400 F", "35", "built", "S201, S323"),
    ("Fervo Energy", "Cape Station: later wells of Phase I", "2024", 9000, "vertical", "about 400 F", "under 20", "built; first block operating", "S201, S323"),
    ("Fervo Energy", "Sawtooth 7, its 3.0 design", "2026", 19500, "measured", "460 F", "21", "drilled", "S38"),
    ("Mazama Energy", "Newberry, Oregon, first well", "2025", 10350, "not stated", "629 F (331 C)", "", "reservoir created", "S216"),
    ("Mazama Energy", "Newberry, Project Athena", "2026", 10350, "not stated", "target 750 F (400 C)", "15", "drilling on", "S216"),
    ("Rodatherm Energy", "pilot near Milford, Utah", "2026", 9000, "as deep as", "not given", "", "loop running, no power yet", "S230"),
    ("Quaise Energy", "Project Obsidian, Oregon", "2026", None, "", "265 to 365 C at the bottom of the hole", "", "drilling", "S217, S220"),
    ("GreenFire Energy", "Sierra Army Depot, California", "2026", None, "", "target 204 C", "", "selected, to be drilled", "S217"),
    ("Utah FORGE, the federal test site in Utah", "injection well 16A(78)-32", "2020", 8559, "true vertical", "not given in the passage read", "", "test site, not a plant", "S316"),
]
TESTS = [  # site, who ran it and who reports it, when, days, flow, temperature, result, source
    ("Utah FORGE, the federal test site in Utah", "the project's staff at the University of Utah", "July 2023", "", "7 gallons a minute produced, 3% to 5% of the injection", "", "before stimulation with proppant", "S317"),
    ("Utah FORGE", "the University of Utah", "April 2024", "9 hours", "up to 344 gallons a minute produced for up to 630 injected", "about 139 C (282 F)", "fluid efficiency 62% in the staff's paper", "S316, S317"),
    ("Utah FORGE", "the project's staff; raw data filed with the Department of Energy", "8 August to 4 September 2024", "26.8", "about 378 gallons a minute (26.5 kg/s) at the end", "385 F (196 C)", "production efficiency 90%", "S317, S318"),
    ("Utah FORGE", "the Department of Energy", "from August 2026", "", "not given", "not given", "an extended circulation test begun; no result on the page", "S319"),
    ("Fervo Energy, Project Red, Nevada", "the company's founders, in a preprint not peer reviewed", "April and May 2023", "37", "up to 63 litres a second", "up to 336 F", "peak of 3.5 MW electric equivalent", "S320"),
    ("Fervo Energy, Project Red, in operation", "the company, in a paper of September 2024", "October 2023 to September 2024", "", "not given", "341.7 F at the start, 346.8 F in September 2024", "no thermal decline over the first 6,200 hours, by the company", "S323"),
    ("Fervo Energy, Cape Station, well Frisco 2-P", "the company, in a paper of September 2024", "July and August 2024", "30", "120 kg/s at the start, about 93 kg/s after the first day", "rising through the test", "peak over 12 MW, sustained 8 to 10 MW, estimated from the flow; no artificial lift", "S323"),
]
CAPITAL = [  # category, who, USD million, date, where it stands, source, in the niche's total
    ("listed shares", "Fervo Energy, initial public offering", 2173.5, "2026-05-14", "completed; gross", "S202", "yes"),
    ("project debt", "Fervo Energy, credit facility for Cape Station Phase I", 421.4, "2026-03-06", "at its commitment; USD 287.5 million of loans outstanding on 30 September 2026", "S201, S202", "yes"),
    ("project debt", "Zanskar, development capital facility", 40.0, "2026-04-16", "closed; structured to grow to USD 100 million", "S237", "yes"),
    ("private rounds and offerings", "Quaise Energy, Form D offering (equity)", 179.3, "2026-06-30", "first sale; USD 179.3 million sold at the amendment signed 2 September 2026", "S336, S337", "yes"),
    ("private rounds and offerings", "Mazama Energy, new capital with a Series B", 135.0, "2026-09-17", "the Series B alone is not stated", "S216", "yes"),
    ("private rounds and offerings", "Zanskar, Series C", 115.0, "2026-01", "closed", "S237", "yes"),
    ("private rounds and offerings", "Sage Geosystems, Series B", 97.0, "2026-01-21", "the page says over USD 97 million", "S210", "yes"),
    ("private rounds and offerings", "Bedrock Energy, financing (heat for buildings)", 24.0, "2026-11-16", "closed", "S267", "yes"),
    ("private rounds and offerings", "TerraWave Energy, a raise by its newsroom's headlines", 22.0, "2026-12", "kind not stated", "S339", "yes"),
    ("private rounds and offerings", "Hephae Energy Technology, Form D offering less converted SAFEs", round(17.800464 - HEPHAE_SAFE, 1), "2026-06-30", "first sale; USD 17.8 million sold, USD 6.3 million of it converted SAFEs", "S263", "yes"),
    ("federal commitment, not closed", "Department of Energy to Fervo Energy, a loan of up to this sum", 4800.0, "2026-12-16", "conditional; USD 4,300 million for eligible project costs and up to USD 500 million of capitalised interest", "S1, S2", "no"),
    ("grants and awards", "Department of Energy, 21 projects selected, up to this sum for the first budget period", 99.0, "2026-09-21", "selections, not awards", "S27", "no"),
    ("convertible debt", "Controlled Thermal Resources, notes held by strategic investors", 245.0, "2026-10-01", "the date is the release's; expected to convert when its merger closes", "S284", "no"),
    ("incumbent, outside the niche", "Ormat Technologies, convertible notes due 2031", 1000.0, "2026-03-20", "completed", "S47", "no"),
    ("incumbent, outside the niche", "Ormat Technologies, 7,117,438 shares at USD 84.30", 600.0, "2026-12-08", "priced", "S3", "no"),
]
EXITS = [  # kind, what, when, price or terms, where it stands, source
    ("a listing", "Fervo Energy's initial public offering on Nasdaq", "completed 14 May 2026", "80,500,000 shares at USD 27.00; holders of about 99.0% of the stock and options locked up until 9 November 2026", "the share closed at USD 11.38 on 9 November 2026 and at USD 17.64 on 23 December 2026", "S202, S106"),
    ("a listing by merger, agreed", "Controlled Thermal Resources with Plum Acquisition Corp. IV, a listed shell", "agreed 9 March 2026", "no sum raised given", "not closed; the shell's deadline is 16 January 2027", "S283, S138"),
    ("a sale of technology", "Quidnet Energy's storage technology, acquired by Hunt Consolidated", "undated note on its home page", "no price given", "done, by the company's own page", "S300"),
    ("a sale of old plants", "the Coso complex, 105 MW of average output, from affiliates of Atlantica Sustainable Infrastructure to Ormat Technologies", "agreed 30 November 2026", "base price USD 340 million: USD 265 million at closing and three yearly payments of USD 25 million; USD 200,000 for each MW of enhanced capacity built on the leases by the end of 2035", "not closed; expected toward the end of the first quarter of 2027", "S7"),
    ("a sale of an old plant", "the Blue Mountain plant, 20 MW, from Cyrq Energy to Ormat Technologies", "closed 18 June 2025", "total consideration USD 88.7 million", "closed", "S51"),
    ("a purchase of an operator", "Calpine, which runs The Geysers, by Constellation", "completed 7 January 2026", "price not read for this thesis", "closed", "S57"),
    ("an investor's sale of a stake", "Helmerich & Payne liquidated one of its geothermal equity investments", "its year to 30 September 2025", "USD 27.1 million; the company is not named", "done", "S330"),
]
LEFT_OUT = [  # company, one line of why
    ("Oriah Geothermal", "on the Department of Energy's list of 21 projects (Fort Worth, Texas; eastern Oregon) and Ormat's partner of December 2026; no site of its own answers and no page read shows private money"),
    ("EarthBridge Energy", "its own site's robots file refuses the reader and no other primary page was found; it waits on permission"),
    ("Mantle Energy", "its own host does not answer and its release stands on a closed newswire"),
    ("Endurance Energy", "a Seattle company for subsea geothermal power; its own site is closed by its robots file"),
    ("Exceed Geo Energy", "an Austin company with a closed-circuit design; its pages on people and projects lead to a login, and no page read shows an investor or a round"),
    ("Brightcore Energy", "its site's robots file could not be read and its releases stand on a closed newswire; not judged"),
    ("DAVINCI EP", "on the Department of Energy's list (Denver; Brawley, California): a hydrothermal reservoir without stimulation, so conventional by that page's words"),
    ("GeoAlaska", "on the Department of Energy's list (Anchorage; Mount Augustine), partner of Ignis Energy there; no site answers and no private money is shown"),
    ("Baseload Capital", "an investor in local developers of conventional and low-temperature projects, not a startup of the niche"),
    ("Geothermal Strategy Partners", "a University of Utah spin-out of May 2026 that sells engineering and consulting; no round on the university's page"),
    ("Celsius Energy", "French; heats and cools buildings for French customers; no US office, project or customer on its site"),
    ("Canopus Drilling Solutions", "Dutch; steel shot drilling; no work in the United States on its site"),
    ("Borobotics", "Swiss; a drilling robot for ground-source heat pumps; no work in the United States on its site"),
    ("Strada Global", "its own posts stand on a host that shuts the reader out; nothing read shows work in the United States"),
    ("HyperSciences", "its address now leads to a company for rocketless launch; no geothermal drilling product"),
    ("Particle Drilling", "its site does not answer and no primary page shows the company exists today"),
    ("Foro Energy", "its site today is about laser tools for well decommissioning"),
    ("Petrolern", "not a separate company: Teverra's former name"),
    ("Transitional Energy", "not a separate company: folded into Gradient Geothermal"),
]
FIRST = collections.OrderedDict([  # the first-check table: what it sells, to whom, on the page or in the file
    ("Ignis Energy", ("proven geothermal sites, picked by its prospecting software", "developers and power buyers; none named", "page")),
    ("TLS Geothermics", ("exploration projects placed by three in-house tools", "none named", "page")),
    ("GA Drilling", ("NexTitan, a downhole drive tool for hard rock", "drillers of hard, hot rock; partner of 400C Energy in Utah", "page")),
    ("Hephae Energy Technology", ("measurement-while-drilling tools for wells above 210 C", "not on a page open to us", "page")),
    ("Eden GeoPower", ("electrical stimulation of a reservoir, in place of hydraulic fracturing", "operators of reservoirs; a pilot in Oman", "page")),
    ("TerraFerno", ("completion tools for 300 C and 500 C wells: flow control, well integrity, monitoring", "well owners; none named", "page")),
    ("TerraWave Energy", ("a laser drilling system with no mechanical bit", "none named", "page")),
    ("Ozark Integrated Circuits", ("electronics that work from -180 to 800 C", "makers of downhole instruments; none named", "page")),
    ("Teverra", ("subsurface software, downhole tools and consulting", "the Department of Defense, among others", "page")),
    ("Critical Energy", ("factory-built power units of 2.5 MW and 5 MW in shipping containers", "geothermal and waste-heat projects; none named", "page")),
    ("400C Energy", ("a fracturing system rated to 600 C, flow control tools, a proppant; also its own projects", "other power providers, by its own account", "page")),
    ("Rodatherm Energy", ("power from a closed loop that circulates a refrigerant", "Fulcrum Point Holdings, by a memorandum", "page")),
    ("GreenFire Energy", ("closed-loop retrofits of wells that do not produce", "owners of geothermal and oil and gas wells", "page")),
    ("AlterG Resources", ("utility-scale enhanced geothermal projects", "none named", "page")),
    ("Bedrock Energy", ("borehole fields for heating and cooling, drilled with its own rig", "owners of commercial buildings", "file")),
    ("Dig Energy", ("a small water-jet drill for ground-source boreholes", "drillers and installers; Suffolk Construction's Boston headquarters", "file")),
    ("Gradient Geothermal", ("modular units that turn the heat of oil and gas wells into power and cooling", "oil and gas operators; Chord Energy", "file")),
    ("Geothermix", ("thermoelectric generators for hot oilfield fluids", "oil and gas operators", "file")),
    ("ICE Thermal Harvesting", ("a mobile heat-to-power unit", "oil and gas operators; CNX Resources", "file")),
    ("CeraPhi Energy", ("closed-loop heat from old oil and gas wells", "owners of wells and buildings, in the United Kingdom", "file")),
    ("Criterion Energy Partners", ("direct heat and power for industry", "industrial customers on the Texas Gulf Coast, as of 2022", "file")),
])
# the supplier's market, from cited pages
WELLS_PER_BLOCK = (8, 10)       # wells a standardised GeoBlock, S201
BLOCK_MW = 50                   # a Phase II GeoBlock, S38
WELL_COST = 5.0                 # USD million a well, "under" this by March 2024, S324
DRILL_SHARE = 0.40              # drilling as a share of project cost, "40% or more", S324
US_GEO_WELLS_2022, US_OG_WELLS = 25, 24000   # S324
OPEN_DATES = [  # date, question, source
    ("2027-01-01", "Do GeoBlocks 2 and 3 of Cape Station reach commercial operation by the date in their contract?", "S14, S201"),
    ("2027-01-16", "Does Plum Acquisition Corp. IV merge with Controlled Thermal Resources or extend its deadline?", "S138"),
    ("2027-03-31", "Does Rodatherm's pilot near Milford make power in the first quarter of 2027?", "S230"),
    ("2027-03-31", "What does Nevada's commission decide on the agreements behind Zanskar's 100 MW and Ormat's up to 150 MW?", "S42, S51"),
    ("2027-03-31", "Does Ormat's purchase of Coso close, and at what final price?", "S7"),
    ("2027-09-30", "Does Fervo elect the expansion's part of the federal loan by the date set, and does the loan close?", "S148"),
    ("2027-12-31", "Does Mazama's Project Ceres demonstrate power in 2027, and does Sage's plant with Ormat in Nevada finish?", "S216, S209"),
    ("2028-06-30", "Does first power reach Google from Cape Station in the middle of 2028, with transmission for all 396 MW, and at what cost a kilowatt?", "S14, S202"),
    ("2029-03-31", "Does Controlled Thermal Resources' 50 MW Stage 1 reach commercial operation in the first quarter of 2029?", "S282"),
    ("2030-12-31", "Do Quaise's 50 MW, Zanskar's 100 MW and XGS Energy's 150 MW stand by 2030?", "S144, S238, S213"),
]
BELIEFS = [  # chain, number, short name, settles when
    ("the developer's", "D1", "An engineered reservoir holds its heat and its water for a contract's life", "Fervo's reports on its first three blocks through 2027; the result of the federal test site's long circulation test"),
    ("the developer's", "D2", "The cost of a kilowatt falls from about USD 7,000 to USD 5,500 by 2028", "the cost Fervo reports for the eight blocks that serve Google, due in 2028"),
    ("the developer's", "D3", "Buyers pay a premium for firm power, for 15 years", "a published contract price; Nevada's decisions in early 2027"),
    ("the developer's", "D4", "Wires arrive when the plant does", "first power to Google in the middle of 2028"),
    ("the developer's", "D5", "Hotter rock gives more power a well", "Mazama's power demonstration in 2027"),
    ("the developer's", "D6", "Federal support outlasts the build", "the closing of the loan to Fervo; 30 September 2027"),
    ("the developer's", "D7", "There is an exit after Fervo's", "16 January 2027, the deadline of the shell that would list Controlled Thermal Resources"),
    ("the supplier's", "V1", "Enough wells get drilled to make a market", "wells spudded for the eight blocks through 2027; Fervo's capital spending each quarter"),
    ("the supplier's", "V2", "The developer buys its tools from a supplier and does not build them", "a supplier of the niche naming a paying developer; Fervo's next filing on its suppliers"),
    ("the supplier's", "V3", "A market of very few customers is still a business", "a second developer with blocks under construction: Mazama or Quaise in 2027, XGS or Sage after"),
    ("the supplier's", "V4", "A drilling contractor on the cap table is a way out, not a ceiling", "the first purchase of a tool company of the niche, and who buys it"),
    ("the supplier's", "V5", "The supplier's margin survives the developer's cost target", "the well cost inside whatever Fervo reports for the eight blocks in 2028"),
]

# sources kept from the market report of 22 December (ids below S201) and pages added for this version (S316 on)
# id: (publisher, title, address, date, kind)
SRC = {
    "S1": ("Fervo Energy", "Exhibit 99.1 of Fervo Energy's Form 8-K, 16 December 2026", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/exhibit991pressrelease1216.htm", "2026-12-16", "SEC filing"),
    "S2": ("US Department of Energy", "Energy Department Announces $4.3 Billion Loan to Fervo Energy for the World's Largest Enhanced Geothermal Project", "https://www.energy.gov/articles/energy-department-announces-43-billion-loan-fervo-energy-worlds-largest-enhanced", "2026-12-16", "agency"),
    "S3": ("Ormat Technologies", "Form 8-K of Ormat Technologies, 8 December 2026", "https://www.sec.gov/Archives/edgar/data/1296445/000121390026128164/ea0315026-8k_ormat.htm", "2026-12-08", "SEC filing"),
    "S4": ("Ormat Technologies", "Ormat Technologies Signs Strategic Joint Development Agreement with Oriah Geothermal", "https://investor.ormat.com/news-events/news/news-details/2026/Ormat-Technologies-Signs-Strategic-Joint-Development-Agreement-with-Oriah-Geothermal-to-Advance-Up-to-1-GW-of-Next-Generation-Geothermal-Power/default.aspx", "2026-12-07", "company"),
    "S5": ("The White House", "Congressional Bill H.R. 2347 Signed into Law", "https://www.whitehouse.gov/briefings-statements/2026/12/congressional-bill-h-r-2347-signed-into-law/", "2026-12-03", "agency"),
    "S6": ("US Congress", "H.R. 2347, enrolled bill, 119th Congress", "https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm", "2026-12", "law"),
    "S7": ("Ormat Technologies", "Exhibit 99.1 of Ormat Technologies' Form 8-K, 2 December 2026: the Coso purchase", "https://www.sec.gov/Archives/edgar/data/1296445/000143774926038675/ex_1053597.htm", "2026-12-02", "SEC filing"),
    "S14": ("Fervo Energy", "Fervo Energy Reports Third Quarter 2026 Results", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026071911/exhibit991earningsrelease1.htm", "2026-11-09", "SEC filing"),
    "S17": ("Robbins Geller Rudman & Dowd", "Fervo Energy Company Class Action Lawsuit - FRVO (a plaintiffs' firm's page)", "https://www.rgrdlaw.com/cases-fervo-energy-company-class-action-lawsuit-frvo.html", "2026-11", "law firm"),
    "S21": ("Ormat Technologies", "Exhibit 99.1 of Ormat Technologies' Form 8-K, 4 November 2026: third quarter 2026 results", "https://www.sec.gov/Archives/edgar/data/1296445/000143774926034968/ex_1038582.htm", "2026-11-04", "SEC filing"),
    "S23": ("Morpheus Research", "Fervo Energy: Big Tech's Clean Energy Bet Is Unraveling (a short seller's report)", "https://www.morpheus-research.com/fervo/", "2026-10-06", "short seller"),
    "S27": ("US Department of Energy", "21 Projects Selected to Advance EGS Field Tests and Exploration Drilling", "https://www.energy.gov/hgeo/geothermal/articles/21-projects-selected-advance-egs-field-tests-and-exploration-drilling", "2026-09-21", "agency"),
    "S38": ("Fervo Energy", "Exhibit 99.1 of Fervo Energy's Form 8-K, 12 August 2026: second quarter 2026 results", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026055942/exhibit991earningsrelease8.htm", "2026-08-12", "SEC filing"),
    "S42": ("NV Energy", "Sierra Pacific Power Company, doing business as NV Energy, prospectus supplement", "https://www.sec.gov/Archives/edgar/data/90144/000110465926133116/tm2630582-1_424b5.htm", "2026", "SEC filing"),
    "S47": ("Ormat Technologies", "Form 8-K of Ormat Technologies, 20 March 2026", "https://www.sec.gov/Archives/edgar/data/1296445/000121390026032467/ea0282703-8k_ormat.htm", "2026-03-20", "SEC filing"),
    "S50": ("Ormat Technologies", "Exhibit 99.1 of Ormat Technologies' Form 8-K, 17 February 2026", "https://www.sec.gov/Archives/edgar/data/1296445/000143774926004369/ex_921781.htm", "2026-02-17", "SEC filing"),
    "S51": ("Ormat Technologies", "Ormat Technologies, Form 10-Q for the quarter ended 30 September 2026", "https://www.sec.gov/Archives/edgar/data/1296445/000129644526000017/ora-20260930.htm", "2026-11", "SEC filing"),
    "S52": ("Internal Revenue Service", "Treasury, IRS provide guidance for certain energy tax credits regarding material assistance provided by prohibited foreign entities", "https://www.irs.gov/newsroom/treasury-irs-provide-guidance-for-certain-energy-tax-credits-regarding-material-assistance-provided-by-prohibited-foreign-entities-under-the-one-big-beautiful-bill", "2026", "agency"),
    "S57": ("Constellation", "Constellation Completes Calpine Transaction", "https://www.constellationenergy.com/news/2026/01/constellation-completes-calpine-transaction-powering-americas-clean-energy-future.html", "2026-01-07", "company"),
    "S60": ("Calpine", "Calpine, its page on geothermal operations", "https://www.calpine.com/operations/geothermal/", "", "company"),
    "S104": ("US Congress", "Public Law 119-21, section 70512", "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm", "2025-07-04", "law"),
    "S106": ("Stock Analysis, a data vendor", "Fervo Energy Company (FRVO) stock price history, daily closes; data from S&P Global Market Intelligence; the page shows 14 October to 23 December 2026", "https://stockanalysis.com/stocks/frvo/history/", "2026-12-23", "data vendor"),
    "S136": ("Meta", "New Geothermal Energy Project to Support Our Data Centers", "https://about.fb.com/news/2024/08/new-geothermal-energy-project-to-support-our-data-centers/", "2024-08-26", "company"),
    "S138": ("Plum Acquisition Corp. IV", "Form 10-Q for the quarter ended 30 September 2026", "https://www.sec.gov/Archives/edgar/data/2030482/000121390026120626/ea0311037-10q_plumacq4.htm", "2026-11", "SEC filing"),
    "S143": ("American Public Power Association", "Fervo Energy Executes 105-MW Transmission Service Agreement Tied to Utah Geothermal Energy Project", "https://www.publicpower.org/periodical/article/fervo-energy-executes-105-mw-transmission-service-agreement-tied-utah-geothermal-energy-project", "2026-11-19", "trade association"),
    "S144": ("Utility Dive", "Google signs 50-MW superhot geothermal PPA with Quaise Energy", "https://www.utilitydive.com/news/google-signs-50-mw-superhot-geothermal-ppa-with-quaise-energy/875217/", "2026-11-19", "trade publication, kept from the market report for the contract's megawatts"),
    "S148": ("Fervo Energy", "Form 8-K of 16 December 2026, Item 7.01: key terms of the conditional commitment", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026079475/frvo-20261216.htm", "2026-12-16", "SEC filing"),
    "S316": ("University of Utah", "Utah FORGE Successfully Completes Stimulation and Circulation Tests", "https://www.che.utah.edu/utah-forge-successfully-completes-stimulation-and-circulation-tests/", "2024-05-23", "university"),
    "S317": ("Stanford Geothermal Workshop", "Paper by the staff of Utah FORGE on its circulation tests of 2023 and 2024 (Xing and others, 2025)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2025/Xing2.pdf", "2025", "conference paper"),
    "S318": ("US Department of Energy, OSTI", "Utah FORGE: data of the extended circulation test of August and September 2024", "https://www.osti.gov/biblio/2475065", "2024-10-11", "agency"),
    "S319": ("US Department of Energy", "FORGE", "https://www.energy.gov/hgeo/geothermal/forge", "2026-09-02", "agency"),
    "S320": ("EarthArXiv", "Norbeck and Latimer, preprint on the commercial-scale demonstration in Nevada, not peer reviewed", "https://eartharxiv.org/repository/view/5704/", "2023-07-18", "preprint by the company's founders"),
    "S323": ("EarthArXiv", "Norbeck, Gradl and Latimer, preprint on field results in Nevada and Utah, not peer reviewed", "https://eartharxiv.org/repository/object/7665/download/14559/", "2024-09-10", "preprint by the company's founders"),
    "S324": ("US Department of Energy", "Pathways to Commercial Liftoff: Next-Generation Geothermal Power", "https://apps.openei.org/GeoCLUSTER/assets/pdfs/DOE%20Report%202024_Pathways%20to%20Commercial%20liftoff.pdf", "2024-03", "agency"),
    "S327": ("National Laboratory of the Rockies", "2025 Electricity Annual Technology Baseline: geothermal", "https://atb.nlr.gov/electricity/2025/geothermal", "2025", "national laboratory"),
    "S329": ("Helmerich & Payne", "Annual report (Form 10-K) for the year to 30 September 2026", "https://www.sec.gov/Archives/edgar/data/46765/000004676526000064/hp-20260930.htm", "2026-11", "SEC filing"),
    "S330": ("Helmerich & Payne", "Annual report (Form 10-K) for the year to 30 September 2025", "https://www.sec.gov/Archives/edgar/data/46765/000004676525000071/hp-20250930.htm", "2025-11", "SEC filing"),
    "S331": ("Helmerich & Payne", "Annual report (Form 10-K) for the year to 30 September 2022", "https://www.sec.gov/Archives/edgar/data/46765/000004676522000070/hp-20220930.htm", "2022-11", "SEC filing"),
    "S332": ("Nabors Industries", "Annual report (Form 10-K) for 2025", "https://www.sec.gov/Archives/edgar/data/1163739/000110465926014997/nbr-20251231x10k.htm", "2026-02", "SEC filing"),
    "S333": ("US Code", "Title 26, section 45Y, clean electricity production credit (2023 edition)", "https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapA-partIV-subpartD-sec45Y.htm", "2023", "law"),
    "S335": ("US Code", "Title 26, section 48E, clean electricity investment credit (2023 edition)", "https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapA-partIV-subpartE-sec48E.htm", "2023", "law"),
    "S336": ("US Securities and Exchange Commission", "Form D of Quaise Energy, Inc. (formerly Quaise, Inc.), amendment signed 2 September 2026", "https://www.sec.gov/Archives/edgar/data/1813993/000181399326000004/xslFormDX01/primary_doc.xml", "2026-09-02", "SEC filing"),
    "S337": ("US Securities and Exchange Commission", "Form D of Quaise Energy, Inc. (formerly Quaise, Inc.), notice signed 14 July 2026", "https://www.sec.gov/Archives/edgar/data/1813993/000181399326000003/xslFormDX01/primary_doc.xml", "2026-07-14", "SEC filing"),
    "S338": ("GA Drilling", "GA Drilling secures $44.1 million to deploy NexTitan", "https://www.gadrilling.com/case-studies/ga-drilling-secures-44-1-million-to-deploy-nextitan", "", "company"),
    "S339": ("TerraWave Energy", "TerraWave Energy, its newsroom (a list of press coverage)", "https://www.terrawave.energy/newsroom", "2026-12", "company"),
    "S341": ("Ignis Energy", "Ignis Energy, about", "https://ignisenergy.com/about/", "", "company"),
}

# ---------------------------------------------------------------- ANNEX: what the press reported
# Not part of the thesis. Only rows of store/reported_checked.md. Sums in USD million.
# round, first tier (USD million or None), first-tier lead, first-tier source, reported sum, reported lead,
# reported investors, paper, day, P row, R id, address, year, how the first tier changes (replace | add | same)
REPORTED = [
    ("Quaise Energy, Series B, first close", None, "", "S336, S337", 134.0, "Prelude Ventures", "strategic investments from JERA and Idemitsu Kosan; total funding USD 230 million", "Canary Media", "2026-07-07", "P2", "R1", "https://www.canarymedia.com/articles/geothermal/quaise-energy-raises-134m", "2026", "inside the final close"),
    ("Quaise Energy, Series B, final close", 179.3, "not named on the filing", "S336, S337", 180.0, "Prelude Ventures (first close)", "Nabors Industries, USD 35 million of it", "Geothermal Transition", "2026-08-28", "P6", "R2", "https://geothermaltransition.com/news/north-america/quaise-energy-raises-us-180mn-as-nabors-backs-superhot-geothermal", "2026", "replace"),
    ("GA Drilling, round of USD 44.1 million", 44.1, "not named on its page", "S338", 44.1, "TomEnterprise", "Underground Ventures; Nabors Industries as investor and strategic partner", "Inspenet", "2026-03-07", "P7", "R3", "https://inspenet.com/en/news/ga-drilling-secures-44-1-million-to-commercialize-nextitan/", "2026", "date"),
    ("Hephae Energy Technology, Series A", 17.8, "not named on the filing", "S263", 17.8, "Susquehanna Sustainable Investments and Underground Ventures", "alfa8, the Grantham Foundation, Nabors Industries", "ESG Today", "2026-07-13", "P8", "R4", "https://www.esgtoday.com/hephae-raises-17-8-million-for-technology-enabling-access-to-deeper-hotter-geothermal-energy/", "2026", "same"),
    ("Zanskar, Series C", 115.0, "Spring Lane Capital", "S237, S239", 115.0, "Spring Lane Capital", "Obvious Ventures, Union Square Ventures, Lowercarbon Capital", "ESG Today", "2026-01-22", "P9", "R5", "https://www.esgtoday.com/geothermal-startup-zanskar-raises-115-million-to-find-and-develop-carbon-free-energy-using-ai/", "2026", "same"),
    ("Sage Geosystems, Series B", 97.0, "Ormat Technologies and Carbon Direct Capital", "S210", 97.0, "Ormat Technologies and Carbon Direct Capital", "", "Canary Media", "2026-01-22", "P11", "R6", "https://www.canarymedia.com/articles/geothermal/startup-fervo-energy-may-go-public", "2026", "same"),
    ("XGS Energy, Series A of 2024", 20.0, "not named on the page", "S214", 20.0, "Valo Ventures and VoLo Earth Ventures", "on top of USD 9.7 million earlier that year and USD 14 million the year before", "ESG Today", "2024-05-22", "P12", "R7", "https://www.esgtoday.com/geothermal-tech-company-xgs-energy-raises-20-million/", "2024", "same"),
    ("XGS Energy, round of 2025", None, "", "S214", 13.0, "not named", "Aligned Climate Capital, ClearSky, ClimateIC, WovenEarth Ventures", "ESG Today", "2025-04-01", "P13", "R8", "https://www.esgtoday.com/xgs-energy-raises-13-million-to-deploy-geothermal-energy-projects/", "2025", "add"),
    ("Eavor Technologies, equity round of 2023", None, "OMV AG", "S227", None, "OMV AG", "Canada Growth Fund, Japan Energy Fund, Monaco Asset Management, Microsoft's Climate Innovation Fund; the paper writes $182 million and names no currency", "ESG Today", "2023-10-26", "P14", "R9", "https://www.esgtoday.com/geothermal-energy-tech-startup-eavor-raises-182-million/", "2023", "same"),
    ("Dandelion Energy, round of 2022", 69.7, "not named on the filing", "S269", 70.0, "the venture arm of Lennar and the energy transition division of NGP", "Breakthrough Energy Ventures; an extension of a Series B of USD 30 million the year before", "Canary Media", "2022-11-21", "P15", "R10", "https://www.canarymedia.com/articles/geothermal/dandelion-energy-raises-70m-to-take-geothermal-heat-pumps-mainstream", "2022", "replace"),
    ("Fervo Energy, round of 2022", 140.8, "not named in the prospectus", "S201", 138.0, "DCVC", "total investment USD 177 million since its launch", "Canary Media", "2022-08-22", "P16", "R11", "https://www.canarymedia.com/articles/geothermal/advanced-geothermal-heats-up-with-138m-round-for-startup-fervo-energy", "2022", "replace and date"),
    ("Fervo Energy, round of early 2024 (the first tier holds the Series D of 2024 whole, at gross proceeds)", 368.3, "not named in the prospectus", "S201", 244.0, "Devon Energy", "Galvanize Climate Solutions, John Arnold, Liberty Mutual Investments, Marunouchi Innovation Partners, Mercuria, Mitsubishi Heavy Industries", "ESG Today", "2024-03-05", "P17", "R12", "https://www.esgtoday.com/geothermal-startup-fervo-energy-raises-244-million-for-24-7-carbon-free-energy-solution/", "2024", "replace, with the next row"),
    ("Fervo Energy, funding of December 2024", None, "not named in the prospectus", "S201", 135.0, "Capricorn's Technology Impact Fund II", "equity of USD 135 million, with USD 120 million of debt from Mercuria beside it", "ESG Today", "2024-12-23", "P18", "R13", "https://www.esgtoday.com/fervo-energy-raises-255-million-to-deploy-geothermal-power-projects/", "2024", "add, with the row above"),
    ("Fervo Energy, Series E", 462.0, "B Capital", "S201, S205", 462.0, "B Capital", "Google as a new investor, Breakthrough Energy Ventures returning", "ESG Today", "2025-12-10", "P19", "R14", "https://www.esgtoday.com/google-bill-gates-breakthrough-energy-back-462-million-fundraise-for-geothermal-developer-fervo-energy/", "2025", "same"),
    ("Mazama Energy, new capital with a Series B", 135.0, "Centaurus Capital and Doerr Capital", "S216", 135.0, "Centaurus Capital and Doerr Capital", "ConocoPhillips, Shell Ventures, Khosla Ventures, Gates Frontier", "Canary Media", "2026-09-17", "P23", "R15", "https://www.canarymedia.com/articles/geothermal/mazama-energy-raises-135m-oregon-geothermal", "2026", "same"),
    ("TerraFerno, seed", None, "", "", None, "Underground Ventures and alfa8", "the Grantham Foundation, Susquehanna Sustainable Investments, Sunna Ventures, Nomadic Venture Partners; the paper writes $15.5 million and names no currency", "Calgary.Tech", "2026-12-17", "P25", "R16", "https://calgary.tech/2026/12/17/terraferno-to-get-more-energy-from-geothermal-wells/", "2026", "same"),
    ("TerraWave Energy, seed", 22.0, "not named on its page", "S339", 22.0, "Square One Labs", "Ormat New Ventures, Doral Energy-Tech Ventures, Trust Ventures", "Isra-Tech", "2026-12-06", "P26", "R17", "https://www.isra-tech.net/terrawave-raises-22-million-to-drill-for-deep-geothermal-energy-with-lasers/", "2026", "same"),
]


# ---------------------------------------------------------------- reading
def table_rows(name):
    with open(OUT + name + ".csv", encoding="utf-8", newline="") as f:
        lines = f.readlines()
    i = 0
    while lines[i].startswith("#"):
        i += 1
    return lines[:i], list(csv.DictReader(lines[i:]))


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
    return date[:4] if date[:4].isdigit() else "undated"


def seg_short(s):
    return "Build and run the wells" if s.startswith("Build") else s


def fnum(x):
    return float(x) if x not in ("", None) else 0.0


# ---------------------------------------------------------------- writing the data files
def build():
    d = store()
    ups = {s["name"]: s for s in d["startups"]}
    assert set(ups) == set(SEG), set(ups) ^ set(SEG)
    assert set(PLACE) == set(SEG) and set(STAGE) == set(SEG) and set(FURTHEST) == set(SEG)

    # the rounds, classed
    rc = []
    n_store = 0
    for name in SEG:
        s = ups[name]
        for i, r in enumerate(s.get("rounds", [])):
            n_store += 1
            cls, usd, note = CLASS[(name, i)]
            invs = [ALIAS.get(x, x) for x in (r.get("investors") or [])]
            lead = r.get("lead", "") or ""
            rc.append({"company": name, "date": r["date"], "kind": r["kind"], "class": cls, "usd": usd, "lead": lead,
                       "investors": invs, "note": note, "source": r["sid"], "origin": "checked record"})
        for e in EXTRA_ROUNDS:
            if e[0] == name:
                rc.append({"company": name, "date": e[1], "kind": e[2], "class": e[3], "usd": e[4], "lead": e[5],
                           "investors": [x for x in e[6].split("; ") if x], "note": e[7], "source": e[8],
                           "origin": "added in version 2"})
    assert n_store == len(CLASS) == 67, (n_store, len(CLASS))
    # Zanskar's Series C: the lead's page is the law firm's; Fervo's Series E: the lead's own page
    for r in rc:
        if r["company"] == "Zanskar" and r["date"] == "2026-01":
            r["source"] = "S237, S239"
        if r["company"] == "Fervo Energy" and r["date"] == "2025-12":
            r["source"] = "S201, S205"
    rows = []
    for r in rc:
        tier, why, tusd = "no", "", ""
        if r["usd"] is not None and r["class"] in (VE, FD):
            key = (r["company"], r["date"])
            if key in NOT_IN_TIER:
                why = NOT_IN_TIER[key]
            else:
                tier = "yes"
                tusd = r["usd"]
                if r["company"] == "Hephae Energy Technology" and r["date"] == "2026-06-30":
                    tusd = round(r["usd"] - HEPHAE_SAFE, 6)
                    why = "counted less the converted SAFEs of USD 6.3 million, which the offering of 2024 already holds"
        elif r["class"] in (VE, FD):
            why = "no sum in USD on the page"
        r["tier"], r["tier_usd"], r["why"] = tier, tusd, why
        rows.append([r["company"], SEG[r["company"]][0], SEG[r["company"]][1], r["date"] or "undated on its page",
                     year_of(r["date"]), r["kind"], r["class"], r["usd"], tier, tusd, why, r["lead"],
                     "; ".join(r["investors"]), r["note"], r["source"], r["origin"]])
    write("rounds_class", ["company", "segment", "scope", "date", "year", "kind_as_the_page_words_it", "class",
                           "usd_million", "in_first_tier", "first_tier_usd_million", "why_not_or_how_counted", "lead",
                           "investors", "note", "source", "origin"], rows,
          ["Every round of the 33 companies of the thesis that stands on a page open to its reader, with the class this thesis gives it.",
           "Classes: " + "; ".join("%s = %s" % (k, v) for k, v in CLASS_DEF.items()) + ".",
           "First tier: venture equity and Form D offerings with a sum in USD, each dollar once; in_first_tier is no where a row may repeat another's money, and the reason is given.",
           "usd_million is empty where the page gives no sum or a sum in another currency. A round whose page gives no date has year 'undated' and is in the all-years total only.",
           "Source: the checked startup records of 24 December 2026 and, for origin 'added in version 2', Fervo Energy's prospectus, Quaise Energy's two Form D filings and four company pages; each source id resolves in geothermal_2026_sources_list.csv."])

    # one row an investor a round
    inv_rows = []
    for r in rc:
        leads = r["lead"]
        for inv in r["investors"]:
            inv_rows.append([inv, r["company"], r["date"] or "undated", r["class"], r["usd"],
                             "yes" if inv.split(" (")[0] in ALIAS.get(leads, leads) or ALIAS.get(inv, inv) in leads or inv in leads or any(a in leads for a, b in ALIAS.items() if b == inv) else "no",
                             "round page", r["source"]])
    for inv, co, date, what, sid, basis in EXTRA_LINKS:
        inv_rows.append([inv, co, date or "undated", what, "", "no", basis, sid])
    write("rounds_investor", ["investor", "company", "date", "class_or_what", "round_usd_million", "lead",
                              "basis", "source"], inv_rows,
          ["One row an investor a round, names normalised by the alias table of sums.py, lead marked.",
           "basis: 'round page' when the page of a round names the investor; 'portfolio page' when the investor's own page lists the company; 'agency list or filing' for a public funder named on the agency's list or in the company's filing.",
           "round_usd_million is the whole round's sum, not the investor's part."])

    # investors in two or more companies, under the one rule
    links = collections.OrderedDict()
    for r in inv_rows:
        links.setdefault(r[0], []).append(r)
    rows = []
    for inv, ls in links.items():
        cos = []
        for l in ls:
            if l[1] not in cos:
                cos.append(l[1])
        if len(cos) >= 2:
            k = KIND.get(inv, ("not stated on the pages read", ""))
            by_round = [c for c in cos if any(l[1] == c and l[6] == "round page" for l in ls)]
            rows.append([inv, len(cos), len(by_round), len(cos) - len(by_round), "; ".join(cos),
                         "; ".join("%s %s (%s; %s)" % (l[1], l[2], l[3], l[6]) for l in ls), k[0],
                         ", ".join(sorted(set(x.strip() for l in ls for x in l[7].split(",")) | ({k[1]} if k[1] else set())))])
    rows.sort(key=lambda r: (-r[1], -r[2], r[0]))
    write("investors_multi", ["investor", "companies", "of_them_by_a_round_page", "of_them_by_its_own_list",
                              "which_companies", "which_rounds", "kind_of_money", "sources"], rows,
          ["Investors and funders in two or more of the 33 companies, under one rule: a round's page names the investor, or its own portfolio page (for a public funder its own list, or the company's filing) names the company.",
           "From geothermal_2026_rounds_investor.csv. A round on a closed host is not counted, so the list is a floor."])

    # by year, by company, by segment and year
    def tier_rows():
        return [r for r in rc if r["tier"] == "yes"]
    years = collections.OrderedDict()
    order = ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "undated"]
    for y in order:
        years[y] = {"usd": 0.0, "n": 0, "fervo": 0.0, "ve": 0.0, "fd": 0.0, "nosum": 0}
    for r in rc:
        y = year_of(r["date"])
        if y not in years:
            continue_y = min(order, key=lambda o: o != "undated" and abs(int(o) - int(y)) if o != "undated" else 9999)
            y = "undated" if not y.isdigit() else y
            years.setdefault(y, {"usd": 0.0, "n": 0, "fervo": 0.0, "ve": 0.0, "fd": 0.0, "nosum": 0})
        if r["tier"] == "yes":
            years[y]["usd"] += r["tier_usd"]
            years[y]["n"] += 1
            years[y]["ve" if r["class"] == VE else "fd"] += r["tier_usd"]
            if r["company"] == "Fervo Energy":
                years[y]["fervo"] += r["tier_usd"]
        elif r["class"] == VE and r["usd"] is None:
            years[y]["nosum"] += 1
    rows = []
    for y in sorted(years, key=lambda k: (k == "undated", k)):
        v = years[y]
        rows.append([y, round(v["usd"], 1), v["n"], round(v["fervo"], 1), round(v["usd"] - v["fervo"], 1),
                     round(v["ve"], 1), round(v["fd"], 1), v["nosum"]])
    write("rounds_year", ["year", "first_tier_usd_million", "rounds_and_offerings_counted", "of_which_fervo_usd_million",
                          "without_fervo_usd_million", "of_which_venture_equity", "of_which_form_d",
                          "venture_rounds_with_no_usd_sum"], rows,
          ["The first tier by year: venture equity rounds and Form D offerings with a sum in USD on an open page, each dollar once.",
           "The 33 companies of the thesis; from geothermal_2026_rounds_class.csv. 'undated' holds rounds whose page gives a sum and no date; years before 2017 hold only rounds with no sum.",
           "A Form D is placed in the year of its first sale."])
    comp = collections.OrderedDict((n, {"usd": 0.0, "n": 0, "nosum": 0, "ve": 0.0, "fd": 0.0, "awards": 0.0, "last": None}) for n in SEG)
    for r in rc:
        c = comp[r["company"]]
        if r["tier"] == "yes":
            c["usd"] += r["tier_usd"]
            c["n"] += 1
            c["ve" if r["class"] == VE else "fd"] += r["tier_usd"]
        elif r["class"] == VE and r["usd"] is None:
            c["nosum"] += 1
        if r["class"] == GR and r["usd"] is not None:
            c["awards"] += r["usd"]
        if r["class"] in (VE, FD):
            if c["last"] is None or (r["date"] or "0000") >= (c["last"]["date"] or "0000"):
                c["last"] = r
    # a company whose latest row is undated but which has dated ones: the undated round is shown as the last only
    # where its page places it after the dated ones (GA Drilling, Darcy Solutions)
    for n in ("GA Drilling", "Darcy Solutions"):
        comp[n]["last"] = [r for r in rc if r["company"] == n and r["date"] == "" and r["class"] == VE][0]
    # Quaise Energy: the offering, not one investor's part of it
    comp["Quaise Energy"]["last"] = [r for r in rc if r["company"] == "Quaise Energy" and r["class"] == FD][0]
    rows = [[n, SEG[n][0], SEG[n][1], round(c["usd"], 1), c["n"], c["nosum"], round(c["ve"], 1), round(c["fd"], 1),
             round(c["awards"], 1)] for n, c in comp.items()]
    write("rounds_company", ["company", "segment", "scope", "first_tier_usd_million", "rounds_and_offerings_counted",
                             "venture_rounds_with_no_usd_sum", "of_which_venture_equity", "of_which_form_d",
                             "public_awards_usd_million"], rows,
          ["The first tier by company, on the whole gathered history, with public awards and selections beside it.",
           "From geothermal_2026_rounds_class.csv. A company with 0 has no such round on a page read, which is not the same as no money."])
    segs = []
    for n in SEG:
        s = seg_short(SEG[n][0])
        if s not in segs:
            segs.append(s)
    rows = []
    for s in segs:
        row = [s, len([n for n in SEG if seg_short(SEG[n][0]) == s]),
               len([n for n in SEG if seg_short(SEG[n][0]) == s and SEG[n][1] == "core"])]
        tot = 0.0
        for y in ["to 2020", "2021", "2022", "2023", "2024", "2025", "2026", "undated"]:
            v = sum(r["tier_usd"] for r in tier_rows() if seg_short(SEG[r["company"]][0]) == s and
                    ((y == "to 2020" and year_of(r["date"]).isdigit() and int(year_of(r["date"])) <= 2020) or year_of(r["date"]) == y))
            tot += v
            row.append(round(v, 1))
        row.append(round(tot, 1))
        rows.append(row)
    write("segments_year", ["segment", "companies", "of_them_core", "usd_to_2020", "usd_2021", "usd_2022", "usd_2023",
                            "usd_2024", "usd_2025", "usd_2026", "usd_undated", "usd_all_years"], rows,
          ["The first tier by segment of the chain and by year, USD million, with the count of companies in each segment.",
           "From geothermal_2026_rounds_class.csv and geothermal_2026_map_segments.csv."])

    # the map, the key, the origins, the cards, the company table
    write("map_segments", ["company", "segment", "scope", "why_at_the_edge", "card"],
          [[n, v[0], v[1], v[2], "full" if n in FULL else "three lines"] for n, v in SEG.items()],
          ["The 33 companies of the thesis, each in one segment of the chain, core or edge.",
           "Scope: a company whose product or project makes geothermal power from a resource that conventional practice could not find or use, or a tool, service or plant such a project buys; core with US work and private money on a page read, edge where one test fails."])
    write("companies_key", ["company", "segment", "core_or_edge", "country", "state", "domain", "stage", "development"],
          [[n, SEG[n][0], SEG[n][1], PLACE[n][2], PLACE[n][3], PLACE[n][4], STAGE[n][0], STAGE[n][1]] for n in SEG],
          ["The key of the 33 companies: segment, core or edge, country and state of the head office as the pages give them, the company's domain, and its stage.",
           "stage is the latest round as its page words it; development is how far the product or project is. Countries by ISO code."])
    rows = []
    for n in SEG:
        o = ORIGIN.get(n, ("not given on the pages read", "not given", ""))
        rows.append([n, SEG[n][1], PLACE[n][0], PLACE[n][1], FOUNDED.get(n, ""), o[0], o[1], o[2]])
    write("origins_place", ["company", "scope", "place", "place_group", "founded", "earlier_work_or_origin",
                            "origin_group", "source_of_origin"], rows,
          ["Place and year founded of the 33 companies, and what a page says its founders did before or what it came out of.",
           "From the checked startup records and the checked facts of 24 December 2026; an empty year is not given on the pages read."])
    cells = ["place", "founded", "founders", "problem", "solution", "people", "raised_total", "status", "us_work"]
    rows = []
    for n in SEG:
        row = [n, SEG[n][0], SEG[n][1]]
        for c in cells:
            v = ups[n]["cells"].get(c)
            row += [v["value"], v["sid"], v.get("as_of", "")] if isinstance(v, dict) else ["not given on the pages read", "", ""]
        rows.append(row)
    head = ["company", "segment", "scope"]
    for c in cells:
        head += [c, c + "_source", c + "_as_of"]
    write("startups_card", head, rows,
          ["The profile of each of the 33 companies: every field as it was read on its page, with the page's source id and date.",
           "From the checked startup records of 24 December 2026."])

    def last_text(c):
        r = c["last"]
        if r is None:
            return "none on a page open to us", "", ""
        sm = ("USD %s million" % (("%.1f" % r["usd"]).rstrip("0").rstrip("."))) if r["usd"] is not None else "no sum in USD"
        return sm, r["date"] or "undated on its page", r["lead"] or "not named"
    rows = []
    for n in SEG:
        c = comp[n]
        st = ups[n]["cells"].get("status")
        dates = [v.get("as_of", "") for v in ups[n]["cells"].values() if isinstance(v, dict)]
        sdate = st.get("as_of", "") if isinstance(st, dict) else ("no status line; latest page " + max(dates) if dates else "")
        sm, dt, ld = last_text(c)
        rows.append([n, SEG[n][0], SEG[n][1], STAGE[n][0], FOUNDED.get(n, ""), PLACE[n][0], sm, dt, ld,
                     round(c["usd"], 1), FURTHEST[n], sdate])
    write("companies_table", ["company", "segment", "core_or_edge", "stage", "founded", "place", "last_round_sum",
                              "last_round_date", "last_round_lead", "first_tier_usd_million",
                              "mw_contracted_or_furthest_project", "status_line_date"], rows,
          ["One row a company: segment, stage, year founded, place, the last venture round or offering on a page open to the reader, the first-tier total, megawatts contracted or the furthest project, and the date of the status line.",
           "From geothermal_2026_rounds_class.csv and the checked startup records."])
    rows = []
    for n, (sells, whom, where) in FIRST.items():
        c = comp[n]
        sm, dt, ld = last_text(c)
        share = ""
        if n == "Eden GeoPower":
            share = round(100 * 9.2 / 21.3, 1)   # the company's own total of October 2023, S247
        elif c["usd"] + c["awards"] > 0:
            share = round(100 * c["awards"] / (c["usd"] + c["awards"]), 1)
        st = ups[n]["cells"].get("status")
        rows.append([n, SEG[n][0], SEG[n][1], STAGE[n][0], sells, whom, sm, dt, ld, round(c["usd"], 1),
                     round(c["awards"], 1), share, st.get("as_of", "") if isinstance(st, dict) else "", where])
    write("firstcheck_table", ["company", "segment", "core_or_edge", "stage", "what_it_sells", "to_whom",
                               "last_round_sum", "last_round_date", "last_round_lead", "private_money_usd_million",
                               "public_awards_usd_million", "awards_share_percent", "status_line_date", "shown_on"], rows,
          ["The companies at or before a Series A: what each sells, to whom, its last round, private money and public awards on open pages, and awards as a share of the two.",
           "awards_share_percent is empty where neither sum is in USD on a page read; Eden GeoPower's is the company's own figure of October 2023 (USD 9.2 million of grants in USD 21.3 million).",
           "shown_on: page = in the thesis's table; file = in this file only."])
    write("companies_leftout", ["company", "why_left_out"], [list(x) for x in LEFT_OUT],
          ["Companies looked at for the thesis and left out, one line each, from the records of what was dropped and of what waits on permission."])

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
    want = {"hydroflash": "Modelled baseline 2026, conventional flash plant", "nfegsbinary": "Modelled baseline 2026, near-field enhanced binary plant",
            "deepegsbinary": "Modelled baseline 2026, deep enhanced binary plant"}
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
    rows.append(["Modelled baseline, lowest geothermal capital cost in any case and year to 2060 (%s, %s)" % (low[1].split(":")[2], low[2]),
                 round(low[0]), "modelled, advanced case, dollars of 2023", "T3", "", ""])
    write("cost_kw", ["what", "usd_per_kw", "basis", "source", "modelled_cost_usd_per_mwh", "modelled_fixed_operating_cost_usd_per_kw_year"], rows,
          ["What a kilowatt of geothermal plant costs: reported, targeted, modelled, and paid for old plants.",
           "Sources: Fervo Energy's filings (S14, S202); the Department of Energy's liftoff report (S324); Ormat's filings (S7, S51); ERW table nlr_atb_electricity_costs (T3), https://atb.nrel.gov/electricity/"])

    # figures entered from cited pages
    write("wells_ladder", ["company_or_site", "well_or_project", "year", "depth_feet", "kind_of_depth", "temperature", "days_to_depth", "what_it_is", "source"],
          [list(w) for w in WELLS],
          ["Depth, temperature and drilling days that companies of the niche, the Department of Energy and the federal test site give for their wells.",
           "Each company figure is the company's own, on the page of its source id."])
    write("wells_tests", ["site", "who_ran_and_reports_it", "when", "days", "flow", "temperature", "result", "source"],
          [list(t) for t in TESTS],
          ["Published flow tests of engineered geothermal wells in the United States: the federal test site in Utah and Fervo Energy's two projects.",
           "Each row is what its page gives; the company's rows are its founders' own papers, not peer reviewed."])
    rows = []
    for name, when, price, carry, shares in FERVO_SERIES:
        rows.append([name, when, price, round(price / FERVO_SPLIT, 2), carry, shares, "S201"])
    for label, date, price, sid in FERVO_PRICES:
        rows.append([label, date, "", price, "", "", sid])
    write("fervo_shareprice", ["series_or_price", "when", "issue_price_usd", "price_on_listed_share_basis_usd", "carrying_value_usd_thousand", "shares_thousand_before_the_split", "source"], rows,
          ["Fervo Energy: the price a share of each series of preferred stock, set on the basis of the listed share, and the share's price since the offering.",
           "The listed-share basis divides the issue price by 0.7194, the reverse stock split effected on 14 May 2026 in connection with the offering (S201, S202); each preferred share converted into one share before the split.",
           "Closing prices are from Stock Analysis, a data vendor (S106), whose page shows only 14 October to 23 December 2026."])
    rows = []
    for when, pref, com, price, basis in FERVO_COUNTS:
        rows.append([when, pref + com, price, round((pref + com) * price / 1000.0, 1), "shares before the split; " + basis, "S201"])
    pre = SHARES_AFTER_IPO - IPO_SHARES
    rows.append(["before the offering, at USD 27.00", round(pre / 1000.0), 27.00, round(pre * 27.0 / 1e6, 1), "shares after the split, without the offering's 80,500,000", "S201, S202"])
    rows.append(["after the offering, at USD 27.00", round(SHARES_AFTER_IPO / 1000.0), 27.00, round(SHARES_AFTER_IPO * 27.0 / 1e6, 1), "shares after the split, both classes, with the underwriters' option", "S201, S202"])
    sh = sum(FERVO_SHARES)
    for label, date, price, sid in FERVO_PRICES[1:]:
        rows.append([label + " (" + date + ")", round(sh / 1000.0), price, round(sh * price / 1e6, 1), "shares outstanding on 5 November 2026", "S202, S106"])
    write("fervo_value", ["when", "shares_thousand", "price_usd", "value_usd_million", "basis", "source"], rows,
          ["Fervo Energy: the value of all shares outstanding at the price of each round, worked out in this thesis from the share counts and prices of its filings.",
           "The sums leave out options (45,047,677 before the split at a weighted average of about USD 1.75 on 29 April 2026), warrants and treasury shares; they are not valuations stated by the company or by any investor."])
    write("fervo_stack", ["layer", "item", "usd_million", "where_it_stands", "source"], [list(x) for x in STACK],
          ["Fervo Energy's capital in one table: corporate equity by series, corporate debt, project equity, project debt, public money and the federal loan that is not closed.",
           "Carrying values are the prospectus's, net of issue costs. The federal loan is a conditional commitment and is not money raised."])
    write("capital_category", ["category", "who", "usd_million", "date", "where_it_stands", "source", "in_niche_total"],
          [list(c) for c in CAPITAL],
          ["Money raised or committed in the twelve months from 24 December 2025 to 24 December 2026, by category.",
           "in_niche_total is yes for money raised or committed by one of the 33 companies with a sum in USD on an open page; a commitment not closed, a selection and the incumbent's issues are shown and not added."])
    write("contracts_buyers", ["seller", "buyer", "mw", "term", "what_it_is", "where_it_stands", "source", "in_niche_sum"],
          [list(c) for c in CONTRACTS],
          ["Power contracts, agreements and options between companies of the thesis and named buyers, with the incumbent's one agreement of 2026 for comparison.",
           "in_niche_sum is yes for a contract or announced purchase with a named buyer and a capacity; an agreement to develop, a partnership, an offer and a memorandum are shown and not added. mw is empty where the page gives none."])
    write("exits_kind", ["kind", "what", "when", "price_or_terms", "where_it_stands", "source"], [list(e) for e in EXITS],
          ["Exits and purchases in and around the niche, by kind: a listing, a merger with a listed shell, a sale of technology, sales of old plants, a purchase of an operator, an investor's sale of a stake."])
    write("beliefs_table", ["chain", "id", "belief", "what_would_settle_it"], [list(b) for b in BELIEFS],
          ["The beliefs a backer of the niche would have to hold, in two chains, the developer's and the supplier's, and the dated fact that would settle each. The evidence for and against is in the thesis."])
    write("open_dates", ["date", "question", "source"], [list(o) for o in OPEN_DATES],
          ["The open questions of the niche that carry a date, in order of date."])

    # the unit model, the floors and the supplier's market: worked out here, each row with its inputs
    s0 = unit()
    write("unit_model", ["line", "at_usd_7000_per_kw", "at_usd_5500_per_kw", "unit", "assumption_and_source"], s0["unit_rows"],
          ["A worked illustration of one kilowatt of enhanced geothermal plant under stated assumptions, each cited; not a forecast and not Fervo Energy's own figures except where a row says so.",
           "Every row is recomputed by sums.py; the thesis's appendix shows the arithmetic."])
    write("contracts_floor", ["contract_or_benchmark", "usd_per_mwh", "basis", "source"], s0["floor_rows"],
          ["Price floors worked out from Fervo Energy's contracted revenue, beside the prices that public pages give.",
           "A floor divides contracted revenue by the energy of the contracted megawatts in every hour of the term; less output means a higher price."])
    write("wells_market", ["line", "low", "high", "unit", "inputs_and_source"], s0["market_rows"],
          ["The market a supplier of the niche sells into, in wells and dollars a well, worked out from cited figures.",
           "Wells per block are Fervo Energy's plan; the cost a well and the share of drilling in project cost are the Department of Energy's of March 2024."])

    # the sources, so that every id in every file resolves
    rows = []
    for t, (pub, title, addr, date) in TABLE_NOTES.items():
        rows.append([t, pub, title, addr, date, "ERW table"])
    for sid in sorted(SRC, key=lambda x: int(x[1:])):
        if int(sid[1:]) < 201:
            rows.append([sid] + list(SRC[sid]))
    for s in d["sources"]:
        pub = s["publisher"]
        kind = ("SEC filing" if "sec.gov" in s["url"] else "investor" if "investor" in pub.lower() else
                "agency" if ("Department of Energy" in pub or "Governor" in pub or "Government of Canada" in pub) else
                "university" if "University" in pub else "company")
        rows.append([s["id"], pub.split(" (")[0], pub, s["url"], "", kind])
    for sid in sorted(SRC, key=lambda x: int(x[1:])):
        if int(sid[1:]) > 315:
            rows.append([sid] + list(SRC[sid]))
    write("sources_list", ["id", "publisher", "title", "address", "date", "kind"], rows,
          ["Every source id used in the thesis and in its data files: publisher, title, address, date where the page gives one, and kind.",
           "T ids are ERW tables; S1 to S148 were first read for the ERW's market report of 22 December 2026; S201 to S315 are the pages of the checked startup records; S316 on were added for this version."])

    # ANNEX: the press, in its own file (written before the scoreboard, whose sums read it)
    rows = []
    for x in REPORTED:
        rows.append([x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[10], x[9], x[11], x[12], x[13]])
    write("rounds_reported", ["round", "first_tier_usd_million", "first_tier_lead", "first_tier_source",
                              "reported_usd_million", "reported_lead", "reported_investors_and_notes", "paper", "day",
                              "annex_source_id", "checked_row", "address", "year", "effect_on_the_first_tier"], rows,
          ["ANNEX, not part of the thesis: what a named paper reported of a round, beside what the thesis's first tier holds.",
           "The first tier is read on the round's own page or filing; the reported columns are what the press said, each read on the paper's own page. A reader who quotes a reported figure quotes the paper.",
           "effect_on_the_first_tier, if the reported sum is taken: replace = it stands in place of the first tier's; add = it is added; same = no change; date = the paper dates a round the first tier holds undated; inside = part of a round the first tier already holds."])

    # the scoreboard of page 1
    s = sums(quiet=True)
    rows = [
        ["companies in the thesis, and of them core", "%d, %d" % (s["companies"], s["core"]), "count", "charts/geothermal_2026_map_segments.csv"],
        ["private rounds and offerings with a sum in USD on an open page, all years", s["tier_total"], "USD million", "charts/geothermal_2026_rounds_class.csv"],
        ["of it Fervo Energy", s["tier_fervo"], "USD million", "charts/geothermal_2026_rounds_class.csv"],
        ["raised or committed in the twelve months, the niche", s["cap_total"], "USD million", "charts/geothermal_2026_capital_category.csv"],
        ["under contract to named buyers, the niche", s["mw_niche"], "MW", "charts/geothermal_2026_contracts_buyers.csv"],
        ["in operation at Fervo Energy on 30 September 2026", 36, "MW", "S202"],
        ["geothermal units started in the United States, 2001 to 2025", s["added_total"], "MW nameplate", "T1"],
        ["expected cost of Fervo's first three blocks", 7000, "USD per kW", "S14"],
        ["value of Fervo's shares at the close of 23 December 2026", s["fervo_value_now"], "USD million", "S202, S106"],
    ]
    write("niche_scoreboard", ["what", "value", "unit", "source"], rows,
          ["The niche in nine numbers, each from a data file of this thesis, an ERW table or a cited page."])


# ---------------------------------------------------------------- the worked illustrations
def unit():
    out = {}
    added = GOOGLE_REV[0] - GOOGLE_REV[1]
    kwy = added * 1e9 / (396000 * 15)
    floor_g = added * 1e9 / (396 * 8760 * 15)
    floor_e = GOOGLE_REV[1] * 1e9 / (658 * 8760 * 15)
    ptc = PTC_ILLUSTRATIVE * 8760 * CF_ILLUSTRATIVE / 1000.0
    rate = GRANITE_MARGIN + SWAP_RATE
    rows = []
    def both(label, f, unit_, how, nd=0):
        a, b = f(7000.0), f(5500.0)
        rows.append([label, round(a, nd), round(b, nd), unit_, how])
        return a, b
    both("cost", lambda c: c, "USD per kW", "reported for the first three blocks; targeted for the eight blocks for Google [S14]")
    both("revenue at the floor price", lambda c: kwy, "USD per kW a year", "USD 4.7 billion of contracted revenue added, over 396 MW and 15 years, if all of it is the Google contract's [S14]")
    both("operating cost", lambda c: OM_ILLUSTRATIVE, "USD per kW a year", "the prospectus's illustrative project [S201]; the modelled baseline has 189.9 to 203.2 [T3]")
    both("left before credits, debt and tax", lambda c: kwy - OM_ILLUSTRATIVE, "USD per kW a year", "revenue less operating cost")
    y1 = both("the same as a yield on cost", lambda c: 100 * (kwy - OM_ILLUSTRATIVE) / c, "per cent a year", "left before credits / cost", 1)
    both("production credit", lambda c: ptc, "USD per kW a year, for ten years", "USD 30 per MWh at a capacity factor of 83%, both from the prospectus's illustration [S201]; ten years by section 45Y [S333]")
    y2 = both("yield on cost with the production credit", lambda c: 100 * (kwy - OM_ILLUSTRATIVE + ptc) / c, "per cent a year, in the ten credit years", "(left + credit) / cost", 1)
    both("or the investment credit, once", lambda c: ITC_RATE * c, "USD per kW", "30% of the investment at the alternative rate of section 48E [S335], if the whole cost qualifies and the credit is sold at face; Fervo took and sold investment credits at Cape Station [S202]")
    y3 = both("yield on cost net of the investment credit", lambda c: 100 * (kwy - OM_ILLUSTRATIVE) / (c * (1 - ITC_RATE)), "per cent a year", "left / (cost less the credit)", 1)
    both("federal loan, eligible project costs", lambda c: LOAN_ELIGIBLE * 1e6 / (LOAN_MW * 1000), "USD per kW", "USD 4,300 million for 1 GW [S1]; conditional, not closed; its rate is not published")
    both("the same as a share of cost", lambda c: 100 * (LOAN_ELIGIBLE * 1e6 / (LOAN_MW * 1000)) / c, "per cent", "4,300 / cost", 1)
    both("cost of Fervo's one project loan, for comparison", lambda c: rate, "per cent a year", "SOFR margin of 3.0% on the Project Granite term loans, with SOFR swapped at 3.9445% from 1 January 2027 [S202]", 4)
    both("redrilling and well replacement", lambda c: float("nan"), "", "not published; Fervo expects a useful life of at least 30 years [S201]")
    rows[-1][1] = rows[-1][2] = "not published"
    out["unit_rows"] = rows
    out.update({"kwy": kwy, "floor_g": floor_g, "floor_e": floor_e, "ptc": ptc, "rate": rate, "y1": y1, "y2": y2, "y3": y3, "added": added})
    out["floor_rows"] = [
        ["Fervo and Google, 396 MW, floor at full output", round(floor_g, 1), "USD 4.7 billion over 396 MW, every hour of 15 years, if the whole sum added is this contract's", "S14"],
        ["Fervo's earlier contracts, 658 MW, floor at full output", round(floor_e, 1), "USD 7.2 billion over 658 MW, every hour of 15 years", "S14, S201"],
        ["Google, at a capacity factor of 83%", round(floor_g / CF_ILLUSTRATIVE, 1), "the floor divided by the capacity factor of the prospectus's illustrative project", "S14, S201"],
        ["Earlier contracts, at a capacity factor of 83%", round(floor_e / CF_ILLUSTRATIVE, 1), "the same", "S14, S201"],
        ["Fervo's prospectus, illustrative project", PRICE_ILLUSTRATIVE, "an assumption of the prospectus, not a contract", "S201"],
        ["Public geothermal contracts with a stated price, November 2019 to June 2025: seven of eight", "67.5 to 75", "the national laboratory's list", "S327"],
        ["The eighth: 100 MW from The Geysers, 10 years", 99, "the same list", "S327"],
        ["Geothermal contracts as the Department of Energy described them in March 2024", "70 to 100", "the liftoff report", "S324"],
        ["Coso, revenue of 2025 over its average output", round(60.7e6 / (105 * 8760), 1), "old contracts its buyer calls well below the market's", "S7"],
    ]
    lo, hi = WELLS_PER_BLOCK
    m = []
    m.append(["megawatts a well, in a 50 MW block", round(BLOCK_MW / hi, 2), round(BLOCK_MW / lo, 2), "MW", "8 to 10 wells a standardised GeoBlock [S201]; blocks of 50 MW in Phase II [S38]"])
    m.append(["wells for Google's 396 MW, eight blocks", 8 * lo, 8 * hi, "wells", "8 blocks x 8 to 10 wells [S14, S201]"])
    w_lo, w_hi = 1054.0 / BLOCK_MW * lo, 1054.0 / BLOCK_MW * hi
    m.append(["wells for Fervo's 1,054 MW under contract, at that design", round(w_lo), round(w_hi), "wells", "1,054 MW / 50 MW x 8 to 10 [S14, S201]"])
    m.append(["well spending for the 396 MW at under USD 5 million a well", round(8 * lo * WELL_COST), round(8 * hi * WELL_COST), "USD million, at most", "the Department of Energy: under USD 5 million a well by the second commercial pilot [S324]"])
    m.append(["well spending for the 1,054 MW on the same figure", round(w_lo * WELL_COST), round(w_hi * WELL_COST), "USD million, at most", "the same"])
    d55, d70 = 396000 * 5500 * DRILL_SHARE / 1e6, 396000 * 7000 * DRILL_SHARE / 1e6
    m.append(["drilling at 40% of the 396 MW's cost", round(d55), round(d70), "USD million", "40% or more of project cost [S324], at USD 5,500 and USD 7,000 per kW [S14]"])
    m.append(["the same a well", round(d55 / (8 * hi), 1), round(d70 / (8 * lo), 1), "USD million a well", "the row above over 80 and over 64 wells"])
    m.append(["geothermal wells drilled in the United States in 2022", US_GEO_WELLS_2022, US_GEO_WELLS_2022, "wells", "the Department of Energy [S324]"])
    m.append(["oil and gas wells a year, 1990 to 2000, average", US_OG_WELLS, US_OG_WELLS, "wells", "the same [S324]"])
    m.append(["Fervo's contracted wells as a multiple of 2022's geothermal wells", round(w_lo / US_GEO_WELLS_2022, 1), round(w_hi / US_GEO_WELLS_2022, 1), "times", "rows above"])
    m.append(["and as a share of one oil and gas year", round(100 * w_lo / US_OG_WELLS, 2), round(100 * w_hi / US_OG_WELLS, 2), "per cent", "rows above"])
    out["market_rows"] = m
    return out


# ---------------------------------------------------------------- the sums
def sums(quiet=False):
    out = {}
    lines = []

    def p(label, value, how=""):
        lines.append("%-74s %s%s" % (label, value, ("   [" + how + "]") if how else ""))

    seg = read("map_segments")
    out["companies"] = len(seg)
    out["core"] = len([r for r in seg if r["scope"] == "core"])
    p("companies / core / edge / full cards", "%d / %d / %d / %d" % (len(seg), out["core"], len(seg) - out["core"], len([r for r in seg if r["card"] == "full"])))
    for s, n in collections.Counter(seg_short(r["segment"]) for r in seg).items():
        p("  segment: " + s, "%d (core %d)" % (n, len([r for r in seg if seg_short(r["segment"]) == s and r["scope"] == "core"])))
    rc = read("rounds_class")
    p("rounds in the class file / from the checked records / added", "%d / %d / %d" % (len(rc), len([r for r in rc if r["origin"] == "checked record"]), len([r for r in rc if r["origin"] != "checked record"])))
    for c, n in collections.Counter(r["class"] for r in rc).items():
        p("  class: " + c, "%d, of them with a sum in USD %d" % (n, len([r for r in rc if r["class"] == c and r["usd_million"]])))
    tier = [r for r in rc if r["in_first_tier"] == "yes"]
    T = lambda rs: sum(float(r["first_tier_usd_million"]) for r in rs)
    out["tier_total"] = round(T(tier), 1)
    out["tier_fervo"] = round(T([r for r in tier if r["company"] == "Fervo Energy"]), 1)
    p("FIRST TIER: rows, USD million", "%d, %.1f" % (len(tier), out["tier_total"]))
    p("  of it venture equity (rows, USD m) / Form D offerings (rows, USD m)", "%d, %.1f / %d, %.1f" % (
        len([r for r in tier if r["class"] == VE]), T([r for r in tier if r["class"] == VE]),
        len([r for r in tier if r["class"] == FD]), T([r for r in tier if r["class"] == FD])))
    p("  of it Fervo, and its share; without Fervo", "%.1f, %.1f%%; %.1f" % (out["tier_fervo"], 100 * out["tier_fervo"] / out["tier_total"], out["tier_total"] - out["tier_fervo"]))
    p("  companies with at least one counted row", len(set(r["company"] for r in tier)))
    core_t = T([r for r in tier if r["scope"] == "core"])
    p("  core companies, edge companies", "%.1f, %.1f" % (core_t, T(tier) - core_t))
    p("  dated rows / undated rows, USD million", "%.1f / %.1f" % (T([r for r in tier if r["year"] != "undated"]), T([r for r in tier if r["year"] == "undated"])))
    out_rows = [r for r in rc if r["class"] in (VE, FD) and r["usd_million"] and r["in_first_tier"] == "no"]
    p("  rows with a sum kept out, so no dollar is counted twice", "%d, USD %.1f million" % (len(out_rows), sum(float(r["usd_million"]) for r in out_rows)), "; ".join("%s %s %.1f" % (r["company"], r["date"], float(r["usd_million"])) for r in out_rows))
    fd_fervo = sum(float(r["usd_million"]) for r in out_rows if r["company"] == "Fervo Energy")
    dated_fervo = T([r for r in tier if r["company"] == "Fervo Energy" and r["year"] != "undated"])
    p("  Fervo with its Form D offerings of 2021 and 2022 in place of its Series A to C", "%.1f + %.1f = %.1f" % (dated_fervo, fd_fervo, dated_fervo + fd_fervo))
    nosum = [r for r in rc if r["class"] == VE and not r["usd_million"]]
    p("venture equity rows with no sum in USD", len(nosum), "; ".join("%s %s" % (r["company"], r["date"]) for r in nosum))
    ven_named = [r for r in rc if r["class"] == VE and r["usd_million"]]
    p("venture equity rows with a sum (the measure of version 1, rebuilt)", "%d, %.1f" % (len(ven_named), sum(float(r["usd_million"]) for r in ven_named)))
    p("  of them in the first tier", "%d, %.1f" % (len([r for r in ven_named if r["in_first_tier"] == "yes"]), sum(float(r["usd_million"]) for r in ven_named if r["in_first_tier"] == "yes")))
    fd = [r for r in rc if r["class"] == FD]
    p("Form D offerings: count, USD million sold", "%d, %.1f" % (len(fd), sum(float(r["usd_million"]) for r in fd)))
    for co in ("Dandelion Energy", "Fervo Energy", "Hephae Energy Technology", "Bedrock Energy", "Quaise Energy"):
        p("  Form D, " + co, "%.1f" % sum(float(r["usd_million"]) for r in fd if r["company"] == co))
    p("Hephae, both filings without the SAFEs twice", "%.1f" % (6.345377 + 17.800464 - HEPHAE_SAFE))
    p("Fervo: Series A to C at carrying value; with Series D and E gross", "%.1f; %.1f" % (13.147 + 28.324 + 140.786, 13.147 + 28.324 + 140.786 + 368.3 + 462.0), "13.1 + 28.3 + 140.8; + 368.3 + 462.0")
    p("Fervo: Series D at carrying value", "%.1f" % ((232753 + 12025 + 133873 + 592) / 1000.0), "232.8 + 12.0 + 133.9 + 0.6")
    for r in read("rounds_year"):
        p("  year %s: tier USD m / rows / Fervo / without Fervo / venture / Form D / no sum" % r["year"],
          " / ".join([r["first_tier_usd_million"], r["rounds_and_offerings_counted"], r["of_which_fervo_usd_million"],
                      r["without_fervo_usd_million"], r["of_which_venture_equity"], r["of_which_form_d"], r["venture_rounds_with_no_usd_sum"]]))
    rcomp = read("rounds_company")
    p("companies with no first-tier row", len([r for r in rcomp if float(r["first_tier_usd_million"]) == 0]))
    for r in sorted(rcomp, key=lambda r: -float(r["first_tier_usd_million"])):
        if float(r["first_tier_usd_million"]) > 0:
            p("  " + r["company"], "%s in %s rows; %s without a sum; awards %s" % (r["first_tier_usd_million"], r["rounds_and_offerings_counted"], r["venture_rounds_with_no_usd_sum"], r["public_awards_usd_million"]))
    for r in read("segments_year"):
        p("  segment " + r["segment"], "%s companies (%s core); all years %s (%.1f%%); 2026 %s; undated %s" % (
            r["companies"], r["of_them_core"], r["usd_all_years"], 100 * float(r["usd_all_years"]) / out["tier_total"], r["usd_2026"], r["usd_undated"]))
    tools = [r for r in read("segments_year") if r["segment"] == TOOL][0]
    p("  toolmakers without Fervo's part of the whole", "%.1f%% of %.1f" % (100 * float(tools["usd_all_years"]) / (out["tier_total"] - out["tier_fervo"]), out["tier_total"] - out["tier_fervo"]))

    inv = read("investors_multi")
    p("investors and funders in two or more companies", len(inv))
    for r in inv:
        p("  " + r["investor"], "%s companies (%s by a round page, %s by its own list): %s" % (r["companies"], r["of_them_by_a_round_page"], r["of_them_by_its_own_list"], r["which_companies"]))
    ri = read("rounds_investor")
    p("investor-round rows / distinct investors", "%d / %d" % (len(ri), len(set(r["investor"] for r in ri))))
    oil = ("Nabors Industries", "Helmerich & Payne", "Baker Hughes", "Vallourec", "ConocoPhillips", "Shell Ventures", "Devon Energy", "bp Ventures", "Chevron Technology Ventures", "Patterson-UTI", "Schlumberger", "OMV AG", "GEOLOG", "Select Energy Services")
    p("companies with an oil and gas name on a round's page", len(set(r["company"] for r in ri if r["investor"] in oil)), "; ".join(sorted(set(r["company"] for r in ri if r["investor"] in oil))))

    org = read("origins_place")
    for g, n in collections.Counter(r["place_group"] for r in org).most_common():
        p("  place group: " + g, n)
    p("  Houston", len([r for r in org if r["place"].startswith("Houston")]))
    for g, n in collections.Counter(r["origin_group"] for r in org).most_common():
        p("  origin group: " + g, n)
    yrs = [int(r["founded"]) for r in org if r["founded"]]
    p("founding year given / not given", "%d / %d" % (len(yrs), len(org) - len(yrs)))
    p("  founded to 2014 / 2017 to 2018 / 2020 to 2022 / 2024; from 2017 on", "%d / %d / %d / %d; %d" % (
        len([y for y in yrs if y <= 2014]), len([y for y in yrs if 2017 <= y <= 2018]),
        len([y for y in yrs if 2020 <= y <= 2022]), len([y for y in yrs if y == 2024]), len([y for y in yrs if y >= 2017])))
    cards = read("startups_card")
    full = set(r["company"] for r in seg if r["card"] == "full")
    for c in ("people", "raised_total", "founders", "founded", "place", "status", "problem"):
        p("  %s given: all 33 / the full cards" % c, "%d / %d" % (len([r for r in cards if r[c] != "not given on the pages read"]),
                                                               len([r for r in cards if r[c] != "not given on the pages read" and r["company"] in full])))
    fc = read("firstcheck_table")
    p("first-check table: rows / on the page / in the file only", "%d / %d / %d" % (len(fc), len([r for r in fc if r["shown_on"] == "page"]), len([r for r in fc if r["shown_on"] == "file"])))
    pg = [r for r in fc if r["shown_on"] == "page"]
    p("  on the page: private money, awards, rows with private money", "%.1f, %.1f, %d" % (sum(float(r["private_money_usd_million"]) for r in pg), sum(float(r["public_awards_usd_million"]) for r in pg), len([r for r in pg if float(r["private_money_usd_million"]) > 0])))
    p("  Eden GeoPower: grants in its own total", "%.1f%%" % (100 * 9.2 / 21.3), "9.2 / 21.3")
    p("companies left out, listed", len(read("companies_leftout")))

    add = read("additions_annual")
    hist = [r for r in add if r["table"] == "T1"]
    out["added_total"] = round(sum(float(r["added_nameplate_mw"]) for r in hist), 1)
    top = max(hist, key=lambda r: float(r["added_nameplate_mw"]))
    p("units started 2001 to 2025: MW, units, largest year", "%.1f, %d, %s (%s)" % (
        out["added_total"], sum(int(r["units"]) for r in hist), top["added_nameplate_mw"], top["year"]))
    p("  2026 to November", "%s MW in %s unit(s)" % (add[-1]["added_nameplate_mw"], add[-1]["units"]))
    p("  33 MW by Fervo's count against 43.0 MW of nameplate", "%.1f%%; USD 7,000 x 33 / 43 = %.0f per nameplate kW" % (100 * 33 / 43.0, 7000 * 33 / 43.0))
    con = read("contracts_buyers")
    insum = [r for r in con if r["in_niche_sum"] == "yes"]
    out["mw_niche"] = sum(int(r["mw"]) for r in insum)
    fervo_mw = sum(int(r["mw"]) for r in insum if r["seller"] == "Fervo Energy")
    p("contract rows / in the sum", "%d / %d" % (len(con), len(insum)))
    p("contracted to named buyers, the niche, MW", out["mw_niche"], "396 + 658 + 100 + 50")
    p("  Fervo's MW and share; without Zanskar's hydrothermal 100 MW", "%d, %.1f%%; %d" % (fervo_mw, 100.0 * fervo_mw / out["mw_niche"], out["mw_niche"] - 100))
    p("  the sum against 2001 to 2025 additions", "%.1f%%" % (100.0 * out["mw_niche"] / out["added_total"]))
    p("  396 MW against the largest year", "%.2f times" % (396 / float(top["added_nameplate_mw"])))
    p("  Google's MW in the sum, without its part of the 658", "%d, %.1f%%" % (446, 100.0 * 446 / out["mw_niche"]), "396 + 50")
    p("  Google: contracted, with the 604 MW offered", 396 + 50 + 604, "396 + 50 + 604")
    fl = read("fleet_operators")
    tot = sum(float(r["net_summer_mw"]) for r in fl)
    top4 = sum(float(r["net_summer_mw"]) for r in fl[:4])
    p("fleet: units, operators, net summer MW", "%d, %d, %.1f" % (sum(int(r["units"]) for r in fl), len(fl), tot))
    p("  four largest operators, MW and share", "%.1f, %.1f%%" % (top4, 100 * top4 / tot), " + ".join(r["net_summer_mw"] for r in fl[:4]))
    p("  each of the four as a share of the fleet", "; ".join("%s %.1f%%" % (r["operator"], 100 * float(r["net_summer_mw"]) / tot) for r in fl[:4]))
    p("  Nevada agreements waiting, MW", 100 + 150, "100 + 150")
    fst = read("fleet_states")
    two = sum(float(r["net_summer_mw"]) for r in fst[:2])
    p("  two largest states, MW and share", "%.1f, %.1f%% (%s, %s)" % (two, 100 * two / tot, fst[0]["state"], fst[1]["state"]))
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
    p("twelve months, the niche, raised or committed, USD million; rows", "%.1f; %d" % (out["cap_total"], len(inn)), " + ".join(r["usd_million"] for r in inn))
    for c in collections.OrderedDict((r["category"], 0) for r in inn):
        v = sum(float(r["usd_million"]) for r in inn if r["category"] == c)
        p("  " + c, "%.1f (%.1f%%), %d rows" % (v, 100 * v / out["cap_total"], len([r for r in inn if r["category"] == c])))
    fv = sum(float(r["usd_million"]) for r in inn if r["who"].startswith("Fervo"))
    p("  Fervo's part and share", "%.1f, %.1f%%" % (fv, 100 * fv / out["cap_total"]), "2,173.5 + 421.4")
    p("  federal commitment against the niche's total", "%.2f times" % (4800 / out["cap_total"]))
    y26 = [r for r in read("rounds_year") if r["year"] == "2026"][0]
    p("  check: private rounds of the twelve months against the first tier's 2026", "%.1f against %s" % (sum(float(r["usd_million"]) for r in inn if r["category"].startswith("private")), y26["first_tier_usd_million"]))
    p("Fervo offering, gross", "%.1f" % (IPO_SHARES * IPO_PRICE / 1e6), "80,500,000 x 27.00")
    p("Ormat share sale, gross; both issues", "%.1f; %.1f" % (7117438 * 84.30 / 1e6, 1000 + 7117438 * 84.30 / 1e6), "7,117,438 x 84.30; + 1,000")

    fs = read("fervo_shareprice")
    ser = [r for r in fs if r["issue_price_usd"]]
    px = collections.OrderedDict((r["when"], float(r["price_on_listed_share_basis_usd"])) for r in fs if not r["issue_price_usd"])
    p("Fervo preferred: sum of carrying values, USD thousand; shares, thousand", "%d; %d" % (sum(int(r["carrying_value_usd_thousand"]) for r in ser), sum(int(r["shares_thousand_before_the_split"]) for r in ser)), "prospectus totals %d; %d" % (FERVO_PREF_TOTAL, FERVO_PREF_SHARES))
    p("  preferred shares x 0.7194, thousand", "%.0f" % (FERVO_PREF_SHARES * FERVO_SPLIT), "the prospectus gives %d shares for the conversion" % FERVO_CONV_SHARES)
    for r in ser:
        b = float(r["price_on_listed_share_basis_usd"])
        p("  %s: listed-share basis; x at 27.00; at 7.79; at 11.38; at 17.64" % r["series_or_price"],
          "%.2f; %.1f; %.2f; %.2f; %.2f" % (b, 27.0 / b, 7.79 / b, 11.38 / b, 17.64 / b), "%s / 0.7194" % r["issue_price_usd"])
    fvv = read("fervo_value")
    for r in fvv:
        p("  value: " + r["when"], "%s thousand shares x %s = USD %s million" % (r["shares_thousand"], r["price_usd"], r["value_usd_million"]))
    v = [float(r["value_usd_million"]) for r in fvv]
    p("  steps: end 2024 / start 2024; end 2025 / end 2024; before offering / end 2025", "%.2f; %.2f; %.2f" % (v[1] / v[0], v[2] / v[1], v[3] / v[2]))
    sh = sum(FERVO_SHARES)
    out["fervo_value_now"] = round(sh * 17.64 / 1e6, 1)
    p("Fervo shares, both classes, 5 November 2026", sh, "287,225,439 + 7,795,412")
    p("  fall from 27.00 to 7.79; to 11.38; to 17.64", "%.1f%%; %.1f%%; %.1f%%" % (100 * (1 - 7.79 / 27), 100 * (1 - 11.38 / 27), 100 * (1 - 17.64 / 27)))
    ev = out["fervo_value_now"] - FERVO_CASH + FERVO_DEBT + FERVO_NCI
    p("  value less cash plus debt plus project preferred, USD million", "%.1f" % ev, "%.1f - %.1f + %.1f + %.1f" % (out["fervo_value_now"], FERVO_CASH, FERVO_DEBT, FERVO_NCI))
    p("  that a contracted MW, USD million; with dilutive instruments, shares thousand", "%.2f; %d" % (ev / 1054, round(sh / 1000.0) + FERVO_DILUTIVE))
    st = read("fervo_stack")
    for layer in collections.OrderedDict((r["layer"], 0) for r in st):
        p("  stack: " + layer, "%.1f in %d rows" % (sum(float(r["usd_million"]) for r in st if r["layer"] == layer), len([r for r in st if r["layer"] == layer])))
    p("  stack rows", len(st))
    p("  project money at 31 December 2025", "%.1f" % (175.0 + 145.6), "175.0 + 145.6")

    u = unit()
    p("Google contract: revenue added, USD billion", "%.1f" % u["added"], "11.9 - 7.2")
    p("  energy at full output over 15 years, GWh", "%.0f" % (396 * 8760 * 15 / 1000.0), "396 x 8,760 x 15")
    for r in u["floor_rows"]:
        p("  floor: " + r[0][:66], r[1])
    for r in u["unit_rows"]:
        p("  unit: " + r[0], "%s | %s  %s" % (r[1], r[2], r[3]))
    p("  years of gross revenue to equal 7,000 and 5,500", "%.1f, %.1f" % (7000 / u["kwy"], 5500 / u["kwy"]))
    p("  Fervo's own illustration: 115 x 8,760 x 0.83 / 1,000 - 160", "%.0f" % (PRICE_ILLUSTRATIVE * 8760 * CF_ILLUSTRATIVE / 1000 - OM_ILLUSTRATIVE))
    p("  yield before credits less the project loan's rate, points", "%.1f at 7,000; %.1f at 5,500" % (u["y1"][0] - u["rate"], u["y1"][1] - u["rate"]))
    for r in u["market_rows"]:
        p("  market: " + r[0], "%s to %s %s" % (r[1], r[2], r[3]))
    ck = read("cost_kw")
    for r in ck:
        p("  cost a kW: " + r["what"][:64], r["usd_per_kw"])
    egs = [r for r in ck if "enhanced binary" in r["what"]]
    p("  7,000 below the two modelled enhanced plants", "; ".join("%.1f%%" % (100 * (1 - 7000 / float(r["usd_per_kw"]))) for r in egs))
    p("  7,000 below the Department's 14,700 of 2023", "%.1f%%" % (100 * (1 - 7000 / 14700.0)))
    p("  cost of blocks 1 to 3 at 7,000 a kW, USD million", "%.0f" % (99000 * 7000 / 1e6), "99 MW x 7,000")
    p("  cost of the 396 MW at 5,500 and at 7,000, USD million", "%.0f, %.0f" % (396000 * 5500 / 1e6, 396000 * 7000 / 1e6))
    # Coso, from Ormat's release (S7): base 340 = 265 + 3 x 25; revenue 60.7, EBITDA 14; batteries 7.8 and 5.8; 105 MW; 470 MW of leases
    p("Coso: base price over EBITDA; with the batteries' EBITDA; a kW of average output", "%.1f times; %.1f times; %.0f" % (340 / 14.0, 340 / (14.0 + 5.8), 340e6 / 105000), "340 / 14; 340 / 19.8; 340 million / 105,000")
    p("  base price check; most the contingent payment can add; price with it", "%d; %.0f; %.0f" % (265 + 3 * 25, 470 * 0.2, 340 + 470 * 0.2), "265 + 75; 470 MW x 0.2; 340 + 94")
    p("  Blue Mountain a kW", "%.0f" % (88.7e6 / 20000), "88.7 million / 20,000")
    p("exits and purchases, rows", len(read("exits_kind")))
    p("open questions with a date", len(read("open_dates")))
    b = read("beliefs_table")
    p("beliefs: all / developer's / supplier's", "%d / %d / %d" % (len(b), len([r for r in b if r["chain"].startswith("the dev")]), len([r for r in b if r["chain"].startswith("the sup")])))
    p("wells in the ladder / published tests", "%d / %d" % (len(read("wells_ladder")), len(read("wells_tests"))))
    src = read("sources_list")
    ids = set(r["id"] for r in src)
    p("sources in the list", len(src))
    import re
    missing = set()
    for fn in sorted(os.listdir(CH)):
        if not fn.endswith(".csv") or fn.endswith("sources_list.csv"):
            continue
        txt = open(os.path.join(CH, fn), encoding="utf-8").read()
        for m in re.findall(r"\b[ST]\d{1,3}\b", txt):
            if m not in ids:
                missing.add((fn, m))
    p("ids in the data files that the sources list lacks", len(missing), "; ".join("%s %s" % x for x in sorted(missing)))
    rep = read("rounds_reported")
    p("ANNEX rows", len(rep))
    for y in ("2022", "2024", "2025", "2026"):
        base = [r for r in read("rounds_year") if r["year"] == y][0]
        delta = 0.0
        for r in rep:
            if r["year"] != y:
                continue
            e = r["effect_on_the_first_tier"]
            if e.startswith("replace") and "date" not in e:
                delta += float(r["reported_usd_million"]) - float(r["first_tier_usd_million"])
            elif e.startswith("add") or "date" in e and r["reported_usd_million"]:
                delta += float(r["reported_usd_million"]) if "replace" in e or e.startswith("add") else float(r["first_tier_usd_million"])
        p("  ANNEX %s: first tier / with the reported sums" % y, "%s / %.1f" % (base["first_tier_usd_million"], float(base["first_tier_usd_million"]) + delta))
    if not quiet:
        print("\n".join(lines))
    return out


if __name__ == "__main__":
    if "--write" in sys.argv:
        build()
        print("data files written to", CH)
    else:
        sums()
