"""Next-generation geothermal in the United States, thesis of 24 December 2026, version 3: the data files and the sums.

  python docs/state/c996/thesis/sums.py --write   writes every data file under docs/state/c996/thesis/charts/
  python docs/state/c996/thesis/sums.py           reads the data files and prints every worked-out figure and count

Run from the repository root. The data files come from the checked startup records
(docs/state/c996/store/startups_checked.json), from five ERW tables and from figures on cited pages, entered
below with their source ids. Nothing is estimated or filled in. In version 3 what the press reported stands in the thesis in marked columns:
the file geothermal_2026_rounds_reported.csv and every column whose name says 'reported' hold it, and no worked
figure of the first tier is built on it. The block marked VERSION 3 near the end holds what this version adds.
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
# project buys. Core: that, with three tests passed: work in the United States, a private round or offering on a page
# read, and a dated page read that is no older than four years. In scope and not proven: one of the tests fails, and
# the failing test is named. Another business: the product is outside the first sentence (heat for buildings, lithium,
# heat from oil and gas wells, pressure storage); such a company is on the map and in no core sum.
FIND, TOOL, EGS, OTHER, HOT, LOOP, CONV, REUSE, MIN, HEAT = (
    "Find the resource", "Drill, complete and measure", "Build and run the wells: enhanced",
    "Build and run the wells: design not stated", "Build and run the wells: superhot",
    "Build and run the wells: closed loop", "Convert and store", "Reuse old wells", "Minerals beside power",
    "Heat for buildings")
SEG = collections.OrderedDict([
    ("Zanskar", (FIND, "core", "")),
    ("Ignis Energy", (FIND, "core", "")),
    ("TLS Geothermics", (FIND, "core", "")),   # version 5: it passes all three tests on the pages read (US company and projects S217, S304, S307; a round of 2022 without a sum in USD S304; a dated page of 2026 S217)
    ("GA Drilling", (TOOL, "core", "")),
    ("Hephae Energy Technology", (TOOL, "core", "")),
    ("Eden GeoPower", (TOOL, "core", "")),
    ("TerraFerno", (TOOL, "edge", "Canadian; no US office, project or customer on a page read")),
    ("TerraWave Energy", (TOOL, "edge", "an Israeli company by its site's terms; no US office or project on a page read")),
    ("Ozark Integrated Circuits", (TOOL, "edge", "public awards only; no private money on a page read")),
    ("Teverra", (TOOL, "edge", "grants and contracts only; no private money on a page read")),
    ("GTO Technologies", (TOOL, "core", "")),
    ("Fervo Energy", (EGS, "core", "")),
    ("400C Energy", (EGS, "edge", "a federal selection only; no private money on a page read")),
    ("AlterG Resources", (EGS, "edge", "a federal selection only; no investor named on a page read")),
    ("Birch Geothermal", (EGS, "edge", "fails test 2: no round on a page open to us; an investor's portfolio page links to it")),
    ("Criterion Energy Partners", (OTHER, "edge", "fails the third test: the one page read is its investor's release of March 2022, and its own site does not answer")),
    ("Endurance Energy", (OTHER, "edge", "fails tests 2 and 3 on the first tier: known by report only")),
    ("Mazama Energy", (HOT, "core", "")),
    ("Quaise Energy", (HOT, "core", "")),
    ("XGS Energy", (LOOP, "core", "")),
    ("Eavor Technologies", (LOOP, "core", "")),
    ("Rodatherm Energy", (LOOP, "core", "")),
    ("GreenFire Energy", (LOOP, "core", "")),
    ("Critical Energy", (CONV, "edge", "fails test 1: no page says where it works; its own page lists an investment of June 2026 without a sum")),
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
    ("Darcy Geothermal", (HEAT, "edge", "ground-source heat, not power")),
    ("Dig Energy", (HEAT, "edge", "ground-source heat, not power")),
])
# the companies with a full card in the thesis: the core, and six at the edge with the fullest record
FULL = [n for n, v in SEG.items() if v[1] == "core"]   # version 3: a full card for each core company, one row for each at the edge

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
    "Darcy Geothermal": ("New Brighton, Minnesota", "one company in the state", "US", "MN", "darcysolutions.com"),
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
    "Dandelion Energy": 2017, "Darcy Geothermal": 2018, "CeraPhi Energy": 2020, "ICE Thermal Harvesting": 2021,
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
    "Darcy Geothermal": ("a university: a University of Minnesota spin-out, established by geologists", "university", "S277, S278"),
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
    "Critical Energy": ("no round on a page open to us", "demonstration unit"),
    "Sage Geosystems": ("Series B", "first storage facility"),
    "Quidnet Energy": ("Series B, then a strategic investment", "technology acquired"),
    "Gradient Geothermal": ("federal selection only", "pilot"), "Geothermix": ("federal selection only", "before first unit"),
    "ICE Thermal Harvesting": ("initial round, 2021", "pilot, 2023"), "CeraPhi Energy": ("private investment, in pounds", "first conversions"),
    "Controlled Thermal Resources": ("venture equity, one cheque", "not built; merger with a listed shell agreed"),
    "EnergySource Minerals": ("strategic investment, 2022", "project in development"),
    "Bedrock Energy": ("Series A, then a financing", "commercial projects"),
    "Dandelion Energy": ("Series C", "commercial"),
    "Darcy Geothermal": ("Series B", "commercial projects"), "Dig Energy": ("seed", "first commercial project"),
}
FURTHEST = {  # megawatts contracted, or the furthest project, in a few words
    "Zanskar": "100 MW for Amazon through NV Energy (hydrothermal); one plant running",
    "Ignis Energy": "second of five gradient wells drilling, Nevada",
    "TLS Geothermics": "six exploration projects in Nevada",
    "GA Drilling": "field tests in Norway, 2026; partner in a Utah well re-entry",
    "Hephae Energy Technology": "a tool its investor's page says works above 210 C",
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
    "Darcy Geothermal": "more than 80 projects built or contracted",
    "Dig Energy": "first commercial project, Boston, on its investor's page of 9 September 2025",
}

PLACE.update({
    "GTO Technologies": ("not given; a startup of the Colorado School of Mines", "not given", "US", "", ""),
    "Birch Geothermal": ("Colorado (no city on its site)", "Colorado", "US", "CO", "birchgeothermal.com"),
    "Endurance Energy": ("not given on a page open to us", "not given", "US", "", ""),
})
ORIGIN.update({
    "GTO Technologies": ("a university: founded by faculty of the Colorado School of Mines", "university", "S347, S348"),
})
STAGE.update({
    "GTO Technologies": ("seed", "tools under development"),
    "Birch Geothermal": ("no round on a page open to us", "before first well"),
    "Endurance Energy": ("no round on a page open to us", "not on a page open to us"),
})
FURTHEST.update({
    "GTO Technologies": "frac sleeves and a wellbore tractor under development",
    "Birch Geothermal": "no project named on its site",
    "Endurance Energy": "not on a page open to us",
})
RENAME = {"Darcy Solutions": "Darcy Geothermal"}   # the company's own page calls it Darcy Geothermal (S276); its site is darcysolutions.com
# companies added in version 3, with the fields the facts read on primary pages bear (GTO Technologies, Birch Geothermal);
# Endurance Energy has no primary page open to us and every field of it is in the reported columns only
V3_UPS = [
    {"name": "GTO Technologies", "rounds": [], "cells": {
        "founders": {"value": "Will Fleckenstein, a founder", "sid": "S347, S348", "as_of": "2026-01-14"},
        "solution": {"value": "A multistage fracture stimulation technology with cemented casing frac sleeves for enhanced geothermal systems, with a wellbore tractor that detects and controls the flow of wellbore fluid", "sid": "S347", "as_of": "2026-01-14"},
        "status": {"value": "Closed the final USD 2.7 million of its seed round of USD 5 million, led by the Grantham Foundation; its tools are under development, and it says they give a 50 percent uplift in power over the 30-year life of the wells (its own claim)", "sid": "S347", "as_of": "2026-01-14"},
        "raised_total": {"value": "USD 5 million of seed funding by 14 January 2026", "sid": "S347", "as_of": "2026-01-14"},
        "us_work": {"value": "A startup of the Colorado School of Mines, holding exclusive license rights to multiple patents", "sid": "S347", "as_of": "2026-01-14"}}},
    {"name": "Birch Geothermal", "rounds": [], "cells": {
        "place": {"value": "Colorado, United States", "sid": "S349", "as_of": "2026"},
        "founders": {"value": "Mike Matson (chief executive), Matt Minnick (chief geoscientist) and Koenraad Beckers (head of engineering), co-founders", "sid": "S349", "as_of": "2026"},
        "solution": {"value": "Second-generation enhanced geothermal systems: flow control, intelligent wells and optimized reservoirs, to reduce water loss and extend system life", "sid": "S349", "as_of": "2026"}}},
    {"name": "Endurance Energy", "rounds": [], "cells": {}},
]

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
    ("Zanskar", 0): (VE, 12.0, "the sum by a headline under the year 2022 on the news list of another investor, Munich Re Ventures: 'Zanskar Announces $12M Series A Funding for Geothermal Discovery Tech' (S346)"),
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
    ("Darcy Geothermal", 0): (GR, 5.0, "nearly USD 5 million of federal research awards to 3 October 2024"),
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
    ("Darcy Geothermal", "", "Series B of about USD 15 million (the company's release carries no date)", VE, 15.0, "Aligned Climate Capital and B\u00fcetigen", "Aligned Climate Capital; B\u00fcetigen", "counted at 15", "S276"),
    ("TerraWave Energy", "2026-12", "a raise of USD 22 million, by the headlines of press coverage that the company lists in its own newsroom, dated 3 to 7 December 2026; the page does not say equity or seed and names no investor", VE, 22.0, "", "", "a headline on the company's own page; kind not stated", "S339"),
    ("TLS Geothermics", "2022", "investment by the French institutional investors NORIA and ADEME Investissement, under the page's heading 'Seed funding & Series A'", VE, None, "", "NORIA; ADEME Investissement", "EUR 13.3 million: euros, not converted", "S304"),
    # version 5: the company's own home page lists the investment under its updates, with no sum, round or other investor
    ("Critical Energy", "2026-06-18", "an investment by MaC Venture Capital, by an item of the list of updates on the company's own home page; no sum and no round named", VE, None, "", "MaC Venture Capital", "no sum on the page", "S381"),
    ("XGS Energy", "2025-03-27", "a headline on the portfolio page of its investor Valo Ventures: 'XGS Energy Secures $13M'; the page does not say what kind of money it is and names no investor", VE, 13.0, "", "", "a headline on an investor's own page; kind not stated", "S214"),
    ("Quaise Energy", "2020-05-22", "Form D offering of Quaise, Inc.: equity, first sale 22 May 2020; USD 6,031,890 sold to 5 investors; no series and no investor named", FD, 6.03189, "", "", "", "S342"),
    ("Quaise Energy", "2021-07-30", "Form D offering of Quaise, Inc.: equity and an option, warrant or other right, first sale 30 July 2021; USD 12,000,000 sold to 1 investor; no series and no investor named", FD, 12.0, "", "", "", "S343"),
    ("Quaise Energy", "2022-01-24", "Form D offering of Quaise Energy, Inc.: equity, first sale 24 January 2022; USD 51,990,988 sold to 26 investors at the amendment signed 8 June 2022; no series and no investor named", FD, 51.990988, "", "", "the sum sold at the amendment", "S344"),
    ("Quaise Energy", "2023-11-29", "Form D offering of Quaise Energy, Inc.: equity and an option, warrant or other right, first sale 29 November 2023; USD 13,079,903 sold of USD 25,000,000 offered, to 9 investors, at the notice signed 11 December 2023", FD, 13.079903, "", "", "", "S345"),
    ("GTO Technologies", "2024-10-17", "initial close of a seed round: USD 1.7 million towards a goal of USD 5 million; biggest investor so far the Grantham Foundation", VE, 1.7, "", "Grantham Foundation", "", "S348"),
    ("GTO Technologies", "", "the part of the USD 5 million seed round closed between the initial close and the final close (5.0 less 1.7 less 2.7); its page gives it no date", VE, 0.6, "Grantham Foundation", "Grantham Foundation", "the round's lead by the school's page of 14 January 2026", "S347"),
    ("GTO Technologies", "2026-01-14", "final close of the seed round of USD 5 million: the final USD 2.7 million; lead investor of the round the Grantham Foundation", VE, 2.7, "Grantham Foundation", "Grantham Foundation", "", "S347"),
    # version 4: two rounds that stand on open primary pages (rows L18 and L19 of the facts gathered for it)
    ("Dandelion Energy", "2024-10-18", "Series C of USD 40 million, by the page of the law firm that advised the company, dated 18 October 2024", VE, 40.0, "Google Ventures", "Google Ventures; Collaborative Fund; LenX; Breakthrough Energy Ventures; NGP", "the law firm's own page; the company's site is not open to us", "S356"),
    ("Dig Energy", "2025-09-09", "a headline on the news index of its investor Avila VC, dated 9/9/25: a seed of $5M; the index names no lead and gives the sum only in that title", VE, 5.0, "", "Avila VC", "a headline on an investor's own page; counted by the rule for a headline that names a sum", "S357"),
]
GA_SAFE = 19.4   # USD million of GA Drilling's round that is converted SAFEs, S338
HEPHAE_SAFE = 6.30046975  # USD million of the 2026 filing that is converted SAFEs, S263
# rows that carry a sum and are still kept out of the first tier, so that no dollar is counted twice
NOT_IN_TIER = {
    ("Fervo Energy", "2021-03-18"): "may be the same money as the prospectus's Series B, which is counted",
    ("Fervo Energy", "2022-08-08"): "may be the same money as the prospectus's Series C, which is counted",
    ("Bedrock Energy", "2022-07-22"): "may be part of the USD 8.5 million its news page lists for 2023",
    ("Quaise Energy", "2023-11-29"): "may be the first sales of the Series A1 of USD 21 million closed on 12 March 2024, which is counted",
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
    # version 5: one treatment for a portfolio page, Birch Geothermal's as Critical Energy's
    ("Montauk Capital", "Birch Geothermal", "", "its portfolio page carries a link to the company's site beside the words 'Next-gen enhanced geothermal systems developer', without the name in text", "S350", "portfolio page"),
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
OILGAS = ("Nabors Industries", "Helmerich & Payne", "Baker Hughes", "Vallourec", "ConocoPhillips", "Shell Ventures", "Devon Energy", "bp Ventures", "Chevron Technology Ventures", "Patterson-UTI", "Schlumberger", "OMV AG", "GEOLOG", "Select Energy Services")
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
FERVO_PLACED = [("Series B", "2021", 26.323996), ("Series C-1", "2022", 138.220593)]   # S203, S204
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
    ("Zanskar", "NV Energy, for Amazon's data centers", 100, "not given on the pages open to us", "power that Amazon says it is working with NV Energy to add, planned; no page read states a contract; a hydrothermal resource found by a new method", "planned, by Amazon's page; NV Energy's agreements with large customers wait for Nevada's commission, in a filing that does not name Zanskar", "S238, S42", "yes"),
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
    ("Fervo, GeoBlocks 1 to 3, expected total cost", 7000, "expected, as of 9 November 2026; wellfield, surface facilities and plant equipment", "S14, S202"),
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
    ("Mazama Energy", "Newberry, Oregon, first well", "2025", None, "not given in the passage read", "629 F (331 C)", "", "reservoir created", "S216"),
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
    ("Hephae Energy Technology", ("measurement-while-drilling tools for hot wells", "not on a page open to us", "page")),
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
    ("2027-03-31", "What does Nevada's commission decide on NV Energy's agreements with large customers and on Ormat's up to 150 MW?", "S42, S51"),
    ("2027-03-31", "Does Ormat's purchase of Coso close, and at what final price?", "S7"),
    ("2027-09-30", "Does Fervo elect the expansion's part of the federal loan by the date set, and does the loan close?", "S148"),
    ("2027-12-31", "Does Mazama's Project Ceres demonstrate power in 2027, and does Sage's plant with Ormat in Nevada finish?", "S216, S209"),
    ("2028-06-30", "Does first power reach Google from Cape Station in the middle of 2028, with transmission for all 396 MW, and at what cost a kilowatt?", "S14, S202"),
    ("2029-03-31", "Does Controlled Thermal Resources' 50 MW Stage 1 reach commercial operation in the first quarter of 2029?", "S282"),
    ("2030-12-31", "Do Zanskar's 100 MW and XGS Energy's 150 MW stand by 2030?", "S238, S213"),
]
BELIEFS = [  # chain, number, short name, settles when
    ("the developer's", "D1", "An engineered reservoir holds its heat and its water for a contract's life", "Fervo's reports on its first three blocks through 2027; the result of the federal test site's long circulation test"),
    ("the developer's", "D2", "The cost of a kilowatt falls from about USD 7,000 to USD 5,500 by 2028", "the cost Fervo reports for the eight blocks that serve Google, whose power is expected in four sub-tranches of 99 MW from 2028"),
    ("the developer's", "D3", "Buyers pay a premium for firm power, for 15 years", "a published contract price; Nevada's decisions in early 2027"),
    ("the developer's", "D4", "Wires arrive when the plant does", "first power to Google in the middle of 2028"),
    ("the developer's", "D5", "Hotter rock gives more power a well", "Mazama's power demonstration in 2027"),
    ("the developer's", "D6", "Federal support outlasts the build", "the closing of the loan to Fervo, which has no date; 30 September 2027 is the day to elect its second part"),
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
    # S144, a trade paper's page kept from the market report, is out since the second read of the added rows: the page is not readable by us, and no file cites it.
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


# Version 5: a blank is said in one of two wordings. "no page says": the open pages were read and are silent.
# "not readable by us": the page that would say it stands on a host our reader may not open.
# Older rows said "not on a page open to us" for both; every cell passes through blank5() as it is written.
CLOSED_SITE5 = ("Fervo Energy", "Zanskar", "Quaise Energy", "Mazama Energy", "XGS Energy", "GreenFire Energy", "Hephae Energy Technology", "Dandelion Energy")   # 400C Energy is not here: only its media page is closed, and that page was read on 22 September 2026 (S262)
BLANK5 = [
    ("tests 1 and 2: no US office, project or customer, and no round, on a page open to us", "tests 1 and 2: no page says of a US office, project or customer, or of a round"),
    ("the lead and investors are on papers not open to us", "the lead and investors are on papers not readable by us"),
    ("not on a paper open to us", "on a paper not readable by us"),
    ("is not open to us", "is not readable by us"),
    ("has no primary page open to us", "has no primary page readable by us"),
    ("has a run in a geothermal well on a page open to us", "has a run in a geothermal well on a page read"),
    ("not given on the pages open to us", "no page says"), ("not given on a page open to us", "no page says"),
    ("series not on a page open to us", "no page says the series"), ("standing not on a page open to us", "no page says its standing"),
    ("none on a page open to us", "none: no page says"),
    ("not on a page open to us", "no page says"),
    (", on a page open to us", ": no page says"), (" on a page open to us", ": no page says"),
    ("pages open to us", "pages read"), ("open to us", "read"),
]


def blank5(row):
    """One row of a data file with every blank in one of the two wordings; a row naming a company whose own site is closed says so."""
    row = ["" if v is None else v for v in row]
    names = [v for v in row if isinstance(v, str)]
    closed = any(v in CLOSED_SITE5 or v.split(":")[0] in CLOSED_SITE5 for v in names)
    endurance = any(v == "Endurance Energy" for v in names)
    out = []
    for v in row:
        if isinstance(v, str) and "open to us" in v:
            for a, b in BLANK5:
                v = v.replace(a, b)
            if endurance:
                v = v.replace("no page says", "not readable by us")
            elif closed and "not readable by us" not in v:
                # one wording a cell: where the company's own site is closed the blank is of the second kind
                v = "not readable by us: its own site" if v.strip() == "no page says" else v.replace("no page says", "not readable by us (its own site)", 1)
        out.append(v)
    return out


def write(name, header, rows, notes):
    os.makedirs(CH, exist_ok=True)
    path = os.path.join(CH, P + name + ".csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        for n in notes:
            f.write("# " + blank5([n])[0] + "\n")
        f.write("# Written " + DAY + " by docs/state/c996/thesis/sums.py --write\n")
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(blank5(r))
    return path


def read(name, every=False):
    path = os.path.join(CH, P + name + ".csv")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    i = 0
    while lines[i].startswith("#"):
        i += 1
    rows = list(csv.DictReader(lines[i:]))
    if name == "map_segments" and not every:
        # version 5: the file also holds the names looked at and left out, with their tests; the layers below read the companies on the map
        rows = [r for r in rows if r.get("on_the_map", "yes") != "no"]
    return rows


def year_of(date):
    return date[:4] if date[:4].isdigit() else "undated"


def seg_short(s):
    return "Build and run the wells" if s.startswith("Build") else s


def fnum(x):
    return float(x) if x not in ("", None) else 0.0


# ---------------------------------------------------------------- writing the data files
def build():
    d = store()
    ups = {RENAME.get(s["name"], s["name"]): s for s in d["startups"]}
    for s in V3_UPS:
        ups[s["name"]] = s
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
                           "origin": "added to the checked records"})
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
                if r["company"] == "GA Drilling" and r["date"] == "":
                    tusd = round(r["usd"] - GA_SAFE, 6)
                    why = "counted less the converted SAFEs of USD 19.4 million: a conversion is not new money, and the page does not say when or from whom the SAFE money came (Nabors's USD 8 million of 2022 is counted in its own row)"
        elif r["class"] in (VE, FD):
            why = "no sum in USD on the page"
        r["tier"], r["tier_usd"], r["why"] = tier, tusd, why
        rows.append([r["company"], SEG[r["company"]][0], SEG[r["company"]][1], r["date"] or "undated on its page",
                     year_of(r["date"]), r["kind"], r["class"], r["usd"], tier, tusd, why, r["lead"],
                     "; ".join(r["investors"]), r["note"], r["source"], r["origin"]])
    write("rounds_class", ["company", "segment", "scope", "date", "year", "kind_as_the_page_words_it", "class",
                           "usd_million", "in_first_tier", "first_tier_usd_million", "why_not_or_how_counted", "lead",
                           "investors", "note", "source", "origin"], rows,
          ["Every round of the companies of the thesis that stands on a page open to its reader, with the class this thesis gives it.",
           "Classes: " + "; ".join("%s = %s" % (k, v) for k, v in CLASS_DEF.items()) + ".",
           "First tier: venture equity and Form D offerings with a sum in USD, each dollar once; in_first_tier is no where a row may repeat another's money, and the reason is given.",
           "usd_million is empty where the page gives no sum or a sum in another currency. A round whose page gives no date has year 'undated' and is in the all-years total only.",
           "Source: the checked startup records of 24 December 2026 and, for origin 'added to the checked records', Fervo Energy's prospectus, Quaise Energy's Form D filings, the Colorado School of Mines' pages and five company or investor pages; each source id resolves in geothermal_2026_sources_list.csv."])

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
    file_rows = [r + ["first", "yes" if r[0] in OILGAS else ""] for r in inv_rows]
    for inv, co, date, what, lead, rid in REPORTED_LINKS:
        file_rows.append([inv, co, date, what, "", lead, "reported by a paper", rid, "reported", "yes" if inv in OILGAS else ""])
    write("rounds_investor", ["investor", "company", "date", "class_or_what", "round_usd_million", "lead",
                              "basis", "source", "tier", "oil_and_gas_name"], file_rows,
          ["One row an investor a round, names normalised by the alias table of sums.py, lead marked.",
           "basis: 'round page' when the page of a round names the investor; 'portfolio page' when the investor's own page lists the company; 'agency list or filing' for a public funder named on the agency's list or in the company's filing.",
           "round_usd_million is the whole round's sum, not the investor's part.",
           "tier: first = on the round's own page, a portfolio page, an agency's list or a filing; reported = what a named paper reported, with the paper's R id as source. No count of the first tier uses a reported row.",
           "oil_and_gas_name is yes for the names this thesis classes as oil and gas companies or their venture arms: " + "; ".join(OILGAS) + "."])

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
          ["Investors and funders in two or more of the companies, under one rule: a round's page names the investor, or its own portfolio page (for a public funder its own list, or the company's filing) names the company.",
           "From geothermal_2026_rounds_investor.csv. A round on a closed host is not counted, so the list is a floor."])

    # by year, by company, by segment and year
    def tier_rows():
        return [r for r in rc if r["tier"] == "yes"]
    # allocations by year: one (row, year, USD million) each, with Fervo's Series B and C placed by FERVO_PLACED
    alloc = []
    for r in rc:
        if r["tier"] != "yes":
            continue
        placed = None
        if r["company"] == "Fervo Energy" and r["date"] == "":
            for word, yr, usd in FERVO_PLACED:
                if word in r["kind"]:
                    placed = (yr, usd)
        if placed:
            alloc.append((r, placed[0], placed[1]))
            alloc.append((r, "undated", r["tier_usd"] - placed[1]))
        else:
            alloc.append((r, year_of(r["date"]), r["tier_usd"]))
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
            years[y]["n"] += 1
        elif r["class"] == VE and r["usd"] is None:
            years[y]["nosum"] += 1
    for r, y, usd in alloc:
        years[y]["usd"] += usd
        years[y]["ve" if r["class"] == VE else "fd"] += usd
        if r["company"] == "Fervo Energy":
            years[y]["fervo"] += usd
    rows = []
    for y in sorted(years, key=lambda k: (k == "undated", k)):
        v = years[y]
        rows.append([y, round(v["usd"], 1), v["n"], round(v["fervo"], 1), round(v["usd"] - v["fervo"], 1),
                     round(v["ve"], 1), round(v["fd"], 1), v["nosum"], round(v["usd"], 3)])
    write("rounds_year", ["year", "first_tier_usd_million", "rounds_and_offerings_counted", "of_which_fervo_usd_million",
                          "without_fervo_usd_million", "of_which_venture_equity", "of_which_form_d",
                          "venture_rounds_with_no_usd_sum", "first_tier_usd_million_to_three_decimals"], rows,
          ["The first tier by year: venture equity rounds and Form D offerings with a sum in USD on an open page, each dollar once.",
           "The companies of the thesis; from geothermal_2026_rounds_class.csv. 'undated' holds rounds whose page gives a sum and no date; years before 2017 hold only rounds with no sum.",
           "A Form D is placed in the year of its first sale. Fervo Energy's Series B and Series C, which the prospectus's table does not date, are placed in 2021 and 2022 for the sums and first-sale dates of its two Form D filings (USD 26.3 million, S203; USD 138.2 million, S204); the rest of their carrying value stays undated. That reading is this thesis's, not the filings'."])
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
    # where its page places it after the dated ones (GA Drilling, Darcy Geothermal)
    for n in ("GA Drilling", "Darcy Geothermal"):   # the undated round, not the small undated part of another
        comp[n]["last"] = [r for r in rc if r["company"] == n and r["date"] == "" and r["class"] == VE][0]
    comp["GTO Technologies"]["last"] = [r for r in rc if r["company"] == "GTO Technologies" and r["date"] == "2026-01-14"][0]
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
            v = sum(usd for r, yy, usd in alloc if seg_short(SEG[r["company"]][0]) == s and
                    ((y == "to 2020" and yy.isdigit() and int(yy) <= 2020) or yy == y))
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
          [[n, v[0], v[1], v[2], "full" if n in FULL else "one row"] for n, v in SEG.items()],
          ["The companies of the thesis, each in one segment of the chain, core or edge.",
           "Scope: a company whose product or project makes geothermal power from a resource that conventional practice could not find or use, or a tool, service or plant such a project buys; core with US work and private money on a page read, edge where one test fails."])
    write("companies_key", ["company", "segment", "core_or_edge", "country", "state", "domain", "stage", "development"],
          [[n, SEG[n][0], SEG[n][1], PLACE[n][2], PLACE[n][3], PLACE[n][4], STAGE[n][0], STAGE[n][1]] for n in SEG],
          ["The key of the companies: segment, core or edge, country and state of the head office as the pages give them, the company's domain, and its stage.",
           "stage is the latest round as its page words it; development is how far the product or project is. Countries by ISO code."])
    rows = []
    for n in SEG:
        o = ORIGIN.get(n, ("not given on the pages read", "not given", ""))
        rows.append([n, SEG[n][1], PLACE[n][0], PLACE[n][1], FOUNDED.get(n, ""), o[0], o[1], o[2]])
    write("origins_place", ["company", "scope", "place", "place_group", "founded", "earlier_work_or_origin",
                            "origin_group", "source_of_origin"], rows,
          ["Place and year founded of the companies, and what a page says its founders did before or what it came out of.",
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
          ["The profile of each of the companies: every field as it was read on its page, with the page's source id and date.",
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
          ["Companies looked at for the thesis and left out, one line each, from the records of what was dropped and of what waits on permission.",
           "No page of version 5 reads this file: it is on the earlier basis. The names left out under the scope tests, 22 of them, are the rows of geothermal_2026_map_segments.csv whose status_v5 begins 'left out' or 'not readable'; two names of this file are in scope there."])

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
    con_mw = sum(c[2] for c in CONTRACTS if c[7] == "yes" and c[0] == "Fervo Energy")  # under contract: Fervo's rows alone, since the third reading
    con_src = ", ".join(sorted(set(x.strip() for c in CONTRACTS if c[7] == "yes" and c[0] == "Fervo Energy" for x in c[6].split(",")), key=lambda x: int(x[1:])))
    assert con_mw == 1054, con_mw
    rows = [r + [con_mw, con_src] for r in rows]
    write("additions_annual", ["year", "added_nameplate_mw", "units", "table", "under_contract_to_named_buyers_mw", "under_contract_sources"], rows,
          ["under_contract_to_named_buyers_mw is one sum and not a year's figure, the same on every row: the megawatts under contract to named buyers on 24 December 2026 (Fervo's two rows of geothermal_2026_contracts_buyers.csv with in_niche_sum yes; the 100 MW that Amazon says it is working with NV Energy to add from Zanskar are not in it), which page 4's headline sets against the megawatts started in 2001 to 2025; under_contract_sources holds its source ids.",
           "Geothermal generating units started in the United States by year, nameplate MW, 2001 to 2025, and the year under way.",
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
    five = ["yes" if (t[4] and t[4] != "not given") else "no" for t in TESTS]
    assert five.count("yes") == 5, five
    write("wells_tests", ["site", "who_ran_and_reports_it", "when", "days", "flow", "temperature", "result", "source", "one_of_the_five_flow_tests"],
          [list(t) + [f] for t, f in zip(TESTS, five)],
          ["one_of_the_five_flow_tests is yes for the five rows whose page gives a flow, the five the headline of page 5 counts; it is no for the circulation test begun in August 2026, which has no result on its page, and for Project Red in operation, which is a plant running and not a test.",
           "Published flow tests of engineered geothermal wells in the United States: the federal test site in Utah and Fervo Energy's two projects.",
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
    write("capital_category", ["category", "who", "usd_million", "date", "where_it_stands", "source", "in_niche_total", "in_the_page_table"],
          [list(c) + ["yes" if ((c[6] == "yes" and not c[1].startswith("Bedrock Energy")) or c[0].startswith("federal")) else "no"] for c in CAPITAL],
          ["in_the_page_table is yes for the 11 rows of page 7's table: the ten rows in the in-scope total and the federal commitment; it is no for the five rows the file holds beside them: Bedrock Energy's financing and Controlled Thermal Resources' notes, which the page names in a sentence as outside the total, the Department of Energy's selections and the incumbent's two issues.",
           "Money raised or committed in the twelve months from 24 December 2025 to 24 December 2026, by category.",
           "in_niche_total is yes for money raised or committed by one of the companies with a sum in USD on an open page; a commitment not closed, a selection and the incumbent's issues are shown and not added."])
    write("contracts_buyers", ["seller", "buyer", "mw", "term", "what_it_is", "where_it_stands", "source", "in_niche_sum"],
          [list(c) for c in CONTRACTS],
          ["Power contracts, agreements and options between companies of the thesis and named buyers, with the incumbent's one agreement of 2026 for comparison.",
           "in_niche_sum is yes for a contract with a named buyer and a capacity, and for the 100 MW that Amazon says it is working with NV Energy to add from Zanskar, by Amazon's own page, for which no page read states a contract; an agreement to develop, a partnership, an offer and a memorandum are shown and not added. mw is empty where the page gives none."])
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
    both("cost", lambda c: c, "USD per kW", "expected for the first three blocks; targeted for the eight blocks for Google [S14]")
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
        ["Fervo and Google, 396 MW, floor at full output", round(floor_g, 1), "approximately USD 4.7 billion added (our subtraction of the release's two figures) over 396 MW, every hour of 15 years, if the whole sum added is this contract's", "S14"],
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

    inv = [r for r in read("investors_multi") if r.get("two_or_more_in_the_first_tier", "yes") == "yes"]
    p("investors and funders in two or more companies", len(inv))
    for r in inv:
        p("  " + r["investor"], "%s companies (%s by a round page, %s by its own list): %s" % (r["companies"], r["of_them_by_a_round_page"], r["of_them_by_its_own_list"], r["which_companies"]))
    ri = [r for r in read("rounds_investor") if r["tier"] == "first"]
    p("investor-round rows / distinct investors", "%d / %d" % (len(ri), len(set(r["investor"] for r in ri))))
    oil = OILGAS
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
        p("  %s given: all companies / the full cards" % c, "%d / %d" % (len([r for r in cards if r[c] != "not given on the pages read"]),
                                                               len([r for r in cards if r[c] != "not given on the pages read" and r["company"] in full])))
    fc = read("firstcheck_table")
    p("first-check table: rows / on the page / in the file only", "%d / %d / %d" % (len(fc), len([r for r in fc if r["shown_on"] == "page"]), len([r for r in fc if r["shown_on"] == "file"])))
    pg = [r for r in fc if r["shown_on"] == "page"]
    p("  on the page: private money, awards, rows with private money", "%.1f, %.1f, %d" % (sum(float(r["private_money_usd_million"]) for r in pg), sum(fnum(r["public_awards_usd_million"]) for r in pg), len([r for r in pg if float(r["private_money_usd_million"]) > 0])))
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
    p("under contract to named buyers (1,054) with the 100 MW that Amazon says it is working with NV Energy to add, MW", out["mw_niche"], "396 + 658 + 100")
    p("  Fervo's MW and share; without Zanskar's hydrothermal 100 MW", "%d, %.1f%%; %d" % (fervo_mw, 100.0 * fervo_mw / out["mw_niche"], out["mw_niche"] - 100))
    p("  the sum against 2001 to 2025 additions", "%.1f%%" % (100.0 * out["mw_niche"] / out["added_total"]))
    p("  the 1,054 MW under contract against 2001 to 2025 additions", "%.1f%%" % (100.0 * fervo_mw / out["added_total"]))
    p("  Forms 144: two notices of 27,767 shares each, shares in all", 27767 * 2)
    p("  396 MW against the largest year", "%.2f times" % (396 / float(top["added_nameplate_mw"])))
    p("  Google's MW in the sum, without its part of the 658", "%d, %.1f%%" % (396, 100.0 * 396 / out["mw_niche"]), "the new contract alone")
    p("  Google: contracted, with the 604 MW offered", 396 + 604, "396 + 604: the filing's 'approximately 1,000 MW', subject to Google's acceptance and a definitive agreement")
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
    ev = sh * 17.64 / 1e6 - FERVO_CASH + FERVO_DEBT + FERVO_NCI   # on the unrounded value of the shares, as the later line: one value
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
    p("rows of the reported tier", len(read("rounds_reported")))
    out["lines"] = lines
    if not quiet:
        print("\n".join(lines))
    return out


# ---------------------------------------------------------------- VERSION 3
# What version 3 adds: the reported tier beside the first (marked, never in a first-tier sum), three companies,
# Quaise Energy's earlier Forms D, one rule for headlines and one for converted SAFEs, core and edge apart, a
# second box for a company, the seed table, tools against wells, Project Red's two accounts, the funding gap,
# sales of operating plant, Ormat beside Fervo, and a return in place of a yield.
TABLES["T6"] = "frb_treasury_yields"
TABLE_NOTES["T6"] = ("ERW table frb_treasury_yields", "US Treasury yields at 2, 10 and 30 years, constant maturity, daily from 2019, Board of Governors of the Federal Reserve System, H.15 Selected Interest Rates", "https://www.federalreserve.gov/releases/h15/", "2026-12-23")
SRC.update({
    "S104": ("US Congress", "Public Law 119-21, sections 70512 and 70513", "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm", "2025-07-04", "law"),
    "S342": ("US Securities and Exchange Commission", "Form D of Quaise, Inc., notice signed 8 June 2020", "https://www.sec.gov/Archives/edgar/data/1813993/000181399320000001/xslFormDX01/primary_doc.xml", "2020-06-08", "SEC filing"),
    "S343": ("US Securities and Exchange Commission", "Form D of Quaise, Inc., notice signed 16 August 2021", "https://www.sec.gov/Archives/edgar/data/1813993/000181399321000001/xslFormDX01/primary_doc.xml", "2021-08-16", "SEC filing"),
    "S344": ("US Securities and Exchange Commission", "Form D of Quaise Energy, Inc., amendment signed 8 June 2022", "https://www.sec.gov/Archives/edgar/data/1813993/000181399322000006/xslFormDX01/primary_doc.xml", "2022-06-08", "SEC filing"),
    "S345": ("US Securities and Exchange Commission", "Form D of Quaise Energy, Inc., notice signed 11 December 2023", "https://www.sec.gov/Archives/edgar/data/1813993/000181399323000001/xslFormDX01/primary_doc.xml", "2023-12-11", "SEC filing"),
    "S346": ("Munich Re Ventures", "News list of Munich Re Ventures, an investor in Zanskar", "https://www.munichre.com/mrv/en/news.html", "", "investor"),
    "S347": ("Colorado School of Mines", "GTO Technologies receives final $2.7 million of $5 million seed funding round", "https://www.mines.edu/news/all-news/2026/gto-technologies-receives-final-27-million-of-5-million-seed-funding-round.html", "2026-01-14", "university"),
    "S348": ("Colorado School of Mines", "Mines-affiliated startup GTO Technologies closes initial seed funding round", "https://www.minesnewsroom.com/news/co-school-mines-affiliated-startup-gto-technologies-closes-initial-seed-funding-round", "2024-10-17", "university"),
    "S349": ("Birch Geothermal", "Birch Geothermal, its own site", "https://www.birchgeothermal.com/", "2026", "company"),
    "S350": ("Montauk Capital", "Montauk Capital, its own site: the portfolio", "https://www.montaukcap.com/", "", "investor"),
    "S351": ("Atlantica Sustainable Infrastructure", "Annual report (Form 20-F) for 2023", "https://www.sec.gov/Archives/edgar/data/1601072/000114036124010660/ef20015285_20f.htm", "2024", "SEC filing"),
    "S352": ("Ormat Technologies", "Annual report (Form 10-K) for 2024", "https://www.sec.gov/Archives/edgar/data/1296445/000162828025008531/ora-20241231.htm", "2025", "SEC filing"),
    "S353": ("Ormat Technologies", "Annual report (Form 10-K) for 2025", "https://www.sec.gov/Archives/edgar/data/1296445/000129644526000006/ora-20251231.htm", "2026", "SEC filing"),
    "S355": ("Nevada Division of Minerals", "Geothermal programme page, with its link to the Division's open data site", "https://minerals.nv.gov/Programs/Geo/Geo", "", "agency"),
    # version 4: the pages of the L and N rows (store/facts_checked_p4.md)
    "S356": ("Goodwin, a law firm", "Goodwin advises Dandelion Energy's USD 40 million Series C funding (the firm's own announcement)", "https://goodwinlaw.com/en/news-and-events/news/2024/10/announcements-technology-goodwin-advises-dandelion-energys-40m-series-c-funding", "2024-10-18", "law firm"),
    "S357": ("Avila VC", "Avila VC, its index of news and insights", "https://www.avila.vc/news-insights", "2025-09-09", "investor"),
    "S358": ("Federal Reserve Board", "H.10 foreign exchange rates, history: Canadian dollars per US dollar", "https://www.federalreserve.gov/releases/h10/hist/dat00_ca.htm", "2026-12-21", "central bank"),
    "S359": ("Federal Reserve Board", "G.5A foreign exchange rates, annual, release of 9 January 2023", "https://www.federalreserve.gov/releases/g5a/20230109/", "2023-01-09", "central bank"),
    "S360": ("Federal Reserve Board", "G.5A foreign exchange rates, annual, release of 4 January 2017", "https://www.federalreserve.gov/releases/g5a/20170104/", "2017-01-04", "central bank"),
    "S361": ("Sandia National Laboratories", "Report of September 2017 on geothermal drilling costs and technologies, with its well cost model", "https://www.osti.gov/servlets/purl/1394062", "2017-09", "national laboratory"),
    "S362": ("Oak Ridge National Laboratory", "Road map of September 2023 for geothermal well construction", "https://info.ornl.gov/sites/publications/Files/Pub196313.pdf", "2023-09", "national laboratory"),
    "S363": ("US Department of Energy", "Subsurface accessibility", "https://www.energy.gov/hgeo/geothermal/subsurface-accessibility", "", "agency"),
    "S364": ("Stanford Geothermal Workshop", "Paper on the drilling of Fervo Energy's wells (El-Sadi, Gierke, Howard and Gradl, 2024)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2024/Elsadi.pdf", "2024-02", "conference paper by the company's staff"),
    "S365": ("Stanford Geothermal Workshop", "2025 Geothermal Drilling Cost Curves Update (Akindipe and Witter, National Renewable Energy Laboratory)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2025/Akindipe.pdf", "2025", "conference paper by a national laboratory"),
    "S366": ("National Renewable Energy Laboratory", "Paper of December 2022 on the costs of three Utah FORGE wells against the baseline cost curves", "https://docs.nlr.gov/docs/fy23osti/82771.pdf", "2022-12", "national laboratory"),
    "S367": ("US Department of Energy, OSTI", "2025 U.S. Geothermal Market Report", "https://www.osti.gov/servlets/purl/3014949", "2025", "agency"),
    "S368": ("US Department of Energy", "Wellbore construction and evaluation", "https://www.energy.gov/hgeo/geothermal/wellbore-construction-and-evaluation", "2026-10-05", "agency"),
    "S369": ("US Department of Energy", "FORGE research and development: the projects of its two solicitations", "https://www.energy.gov/hgeo/geothermal/forge-rd", "", "agency"),
    "S370": ("US Department of Energy", "Utah FORGE Pioneers Advanced Drilling Methods, Sets New Standard for Geothermal", "https://www.energy.gov/hgeo/geothermal/articles/utah-forge-pioneers-advanced-drilling-methods-sets-new-standard-geothermal", "2021-02-24", "agency"),
    "S371": ("GA Drilling", "GA Drilling, its home page", "https://www.gadrilling.com/", "", "company"),
    "S372": ("GA Drilling", "Partnering with Petrobras to transform offshore drilling (a case study)", "https://www.gadrilling.com/case-studies/partnering-with-petrobras-to-transform-offshore-drilling", "", "company"),
    "S373": ("Ozark Integrated Circuits", "Ozark Integrated Circuits, its home page", "https://www.ozarkic.com/", "", "company"),
    "S374": ("ARPA-E", "SUPERHOT program, project descriptions", "https://arpa-e.energy.gov/sites/default/files/2026-11/SUPERHOT_Project_Descriptions_v2.pdf", "", "agency"),
    "S375": ("US Department of Energy", "DOE Announces Geothermal Manufacturing Prize Winners", "https://www.energy.gov/hgeo/geothermal/articles/doe-announces-geothermal-manufacturing-prize-winners", "2022-08-29", "agency"),
    "S376": ("Helmerich & Payne", "Annual report (Form 10-K) for the year to 30 September 2017", "https://www.sec.gov/Archives/edgar/data/46765/000155837017009052/hp-20170930x10k.htm", "2017-11", "SEC filing"),
    "S377": ("Helmerich & Payne", "Annual report (Form 10-K) for the year to 30 September 2019", "https://www.sec.gov/Archives/edgar/data/46765/000004676519000019/hp-20190930x10k.htm", "2019-11", "SEC filing"),
    "S378": ("Nabors Industries", "Annual report (Form 10-K) for 2018", "https://www.sec.gov/Archives/edgar/data/1163739/000155837019001349/nbr-20181231x10k.htm", "2019-02", "SEC filing"),
    "S379": ("US Securities and Exchange Commission", "List of the filings of Fervo Energy Company", "https://data.sec.gov/submissions/CIK0001853868.json", "2026-12-24", "SEC filing list"),
    "S380": ("Stanford Geothermal Workshop", "Paper on the drilling of the Fallon FORGE well 21-31 (staff of GeothermEx and Sandia National Laboratories, 2020)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2020/Hackett.pdf", "2020", "conference paper"),
})
CAPITAL.insert(10, ("private rounds and offerings", "GTO Technologies, final close of its seed round", 2.7, "2026-01-14", "closed; the last part of a seed round of USD 5 million", "S347", "yes"))
LEFT_OUT[:] = [x for x in LEFT_OUT if x[0] != "Endurance Energy"]
OPEN_DATES[0] = ("2027-01-01", "Do GeoBlocks 2 and 3 of Cape Station reach commercial operation by the date in their contract? The EIA's list of November 2026 has two Cape Station units as construction complete, not yet in commercial operation, planned for January 2027", "S14, S201, T5")
OPEN_DATES[2] = ("2027-03-31", "Does Rodatherm's pilot near Milford make power in the first quarter of 2027, as its release says? The EIA's list of planned units carries Rodatherm Milford 1 for January 2028", "S230, T5")
OPEN_DATES.insert(1, ("2027-01-07", "Does Ormat's purchase of the rest of the Puna plant close by the date set?", "S51"))

# The papers of the reported tier: id, paper, day, address, rows of the checked press file
RSRC = collections.OrderedDict([
    ("R1", ("Canary Media", "2026-07-07", "https://www.canarymedia.com/articles/geothermal/quaise-energy-raises-134m", "P2, P3")),
    ("R2", ("Geothermal Transition", "2026-08-28", "https://geothermaltransition.com/news/north-america/quaise-energy-raises-us-180mn-as-nabors-backs-superhot-geothermal", "P6")),
    ("R3", ("Inspenet", "2026-03-07", "https://inspenet.com/en/news/ga-drilling-secures-44-1-million-to-commercialize-nextitan/", "P7")),
    ("R4", ("ESG Today", "2026-07-13", "https://www.esgtoday.com/hephae-raises-17-8-million-for-technology-enabling-access-to-deeper-hotter-geothermal-energy/", "P8, Q11")),
    ("R5", ("ESG Today", "2026-01-22", "https://www.esgtoday.com/geothermal-startup-zanskar-raises-115-million-to-find-and-develop-carbon-free-energy-using-ai/", "P9")),
    ("R6", ("Canary Media", "2026-01-22", "https://www.canarymedia.com/articles/geothermal/startup-fervo-energy-may-go-public", "P10, P11")),
    ("R7", ("ESG Today", "2024-05-22", "https://www.esgtoday.com/geothermal-tech-company-xgs-energy-raises-20-million/", "P12")),
    ("R8", ("ESG Today", "2025-04-01", "https://www.esgtoday.com/xgs-energy-raises-13-million-to-deploy-geothermal-energy-projects/", "P13")),
    ("R9", ("ESG Today", "2023-10-26", "https://www.esgtoday.com/geothermal-energy-tech-startup-eavor-raises-182-million/", "P14")),
    ("R10", ("Canary Media", "2022-11-21", "https://www.canarymedia.com/articles/geothermal/dandelion-energy-raises-70m-to-take-geothermal-heat-pumps-mainstream", "P15")),
    ("R11", ("Canary Media", "2022-08-22", "https://www.canarymedia.com/articles/geothermal/advanced-geothermal-heats-up-with-138m-round-for-startup-fervo-energy", "P16")),
    ("R12", ("ESG Today", "2024-03-05", "https://www.esgtoday.com/geothermal-startup-fervo-energy-raises-244-million-for-24-7-carbon-free-energy-solution/", "P17")),
    ("R13", ("ESG Today", "2024-12-23", "https://www.esgtoday.com/fervo-energy-raises-255-million-to-deploy-geothermal-power-projects/", "P18")),
    ("R14", ("ESG Today", "2025-12-10", "https://www.esgtoday.com/google-bill-gates-breakthrough-energy-back-462-million-fundraise-for-geothermal-developer-fervo-energy/", "P19")),
    ("R15", ("Canary Media", "2026-09-17", "https://www.canarymedia.com/articles/geothermal/mazama-energy-raises-135m-oregon-geothermal", "P23")),
    ("R16", ("Calgary.Tech", "2026-12-17", "https://calgary.tech/2026/12/17/terraferno-to-get-more-energy-from-geothermal-wells/", "P25")),
    ("R17", ("Isra-Tech", "2026-12-06", "https://www.isra-tech.net/terrawave-raises-22-million-to-drill-for-deep-geothermal-energy-with-lasers/", "P26")),
    ("R18", ("Canary Media", "2024-02-15", "https://www.canarymedia.com/articles/geothermal/sage-geosystems-raises-17m-for-geothermal-energy-storage", "Q1")),
    ("R19", ("ESG Today", "2024-02-19", "https://www.esgtoday.com/geothermal-tech-startup-sage-geosystems-raises-17-million-for-energy-storage-solution/", "Q2")),
    ("R20", ("Canary Media", "2022-02-08", "https://www.canarymedia.com/articles/geothermal/geothermal-startup-quaise-raises-40m-for-ultra-deep-drilling", "Q3, Q5")),
    ("R21", ("Mintz, a law firm's client feature", "2022-09-06", "https://www.mintz.com/insights-center/viewpoints/2151/2022-09-02-energy-sustainability-client-feature-quaise-energy-inc", "Q4")),
    ("R22", ("Geothermal Transition", "2026-06-17", "https://geothermaltransition.com/news/north-america/endurance-energy-raises-funds-for-subsea-geothermal-ambition", "Q6, Q9")),
    ("R23", ("Canary Media", "2026-10-19", "https://www.canarymedia.com/articles/geothermal/geothermal-startup-power-seafloor-drilling", "Q7, Q8")),
    ("R24", ("Canary Media, daily newsletter, citing TechCrunch", "2026-06-18", "https://www.canarymedia.com/newsletters/todays-headlines-strait-of-hormuz-to-reopen-a-modular-geothermal-fundraise-and-more", "Q10")),
    ("R25", ("Journal of Petroleum Technology", "2026-05-14", "https://jpt.spe.org/geothermal-firm-fervo-energy-debuts-on-us-stock-market", "P21")),
    ("R26", ("POWER magazine", "2026-12-01", "https://www.powermag.com/fervos-cape-station-starts-commercial-operations-marking-major-enhanced-geothermal-milestone/", "P30")),
    ("R27", ("Canary Media", "2025-12-10", "https://www.canarymedia.com/articles/geothermal/fervo-investment-capital-b-cape-station", "P20")),
    ("R28", ("Dallas Innovates", "2026-06-24", "https://dallasinnovates.com/hunt-energys-dallas-based-subsidiary-mantle-energy-raises-5m-seed-funding/", "W1")),
])
# the round, first tier USD million, first-tier lead, first-tier source, reported USD million, reported lead,
# reported investors and notes, paper, day, checked row, R id, address, year, effect if the reported sum is taken
def _r(rid, rnd, t1, t1lead, t1src, rep, replead, notes, year, eff):
    pa = RSRC[rid]
    return (rnd, t1, t1lead, t1src, rep, replead, notes, pa[0], pa[1], pa[3], rid, pa[2], year, eff)


REPORTED[:] = [
    _r("R20", "Quaise Energy, Series A of 2022", 52.0, "not named on the filing", "S344", 40.0, "Safar Partners", "Prelude Ventures, The Engine; total raised USD 63 million with a grant of USD 5 million; Nabors Industries invested USD 12 million 'last year'", "2022", "differs by 12.0: the paper gives the first close, and the first tier holds the offering whole"),
    _r("R21", "Quaise Energy, Series A, as expanded", 52.0, "not named on the filing", "S344", 52.0, "TechEnergy Ventures (the added USD 12 million)", "HostPlus, Prelude Ventures, Safar Partners, Xplorer Capital; USD 75 million raised to date", "2022", "same"),
    _r("R1", "Quaise Energy, Series B, first close", None, "", "S336, S337", 134.0, "Prelude Ventures", "strategic investments from JERA and Idemitsu Kosan; total funding USD 230 million", "2026", "inside the final close"),
    _r("R2", "Quaise Energy, Series B, final close", 179.3, "not named on the filing", "S336, S337", 180.0, "Prelude Ventures (first close)", "Nabors Industries, USD 35 million of it; total funding USD 280 million", "2026", "replace"),
    _r("R3", "GA Drilling, round of USD 44.1 million", 24.7, "not named on its page", "S338", 44.1, "TomEnterprise", "Underground Ventures; Nabors Industries as investor and strategic partner; USD 24.7 million new and USD 19.4 million of converted SAFEs", "2026", "date"),
    _r("R4", "Hephae Energy Technology, Series A", 11.5, "not named on the filing", "S263", 17.8, "Susquehanna Sustainable Investments and Underground Ventures", "new: alfa8, Baruch Future Ventures, Centaurus Capital, Elemental Impact, Exa Ventures, Future Ventures, the Grantham Foundation, New System Ventures, True North Institute; existing: Nabors Industries; total capital raised USD 24.7 million", "2026", "differs by 6.3: the paper gives the offering whole, and the first tier counts it less its converted SAFEs"),
    _r("R5", "Zanskar, Series C", 115.0, "Spring Lane Capital", "S237, S239", 115.0, "Spring Lane Capital", "Obvious Ventures, Union Square Ventures, Lowercarbon Capital", "2026", "same"),
    _r("R6", "Sage Geosystems, Series B", 97.0, "Ormat Technologies and Carbon Direct Capital", "S210", 97.0, "Ormat Technologies and Carbon Direct Capital", "", "2026", "same"),
    _r("R18", "Sage Geosystems, Series A", None, "", "", 17.0, "Chesapeake Energy", "by a second paper (R19): Arch Meredith, Helium-3 Ventures, and the existing investors Virya, Nabors Industries and Ignis Energy", "2024", "add"),
    _r("R7", "XGS Energy, Series A of 2024", 20.0, "not named on the page", "S214", 20.0, "Valo Ventures and VoLo Earth Ventures", "on top of USD 9.7 million earlier that year and USD 14 million the year before", "2024", "add the two earlier sums"),
    _r("R8", "XGS Energy, round of 2025", 13.0, "not named on the page", "S214", 13.0, "not named", "Aligned Climate Capital, ClearSky, ClimateIC, WovenEarth Ventures", "2025", "same"),
    _r("R9", "Eavor Technologies, equity round of 2023", None, "OMV AG", "S227", None, "OMV AG", "Canada Growth Fund, Japan Energy Fund, Monaco Asset Management, Microsoft's Climate Innovation Fund; the paper writes $182 million and names no currency", "2023", "none: a sum with no currency named enters no total"),
    _r("R10", "Dandelion Energy, round of 2022", 69.7, "not named on the filing", "S269", 70.0, "the venture arm of Lennar and the energy transition division of NGP", "Breakthrough Energy Ventures; an extension of a Series B of USD 30 million the year before", "2022", "replace"),
    _r("R11", "Fervo Energy, round of 2022", 140.8, "not named in the prospectus", "S201", 138.0, "DCVC", "total investment USD 177 million since its launch", "2022", "replace"),
    _r("R12", "Fervo Energy, round of early 2024 (the first tier holds the Series D of 2024 whole, at gross proceeds)", 368.3, "not named in the prospectus", "S201", 244.0, "Devon Energy", "Galvanize Climate Solutions, John Arnold, Liberty Mutual Investments, Marunouchi Innovation Partners, Mercuria, Mitsubishi Heavy Industries", "2024", "replace, with the next row"),
    _r("R13", "Fervo Energy, funding of December 2024", None, "not named in the prospectus", "S201", 135.0, "Capricorn's Technology Impact Fund II", "equity of USD 135 million, with USD 120 million of debt from Mercuria beside it", "2024", "with the row above"),
    _r("R14", "Fervo Energy, Series E", 462.0, "B Capital", "S201, S205", 462.0, "B Capital", "Google as a new investor, Breakthrough Energy Ventures returning", "2025", "same"),
    _r("R15", "Mazama Energy, new capital with a Series B", 135.0, "Centaurus Capital and Doerr Capital", "S216", 135.0, "Centaurus Capital and Doerr Capital", "ConocoPhillips, Shell Ventures, Khosla Ventures, Gates Frontier", "2026", "same"),
    _r("R16", "TerraFerno, seed", None, "", "", None, "Underground Ventures and alfa8", "the Grantham Foundation, Susquehanna Sustainable Investments, Sunna Ventures, Nomadic Venture Partners; the paper writes $15.5 million and names no currency", "2026", "none: a sum with no currency named enters no total"),
    _r("R17", "TerraWave Energy, seed", 22.0, "not named on its page", "S339", 22.0, "Square One Labs", "Ormat New Ventures, Doral Energy-Tech Ventures, Trust Ventures", "2026", "same"),
    _r("R24", "Critical Energy, a raise of June 2026", None, "", "", 22.0, "not on a paper open to us", "one line of a roundup, citing TechCrunch: USD 22 million to build its first project of 2.5 MW; the lead and investors are on papers not open to us", "2026", "add"),
    _r("R22", "Endurance Energy, Series A", None, "", "", 54.0, "Founders Fund", "new: Felicis, Voyager Ventures, Riot Ventures, Construct Capital; continuing: Point72 Ventures, First Round Capital, Ascend; a second paper (R23) gives USD 63 million raised in all since January 2025", "2026", "add, with USD 9 million more undated"),
]
# what taking the reported sums would do to the first tier: company, year, USD million added, why
REP_EFFECT = [
    ("Quaise Energy", "2026", 180.0 - 179.265022, "R2 in place of the Form D's sum"),
    ("Dandelion Energy", "2022", 70.0 - 69.70381, "R10 in place of the Form D's sum"),
    ("Fervo Energy", "2022", 138.0 - 138.220593, "R11 in place of the Series C: the part placed in 2022"),
    ("Fervo Energy", "undated", -(140.786 - 138.220593), "R11 in place of the Series C: the part left undated"),
    ("Fervo Energy", "2024", 244.0 + 135.0 - 368.3, "R12 and R13 in place of the Series D's gross proceeds"),
    ("XGS Energy", "2024", 9.7, "R7: a round earlier in 2024"),
    ("XGS Energy", "2023", 14.0, "R7: a Series A investment the year before"),
    ("Sage Geosystems", "2024", 17.0, "R18: the Series A"),
    ("Critical Energy", "2026", 22.0, "R24"),
    ("Endurance Energy", "2026", 54.0, "R22: the Series A"),
    ("Endurance Energy", "undated", 9.0, "R23: USD 63 million in all, less the Series A"),
    ("GA Drilling", "2026", 24.7, "R3 dates the round March 2026"),
    ("GA Drilling", "undated", -24.7, "R3 dates the round March 2026"),
]
# investor, company, date, what, lead, R id: what the papers reported, for the investors' counts with the reported tier
REPORTED_LINKS = []
def _links(rid, co, date, what, leads, others):
    for x in leads:
        REPORTED_LINKS.append((x, co, date, what, "yes", rid))
    for x in others:
        REPORTED_LINKS.append((x, co, date, what, "no", rid))


_links("R20", "Quaise Energy", "2022-02-08", "Series A", ["Safar Partners"], ["Prelude Ventures", "The Engine"])
_links("R20", "Quaise Energy", "2021", "an investment of USD 12 million", [], ["Nabors Industries"])
_links("R21", "Quaise Energy", "2022-06-08", "Series A, the added USD 12 million", ["TechEnergy Ventures"], ["HostPlus", "Prelude Ventures", "Safar Partners", "Xplorer Capital"])
_links("R1", "Quaise Energy", "2026-07-07", "Series B", ["Prelude Ventures"], ["JERA", "Idemitsu Kosan"])
_links("R2", "Quaise Energy", "2026-08-28", "Series B", [], ["Nabors Industries"])
_links("R3", "GA Drilling", "2026-03-07", "round of USD 44.1 million", ["TomEnterprise"], ["Underground Ventures", "Nabors Industries"])
_links("R4", "Hephae Energy Technology", "2026-07-13", "Series A", ["Susquehanna Sustainable Investments", "Underground Ventures"], ["alfa8", "Baruch Future Ventures", "Centaurus Capital", "Elemental Impact", "Exa Ventures", "Future Ventures", "Grantham Foundation", "New System Ventures", "True North Institute", "Nabors Industries"])
_links("R5", "Zanskar", "2026-01-22", "Series C", ["Spring Lane Capital"], ["Obvious Ventures", "Union Square Ventures", "Lowercarbon Capital"])
_links("R6", "Sage Geosystems", "2026-01-22", "Series B", ["Ormat Technologies", "Carbon Direct Capital"], [])
_links("R18", "Sage Geosystems", "2024-02-15", "Series A", ["Chesapeake Energy"], [])
_links("R19", "Sage Geosystems", "2024-02-19", "Series A", [], ["Arch Meredith", "Helium-3 Ventures", "Virya", "Nabors Industries", "Ignis Energy"])
_links("R7", "XGS Energy", "2024-05-22", "Series A", ["Valo Ventures", "VoLo Earth Ventures"], ["B Current Impact Investment", "MIH Capital", "Thin Line Capital"])
_links("R8", "XGS Energy", "2025-04-01", "round of 2025", [], ["Aligned Climate Capital", "ClearSky", "ClimateIC", "WovenEarth Ventures", "Constellation Technology Ventures"])
_links("R9", "Eavor Technologies", "2023-10-26", "equity round", ["OMV AG"], ["Canada Growth Fund", "Japan Energy Fund", "Monaco Asset Management", "Microsoft's Climate Innovation Fund"])
_links("R10", "Dandelion Energy", "2022-11-21", "round of 2022", ["Lennar's venture arm", "NGP"], ["Breakthrough Energy Ventures"])
_links("R11", "Fervo Energy", "2022-08-22", "round of 2022", ["DCVC"], [])
_links("R12", "Fervo Energy", "2024-03-05", "round of early 2024", ["Devon Energy"], ["Galvanize Climate Solutions", "John Arnold", "Liberty Mutual Investments", "Marunouchi Innovation Partners", "Mercuria", "Mitsubishi Heavy Industries"])
_links("R13", "Fervo Energy", "2024-12-23", "equity round of December 2024", ["Capricorn Investment Group"], [])
_links("R14", "Fervo Energy", "2025-12-10", "Series E", ["B Capital"], ["Google", "Breakthrough Energy Ventures"])
_links("R15", "Mazama Energy", "2026-09-17", "Series B", ["Centaurus Capital", "Doerr Capital"], ["ConocoPhillips", "Shell Ventures", "Khosla Ventures", "Gates Frontier"])
_links("R16", "TerraFerno", "2026-12-17", "seed", ["Underground Ventures", "alfa8"], ["Grantham Foundation", "Susquehanna Sustainable Investments", "Sunna Ventures", "Nomadic Venture Partners"])
_links("R17", "TerraWave Energy", "2026-12-06", "seed", ["Square One Labs"], ["Ormat Technologies", "Doral Energy-Tech Ventures", "Trust Ventures"])
_links("R22", "Endurance Energy", "2026-06-17", "Series A", ["Founders Fund"], ["Felicis", "Voyager Ventures", "Riot Ventures", "Construct Capital", "Point72 Ventures", "First Round Capital", "Ascend"])

# a second box for the companies that sit in two places of the chain
SECONDARY = {
    "Zanskar": "Build and run the wells", "Sage Geosystems": "Build and run the wells", "Quaise Energy": TOOL,
    "400C Energy": TOOL, "GreenFire Energy": REUSE, "Teverra": FIND, "Dig Energy": TOOL, "Bedrock Energy": TOOL,
    "Controlled Thermal Resources": "Build and run the wells",
}
# incumbents and oilfield majors that compete or supply in a box, each named on a cited page
EDGE_OF_MAP = collections.OrderedDict([
    (FIND, ("Ormat Technologies, which explores for its own plants", "S353")),
    (TOOL, ("Helmerich & Payne and Nabors Industries (rigs); Liberty Energy (fracturing); Vallourec (pipe); Baker Hughes (drilling services)", "S201, S212, S332")),
    ("Build and run the wells", ("Ormat Technologies, with an agreement for up to 1 GW of next-generation power with Oriah Geothermal", "S4")),
    (CONV, ("Turboden and Baker Hughes (turbines); Ormat Technologies (power units and storage)", "S201, S21")),
    (REUSE, ("the oil and gas operators that own the wells: Chord Energy, CNX Resources", "S280, S289")),
    (MIN, ("the plant operators at the Salton Sea, among them CalEnergy Operating", "T4")),
    (HEAT, ("none named on the pages read", "")),
])
# a company's own stated total, or a paper's: text, USD million, as of, the first tier to that date, source, tier
STATED = collections.OrderedDict([
    ("Fervo Energy", ("about USD 1.2 billion of corporate-level capital at 31 December 2025", 1200.0, "2025-12-31", None, "S201", "first")),
    ("Quaise Energy", ("over USD 95 million by 12 March 2024", 95.0, "2024-03-12", 6.03189 + 12.0 + 51.990988 + 21.0, "S218", "first")),
    ("Eden GeoPower", ("USD 21.3 million by October 2023, USD 9.2 million of it grants", 21.3 - 9.2, "2023-10", None, "S247", "first")),
    ("Controlled Thermal Resources", ("more than USD 285 million of private capital, as of March 2026", 285.0, "2026-03", None, "S283", "first")),
    ("GTO Technologies", ("USD 5 million of seed funding by 14 January 2026", 5.0, "2026-01-14", None, "S347", "first")),
])
STATED_REPORTED = collections.OrderedDict([
    ("Fervo Energy", ("about USD 1.5 billion overall since 2017, by a paper of 10 December 2025", 1500.0, "R27")),
    ("Quaise Energy", ("USD 280 million in all at the final close of its Series B", 280.0, "R2")),
    ("Hephae Energy Technology", ("USD 24.7 million of total capital raised", 24.7, "R4")),
    ("Endurance Energy", ("USD 63 million from venture capital firms since January 2025", 63.0, "R23")),
])
# the seed table: what each sells, to whom; the last round as a paper reported it
FIRST3 = collections.OrderedDict([
    ("TLS Geothermics", ("exploration projects placed by three in-house tools", "none named")),
    ("Ozark Integrated Circuits", ("electronics that work from -180 to 800 C", "makers of downhole instruments; none named")),
    ("Teverra", ("subsurface software, downhole tools and consulting", "the Department of Defense, among others")),
    ("400C Energy", ("a fracturing system rated to 600 C, flow control tools, a proppant; also its own projects", "other power providers, by its own account")),
    ("GreenFire Energy", ("closed-loop retrofits of wells that do not produce", "owners of geothermal and oil and gas wells")),
    ("AlterG Resources", ("utility-scale enhanced geothermal projects", "none named")),
    ("Birch Geothermal", ("enhanced geothermal projects built around flow control and intelligent wells", "none named")),
    ("TerraFerno", ("completion tools for 300 C and 500 C wells: flow control, well integrity, monitoring", "well owners; none named")),
    ("GTO Technologies", ("cemented frac sleeves and a wellbore tractor for engineered reservoirs", "developers of engineered reservoirs; none named")),
    ("Eden GeoPower", ("electrical stimulation of a reservoir, in place of hydraulic fracturing", "operators of reservoirs; a pilot in Oman")),
    ("Ignis Energy", ("proven geothermal sites, picked by its prospecting software", "developers and power buyers; none named")),
    ("Hephae Energy Technology", ("measurement-while-drilling tools for hot wells", "not on a page open to us")),
    ("TerraWave Energy", ("a laser drilling system with no mechanical bit", "none named")),
    ("Critical Energy", ("factory-built power units of 2.5 MW and 5 MW in shipping containers", "geothermal and waste-heat projects; none named")),
    ("Rodatherm Energy", ("power from a closed loop that circulates a refrigerant", "Fulcrum Point Holdings, by a memorandum")),
    # version 4: one rule (in scope; no Series B or later; no single round above USD 50 million on any page of either tier)
    # takes GA Drilling and Criterion Energy Partners and leaves Endurance Energy (a Series A of USD 54 million, reported)
    ("GA Drilling", ("NexTitan, a downhole drive tool for hard rock", "drillers of hard, hot rock; partner of 400C Energy at Salt Cove, Utah")),
    ("Criterion Energy Partners", ("direct heat and power for industry", "industrial customers on the Texas Gulf Coast, as of 2022")),
])
FIRST3_LEFT = collections.OrderedDict([("Endurance Energy", ("reported: power from the heat of volcanic systems on the sea floor", "reported: the Kingdom of Tonga, for a plan of 2 MW [R23]"))])
REP_LAST = {   # company: (sum and kind, day, lead, co-investors, R id, USD million reported for the company or None)
    "Hephae Energy Technology": ("USD 17.8 million, Series A", "2026-07-13", "Susquehanna Sustainable Investments and Underground Ventures", "alfa8, Centaurus Capital, the Grantham Foundation, Nabors Industries and six more", "R4", None),
    "TerraFerno": ("$15.5 million, seed (no currency named)", "2026-12-17", "Underground Ventures and alfa8", "the Grantham Foundation, Susquehanna Sustainable Investments, Sunna Ventures, Nomadic Venture Partners", "R16", None),
    "TerraWave Energy": ("USD 22 million, seed", "2026-12-06", "Square One Labs", "Ormat New Ventures, Doral Energy-Tech Ventures, Trust Ventures", "R17", None),
    "Critical Energy": ("USD 22 million, kind not given", "2026-06-18", "not on a page open to us", "not on a page open to us", "R24", 22.0),
    "Endurance Energy": ("USD 54 million, Series A", "2026-06-17", "Founders Fund", "Felicis, Voyager Ventures, Riot Ventures, Construct Capital, Point72 Ventures, First Round Capital, Ascend", "R22", 63.0),
    "GA Drilling": ("USD 44.1 million with its conversions, series not named", "2026-03-07", "TomEnterprise", "Underground Ventures; Nabors Industries as investor and strategic partner", "R3", None),
}
# tools against wells: kind, company, item, low C, high C, as the page gives it, depth ft, days, source
def f2c(f):
    return (f - 32.0) * 5.0 / 9.0


TOOLS_WELLS = [
    ("well", "Utah FORGE", "the federal test site's circulation test of 2024", round(f2c(385)), round(f2c(385)), "385 F (196 C)", 8559, "", "S316, S317"),
    ("well", "Fervo Energy", "Project Red, Nevada", round(f2c(350)), round(f2c(350)), "about 350 F", 7500, "71 and 58", "S201, S323"),
    ("well", "Fervo Energy", "Cape Station, Phase I", round(f2c(400)), round(f2c(400)), "about 400 F", 9000, "35, then under 20", "S201, S323"),
    ("well", "GreenFire Energy", "Sierra Army Depot, to be drilled", 204, 204, "target 204 C", "", "", "S217"),
    ("well", "Fervo Energy", "Sawtooth 7, its newest design", round(f2c(460)), round(f2c(460)), "460 F", 19500, "21", "S38"),
    ("well", "Quaise Energy", "Project Obsidian, Oregon, drilling", 265, 365, "265 to 365 C at the bottom of the hole", "", "", "S217, S220"),
    ("well", "Mazama Energy", "Newberry, Oregon", 331, 400, "629 F (331 C) reached; target 750 F (400 C)", 10350, "15", "S216"),
    ("tool", "Hephae Energy Technology", "measurement while drilling", 210, 300, "works above 210 C; roadmap toward 300 C", "", "", "S241"),
    ("tool", "TerraFerno", "completion and production tools", 300, 500, "designed for 300 C and 500 C", "", "", "S310"),
    ("tool", "400C Energy", "calidus, a fracturing system", 600, 600, "rated to 600 C", "", "", "S261"),
    ("tool", "Ozark Integrated Circuits", "XNode electronics", -180, 800, "from -180 to 800 C", "", "", "S256"),
]
NO_RATING = ["GA Drilling (NexTitan)", "GTO Technologies (frac sleeves)", "Eden GeoPower (electrical stimulation)", "TerraWave Energy (laser drilling)", "Teverra"]
DAYS_WELL = (20, 21, 35)     # under 20 (later Cape wells), 21 (Sawtooth 7), 35 (the first Cape well): S323, S38
SUPPLIER_KINDS = [  # kind, companies of the thesis, beliefs it rests on, what Fervo's filings say of that line, who a second customer would be
    ("measurement tools and downhole electronics", "Hephae Energy Technology, Ozark Integrated Circuits, Teverra", "V1, V2", "drilling services and rigs come mainly from established domestic oilfield services providers; Helmerich & Payne is named [S201]", "the developers in hotter rock: Mazama (331 C) and Quaise (265 to 365 C)"),
    ("completion hardware: sleeves, flow control, well integrity", "TerraFerno, GTO Technologies, 400C Energy", "V2, V5", "the well design is Fervo's own; Liberty Energy and Vallourec are named for services and pipe [S201]", "Birch Geothermal, whose stated design is flow control; Mazama"),
    ("stimulation", "Eden GeoPower, 400C Energy", "V2, V3", "multistage hydraulic fracturing, designed by Fervo and pumped by an oilfield services provider [S201]", "a developer whose rock is too hot or too dry to fracture with water: none has named one"),
    ("drilling with no bit, or a new drive", "TerraWave Energy, GA Drilling, Quaise Energy's own platform", "V1, V4", "rigs from Helmerich & Payne; drilling days cut from 71 to under 20 with the oilfield's own bits, by the company's paper [S323, S38]", "a drilling contractor: Nabors is an investor in GA Drilling and Quaise [S244, S220]"),
    ("surface power units", "Critical Energy", "V1, V3, V5", "binding contracts for 500 MW of turbines with Baker Hughes and Turboden, and a framework of 1.7 GW with Turboden [S201]", "developers below Fervo's scale; none named on its pages"),
    ("exploration software and sites", "Ignis Energy, Zanskar, TLS Geothermics, Teverra", "V3", "no page read says Fervo buys prospects from another company", "utilities and power buyers; Zanskar builds on its own finds"),
]
CLAIMS = [  # subject, what the short seller's report claims (S23), what the company's own pages say, sources
    ("temperature", "state data obtained by a public records request show thermal decline that 'has now accelerated to 24 F per year'; a fall of 12 F from November 2025 to May 2026, then a drop of 90 F in June 2026, which the report leaves out of its rate", "no thermal decline over the first 6,200 hours, to September 2024 (its founders' paper); by the report's own account the company conceded a 'slight temperature decrease' in the final months of testing; its quarterly report names premature thermal decline as a risk it may have to spend to offset", "S23, S323, S202"),
    ("water", "10 to 20% of injected water did not return in a 2023 test; the loss then doubled to about 30%, was 35% in June 2026 and came to about 193 million gallons by July; in March 2024, with 33% more injected, the loss was 57% and temperatures fell 90 F until injection was cut", "no page says", "S23"),
    ("output", "after two years of testing the pilot ran at about 41% of its forecast capacity", "3 MW of the 36 MW online; 'a limited-scope, proof-of-concept initiative designed to demonstrate certain technical capabilities rather than a commercial-scale development'; a peak of 3.5 MW in the test of 2023", "S23, S202, S320"),
    ("seismicity at Cape Station", "a magnitude 3.1 event 24 days before 6 October 2026, the largest in the company's history, and 39 events of magnitude 2 or more from 26 August to 25 September, by the US Geological Survey's tracker; the company's protocol should have meant a shutdown of at least 24 hours", "nothing on the pages read for this thesis", "S23"),
    ("cost a kilowatt", "the company's own stated cost rose from USD 5,000 (24 October 2024) to around USD 6,000 (12 February 2025) to USD 7,000 (the quarter to 30 June 2026); a former employee splits the USD 7,000 as about 2,000 for the plant, 2,000 for drilling and 3,000 for completions; an advisory firm's levelised cost at these inputs is USD 107 per MWh", "expected total cost of the first three blocks 'remains approximately' USD 7,000; USD 5,500 expected for the eight blocks for Google; about USD 514.3 million moved to plant in service for the first block, which the company says is not that block's standalone cost", "S23, S14"),
    ("wires", "in April 2026 the company told California's grid operator there was 'no viable pathway' for Utah geothermal to reach California before 2032 without new solutions; its prospectus claimed 290 MW of transmission; in August it said that pathway would be 'retired' in June 2027", "about 300 MW of interconnection and transmission rights for the next project; delivery of some earlier contracts being renegotiated toward the early 2030s", "S23, S202"),
]
PLANT_SALES = [  # sale, when, status, price USD million, MW, basis of the MW, EBITDA USD million or None, note, source
    ("Coso, California, to Ormat: on average net output", "agreed 2026-11-30", "not closed", 340.0, 105.0, "average net output of the four contracted plants", 14.0, "the base price also buys two battery projects and leases with potential for up to 470 MW of enhanced geothermal", "S7"),
    ("Coso, the same price on net capacity", "agreed 2026-11-30", "not closed", 340.0, 135.0, "total net capacity of its nine units, by the seller's annual report for 2023", 14.0, "the same price over the installed megawatts", "S7, S351"),
    ("Blue Mountain, Nevada, to Ormat", "closed 2025-06-18", "closed", 88.7, 20.0, "a 20 MW facility, by the buyer's quarterly report", None, "the buyer's table of February 2026 lists it at 22 MW", "S51, S353"),
    ("Puna, Hawaii: the 36.7% Ormat did not own", "agreed 2026-10-26", "not closed; due by 7 January 2027", 59.5, 38.0 * (1 - 0.633), "36.7% of 38 MW, from the buyer's 63.3% before the purchase", None, "USD 38.4 million at closing and USD 21.1 million deferred on a milestone", "S51, S353"),
    ("Enel's portfolio in Utah and Nevada, to Ormat", "closed 2024-01-04", "closed", 274.6, 100.0, "about 40 MW of geothermal, 20 MW and 40 MW of solar; two development assets beside them", None, "geothermal and solar together: not a price for geothermal alone", "S352"),
]
# Ormat Technologies, the listed comparable: figures of its filings (S21, S51, S3)
ORMAT = {"mw_generation": 1358.0, "mw_storage": 495.0, "rev_el_guid": (700.0, 710.0), "ebitda_guid": (640.0, 650.0),
         "rev_9m": 937.8, "ebitda_9m": 492.6, "margin_el_9m": 25.7, "cash": 347.968, "shares": 61502991, "new_shares": 7117438, "price": 84.30}
MW_BUILDING = 466.0           # megawatts under construction at Cape Station, 30 September 2026, S202
GUIDED_QUARTER = (450.0, 500.0)   # capital spending expected in the fourth quarter of 2026, USD million, S14
BLOCK1_PIS = 514.3            # USD million moved to plant in service for the first block; not its standalone cost, S14
LOAN = {"margin_bp": 52.5, "years": 15, "cover": 1.40, "p400_costs": 1750.0, "p400_idc": 158.0, "p600_costs": 2550.0, "p600_idc": 345.0}   # S148
COSO = {"revenue": 60.7, "ebitda": 14.0, "mw_out": 105.0, "mw_cap": 135.0, "batt_ebitda": 5.8}   # S7, S351
DECLINE = 0.02                # case 2: revenue falls 2% a year; an assumption of this thesis
REDRILL_SHARE, REDRILL_YEAR = 0.25, 10   # case 3: a quarter of the first cost spent again in year 10; an assumption


def irr(flows):
    """The rate at which the flows' present value is zero, by bisection; None when there is no sign change."""
    def npv(r):
        return sum(f / (1 + r) ** i for i, f in enumerate(flows))
    lo, hi = -0.95, 1.0
    if npv(lo) * npv(hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(lo) * npv(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 100 * (lo + hi) / 2


def treasury_10y():
    _, rows = table_rows(TABLES["T6"])
    ten = [r for r in rows if r["entity"] == "frb:tcm_10y" and r["value"]]
    last = max(ten, key=lambda r: r["ts_utc"])
    return float(last["value"]), last["ts_utc"][:10]


def months(a, b):
    def ym(d):
        p = d.split("-")
        return int(p[0]) * 12 + (int(p[1]) if len(p) > 1 else 1)
    return ym(b) - ym(a)


def stage_of(kind, cls):
    k = kind.lower()
    if cls == FD:
        return "not stated (Form D)"
    for word, st in (("series e", "Series D and later"), ("series d", "Series D and later"), ("series c", "Series C"),
                     ("series b", "Series B"), ("series a", "Series A"), ("seed", "seed")):
        if word in k:
            return st
    return "not stated"


def v3():
    """Every worked figure of version 3, from the data files that build() wrote and the entries above."""
    F = collections.OrderedDict()
    rc = read("rounds_class")
    seg = read("map_segments")
    tier = [r for r in rc if r["in_first_tier"] == "yes"]
    T = lambda rs: sum(float(r["first_tier_usd_million"]) for r in rs)
    names = [r["company"] for r in seg]
    scope = {r["company"]: r["scope"] for r in seg}
    box = {r["company"]: seg_short(r["segment"]) for r in seg}
    F["n"] = len(names)
    F["n_core"] = len([n for n in names if scope[n] == "core"])
    F["n_edge"] = F["n"] - F["n_core"]
    F["tier_rows"] = len(tier)
    F["tier_all"] = T(tier)
    F["tier_core"] = T([r for r in tier if r["scope"] == "core"])
    F["tier_edge"] = F["tier_all"] - F["tier_core"]
    F["fervo"] = T([r for r in tier if r["company"] == "Fervo Energy"])
    F["fervo_share_core"] = 100 * F["fervo"] / F["tier_core"]
    F["fervo_share_all"] = 100 * F["fervo"] / F["tier_all"]
    F["core_wo_fervo"] = F["tier_core"] - F["fervo"]
    by_co = collections.OrderedDict((n, T([r for r in tier if r["company"] == n])) for n in names)
    rep_co = collections.OrderedDict((n, by_co[n] + sum(e[2] for e in REP_EFFECT if e[0] == n)) for n in names)
    F["by_co"], F["rep_co"] = by_co, rep_co
    F["rep_delta"] = sum(e[2] for e in REP_EFFECT)
    F["rep_all"] = F["tier_all"] + F["rep_delta"]
    F["rep_core"] = sum(v for n, v in rep_co.items() if scope[n] == "core")
    F["rep_edge"] = F["rep_all"] - F["rep_core"]
    F["rep_fervo"] = rep_co["Fervo Energy"]
    F["rep_fervo_share_core"] = 100 * F["rep_fervo"] / F["rep_core"]
    F["rep_fervo_share_all"] = 100 * F["rep_fervo"] / F["rep_all"]
    F["n_tier_co"] = len([n for n in names if by_co[n] > 0])
    F["n_rep_co"] = len([n for n in names if rep_co[n] > 0])
    # years
    ry = read("rounds_year")
    F["years"] = collections.OrderedDict((r["year"], float(r["first_tier_usd_million"])) for r in ry)
    F["years_rep"] = collections.OrderedDict((y, v + sum(e[2] for e in REP_EFFECT if e[1] == y)) for y, v in F["years"].items())
    for e in REP_EFFECT:
        if e[1] not in F["years"]:
            F["years_rep"][e[1]] = F["years_rep"].get(e[1], 0.0) + e[2]
    F["undated"] = F["years"]["undated"]
    F["undated_fervo"] = 13.147 + (28.324 - 26.323996) + (140.786 - 138.220593)
    # segments and the second box
    sy = read("segments_year")
    F["seg"] = collections.OrderedDict((r["segment"], sum(by_co[n] for n in names if box[n] == r["segment"])) for r in sy)
    core_seg = collections.OrderedDict((s, sum(by_co[n] for n in names if box[n] == s and scope[n] == "core")) for s in F["seg"])
    F["seg_core"] = core_seg
    F["seg_rep"] = collections.OrderedDict((s, sum(rep_co[n] for n in names if box[n] == s)) for s in F["seg"])
    dev, tool = "Build and run the wells", TOOL

    def shares(moves):
        b = dict(box)
        b.update(moves)
        d = sum(by_co[n] for n in names if b[n] == dev)
        t_ = sum(by_co[n] for n in names if b[n] == tool)
        return 100 * d / F["tier_all"], 100 * t_ / F["tier_all"]
    F["share_as_boxed"] = shares({})
    F["share_sz"] = shares({"Sage Geosystems": dev, "Zanskar": dev})
    F["share_q"] = shares({"Quaise Energy": tool})
    F["share_all3"] = shares({"Sage Geosystems": dev, "Zanskar": dev, "Quaise Energy": tool})
    F["tool_share_wo_fervo"] = 100 * F["seg"][tool] / (F["tier_all"] - F["fervo"])
    # twelve months
    cap = [r for r in read("capital_category") if r["in_niche_total"] == "yes"]
    F["cap_total"] = sum(float(r["usd_million"]) for r in cap)
    F["cap_private"] = sum(float(r["usd_million"]) for r in cap if r["category"].startswith("private"))
    F["cap_debt"] = sum(float(r["usd_million"]) for r in cap if r["category"] == "project debt")
    F["cap_listed"] = sum(float(r["usd_million"]) for r in cap if r["category"] == "listed shares")
    F["cap_fervo"] = sum(float(r["usd_million"]) for r in cap if r["who"].startswith("Fervo"))
    F["cap_rep_private"] = F["cap_private"] + sum(e[2] for e in REP_EFFECT if e[1] == "2026")
    # investors, both tiers
    ri = read("rounds_investor")
    first, both = {}, {}
    for r in ri:
        both.setdefault(r["investor"], set()).add(r["company"])
        if r["tier"] == "first":
            first.setdefault(r["investor"], set()).add(r["company"])
    F["inv_first"], F["inv_both"] = first, both
    F["inv_names_first"] = len(first)
    F["inv_multi_first"] = len([i for i, c in first.items() if len(c) >= 2])
    F["inv_multi_both"] = len([i for i, c in both.items() if len(c) >= 2])
    F["oil_first"] = sorted(set(r["company"] for r in ri if r["oil_and_gas_name"] == "yes" and r["tier"] == "first"))
    F["oil_both"] = sorted(set(r["company"] for r in ri if r["oil_and_gas_name"] == "yes"))
    # the seed table
    aw = {r["company"]: float(r["public_awards_usd_million"]) for r in read("rounds_company")}
    fc = []
    for n in FIRST3:
        rep_money = REP_LAST.get(n, (None,) * 6)[5]
        with_rep = max(by_co[n], rep_money or 0.0) if rep_money else by_co[n]
        fc.append((n, by_co[n], with_rep, aw[n]))
    fc.sort(key=lambda x: (x[2], x[1], x[0]))
    F["fc"] = fc
    F["fc_n"] = len(fc)
    F["fc_private"] = sum(x[1] for x in fc)
    F["fc_with_rep"] = sum(x[2] for x in fc)
    F["fc_with_money"] = len([x for x in fc if x[1] > 0])
    F["fc_with_money_rep"] = len([x for x in fc if x[2] > 0])
    F["fc_under15"] = len([x for x in fc if x[2] < 15])
    F["fc_awards"] = sum(x[3] for x in fc)
    # who led: first tier from the rounds' own pages, reported from the papers
    led = {}
    for r in rc:
        if r["company"] in FIRST3 and r["lead"] and r["class"] in (VE, FD):
            for x in r["lead"].replace(" and ", "; ").split("; "):
                x = ALIAS.get(x.strip(), x.strip())
                if x:
                    led.setdefault(x, {"first": set(), "reported": set()})["first"].add(r["company"])
    for inv, co, date, what, lead, rid in REPORTED_LINKS:
        if co in FIRST3 and lead == "yes":
            led.setdefault(inv, {"first": set(), "reported": set()})["reported"].add(co)
    F["led"] = led
    # raised again
    ra = []
    for n in names:
        ds = sorted(set(r["date"] for r in rc if r["company"] == n and r["class"] in (VE, FD) and r["date"][:4].isdigit()))
        if ds and 2020 <= int(ds[0][:4]) <= 2023:
            ra.append((n, ds[0], ds[1] if len(ds) > 1 else "", months(ds[0], ds[1]) if len(ds) > 1 else None))
    F["raised_again"] = ra
    F["ra_n"] = len(ra)
    F["ra_yes"] = len([x for x in ra if x[2]])
    ms = sorted(x[3] for x in ra if x[3] is not None)
    F["ra_median"] = (ms[len(ms) // 2] if len(ms) % 2 else (ms[len(ms) // 2 - 1] + ms[len(ms) // 2]) / 2.0) if ms else None
    # tools against wells, rig-days
    lo, hi = WELLS_PER_BLOCK
    w_lo, w_hi = round(1054.0 / BLOCK_MW * lo), round(1054.0 / BLOCK_MW * hi)
    F["wells_google"] = (8 * lo, 8 * hi)
    F["wells_book"] = (w_lo, w_hi)
    F["rigdays_google"] = (8 * lo * DAYS_WELL[1], 8 * hi * DAYS_WELL[1])
    F["rigdays_book"] = (w_lo * DAYS_WELL[0], w_hi * DAYS_WELL[2])
    F["rigyears_book"] = (F["rigdays_book"][0] / 365.0, F["rigdays_book"][1] / 365.0)
    F["c460"], F["c385"], F["c400"], F["c350"] = f2c(460), f2c(385), f2c(400), f2c(350)
    # the funding gap
    F["cost_466"] = (MW_BUILDING * 5500 / 1000.0, MW_BUILDING * 7000 / 1000.0)
    F["cost_466_mixed"] = (66 * 7000 + 400 * 5500) / 1000.0
    F["gap"] = (F["cost_466"][0] - FERVO_CASH, F["cost_466"][1] - FERVO_CASH)
    F["gap_mixed"] = F["cost_466_mixed"] - FERVO_CASH
    F["cash_share"] = (100 * FERVO_CASH / F["cost_466"][0], 100 * FERVO_CASH / F["cost_466"][1])
    F["quarters"] = (FERVO_CASH / GUIDED_QUARTER[1], FERVO_CASH / GUIDED_QUARTER[0])
    F["gap_after_p400"] = LOAN["p400_costs"] - F["gap_mixed"]
    F["block1_kw"] = BLOCK1_PIS * 1e6 / 33000.0
    F["p400_kw"], F["p600_kw"] = LOAN["p400_costs"] * 1e6 / 400000.0, LOAN["p600_costs"] * 1e6 / 600000.0
    # plant sales
    ps = []
    for sale, when, status, price, mw, basis, ebitda, note, sid in PLANT_SALES:
        ps.append((sale, when, status, price, mw, price * 1e6 / (mw * 1000.0), (price / ebitda) if ebitda else None, basis, note, sid))
    F["plant_sales"] = ps
    F["coso_kw_out"], F["coso_kw_cap"] = ps[0][5], ps[1][5]
    F["coso_cf"] = 100 * COSO["mw_out"] / COSO["mw_cap"]
    F["coso_opex_kw_out"] = (COSO["revenue"] - COSO["ebitda"]) * 1e6 / (COSO["mw_out"] * 1000)
    F["coso_opex_kw_cap"] = (COSO["revenue"] - COSO["ebitda"]) * 1e6 / (COSO["mw_cap"] * 1000)
    F["coso_yield"] = 100 * COSO["ebitda"] / 340.0
    F["coso_yield_batt"] = 100 * (COSO["ebitda"] + COSO["batt_ebitda"]) / 340.0
    F["coso_margin"] = 100 * COSO["ebitda"] / COSO["revenue"]
    F["puna_mw"] = 38.0 * (1 - 0.633)
    F["puna_whole"] = 59.5 / (1 - 0.633)
    # Ormat beside Fervo
    o = ORMAT
    F["ormat_shares"] = (o["shares"] + o["new_shares"]) / 1e6
    F["ormat_equity"] = F["ormat_shares"] * o["price"]
    F["ormat_new_money"] = o["new_shares"] * o["price"] / 1e6
    F["ormat_mw"] = o["mw_generation"] + o["mw_storage"]
    F["ormat_eq_mw"] = F["ormat_equity"] / o["mw_generation"]
    F["ormat_eq_ebitda"] = F["ormat_equity"] / (sum(o["ebitda_guid"]) / 2)
    F["ormat_rev_mw"] = (sum(o["rev_el_guid"]) / 2) / o["mw_generation"]
    F["ormat_ebitda_margin_9m"] = 100 * o["ebitda_9m"] / o["rev_9m"]
    F["fervo_value"] = sum(FERVO_SHARES) * 17.64 / 1e6
    F["fervo_ev"] = F["fervo_value"] - FERVO_CASH + FERVO_DEBT + FERVO_NCI
    F["fervo_ev_mw_contracted"] = F["fervo_ev"] / 1054.0
    F["fervo_ev_mw_operating"] = F["fervo_ev"] / 36.0
    F["fervo_from_ipo"] = 100 * (17.64 / 27.0 - 1)
    F["range_closes"] = 17.64 / 7.79
    F["range_rep"] = 36.89 / 7.79
    F["offer_over_low"] = 27.0 / 7.79
    # one kilowatt as a return
    u = unit()
    rev, om, ptc = u["kwy"], OM_ILLUSTRATIVE, u["ptc"]
    left = rev - om
    grid = []

    def flows(cost, years, credit="none", decline=0.0, redrill=False, opex=None):
        f0 = -cost * ((1 - ITC_RATE) if credit == "investment credit" else 1.0)
        fl = [f0]
        for t_ in range(1, years + 1):
            x = rev * (1 - decline) ** (t_ - 1) - (om if opex is None else opex)
            if credit == "production credit" and t_ <= 10:
                x += ptc
            if redrill and t_ == REDRILL_YEAR:
                x -= REDRILL_SHARE * cost
            fl.append(x)
        return fl
    cases = [
        ("1 no decline, no credit", dict()),
        ("1 no decline, production credit for ten years", dict(credit="production credit")),
        ("1 no decline, investment credit of 30%", dict(credit="investment credit")),
        ("2 revenue falls 2% a year, no credit", dict(decline=DECLINE)),
        ("3 a quarter of the cost spent again in year 10, no credit", dict(redrill=True)),
        ("4 operating cost as at Coso in 2025, no credit", dict(opex=F["coso_opex_kw_out"])),
    ]
    for label, kw in cases:
        for years in (15, 30):
            for cost in (7000.0, 5500.0):
                grid.append((label, years, int(cost), irr(flows(cost, years, **kw))))
    F["irr"] = grid
    F["irr_lookup"] = {(g[0][0] + ("p" if "production" in g[0] else "i" if "investment" in g[0] else ""), g[1], g[2]): g[3] for g in grid}
    F["rev_kw"], F["left_kw"], F["ptc_kw"] = rev, left, ptc
    F["payback"] = (7000 / left, 5500 / left)
    ten, ten_day = treasury_10y()
    F["t10"], F["t10_day"] = ten, ten_day
    rate = ten + LOAN["margin_bp"] / 100.0
    F["loan_rate"] = rate
    F["granite_rate"] = GRANITE_MARGIN + SWAP_RATE

    def payment(debt, r, n):
        r = r / 100.0
        return debt * r / (1 - (1 + r) ** -n)
    cover = []
    for debt, what in ((4300.0, "eligible project costs alone"), (4800.0, "with the capitalised interest")):
        for r_, rname in ((rate, "the 10-year Treasury yield plus the margin"), (F["granite_rate"], "the rate of Fervo's one project loan, for comparison")):
            pay = payment(debt, r_, LOAN["years"])
            cover.append((what, debt, rname, r_, pay, left / pay, (rev * (1 - DECLINE) ** 14 - om) / pay))
    F["cover"] = cover
    F["pay_4300"] = cover[0][4]
    # with the loan: what the owner's own money earns, at 7,000 and 5,500
    lev = []
    for cost in (7000.0, 5500.0):
        eq = cost - 4300.0
        for years in (15, 30):
            fl = [-eq] + [left - F["pay_4300"]] * 15 + ([left] * 15 if years == 30 else [])
            lev.append((int(cost), years, eq, irr(fl)))
    F["lev"] = lev
    F["loan_share"] = (100 * 4300 / 7000.0, 100 * 4300 / 5500.0)
    F["lazard_gap"] = 107.0 - u["floor_g"]
    # stage by year
    st = collections.OrderedDict()
    for r in rc:
        if r["class"] not in (VE, FD):
            continue
        if r["company"] == "GTO Technologies" and r["date"] != "2026-01-14":
            continue
        usd = 5.0 if r["company"] == "GTO Technologies" else (float(r["first_tier_usd_million"]) if r["in_first_tier"] == "yes" else None)
        st.setdefault((stage_of(r["kind_as_the_page_words_it"], r["class"]), r["year"]), []).append(usd)
    F["stage"] = st

    def med(xs):
        xs = sorted(x for x in xs if x is not None)
        if not xs:
            return None
        return xs[len(xs) // 2] if len(xs) % 2 else (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2.0
    F["med"] = med
    allst = collections.OrderedDict()
    for (s, y), xs in st.items():
        allst.setdefault(s, []).extend(xs)
    F["stage_all"] = collections.OrderedDict((s, (len(xs), len([x for x in xs if x is not None]), med(xs))) for s, xs in allst.items())
    return F


def build_v3():
    F = v3()
    names = list(SEG)
    by_co, rep_co = F["by_co"], F["rep_co"]
    # the map, with a second box and both tiers
    old = {r["company"]: r for r in read("map_segments")}
    write("map_segments", ["company", "segment", "scope", "why_at_the_edge", "card", "secondary_segment", "first_tier_usd_million", "with_the_reported_tier_usd_million", "basis"],
          [[n, old[n]["segment"], old[n]["scope"], old[n]["why_at_the_edge"], old[n]["card"], SECONDARY.get(n, ""), round(by_co[n], 1), round(rep_co[n], 1),
            "by report only" if n == "Endurance Energy" else "pages open to us"] for n in names],
          ["The %d companies of the thesis: primary box in the chain, a secondary box where the company sits in two, core or edge with the reason, and private money in both tiers." % len(names),
           "Scope: a company whose product or project makes geothermal power from a resource that conventional practice could not find or use, or a tool, service or plant such a project buys. Core: that, with work in the United States, private money on a page read, and a dated page read that is no older than four years. Edge: one test fails.",
           "first_tier_usd_million: venture equity and Form D offerings with a sum in USD on the round's own page or filing, each dollar once. with_the_reported_tier: the same with what named papers reported taken in (geothermal_2026_rounds_reported.csv); a reported figure is the paper's."])
    seg_rows = []
    for s in F["seg"]:
        ns = [n for n in names if seg_short(SEG[n][0]) == s]
        seg_rows.append([s, len(ns), len([n for n in ns if SEG[n][1] == "core"]), round(F["seg_core"][s], 1), round(F["seg"][s], 1), round(F["seg_rep"][s], 1),
                         round(100 * F["seg"][s] / F["tier_all"], 1), EDGE_OF_MAP[s][0], EDGE_OF_MAP[s][1]])
    write("map_boxes", ["segment", "companies", "of_them_core", "first_tier_core_usd_million", "first_tier_all_usd_million", "with_the_reported_tier_usd_million", "share_of_first_tier_percent", "incumbents_and_majors_in_the_box", "source"],
          seg_rows, ["One row a box of the map, in the order of the chain: companies, the first tier for the core and for all, the same with the reported tier, and the incumbents and oilfield majors that compete or supply there.",
                     "No picture of version 5 is drawn from this file: its counts and sums are on the wider basis of 36 names, with the annex. Page 3 of version 5 reads only its column of incumbents; the boxes of page 3 are geothermal_2026_scope_boxes.csv."])
    write("map_sensitivity", ["boxing", "build_and_run_the_wells_share_percent", "drill_complete_and_measure_share_percent"],
          [["as boxed, by primary box"] + [round(x, 1) for x in F["share_as_boxed"]],
           ["Sage Geosystems and Zanskar with the developers"] + [round(x, 1) for x in F["share_sz"]],
           ["Quaise Energy with the toolmakers"] + [round(x, 1) for x in F["share_q"]],
           ["all three moved"] + [round(x, 1) for x in F["share_all3"]]],
          ["How far the developers' share and the toolmakers' share of the first tier move when three companies are put in their secondary box."])
    # the investors' file holds what page 9's table holds: both tiers, the flag, and the names that reach two companies only by report
    im = read("investors_multi")
    ri = read("rounds_investor")
    keys = list(im[0].keys())

    def _ids(xs):
        return sorted(set(x.strip() for v in xs for x in v.split(",") if x.strip()), key=lambda x: (x[0], int(x[1:])))

    def _both(inv):
        a, b = F["inv_first"].get(inv, set()), F["inv_both"][inv]
        order = [r["company"] for r in ri if r["investor"] == inv]
        added = [c for i, c in enumerate(order) if c in b - a and c not in order[:i]]
        rids = _ids(r["source"] for r in ri if r["investor"] == inv and r["tier"] == "reported" and r["company"] in added)
        return [len(b), "; ".join(added), ", ".join(rids), "yes" if inv in OILGAS else "no"]
    im_rows = [[r[k] for k in keys] + ["yes"] + _both(r["investor"]) for r in im]
    have = set(r["investor"] for r in im)
    for inv in sorted(F["inv_both"]):
        if inv in have or len(F["inv_both"][inv]) < 2:
            continue
        ls = [r for r in ri if r["investor"] == inv and r["tier"] == "first"]
        cos = []
        for l in ls:
            if l["company"] not in cos:
                cos.append(l["company"])
        by_round = [c for c in cos if any(l["company"] == c and l["basis"] == "round page" for l in ls)]
        k = KIND.get(inv, ("not stated on the pages read", ""))
        im_rows.append([inv, len(cos), len(by_round), len(cos) - len(by_round), "; ".join(cos),
                        "; ".join("%s %s (%s; %s)" % (l["company"], l["date"], l["class_or_what"], l["basis"]) for l in ls), k[0],
                        ", ".join(_ids([l["source"] for l in ls] + ([k[1]] if k[1] else []))), "no"] + _both(inv))
    im_rows.sort(key=lambda r: (-int(r[1]), -int(r[len(keys) + 1]), r[0]))
    assert sum(1 for r in im_rows if r[len(keys)] == "yes") == len(im)
    write("investors_multi", keys + ["two_or_more_in_the_first_tier", "companies_with_the_reported_tier", "added_by_report", "reported_sources", "oil_and_gas_name"], im_rows,
          ["Investors and funders in two or more of the companies, in the order of page 9's table. companies, of_them_by_a_round_page, of_them_by_its_own_list, which_companies and which_rounds are the first tier alone: a round's page names the investor, or its own portfolio page (for a public funder its own list, or the company's filing) names the company.",
           "two_or_more_in_the_first_tier is yes for the %d names the headline counts; it is no for the %d names that reach two companies only when what named papers reported is added." % (len(im), len(im_rows) - len(im)),
           "companies_with_the_reported_tier, added_by_report and reported_sources (R ids) are the reported tier: not figures of the first tier, and nothing in the thesis is built on them.",
           "oil_and_gas_name is yes for the names this thesis classes as oil and gas companies or their venture arms, as in geothermal_2026_rounds_investor.csv.",
           "From geothermal_2026_rounds_investor.csv. A round on a closed host is not counted, so the list is a floor."])
    # the years, with the reported tier beside the first
    ry = read("rounds_year")
    head = list(ry[0].keys()) + ["with_the_reported_tier_usd_million", "in_the_page_table"]
    write("rounds_year", head, [[r[k] for k in ry[0].keys()] + [round(F["years_rep"][r["year"]], 1), "yes" if (r["year"] == "undated" or int(r["year"]) >= 2017) else "no"] for r in ry],
          ["The first tier by year, and the same with the reported tier: venture equity rounds and Form D offerings with a sum in USD, each dollar once.",
           "A Form D is placed in the year of its first sale. Fervo Energy's Series B and C are placed in 2021 and 2022 for the sums and first-sale dates of its two Form D filings (S203, S204); the rest of their carrying value is undated.",
           "with_the_reported_tier adds what named papers reported (geothermal_2026_rounds_reported.csv): it is not a figure of the first tier and nothing in the thesis is built on it.",
           "Rounding: each row of first_tier_usd_million is rounded apart, so the rows add to %.1f; first_tier_usd_million_to_three_decimals adds to %.3f, the total of %.1f." % (sum(float(r["first_tier_usd_million"]) for r in ry), sum(float(r["first_tier_usd_million_to_three_decimals"]) for r in ry), sum(float(r["first_tier_usd_million_to_three_decimals"]) for r in ry)),
           "in_the_page_table is no for 2012 and 2016: each holds one venture round with no sum in USD and no money, and page 8's table starts at 2017 and counts the two in its last row."])
    st_rows = []
    order = ["seed", "Series A", "Series B", "Series C", "Series D and later", "not stated (Form D)", "not stated"]
    for s in order:
        for (s2, y), xs in sorted(F["stage"].items(), key=lambda kv: kv[0][1]):
            if s2 == s:
                m = F["med"](xs)
                st_rows.append([s, y, len(xs), len([x for x in xs if x is not None]), round(m, 1) if m is not None else ""])
    write("rounds_stage", ["stage", "year", "rounds", "of_them_counted_with_a_sum", "median_usd_million"], st_rows,
          ["Venture equity rounds and Form D offerings by the stage their page names and by year, with the median sum of the rows counted in the first tier.",
           "A Form D names no series. GTO Technologies' seed, closed in three parts, is one round of USD 5.0 million. From geothermal_2026_rounds_class.csv."])
    # the company table with both tiers and the stated totals
    ct = read("companies_table")
    rows = []
    for r in ct:
        n = r["company"]
        st = STATED.get(n)
        sr = STATED_REPORTED.get(n)
        gap = ""
        if st:
            base = st[3] if st[3] is not None else by_co[n]
            gap = round(st[1] - base, 1)
        rows.append([r[k] for k in ct[0].keys()] + [SECONDARY.get(n, ""), round(rep_co[n], 1), st[0] if st else "", gap, st[4] if st else "",
                                                     (sr[0] + " [" + sr[2] + "]") if sr else "", round(sr[1] - by_co[n], 1) if sr else ""])
    write("companies_table", list(ct[0].keys()) + ["secondary_segment", "with_the_reported_tier_usd_million", "own_stated_total", "gap_to_first_tier_usd_million", "own_total_source", "reported_total", "reported_gap_to_first_tier_usd_million"], rows,
          ["One row a company: box, stage, year founded, place, the last round on a page open to the reader, both tiers, the total the company itself states with the gap to the first tier, and a total a paper reported.",
           "A gap is the stated total less the first tier (for Quaise Energy the first tier to the day of its statement; for Eden GeoPower its total less the grants it names). A reported total is the paper's, with its R id."])
    # the seed table
    cards = {r["company"]: r for r in read("startups_card")}
    ctd = {r["company"]: r for r in ct}
    rows = []
    for i, (n, priv, with_rep, awards) in enumerate(F["fc"], 1):
        c = ctd[n]
        rl = REP_LAST.get(n)
        share = ""
        if n == "Eden GeoPower":
            share = round(100 * 9.2 / 21.3, 1)
        elif priv + awards > 0:
            share = round(100 * awards / (priv + awards), 1)
        rows.append([i, n, SEG[n][0], SEG[n][1], FIRST3[n][0], FIRST3[n][1], c["last_round_sum"], c["last_round_date"], c["last_round_lead"],
                     rl[0] if rl else "", rl[1] if rl else "", rl[2] if rl else "", rl[3] if rl else "", rl[4] if rl else "",
                     round(priv, 1), round(with_rep, 1), round(awards, 1), share, c["status_line_date"], "page"])
    write("firstcheck_table", ["order", "company", "segment", "core_or_edge", "what_it_sells", "to_whom", "last_round_sum", "last_round_date", "last_round_lead",
                               "reported_last_round", "reported_day", "reported_lead", "reported_co_investors", "reported_source",
                               "private_money_usd_million", "private_money_with_the_reported_tier_usd_million", "public_awards_usd_million", "awards_share_percent", "status_line_date", "shown_on"], rows,
          ["The seed list: %d companies at or before a Series A, least money first: what each sells, to whom, its last round on a page open to the reader and as a paper reported it, private money in both tiers, public awards and their share, and the date of its status line." % len(rows),
           "Columns whose name begins 'reported' and the column 'with_the_reported_tier' hold what a named paper reported; the R id resolves in the thesis's references. A sum with no currency named stays in its own words and is in no total.",
           "awards_share_percent is awards over awards plus first-tier private money; Eden GeoPower's is the company's own figure of October 2023."])
    lrows = []
    for inv, d_ in sorted(F["led"].items(), key=lambda kv: (-len(kv[1]["first"] | kv[1]["reported"]), kv[0])):
        allc = d_["first"] | d_["reported"]
        took = sorted((F["inv_both"].get(inv, set()) & set(FIRST3)) - allc)
        lrows.append([inv, len(allc), "; ".join(sorted(d_["first"])), "; ".join(sorted(d_["reported"] - d_["first"])), "; ".join(took)])
    write("firstcheck_leads", ["investor", "rounds_led_or_co_led", "by_the_round_page", "reported_only", "also_took_part_in"], lrows,
          ["Who led or co-led the last rounds of the seed list's companies: by the round's own page, and as a paper reported.",
           "reported_only and also_took_part_in may rest on the reported tier; see geothermal_2026_rounds_investor.csv for the tier of each link."])
    write("raised_again", ["company", "first_dated_round", "next_dated_round", "months_between"],
          [[a, b, c, d if d is not None else ""] for a, b, c, d in F["raised_again"]],
          ["Companies whose first dated round or offering on a page open to the reader fell in 2020 to 2023: whether a later one followed, and after how many months.",
           "From geothermal_2026_rounds_class.csv, venture equity and Form D rows with a date; a round on a closed page is not seen."])
    # tools against wells
    rated = {"Hephae Energy Technology": 210, "TerraFerno": 500, "400C Energy": 600, "Ozark Integrated Circuits": 800}
    write("tools_wells", ["kind", "company_or_site", "item", "temperature_low_c", "temperature_high_c", "as_the_page_gives_it", "depth_feet", "days_to_drill", "source", "rating_the_headline_reads_c"],
          [list(x) + [rated[x[1]] if x[0] == "tool" else ""] for x in TOOLS_WELLS],
          ["rating_the_headline_reads_c, for a tool only: the temperature its page names for work in a hot well today, from which the headline of page 11 takes 210 to 800 C. Hephae: its tools work above 210 C (300 C is a roadmap); TerraFerno: the hotter of its two designs; 400C Energy: rated to 600 C; Ozark: the upper limit of its range, whose lower limit of -180 C is a cold rating and not one against a well.",
           "Well temperatures of the developers (kind = well) against the temperature ratings toolmakers give (kind = tool), in degrees Celsius, wells coolest first.",
           "Fahrenheit figures are converted here: (F - 32) x 5 / 9. A tool with no rating on a page read is left out: " + "; ".join(NO_RATING) + "."])
    write("supplier_kinds", ["kind_of_supplier", "companies_of_the_thesis", "beliefs_it_rests_on", "what_fervos_filings_say_of_the_line", "who_a_second_customer_would_be"],
          [list(x) for x in SUPPLIER_KINDS],
          ["The supplier's chain carried down to six kinds of supplier: facts from cited pages and the beliefs of page 18; no advice."])
    write("projectred_claims", ["subject", "the_short_sellers_report_claims", "the_companys_own_pages_say", "source"], [list(x) for x in CLAIMS],
          ["Project Red and Cape Station: what a short seller's report of 6 October 2026 claims (Morpheus Research, which holds a short position in the shares) beside what the company's own pages say.",
           "Each claim is the report's and is not checked here: the state's monthly well record that it cites was not read for this thesis."])
    # the funding gap
    write("fervo_gap", ["line", "usd_million", "how"], [
        ["cash and equivalents, 30 September 2026", round(FERVO_CASH, 1), "S202"],
        ["whole cost of the 466 MW under construction at USD 5,500 per kW", round(F["cost_466"][0], 1), "466 x 5,500"],
        ["the same at USD 7,000 per kW", round(F["cost_466"][1], 1), "466 x 7,000"],
        ["the same with 66 MW at USD 7,000 and 400 MW at USD 5,500", round(F["cost_466_mixed"], 1), "66 x 7,000 + 400 x 5,500"],
        ["whole cost less cash, at the mixed cost", round(F["gap_mixed"], 1), "an upper bound: what is already spent on these megawatts is not given"],
        ["federal loan, eligible costs of its first part, if it closes", LOAN["p400_costs"], "S148"],
    ], ["Fervo Energy: cash against the whole cost of the megawatts under construction, USD million. A subtraction made here from cited figures; the money already spent on these megawatts is not on a page read, so the gap is an upper bound."])
    write("plant_sales", ["sale", "when", "status", "price_usd_million", "mw", "usd_per_kw", "price_over_ebitda", "basis_of_the_mw", "note", "source"],
          [[a, b, c, d, round(e, 1), round(f), round(g, 1) if g else "", h, i, j] for a, b, c, d, e, f, g, h, i, j in F["plant_sales"]],
          ["Sales of operating geothermal plant read for this thesis, all with Ormat Technologies as buyer: price, megawatts on the basis named, and the price a kilowatt worked out here.",
           "The bases differ (average output, net capacity, a share of a plant, plants sold with solar or with other assets): read the basis before comparing two rows."])
    o = ORMAT
    write("ormat_fervo", ["line", "ormat_technologies", "fervo_energy", "unit", "basis"], [
        ["megawatts operating", o["mw_generation"], 36, "MW", "Ormat: geothermal and solar generation, 4 November 2026 [S21], with 495 MW of storage beside them; Fervo: 30 September 2026 [S202]"],
        ["megawatts under contract and not yet built", "", 1054 - 33, "MW", "Fervo: 1,054 MW contracted less the one block in commercial operation [S14]"],
        ["revenue", round(sum(o["rev_el_guid"]) / 2, 1), 0.116, "USD million", "Ormat: Electricity segment, middle of its guidance for 2026 [S21]; Fervo: the quarter to 30 September 2026 [S202]"],
        ["revenue a megawatt operating", round(F["ormat_rev_mw"], 3), "", "USD million a MW a year", "worked out here"],
        ["gross margin of the electricity business", o["margin_el_9m"], "", "per cent", "Ormat: nine months of 2026 [S21]"],
        ["value of all shares", round(F["ormat_equity"], 1), round(F["fervo_value"], 1), "USD million", "Ormat: 61,502,991 shares on 1 November 2026 plus the 7,117,438 sold in December, at that sale's USD 84.30 [S51, S3]; Fervo: 23 December 2026 [S202, S106]"],
        ["debt and project preferred interests", "", round(FERVO_DEBT + FERVO_NCI, 1), "USD million", "Fervo: 30 September 2026 [S202]; Ormat's debt lines are not given here: the figures gathered for them did not pass the check of this thesis"],
        ["cash", round(o["cash"] + F["ormat_new_money"], 1), round(FERVO_CASH, 1), "USD million", "Ormat: 30 September 2026 plus the December sale's gross proceeds [S51, S3]; Fervo: 30 September 2026 [S202]"],
        ["value of the business", "", round(F["fervo_ev"], 1), "USD million", "shares plus debt and preferred interests less cash, worked out here; not worked for Ormat, for want of its debt"],
        ["value of all shares a megawatt operating", round(F["ormat_eq_mw"], 2), round(F["fervo_value"] / 36.0, 2), "USD million a MW", "worked out here; Ormat's shares also hold 495 MW of storage and a products business, and its debt stands ahead of them"],
        ["value of all shares over a year's adjusted EBITDA", round(F["ormat_eq_ebitda"], 1), "", "times", "Ormat: middle of its guidance for 2026, USD 640 to 650 million [S21]; before debt, so a floor for the business"],
    ], ["Ormat Technologies, the listed incumbent, beside Fervo Energy, on what each one's filings give. The dates differ and are in each row."])
    write("ways_in", ["way_in", "entry_price_known", "what_it_has_yielded", "main_open_question", "date"], [
        ["the listed share (Fervo Energy)", "USD 17.64 a share at the close of 23 December 2026 [S106]; USD %s million a contracted megawatt" % ("%.2f" % F["fervo_ev_mw_contracted"]),
         "%.1f%% from the offering price of USD 27.00; 1.55 times the last private round's cost" % F["fervo_from_ipo"], "does an engineered reservoir hold its output for a year", "2027-09-30, a year after the first block began commercial operation"],
        ["a private developer's round", "none: no page read gives a valuation for any private round of the niche", "the one path that can be read is Fervo's, page 6", "does a second developer make power", "2027-12-31, Mazama's demonstration"],
        ["operating plant", "USD %s to %s a kW in three sales on four bases; %.1f times EBITDA at Coso" % ("{:,.0f}".format(min(x[5] for x in F["plant_sales"])), "{:,.0f}".format(max(x[5] for x in F["plant_sales"])), 340 / 14.0),
         "at Coso, EBITDA of %.1f%% of the base price, %.1f%% with the batteries expected" % (F["coso_yield"], F["coso_yield_batt"]), "does the Coso purchase close, and is enhanced capacity built on its leases", "2027-03-31"],
    ], ["The three ways into geothermal power that this thesis can price, side by side. Facts from cited pages and sums shown in the appendix; no view on any of them."])
    # one kilowatt as a return
    write("unit_model", ["case", "years", "cost_usd_per_kw", "internal_rate_of_return_percent"],
          [[a, b, c, round(d, 1) if d is not None else "negative: the cash never returns the cost"] for a, b, c, d in F["irr"]],
          ["One kilowatt of enhanced geothermal plant as a return: the internal rate of return on the whole cost, before debt and tax, with nothing left at the end, under stated cases. A worked illustration, not a forecast.",
           "Revenue USD %.0f per kW a year (approximately USD 4.7 billion, our subtraction of the release's approximately 11.9 and 7.2 billion of contracted revenue, taken as Google's and level over 396 MW and 15 years, our assumption, S14), held for 30 years in the 30-year rows (an assumption); operating cost USD 160 per kW a year (the prospectus's assumption for 'an illustrative EGS project', S201)." % F["rev_kw"],
           "Cases: 1 = as it stands; 2 = revenue falls 2%% a year (assumed); 3 = a quarter of the first cost spent again in year 10 (assumed); 4 = operating cost of USD %.0f per kW a year, Coso's revenue less EBITDA over its average output in 2025 (S7). Credits: USD 30 per MWh at 83%% for ten years, or 30%% of the cost once (S201, S333, S335)." % F["coso_opex_kw_out"]])
    write("unit_cover", ["debt", "debt_usd_per_kw", "rate_basis", "rate_percent", "payment_usd_per_kw_year", "cover_in_year_1", "cover_in_year_15_if_revenue_falls_2_percent_a_year"],
          [[a, b, c, round(d, 3), round(e, 1), round(f, 2), round(g, 2)] for a, b, c, d, e, f, g in F["cover"]],
          ["Cover of debt service on the federal loan's share of one kilowatt: cash before debt (USD %.0f per kW a year) over a level payment for 15 years." % F["left_kw"],
           "The loan's margin (about 52.5 basis points over Treasuries), its 15 years of repayment and its sizing at 1.40 times are the anticipated terms of a conditional commitment (S148). The base rate here is the 10-year Treasury yield of %s, %.2f%% (ERW table frb_treasury_yields, T6): the loan's own base is a blended yield set at each draw." % (F["t10_day"], F["t10"])])
    # the sources, with the day read and where the title comes from
    src = read("sources_list")
    d = store()
    page_dates = {}
    for s in d["startups"]:
        for v in s["cells"].values():
            if isinstance(v, dict) and v.get("as_of"):
                for sid in str(v.get("sid", "")).split(","):
                    page_dates.setdefault(sid.strip(), set()).add(v["as_of"])
        for r in s.get("rounds", []):
            if r.get("date") and r.get("sid"):
                page_dates.setdefault(r["sid"], set()).add(r["date"])
    rows = []
    for r in src:
        title, frm, date = r["title"], "the page or filing", r["date"]
        if 201 <= int(r["id"][1:]) <= 315 and r["id"][0] == "S":
            slug = r["address"].rstrip("/").split("/")[-1].split("?")[0]
            slug = slug.rsplit(".", 1)[0] if "." in slug[-6:] else slug
            if len(slug) > 12 and "-" in slug:
                title, frm = slug.replace("-", " "), "the page's address"
            else:
                frm = "the publisher's name; the page's own title was not kept"
            ds = page_dates.get(r["id"], set())
            if not date and len(ds) == 1:
                date = list(ds)[0]
        rows.append([r["id"], RENAME.get(r["publisher"], r["publisher"]), title, r["address"], date, r["kind"],
                     "2026-12-24" if r["id"][0] == "S" and int(r["id"][1:]) >= 201 else ("2026-12-23" if r["id"][0] == "T" else "2026-12-22 to 2026-12-24"), frm])
    for rid, (paper, day, addr, prow) in RSRC.items():
        rows.append([rid, paper, "a paper of the reported tier; checked rows " + prow, addr, day, "press, reported tier", "2026-12-24", "the paper's name"])
    write("sources_list", ["id", "publisher", "title", "address", "date", "kind", "date_read", "title_from"], rows,
          ["Every source id used in the thesis and in its data files: publisher, title, address, the page's own date where it gives one, kind, the day it was read, and where the title printed here comes from.",
           "T ids are ERW tables (date_read is the table's retrieval day); S1 to S148 were first read for the ERW's market report of 22 December 2026 and those cited for a new fact were read again on 24 December; S201 on were read on 24 December 2026; R ids are papers of the reported tier.",
           "For S201 to S315 the title is taken from the page's address where the address carries one, and the date is the page's own where one field of the record gives it; an empty date means the page gives none or it was not kept."])
    # the scoreboard of page 1
    s = sums(quiet=True)
    rows = [
        ["companies in the thesis", F["n"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
        ["of them core", F["n_core"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
        ["private money of the core companies, all years", round(F["tier_core"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
        ["the same with the edge companies", round(F["tier_all"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
        ["core and edge, with the reported tier", round(F["rep_all"], 1), "USD million", "charts/geothermal_2026_rounds_reported.csv", "reported"],
        ["of the core's money, Fervo Energy", round(F["fervo"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
        ["raised or committed in the twelve months, the niche", round(F["cap_total"], 1), "USD million", "charts/geothermal_2026_capital_category.csv", "first"],
        ["under contract to named buyers, the niche", s["mw_niche"], "MW", "charts/geothermal_2026_contracts_buyers.csv", "first"],
        ["in operation at Fervo Energy on 30 September 2026", 36, "MW", "S202", "first"],
        ["geothermal units started in the United States, 2001 to 2025", s["added_total"], "MW nameplate", "T1", "first"],
        ["expected cost of Fervo's first three blocks", 7000, "USD per kW", "S14", "first"],
        ["value of Fervo's shares at the close of 23 December 2026", s["fervo_value_now"], "USD million", "S202, S106", "first"],
    ]
    write("niche_scoreboard", ["what", "value", "unit", "source", "tier"], rows,
          ["The niche in twelve numbers, each from a data file of this thesis, an ERW table or a cited page. tier = reported marks the one row that takes in what named papers reported.",
           "No page of version 5 reads this file: it is on the wider basis of 36 names, with the annex. Page 1 of version 5 is geothermal_2026_scope_counts.csv."])
    # the rename, in every file
    for fn in os.listdir(CH):
        if fn.endswith(".csv"):
            p_ = os.path.join(CH, fn)
            txt = open(p_, encoding="utf-8", newline="").read()
            if "Darcy Solutions" in txt:
                open(p_, "w", encoding="utf-8", newline="").write(txt.replace("Darcy Solutions", "Darcy Geothermal"))


def sums_v3(s=None):
    F = v3()
    L = []

    def p(label, value, how=""):
        L.append("%-78s %s%s" % (label, value, ("   [" + how + "]") if how else ""))
    p("VERSION 3", "")
    p("companies / core / edge", "%d / %d / %d" % (F["n"], F["n_core"], F["n_edge"]))
    p("first tier: rows; core; edge; all, USD million", "%d; %.1f; %.1f; %.1f" % (F["tier_rows"], F["tier_core"], F["tier_edge"], F["tier_all"]))
    p("  Fervo; share of the core; of all; core without Fervo", "%.1f; %.1f%%; %.1f%%; %.1f" % (F["fervo"], F["fervo_share_core"], F["fervo_share_all"], F["core_wo_fervo"]))
    p("with the reported tier: core; edge; all; added", "%.1f; %.1f; %.1f; %.1f" % (F["rep_core"], F["rep_edge"], F["rep_all"], F["rep_delta"]))
    p("  Fervo; share of the core; of all", "%.1f; %.1f%%; %.1f%%" % (F["rep_fervo"], F["rep_fervo_share_core"], F["rep_fervo_share_all"]))
    p("  companies with money: first tier / with the reported tier", "%d / %d" % (F["n_tier_co"], F["n_rep_co"]))
    for e in REP_EFFECT:
        p("  reported effect: %s %s" % (e[0], e[1]), "%+.1f" % e[2], e[3])
    for y in F["years"]:
        p("  year %s: first tier / with the reported tier" % y, "%.1f / %.1f" % (F["years"][y], F["years_rep"][y]))
    for y in F["years_rep"]:
        if y not in F["years"]:
            p("  year %s: with the reported tier only" % y, "%.1f" % F["years_rep"][y])
    p("  undated, of it Fervo's", "%.1f, %.1f" % (F["undated"], F["undated_fervo"]), "13.1 + (28.3 - 26.3) + (140.8 - 138.2)")
    for sname in F["seg"]:
        p("  box %s: core / all / with reported / share" % sname, "%.1f / %.1f / %.1f / %.1f%%" % (F["seg_core"][sname], F["seg"][sname], F["seg_rep"][sname], 100 * F["seg"][sname] / F["tier_all"]))
    p("  developers' and toolmakers' shares: as boxed", "%.1f%%, %.1f%%" % F["share_as_boxed"])
    p("  Sage and Zanskar with the developers", "%.1f%%, %.1f%%" % F["share_sz"])
    p("  Quaise with the toolmakers", "%.1f%%, %.1f%%" % F["share_q"])
    p("  all three moved", "%.1f%%, %.1f%%" % F["share_all3"])
    p("  toolmakers without Fervo's part of the whole", "%.1f%%" % F["tool_share_wo_fervo"])
    for n in sorted(F["by_co"], key=lambda k: -F["rep_co"][k]):
        if F["rep_co"][n] > 0:
            p("  %s: first tier / with reported" % n, "%.1f / %.1f" % (F["by_co"][n], F["rep_co"][n]))
    p("twelve months: total; private; project debt; listed; Fervo and share", "%.1f; %.1f; %.1f; %.1f; %.1f, %.1f%%" % (F["cap_total"], F["cap_private"], F["cap_debt"], F["cap_listed"], F["cap_fervo"], 100 * F["cap_fervo"] / F["cap_total"]))
    p("  shares: listed; private; debt; loan over total", "%.1f%%; %.1f%%; %.1f%%; %.2f" % (100 * F["cap_listed"] / F["cap_total"], 100 * F["cap_private"] / F["cap_total"], 100 * F["cap_debt"] / F["cap_total"], 4800 / F["cap_total"]))
    p("  private rounds of 2026 with the reported tier", "%.1f" % F["cap_rep_private"])
    p("investors: names in the first tier; in two or more companies, first / both tiers", "%d; %d / %d" % (F["inv_names_first"], F["inv_multi_first"], F["inv_multi_both"]))
    for i in sorted(F["inv_both"], key=lambda k: (-len(F["inv_both"][k]), k)):
        a, b = F["inv_first"].get(i, set()), F["inv_both"][i]
        if len(b) >= 2:
            p("  %s: first / with reported" % i, "%d / %d" % (len(a), len(b)), "; ".join(sorted(b - a)))
    p("companies with an oil and gas name: first tier / with reported", "%d / %d" % (len(F["oil_first"]), len(F["oil_both"])), "; ".join(F["oil_both"]))
    p("seed list: companies; with first-tier money; with money in either tier; under USD 15 m", "%d; %d; %d; %d" % (F["fc_n"], F["fc_with_money"], F["fc_with_money_rep"], F["fc_under15"]))
    p("  private money, first tier / with reported; awards", "%.1f / %.1f; %.1f" % (F["fc_private"], F["fc_with_rep"], F["fc_awards"]))
    for x in F["fc"]:
        p("  seed list: " + x[0], "%.1f / %.1f; awards %.1f" % (x[1], x[2], x[3]))
    for inv, d_ in sorted(F["led"].items(), key=lambda kv: -len(kv[1]["first"] | kv[1]["reported"])):
        p("  led: " + inv, "first %s | reported %s" % (sorted(d_["first"]), sorted(d_["reported"])))
    p("first funded 2020 to 2023: companies; raised again; median months", "%d; %d; %s" % (F["ra_n"], F["ra_yes"], F["ra_median"]))
    for x in F["raised_again"]:
        p("  " + x[0], "%s -> %s (%s months)" % (x[1], x[2] or "none", x[3]))
    for sname, (n_, ws, m) in F["stage_all"].items():
        p("  stage %s: rounds / counted with a sum / median" % sname, "%d / %d / %s" % (n_, ws, ("%.1f" % m) if m is not None else "none"))
    p("temperatures: 460 F; 385 F; 400 F; 350 F in C", "%.0f; %.0f; %.0f; %.0f" % (F["c460"], F["c385"], F["c400"], F["c350"]))
    p("rig-days: Google's wells at 21 days; the book at 20 to 35 days; rig-years", "%d to %d; %d to %d; %.1f to %.1f" % (F["rigdays_google"] + F["rigdays_book"] + F["rigyears_book"]))
    p("funding gap: 466 MW at 5,500; at 7,000; mixed", "%.1f; %.1f; %.1f" % (F["cost_466"] + (F["cost_466_mixed"],)))
    p("  less cash: at 5,500; at 7,000; mixed; cash as a share", "%.1f; %.1f; %.1f; %.1f%% and %.1f%%" % (F["gap"] + (F["gap_mixed"],) + F["cash_share"]))
    p("  quarters of spending the cash buys; first part of the loan less the mixed gap", "%.1f to %.1f; %.1f" % (F["quarters"] + (F["gap_after_p400"],)))
    p("  block 1 moved to plant in service, a kW of 33 MW; loan a kW, first and second part", "%.0f; %.0f; %.0f" % (F["block1_kw"], F["p400_kw"], F["p600_kw"]))
    for x in F["plant_sales"]:
        p("  sale: " + x[0], "%.1f / %.1f MW = %.0f a kW%s" % (x[3], x[4], x[5], ("; %.1f x EBITDA" % x[6]) if x[6] else ""))
    p("Coso: output over capacity; opex a kW of output; of capacity; EBITDA margin", "%.1f%%; %.0f; %.0f; %.1f%%" % (F["coso_cf"], F["coso_opex_kw_out"], F["coso_opex_kw_cap"], F["coso_margin"]))
    p("  EBITDA over the base price; with the batteries", "%.1f%%; %.1f%%" % (F["coso_yield"], F["coso_yield_batt"]))
    p("Puna: megawatts bought; the whole plant at that price", "%.1f; %.1f" % (F["puna_mw"], F["puna_whole"]))
    p("Ormat: shares m; value of all shares; new money", "%.1f; %.1f; %.1f" % (F["ormat_shares"], F["ormat_equity"], F["ormat_new_money"]))
    p("  shares a MW of generation; over EBITDA; revenue a MW; EBITDA margin 9 months", "%.2f; %.1f; %.3f; %.1f%%" % (F["ormat_eq_mw"], F["ormat_eq_ebitda"], F["ormat_rev_mw"], F["ormat_ebitda_margin_9m"]))
    p("Fervo: value; of the business; a contracted MW; an operating MW; from 27.00", "%.1f; %.1f; %.2f; %.1f; %.1f%%" % (F["fervo_value"], F["fervo_ev"], F["fervo_ev_mw_contracted"], F["fervo_ev_mw_operating"], F["fervo_from_ipo"]))
    p("  range of closes 17.64 / 7.79; 27.00 / 7.79; reported high 36.89 / 7.79", "%.2f; %.2f; %.2f" % (F["range_closes"], F["offer_over_low"], F["range_rep"]))
    p("one kW: revenue; left; credit; years to pay back at 7,000 and 5,500", "%.0f; %.0f; %.0f; %.1f and %.1f" % ((F["rev_kw"], F["left_kw"], F["ptc_kw"]) + F["payback"]))
    for g in F["irr"]:
        p("  return: %s, %d years, at %d" % (g[0], g[1], g[2]), ("%.1f%%" % g[3]) if g[3] is not None else "negative")
    p("Treasury 10-year yield, day; loan rate; Fervo's project loan", "%.2f%%, %s; %.3f%%; %.4f%%" % (F["t10"], F["t10_day"], F["loan_rate"], F["granite_rate"]))
    for c in F["cover"]:
        p("  cover: %s, %s" % (c[0], c[2]), "debt %d at %.3f%%: payment %.1f, cover %.2f; %.2f in year 15 with 2%% decline" % (c[1], c[3], c[4], c[5], c[6]))
    for l in F["lev"]:
        p("  owner's money with the loan: cost %d, %d years, own money %d" % (l[0], l[1], l[2]), ("%.1f%%" % l[3]) if l[3] is not None else "negative")
    p("  loan's eligible costs as a share of cost", "%.1f%%, %.1f%%" % F["loan_share"])
    p("  advisory firm's levelised cost of 107 less the Google floor", "%.1f" % F["lazard_gap"])
    print("\n".join(L))
    return F


# ---------------------------------------------------------------------------------------------------------------
# VERSION 4 (24 December 2026): what the fourth version adds. No column of an earlier file is renamed or removed:
# new columns stand at the right of the old ones, and new files beside the old. Every figure of the page "the
# conditions as numbers" is worked out in v4() and printed by sums_v4().
# ---------------------------------------------------------------------------------------------------------------
# Ormat's debt at 30 September 2026, USD million [S51]: the lines of its balance sheet. The lines outside current
# liabilities are row A1 of v4_added.md (a refused row brought back in its second reading's words).
ORMAT_DEBT = [
    ("commercial paper", 99.987), ("convertible senior notes, in current liabilities", 361.045),
    ("long-term debt, current portion, limited and non-recourse", 92.893), ("long-term debt, current portion, full recourse", 215.353),
    ("long-term debt net of current portion, limited and non-recourse", 668.225), ("long-term debt net of current portion, full recourse", 841.210),
    ("convertible senior notes, outside current liabilities", 807.353)]
ORMAT_FINLIAB = (8.839, 197.779)     # financing liability: current portion, and the part outside current liabilities
ORMAT_NET_PROCEEDS = 592.9           # USD million, the estimate of the Form 8-K of December 2026 [S3]
ORMAT_CASH = 347.968                 # USD million, 30 September 2026 [S51]
FERVO_PREF_PAID = 175.0              # USD million paid in for the two project preferred interests (100.0 + 75.0) [S201, S202]
FERVO_PPE, FERVO_IN_SERVICE, FERVO_COMMIT, FERVO_CAPINT = 1491.721, 514.3, 658.7, 14.6   # USD million, 30 September 2026 [S202]
FERVO_CLOSES = [("2026-12-15", 13.50), ("2026-12-16", 16.55), ("2026-12-23", 17.64)]   # closes, row A4 of v4_added.md [S106]
# Sandia's modelled 5,000 m well of September 2017 [S361]: line, share of the well's cost in per cent
WELL_TOTAL, WELL_DAYS = 16.402507, 73.5
WELL_LINES = [("casing", 38.37, "material"), ("cement", 19.86, "material"), ("contingency", 10.15, "material"), ("drilling time", 6.60, "time"),
              ("bits", 5.22, "material"), ("tripping", 3.78, "time"), ("logging", 2.91, "time"), ("bottom hole assembly", 2.61, "material"),
              ("mud", 1.62, "material"), ("cementing time", 1.29, "time"), ("wellhead equipment", 0.49, "material")]
STEER_HOUR, LOG_SERVICE, BIT_ASSUMED, BITS_16B = 500.0, 50000.0, 50000.0, 16   # USD an hour, USD a service, USD a bit, bits [S361, S365]
CAPE_FOOT = [633.45, 471.59, 395.71, 346.45, 394.08, 357.36]   # USD a foot, six Cape Station wells [S365]
CAPE_DEPTH = (11211, 13949)   # feet, the shallowest and deepest of the eight wells of that table [S365]
WELLS_YEAR_REPORT = 21        # wells a year, 2020 to September 2024, "based on the total number of wells" [S367], row A2
BUILD_YEARS_ASSUMED = 2       # an assumption of ours: the years over which the contracted wells are drilled
SHARES_ASSUMED = (10, 30, 100)  # an assumption of ours: the supplier's share of the wells, per cent
# purchases of drilling technology companies by two rig contractors: buyer, bought, what it made, day, USD million, note, source
PURCHASES = [
    ("Helmerich & Payne", "MOTIVE Drilling Technologies", "a drilling technology company", "2017-06-02", 74.3, "cash net of closing adjustments, with up to USD 25.0 million more in earnout payments; revenue of USD 3.3 million and a net loss of USD 2.2 million in the rest of the buyer's fiscal year 2017", "S376"),
    ("Helmerich & Payne", "Magnetic Variation Services (MagVAR)", "not described in the passage read", "2017-12-08", 47.9, "cash net of closing adjustments; restricted stock for managers valued at USD 13.1 million at grant beside it", "S377"),
    ("Helmerich & Payne", "Angus Jamieson Consulting", "software-based training and consultancy in wellbore positioning", "2018-11-01", 3.4, "total consideration", "S377"),
    ("Helmerich & Payne", "DrillScan Energy", "drilling engineering software, well engineering services and training", "2019-08-21", 32.7, "total consideration, USD 17.7 million of it contingent", "S377"),
    ("Nabors Industries", "Robotic Drilling Systems", "automated tubular and tool handling equipment", "2017-09", 50.7, "cash", "S378"),
    ("Nabors Industries", "Tesco", "top drives, automated pipe handling equipment and tubular services", "2017-12", 179.0, "all stock, at fair value; a listed company", "S378"),
    ("Nabors Industries", "PetroMar Technologies", "logging-while-drilling downhole tools", "2018-10", 25.0, "initial price, with payments contingent on later results; developed technology recorded at USD 13.7 million", "S378"),
]
# ratings read as what they are: kind, who, item, C, how the page words it, what the figure is, field record on a page read, source
RATINGS = [
    ("benchmark", "Sandia National Laboratories, 2017", "commercial off-the-shelf electronics", 175, "relatively few products rated for use above 175 C", "the level above which few standard products are rated", "", "S361"),
    ("benchmark", "Oak Ridge National Laboratory, 2023", "downhole logging and monitoring tools", 175, "few tools suit any but the coolest geothermal environments, below 175 C", "the same level, six years later", "", "S362"),
    ("incumbent", "Schlumberger, as Sandia reported in 2017", "a downhole reservoir testing system", 210, "rated to 210 C", "a maker's rating", "not given in the passage", "S361"),
    ("incumbent", "Halliburton, as Sandia reported in 2017", "a system with directional, dynamics, pressure and gamma data", 230, "a 230 C system, as the maker stated", "a maker's rating", "not given in the passage", "S361"),
    ("incumbent", "open-hole logging tools, as Sandia reported in 2017", "high-temperature versions", 260, "up to 260 C", "a ceiling", "not given in the passage", "S361"),
    ("incumbent", "Baker Hughes, for the Department of Energy", "a prototype directional drilling system", 300, "a prototype of 2015 for 50 hours at 300 C", "a design aim of a prototype", "status not clear in 2017", "S361"),
    ("federal ask", "Utah FORGE, first research portfolio, 2021", "zonal isolation devices", 225, "devices that work at up to 225 C", "what the test site asked makers for", "", "S369"),
    ("startup", "Hephae Energy Technology", "measurement while drilling", 210, "its investor's page: works above 210 C; roadmap toward 300 C", "a maker's claim through an investor; a paper words it 'up to 210 C' (reported) [R4]", "no well, customer or run on a page open to us", "S241"),
    ("startup", "TerraFerno", "completion and well integrity tools", 500, "packers for 500 C being developed", "a design aim", "no customer, field test or price", "S310"),
    ("startup", "400C Energy", "a fracturing system", 600, "rated to 600 C", "a maker's rating", "no customer, price or unit of sale on its page", "S261"),
    ("startup", "GA Drilling", "NexTitan, a downhole drive tool", None, "takes pre-orders ahead of commercial deployment; no price", "no temperature on the page read", "a development with Petrobras, offshore; partner of 400C Energy at Salt Cove", "S371, S372, S243"),
    ("startup", "Ozark Integrated Circuits", "XNode electronics", 200, "built for 200 C and beyond; its older page: from -180 to 800 C", "a maker's rating; readiness level 9 earned in orbit, not in a well", "no geothermal customer or well named", "S373, S256"),
    ("well", "Utah FORGE", "a deviated well of 2020 to 2021", 228, "about 228 C at its toe", "measured in a well", "drilled in 74 days against 136 planned", "S370"),
    ("well", "Fervo Energy", "Cape Station, 15 wells of June 2023 to September 2024", 229, "highest temperature met downhole 444 F (229 C)", "measured in wells", "drilled with mud coolers", "S365, S364"),
    ("well", "Fervo Energy", "Sawtooth 7, its newest design", 238, "460 F", "measured in a well", "drilled in 21 days", "S38"),
]
# the teams with a federal research project and no round on a page read for this thesis: outside the 36 companies
BLOCK_C = [
    ("Blade Energy Partners", "Houston", "an integrated well system for long-lasting superhot wells", "ARPA-E, SUPERHOT program", 6.3, "S374"),
    ("Downhole Emerging Technologies", "Houston", "an all-metal retrievable packer", "Geothermal Manufacturing Prize, 2022", 0.5, "S375"),
    ("Innovative Downhole Solutions", "Houston", "an ultrasonic tool to evaluate cement and casing in hot wells", "Department of Energy, one of five projects; no sum given", None, "S368"),
    ("Ultra-High Temperature Logging Tool, a team", "Houston", "a heat sink that lets electronics stay downhole longer", "Geothermal Manufacturing Prize, 2022", 0.5, "S375"),
    ("PetroQuip Energy Services", "Waller, Texas", "a locking bridge plug and an open-hole packer", "Utah FORGE, 2021 and 2023; no sum given", None, "S369"),
    ("Welltec", "Katy, Texas", "an all-metal system to manage flow in sections of a well", "Utah FORGE, 2021 and 2023; no sum given", None, "S369"),
    ("a Colorado School of Mines team, with Tejas Research and Engineering and KSWC Engineering and Machining", "Colorado", "a sliding sleeve for zonal isolation and a downhole tractor", "Utah FORGE, 2021; no sum given", None, "S369"),
    ("Global Technology Connection", "not given on the page", "seismicity monitoring", "Utah FORGE, 2023; no sum given", None, "S369"),
]
# the seed list in two blocks: A, no priced round or a seed; B, a Series A or a priced round of no named series
BLOCK = {"Ozark Integrated Circuits": "A", "Teverra": "A", "400C Energy": "A", "AlterG Resources": "A", "Birch Geothermal": "A",
         "Criterion Energy Partners": "A", "Critical Energy": "A", "TerraFerno": "A", "TerraWave Energy": "A", "Eden GeoPower": "A",
         "GTO Technologies": "A", "Ignis Energy": "B", "Hephae Energy Technology": "B", "GA Drilling": "B", "Rodatherm Energy": "B",
         "GreenFire Energy": "B", "TLS Geothermics": "B"}
EDGE_TEST = {
    "TerraFerno": "tests 1 and 2: no US office, project or customer, and no round, on a page open to us",
    "TerraWave Energy": "test 1: no US office or project on a page read",
    "Ozark Integrated Circuits": "test 2: public awards only", "Teverra": "test 2: grants and contracts only",
    "400C Energy": "test 2: a federal selection only", "AlterG Resources": "test 2: a federal selection only, no investor named",
    "Birch Geothermal": "test 2: no round or offering on a page open to us",
    "Criterion Energy Partners": "test 3: the one page read is of March 2022",
    "Endurance Energy": "tests 2 and 3 on the first tier: known by report only",
    "Critical Energy": "test 1: no page says where it works",
}
# sums in other currencies, shown as a memo and counted in no total: company, sum as the page gives it, rate, what the rate is, source of the rate
MEMO_FX = [
    ("Eavor Technologies", "$182 million, currency not named, 25 October 2023", 182.0, 1.3772, "divide", "Canadian dollars per US dollar on 25 October 2023; holds only if the page's dollars are Canadian", "S358"),
    ("Eavor Technologies", "a commitment of up to about C$138 million, 3 June 2025", 138.0, 1.3722, "divide", "Canadian dollars per US dollar on 3 June 2025", "S358"),
    ("TLS Geothermics", "EUR 13.3 million, 2022", 13.3, 1.0534, "multiply", "US dollars per euro, the average of 2022, not the day's rate", "S359"),
    ("TLS Geothermics", "EUR 200 thousand, 2016", 0.2, 1.1072, "multiply", "US dollars per euro, the average of 2016", "S360"),
    ("CeraPhi Energy", "more than GBP 2.7 million by 2022", 2.7, 1.2371, "multiply", "US dollars per pound, the average of 2022", "S359"),
]
LEFT_MONEY = {"Mantle Energy": ("USD 5 million seed, reported", "R28")}
STOPPED = ("HyperSciences", "Particle Drilling", "Foro Energy")


def _annuity(rate_pc, years):
    r = rate_pc / 100.0
    return (1 - (1 + r) ** -years) / r


def _notes(name):
    out = []
    with open(os.path.join(CH, P + name + ".csv"), encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            if not line.startswith("# Written "):
                out.append(line[2:].rstrip("\n"))
    return out


def _addcols(name, cols, fn, note):
    """Rewrites one data file with new columns at the right; the old columns and their order are kept."""
    rows = read(name)
    head = list(rows[0].keys())
    for c in cols:
        assert c not in head, (name, c)
    notes = _notes(name)
    if note not in notes:
        notes.append(note)
    write(name, head + cols, [[r[k] for k in head] + list(fn(r)) for r in rows], notes)


def edge_kind(n):
    if SEG[n][1] != "edge":
        return ""
    return "another business" if (SEG[n][0] in (REUSE, MIN, HEAT) or n == "Quidnet Energy") else "in scope, not proven"


def rep_effect_whole(y):
    """What the reported sums add to a year on the whole-row basis: Fervo Energy's Series C stands whole in 2022, so the paper's sum replaces it there and not in 'undated'."""
    tot = 0.0
    for co, yr, usd, why in REP_EFFECT:
        if co == "Fervo Energy" and yr == "undated":
            yr = "2022"
        if yr == y:
            tot += usd
    return tot


def year_counted(r):
    if r["year"] != "undated":
        return r["year"]
    if r["company"] == "Fervo Energy":
        for word, yr, usd in FERVO_PLACED:
            if word in r["kind_as_the_page_words_it"]:
                return yr
    return "undated"


def v4():
    F = v3()
    U = unit()
    G = collections.OrderedDict()
    rc = read("rounds_class")
    tier = [r for r in rc if r["in_first_tier"] == "yes"]
    # the year table with every row whole in one year
    yrs = collections.OrderedDict()
    for r in tier:
        y = year_counted(r)
        d = yrs.setdefault(y, {"all": 0.0, "fervo": 0.0, "core": 0.0, "n": 0})
        usd = float(r["first_tier_usd_million"])
        d["all"] += usd
        d["n"] += 1
        if r["company"] == "Fervo Energy":
            d["fervo"] += usd
        if r["scope"] == "core":
            d["core"] += usd
    G["years_whole"] = collections.OrderedDict(sorted(yrs.items(), key=lambda kv: (kv[0] == "undated", kv[0])))
    # the edge in two
    kinds = collections.OrderedDict([("another business", []), ("in scope, not proven", [])])
    for n in SEG:
        if edge_kind(n):
            kinds[edge_kind(n)].append(n)
    G["edge_kinds"] = kinds
    G["edge_usd"] = collections.OrderedDict((k, sum(F["by_co"][n] for n in v)) for k, v in kinds.items())
    G["edge_rep"] = collections.OrderedDict((k, sum(F["rep_co"][n] for n in v)) for k, v in kinds.items())
    G["fervo_share_1200_core"] = 100 * 1200.0 / (F["tier_core"] - F["fervo"] + 1200.0)
    G["fervo_share_1200_all"] = 100 * 1200.0 / (F["tier_all"] - F["fervo"] + 1200.0)
    # raising again, on both tiers
    ra = read("raised_again")
    G["ra_none"] = [r["company"] for r in ra if not r[list(r.keys())[2]]]
    # enterprise value
    G["fervo_ev"] = F["fervo_value"] + FERVO_DEBT + FERVO_NCI - FERVO_CASH
    G["fervo_ev_paid"] = F["fervo_value"] + FERVO_DEBT + FERVO_PREF_PAID - FERVO_CASH
    G["fervo_ev_kw"] = G["fervo_ev"] * 1e6 / (1054.0 * 1000)
    G["ormat_debt"] = sum(x[1] for x in ORMAT_DEBT)
    G["ormat_debt_fin"] = G["ormat_debt"] + sum(ORMAT_FINLIAB)
    G["ormat_cash"] = ORMAT_CASH + ORMAT_NET_PROCEEDS
    G["ormat_ev"] = F["ormat_equity"] + G["ormat_debt"] - G["ormat_cash"]
    G["ormat_ev_fin"] = F["ormat_equity"] + G["ormat_debt_fin"] - G["ormat_cash"]
    eb = sum(ORMAT["ebitda_guid"]) / 2.0
    G["ormat_ev_ebitda"] = G["ormat_ev"] / eb
    G["ormat_ev_ebitda_fin"] = G["ormat_ev_fin"] / eb
    G["ormat_ev_mw"] = G["ormat_ev"] / ORMAT["mw_generation"]
    G["ormat_netdebt_ebitda"] = (G["ormat_debt"] - G["ormat_cash"]) / eb
    G["allin_kw"] = (G["fervo_ev_kw"] + 5500.0, G["fervo_ev_kw"] + 7000.0)
    rem = (1054.0 * 5.5 - FERVO_PPE, 1054.0 * 7.0 - FERVO_PPE)
    G["allin2_kw"] = tuple((G["fervo_ev"] + x) * 1e6 / (1054.0 * 1000) for x in rem)
    left, ptc = F["left_kw"], F["ptc_kw"]
    G["allin_yield"] = tuple(100 * left / c for c in G["allin_kw"] + G["allin2_kw"])
    G["allin_irr"] = []
    for label, c in zip(("value of the business plus the whole cost at 5,500", "plus the whole cost at 7,000", "plus the cost not yet on the balance sheet, at 5,500", "the same at 7,000"), G["allin_kw"] + G["allin2_kw"]):
        for years in (15, 30):
            G["allin_irr"].append((label, round(c), years, irr([-c] + [left] * years), irr([-c] + [left + (ptc if i < 10 else 0) for i in range(years)])))
    # days in the price
    G["closes"] = FERVO_CLOSES
    G["close_move"] = 100 * (FERVO_CLOSES[1][1] / FERVO_CLOSES[0][1] - 1)
    G["close_move_all"] = 100 * (FERVO_CLOSES[2][1] / FERVO_CLOSES[0][1] - 1)
    G["value_added"] = (FERVO_CLOSES[2][1] - FERVO_CLOSES[0][1]) * sum(FERVO_SHARES) / 1e6
    # the funding gap with what is known of what is spent
    G["ppe_beyond"] = FERVO_PPE - FERVO_IN_SERVICE
    G["gap_spent"] = F["cost_466_mixed"] - G["ppe_beyond"]
    G["gap_over"] = FERVO_CASH - G["gap_spent"]
    G["cash_less_commit"] = FERVO_CASH - FERVO_COMMIT
    G["pref_mult"] = (139.0 / 100.0, 122.0 / 75.0)
    # the well by line, and the two routes to dollars
    G["well_lines"] = [(n, s, k, WELL_TOTAL * s / 100.0) for n, s, k in WELL_LINES]
    G["well_shown"] = sum(s for _, s, _ in WELL_LINES)
    G["well_tools_share"] = 5.22 + 2.61
    G["cape_foot_mean"] = sum(CAPE_FOOT) / len(CAPE_FOOT)
    G["cape_well"] = tuple(G["cape_foot_mean"] * d / 1e6 for d in CAPE_DEPTH)
    G["route_wells"] = (64 * WELL_COST, 80 * WELL_COST)
    G["route_share"] = (0.4 * 396 * 5.5, 0.4 * 396 * 7.0)
    G["route_ratio"] = (G["route_share"][0] / G["route_wells"][1], G["route_share"][1] / G["route_wells"][0])
    G["well_share_of_block"] = tuple(100 * w * WELL_COST / (50 * c) for w, c in ((8, 7.0), (10, 5.5)))
    # the supplier's chain as numbers
    wells = collections.OrderedDict([
        ("as the country drilled, 2020 to September 2024", float(WELLS_YEAR_REPORT)),
        ("Google's 80 wells over %d years (assumed)" % BUILD_YEARS_ASSUMED, 80.0 / BUILD_YEARS_ASSUMED),
        ("all 211 contracted wells over %d years (assumed)" % BUILD_YEARS_ASSUMED, 211.0 / BUILD_YEARS_ASSUMED)])
    prices = collections.OrderedDict([
        ("steering and measuring tools at USD 500 an hour for 21 days", STEER_HOUR * 24 * 21),
        ("the same for 35 days", STEER_HOUR * 24 * 35),
        ("bits and bottom hole assembly at 7.83% of a USD 5 million well", G["well_tools_share"] / 100.0 * WELL_COST * 1e6),
        ("16 bits at an assumed USD 50,000 a bit", BITS_16B * BIT_ASSUMED),
        ("one logging service at USD 50,000", LOG_SERVICE)])
    G["sup_wells"], G["sup_prices"] = wells, prices
    G["sup_grid"] = [(wl, w, pl, p, sh, w * p * sh / 100.0 / 1e6) for wl, w in wells.items() for pl, p in prices.items() for sh in SHARES_ASSUMED]
    px = sorted(x[4] for x in PURCHASES)
    G["purch"] = (px[0], px[len(px) // 2], px[-1], len(px))
    G["med_a"], G["med_b"] = F["stage_all"]["Series A"][2], F["stage_all"]["Series B"][2]
    steer21 = prices["steering and measuring tools at USD 500 an hour for 21 days"]
    G["wells_for_purchase"] = G["purch"][1] * 1e6 / steer21      # wells a year whose steering line equals the median purchase price as one year's revenue
    G["motive_annual"] = 3.3 * 365.0 / 120.0                       # 2 June to 30 September 2017 is 120 days
    G["motive_multiple"] = 74.3 / G["motive_annual"]
    # the developer's chain as numbers: what a kilowatt may cost, at the rates on the pages
    be = []
    for rate in (F["loan_rate"], F["granite_rate"], 10.0):
        for years in (15, 30):
            be.append((rate, years, left * _annuity(rate, years), left * _annuity(rate, years) + ptc * _annuity(rate, 10)))
    G["breakeven_cost"] = be

    def pv_decline(d, cost, rate, years, credit):
        r = rate / 100.0
        return sum(((F["rev_kw"] * (1 - d) ** i - OM_ILLUSTRATIVE) + (ptc if (credit and i < 10) else 0)) / (1 + r) ** (i + 1) for i in range(years)) - cost
    bd = []
    for cost in (5500.0, 7000.0):
        for credit in (False, True):
            lo, hi = -0.10, 0.30
            if pv_decline(lo, cost, F["loan_rate"], 30, credit) < 0:
                bd.append((cost, credit, None))
                continue
            for _ in range(100):
                mid = (lo + hi) / 2
                if pv_decline(mid, cost, F["loan_rate"], 30, credit) > 0:
                    lo = mid
                else:
                    hi = mid
            bd.append((cost, credit, 100 * lo))
    G["breakeven_decline"] = bd
    # the unit model with a build period, and with the credit beside the loan
    bp = []
    for cost in (5500.0, 7000.0):
        for years in (15, 30):
            row = [cost, years, F["irr_lookup"][("1", years, int(cost))]]
            for b in (2, 3):
                row.append(irr([-cost / b] * b + [left] * years))
                row.append(irr([-cost / b] * b + [left + (ptc if i < 10 else 0) for i in range(years)]))
            bp.append(tuple(row))
    G["build_period"] = bp
    pay = F["pay_4300"]
    lv = []
    for cost in (5500.0, 7000.0):
        own = cost - 4300.0
        for years in (15, 30):
            flows = [-own] + [left - (pay if i < 15 else 0) + (ptc if i < 10 else 0) for i in range(years)]
            lv.append((cost, years, own, irr(flows)))
    G["lev_credit"] = lv
    G["opex_cover"] = (F["rev_kw"] - LOAN["cover"] * pay, F["rev_kw"] - pay)
    af = 4300.0 / pay
    G["debt_sized"] = (left / LOAN["cover"] * af, (0.9 * F["rev_kw"] - OM_ILLUSTRATIVE) / LOAN["cover"] * af)
    G["cover_90"] = (0.9 * F["rev_kw"] - OM_ILLUSTRATIVE) / pay
    G["ormat_cost_kw"] = F["ormat_rev_mw"] * 1000 * (1 - 0.257)
    # a developer before its first plant: its last round in wells
    lw = []
    for n in SEG:
        if SEG[n][1] != "core" or n == "Fervo Energy" or SEG[n][0] in (TOOL,):
            continue
        rs = [r for r in tier if r["company"] == n and r["year"] != "undated"]
        if not rs:
            continue
        r = max(rs, key=lambda x: x["date"])
        usd = float(r["first_tier_usd_million"])
        lw.append((n, r["date"], usd, usd / WELL_COST, usd / WELL_TOTAL))
    G["round_in_wells"] = lw
    G["memo_fx"] = [(c, s, v, rt, (v / rt if how == "divide" else v * rt), what, src) for c, s, v, rt, how, what, src in MEMO_FX]
    return F, G


CONDITIONS = [
    # kind, link, beliefs, where it stands today, the case for, the case against, the date that tells, sources
    ("supplier", "wells drilled a year", "V1",
     "21 a year in the country, 2020 to September 2024",
     "the leader's contracts are 169 to 211 wells at its design",
     "one developer is most of the count",
     "1 January 2027: the next two blocks' contract date", "S367, S14, S201, S202"),
    ("supplier", "what one well pays the line", "V5",
     "no price on a page; a federal model's defaults: USD 500 an hour for steering tools, USD 50,000 a logging service",
     "drilling is 40% or more of a project's cost by one federal page; the Department's USD 5 million a well gives 11.4% to 18.2% of a block's cost (file geothermal_2026_wells_market.csv), and the two routes are not reconciled on a page",
     "casing and cement are 58.2% of the modelled well, the lines a toolmaker sells into 10.7%",
     "the first price or order on a company's own page", "S361, S324"),
    ("supplier", "the share of wells it wins", "V2, V3",
     "one abstract says a product has been deployed in geothermal wells and names no operator, well or date; no customer in a geothermal well on a page open to us",
     "two laboratories put standard tools near 175 C, and at one site tools met more than 300 C in circulation for over 120 hours",
     "incumbents stated 210 to 260 C in 2017; the leader cools its mud, designs its own wells and names oilfield majors as suppliers",
     "the first well a driller names as run with such a product", "S361, S362, S385, S389, S364, S201"),
    ("supplier", "the exit", "V4",
     "seven purchases by two rig contractors, 2017 to 2019: USD 3.4 to 179.0 million, median 47.9",
     "both hold stakes in companies of this thesis; one sold a stake for USD 27.1 million",
     "none geothermal, none after 2019; one contractor's geothermal holdings fell from USD 23.7 million to USD 9.1 million",
     "the next purchase by a rig contractor or a service company", "S376, S377, S378, S329, S330, S331"),
    ("developer, plant running", "cost and price of a kilowatt", "D2, D3",
     "USD 7,000 a kW expected for three blocks and USD 5,500 targeted for eight; no contract price published",
     "cost a foot fell from about USD 1,050 to under USD 450 between two projects",
     "USD 5,500 is a target; the sum placed in service with the first block, which the company says is not that block's standalone cost, is far above either figure a kilowatt",
     "the report for the fourth quarter of 2026", "S14, S367, S202"),
    ("developer, plant running", "output held over the years", "D1",
     "one block running since 30 September 2026; tests of 30 and 37 days",
     "the company's account of 6,200 hours at its pilot without thermal decline",
     "a short seller claims decline at that pilot; no year of output is on a page",
     "the first full year of Cape Station's output", "S14, S323, S23"),
    ("developer, plant running", "money and wires for what is contracted", "D4, D6",
     "cash USD 1,916.5 million; supplier commitments USD 658.7 million; a conditional federal loan of up to USD 4.8 billion",
     "by our second sum the cash is USD 515.2 million over what Cape Station's 499 MW have left to cost, if all of the whole company's net plant beyond the sum placed in service is on them",
     "by our first sum it is USD 462.2 million short, if none is; 552 MW more, by our subtraction, are contracted and not begun; rights for about 300 MW of Google's 396",
     "the loan's closing, which has no date; 30 September 2027 to elect its second part", "S202, S1, S148"),
    ("developer, before its first plant", "first wells, first power, and a way out", "D5, D7",
     "a reservoir at 629 F, a first well still drilling, a pilot loop, a first storage facility",
     "four developers other than the leader raised USD 526.3 million in 2026",
     "no power yet from these designs in the United States; one listing, and a shell merger waiting since March 2026",
     "16 January 2027, the shell's deadline; first quarter of 2027, Rodatherm's first power", "S216, S220, S230, S138"),
]


def build_v4():
    F, G = v4()
    yw = G["years_whole"]
    _addcols("rounds_class", ["year_counted_whole_row", "edge_kind"], lambda r: [year_counted(r) if r["in_first_tier"] == "yes" else "", edge_kind(r["company"])],
             "Version 4: year_counted_whole_row places each counted row whole in one year (Fervo Energy's Series B in 2021 and Series C in 2022, for the first-sale dates of its Form D filings); edge_kind splits the edge in two.")

    def yrow(r):
        d = yw.get(r["year"], {"all": 0.0, "fervo": 0.0, "core": 0.0, "n": 0})
        return [round(d["all"], 1), d["n"], round(d["fervo"], 1), round(d["all"] - d["fervo"], 1), round(d["core"], 1), round(d["core"] - d["fervo"], 1),
                round(d["all"] + rep_effect_whole(r["year"]), 1)]   # version 5: the reported sums on the whole-row basis too
    _addcols("rounds_year", ["whole_row_first_tier_usd_million", "whole_row_rows", "whole_row_fervo_usd_million", "whole_row_without_fervo_usd_million",
                             "whole_row_core_usd_million", "whole_row_core_without_fervo_usd_million", "whole_row_with_the_reported_tier_usd_million"], yrow,
             "Version 4: the whole_row columns count each row whole in one year, so that the sums and the count of rows are on one basis; the older columns split Fervo Energy's Series B and C between a year and 'undated'. whole_row_with_the_reported_tier_usd_million is the reported tier on the whole-row basis, the column the page's table prints; with_the_reported_tier_usd_million stays on the older basis, and both add to the same total. Rows rounded apart: the years add to within 0.1 of the totals 2,255.9 and 1,876.0.")
    _addcols("map_segments", ["edge_kind", "failing_test"], lambda r: [edge_kind(r["company"]), EDGE_TEST.get(r["company"], "the product is outside the scope sentence" if edge_kind(r["company"]) else "")],
             "Version 4: edge_kind is 'another business' (the product is outside the scope sentence) or 'in scope, not proven' (one of the three tests fails; failing_test names it). Rows rounded apart: a company's sum is rounded on its own, so a box's companies can add to 0.1 more or less than the box's figure in geothermal_2026_map_boxes.csv.")
    _segs = read("map_segments")

    def boxnames(r):
        return ["; ".join("%s (%s)" % (x["company"], "core" if x["scope"] == "core" else "edge") for x in _segs if seg_short(x["segment"]) == r["segment"])]
    _addcols("map_boxes", ["company_names"], boxnames,
             "Version 4: company_names lists each box's companies, core or edge marked, so that the map is drawn from this file alone. Rows rounded apart: the companies' own rounded sums in geothermal_2026_map_segments.csv can add to 0.1 more or less than a box's figure here.")
    assert sum(len(r["company_names"].split("; ")) for r in read("map_boxes")) == len(SEG), "map boxes do not hold every company"
    # 6. a public funder, yes or no
    _addcols("investors_multi", ["public_funder"], lambda r: ["yes" if r["investor"] in ("US Department of Energy", "ARPA-E") else "no"],
             "Version 4: public_funder is yes for a government department or agency, no for every other name.")
    # 8. the two loan rates beside the returns
    _addcols("unit_model", ["federal_loan_rate_percent", "project_loan_rate_percent"], lambda r: [float("%.3f" % F["loan_rate"]), float("%.3f" % F["granite_rate"])],
             "Version 4: the two loan rates of the page, the same in every row, so that a figure can carry them as lines: the federal loan's rate as worked there and the rate of Fervo's one project loan once SOFR is swapped.")
    _addcols("companies_leftout", ["money_reported", "reported_source", "toolmaker_stopped_or_turned"],
             lambda r: list(LEFT_MONEY.get(r["company"], ("", ""))) + ["yes" if r["company"] in STOPPED else ""],
             "Version 4: money_reported is what a named paper reported (the reported tier); toolmaker_stopped_or_turned marks a drilling toolmaker that has stopped or turned to another trade.")
    _addcols("firstcheck_table", ["block", "founded", "edge_kind"], lambda r: [BLOCK[r["company"]], FOUNDED.get(r["company"], ""), edge_kind(r["company"])],
             "Version 4: one rule for the list (in scope; no Series B or later, no listing and no single round above USD 50 million on any page of either tier); block A is no priced round or a seed, block B a Series A or a priced round of no named series.")

    def trow(r):
        if r["kind"] == "well":
            return ["measured in a well or set as its target", ""]
        rec = {"Hephae Energy Technology": "no well, customer or run on a page open to us", "TerraFerno": "no customer, field test or price on its site",
               "400C Energy": "no customer, price or unit of sale on its page", "Ozark Integrated Circuits": "no geothermal customer or well named"}
        return ["a maker's statement of a ceiling or a design aim, not a record of service", rec.get(r["company_or_site"], "")]
    _addcols("tools_wells", ["what_the_figure_is", "field_record_on_a_page_read"], trow,
             "Version 4: a tool's figure is a ceiling or a design aim that its maker states; a well's is measured or targeted. The column rating_the_headline_reads_c is kept as version 3 wrote it; geothermal_2026_tools_ratings.csv is the fuller table.")
    write("tools_ratings", ["kind", "who", "item", "temperature_c", "as_the_page_words_it", "what_the_figure_is", "field_record_on_a_page_read", "source", "in_the_page_table"],
          [list(x) + ["no" if (x[0] == "federal ask" or x[1].startswith(("Oak Ridge", "Schlumberger", "open-hole"))) else "yes"] for x in RATINGS],
          ["Ratings and measured temperatures side by side: the level standard tools reach, what incumbents stated, what the federal test site asked for, what the toolmakers of this thesis state, and what wells have measured.",
           "A rating is its maker's statement of a ceiling; none of the startups' rows has a run in a geothermal well on a page open to us. Sources by id in geothermal_2026_sources_list.csv."])
    write("wellcost_line", ["line", "share_of_well_cost_percent", "kind_of_cost", "usd_million"], [[n, s, k, round(u, 3)] for n, s, k, u in G["well_lines"]],
          ["The cost of one modelled geothermal well by line: Sandia National Laboratories' baseline vertical well to 5,000 m, report of September 2017 [S361]. A modelled well of USD 16,402,507 and 73.5 days, not a drilled one.",
           "The lines shown are %.2f%% of the well; usd_million is the share times the total." % G["well_shown"]])
    write("tool_purchases", ["buyer", "company_bought", "what_it_made", "day", "usd_million", "note", "source"], [list(x) for x in PURCHASES],
          ["Purchases of drilling technology companies by two rig contractors, 2017 to 2019, from the buyers' annual reports. None was a geothermal company.",
           "usd_million is the sum the filing gives first (cash, total consideration, fair value of stock or initial price); the note says which."])
    write("seedlist_teams", ["team", "place", "what_it_builds", "federal_project", "usd_million", "in_the_36_companies", "round_on_a_page_read", "source"],
          [[a, b, c, d, e, "no", "none on a page read for this thesis", s] for a, b, c, d, e, s in BLOCK_C],
          ["Small companies and teams with a federal research project in high-temperature well tools and no round on a page read for this thesis. They are outside the 36 companies and in no sum.",
           "usd_million is the federal sum on the agency's page, where it gives one."])
    write("conditions_kind", ["kind_of_company", "link", "beliefs", "where_it_stands_today", "the_case_for", "the_case_against", "the_date_that_tells", "sources"],
          [list(x) for x in CONDITIONS],
          ["The conditions as numbers: for each kind of core company, the links its value hangs on, with where each stands today, the case for, the case against and the date that tells.",
           "No side is taken, nothing is forecast and no price is set. Beliefs by id from geothermal_2026_beliefs_table.csv; the sums are in geothermal_2026_conditions_sums.csv."])
    rows = []
    for wl, w, pl, p, sh, usd in G["sup_grid"]:
        rows.append(["supplier", wl, round(w, 1), pl, round(p), sh, round(usd, 2), "wells a year x USD a well x share"])
    for rate, years, a, b in G["breakeven_cost"]:
        rows.append(["developer", "cost of a kilowatt at which the present value of %d years of cash is zero" % years, "", "discount rate %.3f%%%s" % (rate, " (an assumption of ours)" if rate == 10.0 else ""), round(a), "", round(b), "without the credit in the fifth column, with the production credit for ten years in the seventh; USD per kW"])
    for cost, credit, d in G["breakeven_decline"]:
        rows.append(["developer", "yearly fall of revenue at which a kilowatt of USD %d just pays back at the loan's rate over 30 years" % cost, "", "with the production credit" if credit else "no credit", "", "", "" if d is None else round(d, 2), "per cent a year; blank means it does not pay back even with no fall"])
    for label, c, years, a, b in G["allin_irr"]:
        rows.append(["listed developer", label, "", "%d years" % years, c, "", "" if a is None else round(a, 1), "return in per cent a year without credit; with the credit %s; this is arithmetic, not a value of the shares" % ("" if b is None else "%.1f" % b)])
    for n, day, usd, w5, w16 in G["round_in_wells"]:
        rows.append(["developer before its first plant", n + ", last dated round " + day, "", "wells at USD 5 million / at USD 16.4 million a well", usd, "", round(w5, 1), "the second count %.1f" % w16])
    rows.append(["size set beside the supplier's grid", "the median Series A counted in this thesis", "", "a round", "", "", round(G["med_a"], 1), "USD million; page 8"])
    rows.append(["size set beside the supplier's grid", "the median Series B counted in this thesis", "", "a round", "", "", round(G["med_b"], 1), "USD million; page 8"])
    rows.append(["size set beside the supplier's grid", "the median of seven purchases of drilling technology companies by two rig contractors, 2017 to 2019", "", "a purchase", "", "", round(G["purch"][1], 1), "USD million"])

    def inpage(r):
        if r[0] == "supplier":
            if "35 days" in r[3]:
                return "no"
            return "yes" if (int(r[5]) == 100 or (abs(float(r[2]) - 40.0) < 0.01 and int(r[5]) in (10, 30))) else "no"
        if r[0] == "developer" and r[1].startswith("cost of a kilowatt"):
            return "yes"
        if r[0] == "developer before its first plant" and r[1].startswith("XGS"):
            return "no"
        return "prose"

    def srcof(r):
        if r[0] == "supplier":
            return "S367 (21 wells a year); S361, S365, S324 (what a well pays the line); the other wells a year and every share are assumptions of ours"
        if r[0] == "developer":
            return "geothermal_2026_unit_model.csv (the yearly cash of page 17); S14"
        if r[0] == "listed developer":
            return "S202, S106, S14"
        if r[0] == "developer before its first plant":
            return "geothermal_2026_rounds_class.csv; S324, S361"
        return "S376, S377, S378" if "purchases" in r[1] else "geothermal_2026_rounds_stage.csv"
    rows = [r + [inpage(r), srcof(r)] for r in rows]
    write("conditions_sums", ["kind_of_company", "line", "wells_a_year", "price_line_or_basis", "usd_a_well_or_usd_per_kw_or_usd_million", "share_percent", "result", "how", "in_the_page_table", "source"], rows,
          ["The sums behind the page 'the conditions as numbers'. Every wells-a-year figure but the first, every share and the 10% rate are assumptions of ours, shown at two or three values.",
           "Supplier rows: result is USD million of revenue a year. No row is a forecast or a value of any company.",
           "in_the_page_table: yes, a cell of one of the page's two tables (the supplier's grid has four price lines; the line 'the same for 35 days' is in this file only); prose, in a sentence of the page; no, in this file only. The three sizes the page sets beside the grid are the last three rows."])
    # 7. the two listed companies beside the five sales, each marked as not a sale
    rs = read("plant_sales")
    head = list(rs[0].keys())
    out = [[r[k] for k in head] + ["a sale"] for r in rs]
    out.append(["Ormat Technologies, the listed incumbent: the value of its business", "shares at the December 2026 sale's price; balance sheet of 30 September 2026", "listed; not a sale",
                round(G["ormat_ev"], 1), 1358.0, round(G["ormat_ev_mw"] * 1000), round(G["ormat_ev_ebitda"], 1),
                "megawatts operating, geothermal and solar, 4 November 2026; 495 MW of storage and a products business beside them",
                "shares plus debt less cash, worked out here: USD %.2f million a megawatt; EBITDA is the middle of its guidance for 2026" % G["ormat_ev_mw"], "S51, S3, S21",
                "a listed company's value of the business, not a sale"])
    out.append(["Fervo Energy, the listed leader: the value of its business", "shares of 23 December 2026; balance sheet of 30 September 2026", "listed; not a sale",
                round(G["fervo_ev"], 1), 1054.0, round(G["fervo_ev_kw"]), "",
                "megawatts under contract, 36 MW of them operating",
                "shares plus debt and preferred interests less cash, worked out here; no EBITDA on a page", "S202, S106, S14",
                "a listed company's value of the business, not a sale"])
    write("plant_sales", head + ["kind_of_row"], out, _notes("plant_sales") + ["Version 4 adds kind_of_row and two rows that are not sales: the value of the business of the listed incumbent and of the listed leader, each with its basis, so that the page's figure can show them beside the five rows of sales (three sales on four bases and a mixed portfolio)."])
    # the incumbent beside the developer, on enterprise value
    rs = read("ormat_fervo")
    head = list(rs[0].keys())
    out = []
    for r in rs:
        row = [r[k] for k in head]
        if r["line"].startswith("debt and project"):
            row[1] = round(G["ormat_debt"], 1)
            row[4] = "Ormat: the seven debt lines of its balance sheet of 30 September 2026, without its financing liability of USD 206.6 million [S51]; Fervo: debt drawn of USD 317.5 million and two project preferred interests carried at USD 219.5 million, 30 September 2026 [S202]; the cell is the sum of the unrounded 317.483 and 219.453, 536.936, printed 536.9, where the two printed parts would give 537.0"
        if r["line"] == "cash":
            row[1] = round(G["ormat_cash"], 1)
            row[4] = "Ormat: USD 348.0 million at 30 September 2026 plus the net proceeds of USD 592.9 million of the December sale, the figure its value of the business uses [S51, S3]; Fervo: 30 September 2026 [S202]"
        if r["line"] == "value of the business":
            row[1] = round(G["ormat_ev"], 1)
            row[4] = "shares plus debt and preferred interests less cash, worked out here; Ormat's cash here is USD 348.0 million plus the net proceeds of USD 592.9 million of the December sale [S51, S3]"
        out.append(row)
    out.append(["value of the business over a year's adjusted EBITDA", round(G["ormat_ev_ebitda"], 1), "", "times", "Ormat: middle of its guidance for 2026 [S21]; with the financing liability counted as debt, %.1f" % G["ormat_ev_ebitda_fin"]])
    out.append(["value of the business a megawatt operating", round(G["ormat_ev_mw"], 2), round(F["fervo_ev_mw_operating"], 1), "USD million a MW", "worked out here; Ormat's also holds 495 MW of storage and a products business"])
    out.append(["value of the business a kilowatt under contract", "", round(G["fervo_ev_kw"]), "USD per kW", "Fervo: over 1,054 MW contracted [S14]"])
    out.append(["value of the business if the preferred interests stand at the sums paid in", "", round(G["fervo_ev_paid"], 1), "USD million", "USD 175.0 million paid in against USD 219.5 million carried [S201, S202]"])
    write("ormat_fervo", head, out, _notes("ormat_fervo") + ["Version 4 adds Ormat's debt and value of the business, and four rows on that basis."])
    rs = read("fervo_gap")
    head = list(rs[0].keys())
    out = [[r[k] for k in head] for r in rs]
    out += [["property, plant and equipment, net, 30 September 2026", round(FERVO_PPE, 1), "S202; construction in progress is inside it"],
            ["of it placed in service for the first block", FERVO_IN_SERVICE, "S202"],
            ["the rest, if all of it is on the 466 MW under construction", round(G["ppe_beyond"], 1), "1,491.7 - 514.3; an assumption: the filing does not split it"],
            ["whole cost less that, at the mixed cost", round(G["gap_spent"], 1), "2,662.0 - 977.4"],
            ["cash over that", round(G["gap_over"], 1), "1,916.5 - 1,684.6: the other bound"],
            ["supplier commitments under binding contracts", FERVO_COMMIT, "S202"]]
    write("fervo_gap", head, out, _notes("fervo_gap") + ["Version 4 adds what the balance sheet says of what is already spent: the gap lies between the two bounds."])
    write("memo_currency", ["company", "sum_as_the_page_gives_it", "sum", "rate", "usd_million_memo", "what_the_rate_is", "source_of_the_rate", "in_a_total"],
          [[c, s, v, rt, round(u, 1), what, src, "no"] for c, s, v, rt, u, what, src in G["memo_fx"]],
          ["Sums the pages give in other currencies, turned into US dollars as a memo at the Federal Reserve's rates. None is in the floor or in any total of the thesis; from version 8 the two sums in euros stand as one row of page 13's range, beside the floor.",
           "A yearly average is used where the page gives a year and no day, and is named so."])
    # the sources file gains the new ids
    src = read("sources_list")
    head = list(src[0].keys())
    have = set(r["id"] for r in src)
    out = [[r[k] for k in head] for r in src]
    for sid in sorted(SRC, key=lambda x: int(x[1:])):
        if sid not in have:
            pub, title, addr, date, kind = SRC[sid]
            out.append([sid, pub, title, addr, date, kind] + ["2026-12-24", "the page or filing"][:max(0, len(head) - 6)])
    for rid, (paper, day, addr, rows_) in RSRC.items():
        if rid not in have:
            out.append([rid, paper, paper, addr, day, "press, reported tier"] + ["2026-12-24", "the paper's name"][:max(0, len(head) - 6)])
    write("sources_list", head, out, _notes("sources_list"))


def sums_v4():
    F, G = v4()
    L = ["", "VERSION 4"]

    def p(a, b):
        L.append("%-78s %s" % (a, b))
    p("edge in two: another business / in scope, not proven (companies)", "%d / %d" % tuple(len(v) for v in G["edge_kinds"].values()))
    p("  first tier, USD million", " / ".join("%.1f" % v for v in G["edge_usd"].values()))
    p("  with the reported tier", " / ".join("%.1f" % v for v in G["edge_rep"].values()))
    p("Fervo's share with USD 1,200 million for it: of the core, of all", "%.1f%%, %.1f%%" % (G["fervo_share_1200_core"], G["fervo_share_1200_all"]))
    for y, d in G["years_whole"].items():
        p("  year %s, each row whole: all; rows; Fervo; without Fervo; core; core without Fervo" % y, "%.1f; %d; %.1f; %.1f; %.1f; %.1f" % (d["all"], d["n"], d["fervo"], d["all"] - d["fervo"], d["core"], d["core"] - d["fervo"]))
    p("raised again: companies with no later round on the first tier", "%d (%s)" % (len(G["ra_none"]), "; ".join(G["ra_none"])))
    p("Fervo, value of the business: 5,204.2 + 317.5 + 219.5 - 1,916.5", "%.1f" % G["fervo_ev"])
    p("  with the preferred interests at the USD 175.0 million paid in", "%.1f" % G["fervo_ev_paid"])
    p("  a kilowatt under contract (1,054 MW)", "%.0f" % G["fervo_ev_kw"])
    p("Ormat, debt: " + " + ".join("%.1f" % x[1] for x in ORMAT_DEBT), "%.1f" % G["ormat_debt"])
    p("  with the financing liability 8.8 + 197.8", "%.1f" % G["ormat_debt_fin"])
    p("  cash 348.0 + net proceeds 592.9", "%.1f" % G["ormat_cash"])
    p("  value of the business: 5,784.7 + debt - cash; with the financing liability", "%.1f; %.1f" % (G["ormat_ev"], G["ormat_ev_fin"]))
    p("  over adjusted EBITDA of 645; with the financing liability; a MW of 1,358", "%.1f; %.1f; %.2f" % (G["ormat_ev_ebitda"], G["ormat_ev_ebitda_fin"], G["ormat_ev_mw"]))
    p("  debt less cash over adjusted EBITDA", "%.1f" % G["ormat_netdebt_ebitda"])
    p("all-in a kilowatt: value of the business + 5,500; + 7,000", "%.0f; %.0f" % G["allin_kw"])
    p("  with only the cost not yet on the balance sheet (1,054 MW x cost - 1,491.7)", "%.0f; %.0f" % G["allin2_kw"])
    p("  left of 631 a year as a yield on each", "; ".join("%.1f%%" % x for x in G["allin_yield"]))
    for label, c, years, a, b in G["allin_irr"]:
        p("  return, %s, %d years: no credit; with credit" % (label, years), "%s; %s" % ("negative" if a is None else "%.1f%%" % a, "negative" if b is None else "%.1f%%" % b))
    p("closes 15, 16 and 23 December 2026", "; ".join("%.2f" % x[1] for x in G["closes"]))
    p("  16.55 / 13.50 - 1; 17.64 / 13.50 - 1; (17.64 - 13.50) x 295,020,851 shares", "%.1f%%; %.1f%%; %.1f" % (G["close_move"], G["close_move_all"], G["value_added"]))
    p("funding gap: PP&E 1,491.7 - 514.3 in service", "%.1f" % G["ppe_beyond"])
    p("  2,662.0 less that; cash over it; cash less supplier commitments of 658.7", "%.1f; %.1f; %.1f" % (G["gap_spent"], G["gap_over"], G["cash_less_commit"]))
    p("  preferred interests: 139.0 / 100.0; 122.0 / 75.0", "%.2f; %.2f" % G["pref_mult"])
    p("modelled well of USD 16,402,507 by line (share, USD million)", "; ".join("%s %.2f%% %.2f" % (n, s, u) for n, s, k, u in G["well_lines"]))
    p("  lines shown; casing + cement; bits + bottom hole assembly", "%.2f%%; %.2f%%; %.2f%%" % (G["well_shown"], 38.37 + 19.86, G["well_tools_share"]))
    p("six Cape wells, mean cost a foot; x 11,211 ft; x 13,949 ft (USD million)", "%.2f; %.2f; %.2f" % ((G["cape_foot_mean"],) + G["cape_well"]))
    p("two routes: 64 and 80 wells x 5.0; 40%% of 396 MW at 5,500 and 7,000", "%.0f to %.0f; %.0f to %.0f" % (G["route_wells"] + G["route_share"]))
    p("  the second over the first, low and high", "%.1f; %.1f" % G["route_ratio"])
    p("  wells at USD 5 million as a share of a 50 MW block: 8 at 7,000; 10 at 5,500", "%.1f%%; %.1f%%" % G["well_share_of_block"])
    for pl, pr in G["sup_prices"].items():
        p("  a well pays: " + pl, "%.0f" % pr)
    for wl, w, pl, pr, sh, usd in G["sup_grid"]:
        p("  supplier: %s (%.1f) x %s x %d%%" % (wl[:40], w, pl[:44], sh), "%.2f" % usd)
    p("purchases: lowest, median, highest, count", "%.1f; %.1f; %.1f; %d" % G["purch"])
    p("  medians of the rounds counted: Series A; Series B", "%.1f; %.1f" % (G["med_a"], G["med_b"]))
    p("  wells a year at 252,000 a well that equal the median purchase as one year's revenue", "%.0f" % G["wells_for_purchase"])
    p("  MOTIVE: 3.3 x 365 / 120; 74.3 over it", "%.1f; %.1f" % (G["motive_annual"], G["motive_multiple"]))
    for rate, years, a, b in G["breakeven_cost"]:
        p("  cost of a kW that %d years of 631 pay back at %.3f%%: no credit; with credit" % (years, rate), "%.0f; %.0f" % (a, b))
    for cost, credit, d in G["breakeven_decline"]:
        p("  yearly fall of revenue that a kW of %d bears at the loan's rate, 30 years, %s" % (cost, "with credit" if credit else "no credit"), "none: it does not pay back" if d is None else "%.2f%%" % d)
    for row in G["build_period"]:
        p("  return at %d, %d years: no build period; 2 years; 2 with credit; 3 years; 3 with credit" % (row[0], row[1]), "; ".join("negative" if x is None else "%.1f%%" % x for x in row[2:]))
    for cost, years, own, v in G["lev_credit"]:
        p("  owner's money with the loan and the production credit: cost %d, %d years, own money %d" % (cost, years, own), "negative" if v is None else "%.1f%%" % v)
    p("  operating cost at which cover is 1.40; 1.00", "%.0f; %.0f" % G["opex_cover"])
    p("  debt a kW that cover 1.40 allows: at full output; at 90%% of it; cover at 90%% on 4,300", "%.0f; %.0f; %.2f" % (G["debt_sized"] + (G["cover_90"],)))
    p("  Ormat: revenue a kW x (1 - 25.7%)", "%.0f" % G["ormat_cost_kw"])
    for n, day, usd, w5, w16 in G["round_in_wells"]:
        p("  %s, last dated round %s of %.1f: wells at 5.0; at 16.4" % (n, day, usd), "%.1f; %.1f" % (w5, w16))
    for c, s, v, rt, u, what, src in G["memo_fx"]:
        p("  memo: %s, %s at %.4f" % (c, s[:44], rt), "%.1f" % u)
    print("\n".join(L))
    return G


# ================================================================ version 5 (24 December 2026)
# The scope rule run over every name, the counts that fall out of it, and the sums of the pages rebuilt for version 5.
# Sources first read for this version; each was read on 24 December 2026.
SRC.update({
    "S381": ("Critical Energy", "Critical Energy, its home page with its list of updates", "https://criticalenergy.com/", "", "company"),
    "S382": ("Exceed Geo Energy", "Exceed Geo Energy, its home page", "https://exceedgeoenergy.com/", "", "company"),
    "S383": ("Exceed Geo Energy", "Exceed Geo Energy, its page on its Infinity-Loop system", "https://exceedgeoenergy.com/innovation", "", "company"),
    "S384": ("Austin Energy", "Austin Energy explores potential game changer for geothermal energy in Texas", "https://austinenergy.com/about/news/news-releases/2024/Austin-Energy-explores-potential-game-changer-for-geothermal-energy-in-Texas", "2024-11-14", "utility"),
    "S385": ("Stanford Geothermal Workshop", "Paper by Mazama Energy's staff on drilling well NW55A-29 at Newberry, Oregon (Gonzalez and others, 2026)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2026/Gonzalez.pdf", "2026-02", "paper by a company's staff"),
    "S386": ("Stanford Geothermal Workshop", "Paper by Fervo Energy's staff on its wells in the Blue Mountain field, Nevada (Norbeck and others, 2023)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2023/Norbeck.pdf", "2023-02", "paper by a company's staff"),
    "S387": ("Stanford Geothermal Workshop", "Paper by Fervo Energy's staff on Project Cape, Utah (Fercho and others, 2024)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2024/Fercho.pdf", "2024-02", "paper by a company's staff"),
    "S388": ("Stanford Geothermal Workshop", "Paper led by GTO Technologies' staff on a frac sleeve and a wellbore tractor (Fleckenstein, Mays and others, 2026)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2026/Fleckenstein.pdf", "2026-02", "paper by a company's staff"),
    "S389": ("Stanford Geothermal Workshop", "Abstracts submitted for the workshop of 8 to 10 February 2027 (papers not yet given)", "https://pangea.stanford.edu/ERE/db/GeoConf/AllAbstracts.php", "", "abstracts"),
    "S390": ("Geothermal Data Repository (US Department of Energy)", "Eavor's report of 23 June 2023 on a trial of insulated drill pipe at Utah FORGE", "https://gdr.openei.org/files/1516/Eavor%20FORGE%20Insulated%20Drill%20Pipe%20Trial%20Results%20-%2023%20June%202023%20%28003%29.pdf", "2023-06-23", "report on a federal repository"),
    "S391": ("Eden GeoPower", "Form D of Eden GeoPower Inc., first sale 28 March 2023", "https://www.sec.gov/Archives/edgar/data/1762233/000176223323000002/xslFormDX01/primary_doc.xml", "2023-04-13", "SEC filing"),
    "S392": ("Eden GeoPower", "Form D/A of Eden GeoPower Inc., amendment filed 18 October 2023", "https://www.sec.gov/Archives/edgar/data/1762233/000176223323000004/xslFormDX01/primary_doc.xml", "2023-10-18", "SEC filing"),
    "S393": ("US Securities and Exchange Commission", "List of the filings of Eden GeoPower Inc.", "https://data.sec.gov/submissions/CIK0001762233.json", "2026-12-24", "SEC filing list"),
    "S394": ("Welltec", "Welltec, its own account of its history", "https://welltec.com/discover/who-we-are/our-story", "", "company"),
    "S395": ("DCVC, a venture firm", "DCVC's own page of 10 December 2025 on Fervo Energy's Series E", "https://www.dcvc.com/news-insights/fervo-raises-462m-to-power-the-grids-zero-carbon-future", "2025-12-10", "investor"),
    "S396": ("DCVC, a venture firm", "Fervo Energy's release of 29 February 2024 on new funding of USD 244 million, as carried on DCVC's site", "https://dcvc.com/press-releases/fervo-energy-raises-244-million-to-accelerate-deployment-of-next-generation-geothermal", "2024-02-29", "investor"),
    "S398": ("Fervo Energy", "Exhibit 99.1 of a Form 8-K of Fervo Energy: first quarter 2026 results", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026044474/exhibit991-earningsrelease.htm", "2026", "SEC filing"),
    "S399": ("US Geological Survey", "Earthquake catalogue: events of magnitude 2.5 or more within 30 km of latitude 38.506706, longitude -112.9175, 1 September to 24 December 2026", "https://earthquake.usgs.gov/fdsnws/event/1/query?format=text&starttime=2026-09-01&endtime=2026-12-24T23:59:59&latitude=38.506706&longitude=-112.9175&maxradiuskm=30&minmagnitude=2.5", "2026-12-24", "agency"),
    "S400": ("US Energy Information Administration", "Assumptions to the Annual Energy Outlook 2026: Electricity Market Module", "https://www.eia.gov/outlooks/aeo/assumptions/pdf/EMM_Assumptions.pdf", "2026", "agency"),
    "S401": ("Vistra", "Quarterly report (Form 10-Q) for 30 September 2026", "https://www.sec.gov/Archives/edgar/data/1692819/000169281926000025/vistra-20260930.htm", "2026-11", "SEC filing"),
})
RSRC["R29"] = ("ESG News", "2026-01-23", "https://esgnews.com/zanskar-raises-115-million-to-scale-ai-driven-geothermal-discovery-and-power-plant-development/", "QW1")
RSRC["R30"] = ("American Bazaar", "2026-09-18", "https://americanbazaaronline.com/2026/09/18/khosla-backed-mazama-energy-raises-135-million-488428/", "QW3")
RSRC["R31"] = ("The Watchers", "2026-11-24", "https://watchers.news/epicenter/the-small-utah-town-of-milford-has-been-rocked-by-more-than-200-earthquakes-in-two-weeks-the-largest-magnitude-3-1-seismologists-now-tie-the-swarm-to-geothermal-work-at-the-utah-forge-field-lab/", "UW1 to UW6")

# A failing test of a company on the map: test number -> (which blank, what the pages read show)
FAIL5 = {
    "TerraFerno": {1: ("no page says", "its pages give Calgary, Alberta, and no US office, project or customer"),
                   2: ("no page says", "no round on its own pages or its investor's; a paper reports a seed, reported R16")},
    "TerraWave Energy": {1: ("no page says", "no US office or project on its own pages")},
    "Ozark Integrated Circuits": {2: ("no page says", "public awards only on the pages read")},
    "Teverra": {2: ("no page says", "grants and contracts only on the pages read")},
    "400C Energy": {2: ("no page says", "a federal selection only on the pages read, its media page as read on 22 September 2026 among them")},
    "AlterG Resources": {2: ("no page says", "a federal selection only; no investor named")},
    "Birch Geothermal": {2: ("no page says", "no round on its own site; an investor's portfolio page links to it with no sum and no date, S350")},
    "Criterion Energy Partners": {3: ("fails on its date", "the one page read is of March 2022, older than four years")},
    "Endurance Energy": {2: ("not readable by us", "its own site bars automated reading; a paper reports a Series A, reported R22"),
                         3: ("not readable by us", "its own site bars automated reading")},
    "Critical Energy": {1: ("no page says", "its own pages name no office, project or customer place")},
}
# Names looked at and left out, and names on the Department of Energy's list that no earlier page of this thesis named, under the same tests.
# name, box it would stand in, product (pass, fail or -), its source, test 1, source, test 2, source, test 3, source, status where the tests do not give it
_DOE = "the Department of Energy's list of 21 projects, 21 September 2026, S217"
OFF5 = [
    ("Oriah Geothermal", EGS, "pass", "the list's words: a next-generation geothermal resource in eastern Oregon, S217", "pass", "Fort Worth, Texas, and eastern Oregon, S217; land and rights in Idaho and Oregon, S4",
     "fail", "no page says: the list and its partner's release name no round, S217, S4; no site of its own answered", "pass", "S217 (21 September 2026); S4 (7 December 2026)", ""),
    ("Exceed Geo Energy", LOOP, "pass", "a closed circuit of horizontal and vertical wells, S382, S383", "pass", "offices in Austin, Texas, S382; a pilot with Austin's utility, S384",
     "fail", "no page says: its pages name no investor and no round, S382, S383; its pages on people and projects lead to a login", "pass", "S384 (14 November 2024)", ""),
    ("Invenergy Geothermal Development", EGS, "pass", "the list's words: hybrid hydrothermal and EGS potential near Grand View, Idaho, S217", "pass", "Chicago, Illinois, and Idaho, S217",
     "fail", "no page says: the list names no round, S217; no page of the company's own was read", "pass", "S217 (21 September 2026)", ""),
    ("Canopus Drilling Solutions", TOOL, "pass", "steel shot drilling, by its own site as read for the list of names left out (nothing of it is cited, so it has no id)", "fail", "no page says: its site names no work in the United States",
     "fail", "no page says: its site names no round", "pass", "its own site, as read in December 2026", "left out: no cited page decides the tests"),
    ("DAVINCI EP", "", "fail", "the list's words: a naturally enhanced hydrothermal reservoir without stimulation, S217", "pass", "Denver, Colorado, and Brawley, California, S217", "fail", "no page says, S217", "pass", "S217", ""),
    ("GeoAlaska", "", "fail", "the list's words: a confirmation well on a volcanic island; no engineered reservoir, closed loop or new method of finding is named, S217", "pass", "Anchorage, Alaska, S217", "fail", "no page says, S217; no site answered", "pass", "S217", ""),
    ("Hexagon Energy", "", "fail", "the list's words: an exploration well, no engineered reservoir, closed loop or new method named, S217", "pass", "Charlottesville, Virginia, and Washington state, S217", "fail", "no page says, S217", "pass", "S217", ""),
    ("INTEK", "", "fail", "the list's words: two wells to confirm a resource at Pisgah Crater, California; no engineered reservoir, closed loop or new method named, S217", "pass", "Arlington, Virginia, S217", "fail", "no page says, S217", "pass", "S217", ""),
    ("LiPower Geothermal", "", "fail", "the list's words: two wells for a feasibility study of an under-explored resource in South Brawley, California, S217", "pass", "Gloucester, Massachusetts, S217", "fail", "no page says, S217", "pass", "S217", ""),
    ("San Ildefonso Services", "", "fail", "the list's words: a pre-feasibility exploratory well in New Mexico, S217", "pass", "Santa Fe, New Mexico, S217", "fail", "no page says, S217", "pass", "S217", ""),
    ("Raser Power Systems", "", "fail", "the list's words: more power from an existing plant, Thermo No. 1 in Utah, by an exploratory well, S217", "pass", "Reno, Nevada, S217", "fail", "no page says, S217", "pass", "S217", ""),
    ("University of Utah", "", "-", "not a company: a university with two projects on the list, S217", "-", "", "-", "", "-", "", "left out: not a company of its own"),
    ("Baseload Capital", "", "fail", "an investor in local developers of conventional and low-temperature projects, by its own site", "-", "", "-", "", "-", "", ""),
    ("Geothermal Strategy Partners", "", "fail", "it sells engineering and consulting by the hour, with no tool, plant or project of its own on the university's page", "pass", "a University of Utah spin-out of May 2026", "fail", "no page says: no round on the university's page", "pass", "the university's page of May 2026", ""),
    ("Celsius Energy", "", "fail", "heat and cooling for buildings, by its own site", "fail", "no page says: no US office, project or customer on its site", "-", "", "-", "", ""),
    ("Borobotics", "", "fail", "a drilling robot for ground-source heat pumps: heat for buildings, by its own site", "fail", "no page says: no work in the United States on its site", "-", "", "-", "", ""),
    ("Mantle Energy", "", "fail", "by the one paper read its product is first a way to produce more oil (reported R28); its own host does not answer and its release stands on a newswire that is not readable by us", "-", "", "-", "", "-", "", ""),
    ("EarthBridge Energy", "", "-", "not readable by us: its own site bars automated reading and no other primary page was found", "-", "", "-", "", "-", "", "not readable by us"),
    ("Brightcore Energy", "", "-", "not readable by us: its own site and the newswire that carries its releases", "-", "", "-", "", "-", "", "not readable by us"),
    ("Strada Global", "", "-", "not readable by us: its own posts stand on a host that bars automated reading", "-", "", "-", "", "-", "", "not readable by us"),
    ("HyperSciences", "", "fail", "its address now leads to a company for rocketless launch; no geothermal drilling product", "-", "", "-", "", "-", "", "left out: stopped or turned to another trade"),
    ("Particle Drilling", "", "-", "its site does not answer", "-", "", "-", "", "fail", "no page says: no primary page shows the company exists today", "left out: stopped or turned to another trade"),
    ("Foro Energy", "", "fail", "its site today is about laser tools for well decommissioning", "-", "", "-", "", "-", "", "left out: stopped or turned to another trade"),
    ("Petrolern", "", "-", "not a separate company: Teverra's former name", "-", "", "-", "", "-", "", "left out: not a company of its own"),
    ("Transitional Energy", "", "-", "not a separate company: folded into Gradient Geothermal", "-", "", "-", "", "-", "", "left out: not a company of its own"),
]
REPORT_ONLY5 = ("Endurance Energy",)
SCOPE_COLS = ["on_the_map", "test_product", "test_product_source", "test_1_work_in_the_united_states", "test_1_source", "test_2_private_round_or_offering", "test_2_source",
              "test_3_dated_page_within_four_years", "test_3_source", "status_v5", "counted_in_scope"]


def _status(prod, t1, t2, t3, forced=""):
    if forced:
        return forced
    if prod != "pass":
        return "left out: fails the product test"
    return "core" if (t1, t2, t3) == ("pass", "pass", "pass") else "in scope, not proven"


def scope_rows():
    """One row a name: the product sentence and the three tests, each pass or fail with the source that decides it, and the status that follows."""
    cards = {r["company"]: r for r in read("startups_card")}
    rc = read("rounds_class")
    out = collections.OrderedDict()
    for n, (box, sc, why) in SEG.items():
        c = cards.get(n, {})
        ids = lambda *ks: ", ".join(sorted(set(x.strip() for k in ks for x in c.get(k, "").split(",") if x.strip()), key=lambda x: int(x[1:])))
        allsrc = ids("solution_source", "status_source", "place_source", "us_work_source", "founders_source")
        fails = FAIL5.get(n, {})
        # test 2 is a private round or offering with or without a sum: a named investor's stake with no sum (a strategic investment) passes it, as it does for the core
        rounds = [r for r in rc if r["company"] == n and r["class"] in (VE, FD, SI)]
        annex = edge_kind(n) == "another business"
        dates = sorted(c.get(k, "")[:4] for k in c if k.endswith("_as_of") and c.get(k, "")[:4].isdigit())
        res = []
        for t in (1, 2, 3):
            if t in fails:
                res += ["fail", "%s: %s%s" % (fails[t][0], fails[t][1], (", " + allsrc) if allsrc else "")]
            elif t == 1:
                ok = annex is False or "US" in PLACE[n][2]
                res += ["pass" if ok else "fail", (ids("us_work_source", "place_source") or allsrc or "reported R22: no page of its own is readable by us") if ok else "no page says: " + PLACE[n][0]]
            elif t == 2:
                ok = bool(rounds)
                res += ["pass" if ok else "fail", (rounds[0]["source"] + (" (" + rounds[0]["date"] + ")" if rounds[0]["date"] else "")) if ok else "no page says: no round or offering on the pages read" + ((", " + allsrc) if allsrc else "")]
            else:
                ok = bool(dates) and int(dates[-1]) >= 2023
                res += ["pass" if ok else "fail", (ids("status_source") or allsrc) + " (" + dates[-1] + ")" if ok else "no page says: no dated page of the last four years, " + allsrc]
        if annex:
            prod, psrc = "fail", "the product is outside the scope sentence: %s%s" % (why, (", " + ids("solution_source")) if ids("solution_source") else "")
            status = "annex: another business"
        else:
            prod, psrc = "pass", ids("solution_source") or allsrc or "reported R22: no page of its own is readable by us"
            status = _status(prod, res[0], res[2], res[4])
        assert status == ("core" if sc == "core" else "annex: another business" if annex else "in scope, not proven"), (n, status, sc, res)
        if n in REPORT_ONLY5:
            # a count marked with a dagger rests on the first tier alone: a name known only by what papers reported is in no first-tier count
            status = "known by report only: in no first-tier count"
        out[n] = ["yes", prod, psrc] + res + [status, "yes" if status in ("core", "in scope, not proven") else "no"]
    for n, box, prod, psrc, t1, s1, t2, s2, t3, s3, forced in OFF5:
        assert n not in out, n
        status = _status(prod, t1, t2, t3, forced)
        out[n] = ["no", prod, psrc, t1, s1, t2, s2, t3, s3, status, "yes" if status in ("core", "in scope, not proven") else "no"]
    return out


def _sched(total, n):
    return [total / float(n)] * n


def v5():
    """Every worked figure that is new in version 5."""
    F, G = v4()
    H = collections.OrderedDict()
    sr = scope_rows()
    H["scope_rows"] = sr
    st = collections.OrderedDict()
    for n, r in sr.items():
        st.setdefault(r[9], []).append(n)
    H["status"] = st
    H["n_core"], H["n_np"] = len(st["core"]), len(st["in scope, not proven"])
    H["n_scope"] = H["n_core"] + H["n_np"]
    H["n_annex"] = len(st["annex: another business"])
    H["np_map"] = [n for n in st["in scope, not proven"] if n in SEG]
    H["np_off"] = [n for n in st["in scope, not proven"] if n not in SEG]
    H["n_card"] = H["n_core"] + len(H["np_map"])
    H["n_names"] = len(sr)
    annex = set(st["annex: another business"])
    off_box = {x[0]: x[1] for x in OFF5}
    H["box"] = collections.OrderedDict()
    for n in st["core"] + st["in scope, not proven"]:
        b = seg_short(SEG[n][0]) if n in SEG else seg_short(off_box[n])
        d = H["box"].setdefault(b, {"core": [], "np": [], "usd": 0.0, "rep": 0.0})
        d["core" if n in st["core"] else "np"].append(n)
        d["usd"] += F["by_co"].get(n, 0.0)
        d["rep"] += F["rep_co"].get(n, 0.0)
    H["rep_only"] = [n for n, r in sr.items() if r[9].startswith("known by report only")]
    H["rep_only_usd"] = sum(F["rep_co"].get(n, 0.0) for n in H["rep_only"])
    # raising again, for the companies in scope alone (the file geothermal_2026_raised_again.csv holds all 13 rows, the annex's five among them)
    in_sc = set(st["core"]) | set(st["in scope, not proven"])
    ra5 = [x for x in F["raised_again"] if x[0] in in_sc]

    def _med(v):
        v = sorted(v)
        return (v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2.0) if v else None
    H["ra5_n"] = len(ra5)
    H["ra5_gaps"] = sorted(x[3] for x in ra5 if x[3] is not None)
    H["ra5_yes"] = len(H["ra5_gaps"])
    H["ra5_median"] = _med(H["ra5_gaps"])
    # with the reported tier: GA Drilling's round of 7 March 2026 by a paper (R3), after its first of 30 March 2022
    H["ra5_ga"] = months("2022-03-30", "2026-03-07")
    ga_in = [x for x in ra5 if x[0] == "GA Drilling" and x[3] is None]
    H["ra5_yes_rep"] = H["ra5_yes"] + len(ga_in)
    H["ra5_median_rep"] = _med(H["ra5_gaps"] + [H["ra5_ga"]] * len(ga_in))
    for n in H["rep_only"]:
        # the reported column of its box holds what the papers reported of it; no count and no first-tier sum does
        H["box"][seg_short(SEG[n][0])]["rep"] += F["rep_co"].get(n, 0.0)
    # money in scope and in the annex
    rc = read("rounds_class")
    tier = [r for r in rc if r["in_first_tier"] == "yes"]
    T = lambda rs: sum(float(r["first_tier_usd_million"]) for r in rs)
    H["scope_usd"] = T([r for r in tier if r["company"] not in annex])
    H["annex_usd"] = T([r for r in tier if r["company"] in annex])
    H["np_usd"] = H["scope_usd"] - F["tier_core"]
    H["tier_rows_scope"] = len([r for r in tier if r["company"] not in annex])
    H["tier_rows_annex"] = len(tier) - H["tier_rows_scope"]
    H["rows_scope"] = len([r for r in rc if r["company"] not in annex])
    H["rows_annex"] = len(rc) - H["rows_scope"]
    H["fervo_share_scope"] = 100 * F["fervo"] / H["scope_usd"]
    H["fervo_share_1200_scope"] = 100 * 1200.0 / (H["scope_usd"] - F["fervo"] + 1200.0)
    H["rep_scope"] = sum(v for n, v in F["rep_co"].items() if n not in annex)
    H["rep_annex"] = F["rep_all"] - H["rep_scope"]
    H["rep_core"] = F["rep_core"]
    H["rep_fervo_share_scope"] = 100 * F["rep_fervo"] / H["rep_scope"]
    H["n_money_scope"] = len([n for n in SEG if n not in annex and F["by_co"][n] > 0])
    H["n_money_scope_rep"] = len([n for n in SEG if n not in annex and F["rep_co"][n] > 0])
    H["share_box"] = collections.OrderedDict((b, 100 * d["usd"] / H["scope_usd"]) for b, d in H["box"].items())
    H["tool_share_wo_fervo"] = 100 * H["box"][TOOL]["usd"] / (H["scope_usd"] - F["fervo"])
    # the years, each row whole in one year, in scope and in the annex
    yrs = collections.OrderedDict()
    blank = lambda: {"scope": 0.0, "annex": 0.0, "fervo": 0.0, "n": 0, "n_annex": 0, "nosum": 0, "nosum_annex": 0, "rep": 0.0}
    for r in tier:
        d = yrs.setdefault(year_counted(r), blank())
        usd = float(r["first_tier_usd_million"])
        if r["company"] in annex:
            d["annex"] += usd
            d["n_annex"] += 1
        else:
            d["scope"] += usd
            d["n"] += 1
            d["core"] = d.get("core", 0.0) + (usd if r["company"] in st["core"] else 0.0)
            if r["company"] == "Fervo Energy":
                d["fervo"] += usd
    for r in rc:
        if r["class"] == VE and r["usd_million"] in ("", None):
            d = yrs.setdefault(r["year"], blank())
            d["nosum_annex" if r["company"] in annex else "nosum"] += 1
    for y, d in yrs.items():
        d["rep"] = d["scope"] + sum(e[2] for e in REP_EFFECT if e[0] not in annex and ("2022" if (e[0] == "Fervo Energy" and e[1] == "undated") else e[1]) == y)
    H["years"] = collections.OrderedDict(sorted(yrs.items(), key=lambda kv: (kv[0] == "undated", kv[0])))
    wo = collections.OrderedDict((y, d["scope"] - d["fervo"]) for y, d in H["years"].items())
    H["wo"] = wo
    H["wo_range"] = (min(wo[y] for y in ("2021", "2022", "2023", "2024", "2025")), max(wo[y] for y in ("2021", "2022", "2023", "2024", "2025")))
    H["wo_x"] = wo["2026"] / wo["2025"]
    H["nosum_scope"] = sum(d["nosum"] for d in H["years"].values())
    H["nosum_annex"] = sum(d["nosum_annex"] for d in H["years"].values())
    H["rep_whole_all"] = collections.OrderedDict((y, d["all"] + rep_effect_whole(y)) for y, d in G["years_whole"].items())
    # the twelve months, in scope
    cap = [r for r in read("capital_category") if r["in_niche_total"] == "yes"]
    is_annex = lambda r: any(r["who"].startswith(n) for n in annex)
    H["cap_annex_rows"] = [(r["who"], float(r["usd_million"])) for r in cap if is_annex(r)]
    cs = [r for r in cap if not is_annex(r)]
    H["cap_total"] = sum(float(r["usd_million"]) for r in cs)
    H["cap_private"] = sum(float(r["usd_million"]) for r in cs if r["category"].startswith("private"))
    H["cap_private_n"] = len([r for r in cs if r["category"].startswith("private")])
    H["cap_debt"] = sum(float(r["usd_million"]) for r in cs if r["category"] == "project debt")
    H["cap_listed"] = sum(float(r["usd_million"]) for r in cs if r["category"] == "listed shares")
    H["cap_fervo"] = sum(float(r["usd_million"]) for r in cs if r["who"].startswith("Fervo"))
    H["cap_rep_private"] = H["cap_private"] + sum(e[2] for e in REP_EFFECT if e[1] == "2026" and e[0] not in annex)
    H["cap_loan_x"] = 4800.0 / H["cap_total"]
    # megawatts joined
    H["mw"] = collections.OrderedDict([("contracted to named buyers, Fervo", 1054.0), ("operating on 30 September 2026", 36.0), ("under construction", MW_BUILDING),
                                       ("contracted, neither operating nor under construction", 1054.0 - MW_BUILDING - 36.0), ("ready to build, the filing's count", 550.0),
                                       ("the federal loan's two parts", 400.0 + 600.0), ("Google's right to an offer, at least", 604.0), ("interconnection and transmission rights at the next project", 300.0),
                                       ("contracted to Google at that project", 396.0)])
    H["mw_beyond"] = 1054.0 - MW_BUILDING - 36.0
    # the funding gap, from the company's own statements
    p1_mw, p1 = 99.0, 99.0 * 7000 / 1000.0             # three blocks of 33 MW at about USD 7,000 per kW, S14, S38
    p2 = 2200.0                                         # Cape Station Phase II, about USD 2.2 billion through 2028, S201, S202
    H["gap5"] = collections.OrderedDict()
    H["gap5"]["phase1_cost"] = p1
    H["gap5"]["phase1_left"] = p1 - FERVO_IN_SERVICE
    H["gap5"]["phase2_cost"] = p2
    H["gap5"]["phase2_kw"] = p2 * 1e6 / 400000.0
    H["gap5"]["to_spend_a"] = p1 - FERVO_IN_SERVICE + p2
    H["gap5"]["short_a"] = H["gap5"]["to_spend_a"] - FERVO_CASH
    H["gap5"]["beyond"] = FERVO_PPE - FERVO_IN_SERVICE
    H["gap5"]["to_spend_b"] = H["gap5"]["to_spend_a"] - (FERVO_PPE - FERVO_IN_SERVICE)
    H["gap5"]["over_b"] = FERVO_CASH - H["gap5"]["to_spend_b"]
    H["gap5"]["loan_over_a"] = LOAN["p400_costs"] - H["gap5"]["short_a"]
    H["gap5"]["quarters"] = (FERVO_CASH / GUIDED_QUARTER[1], FERVO_CASH / GUIDED_QUARTER[0])
    # a kilowatt financed: flat and shaped revenue against the loan's payment
    rev, om, pay, left = F["rev_kw"], OM_ILLUSTRATIVE, F["pay_4300"], F["left_kw"]
    shaped = []
    for e in (0.0, 1.0, 2.0):
        g = 1 + e / 100.0
        r1 = rev * 15 / sum(g ** t for t in range(15))
        cov = [(r1 * g ** t - om) / pay for t in range(15)]
        first140 = next((t + 1 for t, c in enumerate(cov) if c >= LOAN["cover"]), None)
        shaped.append((e, r1, r1 * g ** 14, cov[0], cov[14], first140, (r1 - om) / LOAN["cover"] * 4300.0 / pay))
    H["shaped"] = shaped
    parts = []
    for label, mw, costs, idc in (("first part, 400 MW", 400.0, LOAN["p400_costs"], LOAN["p400_idc"]), ("second part, 600 MW", 600.0, LOAN["p600_costs"], LOAN["p600_idc"])):
        kw = costs * 1e6 / (mw * 1000)
        parts.append((label, mw, costs, idc, kw, (costs + idc) * 1e6 / (mw * 1000), 5500 - kw, 7000 - kw, 100 * kw / 5500.0, 100 * kw / 7000.0, (5500 - kw) * mw / 1000.0))
    H["loan_parts"] = parts
    H["loan_fees"] = 0.006 * 1000 + 0.001 * 3300
    H["loan_fees_pc"] = 100 * H["loan_fees"] / 4300.0
    H["guarantee_kw"] = (60.0 * 1e6 / 400000.0, 79.0 * 1e6 / 1000000.0)
    # the two project preferred interests, as yields on stated profiles (assumptions; the filings give totals and a waterfall, no dates of payment)
    pref = []
    for who, paid, owed, profiles in (("Catalyst", 100.0, 139.0, (15, 10)), ("Centaurus", 75.0, 122.0, (5, 8, 10))):
        for n in profiles:
            pref.append((who, paid, owed, n, irr([-paid] + _sched(owed, n))))
    H["pref"] = pref
    # all in, the one pair that counts no plant twice
    H["allin"] = G["allin2_kw"]
    # the supplier's arithmetic
    med, mult = G["purch"][1], G["motive_multiple"]
    H["purchase_rev"] = med / mult
    H["purchase_wells"] = H["purchase_rev"] * 1e6 / 252000.0
    H["rig_day"] = (28500.0, 33500.0, 38400.0)                                  # Sandia's model of 2017, by class of depth, S361
    H["days_lost"] = 5.0                                                        # Mazama's offset wells at Newberry, S385
    H["days_saved_usd"] = tuple(H["days_lost"] * x for x in H["rig_day"])
    H["tools_day"] = 500.0 * 24
    H["fervo_days"] = (71.0, 20.1)
    H["fervo_days_usd"] = tuple((71.0 - 20.1) * x / 1e6 for x in H["rig_day"])
    H["days_share_of_5m"] = tuple(100 * x / 5e6 for x in H["days_saved_usd"])
    # temperatures in both scales
    H["c"] = collections.OrderedDict((f, f2c(f)) for f in (250, 325, 327, 376, 444, 460, 550, 164, 149))
    return F, G, H


TOOLS_MEETS = [  # where, the rock at rest, what the tool met while drilling, what the page reports of tools, source, whose account
    ("Fervo Energy, the Blue Mountain field in northern Nevada: three wells, and the sensor in one of them, well 34-22 (2022)", "376 F (191 C) at most: the highest reading at rest on three wells of the field, not said of the one well", "never over 250 F (121 C) at the sensor about 92 ft behind the bit while well 34-22 was drilled; about 225 F (107 C) at most while drilling the lateral at about 800 gallons a minute", "no temperature-related failure of a measurement or directional tool in wells 34A-22 and 34-22", "S386", "the developer's staff"),
    ("Mazama Energy, well NW55A-29, Newberry, Oregon (October 2024 to June 2025)", "330 to 332 C near total depth", "more than 120 hours of circulating exposure above 300 C, cumulative", "no downhole motor or measurement-while-drilling failure; no maker named; rotary steerable systems left out, for temperature among other reasons", "S385", "the developer's staff"),
    ("Utah FORGE, well 16B(78)-32, a federal test well (May 2023)", "no figure at rest in the passage read", "164 F (73 C) on average at the measurement tool while drilling with a partial string (about 70%) of insulated drill pipe, and 149 F (65 C) with a full string; levelling at about 150 to 160 F; one mud chiller took the inlet from about 130 F to 110 F", "a measurement tool's battery failed under a recorded 327 F (164 C) while tripping in on an earlier run, as Eavor understands it", "S390", "a company's report on a federal repository"),
    ("Rodatherm Energy, pilot near Milford, Utah", "no page says", "over 325 F (163 C) recorded during drilling", "no page says", "S230", "the developer"),
    ("a 3,050 m well with 350 C at its end (results of 2002 that a federal laboratory cites)", "350 C", "205 C in the fluid at the bottom with conventional drill pipe; 75 C with insulated drill pipe", "not a well of this thesis: a calculation the laboratory cites", "S361", "a federal laboratory"),
    ("Project Cape, Utah, observation well Delano 1-OB", "444 F (229 C) at 9,647 ft after over a month of thermal recovery: a figure at rest", "no page says", "no page says", "S387", "the developer's staff"),
    ("Fervo Energy, vertical observation well of June 2025, 15,774 ft", "550 F (288 C), projected after full thermal equilibration: a figure at rest, and a projection", "no page says", "no page says", "S201", "the developer's prospectus"),
    ("Fervo Energy, Sawtooth 7, Cape Station (second quarter of 2026)", "460 F (238 C), worded as the resource's temperature", "no page says", "no page says", "S38", "the developer's release"),
]
TOOLMAKERS5 = [  # company, a run in a geothermal well, a named customer, a price or unit of sale, people on a filing or page, sources
    ("Hephae Energy Technology", "an abstract under its name for a workshop of February 2027 says its measurement-while-drilling system, rated for mud temperatures up to 230 C, has been deployed in next-generation geothermal wells, with no operator, well, date or temperature met; the paper is not yet given [S389]", "not readable by us: its own site", "not readable by us: its own site (the abstract calls chillers, coatings and insulated pipe expensive rental items, with no price [S389])", "Steve Krase and John Clegg, officers and directors; Torsten Kolind, Jeffrey Engelman, Tove Lilliestierna and Julia Wright, directors; 14 investors counted [S263]; founded 2020 by the first two [S241]", "S241, S263, S264, S389"),
    ("GTO Technologies", "no page says: surface tests only, in which one set of rod seals and one set of primary sleeve seals of four sets rated at 250 C withstood the test; a system integrity test was scheduled by 15 April 2026 and a sleeve for field demonstration by 15 May 2026 [S388]", "no page says", "no page says", "William Fleckenstein, a founder, and Patrick Mays, of Lakewood, Colorado [S388, S347]", "S347, S388"),
    ("Eden GeoPower", "no page says for a geothermal well in the United States; a pilot in Oman is on its own page [S247]", "no page says", "no page says", "Paris Smalls, chief executive, chairman and director; Ammar Alali, president and director; Maureen Boyce, Alejandro Sole and Roby Stancel, directors [S391, S392]; no Form D since 18 October 2023 [S393]", "S247, S391, S392, S393"),
    ("GA Drilling", "no page says: an abstract for the workshop of February 2027 reports three field-test phases in 2026 at a test centre in Stavanger, Norway, which is not a geothermal well [S389]; the files of its own site stand on a host that is not readable by us", "Petrobras, offshore, by a case study; 400C Energy at Salt Cove [S372, S243]", "no page says", "three founders by its own page, Igor Kocis, Dusan Kocis and Tomas Kristofic [S240]; an investor's page gives 2008 and adds a fourth, Ivan Kocis [S241]", "S240, S241, S243, S372, S389"),
    ("TerraFerno", "no page says", "no page says", "no page says", "founded 2024 by Iain Hollan, chief executive [S241]", "S241"),
    ("TerraWave Energy", "the page reports no run in a well: a one-metre bore through hard rock by laser alone in September 2026, and a field demonstration it calls in progress [S311]", "no page says", "no page says", "founded July 2024 by Hagay Carmi, Michael Pechatnikov and Vadim Zlotnik [S311]", "S311"),
    ("Teverra", "no page says", "the Department of Defense, by a contract [S250]; its home page carries a testimonial signed by an officer of TLS Geothermics on a review of data sets and models, which the page does not call a client [S253]", "no page says", "Hamed Soroush [S251]", "S250, S251, S253"),
    ("Ozark Integrated Circuits", "no page says", "no page says", "no page says", "A. Matt Francis, chief executive [S256]", "S256"),
    ("400C Energy", "no page says: its media page as read on 22 September 2026 names none [S262]", "other power providers, by its own account; none named [S243]", "no page says", "no page says", "S243"),
    ("Critical Energy", "not a downhole product: a first demonstration unit has generated over 50 kW in testing; no site named [S292]", "no page says", "no page says", "Spencer Jackson, founder and chief executive, 2024 [S291, S241]", "S241, S291, S292"),
]
OUTSIDE5 = [  # technology, base overnight cost USD per kW (2025 dollars), note
    ("Geothermal, a 50 MW plant, the least expensive that could be built in the Great Basin; from a supply curve of 2010", 3282, "fixed operating cost USD 167.86 per kW a year; before investment tax credits"),
    ("Combined-cycle gas, single-shaft, 627 MW", 1086, "fixed operating cost USD 16.23 per kW a year; fuel not in it"),
    ("Combined-cycle gas, multi-shaft, 1,227 MW", 1032, "fixed operating cost USD 12.69 per kW a year; fuel not in it"),
    ("Solar photovoltaic with storage", 1903, ""),
    ("Light water reactor", 7862, "total overnight cost USD 8,255; first available 2031"),
    ("Small modular reactor", 8937, "total overnight cost USD 9,831; first available 2031"),
]
QUAKES5 = [("2026-09-12", 3.13, "16 km north-east of Milford, Utah", 3.65), ("2026-11-07", 3.12, "13 km north-east of Milford, Utah", 3.5), ("2026-11-29", 3.21, "15 km north-north-east of Milford, Utah", 3.94)]
QUAKES14 = [("2026-09-03", 2.52), ("2026-09-12", 3.13), ("2026-09-15", 2.63), ("2026-10-24", 2.61), ("2026-11-02", 2.58), ("2026-11-04", 2.53), ("2026-11-07", 2.71), ("2026-11-07", 3.12), ("2026-11-07", 2.66),
            ("2026-11-08", 2.55), ("2026-11-17", 2.63), ("2026-11-19", 2.78), ("2026-11-28", 2.51), ("2026-11-29", 3.21)]   # the 14 lines of the catalogue's kept answer, S399: day and magnitude
GAPS5 = [  # company, what is missing, what a page read gives, what a paper reported, which blank
    ("Mazama Energy", "its rounds before September 2026", "its investor says it incubated the company and backs it with Gates Frontier, and names no round, series or sum [S215]", "a paper on the Series B gives no earlier round and no total (reported [R30])", "not readable by us: its own site and the trade paper"),
    ("Zanskar", "its total of equity raised", "USD 157.0 million in the first tier; an investor's page says the Series C was later enlarged and gives no sum [S237]", "USD 180 million of equity in all, USD 23.0 million above the first tier (reported [R29])", "not readable by us: its own site"),
    ("Critical Energy", "the sum and the split of its raise of June 2026", "its own page lists an investment by one named firm on 18 June 2026, with no sum and no round [S381]", "USD 22 million, by one line of a roundup (reported [R24])", "no page says"),
    ("XGS Energy", "its Series A, and the sum of its Series B", "USD 20 million and USD 13 million by headlines on an investor's page; a Series B of 2026 with no sum [S214, S212]", "a Series A of USD 20 million led by two named firms, on top of USD 9.7 million and USD 14 million earlier (reported [R7])", "not readable by us: its own site"),
]


def build_v5():
    F, G, H = v5()
    sr = H["scope_rows"]
    # the scope tests in the map file: new columns for the companies on the map, new rows for the names left out
    rows = read("map_segments", every=True)
    head = [k for k in rows[0].keys() if k not in SCOPE_COLS]
    out = [[r[k] for k in head] + sr[r["company"]] for r in rows if r.get("on_the_map", "yes") != "no"]
    for n, box, prod, psrc, t1, s1, t2, s2, t3, s3, forced in OFF5:
        blank = {k: "" for k in head}
        blank.update({"company": n, "segment": box, "scope": "", "card": "none"})
        out.append([blank[k] for k in head] + sr[n])
    note = ("Version 5: the scope sentence and the three tests run over every name, the companies on the map (on_the_map yes) and the names looked at and left out (no), each test pass or fail with the source that decides it; "
            "a failing test says 'no page says' where the pages read are silent and 'not readable by us' where the page that would say it is on a host our reader may not open. status_v5 follows from the tests, and the counts of the thesis are the counts of this column. "
            "A chart of the map draws the rows with on_the_map yes and marks status_v5.")
    note2 = ("on_the_map says whether the map of the earlier files held the name; the boxes of page 3 hold every name with counted_in_scope yes, three of them with on_the_map no (they have a row on page 14 and no card). "
             "A name known by report only is counted_in_scope no: a count rests on the first tier alone.")
    notes = _notes("map_segments")
    for x in (note, note2):
        if x not in notes:
            notes.append(x)
    write("map_segments", head + SCOPE_COLS, out, notes)
    ann = set(H["status"]["annex: another business"])
    for name in ("rounds_class", "companies_table", "rounds_company", "origins_place", "raised_again"):
        if "status_v5" not in read(name)[0]:
            _addcols(name, ["status_v5"], lambda r: [sr[r["company"]][9]], "Version 5: status_v5 is the company's status under the scope tests of geothermal_2026_map_segments.csv; the thesis counts core and 'in scope, not proven' and keeps the annex apart.")
    if "in_scope_total_v5" not in read("capital_category")[0]:
        _addcols("capital_category", ["in_scope_total_v5"], lambda r: ["yes" if (r["in_niche_total"] == "yes" and not any(r["who"].startswith(n) for n in ann)) else "no"],
                 "Version 5: in_scope_total_v5 is yes for money raised or committed, with a sum in USD on an open page, by a company in scope; a company of the annex, a commitment not closed and the incumbent's issues are outside.")
    write("scope_counts", ["what", "value", "unit", "source", "tier"],
          [["companies in scope (core and in scope, not proven); a 28th is known by report only", H["n_scope"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["of them core", H["n_core"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["of them in scope, not proven", H["n_np"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["of the in-scope companies, with a card", H["n_card"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["companies of the annex (another business), outside every count", H["n_annex"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["names looked at and left out", H["n_names"] - H["n_scope"] - H["n_annex"] - len(H["rep_only"]), "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["names put to the tests", H["n_names"], "count", "charts/geothermal_2026_map_segments.csv", "first"],
           ["private money of the companies in scope, all years", round(H["scope_usd"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
           ["of it the core companies'", round(F["tier_core"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
           ["of it Fervo Energy's", round(F["fervo"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
           ["Fervo Energy's share of it, on unrounded sums", round(H["fervo_share_scope"], 1), "per cent", "charts/geothermal_2026_rounds_class.csv", "first"],
           ["the annex, shown apart", round(H["annex_usd"], 1), "USD million", "charts/geothermal_2026_rounds_class.csv", "first"],
           ["in scope, with the reported tier", round(H["rep_scope"], 1), "USD million", "charts/geothermal_2026_rounds_reported.csv", "reported"],
           ["raised or committed in the twelve months, in scope", round(H["cap_total"], 1), "USD million", "charts/geothermal_2026_capital_category.csv", "first"],
           ["under contract to named buyers", 1054, "MW", "charts/geothermal_2026_contracts_buyers.csv", "first"],
           ["in operation at Fervo Energy on 30 September 2026", 36, "MW", "S202", "first"],
           ["geothermal units started in the United States, 2001 to 2025", 1453.2, "MW nameplate", "T1", "first"],
           ["expected cost of Fervo's first three blocks", 7000, "USD per kW", "S14", "first"],
           ["value of Fervo's shares at the close of 23 December 2026", round(F["fervo_value"], 1), "USD million", "S202, S106", "first"]],
          ["The niche in numbers for page 1 of version 5: the counts are the counts of status_v5 in geothermal_2026_map_segments.csv, and the money is the first tier of the companies in scope.",
           "tier = reported marks the one row that takes in what named papers reported."])
    write("scope_boxes", ["segment", "core", "in_scope_not_proven", "companies_in_scope", "first_tier_usd_million", "share_of_the_in_scope_first_tier_percent", "with_the_reported_tier_usd_million", "core_names", "not_proven_names", "names_outside_every_count"],
          [[b, len(d["core"]), len(d["np"]), len(d["core"]) + len(d["np"]), round(d["usd"], 1), round(100 * d["usd"] / H["scope_usd"], 1), round(d["rep"], 1), "; ".join(d["core"]), "; ".join(d["np"]),
            "; ".join(n for n in H["rep_only"] if seg_short(SEG[n][0]) == b)] for b, d in H["box"].items()] +
          [["Annex: another business (in no count and no box)", 0, 0, 0, round(H["annex_usd"], 1), "", round(H["rep_annex"], 1), "", "", "; ".join(H["status"]["annex: another business"])]],
          ["The companies in scope by box, from status_v5 of geothermal_2026_map_segments.csv. The last row is the annex, drawn apart: its names stand in names_outside_every_count and its money is in no share.",
           "with_the_reported_tier_usd_million holds what named papers reported and is not a figure of the first tier; a name known by report only stands in names_outside_every_count of its box, and only that column's reported sum holds it."])
    write("scope_year", ["year", "in_scope_first_tier_usd_million", "rows_counted", "of_which_fervo_usd_million", "without_fervo_usd_million", "venture_rounds_with_no_usd_sum", "with_the_reported_tier_usd_million", "annex_first_tier_usd_million", "annex_rows", "annex_rounds_with_no_usd_sum", "of_which_core_usd_million", "rows_of_every_class_in_scope"],
          [[y, round(d["scope"], 1), d["n"], round(d["fervo"], 1), round(d["scope"] - d["fervo"], 1), d["nosum"], round(d["rep"], 1), round(d["annex"], 1), d["n_annex"], d["nosum_annex"], round(d.get("core", 0.0), 1),
            len([r for r in read("rounds_class") if r["company"] not in ann and (r["year"] or "undated") == y])] for y, d in H["years"].items()] +
          [["all", round(H["scope_usd"], 1), H["tier_rows_scope"], round(F["fervo"], 1), round(H["scope_usd"] - F["fervo"], 1), H["nosum_scope"], round(H["rep_scope"], 1), round(H["annex_usd"], 1), H["tier_rows_annex"], H["nosum_annex"], round(F["tier_core"], 1), H["rows_scope"]]],
          ["The first tier of the companies in scope by year, each row whole in one year, with the annex apart. 2012 and 2016 each hold one venture round with no sum in USD and no money.",
           "with_the_reported_tier_usd_million is the reported tier on the same whole-row basis; it is not a figure of the first tier."])
    g = H["gap5"]
    write("fervo_funding", ["line", "value", "unit", "how"],
          [["megawatts contracted to named buyers", 1054, "MW", "S14"], ["of them operating on 30 September 2026", 36, "MW", "S202"], ["under construction", 466, "MW", "S202"],
           ["contracted, neither operating nor under construction: our subtraction, if every operating megawatt is contracted", round(H["mw_beyond"]), "MW", "1,054 - 466 - 36"],
           ["ready to build, as the filing counts it; it says their offtake is secured or in advanced negotiations", 550, "MW", "S202"],
           ["the federal loan's two parts, the megawatts by the release filed with the Form 8-K", 1000, "MW", "400 + 600, S1, S148"], ["Google's right to an offer, at least", 604, "MW", "S202"],
           ["interconnection and transmission rights at the next project, about", 300, "MW", "S202; 396 MW are contracted to Google there"],
           ["cash and equivalents, 30 September 2026", round(FERVO_CASH, 1), "USD million", "S202"],
           ["Phase I whole, three blocks of 33 MW at about USD 7,000 per kW", round(g["phase1_cost"], 1), "USD million", "99 x 7,000, S14, S38"],
           ["of it placed in service for the first block", FERVO_IN_SERVICE, "USD million", "S202, S14"],
           ["Phase I left, if nothing more is spent", round(g["phase1_left"], 1), "USD million", "693.0 - 514.3"],
           ["Phase II, the company's cumulative capital expenditure through 2028, about", g["phase2_cost"], "USD million", "S201, S202"],
           ["left to spend on Cape Station's 499 MW (99 MW of Phase I, 33 of them operating, and 400 MW of Phase II): our first sum", round(g["to_spend_a"], 1), "USD million", "178.7 + 2,200.0: if nothing has been spent beyond the sum placed in service"],
           ["cash short of it", round(g["short_a"], 1), "USD million", "our first sum less cash"],
           ["plant, net of depreciation, on the whole company's balance sheet beyond the sum placed in service", round(g["beyond"], 1), "USD million", "1,491.7 - 514.3, S202"],
           ["left to spend on the same 499 MW: our second sum", round(g["to_spend_b"], 1), "USD million", "an assumption: all of that net plant, which is the whole company's, is on these 499 MW"],
           ["cash over it", round(g["over_b"], 1), "USD million", "cash less our second sum"],
           ["federal loan, eligible costs of its first part, if it closes", LOAN["p400_costs"], "USD million", "S148"],
           ["supplier commitments under binding contracts", FERVO_COMMIT, "USD million", "S202"]],
          ["Fervo Energy's megawatts set side by side, and a sum of ours: its cash against what Cape Station's two phases together, 499 MW, have left to cost, on the company's own approximate and expected figures: about USD 7,000 per kW for the three blocks of Phase I and about USD 2.2 billion for Phase II. The 499 MW are the 466 MW under construction and the 33 MW block that operates.",
           "No page makes this sum. Our two sums differ only in how much of the net plant on the whole company's balance sheet is taken as already spent on these megawatts, which the filing does not split."])
    rows = []
    for e, r1, r15, c1, c15, yr, debt in H["shaped"]:
        rows.append(["revenue, " + ("flat: the fifteen-year average in every year" if e == 0 else "rising %g%% a year (an assumption) with the same fifteen-year total" % e), round(r1, 1), round(r15, 1), round(c1, 2), round(c15, 2), yr or "never", round(debt)])
    write("unit_financing", ["case", "revenue_year_1_usd_per_kw", "revenue_year_15_usd_per_kw", "cover_year_1_times", "cover_year_15_times", "first_year_cover_reaches_1_40", "debt_a_kw_at_cover_1_40_in_year_1_usd"], rows,
          ["One kilowatt financed, our sum: the contracted revenue of the Google contract (USD %.1f per kW a year on average over 15 years, S14) as a flat line and as two rising lines with the same fifteen-year total, against the level payment on USD 4,300 of federal debt (USD %.2f a year) after USD 160 of operating cost. What is held fixed is the fifteen-year total, not the first year's price; cover = (the year's revenue - 160) / the payment." % (rev_kw_note(F), F["pay_4300"]),
           "The 1.40 is the loan's sizing on a P90 forecast of generation for the loan's phases (S148), not a test on this revenue; the flat line is the fifteen-year average and not a first year.",
           "The escalator is an assumption of this thesis at two values: the prospectus says only that some contracts may have price escalators (S201). No contract price is published."])
    write("unit_loan", ["part", "megawatts", "eligible_costs_usd_million", "capitalised_interest_usd_million", "loan_costs_usd_per_kw", "loan_with_interest_usd_per_kw", "own_money_at_5500_usd_per_kw", "own_money_at_7000_usd_per_kw", "loan_share_at_5500_percent", "loan_share_at_7000_percent", "own_money_at_5500_usd_million"],
          [[a, b, c, d, round(e), round(f), round(g_), round(h), round(i, 1), round(j, 1), round(k, 1)] for a, b, c, d, e, f, g_, h, i, j, k in H["loan_parts"]],
          ["The federal loan's two parts a kilowatt, from the anticipated terms of the conditional commitment (S148), with the owner's own money beside each at the two costs the company states (S14).",
           "Our sum. The megawatts of each part are from the release filed as Exhibit 99.1 (S1): the Form 8-K names the parts Phase 400 and Phase 600 and gives no megawatts. That both phases cost USD 5,500 per kW, a target the company gives for the Google blocks alone, or USD 7,000, is an assumption."])
    write("unit_preferred", ["holder", "paid_in_usd_million", "owed_usd_million", "years_of_level_payment_assumed", "yield_percent"],
          [[a, b, c, n, round(y, 1)] for a, b, c, n, y in H["pref"]],
          ["The two project preferred interests of Cape Station Phase I: the sums are the prospectus's (S201); yield_percent is our example at named terms and not the interest's yield: the total paid in level yearly payments over the years shown. The prospectus says quarterly payments, an amortizing profile to 31 December 2041 and amounts subject to change; the royalty and the warrants are left out.",
           "Centaurus's waterfall names a hurdle of 12.5% a year (S202)."])
    c2f = lambda c: int(round(c * 9 / 5.0 + 32))
    NUM = [(376, 191, 250, 121, "ceiling: never over"), (c2f(332), 332, c2f(300), 300, "floor: above, for more than 120 hours"), ("", "", 164, 73, "average while drilling, partial string"), ("", "", 325, 163, "floor: over"),
           (c2f(350), 350, c2f(205), 205, "calculated, conventional pipe"), (444, 229, "", "", ""), (550, 288, "", "", ""), (460, 238, "", "", "")]
    rate = [["rating: " + r["who"] + ", " + r["item"], "", "", r["as_the_page_words_it"], r["source"], r["what_the_figure_is"], "", "", "", "", "", r["temperature_c"], "maker's rating or benchmark"]
            for r in read("tools_ratings") if r["kind"] != "well" and str(r["temperature_c"]).replace(".", "").isdigit()]
    write("tools_meets", ["where", "rock_at_rest", "at_the_tool_while_drilling", "what_the_page_reports_of_tools", "source", "whose_account",
                          "rock_at_rest_f", "rock_at_rest_c", "at_the_sensor_f", "at_the_sensor_c", "what_the_sensor_figure_is", "rating_c", "kind"],
          [list(t) + list(n) + ["", "well"] for t, n in zip(TOOLS_MEETS, NUM)] + rate,
          ["What a tool meets: the rock's temperature at rest and the temperature at the sensor while mud circulates, where a page gives each. 'no page says' means the open pages were read and are silent.",
           "The numeric columns hold one number a cell, the highest the worded cell gives, in both scales (a figure a page gives in one scale is converted here); what_the_sensor_figure_is says whether it is a ceiling, a floor or an average. Rows of kind 'maker's rating or benchmark' repeat geothermal_2026_tools_ratings.csv with rating_c, so that the figure of page 18 reads this one file; a rating is its maker's statement of a ceiling."])
    write("toolmakers_rows", ["company", "a_run_in_a_geothermal_well", "a_named_customer", "a_price_or_unit_of_sale", "people", "sources"], TOOLMAKERS5,
          ["Runs, customers, prices and people of the companies that sell tools, services or units, row by row. 'no page says': the company's own pages, its investors' and the agencies' were read and are silent; 'not readable by us': the page that would say it is on a host our reader may not open."])
    write("supplier_days", ["what", "value", "unit", "how"],
          [["a rig's daily rate, by class of depth (a federal laboratory's model of 2017)", "28,500; 33,500; 38,400", "USD a day", "S361"],
           ["days lost to two tool failures a well at the offset wells of one field", H["days_lost"], "days", "S385"],
           ["those days at the model's rig rates", "; ".join("{:,.0f}".format(x) for x in H["days_saved_usd"]), "USD a well", "5 x the daily rate"],
           ["as a share of a well of USD 5 million", "; ".join("%.1f%%" % x for x in H["days_share_of_5m"]), "", "over 5,000,000"],
           ["drilling days, first and sixth of eight wells of one developer", "71; 20.1", "days", "S365"],
           ["the days between them at the model's rig rates", "; ".join("%.2f" % x for x in H["fervo_days_usd"]), "USD million a well", "50.9 x the daily rate; the developer's own learning, not a tool's doing"],
           ["median of seven purchases of drilling technology companies", round(med_purchase(G), 1), "USD million", "S376, S377, S378"],
           ["one purchase's price over its revenue at a yearly rate", round(G["motive_multiple"], 1), "times", "74.3 / (3.3 x 365 / 120), S376"],
           ["revenue at which the median price is that multiple", round(H["purchase_rev"], 1), "USD million a year", "47.9 / 7.4: one purchase's multiple, not a rule"],
           ["wells a year that pay it at USD 252,000 a well", round(H["purchase_wells"]), "wells", "all won"],
           ["wells a year at which a year's revenue equals the median price", round(G["wells_for_purchase"]), "wells", "47.9 million / 252,000"]],
          ["A supplier paid for days saved, and a purchase set against revenue: every figure is a page's own or is worked from one; the rig rates are a model's of 2017, not a contract's."])
    write("comparables_outside", ["technology", "base_overnight_cost_usd_per_kw_2025_dollars", "note", "source"], [[a, b, c, "S400"] for a, b, c in OUTSIDE5],
          ["What other plant costs to build, by the Energy Information Administration's assumptions for its Annual Energy Outlook 2026: overnight costs with contingency, without interest, for plants that would come online in 2026."])
    big = set(d for d, m, pl, dep in QUAKES5)
    write("impair_dated", ["day", "what", "figure", "source", "tier", "in_the_page_table", "kind"],
          [[d, "earthquake, %s, depth %.2f km (the catalogue names no cause)" % (pl, dep), m, "S399", "first", "yes", "event of magnitude 3.0 or more"] for d, m, pl, dep in QUAKES5] +
          [[d, "earthquake of magnitude 2.5 or more in the same answer of the catalogue (it names no cause)", m, "S399", "first", "no", "event of magnitude 2.5 to 2.99"] for d, m in QUAKES14 if not (d in big and m >= 3.0)] +
          [["2026-09-03 to 2026-11-29", "events of magnitude 2.5 or more within 30 km of latitude 38.5067, longitude -112.9175, near Milford, Utah", 14, "S399", "first", "yes", "count"],
           ["2026-11-24", "a paper: more than 200 earthquakes of magnitude 0.2 to 3.1 near Milford over two weeks", 200, "R31", "reported", "yes", "paper"],
           ["2026-10-01", "deadline of Unit 1 of Cape Station Phase I under its contracts; damages owed after it", "", "S201", "first", "yes", "deadline"],
           ["2027-01-01", "deadline of Units 2 and 3; the buyer may end the contract six months after a deadline", "", "S201", "first", "yes", "deadline"],
           ["2027-09-30", "the federal loan: the day by which the company must elect its second part; the loan is a conditional commitment, has not closed and its closing has no date", "", "S148", "first", "yes", "loan"],
           ["2028-06-01", "deadline of Phase II", "", "S201", "first", "yes", "deadline"]],
          ["What could impair the leader's megawatts, dated: the public earthquake catalogue for the last months, the deadlines of its contracts and the one date of the federal loan. The catalogue names no cause for any event.",
           "Each of the 14 events of the catalogue's answer has its row, with its day (as the answer gives it, the day alone) and its magnitude; in_the_page_table is yes for the rows page 11 prints."])
    write("gaps_known", ["company", "what_is_missing", "what_a_page_read_gives", "what_a_paper_reported", "which_blank"], GAPS5,
          ["Known gaps, each in its tier: 'no page says' where the open pages were read and are silent, 'not readable by us' where the page that would say it is on a host our reader may not open."])


def rev_kw_note(F):
    return F["rev_kw"]


def med_purchase(G):
    return G["purch"][1]


def sums_v5():
    F, G, H = v5()
    L = ["", "VERSION 5"]

    def p(a, b):
        L.append("%-92s %s" % (a, b))
    p("names put to the tests", H["n_names"])
    for k, v in H["status"].items():
        p("  " + k, "%d: %s" % (len(v), "; ".join(v)))
    p("in scope: core + in scope, not proven", "%d + %d = %d (with a card %d)" % (H["n_core"], H["n_np"], H["n_scope"], H["n_card"]))
    p("first tier in scope: core + not proven", "%.1f + %.1f = %.1f" % (F["tier_core"], H["np_usd"], H["scope_usd"]))
    p("raising again, in scope: first dated round 2020 to 2023; a later round; median months", "%d; %d; %g (%s)" % (H["ra5_n"], H["ra5_yes"], H["ra5_median"], ", ".join(str(x) for x in H["ra5_gaps"])))
    p("  with the reported tier (GA Drilling, %d months, R3): a later round; median months" % H["ra5_ga"], "%d; %g" % (H["ra5_yes_rep"], H["ra5_median_rep"]))
    p("  the annex, apart; in scope + annex", "%.1f; %.1f" % (H["annex_usd"], H["scope_usd"] + H["annex_usd"]))
    p("  rows counted in scope / annex; all rows in scope / annex", "%d / %d; %d / %d" % (H["tier_rows_scope"], H["tier_rows_annex"], H["rows_scope"], H["rows_annex"]))
    p("  Fervo's share of the in-scope first tier; on its own stated total", "%.1f%%; %.1f%%" % (H["fervo_share_scope"], H["fervo_share_1200_scope"]))
    p("  with the reported tier: in scope; annex; Fervo's share", "%.1f; %.1f; %.1f%%" % (H["rep_scope"], H["rep_annex"], H["rep_fervo_share_scope"]))
    p("  companies in scope with a counted row; with the reported tier", "%d; %d" % (H["n_money_scope"], H["n_money_scope_rep"]))
    for b, d in H["box"].items():
        p("  box " + b, "core %d, not proven %d, USD %.1f million (%.1f%%), reported %.1f" % (len(d["core"]), len(d["np"]), d["usd"], H["share_box"][b], d["rep"]))
    p("  toolmakers' share without Fervo", "%.1f%%" % H["tool_share_wo_fervo"])
    for y, d in H["years"].items():
        p("  year " + y, "in scope %.1f in %d rows; Fervo %.1f; without %.1f; no sum %d; reported %.1f; annex %.1f in %d rows, no sum %d" % (d["scope"], d["n"], d["fervo"], d["scope"] - d["fervo"], d["nosum"], d["rep"], d["annex"], d["n_annex"], d["nosum_annex"]))
    p("  without Fervo 2021 to 2025: lowest, highest; 2026; times 2025", "%.1f, %.1f; %.1f; %.1f" % (H["wo_range"][0], H["wo_range"][1], H["wo"]["2026"], H["wo_x"]))
    p("  venture rounds with no sum: in scope; annex", "%d; %d" % (H["nosum_scope"], H["nosum_annex"]))
    p("  reported tier, whole rows, all companies: 2022; undated", "%.1f; %.1f" % (H["rep_whole_all"]["2022"], H["rep_whole_all"]["undated"]))
    p("twelve months in scope: total; private (rows); debt; listed; Fervo", "%.1f; %.1f (%d); %.1f; %.1f; %.1f" % (H["cap_total"], H["cap_private"], H["cap_private_n"], H["cap_debt"], H["cap_listed"], H["cap_fervo"]))
    p("  out with the annex", "; ".join("%s %.1f" % x for x in H["cap_annex_rows"]))
    p("  private with the reported tier; the loan over the total", "%.1f; %.2f" % (H["cap_rep_private"], H["cap_loan_x"]))
    p("megawatts: 1,054 - 466 - 36", "%.0f" % H["mw_beyond"])
    g = H["gap5"]
    p("gap: Phase I 99 x 7,000; less 514.3; Phase II; first bound; short of cash", "%.1f; %.1f; %.1f; %.1f; %.1f" % (g["phase1_cost"], g["phase1_left"], g["phase2_cost"], g["to_spend_a"], g["short_a"]))
    p("  plant beyond the first block; second bound; cash over it; loan's first part over the first shortfall", "%.1f; %.1f; %.1f; %.1f" % (g["beyond"], g["to_spend_b"], g["over_b"], g["loan_over_a"]))
    for e, r1, r15, c1, c15, yr, debt in H["shaped"]:
        p("revenue rising %g%% a year: year 1; year 15; cover year 1; year 15; first year at 1.40; debt at 1.40 in year 1" % e, "%.1f; %.1f; %.2f; %.2f; %s; %.0f" % (r1, r15, c1, c15, yr, debt))
    for x in H["loan_parts"]:
        p("loan, " + x[0] + ": costs a kW; with interest; own money at 5,500, 7,000; loan share; own money USD million", "%.0f; %.0f; %.0f, %.0f; %.1f%%, %.1f%%; %.1f" % x[4:])
    p("loan fees: 0.60% x 1,000 + 0.10% x 3,300; share of 4,300", "%.1f; %.3f%%" % (H["loan_fees"], H["loan_fees_pc"]))
    p("guarantee a kW: 60 / 400 MW; 79 / 1,000 MW", "%.0f; %.0f" % H["guarantee_kw"])
    for who, paid, owed, n, y in H["pref"]:
        p("preferred, %s: %.1f owed on %.1f paid, level over %d years" % (who, owed, paid, n), "%.1f%%" % y)
    p("all in, counting no plant twice", "%.0f; %.0f" % H["allin"])
    p("purchase: 47.9 / 7.4; wells at 252,000", "%.1f; %.1f" % (H["purchase_rev"], H["purchase_wells"]))
    p("five days at the rig rates; share of a 5 million well", "%s; %s" % ("; ".join("%.0f" % x for x in H["days_saved_usd"]), "; ".join("%.1f%%" % x for x in H["days_share_of_5m"])))
    p("50.9 days at the rig rates, USD million", "; ".join("%.2f" % x for x in H["fervo_days_usd"]))
    p("Fahrenheit to Celsius", "; ".join("%d F = %.0f C" % (f, c) for f, c in H["c"].items()))
    print("\n".join(L))
    return H


# ================================================================ version 6 (the thesis stays dated 24 December 2026)
# A range beside the floor, the counts of pages 12 and 13 on the 27 companies in scope, the cover on both debts,
# the downside rows carried through the loan, the backlog joined, and the patches that make one file say what its page says.
SRC.update({
    "S402": ("US Department of Energy, OSTI", "Fervo Energy's final technical report to the Department of Energy, dated 15 January 2025", "https://www.osti.gov/servlets/purl/2551833", "2025-01-15", "agency"),
    "S403": ("Stanford Geothermal Workshop", "Paper by Mazama Energy's staff with co-authors of Halliburton and KAPPA on the stimulation of well 55A-29 at Newberry (Grubac and others, 2026)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2026/Grubac.pdf", "2026-02", "paper"),
    "S404": ("Stanford Geothermal Workshop", "Paper by a researcher of the Cascade Institute and a consultant on drilling superhot rock (Pearce and Pink, 2025)", "https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2025/Pearce.pdf", "2025", "paper"),
    "S405": ("Bureau of Ocean Energy Management", "Report of August 2020 on high-pressure, high-temperature production in the Gulf of Mexico", "https://boem.gov/HPHT-Production-in-the-GOM", "2020-08", "agency"),
    "S406": ("Patterson-UTI Energy", "Exhibit 99.1: Patterson-UTI completes the acquisition of Ulterra Drilling Technologies", "https://www.sec.gov/Archives/edgar/data/889900/000095017023042391/pten-ex99_1.htm", "2023-08-14", "SEC filing"),
    "S407": ("Oglethorpe Power", "Third Quarter 2026 Investor Briefing, filed with the SEC", "https://www.sec.gov/Archives/edgar/data/788816/000078881626000067/oglethorpepowerq32026inv.htm", "2026-12-02", "SEC filing"),
    "S408": ("Eavor Technologies", "News outlets discussing Canada Growth Fund's inaugural investment into Eavor (the company's own post)", "https://eavor.com/blog/news-outlets-discussing-canada-growth-funds-inaugural-investment-into-eavor/", "2023-10-31", "company"),
    "S409": ("Helmerich & Payne", "H&P Continues to Invest in Fervo Energy's Next-Generation Geothermal Efforts (its own page, undated in its text)", "https://www.hpinc.com/resources/news/fervo-investment", "", "company"),
})
DESCRIBED6 = ("S402", "S403", "S404", "S405", "S406", "S408")   # the title printed is a description of ours, not the page's own title
RSRC["R32"] = ("Canary Media", "2026-08-26", "https://www.canarymedia.com/articles/geothermal/geothermal-needs-better-tools-hephae", "XW1 to XW14")
# The paper once listed here for one contract's megawatts is out: its page is not readable by us, and nothing is stated from it.
# One rule for the reported tier: where a named paper gives a company's total raised, and no filing or page of the company gives a later one, the paper's total stands for the company
PAPER_TOTALS6 = collections.OrderedDict([("Zanskar", (180.0, "R29")), ("Quaise Energy", (280.0, "R2")), ("Hephae Energy Technology", (24.7, "R4"))])
FERVO_OWN_TOTAL = 1200.0          # "approximately $1.2 billion in corporate-level capital" at 31 December 2025, S201
FERVO_LIQ_PREF = 1025.217         # aggregate liquidation preference of all series at 31 December 2025, S201 Note 9
COSO_OM6 = (60.7 - 14.0) * 1000 / 105.0   # revenue less EBITDA of 2025 over 105 MW, USD per kW a year, S7
PREF_OWED6 = 139.0 + 75.0 + 47.0        # distributions owed to the two project preferred interests of Cape Station Phase I, USD million, S201
DAY_READ6 = "2026-12"             # the month the pages were read; months since a round are counted to it
BASIS6 = {  # file -> (basis, why it is on no page), for the files an earlier version left on its own basis
    "map_boxes": "the 36 of an earlier version", "rounds_year": "the 36 of an earlier version", "rounds_company": "the 36 of an earlier version",
    "map_sensitivity": "the 36 of an earlier version", "companies_leftout": "the 36 of an earlier version", "niche_scoreboard": "the 36 of an earlier version",
    "fervo_gap": "an earlier sum, replaced by geothermal_2026_fervo_funding.csv", "investors_multi": "the 36 of an earlier version", "segments_year": "the 36 of an earlier version",
    "map_segments": "the 61 names", "sources_list": "every source id", "files_index": "every file of this folder",
}


def _patch6(name, fn, note, cols=()):
    """Rewrites one data file with cells changed by fn(row) and new columns at the right; no column is renamed, moved or removed."""
    rows = read(name, every=True)
    head = list(rows[0].keys())
    newcols = [c for c in cols if c not in head]
    out = []
    for r in rows:
        r = dict(r)
        for c in newcols:
            r[c] = ""
        fn(r)
        out.append([r[k] for k in head + newcols])
    notes = _notes(name)
    if note and note not in notes:
        notes.append(note)
    write(name, head + newcols, out, notes)


def v6():
    """Every worked figure that is new in version 6."""
    F, G, H = v5()
    K = collections.OrderedDict()
    st = H["status"]
    scope = st["core"] + st["in scope, not proven"]
    annex = set(st["annex: another business"])
    # 1 a range beside the floor: each step a row
    floor, fervo, repf = H["scope_usd"], F["fervo"], F["rep_fervo"]
    rep28 = H["rep_scope"]
    rep27 = rep28 - F["rep_co"].get("Endurance Energy", 0.0)
    add = sum(t - F["rep_co"][n] for n, (t, rid) in PAPER_TOTALS6.items())
    steps = [("the floor: the first tier, 27 companies", floor, fervo, "first"),
             ("the reported tier under one rule, 27 companies", rep27 + add, repf, "reported"),
             ("the reported tier under one rule, with the 28th company", rep28 + add, repf, "reported"),
             ("the first tier with the leader at its own total of about USD 1.2 billion", floor - fervo + FERVO_OWN_TOTAL, FERVO_OWN_TOTAL, "first, the leader's own total"),
             ("the reported tier under one rule with the leader at its own total, 27 companies", rep27 + add - repf + FERVO_OWN_TOTAL, FERVO_OWN_TOTAL, "reported, the leader's own total"),
             ("the same with the 28th company", rep28 + add - repf + FERVO_OWN_TOTAL, FERVO_OWN_TOTAL, "reported, the leader's own total")]
    K["range"] = [(a, b, c, 100 * c / b, t) for a, b, c, t in steps]
    K["rep27"], K["rep28"], K["paper_add"] = rep27, rep28, add
    K["range_total"] = (min(x[1] for x in K["range"]), max(x[1] for x in K["range"]))
    K["range_share"] = (min(x[3] for x in K["range"]), max(x[3] for x in K["range"]))
    # on the figures as printed, to one decimal: 1,200.0 - 1,012.6; 1,025.2 - 1,012.6; 1,200.0 - 1,025.2
    K["fervo_gap"] = (FERVO_OWN_TOTAL - round(fervo, 1), round(FERVO_LIQ_PREF, 1) - round(fervo, 1), FERVO_OWN_TOTAL - round(FERVO_LIQ_PREF, 1))
    # 2 the classes on the 27, the annex apart
    cls = collections.OrderedDict()
    for r in read("rounds_class"):
        side = "annex" if r["company"] in annex else "scope"
        d = cls.setdefault(r["class"], {"scope": [0, 0, 0.0], "annex": [0, 0, 0.0]})[side]
        d[0] += 1
        if r["usd_million"] not in ("", None):
            d[1] += 1
            d[2] += float(r["usd_million"])
    K["cls"] = cls
    K["cls_all"] = {s: [sum(d[s][i] for d in cls.values()) for i in range(3)] for s in ("scope", "annex")}
    # 3 the investors on the 27
    ri = [dict(r) for r in read("rounds_investor")]
    if not any(r["investor"] == "Helmerich & Payne" and r["company"] == "Fervo Energy" for r in ri):
        ri.append(HP_FERVO6)
    pub = set(r["investor"] for r in read("investors_multi") if r["public_funder"] == "yes")
    first, rep, oil_first, oil_rep = collections.OrderedDict(), collections.OrderedDict(), set(), set()
    for r in ri:
        if r["company"] not in scope:
            continue
        (first if r["tier"] == "first" else rep).setdefault(r["investor"], set()).add(r["company"])
        if r["oil_and_gas_name"] == "yes":
            (oil_first if r["tier"] == "first" else oil_rep).add(r["company"])
    K["inv_tiers"] = sorted(set(r["tier"] for r in ri))
    K["inv_first"], K["inv_rep"] = first, rep
    K["inv_multi"] = sorted([(n, sorted(cs)) for n, cs in first.items() if len(cs) >= 2], key=lambda x: (-len(x[1]), x[0]))
    K["inv_multi_private"] = [x for x in K["inv_multi"] if x[0] not in pub]
    both = collections.OrderedDict((n, set(first.get(n, set())) | set(rep.get(n, set()))) for n in list(first) + [m for m in rep if m not in first])
    K["inv_both"] = both
    K["inv_multi_rep"] = sorted([(n, sorted(cs)) for n, cs in both.items() if len(cs) >= 2], key=lambda x: (-len(x[1]), x[0]))
    K["oil"] = (len(oil_first), len(oil_first | oil_rep))
    K["doe"] = sorted(first.get("US Department of Energy", set()))
    # 4 the cover on both debts, year 1 under each price shape
    om, pay43 = OM_ILLUSTRATIVE, F["pay_4300"]
    pay48 = pay43 * 4800.0 / 4300.0
    K["pay"] = (pay43, pay48)
    K["cover2"] = [(e, r1, (r1 - om) / pay43, (r1 - om) / pay48, c15, (r1 * (1 + e / 100.0) ** 14 - om) / pay48) for e, r1, r15, c1, c15, yr, debt in H["shaped"]]
    K["debt_kw_parts"] = (1900.0 * 1e6 / 400000.0, 2900.0 * 1e6 / 600000.0, 4800.0 * 1e6 / 1000000.0)
    # 5 every downside row carried through the loan: the weakest year, what is left after the payment, the debt that 1.40 carries, the owner's return
    rev = F["rev_kw"]
    r1_2 = [x[1] for x in H["shaped"] if x[0] == 2.0][0]
    need = PREF_OWED6 * 1e6 / 99000.0 / 15.0
    K["pref_need"] = need
    cases = [("headline: flat revenue, no decline, no credit", lambda t, cost: rev - om),
             ("the price rises 2% a year with the same fifteen-year total (an assumption)", lambda t, cost: r1_2 * 1.02 ** t - om),
             ("revenue falls 2% a year (an assumption)", lambda t, cost: rev * 0.98 ** t - om),
             ("output 10% under the forecast in every year (an assumption, in place of a P90 forecast no page gives)", lambda t, cost: 0.9 * rev - om),
             ("operating cost as at Coso in 2025", lambda t, cost: rev - COSO_OM6),
             ("a quarter of the cost spent again in year 10 and paid from that year's cash (an assumption)", lambda t, cost: rev - om - (0.25 * cost if t == 9 else 0.0))]
    K["respend_years"] = 0.25 * 7000.0 / (rev - om - pay43)
    K["short_over_guarantee"] = 60.0 * 1e6 / 400000.0
    down = []
    for label, fn in cases:
        cash = [fn(t, 7000.0) for t in range(15)]
        weak = min(cash)
        debt140 = cash[0] / LOAN["cover"] * 4300.0 / pay43
        own = []
        for cost in (7000.0, 5500.0):
            own.append(irr([-(cost - 4300.0)] + [fn(t, cost) - pay43 for t in range(15)]))
        down.append((label, cash.index(weak) + 1, weak, weak / pay43, weak / pay48, weak - pay43, (weak - pay43) / need, debt140, max(0.0, 4300.0 - debt140), own[0], own[1]))
    K["down"] = down
    K["respend_alt"] = irr([-(5500.0 - 4300.0)] + [rev - om - (1750.0 if t == 9 else 0.0) - pay43 for t in range(15)])   # the same row at USD 5,500 if USD 1,750 were respent: on no page
    # 6 the smaller sums
    K["in_service_kw"] = (FERVO_IN_SERVICE * 1e6 / 33000.0, FERVO_IN_SERVICE * 1e6 / 43000.0)
    v2025 = (279995 + 13146) * 8.1716 / 1000.0
    K["fervo_2025"] = (v2025, v2025 * 1e6 / 658000.0)
    K["wo_if"] = [(x, H["wo"]["2026"] / (H["wo"]["2025"] + x)) for x in (10.0, 25.0, 50.0)]
    ms = collections.OrderedDict()
    for r in read("firstcheck_table"):
        d = r["last_round_date"]
        ms[r["company"]] = months(d, DAY_READ6) if (len(d) >= 7 and d[:4].isdigit() and d[5:7].isdigit()) else None
    ms["Criterion Energy Partners"] = months("2022-03-08", DAY_READ6)   # its one dated round, a strategic investment with no sum (rounds_class.csv)
    ms["GreenFire Energy"] = months("2022-05-03", DAY_READ6)   # the mend of version 8 (proof row 1): its last dated entry of money on a page read is the strategic investment of 3 May 2022 (S233), the treatment used for Criterion
    K["months_since"] = ms
    K["pause"] = (500000 / 38400.0, 1000000 / 28500.0, 500000 / 192000.0, 1000000 / 142500.0)
    K["gom"] = 100 * 25 / 2897.0
    K["gas"] = (3300.0 * 1e6 / 1425000.0, 2300.0 * 1e6 / 713000.0, 2700.0 * 1e6 / 713000.0)
    K["backlog"] = collections.OrderedDict([("earlier book less Phase I's 99 MW", 658 - 99), ("the two expanded contracts over Phase II's wires", 384 - 290), ("Google's megawatts over the next project's wires", 396 - 300),
                                            ("contracted and not begun, less Google's 396 MW", H["mw_beyond"] - 396), ("the earlier book's revenue behind the Phase II date, USD million", 7200.0 * (658 - 99) / 658.0)])
    K["ormat_mwh"] = 693.9 * 1e6 / 7493287.0
    return F, G, H, K


HP_FERVO6 = {"investor": "Helmerich & Payne", "company": "Fervo Energy", "date": "2022, late summer (the page is undated in its text)", "class_or_what": "venture equity", "round_usd_million": "", "lead": "no",
             "basis": "its own page", "source": "S409", "tier": "first", "oil_and_gas_name": "yes"}
PROOFS6 = [  # company, a named run, hours at circulating temperature, a price a day against the incumbent's rental, a second customer: in the seed list's order
    ("400C Energy", "no page says", "no page says", "no page says", "no page says"),
    ("Ozark Integrated Circuits", "no page says", "no page says", "no page says", "no page says"),
    ("TerraFerno", "no page says", "no page says", "no page says", "no page says"),
    ("Teverra", "no page says", "no page says", "no page says", "shown, not a well: the Department of Defense (S250)"),
    ("Critical Energy", "not a downhole product (S292)", "no page says", "no page says", "no page says"),
    ("GTO Technologies", "no page says: surface tests of seals (S388)", "no page says", "no page says", "no page says"),
    ("Eden GeoPower", "no page says in the United States; shown: a pilot in Oman (S247)", "no page says", "no page says", "no page says"),
    ("Hephae Energy Technology", "reported: at the leader's Cape Station, 'for the first time commercially' and again since, by its chief executive (R32); shown: an abstract with no operator, well or date (S389)", "not readable by us: its own site",
     "not readable by us: its own site; reported: the tools it raised money to build are to be rented; it has six tools now, plans 18 by the second quarter of 2027, and the total could reach 40 by the end of 2027, by the paper, with no rent or day rate (R32)", "reported: the paper writes that a tool 'will soon ship' to Mazama Energy (R32)"),
    ("TerraWave Energy", "no page says: a one-metre bore by laser (S311)", "no page says", "no page says", "no page says"),
    ("GA Drilling", "no page says: tests in Norway (S389)", "no page says", "no price; its page takes pre-orders (S371)", "shown, neither a geothermal well: Petrobras offshore; 400C Energy as partner (S372, S243)"),
]
IMPAIR6 = [["2027-11-20", "maturity of the Mercuria credit facility: a commitment of USD 100.0 million, USD 30.0 million of it drawn", 100.0, "S202", "first", "yes", "maturity of a loan"],
           ["2031-03-31", "maturity of the Phase I project loan: USD 287.5 million of loans drawn at SOFR plus 3.0%", 287.5, "S202", "first", "yes", "maturity of a loan"]]


def build_v6():
    F, G, H, K = v6()
    write("range_steps", ["step", "in_scope_total_usd_million", "the_leader_usd_million", "the_leaders_share_percent", "tier", "in_scope_total_unrounded_v6", "the_leader_unrounded_v6"],
          [[a, round(b, 1), round(c, 1), round(s, 1), t, "%.3f" % b, "%.3f" % c] for a, b, c, s, t in K["range"]] +
          [["memo, in no step: Eavor Technologies' round of 2023 if its dollars are Canadian (our inference from two of the company's own pages, S408 and S221)", 132.2, "", "", "memo", "", ""],
           ["memo, in no step: a paper's 'about USD 1.5 billion overall since 2017' for the leader (R27), a wider count than its filing's total of the same month", 1500.0, "", "", "memo, reported", "", ""]],
          ["A range of ours beside the floor, each step a row, so that a reader can take the step they trust. The floor is the first tier of the 27 companies in scope.",
           "The reported tier under one rule: where a named paper gives a company's total raised and no filing or page of the company gives a later one, the paper's total stands for the company (Zanskar USD 180 million, R29; Quaise Energy USD 280 million, R2; Hephae Energy Technology USD 24.7 million, R4; Endurance Energy USD 63 million, R22 and R23); elsewhere each reported round stands in place of or beside the first tier's.",
           "The leader's own total is the 'approximately $1.2 billion in corporate-level capital' of its prospectus at 31 December 2025 (S201); USD 174.8 million of it is explained by no line of the filing. No step converts a currency: no page settles one.",
           "The last two columns hold each step's sums before rounding, to three decimals. A share is worked from them and printed to one decimal: the floor's 1,012.557 / 1,897.990 is 53.349, printed 53.3, where the printed parts would give 53.4; 1,969.339 + 38.832 is 2,008.171, printed 2,008.2."])
    write("class_scope", ["class", "rows_in_scope", "with_a_sum_in_usd_in_scope", "usd_million_in_scope_as_the_pages_give_them", "rows_of_the_annex", "with_a_sum_in_usd_annex", "usd_million_annex"],
          [[c, d["scope"][0], d["scope"][1], round(d["scope"][2], 1), d["annex"][0], d["annex"][1], round(d["annex"][2], 1)] for c, d in K["cls"].items()] +
          [["all", K["cls_all"]["scope"][0], K["cls_all"]["scope"][1], "", K["cls_all"]["annex"][0], K["cls_all"]["annex"][1], ""]],
          ["The rows of geothermal_2026_rounds_class.csv by class, for the 27 companies in scope and, apart, for the annex. The sums are those the pages give, before the rules that keep a row out of the first tier; the first tier counts %d of the in-scope rows." % H["tier_rows_scope"]])
    pubs = set(r["investor"] for r in read("investors_multi") if r["public_funder"] == "yes")
    write("investors_scope", ["investor", "companies_in_scope_first_tier", "companies_in_scope_with_the_reported_tier", "which_first_tier", "added_by_report", "public_funder", "two_or_more_in_the_first_tier"],
          [[n, len(K["inv_first"].get(n, ())), len(cs), "; ".join(sorted(K["inv_first"].get(n, ()))), "; ".join(sorted(cs - set(K["inv_first"].get(n, ())))), "yes" if n in pubs else "no", "yes" if len(K["inv_first"].get(n, ())) >= 2 else "no"]
           for n, cs in sorted(K["inv_both"].items(), key=lambda x: (-len(K["inv_first"].get(x[0], ())), -len(x[1]), x[0]))],
          ["Investors and funders of the 27 companies in scope, from geothermal_2026_rounds_investor.csv: the count of page 13. A company of the annex is in no count here.",
           "companies_in_scope_with_the_reported_tier adds what named papers reported and is not a figure of the first tier."])
    write("unit_downside", ["case", "weakest_year", "cash_after_operating_cost_usd_per_kw", "cover_on_4300", "cover_on_4800", "left_after_the_payment_on_4300_usd_per_kw", "left_over_the_preferred_need", "debt_a_kw_that_1_40_carries_in_year_1", "short_of_4300_usd_per_kw", "owners_return_15_years_at_7000_percent", "owners_return_15_years_at_5500_percent"],
          [[a, y, round(w, 1), round(c43, 2), round(c48, 2), round(left, 1), round(pn, 2), round(d140), round(short), "negative" if o7 is None else round(o7, 1), "negative" if o5 is None else round(o5, 1)] for a, y, w, c43, c48, left, pn, d140, short, o7, o5 in K["down"]],
          ["One kilowatt financed, every downside row carried through the loan: our sums under stated assumptions, not a forecast. Cover is the weakest year's cash after operating cost over the level payment on USD 4,300 of debt a kW (eligible costs) and on USD 4,800 (with the capitalised interest).",
           "left_over_the_preferred_need sets what is left after the payment on USD 4,300 against USD %.0f a kW a year: the USD 261.0 million owed to the two project preferred interests of Cape Station Phase I, spread level over 99 MW and 15 years (our example; Phase I carries a commercial loan, and no page says a preferred layer may stand beside the federal loan)." % K["pref_need"],
           "short_of_4300 is what a resizing at completion would take off the debt if the engineer's forecast equalled the case's first year (an assumption); the parent's guarantee is capped at USD 150 a kW of the first part (S148).",
           "The last case spends again a quarter of the cost: USD 1,750 a kW at USD 7,000 (its weakest year, both covers, the cash left and the return at USD 7,000) and USD 1,375 at USD 5,500 (the return at USD 5,500, 5.8%)."])
    b = K["backlog"]
    write("backlog_risk", ["date", "megawatts", "what_stands_behind_the_date", "how", "source"],
          [["2026-10-01", 33, "Unit 1 of Cape Station Phase I: met on 30 September 2026", "the filing's block", "S14, S201"],
           ["2027-01-01", 66, "Units 2 and 3 of Phase I: one synchronized on 4 November 2026, one in cold commissioning; the buyer may end the contract six months after the deadline", "2 x 33", "S201, S202"],
           ["2028-06-01", int(list(b.values())[0]), "by the filing the date is Phase II's, 384 MW contracted; 559 MW or more stand behind it only if every megawatt of the earlier book outside Phase I is due no sooner (our assumption; 559 if Phase I's three 33 MW blocks, 99 MW by our product where the release says approximately 100, are all in the 658 MW of earlier contracts); damages after the date and a right to end six months later; delivery under certain of these contracts is being renegotiated toward the early 2030s", "658 - 99", "S201, S202"],
           ["2028-06-01", int(list(b.values())[1]), "megawatts of the two expanded Phase II contracts beyond the wires the prospectus gave: 384 MW contracted on about 290 MW of rights", "384 - 290", "S201"],
           ["2028, the middle", int(list(b.values())[2]), "megawatts of Google's 396 MW beyond the rights at the next project, about 300 MW", "396 - 300", "S202"],
           ["no date on a page", int(round(list(b.values())[3])), "megawatts of the earlier book neither operating nor under construction, if none of Google's 396 MW has begun (an assumption)", "552 - 396", "S14, S202"],
           ["2028-06-01", round(list(b.values())[4], 1), "USD million of the earlier book's approximately USD 7.2 billion of potential revenue backlog behind the Phase II date, if every megawatt of the earlier book outside Phase I is due no sooner and revenue is even across its megawatts (two assumptions)", "7,200 x 559 / 658", "S201"]],
          ["One line of backlog at risk, joined: our sums on the filings' figures, each assumption named. The megawatts and the buyers under renegotiation, and the dollar size of any damages: no page says."])
    write("suppliers_proofs", ["company", "a_named_run", "hours_at_circulating_temperature", "a_price_a_day_against_the_incumbents_rental", "a_second_customer"], PROOFS6,
          ["Ten suppliers against four proofs, in the order of the seed list (least private money first) and in no order of merit. A cell says 'shown' with its source for the first tier, 'reported' with the paper's id for what a named paper reported, or 'no page says'."])
    imp = read("impair_dated")
    if not any(r["day"] == "2031-03-31" for r in imp):
        head = list(imp[0].keys())
        write("impair_dated", head, [[r[k] for k in head] for r in imp] + IMPAIR6, _notes("impair_dated") + ["Version 6 adds the two maturities of the leader's debt that a filing dates."])
    d = {x[0]: x for x in K["down"]}
    c2 = {x[0]: x for x in K["cover2"]}
    write("committee_page", ["question", "number", "headline_case", "worst_case_on_a_page", "page"],
          [["what a unit costs and returns", "cost of a kilowatt, USD", "5,500 targeted for the eight blocks for Google; 7,000 expected for the first three", "15,585 placed in service for the first block, which the company says is not its standalone cost", "7"],
           ["what a unit costs and returns", "return on the whole cost over 15 years, no credit", "7.7% at USD 5,500", "4.0% at USD 7,000; -3.5% with Coso's operating cost", "8"],
           ["what a unit costs and returns", "cover of the federal loan's payment, times", "%.2f on USD 4,300 of debt and the fifteen-year average revenue" % c2[0.0][2], "%.2f on USD 4,800 in year 1 if the price rises 2%% a year" % c2[2.0][3], "8"],
           ["what could impair it", "megawatts contracted and not begun", "552, with 550 counted ready to build", "384 MW on about 290 MW of wires at Phase II, and delivery under certain contracts being renegotiated toward the early 2030s", "4, 10"],
           ["what could impair it", "cash against what Cape Station's 499 MW have left to cost, USD million", "515.2 over", "462.2 short", "7"],
           ["what could impair it", "the reservoir", "6,200 hours without thermal decline at the pilot, by the company", "a decline of 24 F a year at that pilot, claimed by a short seller", "5"],
           ["what comparables trade at", "the leader's business a kilowatt under contract, USD", "3,629", "7,713 to 9,213 with the cost still to be spent", "21"],
           ["what comparables trade at", "operating geothermal plant sold or agreed, USD a kW", "2,519 to 4,435 on four bases", "the lowest is a field its buyer means to rebuild, bought with two battery projects and leases", "9"],
           ["what comparables trade at", "the listed incumbent's business", "USD 5,839 a kW and 12.3 times a year's adjusted EBITDA", "storage and a products business are inside the same value", "9"]],
          ["The committee's page: three questions, three numbers each, the headline case and the worst case that stands on a page, each with its page. Every number is on that page with its source or its sum; none is a forecast."])
    # patches: one file says what its page says
    def cond(r):
        if r["link"] == "the share of wells it wins":
            r["where_it_stands_today"] = "reported: one supplier's chief executive says its tool ran 'for the first time commercially' at the leader's Cape Station earlier in 2026 (R32); first tier: one abstract says a product has been deployed in geothermal wells and names no operator, well or date; no price, rent or day rate on a page read, and that supplier's own site is not readable by us"
            r["the_case_for"] = "two laboratories put standard tools near 175 C, and at one site tools met more than 300 C in circulation for over 120 hours; reported: pauses to cool the mud cost roughly USD 500,000 to 1 million a well, by that chief executive (R32)"
            r["sources"] = r["sources"] + ", R32" if "R32" not in r["sources"] else r["sources"]
        if r["link"] == "the exit":
            r["the_case_for"] = "both hold stakes in companies of this thesis; one sold a stake for USD 27.1 million; since 2019 a third contractor bought a maker of drill bits (2023) and a tool rental business changed hands (2025)"
            r["the_case_against"] = "none geothermal; the seven priced purchases end in 2019; one contractor's geothermal holdings fell from USD 23.7 million to USD 9.1 million"
            r["sources"] = r["sources"] + ", S406, S332" if "S406" not in r["sources"] else r["sources"]
        if r["link"] == "first wells, first power, and a way out":
            r["the_case_against"] = "no power yet from these designs in the United States; one listing, the leader's; no second exit of a company in scope has a date on a page"
            r["the_date_that_tells"] = "first quarter of 2027, Rodatherm's first power by its own release; 2027, Mazama's power demonstration"
            r["the_case_for"] = "four companies other than the leader raised USD 526.3 million in 2026: Quaise and Mazama in the developers' box, and Zanskar, which runs one plant, and Sage from other boxes"
            r["sources"] = r["sources"].replace(", S138", "")
    _patch6("conditions_kind", cond, "Version 6: the share of wells won carries what a named paper reported of one run at the leader's site, marked reported; the exit carries two purchases since 2019; the last link rests on companies in scope alone.")

    def bel(r):
        if r["id"] == "D7":
            r["what_would_settle_it"] = "the first listing, sale or merger of a second company in scope, which no page dates; outside the niche, 16 January 2027 is the deadline of the shell that would list Controlled Thermal Resources, a company of the annex"
    _patch6("beliefs_table", bel, "Version 6: belief D7 is settled by a company in scope; the shell merger of a company of the annex is named as outside the niche.")

    def rat(r):
        if "highest temperature met downhole 444 F (229 C)" in r["as_the_page_words_it"]:
            r["item"] = "Project Cape, observation well Delano 1-OB"
            r["as_the_page_words_it"] = "444 F (229 C) at 9,647 ft after over a month of thermal recovery"
            r["what_the_figure_is"] = "the rock at rest, read in an observation well: not what a tool met"
            r["field_record_on_a_page_read"] = "no page gives a circulating temperature at Cape Station"
            r["source"] = "S387"
    _patch6("tools_ratings", rat, "Version 6: the 229 C of Project Cape is worded as page 18 words it, a reading at rest in an observation well (S387).")

    def key(r):
        if r["company"] == "Critical Energy":
            r["country"] = "no page read says"
    _patch6("companies_key", key, "Version 6: Critical Energy's country is 'no page says': its own pages and its investor's page name no office, project or customer place, which is why it fails the test of work in the United States.")

    def sale(r):
        if r["sale"].startswith("Coso"):
            r["what_the_price_buys_v6"] = "the base price of the whole purchase: the Coso complex, two battery projects and leases with potential for up to 470 MW of enhanced geothermal; the release gives no sum for the batteries or the leases"
            r["geothermal_megawatts_alone_v6"] = "no: the price also buys batteries and leases"
        elif r["sale"].startswith("Enel"):
            r["what_the_price_buys_v6"] = "about 40 MW of geothermal with 60 MW of solar and two development assets: a mixed portfolio, apart from the geothermal rows"
            r["geothermal_megawatts_alone_v6"] = "no: 60 MW of the 100 MW are solar"
        elif r["kind_of_row"] == "a sale":
            r["what_the_price_buys_v6"] = "a geothermal plant or a share of one"
            r["geothermal_megawatts_alone_v6"] = "yes"
    _patch6("plant_sales", sale, "Version 6: what_the_price_buys_v6 says what each price holds; the Coso price is the whole purchase's, and Enel's portfolio stands apart from the geothermal rows.", ("what_the_price_buys_v6", "geothermal_megawatts_alone_v6"))
    rows = read("comparables_outside")
    if not any("Oglethorpe" in r["technology"] for r in rows):
        head = list(rows[0].keys())
        g1, g2, g3 = K["gas"]
        extra = [["Combined-cycle gas, a cooperative's budget: Oglethorpe Power's two-unit plant of 1,425 MW, in service mid 2029", round(g1), "a budget of USD 3.3 billion, not an overnight cost; our division", "S407"],
                 ["Combined-cycle gas, the same cooperative's further plant of 713 MW, in service 2033", "%d to %d" % (round(g2), round(g3)), "a preliminary cost-estimate range of USD 2.3 to 2.7 billion, not an overnight cost; our division", "S407"]]
        write("comparables_outside", head, [[r[k] for k in head] for r in rows] + extra, _notes("comparables_outside") + ["Version 6 adds two rows that are not the EIA's assumptions: a cooperative's budgets for combined-cycle plant, divided by its megawatts here."])

    def tool(r):
        if r["company"] == "Hephae Energy Technology":
            r["reported_v6"] = "reported (R32, a paper of 26 August 2026): its chief executive says its tool was deployed 'for the first time commercially' at Fervo's Cape Station earlier in 2026 and used there again since; the paper writes that the company 'will soon ship' a tool to Mazama Energy, that it had six tools and plans 18 by the second quarter of 2027, and that it raised money 'to build more tools to rent to geothermal developers'; no rent or day rate is given; Fervo declined to comment to the paper"
    _patch6("toolmakers_rows", tool, "Version 6: reported_v6 holds what a named paper reported of runs, customers and the unit of sale; it is not a figure or a fact of the first tier.", ("reported_v6",))

    def fc(r):
        m = K["months_since"].get(r["company"])
        r["months_since_last_round_to_december_2026_v6"] = "" if m is None else m
    _patch6("firstcheck_table", fc, "Version 6: months_since_last_round_to_december_2026_v6 counts calendar months from the last round dated to a month on an open page to December 2026; blank where no round or no month is on a page. A fact of the calendar, no forecast of a raise.", ("months_since_last_round_to_december_2026_v6",))
    ri = read("rounds_investor")
    if not any(r["investor"] == "Helmerich & Payne" and r["company"] == "Fervo Energy" for r in ri):
        head = list(ri[0].keys())
        write("rounds_investor", head, [[r[k] for k in head] for r in ri] + [[HP_FERVO6[k] for k in head]], _notes("rounds_investor") + ["Version 6 adds one row: Helmerich & Payne's own page says it was among the existing investors in Fervo Energy's round of USD 138 million (S409)."])

    def gap(r):
        if r["company"] == "Mazama Energy":
            r["what_a_page_read_gives"] = r["what_a_page_read_gives"] + "; its release of 17 September 2026 calls two investors' part a repeat investment and names no earlier round, sum or total [S216]"
        if r["company"] == "Critical Energy":
            r["what_a_page_read_gives"] = r["what_a_page_read_gives"] + "; its investor's page names a general partner and the chief executive and gives no sum, round, date or place"
    if "repeat investment" not in open(os.path.join(CH, P + "gaps_known.csv"), encoding="utf-8").read():
        _patch6("gaps_known", gap, "")

    def stack(r):
        if r["item"].startswith("Catalyst,"):
            r["item"] = r["item"].replace("Catalyst,", "Catalyst (Granite Energy InvestCo, LLC, by the prospectus; no page says who owns it),", 1)
    _patch6("fervo_stack", stack, "Version 6: 'Catalyst' is the prospectus's short name for Granite Energy InvestCo, LLC.")
    # the sources file: each page's real title, its own date and the day read, in columns of their own
    tp = os.path.join(HERE, "..", "store", "source_titles_p6.csv")
    titles = {}
    if os.path.exists(tp):
        with open(tp, encoding="utf-8", newline="") as f:
            lines = [l for l in f.readlines() if not l.startswith("#")]
        for r in csv.DictReader(lines):
            titles[r["id"]] = (r.get("title_real", ""), r.get("date_page", ""), r.get("date_read", ""))

    def srcrow(r):
        t = titles.get(r["id"], ("", "", ""))
        r["title_on_the_page_v6"], r["page_date_v6"], r["day_read_v6"] = t
        if r["id"] in DESCRIBED6 and "title_from" in r:
            r["title_from"] = "a description of ours: the page's own title was not kept"
        if r["id"] == "R32" and "title" in r:
            r["title"] = "a paper of the reported tier; checked rows XW1 to XW14"
    _patch6("sources_list", srcrow, "Version 6: title_on_the_page_v6, page_date_v6 and day_read_v6 hold, for the sources whose kept copy was read again, the page's real title, the page's own date (never a day of reading) and the day it was read; blank where the kept copy shows none.", ("title_on_the_page_v6", "page_date_v6", "day_read_v6"))
    # the index of the folder: every file with its page and its basis
    thesis = os.path.join(HERE, "geothermal_thesis_v6.md")
    pages = {}
    if os.path.exists(thesis):
        body = open(thesis, encoding="utf-8").read().split("## References")[0]
        chunks = body.split("\n## Page ")[1:]
        for ch in chunks:
            n = ch.split(".", 1)[0]
            for fn in set(x for x in ch.replace("`", " ").replace("/", " ").split() if x.startswith(P) and ".csv" in x):
                pages.setdefault(fn.split(".csv")[0] + ".csv", []).append(n)
    idx = []
    names = sorted(set([f for f in os.listdir(CH) if f.endswith(".csv")] + [P + "files_index.csv"]))
    for fn in names:
        key_ = fn[len(P):-4]
        on = pages.get(fn, [])
        basis = BASIS6.get(key_, "the 27 companies in scope, or a table that counts no companies" if on else "on no page: its basis was not examined again for this version")
        used = ("used on page " + ", ".join(on)) if on else ("earlier basis, on no page" if "earlier" in basis or "36" in basis else "on no page: kept for the files")
        idx.append([fn, ", ".join(on), basis, used])
    write("files_index", ["file", "page", "basis", "used"], idx,
          ["Every file of this folder with the page of the thesis that names it, its basis (the 27 companies in scope; the 61 names put to the tests; the 36 of an earlier version) and whether a page uses it. A file on an earlier basis is kept and not renamed; lift no count from it."])


SRC.update({
    "S410": ("Fervo Energy", "Form 144 of 1 December 2026, a notice of proposed sale for Timothy Michael Latimer (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000195917326008478/xsl144X01/primary_doc.xml", "2026-12-01", "SEC filing"),
    "S411": ("Fervo Energy", "Form 144 of 3 December 2026, a notice of proposed sale for Jack Hunter Norbeck (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000195917326008572/xsl144X01/primary_doc.xml", "2026-12-03", "SEC filing"),
    "S412": ("Fervo Energy", "Form 144 of 15 December 2026, a notice of proposed sale for Christian Gradl (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000195917326008818/xsl144X01/primary_doc.xml", "2026-12-15", "SEC filing"),
    "S413": ("Fervo Energy", "Form 144 of 22 December 2026, a second notice of proposed sale for Christian Gradl (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000195917326008961/xsl144X01/primary_doc.xml", "2026-12-22", "SEC filing"),
    "S414": ("Fervo Energy", "Form 4 on the sales of 1 December 2026 (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000149315226055307/xslF345X06/ownership.xml", "2026-12", "SEC filing"),
    "S415": ("US Securities and Exchange Commission", "Staff comment letter of 27 January 2026 on Fervo Energy's draft registration statement (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000000000026001008/filename1.pdf", "2026-01-27", "SEC filing"),
    "S416": ("Fervo Energy", "Reply of 13 February 2026 to the staff's comment letter (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000162827926000193/filename1.htm", "2026-02-13", "SEC filing"),
})
KINDS6 = {  # kind of supplier, by its first word -> (what a well pays the line, what closes the window): the two columns of page 18's table that the file lacked
    "measurement": ("steering and measurement tools at USD 500 an hour, USD 252,000 over 21 days, a length of ours; one logging service USD 50,000 (S361)", "cooling: at one field the sensor never read over 250 F, where the hottest of three wells was 376 F at rest"),
    "completion": ("no line of the model is a sleeve or a packer; casing and cement, bought from mills and service majors, are 58.2% of the modelled well (S361)", "the developer's own work: the well design is the leader's own"),
    "stimulation": ("no line of the drilling model; the same laboratory's report of 2017 passes on a baseline of USD 1,250,000 a well and says very few data detail such costs (S361)", "the developer's own work: its design, pumped by an oilfield major"),
    "drilling": ("bits and the bottom hole assembly, 7.83% of a well: USD 391,500 at USD 5 million a well; a day of rig USD 28,500 to 38,400 (S361)", "the developer's own work: 71 days for its first well and 20.1 for its sixth, by a federal laboratory's table, on contractors' rigs (S365)"),
    "surface": ("not a line of a well; no page says what a unit costs", "neither: the leader holds binding contracts for 500 MW of turbines with two majors"),
    "exploration": ("not a line of a well; no page says what a prospect sells for", "neither: no page says the leader buys prospects"),
}


def build_v6c():
    """After the proof: the two columns of page 18's table of kinds that the file lacked, so that the page prints the file whole."""
    def kind(r):
        k = r["kind_of_supplier"].split()[0].strip(":,").lower()
        r["what_a_well_pays_the_line_v6"], r["what_closes_the_window_v6"] = KINDS6[k]
    _patch6("supplier_kinds", kind, "After the proof: what_a_well_pays_the_line_v6 and what_closes_the_window_v6 are the two columns of page 18's table that this file lacked.", ("what_a_well_pays_the_line_v6", "what_closes_the_window_v6"))


def build_v6b():
    """After the proof: what a figure or a page needs of its file. Columns and rows are added; no column is renamed or removed."""
    import re
    F, G, H, K = v6()
    c2 = {x[0]: x for x in K["cover2"]}

    def fin(r):
        e = 0.0 if "flat" in r["case"] else (1.0 if "1%" in r["case"] else 2.0)
        r["cover_year_1_on_usd_4800_of_debt_times"] = "%.2f" % c2[e][3]
    _patch6("unit_financing", fin, "After the proof: cover_year_1_on_usd_4800_of_debt_times is the first year's cash over the level payment on USD 4,800 of debt a kilowatt, the loan with its capitalised interest.", ("cover_year_1_on_usd_4800_of_debt_times",))

    def loan(r):
        r["loan_part_over_its_megawatts_usd_per_kw_v6"] = "%.0f" % (K["debt_kw_parts"][0] if r["part"].startswith("first") else K["debt_kw_parts"][1])
    _patch6("unit_loan", loan, "After the proof: loan_part_over_its_megawatts_usd_per_kw_v6 is page 8's pair, each part of the commitment (USD 1.9 and 2.9 billion) over its megawatts; loan_with_interest_usd_per_kw adds the eligible costs and the interest, both rounded by the filing (1,908 and 2,895), and is on no page.", ("loan_part_over_its_megawatts_usd_per_kw_v6",))
    rows = read("scope_counts")
    head = list(rows[0].keys())
    if not any(r["what"].startswith("range of ours") for r in rows):
        extra = [["in scope, with the reported tier, the 27 companies alone", round(K["rep27"], 1), "USD million", "charts/geothermal_2026_rounds_reported.csv", "reported"],
                 ["range of ours beside the floor: in scope, the highest step", round(K["range_total"][1], 1), "USD million", "charts/geothermal_2026_range_steps.csv", "reported"],
                 ["range of ours beside the floor: the leader's share, the lowest step", round(K["range_share"][0], 1), "per cent", "charts/geothermal_2026_range_steps.csv", "reported"],
                 ["range of ours beside the floor: the leader's share, the highest step", round(K["range_share"][1], 1), "per cent", "charts/geothermal_2026_range_steps.csv", "first, the leader's own total"]]
        for r in rows:
            if r["what"] == "in scope, with the reported tier":
                r["what"] = "in scope, with the reported tier and the 28th company"
        write("scope_counts", head, [[r[k] for k in head] for r in rows] + extra, _notes("scope_counts") + ["After the proof: every sum of private money in this file is a floor; the last three rows are the range of ours beside the floor (page 12), and megawatts under contract are the first tier's: Fervo's 1,054, without the 100 MW that Amazon says it is working with NV Energy to add from Zanskar, which page 10's sum of 1,154 holds."])
    # the investors of the 27: sources, reported ids and what a name is
    ri = [dict(r) for r in read("rounds_investor")]
    sc = set(H["status"]["core"] + H["status"]["in scope, not proven"])
    srcs, reps = {}, {}
    for r in ri:
        if r["company"] in sc:
            d = srcs if r["tier"] == "first" else reps
            for s_ in [x.strip() for x in r.get("source", "").replace(";", ",").split(",") if x.strip() and x.strip() != "S262"]:
                d.setdefault(r["investor"], set()).add(s_)

    def inv(r):
        key_ = lambda x: (x[0], int(x[1:]) if x[1:].isdigit() else 0)
        r["sources"] = ", ".join(sorted(srcs.get(r["investor"], ()), key=key_))
        r["reported_sources"] = ", ".join(sorted(reps.get(r["investor"], ()), key=key_))
        r["what_the_name_is_v6"] = "a drilling contractor" if r["investor"] in ("Nabors Industries", "Helmerich & Payne", "Patterson-UTI") else ("a public funder" if r["public_funder"] == "yes" else "")
    _patch6("investors_scope", inv, "After the proof: sources and reported_sources hold the ids of the rows of geothermal_2026_rounds_investor.csv behind each count; what_the_name_is_v6 marks the drilling contractors.", ("sources", "reported_sources", "what_the_name_is_v6"))
    # page 9's figure reads this file: the new gas plant beside the sales, marked as no sale
    rows = read("plant_sales")
    head = list(rows[0].keys())
    if not any("gas" in r["sale"] for r in rows):
        def blank(**kw):
            d = dict((k, "") for k in head)
            d.update(kw)
            return [d[k] for k in head]
        g1 = K["gas"][0]
        extra = [blank(sale="A new combined-cycle gas plant, by the EIA's assumptions: USD 1,032 to 1,086 per kW", when="outlook of 2026", status="not a sale: a cost to build", usd_per_kw="1032 to 1086", note="base overnight cost in 2025 dollars; fuel not in it", source="S400",
                       kind_of_row="not a sale: what other plant costs to build", what_the_price_buys_v6="a new gas plant, not geothermal", geothermal_megawatts_alone_v6="no: not geothermal"),
                 blank(sale="A new combined-cycle gas plant, by one cooperative's budget: USD %s per kW" % "{:,.0f}".format(g1), when="in service mid 2029", status="not a sale: a budget", usd_per_kw="%.0f" % g1, note="USD 3.3 billion over 1,425 MW, our division; not an overnight cost", source="S407",
                       kind_of_row="not a sale: what other plant costs to build", what_the_price_buys_v6="a new gas plant, not geothermal", geothermal_megawatts_alone_v6="no: not geothermal")]
        write("plant_sales", head, [[r[k] for k in head] for r in rows] + extra, _notes("plant_sales") + ["After the proof: two rows that are no sale hold the cost of a new gas plant, the last clause of page 9's headline."])

    def team(r):
        r["scope_tests_v6"] = "not put through the tests"
    _patch6("seedlist_teams", team, "After the proof: scope_tests_v6 says that no row of this file was put through the scope tests of geothermal_2026_map_segments.csv; no count of companies in scope holds or leaves out a row.", ("scope_tests_v6",))

    def nomedia(r):
        for k in list(r.keys()):
            v = r[k]
            if isinstance(v, str) and "S262" in v:
                v = re.sub(r": its media page[^\[]*\[S262\]", "", v)
                v = re.sub(r",\s*S262\b|\bS262,\s*|\bS262\b", "", v)
                r[k] = v
    for n in ("investors_multi", "map_segments", "rounds_class", "rounds_investor", "startups_card", "toolmakers_rows"):
        _patch6(n, nomedia, "After the proof: no cell cites the company page whose path the closed-hosts file closes.")

    def red(r):
        if r["subject"].startswith("seismicity"):
            r["the_companys_own_pages_say"] = "the quarterly report names frequent low-level seismic disturbances, natural or induced, as a risk (page 11) [S202]"
            r["source"] = "S23, S202"
    _patch6("projectred_claims", red, "")
    rows = read("fervo_shareprice")
    head = list(rows[0].keys())
    if not any(r["when"] == "2026-12-15" for r in rows):
        extra = [["close on the day before the federal commitment was announced", "2026-12-15", "", 13.5, "", "", "S106"], ["close on the day the federal commitment was announced", "2026-12-16", "", 16.55, "", "", "S106"]]
        write("fervo_shareprice", head, [[r[k] for k in head] for r in rows] + extra, _notes("fervo_shareprice") + ["After the proof: the two closes of 15 and 16 December 2026 that page 6 uses are rows of this file. The page shows the closes of 14 October to 23 December 2026 only."])
    OWN = "not readable by us: its own site"

    def blankword(r):
        if r["company"] == "Mazama Energy":
            for k in ("place", "founded"):
                if k in r and (r[k].startswith("not given") or r[k].startswith("not settled")):
                    r[k] = OWN
        if r["company"] == "XGS Energy" and r.get("founded", "").startswith("not given"):
            r["founded"] = OWN
    for n in ("companies_table", "origins_place"):   # startups_card keeps "not given on the pages read": an older layer counts its cells by that wording
        _patch6(n, blankword, "After the proof: where the page that would say it is the company's own site, which our reader may not open, the cell says so in the wording of page 2.")

    def first(r):
        m = {"Criterion Energy Partners": "2022-03"}.get(r["company"], r["last_round_date"][:7] if len(r["last_round_date"]) >= 7 else "")
        r["month_of_last_round_v6"] = m
        if r["company"] == "Criterion Energy Partners":
            r["last_round_sum"], r["last_round_date"] = "a strategic investment by Patterson-UTI, no sum", "2022-03-08"
            r["months_since_last_round_to_december_2026_v6"] = K["months_since"]["Criterion Energy Partners"]
    _patch6("firstcheck_table", first, "After the proof: month_of_last_round_v6 is the month each count of months starts from; the rows stand in the order of the headline, least first-tier private money first, and the block column is kept for the files and drawn on no page.", ("month_of_last_round_v6",))
    rows = read("firstcheck_table")
    head = list(rows[0].keys())
    order = sorted(range(len(rows)), key=lambda i: (float(rows[i]["private_money_usd_million"] or 0), i))
    out = []
    for n, i in enumerate(order, 1):
        rows[i]["order"] = n
        out.append([rows[i][k] for k in head])
    write("firstcheck_table", head, out, _notes("firstcheck_table"))

    def tool(r):
        if r["company"] == "Hephae Energy Technology":
            r["reported_run_v6"] = "reported (R32): its chief executive says its tool was deployed 'for the first time commercially' at Fervo's Cape Station earlier in 2026 and used there again since; Fervo declined to comment to the paper"
            r["reported_customer_v6"] = "reported (R32): Fervo, by its chief executive's account; the paper writes that the company 'will soon ship' a tool to Mazama Energy"
            r["reported_price_v6"] = "reported (R32): the tools it raised money to build are to be rented; it has six tools now, plans 18 by the second quarter of 2027, and the total could reach 40 by the end of 2027, by the paper, with no rent or day rate"
        if r["company"] == "GA Drilling":
            r["a_price_or_unit_of_sale"] = "no price; its page takes pre-orders ahead of commercial deployment [S371]"
            if "S371" not in r["sources"]:
                r["sources"] = r["sources"] + ", S371"
    _patch6("toolmakers_rows", tool, "After the proof: what the paper reported is split by the page's questions in reported_run_v6, reported_customer_v6 and reported_price_v6.", ("reported_run_v6", "reported_customer_v6", "reported_price_v6"))


def sums_v6():
    F, G, H, K = v6()
    L = ["", "VERSION 6"]

    def p(a, b):
        L.append("%-92s %s" % (a, b))
    for a, b, c, s, t in K["range"]:
        p("range: " + a, "%.1f; the leader %.1f; %.1f%%" % (b, c, s))
    p("  reported tier for the 27; with the 28th; added by the papers' totals", "%.1f; %.1f; %.1f" % (K["rep27"], K["rep28"], K["paper_add"]))
    p("  unrounded: the floor; the leader; the share; the papers' totals add", "%.3f; %.3f; %.3f%%; %.3f" % (H["scope_usd"], F["fervo"], 100 * F["fervo"] / H["scope_usd"], K["paper_add"]))
    p("  unrounded inputs of the downside rows: revenue a kW a year; Coso's operating cost; the payment on 4,300", "%.3f; %.3f; %.3f" % (H["shaped"][0][1], COSO_OM6, K["pay"][0]))
    p("  megawatts contracted and not begun if the pilot's 3 MW are under no contract: 1,054 - 466 - 33", "%d" % (1054 - 466 - 33))
    p("  the range of the total; of the leader's share", "%.1f to %.1f; %.1f%% to %.1f%%" % (K["range_total"] + K["range_share"]))
    p("  the leader's own total less the first tier; explained by two conversions; explained by no line", "%.1f; %.1f; %.1f" % K["fervo_gap"])
    for c, d in K["cls"].items():
        p("class on the 27: %s: rows; with a sum; USD million | annex" % c, "%d; %d; %.1f | %d; %d; %.1f" % tuple(d["scope"] + d["annex"]))
    p("  all classes: in scope rows, with a sum | annex rows, with a sum", "%d, %d | %d, %d" % (K["cls_all"]["scope"][0], K["cls_all"]["scope"][1], K["cls_all"]["annex"][0], K["cls_all"]["annex"][1]))
    p("investors on the 27: tiers in the file", ", ".join(K["inv_tiers"]))
    p("  names in the first tier; in two or more; of them private; with the reported tier in two or more", "%d; %d; %d; %d" % (len(K["inv_first"]), len(K["inv_multi"]), len(K["inv_multi_private"]), len(K["inv_multi_rep"])))
    for n, cs in K["inv_multi_rep"]:
        p("  " + n, "%d first tier (%s); %d with the reported tier (+ %s)" % (len(K["inv_first"].get(n, ())), ", ".join(sorted(K["inv_first"].get(n, ()))), len(cs), ", ".join(sorted(set(cs) - set(K["inv_first"].get(n, ()))))))
    p("  companies in scope with an oil and gas name: first tier; with the reported tier", "%d; %d" % K["oil"])
    p("  the Department of Energy: companies in scope in the investors file", "%d: %s" % (len(K["doe"]), ", ".join(K["doe"])))
    p("payment on 4,300; on 4,800", "%.1f; %.1f" % K["pay"])
    for e, r1, c43, c48, c15, c15b in K["cover2"]:
        p("cover, revenue rising %g%%: year 1 on 4,300; on 4,800; year 15 on 4,300; on 4,800" % e, "%.2f; %.2f; %.2f; %.2f" % (c43, c48, c15, c15b))
    p("debt a kW with the capitalised interest: 1,900 / 400 MW; 2,900 / 600 MW; 4,800 / 1,000 MW", "%.0f; %.0f; %.0f" % K["debt_kw_parts"])
    p("the preferred layer's level need a kW a year: 261.0 million / 99,000 kW / 15", "%.1f" % K["pref_need"])
    for a, y, w, c43, c48, left, pn, d140, short, o7, o5 in K["down"]:
        p("downside: " + a[:60], "weakest year %d, cash %.1f; cover %.2f, %.2f; left %.1f (%.2f of the need); debt at 1.40 %.0f, short %.0f; owner %s, %s" % (
            y, w, c43, c48, left, pn, d140, short, "negative" if o7 is None else "%.1f%%" % o7, "negative" if o5 is None else "%.1f%%" % o5))
    p("the respend row's owner's return at 5,500: with 1,375 respent, a quarter of 5,500, as the file and the page have it; with 1,750, on no page", "%.1f%%; %.1f%%" % (K["down"][-1][10], K["respend_alt"]))
    p("a respend of 1,750, a quarter of 7,000, in years of the headline's cash left; the guarantee's cap a kW of the first part: 60 / 400 MW", "%.1f; %.0f" % (K["respend_years"], K["short_over_guarantee"]))
    p("placed in service a kW: on 33 MW; on 43.0 MW nameplate", "%.0f; %.0f" % K["in_service_kw"])
    p("Fervo at 31 December 2025: value of all shares; a kW of 658 MW of contracts", "%.1f; %.0f" % K["fervo_2025"])
    p("Nabors in Quaise: USD 35 million, our reading of the exhibit's $35 million, and a fully diluted 14% after it", "no value follows (the mend of version 7)")
    for x, v in K["wo_if"]:
        p("2026 over 2025 without Fervo, if a round of USD %g million of 2025 is missing" % x, "%.1f" % v)
    p("months from the last round to December 2026", "; ".join("%s %s" % (n, "none" if m is None else m) for n, m in K["months_since"].items()))
    p("a cooling pause: 500,000 / 38,400; 1,000,000 / 28,500 days; over 192,000; over 142,500", "%.1f; %.1f; %.1f; %.1f" % K["pause"])
    p("hot exploratory wells in the Gulf of Mexico: 25 / 2,897", "%.1f%%" % K["gom"])
    p("a cooperative's gas plant a kW: 3,300 / 1,425; 2,300 / 713; 2,700 / 713", "%.0f; %.0f; %.0f" % K["gas"])
    for k, v in K["backlog"].items():
        p("backlog: " + k, "%.1f" % v)
    p("Ormat: 693.9 million / 7,493,287 MWh", "%.1f" % K["ormat_mwh"])
    print("\n".join(L))
    return K


# ---------------------------------------------------------------- VERSION 7
# The thesis of 24 pages: the committee's table and the suppliers' four proofs on pages of their own, one account of the megawatts,
# one funding bridge at two costs of Phase II, the unit after tax from a file of inputs, and the sums the three readers asked for.
THESIS7 = "geothermal_thesis_v7.md"
TABLE_NOTES["T7"] = ("ERW table eia923_plant_fuel_monthly", "Net generation by plant, fuel and month, Form EIA-923, Schedules 2, 3, 4 and 5, US Energy Information Administration", "https://www.eia.gov/electricity/data/eia923/", "2026-10-23")
TABLES7 = {"T7": "eia923_plant_fuel_monthly"}
SRC.update({
    "S417": ("International Energy Agency", "Commentary of 23 January 2026 on investment in next-generation geothermal (our description of the page)", "https://www.iea.org/commentaries/investment-in-next-generation-geothermal-is-surging-policies-are-key-to-further-growth", "2026-01-23", "agency"),
    "S418": ("Underground Ventures", "Underground Ventures, its team page (our description of the page)", "https://ugv.co/whoweare", "", "investor"),
    "S419": ("Stanford Geothermal Workshop", "Technical programme of the workshop of 8 to 10 February 2027, preliminary (our description of the page)", "https://pangea.stanford.edu/ERE/db/GeoConf/TechProg.php", "", "workshop page"),
    "S420": ("Stanford Geothermal Workshop", "Schedule of the workshop of 8 to 10 February 2027, preliminary (our description of the page)", "https://pangea.stanford.edu/ERE/db/GeoConf/Schedule.php", "", "workshop page"),
    "S421": ("US Department of Energy, OSTI", "Record of the drilling data of Utah FORGE well 16B(78)-32 (our description of the page)", "https://www.osti.gov/biblio/1998591", "", "agency"),
    "S422": ("Fervo Energy", "Form 8-K, date of report 26 August 2026, signed 1 September 2026, Item 8.01: the contract with Google (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/frvo-20260826.htm", "2026-09-01", "SEC filing"),
    "S423": ("Fervo Energy", "Exhibit 99.1 of that Form 8-K: release of 1 September 2026 (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026059707/exhibit991pressrelease9126.htm", "2026-09-01", "SEC filing"),
    "S424": ("Fervo Energy", "Exhibit 99.1 of a Form 8-K of Fervo Energy: release of 1 October 2026 (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1853868/000162828026064103/exhibit991pressrelease10126.htm", "2026-10-01", "SEC filing"),
    "S425": ("Desert Community Energy", "Audited financial statements as of 30 June 2025, note 9 (our description of the page)", "https://desertcommunityenergy.org/wp-content/uploads/2025/12/Audited-Financial-Statements-as-of-June-30-2025.pdf", "2025", "a buyer's statements"),
    "S426": ("Clean Power Alliance", "Release of 28 February 2025 on its expanded contract with Fervo Energy (our description of the page)", "https://files.cleanpoweralliance.org/uploads/2025/02/Clean-Power-Alliances-Expanded-Carbon-Free-Geothermal-Supply-Will-Avoid-173-Million-Pounds-of-Greenhouse-Gas-Emissions-Annually-Press-Release-2-28-2025.pdf", "2025-02-28", "a buyer's release"),
    "S427": ("US Department of Energy", "News listing of the Department's loan office, as read on 25 December 2026 (our description of the page)", "https://www.energy.gov/edf/listings/edf-news", "", "agency"),
    "S428": ("US Department of Energy", "Article of 8 July 2026 on the closing of a loan to AEP Texas (our description of the page)", "https://www.energy.gov/articles/energy-department-closes-loan-aep-texas-delivering-millions-electricity-cost-savings", "2026-07-08", "agency"),
    "S429": ("Eden GeoPower", "Eden GeoPower, its news page (our description of the page)", "https://www.edengeopower.com/news-insights", "", "company"),
})
# plant 56982 of Form EIA-923, NGP Blue Mountain I LLC, Nevada: net generation of the whole plant by month of 2025, MWh [T7]
PLANT56982_2025 = [16501, 14640, 15500, 14880, 14435, 13430, 12265, 13172, 13570, 14881, 14675, 15159]
# the companies in scope that the Department of Energy's list of 21 funded projects, last updated 21 September 2026, names itself [S217]
DOE_LIST7 = ("Fervo Energy", "Zanskar", "AlterG Resources", "Quaise Energy", "GreenFire Energy", "TLS Geothermics", "Oriah Geothermal", "XGS Energy", "Invenergy Geothermal Development", "400C Energy")
TAX_RATE7 = 21.0          # the federal statutory rate the quarterly report names, per cent [S202]
CREDIT_PRICES7 = (0.95, 0.90)   # USD received for a dollar of credit sold by transfer: assumptions of ours, no page gives the price
DEPR_YEARS7 = 15          # straight-line tax depreciation over the contract's years: an assumption of ours
UNIT_INPUTS7 = [  # name, value, unit, what it is, source
    ("cost_expected", 7000.0, "USD per kW", "the cost the company expects for GeoBlocks 1 to 3", "S14"),
    ("cost_target", 5500.0, "USD per kW", "the cost the company targets for the eight blocks it calls Cape Google 400", "S14"),
    ("revenue_added", 4700.0, "USD million", "contracted revenue added by the Google contract, by our subtraction of the release's approximately 11.9 and 7.2 billion", "S14"),
    ("revenue_megawatts", 396.0, "MW", "the megawatts of that contract", "S14"),
    ("tenor_contract", 15.0, "years", "the contract's term, and the years of amortising repayment of the federal loan", "S14, S148"),
    ("tenor_long", 30.0, "years", "a useful life of at least 30 years, which the prospectus expects", "S201"),
    ("operating_cost", 160.0, "USD per kW a year", "the prospectus's assumption for an illustrative project", "S201"),
    ("operating_cost_middle", 386.0, "USD per kW a year", "the listed incumbent's electricity business: the middle of the revenue it expects for 2026 over its 1,358 MW of geothermal and solar plant, USD 519 a kW, less its gross margin of the nine months of 2026, 25.7%: 519 x (1 - 0.257)", "S21"),
    ("operating_cost_high", 445.0, "USD per kW a year", "Coso's revenue less EBITDA of 2025 over 105 MW", "S7"),
    ("rate_tax", TAX_RATE7, "per cent", "the federal statutory rate the quarterly report names; no state tax is taken (an assumption)", "S202"),
    ("rate_loan", 5.545, "per cent", "the federal loan's rate as the earlier sums work it: the 10-year Treasury yield of 22 December 2026 plus 52.5 basis points (an assumption)", "T6, S148"),
    ("credit_rate", 30.0, "per cent of the cost", "the investment credit at the alternative rate, the whole cost taken to qualify (an assumption)", "S335, S104, S201"),
    ("credit_price_a", CREDIT_PRICES7[0], "USD for a dollar of credit", "an assumption of ours: no page gives the price of the credit's sale", ""),
    ("credit_price_b", CREDIT_PRICES7[1], "USD for a dollar of credit", "an assumption of ours: no page gives the price of the credit's sale", ""),
    ("credit_basis_reduction", 50.0, "per cent of the credit", "the investment credit reduces the depreciable basis by half of the credit", "S201"),
    ("depreciation_years", float(DEPR_YEARS7), "years", "straight-line tax depreciation over the contract's years: an assumption of ours; no page gives the company's schedule", ""),
]


def unit_inputs():
    """The unit model's inputs, read from the file a person may change."""
    return collections.OrderedDict((r["input"], float(r["value"])) for r in read("unit_inputs"))


def _aftertax7(cost, rev, om, years, price, inp):
    """Return on the whole cost of one kilowatt after federal tax, the investment credit sold by transfer at the price given."""
    credit = inp["credit_rate"] / 100.0 * cost
    basis = cost - inp["credit_basis_reduction"] / 100.0 * credit
    dy = int(inp["depreciation_years"])
    flows = [-cost + price * credit]
    for y in range(1, years + 1):
        dep = basis / dy if y <= dy else 0.0
        tax = inp["rate_tax"] / 100.0 * max(0.0, rev - om - dep)
        flows.append(rev - om - tax)
    return irr(flows)


def v7():
    """Every worked figure that is new in version 7."""
    import statistics
    F, G, H, K = v6()
    M = collections.OrderedDict()
    rc = read("rounds_class")
    scope = lambda r: r["status_v5"] in ("core", "in scope, not proven")
    tier = [r for r in rc if scope(r) and r["in_first_tier"] == "yes"]
    tot = sum(float(r["first_tier_usd_million"]) for r in tier)
    fervo = sum(float(r["first_tier_usd_million"]) for r in tier if r["company"] == "Fervo Energy")
    M["tier"], M["fervo"] = tot, fervo
    # 1 the median Series B on the 27
    sb = sorted(float(r["first_tier_usd_million"]) for r in tier if "Series B" in r["kind_as_the_page_words_it"])
    M["series_b"] = (sb, statistics.median(sb))
    # 2 converted SAFEs: GA Drilling
    M["ga"] = (44.1 - 19.4, 44.1 - 19.4 + 8.0)  # the mend: what version 6 said of this company, no more
    # 4 the Department of Energy, by the page's rule and by name on its list
    ri = read("rounds_investor")
    sc_names = [n for n, r in H["scope_rows"].items() if r[9] in ("core", "in scope, not proven")]
    doe = sorted(set(r["company"] for r in ri if r["investor"] == "US Department of Energy" and r["tier"] == "first" and r["company"] in sc_names))
    listed = sorted(n for n in DOE_LIST7 if n in sc_names and n in doe)
    M["doe"], M["doe_list"] = doe, listed
    # 5 public awards of the seed list, with a sum on a page read
    fc = read("firstcheck_table")
    M["awards"] = sum(fnum(r["public_awards_usd_million"]) for r in fc)
    grants = [r for r in rc if scope(r) and r["class"] == "grant or award"]
    M["grants"] = (len(grants), len([r for r in grants if r["usd_million"] not in ("", None)]), sum(fnum(r["usd_million"]) for r in grants))
    M["class_all"] = (len([r for r in rc if scope(r)]), len([r for r in rc if scope(r) and r["usd_million"] not in ("", None)]))
    # Part 3, 1: a step of the range with Eavor's round of 2023, and the multiple if a round of 2025 is missing
    eavor = 182.0 / 1.3772
    # the mend: Eavor's round is in no total; it is one labelled line, and the sum with every step taken is printed once
    top28 = [b for a, b, c, s, t_ in K["range"] if a == "the same with the 28th company"][-1]
    M["eavor"] = (eavor,)
    M["every"] = (top28, top28 + eavor, 100 * 1200.0 / (top28 + eavor))
    wo25, wo26 = H["wo"]["2025"], H["wo"]["2026"]
    M["multiple"] = (wo26 / wo25, wo26 / (wo25 + 10.0), wo26 / (wo25 + 25.0), wo26 / (wo25 + 50.0))
    # the mend: eight figures of the pages that no line printed
    cc = [r for r in read("capital_category", every=True) if r["in_scope_total_v5"] == "yes"]
    c12 = sum(float(r["usd_million"]) for r in cc)
    c_listed = sum(float(r["usd_million"]) for r in cc if r["category"] == "listed shares")
    c_debt = sum(float(r["usd_million"]) for r in cc if r["category"] == "project debt")
    c_fervo = sum(float(r["usd_million"]) for r in cc if r["who"].startswith("Fervo Energy"))
    M["twelve"] = (c12, 100 * c_fervo / c12, 100 * c_listed / c12, 100 * (c12 - c_listed - c_debt) / c12, 100 * c_debt / c12, c_fervo)
    eden = sum(float(r["first_tier_usd_million"]) for r in tier if r["company"] == "Eden GeoPower")
    M["unprinted"] = (tot - fervo, 21.3 - 9.2 - eden, 285.0 - 100.0, G["ormat_ev"] * 1e6 / (ORMAT["mw_generation"] * 1000.0))
    M["allin"] = [(c, years, a, b) for label, c, years, a, b in G["allin_irr"] if "not yet on the balance sheet" in label or label == "the same at 7,000"]
    # Part 3, 2: coverage of the counted rows by a named investor and a named lead
    named = [r for r in tier if r["investors"].strip()]
    led = [r for r in tier if r["lead"].strip()]
    bare = [r for r in tier if not r["investors"].strip()]
    M["coverage"] = (len(tier), len(named), len(led), len(bare), sum(float(r["first_tier_usd_million"]) for r in bare), 100 * sum(float(r["first_tier_usd_million"]) for r in bare) / tot)
    # Part 3, 3: the boxes under the other boxing, on the 27
    seg = [r for r in read("map_segments", every=True) if r["counted_in_scope"] == "yes"]
    per = collections.OrderedDict()
    for r in tier:
        per[r["company"]] = per.get(r["company"], 0.0) + float(r["first_tier_usd_million"])
    box = lambda s: "build" if s.startswith("Build") else "drill" if s.startswith("Drill") else "find" if s.startswith("Find") else "convert"

    def shares(move_to_build, move_to_drill):
        b = collections.Counter()
        for r in seg:
            k = box(r["segment"])
            s2 = r["secondary_segment"]
            if per.get(r["company"], 0.0) > 0 and s2:
                if move_to_build and s2.startswith("Build"):
                    k = "build"
                if move_to_drill and s2.startswith("Drill"):
                    k = "drill"
            b[k] += per.get(r["company"], 0.0)
        return (100 * b["build"] / tot, 100 * b["drill"] / tot, b["build"], b["drill"])
    M["boxing"] = collections.OrderedDict([("as boxed, by primary box", shares(False, False)), ("Sage Geosystems and Zanskar with the developers", shares(True, False)),
                                           ("Quaise Energy with the toolmakers", shares(False, True)), ("all three moved", shares(True, True))])
    # Part 3, 4: beside the IEA's sum for 2025
    y25 = sum(float(r["first_tier_usd_million"]) for r in tier if r["year_counted_whole_row"] == "2025")
    f2225 = sum(float(r["first_tier_usd_million"]) for r in tier if r["company"] == "Fervo Energy" and r["year_counted_whole_row"] in ("2022", "2023", "2024", "2025"))
    M["iea"] = (2200.0, y25, 2200.0 - y25, 100 * y25 / 2200.0, 0.5 * 2200.0, 100 * y25 / (0.5 * 2200.0), f2225)
    # Part 3, 5: the funding bridge at two costs of Phase II
    p1_left = H["gap5"]["phase1_left"]
    beyond = FERVO_PPE - FERVO_IN_SERVICE
    br = collections.OrderedDict()
    for label, p2 in (("5500", 400.0 * 5500 / 1000.0), ("7000", 400.0 * 7000 / 1000.0)):
        first = p1_left + p2
        second = first - beyond
        br[label] = collections.OrderedDict([("phase2", p2), ("first", first), ("short_first", first - FERVO_CASH), ("second", second), ("over_second", FERVO_CASH - second),
                                             ("loan_less_short", LOAN["p400_costs"] - (first - FERVO_CASH)), ("own_first_part", p2 - LOAN["p400_costs"]),
                                             ("own_second_part", 600.0 * float(label) / 1000.0 - LOAN["p600_costs"])])
    M["bridge"] = br
    # the mend: borrowing not drawn is the quarterly report's own two figures; commitments less borrowings hold the letter of credit facilities
    M["undrawn"] = (82.7, 70.0, 82.7 + 70.0, 421.4 - 287.5, 100.0 - 30.0, 421.4 - 287.5 + 100.0 - 30.0, 421.4 - 287.5 - 82.7)
    # Part 3, 6: the unit after tax, from the file of inputs
    inp = unit_inputs()
    rev = inp["revenue_added"] * 1e6 / (inp["revenue_megawatts"] * 1000.0) / inp["tenor_contract"]
    M["inputs"], M["rev_kw"] = inp, rev
    at = []
    for om_key, price_key in (("operating_cost", "credit_price_a"), ("operating_cost", "credit_price_b"), ("operating_cost_middle", "credit_price_b")):
        row = []
        for years in (int(inp["tenor_contract"]), int(inp["tenor_long"])):
            for cost in (inp["cost_expected"], inp["cost_target"]):
                row.append(_aftertax7(cost, rev, inp[om_key], years, inp[price_key], inp))
        at.append((om_key, inp[om_key], inp[price_key], row))
    M["aftertax"] = at
    pre = []
    for years in (int(inp["tenor_contract"]), int(inp["tenor_long"])):
        for cost in (inp["cost_expected"], inp["cost_target"]):
            pre.append(irr([-cost * (1 - inp["credit_rate"] / 100.0)] + [rev - inp["operating_cost"]] * years))
    M["pretax_credit"] = pre
    M["tax_year1"] = [(c, (c - 0.5 * 0.3 * c) / inp["depreciation_years"], inp["rate_tax"] / 100.0 * max(0.0, rev - inp["operating_cost"] - (c - 0.5 * 0.3 * c) / inp["depreciation_years"])) for c in (inp["cost_expected"], inp["cost_target"])]
    # Part 3, 7: megawatts
    M["mw"] = collections.OrderedDict([("Southern California Edison and Calchoice together: 658 - 31 - 115 - 48 - 4", 658.0 - 31 - 115 - 48 - 4),
                                       ("the earlier book outside Phase I: 658 - 99", 658.0 - 99.0), ("contracted, neither operating nor under construction, if the pilot's 3 MW count among the contracted megawatts: 1,054 - 466 - 36", 1054.0 - 466 - 36),
                                       ("the same if they do not: 1,054 - 466 - 33", 1054.0 - 466 - 33), ("operating, under construction and counted ready to build: 36 and 466 and 550", 36.0 + 466 + 550),
                                       ("short of 1,054", 1054.0 - 36 - 466 - 550),
                                       ("Google's megawatts beyond the rights at the next project: 396 - 300", 96.0), ("the two expanded contracts beyond Phase II's rights: 384 - 290", 94.0),
                                       ("Google's share of the megawatts under contract: 396 / 1,054", 100 * 396.0 / 1054.0), ("the prospectus's contracts for Cape Station: 2 + 2", 4.0)])
    # Part 3, 8: the seed market in one line, a well by two routes, wells a year
    r26 = [r for r in tier if r["year_counted_whole_row"] == "2026" and r["company"] != "Fervo Energy"]
    builders = ("Quaise Energy", "Mazama Energy", "Zanskar", "Sage Geosystems")
    t26 = sum(float(r["first_tier_usd_million"]) for r in r26)
    b26 = sum(float(r["first_tier_usd_million"]) for r in r26 if r["company"] in builders)
    M["seed_market"] = (t26, b26, t26 - b26, 100 * (t26 - b26) / t26, sorted(set(r["company"] for r in r26 if r["company"] not in builders)))
    lo = 0.40 * 5500 * 396000 / 80.0 / 1e6
    hi = 0.40 * 7000 * 396000 / 64.0 / 1e6
    M["well"] = (5.0, lo, hi, lo / 5.0, hi / 5.0)
    spend = (4 * GUIDED_QUARTER[0], 4 * GUIDED_QUARTER[1])
    M["wells_year"] = (spend, (0.4 * spend[0], 0.4 * spend[1]), (0.4 * spend[0] / 5.0, 0.4 * spend[1] / 5.0), (0.4 * spend[0] / hi, 0.4 * spend[1] / lo))
    # plant 56982 (the mend: no value of Quaise is worked from Nabors's cheque, whose page says the investment increases its holding to 14%)
    M["plant"] = (sum(PLANT56982_2025), sum(PLANT56982_2025) / 8760.0, 100.0 * min(PLANT56982_2025) / max(PLANT56982_2025))
    return M


def _rows7(name):
    rows = read(name, every=True)
    return list(rows[0].keys()), rows


def _addrows7(name, newrows, note, key):
    """Appends rows to one data file, once: a row whose key cell is already there is not added again."""
    head, rows = _rows7(name)
    have = set(r[key] for r in rows)
    for nr in newrows:
        if nr[key] not in have:
            rows.append(dict((k, nr.get(k, "")) for k in head))
    notes = _notes(name)
    if note not in notes:
        notes.append(note)
    return head, rows, notes


HEPHAE_RUN7 = "a paper writes that its chief executive said its tool was deployed 'for the first time commercially' at Fervo's Cape Station earlier in 2026 and has been used there since, the quoted words being the paper's paraphrase"
SAGE_STATUS7 = "By its own projects page its storage facility with San Miguel Electric Cooperative is 'now commissioned and cycling as of Q1 2025'; the same page prints the year 2026 beside the 3 MW facility at Christine, Texas, and no page read says the facility sells power. A power facility in Nevada with Ormat 'will be completed in 2027'."
COND7 = {  # link -> column -> the cell as page 23 prints it
    "the share of wells it wins": {"where_it_stands_today": "reported: a paper writes that one supplier's chief executive said its tool was deployed 'for the first time commercially' at the leader's Cape Station earlier in 2026 (R32); first tier: one abstract says a product has been deployed in geothermal wells and names no operator, well or date; no page says a price, a rent or a day rate, and that supplier's own site is not readable by us"},
    "money and wires for what is contracted": {"the_case_against": "by our first sum it is USD 462.2 million short, if none is, and USD 1,062.2 million short if Phase II costs USD 7,000 a kW; 559 MW of the earlier contracts have no block under construction, if the eight blocks beyond Phase I are Google's and Phase I's 99 MW all serve the earlier contracts; rights for about 300 MW of Google's 396"},
    "first wells, first power, and a way out": {"where_it_stands_today": "a reservoir at 629 F, a first well still drilling, a pilot loop, and a storage facility its owner's page calls commissioned and cycling as of Q1 2025, with no page saying it sells power",
                                                "the_case_against": "no page says that any of these designs sells power in the United States; one listing, the leader's; no second exit of a company in scope has a date on a page"},
}
MEGAWATTS7 = [  # contract, megawatts, blocks, wires, deadline, right to end, backlog in USD, whose join, source
    ("Shell", "31, a guaranteed capacity", "no page says; commercial operation was scheduled for late 2026", "no page says", "no page says which of the three deadlines is its own", "six months after its deadline, as for each earlier contract", "no page says", "the prospectus's megawatts", "S201"),
    ("Google and NV Energy, signed June 2024", "115", "no page says", "no page says", "no page says", "six months after its deadline", "no page says", "the company's release of 1 September 2026", "S423, S201"),
    ("Clean Power Alliance", "48: 30, and 18 added in February 2025", "Phase II, by the prospectus", "with Southern California Edison's: 384 MW on about 290 MW of rights at Phase II", "1 June 2028; the buyer expects operations in the second quarter of 2028", "six months after its deadline", "no page says", "the buyer's release; the prospectus", "S426, S201"),
    ("Southern California Edison", "no page says", "Phase II, by the prospectus", "the same rights of about 290 MW", "1 June 2028", "six months after its deadline", "no page says", "the prospectus", "S201"),
    ("Desert Community Energy", "4, of a project with a guaranteed capacity of 26 MW", "no page says", "no page says", "commercial operation moved to 1 January 2031, by the buyer's statements", "no page says", "no page says", "the buyer's audited statements", "S425"),
    ("Calchoice", "no page says", "no page says", "no page says", "no page says", "six months after its deadline", "no page says", "the prospectus names the buyer", "S201"),
    ("Southern California Edison and Calchoice together", "460", "", "", "", "", "", "our subtraction: 658 - 31 - 115 - 48 - 4", "S201, S423, S425, S426"),
    ("The six earlier contracts together", "658", "Phase I's three blocks of 33 MW, about 100 MW, and Phase II, 400 MW across eight blocks of 50 MW, by the release of 12 August 2026", "about 290 MW at Phase II", "1 October 2026 (met on 30 September), 1 January 2027 and 1 June 2028", "six months after each deadline", "approximately 7.2 billion", "the filings'", "S14, S38, S201"),
    ("Google, 26 August 2026", "396, in four sub-tranches of 99", "GeoBlocks 4 to 11, called Cape Google 400, by the release of 9 November 2026", "about 300 MW at 'our next project at Cape Station'", "target dates from the third quarter of 2028", "no page says", "approximately 4.7 billion, by our subtraction of 11.9 and 7.2", "the filings'; the backlog's split is ours", "S14, S202, S422"),
    ("All contracts", "1,054", "36 MW operating, 466 MW under construction (GeoBlocks 2 to 11) and 550 MW ready to build: 1,052 by our sum, two short of 1,054, and no page says why", "", "", "", "approximately 11.9 billion of potential revenue backlog", "the filings'", "S14, S202"),
]
PEOPLE7 = [  # investor, person and role, where the name stands, a board seat, source, tier
    ("Underground Ventures", "Torsten Kolind, Co-Founder & Managing Partner; Thomas Giehm, Investment Manager", "the firm's own team page", "no page of the firm names a seat; Kolind is a director on Hephae's Form D of 2026; reported: Giehm will join TerraFerno's board (R16)", "S418, S263", "first, with one reported clause"),
    ("alfa8", "Sarah Black (reported)", "a paper", "reported: will join TerraFerno's board (R16)", "", "reported"),
    ("Baker Hughes", "Ajit Menon, vice president for geothermal", "the investor's own release of 1 March 2022", "will join GreenFire Energy's board", "S232", "first"),
    ("Evok Innovations", "Jane Kearns, Partner", "the company's release", "has joined Rodatherm Energy's board", "S228", "first"),
    ("TDK Ventures", "David Delfassy, Investment Director", "the company's release", "has joined Rodatherm Energy's board", "S228", "first"),
    ("Helmerich & Payne", "Chris Miller, Director of its Corporate Ventures", "the company's page on its seed round", "no page says", "S247", "first"),
    ("TechEnergy Ventures", "Alejandro Sole, Chief Investment Officer", "the company's page on its seed round", "was a director on Eden GeoPower's Form D of April 2023", "S247, S391", "first"),
    ("Safar Partners", "Arunas Chesonis, Managing Partner", "a page read, cited in this row", "no page says", "S218", "first"),
    ("Nabors Industries", "Guillermo Sierra, a vice president", "a page read, cited in this row", "no page says", "S297", "first"),
    ("Centaurus Capital", "John Arnold, President", "a page read, cited in this row", "no page says", "S216", "first"),
    ("Grantham Foundation, and the leads the table leaves out", "for the Grantham Foundation a page read names only its founders, Jeremy and Hannelore Grantham (S347); pages read also name Mark Cupta, Managing Director at Prelude Ventures (S218), and John Doerr, chairman of Doerr Capital (S216); for the leads known from a paper alone no page read names a person", "pages read, cited in this row", "no page says", "S347, S218, S216", "first"),
]


BASIS_DOE7 = {"Mazama Energy": "the company's release", "Teverra": "the company's own page",
              "Ignis Energy": "the company's own page, which says its project was selected for award negotiations", "Ozark Integrated Circuits": "an agency's bulletin"}
STATUS7 = {"Eden GeoPower": "2024-02-13", "Ozark Integrated Circuits": "2025-05"}  # the date page 19 prints, one a company
FOUNDERS7 = ("Igor Kocis, Dusan Kocis and Tomas Kristofic", "Igor Ko\u010di\u0161, Du\u0161an Ko\u010di\u0161 and Tom\u00e1\u0161 Kri\u0161tofi\u010d")


def build_v7():
    """Version 7's files: cells mended, rows and columns added, six new files; no file is removed and no column is renamed or removed."""
    F, G, H, K = v6()
    # the unit model's inputs: written once, then read; a person may change a value and run again
    if not os.path.exists(os.path.join(CH, P + "unit_inputs.csv")):
        write("unit_inputs", ["input", "value", "unit", "what_it_is", "source"], [list(x) for x in UNIT_INPUTS7],
              ["The inputs of the unit model of one kilowatt: cost, revenue, operating cost, rate, tenor and credit. sums.py reads this file for the sums after tax; change a value here and run sums.py again.",
               "An input with no source is an assumption of ours and is called one on the page."])
    else:
        head, rows = _rows7("unit_inputs")
        for r in rows:  # the mend: no line of the page says where depreciation sits
            if r["input"] == "operating_cost_middle":
                r["what_it_is"] = [x[3] for x in UNIT_INPUTS7 if x[0] == "operating_cost_middle"][0]
        write("unit_inputs", head, [[r[k] for k in head] for r in rows], _notes("unit_inputs"))
    # row 5: 400C Energy's award has no page we read behind its sum
    def c400(r):
        if r["company"] == "400C Energy" and r["class"] == "grant or award":
            r["usd_million"] = ""
            r["kind_as_the_page_words_it"] = "named among the sixteen exploration drilling projects on the Department's list, which gives no sum; a sum for its selection is on a page not readable by us"
            r["source"] = "S217"
    _patch6("rounds_class", c400, "Version 7: 400C Energy's award carries no sum, since the sum stood on a page not readable by us (the path of its site that the closed-hosts file closes); the row cites the Department's list, which names the company and gives no sum.")

    def fc7(r):
        if r["company"] == "400C Energy":
            r["public_awards_usd_million"], r["awards_share_percent"] = "", ""
            r["public_awards_note_v7"] = "not readable by us: the sum of its award is on a page of its own site that our reader may not open; the Department's list names the company and gives no sum (S217)"
        if r["company"] == "Ozark Integrated Circuits":
            r["what_it_sells"] = "electronics built for 200 C and beyond, by its home page; from -180 to 800 C by an older page of its own"
        if r["company"] in STATUS7:
            r["status_line_date"] = STATUS7[r["company"]]
    _patch6("firstcheck_table", fc7, "Version 7: public_awards_usd_million is blank for 400C Energy, whose sum no page read gives (public_awards_note_v7); Ozark Integrated Circuits' two ratings stand side by side, each with its page (S373, S256).", ("public_awards_note_v7",))

    def ri7(r):
        if r["investor"] == "US Department of Energy" and r["company"] == "400C Energy":
            r["class_or_what"], r["round_usd_million"], r["basis"], r["source"] = "named on the Department's list of projects, which gives no sum", "", "agency list or filing", "S217"
        if r["investor"] == "US Department of Energy" and r["company"] in BASIS_DOE7:  # the mend: the basis as the page is
            r["basis"] = BASIS_DOE7[r["company"]]
    _patch6("rounds_investor", ri7, "")
    head, rows, notes = _addrows7("rounds_investor", [], "Version 7: Oriah Geothermal and Invenergy Geothermal Development are named on the Department of Energy's list of 21 September 2026 and have a row each; a recipient is counted only where a page names the company itself.", "company")
    have = set((r["investor"], r["company"]) for r in rows)
    model = [r for r in rows if r["investor"] == "US Department of Energy" and r["company"] == "XGS Energy"][0]
    for n in ("Oriah Geothermal", "Invenergy Geothermal Development"):
        if ("US Department of Energy", n) not in have:
            nr = dict(model)
            nr["company"] = n
            rows.append(nr)
    write("rounds_investor", head, [[r[k] for k in head] for r in rows], notes)
    M = v7()

    def inv7(r):
        if r["investor"] == "US Department of Energy":
            r["companies_in_scope_first_tier"] = str(len(M["doe"]))
            r["companies_in_scope_with_the_reported_tier"] = str(len(M["doe"]))
            r["which_first_tier"] = "; ".join(M["doe"])
    _patch6("investors_scope", inv7, "Version 7: the Department of Energy stands at 14 companies, with the two that its list of 21 September 2026 names and the investors file lacked.")

    def cs7(r):
        if r["class"] == "grant or award":
            r["with_a_sum_in_usd_in_scope"] = str(M["grants"][1])
            r["usd_million_in_scope_as_the_pages_give_them"] = "%.1f" % M["grants"][2]
        if r["class"] == "all":
            r["with_a_sum_in_usd_in_scope"] = str(M["class_all"][1])
    _patch6("class_scope", cs7, "Version 7: the grants in scope with a sum in US dollars are four, USD 9.8 million, and the rows with a sum 43; 400C Energy's sum is on a page not readable by us, and Rodatherm Energy's $8 million from an Alberta agency names no currency.")

    def med7(r):
        if r["line"] == "the median Series B counted in this thesis":
            r["result"] = "%.1f" % M["series_b"][1]
            r["how"] = "USD million; the four Series B rounds counted for the 27 companies in scope: " + ", ".join("%.1f" % x for x in M["series_b"][0])
    _patch6("conditions_sums", med7, "Version 7: the median Series B is of the 27 companies in scope. The headline's USD 7,713 and USD 9,213 a kilowatt are the fifth column of the rows 'listed developer: plus the cost not yet on the balance sheet'.")

    def back7(r):
        if r["how"] == "552 - 396" or r["how"] == "658 - 99: the earlier book outside Phase I":
            r["megawatts"] = "%.0f" % (658.0 - 99.0)
            r["what_stands_behind_the_date"] = "megawatts of the earlier contracts with no block under construction, if GeoBlocks 4 to 11 are Google's, as the release of 9 November 2026 says, and Phase I's three blocks (99 MW by our product) all serve the earlier contracts (an assumption)"
            r["how"] = "658 - 99: the earlier book outside Phase I"
            r["source"] = "S14, S201, S202"
    _patch6("backlog_risk", back7, "Version 7: the row that subtracted Google's 396 MW from 552 MW is mended. The release of 9 November 2026 gives GeoBlocks 4 to 11, the eight under construction beyond Phase I, to Google; so no block under construction serves the earlier contracts outside Phase I.")

    def cb7(r):
        for k in r:
            if r[k] == "not given":
                r[k] = "no page says"
            elif isinstance(r[k], str) and "megawatts not given" in r[k]:
                r[k] = r[k].replace("megawatts not given", "no page says the megawatts")
    _patch6("contracts_buyers", cb7, "Version 7: a blank is in one of the two wordings; 'not given' is no longer written here.")

    def tm7(r):
        for k in r:
            if isinstance(r[k], str):
                if r[k].startswith("no price;"):
                    r[k] = "no page says a price;" + r[k][len("no price;"):]
                r[k] = r[k].replace("its chief executive says its tool was deployed 'for the first time commercially' at Fervo's Cape Station earlier in 2026 and used there", "a paper writes that its chief executive said its tool was deployed 'for the first time commercially' (the paper's paraphrase) at Fervo's Cape Station earlier in 2026 and used there")
    _patch6("toolmakers_rows", tm7, "Version 7: 'no price' is written 'no page says a price'; the chief executive's words are given as the paper's paraphrase.")

    def sp7(r):
        if r["company"] == "Hephae Energy Technology":
            r["a_named_run"] = "reported: " + HEPHAE_RUN7 + " (R32); shown: an abstract with no operator, well or date (S389)"
        for k in r:
            if isinstance(r[k], str) and r[k].startswith("no price;"):
                r[k] = "no page says a price;" + r[k][len("no price;"):]
    _patch6("suppliers_proofs", sp7, "Version 7: the reported run is worded once, as the paper's paraphrase of the chief executive; 'no price' is written 'no page says a price'.")

    def ck7(r):
        for col, val in COND7.get(r["link"], {}).items():
            r[col] = val
        for k in r:  # the mend: the report's own word, under
            if isinstance(r[k], str):
                r[k] = r[k].replace("the Department's USD 5 million a well gives", "the Department's report says well development costs fell to under USD 5 million a well by the second of the first two commercial pilots, and, taken at USD 5 million, the approximately 8 to 10 wells the company plans for a 50 MW block are").replace("11.4% to 18.2% of a block's cost (file", "11.4% to 18.2% of the block's cost, at the approximately USD 7,000 a kW it expects for GeoBlocks 1 to 3 and the USD 5,500 it targets for Cape Google 400 (file")
        if r["link"] == "first wells, first power, and a way out" and "S209" not in r["sources"]:
            r["sources"] = r["sources"] + ", S209"
        if r["link"] == "money and wires for what is contracted" and "S14" not in r["sources"]:
            r["sources"] = r["sources"] + ", S14"
    _patch6("conditions_kind", ck7, "Version 7: four cells mended: the reported run in the paper's voice, the megawatts of the earlier contracts and Phase II at USD 7,000 a kW, Sage Geosystems' storage facility as its own projects page words it, and 'no power yet' said as what no page says.")

    def card7(r):
        if r["company"] == "Eden GeoPower" and "status_as_of" in r:
            r["status_as_of"] = STATUS7["Eden GeoPower"]
        if r["company"] == "Sage Geosystems":
            r["status"], r["status_source"], r["status_as_of"] = SAGE_STATUS7, "S209", "2026-12-24"
    _patch6("startups_card", card7, "Version 7: Sage Geosystems' status is its own projects page's, read on 24 December 2026.")

    def sens7(r):
        v = M["boxing"][r["boxing"]]
        r["build_and_run_the_wells_share_percent_27_v7"], r["drill_complete_and_measure_share_percent_27_v7"] = "%.1f" % v[0], "%.1f" % v[1]
    _patch6("map_sensitivity", sens7, "Version 7: the two columns ending _27_v7 are the same shares for the 27 companies in scope; the first two columns stay on the 36 names of an earlier version.",
            ("build_and_run_the_wells_share_percent_27_v7", "drill_complete_and_measure_share_percent_27_v7"))

    def wt7(r):
        r["hours_in_operation_v7"] = "6200" if r["site"] == "Fervo Energy, Project Red, in operation" else ""
    _patch6("wells_tests", wt7, "Version 7: hours_in_operation_v7 holds the 6,200 hours of the headline, the company's own figure for its pilot to September 2024 (S323).", ("hours_in_operation_v7",))

    def cp7(r):
        r["page"] = {"7": "8", "8": "9", "4, 10": "4, 11", "5": "5", "21": "23", "9": "10"}.get(r["page"], r["page"])
        if r["number"].startswith("cash against"):
            r["worst_case_on_a_page"] = "462.2 short; 1,062.2 short if Phase II costs USD 7,000 a kW"
        if r["number"].startswith("megawatts contracted"):
            r["headline_case"] = "552 or 555, by whether the pilot's 3 MW count among the contracted megawatts, which no page says; 559 of the earlier contracts if the eight blocks beyond Phase I are Google's and Phase I's 99 MW all serve the earlier contracts; 550 counted ready to build"
    head, rows = _rows7("committee_page")
    if "8" not in [r["page"] for r in rows][:1]:
        _patch6("committee_page", cp7, "Version 7: the page column follows the thesis of 24 pages; every return in this file is before tax and takes no credit.")
    # the mend: wordings of four files
    def imp7(r):
        if r["kind"] == "event of magnitude 3.0 or more":
            r["in_the_page_table"] = "no"
    _patch6("impair_dated", imp7, "Version 7: in_the_page_table is no for the three earthquakes, which the page gives in a sentence and not in its table.")

    def teams7(r):
        for k in r:
            if r[k] == "not given on the page":
                r[k] = "no page says"
    _patch6("seedlist_teams", teams7, "Version 7: a blank is 'no page says'.")

    def meets7(r):
        for k in r:
            if r[k] == "no figure at rest in the passage read":
                r[k] = "no page says: no figure at rest in the passage read"
    _patch6("tools_meets", meets7, "Version 7: a blank is 'no page says'.")

    def tm7b(r):
        for k in r:
            if isinstance(r[k], str):
                r[k] = r[k].replace("the page reports no run in a well: a one-metre bore", "no page says a run in a well: the page reports a one-metre bore").replace(FOUNDERS7[0], FOUNDERS7[1]).replace("Ivan Kocis", "Ivan Ko\u010di\u0161")
    _patch6("toolmakers_rows", tm7b, "Version 7: the founders of GA Drilling are spelled as the company's card spells them.")
    # rows added
    head, rows, notes = _addrows7("range_steps", [{"step": "with every step of this table taken and one labelled line: Eavor Technologies' round of 2023 at USD 132.2 million if its dollars are Canadian, the currency our inference from two of the company's own pages (S408, S221)",
                                                    "in_scope_total_usd_million": "%.1f" % M["every"][1], "the_leader_usd_million": "1200.0", "the_leaders_share_percent": "%.1f" % M["every"][2],
                                                    "tier": "reported in part, with an inference of ours; neither a floor nor a step", "in_scope_total_unrounded_v6": "%.3f" % M["every"][1], "the_leader_unrounded_v6": "1200.000"}],
                                   "Version 7: the last row is no step. It is the sum with every step of this table taken and one labelled line, Eavor Technologies' round of 2023 at the Federal Reserve's rate of 25 October 2023, 1.3772 Canadian dollars to the US dollar; the currency is our inference. That round is in no total; it is shown once, as a labelled line of page 13's range.", "step")
    notes = [n.replace("No step converts a currency: no page settles one.", "Until version 8 no step converted a currency (version 8 adds one row that does, for sums a page states in euros), and a round whose page names no currency is in no total; one such round is shown once, as a labelled line of page 13's range.") for n in notes]
    write("range_steps", head, [[r[k] for k in head] for r in rows], notes)
    head, rows, notes = _addrows7("open_dates", [
        {"date": "2027-02-10", "question": "Do the papers that the staff of Hephae Energy Technology and of GA Drilling have listed for the workshop of 8 to 10 February 2027, with no day set, name a well, an operator or a run?", "source": "S389, S419, S420"},
        {"date": "2027-06-30", "question": "Does Hephae Energy Technology have 18 tools by the second quarter of 2027, as a paper reported its plan? (reported)", "source": "R32"}],
        "Version 7: two suppliers' dates are among the dated questions, one of them reported and marked so.", "question")
    rows.sort(key=lambda r: r["date"])
    write("open_dates", head, [[r[k] for k in head] for r in rows], notes)
    # new files
    write("megawatts_account", ["contract", "megawatts", "blocks", "wires", "deadline", "right_to_end", "backlog_usd", "whose_join", "source"], [list(x) for x in MEGAWATTS7],
          ["One account of the leader's megawatts: each contract with its megawatts, blocks, wires, deadline, the buyer's right to end and the backlog in dollars, as a page gives them. An empty cell stands only in a row that sums other rows.",
           "The filings' joins: GeoBlocks 4 to 11 to Google's 396 MW; 384 MW of two expanded contracts to about 290 MW of rights at Phase II; 396 MW to about 300 MW of rights at 'our next project at Cape Station'. Ours: the 460 MW of two buyers together, and the split of the backlog. No page says the two sets of rights are the same wires, and this file does not join them.",
           "The mend: the prospectus with the release of 12 August 2026 (two earlier contracts at Phase II; Phase II's eight blocks of 50 MW), and the release of 9 November 2026 (GeoBlocks 4 to 11 as Cape Google 400), give the eight blocks beyond Phase I to two sets of contracts, and none of the three says how; the quarterly report says only that delivery under certain of the existing Phase II contracts is being renegotiated toward the early 2030s. Southern California Edison's and Calchoice's megawatts stay 'no page says' in every file and on every page: no subtraction is made for one buyer alone."])
    b5, b7 = M["bridge"]["5500"], M["bridge"]["7000"]
    f1 = lambda x: "%.1f" % x
    bridge = [
        ["cash and equivalents, 30 September 2026", f1(FERVO_CASH), f1(FERVO_CASH), "the offering's net proceeds of USD 2,031.2 million, received in May 2026, and the loans drawn are already in it", "S202"],
        ["loans drawn, already in the cash: the project loan and the corporate facility", f1(287.5 + 30.0), f1(287.5 + 30.0), "287.5 + 30.0", "S202"],
        ["borrowing not drawn on those two loans, as the quarterly report gives it; in neither sum", f1(M["undrawn"][2]), f1(M["undrawn"][2]), "82.7 + 70.0; commitments less borrowings give 203.9, but the project facility's commitments of 421.4 hold its letter of credit facilities, which are in no sum of borrowing", "S202"],
        ["capital spending expected for the fourth quarter of 2026", "450 to 500", "450 to 500", "the company's guidance", "S14"],
        ["Phase I left, if nothing more is spent", f1(H["gap5"]["phase1_left"]), f1(H["gap5"]["phase1_left"]), "99 MW x 7,000 less the 514.3 placed in service", "S14, S38, S202"],
        ["Phase II, 400 MW", f1(b5["phase2"]), f1(b7["phase2"]), "at USD 5,500 a kW, the company's about USD 2.2 billion through 2028; at USD 7,000 a kW, our product", "S201, S202, S14"],
        ["left to spend on Cape Station's 499 MW: our first sum, if nothing has been spent beyond the sum placed in service", f1(b5["first"]), f1(b7["first"]), "Phase I left + Phase II", ""],
        ["cash short of the first sum", f1(b5["short_first"]), f1(b7["short_first"]), "first sum - cash", ""],
        ["left to spend: our second sum, if all of the whole company's net plant beyond the sum placed in service, 977.4, is on these megawatts (an assumption)", f1(b5["second"]), f1(b7["second"]), "first sum - 977.4", "S202"],
        ["cash over the second sum (a minus sign: short)", f1(b5["over_second"]), f1(b7["over_second"]), "cash - second sum", ""],
        ["the federal loan's first part, eligible costs, if it closes", f1(LOAN["p400_costs"]), f1(LOAN["p400_costs"]), "conditional; no closing date; setting it against Phase II is an assumption of ours: the Form 8-K names the part Phase 400 and gives no megawatts", "S148"],
        ["the loan's first part less the shortfall of the first sum", f1(b5["loan_less_short"]), f1(b7["loan_less_short"]), "1,750.0 - the shortfall", ""],
        ["own money for Phase II beside the loan's first part", f1(b5["own_first_part"]), f1(b7["own_first_part"]), "Phase II - 1,750.0", ""],
        ["own money for 600 MW more beside the loan's second part", f1(b5["own_second_part"]), f1(b7["own_second_part"]), "600 MW at the cost of the column - 2,550.0", "S148"],
    ]
    write("funding_bridge", ["line", "phase_ii_at_5500_usd_million", "phase_ii_at_7000_usd_million", "how", "source"], bridge,
          ["One funding bridge for Cape Station's 499 MW, from the cash of 30 September 2026 to the federal loan's first part, with Phase II at the two costs a kilowatt the company's pages give. Our sums; each assumption is named in its line.",
           "The first column is the sums of geothermal_2026_fervo_funding.csv; the second puts USD 7,000 a kW, the estimate the quarterly report gives for a single GeoBlock, on Phase II's 400 MW."])
    at_rows = [["before tax, the credit at face (the earlier table's row)", f1(M["inputs"]["operating_cost"]), "1.00"] + ["%.1f" % x for x in M["pretax_credit"]]]
    for om_key, om, price, row in M["aftertax"]:
        at_rows.append(["after federal tax at 21%, the credit sold by transfer", f1(om), "%.2f" % price] + ["%.1f" % x for x in row])
    write("unit_aftertax", ["case", "operating_cost_usd_per_kw_year", "credit_price_usd_per_dollar", "return_15_years_at_7000_percent", "return_15_years_at_5500_percent", "return_30_years_at_7000_percent", "return_30_years_at_5500_percent"], at_rows,
          ["The return on the whole cost of one kilowatt after federal tax, with the investment credit of 30% sold by transfer at two assumed prices; inputs from geothermal_2026_unit_inputs.csv.",
           "Assumptions of ours, each named on the page: the sale's price; straight-line depreciation over 15 years on the cost less half the credit; proceeds of the sale untaxed and received when the money is spent; no loss carried from one year to another; no state tax."])
    write("investors_people", ["investor", "person_and_role", "where_the_name_stands", "board_seat", "source", "tier"], [list(x) for x in PEOPLE7],
          ["Whom a reader would call: for each lead or repeat investor, the person a page read names, with the page and a board seat where a page gives one. A blank is 'no page says'. A row or clause marked reported is a named paper's."])
    write("plant_months", ["month", "net_generation_mwh", "plant", "source"], [["2025-%02d" % (i + 1), v, "plant 56982, NGP Blue Mountain I LLC, Nevada: the whole plant, not the pilot alone", "T7"] for i, v in enumerate(PLANT56982_2025)],
          ["Net generation of plant 56982 of Form EIA-923 by month of 2025, from the ERW table eia923_plant_fuel_monthly (source https://www.eia.gov/electricity/data/eia923/, retrieved 2026-10-23T06:29:28Z).",
           "The prospectus says the pilot's system flows geothermal energy to NGP Blue Mountain I, LLC (S201); the figures are the whole plant's. The months of 2026 are offered as workbooks, not a page, and were not read."])
    # the index of the files, from the thesis of 24 pages
    thesis = os.path.join(HERE, THESIS7)
    pages = {}
    if os.path.exists(thesis):
        body = open(thesis, encoding="utf-8").read().split("## References")[0]
        for ch in body.split("\n## Page ")[1:]:
            n = ch.split(".", 1)[0]
            for fn in set(x for x in ch.replace("`", " ").replace("/", " ").split() if x.startswith(P) and ".csv" in x):
                pages.setdefault(fn.split(".csv")[0] + ".csv", []).append(n)
    idx = []
    for fn in sorted(set([f for f in os.listdir(CH) if f.endswith(".csv")] + [P + "files_index.csv"])):
        key_ = fn[len(P):-4]
        on = pages.get(fn, [])
        basis = BASIS6.get(key_, "the 27 companies in scope, or a table that counts no companies" if on else "on no page: its basis was not examined again for this version")
        if key_ == "map_sensitivity":
            basis = "the 36 of an earlier version in its first two columns; the 27 companies in scope in the two columns ending _27_v7"
        used = ("used on page " + ", ".join(on)) if on else ("earlier basis, on no page" if "earlier" in basis or "36" in basis else "on no page: kept for the files")
        idx.append([fn, ", ".join(on), basis, used])
    write("files_index", ["file", "page", "basis", "used"], idx,
          ["Every file of this folder with the page of the thesis that names it, its basis (the 27 companies in scope; the 61 names put to the tests; the 36 of an earlier version) and whether a page uses it. A file on an earlier basis is kept and not renamed; lift no count from it.",
           "The page column is that of the thesis of 24 pages. A page number inside an older file's own notes is that of the version that wrote the note."])


def sums_v7():
    M = v7()
    L = ["", "VERSION 7"]

    def p(a, b):
        L.append("%-92s %s" % (a, b))
    p("the median Series B of the 27: " + ", ".join("%.1f" % x for x in M["series_b"][0]), "%.1f" % M["series_b"][1])
    p("GA Drilling: 44.1 - 19.4; + 8.0", "%.1f; %.1f" % M["ga"])
    p("the Department of Energy, by the page's rule: " + ", ".join(M["doe"]), "%d" % len(M["doe"]))
    p("of them named on its list of 21 September 2026 (our count): " + ", ".join(M["doe_list"]), "%d" % len(M["doe_list"]))
    p("public awards of the seed list with a sum on a page read", "%.1f" % M["awards"])
    p("grants in scope: rows, with a sum, USD million; all classes: rows, with a sum", "%d, %d, %.1f | %d, %d" % (M["grants"] + M["class_all"]))
    p("Eavor's round of 2023 at 182 / 1.3772, the Federal Reserve's rate of 25 October 2023: a labelled line, in no total", "%.1f" % M["eavor"])
    p("the range's top, with the 28th company; with every step taken and that line (reported in part); the leader's share of it", "%.1f; %.1f; %.1f%%" % M["every"])
    p("2026 over 2025 without Fervo; with an assumed 10 more in 2025; with 25; with 50", "%.1f; %.1f; %.1f; %.1f" % M["multiple"])
    p("the twelve months in scope; Fervo's share; listed; private; debt; Fervo's sum", "%.1f; %.1f%%; %.1f%%; %.1f%%; %.1f%%; %.1f" % M["twelve"])
    p("the first tier without Fervo; Eden GeoPower's gap, 21.3 - 9.2 - 12.0; Controlled Thermal Resources, 285.0 - 100.0; Ormat's business a kW", "%.1f; %.1f; %.1f; %.0f" % M["unprinted"])
    for c, years, a, b in M["allin"]:
        p("the listed developer at USD %s a kW, %d years: return without a credit; with the production credit" % ("{:,}".format(int(c)), years), "%.1f%%; %.1f%%" % (a, b))
    p("counted rows; with an investor; with a lead; with none; their USD million; their share", "%d; %d; %d; %d; %.1f; %.1f%%" % M["coverage"])
    for k, v in M["boxing"].items():
        p("boxes on the 27, " + k + ": developers %; toolmakers %; USD million", "%.1f; %.1f; %.1f; %.1f" % v)
    p("the IEA's 2025; ours; the difference; ours as a share; half of the IEA's; ours as a share of it; Fervo 2022 to 2025", "%.0f; %.1f; %.1f; %.1f%%; %.0f; %.1f%%; %.1f" % M["iea"])
    for label, b in M["bridge"].items():
        p("bridge, Phase II at %s: Phase II; first sum; short; second sum; over; loan less short; own money, first part; second part" % label,
          "; ".join("%.1f" % x for x in b.values()))
    p("borrowing not drawn, by the quarterly report: 82.7; 70.0; together | commitments less borrowings: 421.4 - 287.5; 100.0 - 30.0; together | the letter of credit facilities' part", "%.1f; %.1f; %.1f | %.1f; %.1f; %.1f | %.1f" % M["undrawn"])
    p("revenue a kW a year from the inputs file", "%.1f" % M["rev_kw"])
    p("before tax, credit at face: 15 years at 7,000; at 5,500; 30 years at 7,000; at 5,500", "; ".join("%.1f%%" % x for x in M["pretax_credit"]))
    for om_key, om, price, row in M["aftertax"]:
        p("after tax, operating cost %.0f, credit sold at %.2f: 15 years at 7,000; at 5,500; 30 years at 7,000; at 5,500" % (om, price), "; ".join("%.1f%%" % x for x in row))
    for c, dep, tax in M["tax_year1"]:
        p("at %.0f: depreciation a year (cost less half the credit, over 15 years); tax in a year at 160 of operating cost" % c, "%.1f; %.1f" % (dep, tax))
    for k, v in M["mw"].items():
        p("megawatts: " + k, "%.1f" % v)
    p("2026 outside the leader; to four companies outside the toolmakers' box; to the toolmakers; their share; who", "%.1f; %.1f; %.1f; %.1f%%; %s" % (M["seed_market"][0], M["seed_market"][1], M["seed_market"][2], M["seed_market"][3], ", ".join(M["seed_market"][4])))
    p("a well by two routes: the Department's; 40% of 396 MW at 5,500 over 80 wells; at 7,000 over 64; multiples", "%.1f; %.1f; %.1f; %.1f; %.1f" % M["well"])
    p("a year at the fourth quarter's pace; 40% of it; wells at USD 5 million; wells at the second route", "%.0f to %.0f; %.0f to %.0f; %.0f to %.0f; %.0f to %.0f" % (M["wells_year"][0] + M["wells_year"][1] + M["wells_year"][2] + M["wells_year"][3]))
    p("Nabors in Quaise: USD 35 million, our reading of the exhibit's $35 million; a fully diluted 14% after an investment the page says increases its ownership", "no value follows")
    p("plant 56982 in 2025: MWh; average MW over 8,760 hours; the lowest month over the highest", "%d; %.1f; %.1f%%" % M["plant"])
    print("\n".join(L))
    return M


# ---------------------------------------------------------------------------------------------------------------
# VERSION 8: the sums and files that are new in the thesis of 24 pages as mended on 29 December 2026
# ---------------------------------------------------------------------------------------------------------------
THESIS8 = "geothermal_thesis_v8.md"
MACRS5_8 = (20.00, 32.00, 19.20, 11.52, 11.52, 5.76)   # IRS Publication 946 (2025), Table A-1, half-year convention, 5-year property, per cent a year [S441]
CAPEX_2026_8 = (172.8, 226.5, 256.7)   # capital expenditures of the first three quarters of 2026, USD million [S398, S38, S14]; the nine months are 656.0 [S202]
OPLOSS_Q3_8, STOCKCOMP_Q3_8 = 43.746, 13.8   # operating loss and stock-based compensation of the third quarter of 2026, USD million [S202]
PAYABLES_8 = 181.392     # capital expenditures included in accounts payable and accrued at 30 September 2026, USD million [S202]
DEBT_CURRENT_8, MERCURIA_DRAWN_8 = 18.686, 30.0   # current portion of long-term debt; the Mercuria facility's drawn sum, which matures 20 November 2027 [S202]
QUARTERS_8 = ("2026 Q4", "2027 Q1", "2027 Q2", "2027 Q3", "2027 Q4", "2028 Q1", "2028 Q2")
PREF_PAID_8 = 175.0      # paid in by the two holders of Phase I's project-level preferred equity, USD million [S201]
BLUE_MOUNTAIN_8 = (88.7, 20.0, 22.0)   # price, "a 20MW facility", 22 under "Generating capacity (MW)" [S51, S353]
DAYS_TOOL_8 = 21         # days a tool is in one well: the length the page of the tools already uses, ours
FLEET_8 = (6, 18, 40)    # one supplier's tools now, planned by the second quarter of 2027, and possible by the end of 2027, by a paper (reported, R32)
SRC8 = [  # id, publisher, title, address, date, kind
    ("S430", "Emissions Reduction Alberta", "Release of 7 July 2026 on funding for ten drilling technology projects (our description of the page)", "https://www.eralberta.ca/media-releases/alberta-invests-37-million-in-ten-projects-to-advance-drilling-technologies-and-cut-emissions/", "2026-07-07", "agency"),
    ("S431", "Innovative Downhole Solutions", "Innovative Downhole Solutions, its home page (our description of the page)", "https://innovativedhs.com/", "", "company"),
    ("S432", "GTC Analytics", "GTC Analytics, its about page (our description of the page)", "https://gtcanalytics.com/resources/about-us/", "", "company"),
    ("S433", "PetroQuip Energy Services", "PetroQuip, its home page (our description of the page)", "https://www.petroquip.com/", "", "company"),
    ("S434", "Canopus Drilling Solutions", "Canopus Drilling Solutions, its home page (our description of the page)", "https://www.canopusdrillingsolutions.com/en/index.html", "", "company"),
    ("S435", "Nabors Industries", "Nabors Industries, its page on geothermal (our description of the page)", "https://www.nabors.com/for-operators/energy-transition/geothermal/", "", "company"),
    ("S436", "Baker Hughes", "Baker Hughes, its page on measurement-while-drilling services (our description of the page)", "https://www.bakerhughes.com/drilling/measurementwhiledrilling-services", "", "company"),
    ("S437", "US Department of Energy, OSTI", "Record of a technical report of 30 November 2018, High Temperature 300\u00b0C Measurement While Drilling System (Kruspe, Baker Hughes Oilfield Operations)", "https://www.osti.gov/biblio/1496969", "2018-11-30", "agency"),
    ("S438", "Drilling Tools International", "Form 8-K of Drilling Tools International Corporation on an agreement of 8 October 2026 to buy Saltire Energy and Foxley Energy (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1884516/000119312526417370/d168409d8k.htm", "2026-10-08", "filing"),
    ("S439", "Drilling Tools International", "Release filed under Rule 425 on the purchase of Saltire, date of report 8 October 2026 (our description of the page)", "https://www.sec.gov/Archives/edgar/data/1884516/000119312526417371/d168409d425.htm", "2026-10-08", "filing"),
    ("S440", "TechEnergy Ventures", "TechEnergy Ventures, its portfolio page (our description of the page)", "https://www.techenergyventures.com/en/portfolio", "", "company"),
    ("S441", "Internal Revenue Service", "Publication 946 (2025), How To Depreciate Property", "https://www.irs.gov/pub/irs-pdf/p946.pdf", "2026", "agency"),
    ("S442", "Fermi America", "Exhibit 99.1, a letter to shareholders dated 10 November 2025 (our description of the page)", "https://www.sec.gov/Archives/edgar/data/2071778/000121390025108289/ea026472101ex99-1_fermi.htm", "2025-11-10", "filing"),
]
RSRC8 = [  # id, paper, title, address, day
    ("R33", "ESG Today", "Article of 11 June 2025 on Fervo Energy's project capital (our description of the page)", "https://www.esgtoday.com/fervo-energy-raises-over-200-million-to-build-u-s-geothermal-energy-project/", "2025-06-11"),
    ("R34", "Canary Media", "Article of 9 December 2026 on geothermal work in Utah (our description of the page)", "https://www.canarymedia.com/articles/geothermal/hotbed-us-geothermal-energy-utah", "2026-12-09"),
    ("R35", "Canary Media", "Article of 16 December 2026 on the federal loan commitment to Fervo Energy (our description of the page)", "https://www.canarymedia.com/articles/geothermal/fervo-loan-doe-energy-dominance-financing-enhanced-geothermal-utah", "2026-12-16"),
    ("R36", "GEO ExPro", "Has enhanced geothermal been proven at scale? Comments and opinion of 23 April 2026 (by the page's address)", "https://geoexpro.com/has-enhanced-geothermal-been-proven-at-scale/", "2026-04-23"),
]
EST8 = "left out: an established supplier, named beside the map"
CAND8 = [  # name, where the name came from, product sentence, its source, test 1, source, test 2, source, test 3, source, status
    ("Canopus Drilling Solutions", "the portfolio page of Underground Ventures, an investor found in four companies (S241)", "fail",
     "its own home page says its offer is built for the shallow heating and cooling market: heat for buildings, S434; it names multilaterals for deep geothermal as a further use", "fail", "no page says: its home page has no word of work in the United States, S434",
     "-", "", "-", "", "left out: fails the product test"),
    ("Innovative Downhole Solutions", "the Department of Energy's page on five projects for wellbore construction and evaluation (S368)", "fail",
     "its own home page offers formation evaluation, engineering and manufacturing, software and consulting and has no word of geothermal work, S431; the ultrasonic tool for hot wells is a federal project to build, S368, and a project to build is not a product on offer", "pass", "an address in Houston, Texas, S431",
     "-", "", "-", "", "left out: fails the product test"),
    ("Global Technology Connection", "the Department of Energy's page on the projects of Utah FORGE (S369)", "fail",
     "its own about page, under the name GTC Analytics, offers specialised software for agencies and businesses and has no word of geothermal work or seismicity, S432; seismicity monitoring at Utah FORGE is a federal project, S369", "-", "", "-", "", "-", "", "left out: fails the product test"),
    ("PetroQuip Energy Services", "the Department of Energy's page on the projects of Utah FORGE (S369)", "pass",
     "its own home page says it has delivered completion and production technologies to oil and gas, geothermal and carbon capture customers for 25 years, S433", "pass", "a Texas headquarters, S433; Utah FORGE, S369",
     "fail", "no page says: its home page names no round and no sum, S433", "pass", "its home page as read on 29 December 2026, S433", EST8),
    ("Welltec", "the Department of Energy's page on the projects of Utah FORGE (S369)", "not decided",
     "only its story page was read: established in Denmark in 1994, more than 1,000 employees, no word of geothermal work, S394", "-", "", "-", "", "-", "", EST8),
    ("Downhole Emerging Technologies", "the Department of Energy's page on the winners of its manufacturing prize of 2022 (S375)", "not decided",
     "no page of its own was read: the one page read is the Department's on the prize, S375", "-", "", "-", "", "-", "", "left out: no cited page decides the tests"),
    ("Phase Advanced Sensor Systems", "the release of Alberta's agency of 7 July 2026 on ten projects (S430)", "not decided",
     "no page of its own was read: the agency's release describes a project to develop and test downhole pressure sensors for geothermal wells above 200 C, S430", "-", "", "-", "", "-", "", "left out: no cited page decides the tests"),
    ("Blade Energy Partners", "ARPA-E's page on the projects of its SUPERHOT program (S374)", "not decided",
     "its own site is not readable by us; ARPA-E's page describes a project, S374", "-", "", "-", "", "-", "", "not readable by us"),
]
REP_INV8 = [  # company, what a paper names (reported), papers, the first-tier rows it fills: (substring of the date or the kind)
    ("Fervo Energy", "round of 2022: DCVC (lead); round of early 2024: Devon Energy (lead), Galvanize Climate Solutions, John Arnold, Liberty Mutual Investments, Marunouchi Innovation Partners, Mercuria, Mitsubishi Heavy Industries; December 2024: Capricorn's Technology Impact Fund II (lead); Series E: B Capital (lead), Google, Breakthrough Energy Ventures", "R11, R12, R13, R14", ("Series C",)),
    ("Quaise Energy", "Series A of 2022: Safar Partners (lead), Prelude Ventures, The Engine; as expanded: TechEnergy Ventures (lead of the added sum), HostPlus, Xplorer Capital; Series B: Prelude Ventures (lead of the first close), JERA, Idemitsu Kosan, Nabors Industries", "R20, R21, R1, R2", ("2022-01-24", "2026-06-30")),
    ("Zanskar", "Series C: Spring Lane Capital (lead), Obvious Ventures, Union Square Ventures, Lowercarbon Capital", "R5", ()),
    ("Mazama Energy", "new capital with a Series B: Centaurus Capital and Doerr Capital (leads), ConocoPhillips, Shell Ventures, Khosla Ventures, Gates Frontier", "R15", ()),
    ("Sage Geosystems", "Series B: Ormat Technologies and Carbon Direct Capital (leads); Series A: Chesapeake Energy (lead), Arch Meredith, Helium-3 Ventures, Virya, Nabors Industries, Ignis Energy", "R6, R18, R19", ()),
    ("XGS Energy", "Series A of 2024: Valo Ventures and VoLo Earth Ventures (leads); round of 2025: Aligned Climate Capital, ClearSky, ClimateIC, WovenEarth Ventures", "R7, R8", ("2024-05-21", "2025-03-27")),
    ("Eavor Technologies", "equity round of 2023: OMV AG (lead), Canada Growth Fund, Japan Energy Fund, Monaco Asset Management, Microsoft's Climate Innovation Fund", "R9", ()),
    ("GA Drilling", "round of USD 44.1 million: TomEnterprise (lead), Underground Ventures, Nabors Industries", "R3", ("undated on its page",)),
    ("Hephae Energy Technology", "Series A: Susquehanna Sustainable Investments and Underground Ventures (leads); new: alfa8, Baruch Future Ventures, Centaurus Capital, Elemental Impact, Exa Ventures, Future Ventures, the Grantham Foundation, New System Ventures, True North Institute; existing: Nabors Industries", "R4", ("2026-06-30",)),
    ("TerraWave Energy", "seed: Square One Labs (lead), Ormat New Ventures, Doral Energy-Tech Ventures, Trust Ventures", "R17", ("2026-12",)),
    ("TerraFerno", "seed: Underground Ventures and alfa8 (leads), the Grantham Foundation, Susquehanna Sustainable Investments, Sunna Ventures, Nomadic Venture Partners", "R16", ()),
    ("Critical Energy", "a raise of June 2026: the lead and investors are on papers not readable by us", "R24", ()),
]
COND8 = {  # link -> column -> the cell as page 23 prints it
    "wells drilled a year": {"the_date_that_tells": "through 2027: wells spudded for the eight blocks, and the leader's capital spending each quarter"},
}
KIND_OF_8 = collections.OrderedDict([  # the ten suppliers of the proofs' table by kind; 400C Energy stands in two kinds, as the kinds' file has it
    ("measurement tools and downhole electronics", ("Hephae Energy Technology", "Ozark Integrated Circuits", "Teverra")),
    ("completion hardware: sleeves, flow control, well integrity", ("TerraFerno", "GTO Technologies", "400C Energy")),
    ("stimulation", ("Eden GeoPower", "400C Energy")),
    ("drilling with no bit, or a new drive", ("TerraWave Energy", "GA Drilling")),
    ("surface power units", ("Critical Energy",)),
    ("exploration software and sites", ("Teverra",)),
])
WINDOW_8 = {"measurement tools and downhole electronics": "cooling", "completion hardware: sleeves, flow control, well integrity": "the developer's own work", "stimulation": "the developer's own work",
            "drilling with no bit, or a new drive": "the developer's own work", "surface power units": "neither", "exploration software and sites": "neither"}


def _aftertax8(cost, rev, om, years, price, inp, sched, carry):
    """Return on the whole cost of one kilowatt after federal tax, the credit sold, under a schedule of depreciation in per cent a year; carry: a year's tax loss is carried to later years."""
    credit = inp["credit_rate"] / 100.0 * cost
    basis = cost - inp["credit_basis_reduction"] / 100.0 * credit
    flows, loss = [-cost + price * credit], 0.0
    for y in range(1, years + 1):
        dep = basis * sched[y - 1] / 100.0 if y <= len(sched) else 0.0
        ti = rev - om - dep
        if carry:
            ti += loss
            loss = min(0.0, ti)
        flows.append(rev - om - inp["rate_tax"] / 100.0 * max(0.0, ti))
    return irr(flows)


def _own8(cost, rev, om, inp, debt, price, sched, carry):
    """One kilowatt with the loan and the credit together: own money in, the cash left each year after the payment and federal tax, and the return on own money over the loan's 15 years."""
    credit = inp["credit_rate"] / 100.0 * cost
    basis = cost - inp["credit_basis_reduction"] / 100.0 * credit
    own = cost - debt - price * credit
    r = inp["rate_loan"] / 100.0
    pay = debt / _annuity(inp["rate_loan"], 15)
    bal, loss, cash = debt, 0.0, []
    for y in range(1, 16):
        interest = bal * r
        bal -= pay - interest
        dep = basis * sched[y - 1] / 100.0 if y <= len(sched) else 0.0
        ti = rev - om - interest - dep
        if carry:
            ti += loss
            loss = min(0.0, ti)
        cash.append(rev - om - pay - inp["rate_tax"] / 100.0 * max(0.0, ti))
    return own, cash, (irr([-own] + cash) if own > 0 else None), pay


def v8():
    """Every worked figure that is new in version 8."""
    import statistics
    M7 = v7()
    inp, rev = M7["inputs"], M7["rev_kw"]
    V = collections.OrderedDict()
    rc = read("rounds_class")
    scope = lambda r: r["status_v5"] in ("core", "in scope, not proven")
    tier = [r for r in rc if scope(r) and r["in_first_tier"] == "yes"]
    tot = sum(float(r["first_tier_usd_million"]) for r in tier)
    fervo = sum(float(r["first_tier_usd_million"]) for r in tier if r["company"] == "Fervo Energy")
    V["tier"] = (tot, fervo)
    # fault 1: one list of Series B rounds, Quaise's offering of 2026 in it
    sb4 = sorted(float(r["first_tier_usd_million"]) for r in tier if "Series B" in r["kind_as_the_page_words_it"])
    q = [float(r["first_tier_usd_million"]) for r in tier if r["company"] == "Quaise Energy" and r["date"] == "2026-06-30"]
    sb5 = sorted(sb4 + q)
    V["series_b"] = (sb5, statistics.median(sb5), statistics.median(sb4))
    # fault 3: the weakest first-year cover of the downside rows
    pay43, pay48 = 4300.0 / _annuity(inp["rate_loan"], 15), 4800.0 / _annuity(inp["rate_loan"], 15)
    V["cover"] = ((rev - COSO_OM6) / pay43, (rev - COSO_OM6) / pay48, pay43, pay48)
    # fault 4 and Part 3, 4: sources and uses for Cape Station's 499 MW by quarter to the end of June 2028
    q4 = sum(GUIDED_QUARTER) / 2.0
    run = OPLOSS_Q3_8 - STOCKCOMP_Q3_8
    su = collections.OrderedDict()
    for label, kw2 in (("5500", 5500.0), ("7000", 7000.0)):
        whole = 99.0 * 7000.0 / 1000.0 + 400.0 * kw2 / 1000.0
        finish = whole - FERVO_PPE
        later = (finish + PAYABLES_8 - q4) / 6.0
        cash, rows = FERVO_CASH, []
        for i, qn in enumerate(QUARTERS_8):
            capex = q4 if i == 0 else later
            debt = (DEBT_CURRENT_8 / 4.0 if i < 4 else 0.0) + (MERCURIA_DRAWN_8 if qn == "2027 Q4" else 0.0)
            cash = cash - capex - run - debt
            rows.append((qn, capex, run, debt, cash))
        su[label] = {"whole": whole, "finish": finish, "later": later, "rows": rows, "end": cash}
    V["su"] = su
    V["su_fixed"] = (q4, run, 7 * run, PAYABLES_8, DEBT_CURRENT_8 + MERCURIA_DRAWN_8)
    credit1 = 0.30 * 99.0 * 7000.0 / 1000.0
    V["su_other"] = (82.7 + 70.0, credit1, 0.90 * credit1, 0.95 * credit1, LOAN["p400_costs"])
    V["su_with"] = collections.OrderedDict((label, (su[label]["end"] + 152.7 + 0.90 * credit1, su[label]["end"] + 152.7 + 0.90 * credit1 + LOAN["p400_costs"])) for label in su)
    V["capex_2026"] = CAPEX_2026_8 + (sum(CAPEX_2026_8),)
    # fault 7 and Part 3, 4: the tax class, and the loan and the credit together
    sl15 = [100.0 / 15.0] * 15
    at = collections.OrderedDict()
    for name, sched, carry in (("5-year class, no loss carried", MACRS5_8, False), ("5-year class, a year's loss carried to later years (a further assumption)", MACRS5_8, True)):
        row = []
        for years in (15, 30):
            for cost in (inp["cost_expected"], inp["cost_target"]):
                row.append(_aftertax8(cost, rev, inp["operating_cost"], years, inp["credit_price_b"], inp, sched, carry))
        at[name] = row
    V["aftertax5"] = at
    V["aftertax15_check"] = [_aftertax8(c, rev, inp["operating_cost"], 15, inp["credit_price_b"], inp, sl15, False) for c in (inp["cost_expected"], inp["cost_target"])]
    own = collections.OrderedDict()
    for cost in (inp["cost_expected"], inp["cost_target"]):
        for name, sched, carry in (("straight line over 15 years", sl15, False), ("5-year class, no loss carried", MACRS5_8, False), ("5-year class, loss carried", MACRS5_8, True)):
            o, cash, ret, pay = _own8(cost, rev, inp["operating_cost"], inp, 4300.0, inp["credit_price_b"], sched, carry)
            own[(cost, name)] = (o, cash[0], cash[-1], sum(cash) / 15.0, ret)
    V["own"] = own
    pref_kw = PREF_PAID_8 * 1e6 / 99000.0
    pref_year = PREF_OWED6 * 1e6 / 99000.0 / 15.0
    left_pretax = rev - inp["operating_cost"] - pay43
    V["pref"] = (pref_kw, pref_year, left_pretax, left_pretax - pref_year)
    # fault 5: one sale on two megawatt figures
    price, mw_f, mw_g = BLUE_MOUNTAIN_8
    V["blue"] = (price * 1000.0 / mw_f, price * 1000.0 / mw_g, PLANT56982_2025[0] / 744.0)
    # Part 3, 5: megawatts by buyer
    sce = 384.0 - 48.0
    V["buyers"] = (sce, 460.0 - sce, 396.0 + 115.0, 396.0 + 115.0 + sce, 100.0 * (396.0 + 115.0 + sce) / 1054.0, 100.0 * (396.0 + 115.0) / 1054.0, 100.0 * sce / 1054.0)
    # fault 13: months from the last dated entry of money, one treatment
    V["months"] = ((2026 - 2022) * 12 + (12 - 5), (2026 - 2022) * 12 + (12 - 3))
    # Part 3, 2: the floor with stated foreign-currency sums converted
    memo = [r for r in read("memo_currency") if r["company"] == "TLS Geothermics"]
    conv = [float(r["sum"]) * float(r["rate"]) for r in memo]
    V["converted"] = (conv, sum(conv), tot + sum(conv), 100.0 * fervo / (tot + sum(conv)))
    # Part 3, 3: how much of the first tier names an investor once the papers' names are added (reported in part)
    bare = [r for r in tier if not r["investors"].strip()]
    fills = dict((c, keys) for c, _, _, keys in REP_INV8)
    filled = [r for r in bare if any(k in r["date"] or k in r["kind_as_the_page_words_it"] for k in fills.get(r["company"], ()))]
    left = [r for r in bare if r not in filled]
    usd_left = sum(float(r["first_tier_usd_million"]) for r in left)
    V["coverage_reported"] = (len(tier), len(bare), len(filled), len(left), sum(float(r["first_tier_usd_million"]) for r in filled), usd_left, 100.0 * usd_left / tot,
                              ["%s %s" % (r["company"], r["date"]) for r in left])
    # Part 3, 6: a fleet of tools against the wells, as tools times days in use
    V["tools"] = [(w, w * DAYS_TOOL_8, w * DAYS_TOOL_8 / 365.0) for w in (21.0, 40.0, 105.5)]
    V["fleet"] = [(n, n * 365.0 / DAYS_TOOL_8, n * 500.0 * 8760.0 / 1e6) for n in FLEET_8]
    # Part 3, 7: the second market, hot and high-pressure exploratory wells a year in the Gulf of Mexico, 2000 to 2016 [S405]
    V["gom"] = (25 / 17.0, 667 / 17.0)
    # Part 3, 6: the six kinds, counted from the rows of the proofs' file
    sp = dict((r["company"].replace(" (n)", ""), r) for r in read("suppliers_proofs"))
    kinds = collections.OrderedDict()
    for kind, names in KIND_OF_8.items():
        cells_ = [v for n in names for k, v in sp[n].items() if k != "company"]
        kinds[kind] = (len(names), len(cells_), len([c for c in cells_ if "shown" in c]), len([c for c in cells_ if "reported" in c]),
                       len([c for c in cells_ if "shown" not in c and "reported" not in c]), WINDOW_8[kind])
    V["kinds"] = kinds
    # Part 3, 6: the seed list by the size of the last round on a page, beside a cheque of USD 0.5 to 3 million
    fc = read("firstcheck_table")
    where = []
    for r in fc:
        m = r["last_round_sum"].replace("USD ", "").replace(" million", "")
        try:
            s_ = float(m)
        except ValueError:
            continue
        where.append((r["company"], s_, r["last_round_date"], 100 * 0.5 / s_, 100 * 3.0 / s_))
    V["where"] = sorted(where, key=lambda x: x[1])
    V["where_none"] = len(fc) - len(where)
    # the scope tests, counted again from the map file
    seg = read("map_segments", every=True)
    st = collections.Counter(r["status_v5"] for r in seg)
    V["names"] = (len(seg), st["core"], st["in scope, not proven"], st["annex: another business"],
                  len(seg) - st["core"] - st["in scope, not proven"] - st["annex: another business"] - st["known by report only: in no first-tier count"], dict(st))
    return V


def _setrows8(name, fn, note, cols=(), newrows=(), key=None):
    """One data file written again under its name: cells changed by fn(row), columns added at the right, rows added once by their key cell; none renamed or removed.
    A file carries one note of version 8: an earlier wording of this version's own note is replaced by _notes8, and no note of an earlier version is touched."""
    global _notes
    _notes_all = _notes
    if note and note.startswith("Version 8:"):
        _notes = lambda nm: [n for n in _notes_all(nm) if not n.startswith("Version 8:") or n == note]
    try:
        _setrows8_do(name, fn, note, cols, newrows, key)
    finally:
        _notes = _notes_all


def _setrows8_do(name, fn, note, cols=(), newrows=(), key=None):
    rows = read(name, every=True)
    head = list(rows[0].keys())
    newcols = [c for c in cols if c not in head]
    key = key or head[0]
    have = set(r[key] for r in rows)
    for nr in newrows:
        if nr[key] not in have:
            rows.append(dict((k, nr.get(k, "")) for k in head))
    out = []
    for r in rows:
        r = dict(r)
        for c in newcols:
            r[c] = ""
        fn(r)
        out.append([r[k] for k in head + newcols])
    notes = _notes(name)
    if note and note not in notes:
        notes.append(note)
    write(name, head + newcols, out, notes)


def _mendrows8(name, fn, note, cols=()):
    """The one mend of version 8: cells changed by fn(row) where a ruling names the cell, columns ending _v8 added at the right; no column renamed, moved or removed.
    A file carries one note of the mend: an earlier wording of it is replaced, and no other note is touched."""
    global _notes
    _notes_all = _notes
    _notes = lambda nm: [n for n in _notes_all(nm) if not n.startswith("Version 8, the mend:")]
    try:
        _setrows8_do(name, fn, note, cols)
    finally:
        _notes = _notes_all


def _renote8(name, old, new):
    """One note of a file reworded where a ruling names it. Fails loudly if no note holds the old words and none holds the new."""
    rows = read(name, every=True)
    head = list(rows[0].keys())
    notes = _notes(name)
    if not any(old in n for n in notes):
        if any(new in n for n in notes):
            return
        raise SystemExit("no note of %s holds: %s" % (name, old))
    write(name, head, [[r[k] for k in head] for r in rows], [n.replace(old, new) for n in notes])


def _mend8(V):
    """The data files' part of the one mend of version 8 (29 December 2026), by the rulings on the proof's rows and the second readers' marks."""
    # proof rows 8 and 11: the beliefs file as page 22 prints it
    def belfix(r):
        if r["id"] == "V3":
            r["what_would_settle_it"] = "a second developer with blocks under construction"
        if r["id"] == "D2":
            r["what_would_settle_it"] = r["what_would_settle_it"].replace("the eight blocks that serve Google", "the eight blocks it calls Cape Google 400")
    _mendrows8("beliefs_table", belfix, "Version 8, the mend: belief V3's settling fact names no company and no year, as page 22 prints it; belief D2's eight blocks are worded as the company's release words them (geothermal_2026_unit_inputs.csv).")

    # proof rows 13 and 24: 400C Energy's own account on its own page; GTO Technologies' founder as each page read prints him
    def toolfix(r):
        if r["company"] == "400C Energy":
            r["a_named_customer"] = r["a_named_customer"].replace("[S243]", "[S261]")
            r["sources"] = "S261" if r["sources"] == "S243" else r["sources"]
        if r["company"] == "GTO Technologies":
            r["people"] = "Will Fleckenstein, a founder by the school's page, written William Fleckenstein in the company's paper, and Patrick Mays, of Lakewood, Colorado [S347, S388]"
    _mendrows8("toolmakers_rows", toolfix, "Version 8, the mend: 400C Energy's own account is cited to its own page (S261); GTO Technologies' founder is named as each page read prints him.")

    # proof row 15: the two blanks of page 15, in the wording of page 2
    def cardfix(r):
        if r["company"] == "Mazama Energy":
            r["place_v8"] = "not readable by us: its own site; reported: based in Frisco, Texas (R15)"
            r["founded_v8"] = "not readable by us: its own site; reported: launched in 2023, the paper's word (R15)"
        if r["company"] == "XGS Energy":
            r["founded_v8"] = "not readable by us: its own site"
    _mendrows8("startups_card", cardfix, "Version 8, the mend: place_v8 and founded_v8 hold the blank as page 15 prints it for Mazama Energy and XGS Energy, whose own sites our reader may not open: 'not given on the pages read' in the checked record says the pages read are silent, and a company's place and year would stand on its own site.",
               cols=("place_v8", "founded_v8"))

    # proof row 16: the six companies were put through the tests of page 3
    def teamfix(r):
        r["tests_of_page_3_v8"] = "a team, not a company: not put through the tests" if "team" in r["team"] else "put through the tests of page 3 (geothermal_2026_candidates_tests.csv): not in scope"
    _mendrows8("seedlist_teams", teamfix, "Version 8, the mend: tests_of_page_3_v8 replaces what scope_tests_v6 says: the six companies of this file were put through the tests of page 3 in version 8 and none is in scope; the two teams were not.",
               cols=("tests_of_page_3_v8",))

    # proof rows 17 and 18: the dates and the reported total the pages print
    def cofix(r):
        if r["company"] == "Eden GeoPower":
            r["status_line_date_v8"] = "2024-02-13"
        if r["company"] == "Ozark Integrated Circuits":
            r["status_line_date_v8"] = "2025-05"
        if r["company"] == "Zanskar":
            r["reported_total_v8"], r["reported_gap_to_first_tier_usd_million_v8"] = "USD 180 million of equity in all [R29]", "23.0"
    _mendrows8("companies_table", cofix, "Version 8, the mend: status_line_date_v8 holds the date pages 15 and 19 print where it is later than status_line_date (Eden GeoPower, Ozark Integrated Circuits); reported_total_v8 and its gap hold Zanskar's reported total as geothermal_2026_gaps_known.csv has it. A blank in these columns means the earlier column stands.",
               cols=("status_line_date_v8", "reported_total_v8", "reported_gap_to_first_tier_usd_million_v8"))

    # proof row 5: the wells file's cell beside the words page 5 prints for the preprint
    def wellfix(r):
        if any(v == "the company, in a paper of September 2024" for k, v in r.items() if not k.endswith("_v8")):
            r["who_reports_as_page_5_prints_it_v8"] = "a preprint of September 2024, not peer reviewed, by three authors, two of them the founders (S323)"
    _mendrows8("wells_tests", wellfix, "Version 8, the mend: who_reports_as_page_5_prints_it_v8 holds the words page 5 prints for the paper of September 2024: a preprint, not peer reviewed, by three authors, two of them the company's founders (S323). A blank means the earlier column stands.",
               cols=("who_reports_as_page_5_prints_it_v8",))

    # the megawatts file: the third header line no longer says that no subtraction is made
    _renote8("megawatts_account", "Southern California Edison's and Calchoice's megawatts stay 'no page says' in every file and on every page: no subtraction is made for one buyer alone.",
             "Southern California Edison's and Calchoice's megawatts stay 'no page says' as a page's own figure; since version 8 a subtraction of ours for each stands beside it, called ours.")

    # the chart maker's points: the labels of page 8, and the headline figures of page 11 in the file its figure draws
    lab = {"left to spend on Cape Station's 499 MW (99 MW of Phase I, 33 of them operating, and 400 MW of Phase II): our first sum": "a bound that cannot hold, kept to show the span: left to spend on the 499 MW if nothing had been spent beyond the sum placed in service",
           "cash short of it": "cash short of that bound",
           "left to spend on the same 499 MW: our second sum": "left to spend, our sum, on one assumption: all of that net plant is on these 499 MW",
           "cash over it": "cash over it (a minus sign: short)"}
    seen = []

    def fundfix(r):
        if r["line"] in lab:
            r["label_on_page_8_v8"] = lab[r["line"]]
            seen.append(r["line"])
    _mendrows8("fervo_funding", fundfix, "Version 8, the mend: label_on_page_8_v8 holds the words page 8 prints for the two sums: the first is a bound that cannot hold, the second is our sum on one assumption. A blank means the line's own words stand.",
               cols=("label_on_page_8_v8",))
    if len(seen) != len(lab):
        raise SystemExit("fervo_funding: %d of %d lines found for the labels of page 8" % (len(seen), len(lab)))
    sce, cal, goog, two, two_share, goog_share, sce_share = V["buyers"]
    hit = []

    def buyfix(r):
        if r["seller"] == "Fervo Energy" and r["buyer"] == "Google" and r["mw"] == "396":
            r["google_megawatts_under_contract_our_sum_v8"] = "%.0f" % goog
            r["two_largest_buyers_share_of_1054_percent_our_sum_v8"] = "%.1f" % two_share
            hit.append(1)
        if r["seller"] == "Fervo Energy" and r["mw"] == "658":
            r["southern_california_edison_megawatts_our_subtraction_v8"] = "%.0f" % sce
            hit.append(2)
    _mendrows8("contracts_buyers", buyfix, "Version 8, the mend: three columns hold the figures of page 11's headline, each ours and on no page: Google's %.0f MW (our sum of 396 and its 115 inside the row of the six earlier contracts), Southern California Edison's %.0f MW (our subtraction, 384 less Clean Power Alliance's 48) and the two buyers' share of the 1,054 MW under contract (%.0f over 1,054). Each stands once, on the row it belongs to; the same sums are in geothermal_2026_megawatts_account.csv."
               % (goog, sce, two), cols=("google_megawatts_under_contract_our_sum_v8", "southern_california_edison_megawatts_our_subtraction_v8", "two_largest_buyers_share_of_1054_percent_our_sum_v8"))
    if sorted(hit) != [1, 2]:
        raise SystemExit("contracts_buyers: the two rows of the headline's figures were not found once each")


def build_v8():
    f1 = lambda x: "%.1f" % x
    # the sources that are new: each a page a checked row of 29 December 2026 was read on
    def nosrc(r):
        pass
    srows = [dict(id=i, publisher=p_, title=t_, address=a_, date=d_, kind=k_, date_read="2026-12-29", title_from="a description of ours: the page's own title was not kept") for i, p_, t_, a_, d_, k_ in SRC8]
    srows += [dict(id=i, publisher=p_, title=t_, address=a_, date=d_, kind="press, reported tier", date_read="2026-12-29", title_from="a description of ours: the page's own title was not kept") for i, p_, t_, a_, d_ in RSRC8]
    _setrows8("sources_list", nosrc, "Version 8: S430 to S442 and R33 to R36 are the pages of the checked rows of 29 December 2026 that the thesis cites; each title is a description of ours.", newrows=srows, key="id")
    # the candidates and their tests, once in a file; the same rows stand in the map file
    V0 = CAND8
    write("candidates_tests", ["name", "where_the_name_came_from", "product_sentence", "product_source", "test_1_work_in_the_united_states", "test_1_source", "test_2_private_round_or_offering", "test_2_source",
                               "test_3_dated_page_within_four_years", "test_3_source", "status"], [list(x) for x in V0],
          ["The names that came from the four stated sources of candidates and had not been put to the tests, with Canopus Drilling Solutions, tested again on its own page: each with the product sentence and the three tests, pass, fail, not decided or a dash where an earlier failure ends the row.",
           "The sources of candidates: the Department of Energy's lists and project pages, the release of Alberta's agency of 7 July 2026, the portfolio pages of the investors found in two or more companies, and the abstracts submitted for the workshop of February 2027. The same rows stand in geothermal_2026_map_segments.csv, which holds every name.",
           "Two clauses of the rule decide these rows: a federal project or an award to build a tool is not a product on offer, so the product sentence is decided on the company's own page; and an established oilfield supplier, by its own account in that trade for twenty years or more, is named beside the map and counted nowhere."])
    seg_new = []
    for n, came, prod, psrc, t1, s1, t2, s2, t3, s3, status in CAND8:
        seg_new.append({"company": n, "card": "none", "on_the_map": "no", "test_product": prod, "test_product_source": psrc, "test_1_work_in_the_united_states": t1, "test_1_source": s1,
                        "test_2_private_round_or_offering": t2, "test_2_source": s2, "test_3_dated_page_within_four_years": t3, "test_3_source": s3, "status_v5": status, "counted_in_scope": "no"})
    cand = dict((x[0], x) for x in CAND8)

    def segfix(r):
        if r["company"] == "Canopus Drilling Solutions":
            x = cand[r["company"]]
            r["test_product"], r["test_product_source"], r["test_1_source"], r["status_v5"] = x[2], x[3], x[5], x[10]
            r["test_2_private_round_or_offering"], r["test_2_source"], r["test_3_dated_page_within_four_years"], r["test_3_source"] = "-", "", "-", ""
    _setrows8("map_segments", segfix, "Version 8: seven names from the stated sources of candidates were put to the tests (geothermal_2026_candidates_tests.csv), and Canopus Drilling Solutions was tested again on its own page, which says its offer is built for the shallow heating and cooling market; 68 names in all.",
              newrows=seg_new, key="company")
    V = v8()
    names, core, np_, annex, leftout, st = V["names"]

    def scfix(r):
        if r["what"] == "names looked at and left out":
            r["value"] = str(leftout)
        if r["what"] == "names put to the tests":
            r["value"] = str(names)
    _setrows8("scope_counts", scfix, "Version 8: 68 names put to the tests and 29 left out, with the seven candidates of geothermal_2026_candidates_tests.csv; the companies in scope are 27 as before. In the thesis of 24 pages the range of ours beside the floor is on page 13, not the page 12 of an earlier note.",
              newrows=[{"what": "the floor with stated foreign-currency sums converted (two sums of TLS Geothermics in euros)", "value": f1(V["converted"][2]), "unit": "USD million", "source": "charts/geothermal_2026_memo_currency.csv", "tier": "first, converted by us"}], key="what")
    # the conditions, the committee's file, the median
    def condfix(r):
        for k, v in COND8.get(r["link"], {}).items():
            r[k] = v
        if r["link"] == "money and wires for what is contracted":
            r["the_case_for"] = ("by our sum the cash is USD 515.2 million over what Cape Station's 499 MW have left to cost, if all of the whole company's net plant is on them and Phase II costs USD 5,500 a kW; "
                                 "USD %s million is left at the end of June 2028 after running costs, payables and debt due, on the assumptions of page 8, the funding bridge" % f1(V["su"]["5500"]["end"]))
            r["the_case_against"] = ("at USD 7,000 a kW for Phase II the same sum is USD 84.8 million short, and USD %s million short at the end of June 2028 on the uses of page 8, the funding bridge, before loans not drawn, the credit's sale and the federal loan; "
                                     "559 MW of the earlier contracts have no block under construction, if the eight blocks beyond Phase I are Google's and Phase I's 99 MW all serve the earlier contracts; rights for about 300 MW of Google's 396" % f1(-V["su"]["7000"]["end"]))
    _setrows8("conditions_kind", condfix, "Version 8: belief V1's date is that of the beliefs' page (wells spudded through 2027, capital spending each quarter); the money's row rests on the sources and uses of geothermal_2026_sources_uses.csv and no longer on a sum in which nothing had been spent beyond the sum placed in service.")

    def medfix(r):
        if r["line"] == "the median Series B counted in this thesis":
            r["result"] = f1(V["series_b"][1])
            r["how"] = "USD million; the five rounds counted as Series B for the 27 companies in scope: " + ", ".join(f1(x) for x in V["series_b"][0]) + "; Quaise Energy's offering of 30 June 2026 is in the list because its investor's exhibit calls its own funding part of the Series B (S220); without it the median of four is " + f1(V["series_b"][2])
    _setrows8("conditions_sums", medfix, "Version 8: the median Series B is of five rounds, Quaise Energy's offering of 2026 among them: 97.0; of the four without it, 63.5.")

    def comfix(r):
        if r["number"].startswith("cover of the federal loan"):
            r["worst_case_on_a_page"] = "0.72 on USD 4,800 in year 1 with Coso's operating cost; 1.10 if the price rises 2% a year"
        if r["number"].startswith("cash against what Cape Station"):
            r["headline_case"] = "515.2 over, if all of the whole company's net plant is on these megawatts and Phase II costs USD 5,500 a kW; %s left at the end of June 2028 after running costs, payables and debt due" % f1(V["su"]["5500"]["end"])
            r["worst_case_on_a_page"] = "84.8 short if Phase II costs USD 7,000 a kW; %s short at the end of June 2028 on the same uses, before loans not drawn, the credit's sale and the federal loan" % f1(-V["su"]["7000"]["end"])
        if r["number"].startswith("operating geothermal plant sold or agreed"):
            r["headline_case"] = r["headline_case"].replace("on four bases", "on five bases")    # the mend: Blue Mountain stands on two bases since version 8, so three sales stand on five
    _setrows8("committee_page", comfix, "Version 8: the cover's worst case is the downside table's weakest first year, 0.72; the cash row's worst case is the sum at USD 7,000 a kW and the sources and uses to the end of June 2028, not a sum in which nothing had been spent; the three sales stand on five bases, Blue Mountain on two (geothermal_2026_plant_sales.csv).")
    # one sale on two megawatt figures
    BLUE_BASIS = "22 under 'Generating capacity (MW)' in the buyer's annual report for 2025: generally gross generating capacity less auxiliary power, by its footnote"

    def bluefix(r):
        if r["sale"] == "Blue Mountain, the same price on generating capacity":
            r["basis_of_the_mw"] = BLUE_BASIS     # the mend (the mark of E48): the footnote's 'generally' is kept
    _setrows8("plant_sales", bluefix, "Version 8: Blue Mountain stands on two figures of its buyer: 'a 20MW facility' (S51, S353) and 22 under 'Generating capacity (MW)', generally gross less auxiliary power by the table's footnote (S353); the EIA's inventory gives three generators of 15 MW of nameplate each (T4), which divides nothing here. The sales are three, on five bases.",
              newrows=[{"sale": "Blue Mountain, the same price on generating capacity", "when": "closed 2025-06-18", "status": "closed", "price_usd_million": "88.7", "mw": "22.0", "usd_per_kw": "%.0f" % V["blue"][1],
                        "basis_of_the_mw": BLUE_BASIS, "note": "the same sale as the row on 20 MW; in no range of the thesis's headline",
                        "source": "S353", "kind_of_row": "a sale", "what_the_price_buys_v6": "a geothermal plant or a share of one", "geothermal_megawatts_alone_v6": "yes"}], key="sale")
    # megawatts by buyer, by our subtraction
    sce, cal, goog, two, two_share, goog_share, sce_share = V["buyers"]

    def mwfix(r):
        if r["contract"] == "Southern California Edison":
            r["megawatts_by_our_subtraction_v8"] = "%.0f: 384 less Clean Power Alliance's 48" % sce
        if r["contract"] == "Calchoice":
            r["megawatts_by_our_subtraction_v8"] = "%.0f: 460 less 336" % cal
    _setrows8("megawatts_account", mwfix, "Version 8: megawatts_by_our_subtraction_v8 holds Southern California Edison's and Calchoice's megawatts, each a subtraction of ours and on no page; two rows of sums of ours were added.",
              cols=("megawatts_by_our_subtraction_v8",),
              newrows=[{"contract": "Google's two contracts together", "megawatts": "%.0f" % goog, "whose_join": "our sum: 396 + 115", "source": "S14, S423"},
                       {"contract": "The two largest buyers together", "megawatts": "%.0f, %.1f%% of 1,054" % (two, two_share), "whose_join": "our sum: Google's 511 and Southern California Edison's 336, itself our subtraction", "source": "S14, S201, S423, S426"}], key="contract")
    # the seed list: one treatment of the months, the award as the agency writes it, the cheque beside the round
    where = dict((x[0], x) for x in V["where"])

    def fcfix(r):
        if r["company"] == "GreenFire Energy":
            r["months_since_last_round_to_december_2026_v6"], r["month_of_last_round_v6"] = str(V["months"][0]), "2022-05"
            r["public_awards_note_v7"] = "the months run from the strategic investment of 3 May 2022 (S233), the last dated entry of money on a page read, as for Criterion Energy Partners"
        if r["company"] == "Rodatherm Energy":
            r["public_awards_note_v7"] = "funding of $8,000,000 from Emissions Reduction Alberta toward a project of $46,400,000 at Milford, Utah, by the agency's release of 7 July 2026 (S430); the release names no currency: read by us as Canadian dollars, the agency being Alberta's; in no sum in US dollars"
        if r["company"] == "400C Energy":     # the mend (proof row 12): one account of the award on pages 2, 13 and 19 and here
            r["public_awards_note_v7"] = "not readable by us: the Department's list names the company and gives no sum (S217); the company's page that gives it is on a path of its own site, /media, that is closed to our reader, the rest of its site being read"
        if r["company"] in where:
            r["last_round_usd_million_v8"], r["cheque_of_usd_0_5_million_percent_of_the_round_v8"], r["cheque_of_usd_3_million_percent_of_the_round_v8"] = f1(where[r["company"]][1]), f1(where[r["company"]][3]), f1(where[r["company"]][4])
    _setrows8("firstcheck_table", fcfix, "Version 8: GreenFire Energy's months run from its strategic investment of May 2022, the treatment used for Criterion Energy Partners; Rodatherm Energy's award is worded as the agency's release gives it; 400C Energy's award has one account, that of pages 2, 13 and 19; three columns set a cheque of USD 0.5 to 3 million beside the last round with a sum on a page.",
              cols=("last_round_usd_million_v8", "cheque_of_usd_0_5_million_percent_of_the_round_v8", "cheque_of_usd_3_million_percent_of_the_round_v8"), key="company")
    # the tax class beside the straight line
    def atfix(r):
        if not r.get("depreciation_v8"):
            r["depreciation_v8"] = "" if r["case"].startswith("before tax") else "straight line over 15 years, an assumption of ours; no loss carried"
    at_new = []
    for name, row in V["aftertax5"].items():
        at_new.append(dict(zip(["case", "operating_cost_usd_per_kw_year", "credit_price_usd_per_dollar", "return_15_years_at_7000_percent", "return_15_years_at_5500_percent", "return_30_years_at_7000_percent", "return_30_years_at_5500_percent", "depreciation_v8"],
                               ["after federal tax at 21%, the credit sold by transfer: " + name, "160.0", "0.90"] + [f1(x) for x in row] + [name + "; rates of Publication 946, Table A-1 (S441)"])))
    rows_at = read("unit_aftertax", every=True)
    head_at = list(rows_at[0].keys()) + (["depreciation_v8"] if "depreciation_v8" not in rows_at[0] else [])
    have_at = set(r["case"] for r in rows_at)
    out_at = []
    for r in rows_at + [x for x in at_new if x["case"] not in have_at]:
        r = dict(r)
        r.setdefault("depreciation_v8", "")
        atfix(r)
        out_at.append([r[k] for k in head_at])
    notes_at = _notes("unit_aftertax")
    n8 = "Version 8: depreciation_v8 names each row's schedule. The 5-year class is our reading of Publication 946 (2025), which lists certain geothermal property and facilities under sections 45Y and 48E placed in service after 2024 as 5-year property (S441); its rates are 20.00, 32.00, 19.20, 11.52, 11.52 and 5.76 per cent. No special allowance is taken."
    if n8 not in notes_at:
        notes_at.append(n8)
    write("unit_aftertax", head_at, out_at, notes_at)
    # sources and uses, by quarter
    su_rows = []
    q4, run, run7, payables, debt_due = V["su_fixed"]
    for label in ("5500", "7000"):
        s = V["su"][label]
        su_rows.append(["Phase II at USD %s a kW" % label, "start", "cash and equivalents, 30 September 2026", f1(FERVO_CASH), "the quarterly report", "S202"])
        su_rows.append(["Phase II at USD %s a kW" % label, "all", "cost left to finish Cape Station's 499 MW: the whole cost, %s, less the plant on the balance sheet, 1,491.7" % f1(s["whole"]), f1(s["finish"]), "ours: an assumption, all of the whole company's net plant is on these megawatts", "S14, S201, S202"])
        su_rows.append(["Phase II at USD %s a kW" % label, "all", "capital spending accrued and not yet paid at 30 September 2026", f1(payables), "the quarterly report; that it is paid from the cash in these quarters is our assumption", "S202"])
        for qn, capex, r_, debt, cash in s["rows"]:
            su_rows.append(["Phase II at USD %s a kW" % label, qn, "capital spending in the quarter", f1(capex), "the middle of the company's approximately 450.0 to 500.0" if qn == "2026 Q4" else "ours: the rest of the cost and the payables, level over six quarters", "S14, S202" if qn == "2026 Q4" else ""])
            su_rows.append(["Phase II at USD %s a kW" % label, qn, "running costs in the quarter", f1(r_), "ours: the third quarter's operating loss, 43.7, less stock-based compensation, 13.8, held level; no revenue of Phase I is taken", "S202"])
            if debt:
                su_rows.append(["Phase II at USD %s a kW" % label, qn, "debt due in the quarter", f1(debt), "the current portion of long-term debt, 18.7, level over four quarters (our assumption)" if qn != "2027 Q4" else "the Mercuria facility's drawn sum, which matures 20 November 2027", "S202"])
            su_rows.append(["Phase II at USD %s a kW" % label, qn, "cash at the end of the quarter", f1(cash), "ours", ""])
    for what, val, how, src_ in (("borrowing not drawn on two loans", V["su_other"][0], "the quarterly report's 82.7 and 70.0", "S202"),
                                 ("Phase I's investment credit at 30% of its expected cost of 693.0, at face", V["su_other"][1], "ours: the credit's base is on no page; receipt may require prepayment of the project loans, by the report", "S14, S202"),
                                 ("that credit sold at USD 0.90 for a dollar", V["su_other"][2], "ours: the price is an assumption", ""), ("that credit sold at USD 0.95 for a dollar", V["su_other"][3], "ours: the price is an assumption", ""),
                                 ("the federal loan's first part, eligible costs, if it closes", V["su_other"][4], "conditional; no closing date", "S148")):
        su_rows.append(["other sources, in no quarter", "", what, f1(val), how, src_])
    write("sources_uses", ["case", "quarter", "line", "usd_million", "whose_figure_and_how", "source"], su_rows,
          ["Sources and uses for Cape Station's 499 MW by quarter from 1 October 2026 to 30 June 2028, with Phase II at the two costs a kilowatt the company's pages give. A sum of ours on the company's figures; each line says whose figure it is and names its assumption.",
           "Not in it: megawatts beyond the 499, revenue of Phase I, the amortisation of the project loans after September 2027 (on no page read by year), distributions to the preferred holders, and the credit of Phase II, which follows its blocks' service from 2028."])
    # the loan and the credit together, on own money
    own_rows = []
    for (cost, name), (o, c1, c15, cav, ret) in V["own"].items():
        own_rows.append(["%.0f" % cost, "4300", "0.90", name, f1(o), f1(c1), f1(c15), f1(cav), ("%.1f" % ret) if ret is not None else "none: the loan and the credit's proceeds exceed the cost"])
    write("unit_ownmoney", ["cost_usd_per_kw", "loan_usd_per_kw", "credit_price_usd_per_dollar", "depreciation", "own_money_usd_per_kw", "cash_left_year_1_usd_per_kw", "cash_left_year_15_usd_per_kw", "cash_left_average_usd_per_kw", "return_on_own_money_15_years_percent"], own_rows,
          ["One kilowatt with the federal loan and the investment credit together: own money is the cost less USD 4,300 of loan and less the credit of 30% sold at USD 0.90 for a dollar; cash left is revenue of USD 791 less USD 160 of operating cost, the loan's level payment and federal tax at 21% on revenue less operating cost, interest and depreciation.",
           "Every figure is ours. Assumptions: the loan at 5.545% over 15 years, drawn at the start; the credit's proceeds untaxed and received at the start; depreciation on the cost less half the credit; no state tax; nothing left at the end. A negative own money means the two sources exceed the cost."])
    # the investors a paper names, one row a company
    write("investors_reported", ["company", "investors_a_paper_names_reported", "papers"], [[c, txt, ids] for c, txt, ids, _ in REP_INV8],
          ["For each company in scope with a round a named paper reported: the leads and investors the paper names (reported), from the rows of geothermal_2026_rounds_reported.csv. Every cell is the reported tier's; none enters a count marked first tier."])
    # a fleet against the wells
    tf = [["wells a year: %s" % ("%.1f" % w).rstrip("0").rstrip("."), "%.0f" % d, "%.1f" % t, "", "ours: wells times %d days in a well, over 365" % DAYS_TOOL_8, "S367, S14, S201"] for w, d, t in V["tools"]]
    tf += [["a fleet of %d tools (reported)" % n, "", "", "%.0f" % w, "ours on a reported count: tools times 365 over %d days; all year at USD 500 an hour they would bill USD %.1f million" % (DAYS_TOOL_8, usd), "R32, S361"] for n, w, usd in V["fleet"]]
    write("tools_fleet", ["line", "tool_days_a_year", "tools_kept_in_use", "wells_a_year_that_keep_the_fleet_in_use", "how", "source"], tf,
          ["One supplier's reported fleet of tools set against the wells, as tools times days in use. Assumptions of ours: one tool in a well at a time, %d days in each well, every well won. The fleet's counts are a paper's (reported, R32)." % DAYS_TOOL_8])

    # the kinds, counted
    def kfix(r):
        k = V["kinds"].get(r["kind_of_supplier"])
        if k:
            r["suppliers_among_the_ten_v8"], r["proof_cells_v8"], r["cells_with_something_shown_v8"], r["cells_with_something_reported_v8"], r["cells_blank_v8"] = [str(x) for x in k[:5]]
    _setrows8("supplier_kinds", kfix, "Version 8: five columns count, for each kind, the suppliers among the ten of geothermal_2026_suppliers_proofs.csv, their cells of proof (four each), and those with something shown, something reported, or blank; 400C Energy and Teverra stand in two kinds each.",
              cols=("suppliers_among_the_ten_v8", "proof_cells_v8", "cells_with_something_shown_v8", "cells_with_something_reported_v8", "cells_blank_v8"))

    # Mazama Energy's reported cells
    def orfix(r):
        if r["company"] == "Mazama Energy":
            r["reported_place_v8"], r["reported_founded_v8"], r["reported_people_v8"], r["reported_source_v8"] = "Frisco, Texas (reported)", "launched in 2023 (reported; the paper's word)", "the chief executive, whom its investor's page names (Sriram Vasantharajan, S215), is a chemical engineer who previously worked on complex oil and gas wells (reported)", "R15"
    _setrows8("origins_place", orfix, "Version 8: four columns hold what a named paper reported of Mazama Energy's place and year and of its chief executive's earlier trade (reported, R15); his name stands on its investor's own page (S215), in the first tier; the first-tier cells are unchanged.",
              cols=("reported_place_v8", "reported_founded_v8", "reported_people_v8", "reported_source_v8"))
    # the range: the floor with stated foreign-currency sums converted
    rs_head = list(read("range_steps", every=True)[0].keys())
    conv_row = dict(zip(rs_head, ["the floor with stated foreign-currency sums converted: two sums of TLS Geothermics in euros, at yearly average rates", f1(V["converted"][2]), "1012.6", f1(V["converted"][3]), "first, converted by us", "%.3f" % V["converted"][2], "1012.557"]))
    def rangefix(r):     # the mend (proof row 2): the label of the last row says which steps it takes; its sum is unchanged
        r["step"] = r["step"].replace("with every step of this table taken and one labelled line", "with every step of this table but the conversion of two sums in euros, and one labelled line")
    _setrows8("range_steps", rangefix, "Version 8: one row sets beside the floor the two sums a company's own page states in euros, converted at the Federal Reserve's yearly average rates (geothermal_2026_memo_currency.csv); Eavor's round of 2023 stays a labelled line apart. The label of the row at 2,382.9 now says what it holds: every step but that conversion, and the labelled line; the sum is version 7's.", newrows=[conv_row])
    _mend8(V)
    # the index of the files, from the thesis of version 8
    thesis = os.path.join(HERE, THESIS8)
    pages = {}
    if os.path.exists(thesis):
        body = open(thesis, encoding="utf-8").read().split("## References")[0]
        for ch in body.split("\n## Page ")[1:]:
            n = ch.split(".", 1)[0]
            for fn in set(x for x in ch.replace("`", " ").replace("/", " ").split() if x.startswith(P) and ".csv" in x):
                pages.setdefault(fn.split(".csv")[0] + ".csv", []).append(n)
    idx = []
    for fn in sorted(set([f for f in os.listdir(CH) if f.endswith(".csv")] + [P + "files_index.csv"])):
        key_ = fn[len(P):-4]
        on = pages.get(fn, [])
        basis = BASIS6.get(key_, "the 27 companies in scope, or a table that counts no companies" if on else "on no page: its basis was not examined again for this version")
        basis = basis.replace("the 61 names", "the 68 names put to the tests")
        if key_ == "map_sensitivity":
            basis = "the 36 of an earlier version in its first two columns; the 27 companies in scope in the two columns ending _27_v7"
        if key_ == "candidates_tests":
            basis = "the eight names of the candidates' tests, among the 68 names put to the tests"
        used = ("used on page " + ", ".join(on)) if on else ("earlier basis, on no page" if "earlier" in basis or "36" in basis else "on no page: kept for the files")
        idx.append([fn, ", ".join(on), basis, used])
    write("files_index", ["file", "page", "basis", "used"], idx,
          ["Every file of this folder with the page of the thesis that names it, its basis (the 27 companies in scope; the 68 names put to the tests; the 36 of an earlier version) and whether a page uses it. A file on an earlier basis is kept and not renamed; lift no count from it.",
           "The page column is that of the thesis of 24 pages. A page number inside an older file's own notes is that of the version that wrote the note."])


def sums_v8():
    V = v8()
    L = ["VERSION 8", "CURRENT BASIS: the 27 companies in scope (15 core, 12 in scope and not proven) of the names put to the tests; VERSION 8, 5, 6 and 7 below are on it."]

    def p(a, b):
        L.append("%-92s %s" % (a, b))
    n = V["names"]
    p("names put to the tests (61 in the part of version 5 below, printed before the seven candidates were tested); core; in scope, not proven; annex; left out", "%d; %d; %d; %d; %d" % n[:5])
    p("left out, by reason", "; ".join("%s %d" % (k, v) for k, v in sorted(n[5].items()) if k not in ("core", "in scope, not proven", "annex: another business")))
    p("the rounds counted as Series B for the 27, Quaise's offering of 2026 among them: " + ", ".join("%.1f" % x for x in V["series_b"][0]) + "; median of five; of four", "%.1f; %.1f" % V["series_b"][1:])
    p("cover with Coso's operating cost in year 1: on 4,300; on 4,800 | the payments", "%.2f; %.2f | %.1f; %.1f" % V["cover"])
    p("capital spending of 2026 by quarter and the nine months", "%.1f; %.1f; %.1f; %.1f" % V["capex_2026"])
    p("sources and uses: the fourth quarter at the guide's middle; running costs a quarter; over seven quarters; payables; debt due", "%.1f; %.1f; %.1f; %.1f; %.1f" % V["su_fixed"])
    for label, s in V["su"].items():
        p("sources and uses, Phase II at %s: the whole cost; left to finish; a quarter from 2027; cash at the end of June 2028" % label, "%.1f; %.1f; %.1f; %.1f" % (s["whole"], s["finish"], s["later"], s["end"]))
        p("  cash at the end of each quarter", "; ".join("%.1f" % r[4] for r in s["rows"]))
        p("  with the loans not drawn and Phase I's credit sold at 0.90; with the federal loan's first part too", "%.1f; %.1f" % V["su_with"][label])
    p("other sources: not drawn; Phase I's credit at face, 30% of 693.0; sold at 0.90; at 0.95; the federal loan's first part", "%.1f; %.1f; %.1f; %.1f; %.1f" % V["su_other"])
    for name, row in V["aftertax5"].items():
        p("after tax, credit sold at 0.90, %s: 15 years at 7,000; at 5,500; 30 years at 7,000; at 5,500" % name, "; ".join("%.1f%%" % x for x in row))
    p("the same by the new routine under the straight line over 15 years (a check of 7.6 and 11.2)", "; ".join("%.1f%%" % x for x in V["aftertax15_check"]))
    for (cost, name), (o, c1, c15, cav, ret) in V["own"].items():
        p("own money at %.0f, loan 4,300, credit sold at 0.90, %s: own money; cash left in year 1; in year 15; average; return" % (cost, name), "%.1f; %.1f; %.1f; %.1f; %s" % (o, c1, c15, cav, ("%.1f%%" % ret) if ret is not None else "none"))
    p("a preferred layer of Phase I's size: paid in a kW, 175.0 / 99 MW; owed a kW a year; left before tax after the payment; after the layer", "%.0f; %.1f; %.1f; %.1f" % V["pref"])
    p("Blue Mountain: 88.7 on 20 MW; on 22 MW; January 2025's average MW, 16,501 MWh over 744 hours", "%.0f; %.0f; %.1f" % V["blue"])
    p("megawatts by buyer: Southern California Edison, 384 - 48; Calchoice, 460 - 336; Google, 396 + 115; the two largest; their share; Google's; Edison's", "%.0f; %.0f; %.0f; %.0f; %.1f%%; %.1f%%; %.1f%%" % V["buyers"])
    p("months to December 2026: from May 2022; from March 2022", "%d; %d" % V["months"])
    # the mend of version 8: the parts before rounding of the chains whose printed parts end 0.1 to 0.3 away, and the label of the range's last row
    run_ = OPLOSS_Q3_8 - STOCKCOMP_Q3_8
    p("the mend, sources and uses before rounding: operating loss; less stock-based compensation; running costs a quarter; over seven quarters; payables; current debt", "%.3f; %.1f; %.3f; %.1f; %.3f; %.3f" % (OPLOSS_Q3_8, STOCKCOMP_Q3_8, run_, 7 * run_, PAYABLES_8, DEBT_CURRENT_8))
    M7_ = v7()
    p("the mend, one kilowatt before rounding: revenue a year; the level payment on USD 4,300", "%.3f; %.3f" % (M7_["rev_kw"], V["cover"][2]))
    p("the mend, the range's last row (page 13): every step but the conversion of two sums in euros, and the labelled line; the leader's share", "%.1f; %.1f%%" % (M7_["every"][1], M7_["every"][2]))
    p("the floor with stated foreign-currency sums converted: " + " + ".join("%.1f" % x for x in V["converted"][0]) + "; with the floor; the leader's share", "%.1f; %.1f; %.1f%%" % V["converted"][1:])
    c = V["coverage_reported"]
    p("counted rows; with no investor on the round's page; named by a paper (reported); still none; USD million named by a paper; still none; its share", "%d; %d; %d; %d; %.1f; %.1f; %.1f%%" % c[:7])
    p("  the rows that still name none", "; ".join(c[7]))
    for w, d, t in V["tools"]:
        p("tools kept in use by %.1f wells a year at %d days a well: tool-days; tools" % (w, DAYS_TOOL_8), "%.1f; %.1f" % (d, t))
    for nfl, w, usd in V["fleet"]:
        p("a reported fleet of %d tools: wells a year that keep it in use; billed all year at USD 500 an hour, USD million" % nfl, "%.0f; %.1f" % (w, usd))
    p("the Gulf of Mexico's exploratory wells, 2000 to 2016, a year over 17 years: 25 above 350 F; 667 above 15,000 psia", "%.1f; %.0f" % V["gom"])
    for k, v in V["kinds"].items():
        p("kind, " + k + ": suppliers; cells; shown; reported; blank; what closes the window", "%d; %d; %d; %d; %d; %s" % v)
    for co, s_, d_, lo, hi in V["where"]:
        p("a cheque of USD 0.5 to 3 million beside the last round of %s, USD %.1f million (%s)" % (co, s_, d_), "%.1f%% to %.1f%%" % (lo, hi))
    p("seed list rows with no last round in USD on a page", "%d" % V["where_none"])
    print("\n".join(L))
    return V


if __name__ == "__main__":
    if "--write8" in sys.argv:
        build_v8()
        print("the data files of version 8 written to", CH)
    elif "--write" in sys.argv:
        build()
        build_v3()
        build_v4()
        build_v5()
        build_v6()
        build_v6b()
        build_v6c()
        build_v7()
        build_v8()
        print("data files written to", CH)
    else:
        import contextlib
        import io
        older = io.StringIO()
        with contextlib.redirect_stdout(older):
            s = sums()
            sums_v3(s)
            sums_v4()
        sums_v8()
        sums_v5()
        sums_v6()
        sums_v7()
        print("\nOLDER BASES: the parts below were printed for versions 2 to 4, on the 36 names of an earlier basis. They are kept for the record; lift no figure from them.")
        print(older.getvalue())
