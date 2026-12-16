"""Research by typed question: the places and measures a question can name (chain 825, the laptop's rows FV7 and FV8).

engine.pick reads them before a module is picked: a held grid's place is refused with the held sentence, PJM's places
and the subjects not held with theirs, and a module is refused when the question names a place or a measure outside its
PLACES and COVERS. Words are matched whole (padded with spaces), on the question in lower case with its punctuation
removed, so that "ny" is the word, not a part of "any".
"""
import re

ALL_STATES = {
    "alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut", "delaware", "florida", "georgia", "hawaii",
    "idaho", "illinois", "indiana", "iowa", "kansas", "kentucky", "louisiana", "maine", "maryland", "massachusetts", "michigan",
    "minnesota", "mississippi", "missouri", "montana", "nebraska", "nevada", "new hampshire", "new jersey", "new mexico", "new york",
    "north carolina", "north dakota", "ohio", "oklahoma", "oregon", "pennsylvania", "rhode island", "south carolina", "south dakota",
    "tennessee", "texas", "utah", "vermont", "virginia", "washington", "west virginia", "wisconsin", "wyoming",
}

# a grid held under a license the ERW does not have, and the places a person types for it
HELD = {"new york": "NYISO", "ny": "NYISO", "nyc": "NYISO", "nyiso": "NYISO", "manhattan": "NYISO", "long island": "NYISO",
        "new england": "ISO-NE", "iso-ne": "ISO-NE", "isone": "ISO-NE", "boston": "ISO-NE", "massachusetts": "ISO-NE", "connecticut": "ISO-NE",
        "rhode island": "ISO-NE", "vermont": "ISO-NE", "new hampshire": "ISO-NE", "maine": "ISO-NE",
        "miso": "MISO", "midcontinent": "MISO", "minnesota": "MISO", "minneapolis": "MISO", "michigan": "MISO", "detroit": "MISO",
        "wisconsin": "MISO", "iowa": "MISO"}

# subjects not held as an answerable measure; a key ending in * matches a word that begins with it
NOT_HELD = {"pjm": "PJM's prices and queues are not in the tables the ERW answers from", "chicago": "Chicago is in PJM, whose prices are not held",
            "philadelphia": "Philadelphia is in PJM, whose prices are not held", "pittsburgh": "Pittsburgh is in PJM, whose prices are not held",
            "hydrogen": "no hydrogen price or volume series", "europe": "the answer modules cover the US only",
            "forecast*": "the ERW answers from what was published, not forecasts", "predict*": "the ERW answers from what was published, not forecasts",
            "2030": "the ERW answers from what was published, not forecasts", "2035": "the ERW answers from what was published, not forecasts",
            # chain 840 (part D2, the twenty's p10): a company's accounts and share prices, refused before any model is asked
            "net income": "no company's accounts or share prices are held", "ebitda": "no company's accounts or share prices are held",
            "earnings per share": "no company's accounts or share prices are held", "share price": "no company's accounts or share prices are held",
            "stock price": "no company's accounts or share prices are held", "market cap*": "no company's accounts or share prices are held",
            "dividend*": "no company's accounts or share prices are held",
            # chain 910 (14 December 2026, the thirty's b07, i04 and i05): three refusals that named nothing. Northern Virginia is a
            # place a large-load buyer types for PJM; the deal tracker and the data center tracker rest on news outlets' text and are
            # "license needed" in license_status.csv (energy_deals, deal_counterparties, datacenter_projects, datacenter_facilities)
            "northern virginia": "Northern Virginia is in PJM, whose prices are not held", "loudoun": "Loudoun County is in PJM, whose prices are not held",
            "ashburn": "Ashburn is in PJM, whose prices are not held", "dominion": "Dominion's zone is in PJM, whose prices are not held",
            "energy deals": "the deal tracker rests on news outlets' text and is held until they permit it (license needed); no figure of it is shown",
            "deal tracker": "the deal tracker rests on news outlets' text and is held until they permit it (license needed); no figure of it is shown",
            "tracker": "the ERW's trackers of deals and data center projects rest on news outlets' text and are held until they permit it (license needed); "
                       "no figure of them is shown"}

# chain 910 (session 23035, the fourth and fifth thirty's fa07, ga08, gb07, gc06, gd04, gd05): six questions of people who decide that no
# written answer took and no refusal named. Each asks a figure no table the answers read holds; a phrase, not one word, says so, so these
# are patterns on the question's words (engine.words). Read before any module, like NOT_HELD. Each reason was checked against the
# coverage file on 14 December 2026: no table of interconnection costs, of loans or of contracted carbon-free supply is in it;
# the deal and data center trackers are "license needed" (above); wind and solar output is held by balancing authority, not by project.
_TRACKERS = ("the ERW's trackers of deals and data center projects rest on news outlets' text and are held until they permit it (license needed); "
             "no figure of them is shown")
_ARBITRAGE = ("what a battery would earn from energy arbitrage alone is not modeled: the ERW's battery revenue model sets energy and ancillary services "
              "together hour by hour (battery_stack_monthly), and the energy part of that total is not what a battery trading energy alone would earn; "
              "held: the modeled total per MW by month, for ERCOT and CAISO, and its energy and ancillary parts")
# session 23079: a question that asks what part of a total came from arbitrage ("how much of it", "what share of the revenue")
ARBITRAGE_PART = (r"\b(?:how much|what share|which share|what part|what portion|what fraction|what percent\w*|how large a share)\b[a-z0-9 ,%-]{0,40}?"
                  r"\bof (?:it|that|this|what it earned|(?:[a-z0-9-]+ ){0,4}?(?:revenues?|earnings|income|total))\b")
NOT_HELD_RE = [
    (re.compile(r"\b(?:solar|wind|renewable\w*|farm|plant|project|turbines?|panels?)\b[a-z0-9 %-]{0,80}\bdisplac\w*|"
                r"\bdisplac\w*\b[a-z0-9 %-]{0,80}\b(?:solar|wind|renewable\w*)\b"),
     "what a wind or solar project displaces is not held: it needs the project's own hourly output and the marginal CO2 rate in those hours, and the "
     "ERW holds wind and solar output by balancing authority, not by project"),
    (re.compile(r"\bcosts? (?:of |to |for )?(?:connect\w*|interconnect\w*)|\b(?:interconnection|grid connection|connection|network upgrade)s? (?:costs?|fees?|charges?)\b"),
     "no table of interconnection or network-upgrade costs is held"),
    # session 23089 (the tenth thirty's lb06, "What interest rate do banks charge on construction loans for solar farms?", given no answer
    # where a refusal by name was expected): a rate a lender charges is refused here too, and the reason names the Treasury yields held.
    # Checked against the coverage file and the source list on 15 December 2026: neither names a loan, a lending rate, SOFR, a cost of debt
    (re.compile(r"\bdefault rates?\b|\bloan loss\w*|\bcost of (?:debt|capital)\b|\bdebt service\b|"
                r"\b(?:interest )?rates?\b[a-z0-9 ,%-]{0,40}\bloans?\b|\bloans?\b[a-z0-9 ,%-]{0,30}\b(?:interest )?rates?\b|"
                r"\b(?:lending|borrowing|mortgage|prime) rates?\b|\bborrowing costs?\b|\bdebt (?:costs?|pricing)\b|\b(?:loan|credit) spreads?\b|"
                r"\bsofr\b|\blibor\b"),
     "no loan, default or cost-of-capital series is held, and no rate a lender charges on a loan; held: the market yields on US Treasury "
     "securities at 2, 10 and 30 years (the Federal Reserve Board's H.15), each business day"),
    (re.compile(r"\b24 ?7 carbon|\bcarbon[- ]free (?:supply|energy|power|electricity) (?:costs?|prices?)\b|\b(?:cost|price) of (?:a )?(?:24 ?7 |round-the-clock )?carbon[- ]free\b"),
     "no price of a round-the-clock or carbon-free supply contract is held"),
    (re.compile(r"\braised the most\b|\b(?:funding|venture|financing) rounds?\b|\bdata cent(?:er|re)s?(?: projects?)?(?: (?:were|was|are|is|have been))? announced\b|"
                r"\bannounced data cent(?:er|re)s?\b"), _TRACKERS),
    # chain 910 (session 23044, the sixth thirty's hd04 and hd06): two more figures no table an answer may read holds, each named by a phrase
    (re.compile(r"\bstart[ -]?ups?\b[a-z0-9 ,%-]{0,60}\brais(?:e|ed|ing)\b|\brais(?:e|ed|ing)\b[a-z0-9 ,%-]{0,60}\bstart[ -]?ups?\b|"
                r"\bventure (?:capital|funding|money|dollars|investment)\b"), _TRACKERS),
    # chain 910 (session 23066, the seventh thirty's id05): "what valuation did the largest grid-battery developer raise at" was sent to the
    # planner and named nothing. A company's valuation, or a round named by its series, is a figure of the deals tracker, held by license.
    # "Valuation" only beside a word of a company or a round: a capacity valuation (a battery's ELCC) is not a deal
    (re.compile(r"\bvaluations?\b[a-z0-9 ,%-]{0,60}\b(?:rais\w*|rounds?|funding|invest\w*|developers?|compan(?:y|ies)|start-?ups?|firms?|ipo)\b|"
                r"\b(?:rais\w*|rounds?|funding|invest\w*|developers?|compan(?:y|ies)|start-?ups?|firms?|ipo)\b[a-z0-9 ,%-]{0,60}\bvaluations?\b|"
                r"\b(?:pre|post)-? ?money\b|\bseries [a-f]\b[a-z0-9 ,%-]{0,20}\b(?:round|raise|raised|funding)\b"), _TRACKERS),
    (re.compile(r"\bcurtail\w*(?: (?:wind|solar|renewables?|renewable|power|energy|generation|output|and|or|of|the|its|was|were|did|much|more|less))* "
                r"(?:in|by|on|across|than|than in) (?:ercot|texas)\b|"
                r"\b(?:ercot|texas)(?: s)?(?: (?:wind|solar|renewable|renewables|and|or))* curtail\w*"),
     "no curtailment figure is held for ERCOT (ERCOT publishes no figure of the wind or solar it curtailed that the warehouse holds); curtailment "
     "is held for CAISO and the Southwest Power Pool"),
    # chain 910 (session 23045, the sixth thirty's hb01; the fifth twenty's e10 kept the monthly battery answer away from it and named nothing)
    (re.compile(r"\bbatter\w*\b[a-z0-9 ,%-]{0,90}\b(?:arbitrage (?:alone|only)|energy (?:alone|only)|(?:no|without) ancillary)\b|"
                r"\b(?:arbitrage (?:alone|only)|energy[- ]only)\b[a-z0-9 ,%-]{0,90}\bbatter\w*"), _ARBITRAGE),
    # session 23079 (the ninth thirty's kb01, "what did a 4-hour battery in ERCOT earn per MW in 2025, and how much of it came from energy
    # arbitrage?"): a part of the modeled total is held, the energy part, and the battery answers give it, saying that it was set together with
    # ancillary services. "Energy arbitrage" is refused as before when the question does not ask what part of a total it was
    (re.compile(r"^(?!.*" + ARBITRAGE_PART + r")(?:.*\bbatter\w*\b[a-z0-9 ,%-]{0,90}\b(?:energy arbitrage|(?:from|on) arbitrage)\b|"
                r".*\benergy arbitrage\b[a-z0-9 ,%-]{0,90}\bbatter\w*)"), _ARBITRAGE),
    # session 23080 (the ninth thirty's kb08, "what is the credit rating of the offtaker behind ERCOT's largest battery?", and kc03, a battery
    # charging in CAISO's curtailment hours): two figures no table an answer reads holds, each named by a phrase. Checked against the
    # coverage file on 15 December 2026: no credit rating is in it; deal_counterparties is the deal tracker's
    (re.compile(r"\bcredit (?:ratings?|quality|worthiness|risk|scores?)\b|\bcreditworth\w*|\bofftakers?\b|\bofftake (?:contracts?|agreements?|partners?|part(?:y|ies))\b|"
                r"\b(?:moody s|fitch ratings|standard and poor s)\b|\binvestment[- ]grade\b"),
     "no credit rating of a company, and no buyer or contract of a project, is held: EIA-860M names each generator's operator, not who buys its "
     "output; the parties to deals are in the ERW's deal tracker, which rests on news outlets' text and is held until they permit it (license needed)"),
    (re.compile(r"\bbatter\w*\b[a-z0-9 ,%-]{0,80}\bcharg\w*\b[a-z0-9 ,%-]{0,60}\bcurtail\w*|"
                r"\bcurtail\w*\b[a-z0-9 ,%-]{0,80}\bbatter\w*\b[a-z0-9 ,%-]{0,60}\bcharg\w*|"
                r"\bbatter\w*\b[a-z0-9 ,%-]{0,40}\b(?:soak\w*|absorb\w*|captur\w*|stor(?:e|ed|ing))\b[a-z0-9 ,%-]{0,40}\bcurtail\w*|"
                r"\bcurtail\w*\b[a-z0-9 ,%-]{0,60}\bbatter\w*\b[a-z0-9 ,%-]{0,40}\b(?:soak\w*|absorb\w*|captur\w*|stor(?:e|ed|ing))\b"),
     "a battery charging from curtailed power, or in the curtailment hours, is not modeled: the ERW's battery revenue model sets its charging and "
     "discharging by prices, hour by hour, not by curtailment, and what a battery avoids depends on the hours it discharges as well; held: the "
     "hours CAISO curtailed, with the day-ahead price and the CO2 rate of those hours, at the grid's average rate and at EPA AVERT's marginal "
     "rate, against the other hours"),
]

# a place a module may not cover: the states, some cities and the grids
PLACES_NAMED = ALL_STATES | {"houston", "dallas", "austin", "san antonio", "los angeles", "san francisco", "san diego", "phoenix", "atlanta",
                             "seattle", "denver", "new orleans", "miami", "las vegas", "portland", "ercot", "caiso", "spp", "southwest power pool",
                             "ohio", "canada", "mexico", "quebec", "ontario", "alberta", "lower 48"}

# a measure a module may not give, matched at a word's start ("emission" covers "emissions")
MEASURES = ["emission", "carbon intensit", "pay", "cost", "bill", "wait", "how long", "delay", "4-hour", "4 hour", "four-hour", "four hour",
            "8-hour", "8 hour", "price", "revenue", "earn", "profit", "spend", "jobs", "employ", "load", "demand"]


# chain 840 (window 2's row BW62): the District of Columbia and the territories are places a module may not cover
PLACES_NAMED = PLACES_NAMED | {"district of columbia", "washington dc", "washington d c", "puerto rico", "guam", "virgin islands", "american samoa"}


# chain 910 (session 23118, the twelfth thirty's nc05, "What revenue multiples are battery developers raising growth rounds at right now?", and
# nd05, "Which long-duration storage startups closed a Series A this year, and who led them?", each sent to the planner, naming nothing): a
# round's terms, a growth or seed round, and a Series round closed or led are figures of the deals tracker, held by license
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\brevenue multiples?\b|\b(?:ev|enterprise value)[ /-]?to[ /-]?(?:revenue|sales|ebitda)\b|\b(?:growth|growth[- ]equity|growth[- ]stage|seed|"
                r"late[- ]stage|early[- ]stage) rounds?\b|\b(?:closed|raised|led|leads?|leading|announced) (?:a |an |its |their )?series [a-f]\b|"
                r"\bseries [a-f]\b[a-z0-9 ,%-]{0,40}\b(?:led|closed|investors?|deals?|financings?)\b|\bwho led (?:the |them\b|it\b|its |their )"),
     _TRACKERS),
]



# chain 910 (session 23129, the thirteenth thirty's oc05, a growth investor's "Which listed independent power producers stand to gain most from
# data center demand over the next three years?", and od05, an early-stage investor's "Which climate funds have the most dry powder left for
# grid software startups?", each sent to the planner, naming nothing). Which company stands to gain is a forecast and a judgment, which
# no table holds; a fund's capital left to invest, its size or what it raised is held in no table (checked
# against the coverage file on 15 December 2026: no fund, investor or limited-partner table; companies' filed statement lines are held
# (equity_fundamentals_quarterly, SEC EDGAR) and no share price)
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\bstands? to (?:gain|benefit|win|lose|profit)\b|\b(?:best|well|better)[- ]positioned\b|\bbiggest (?:winners?|losers?)\b|"
                r"\blisted (?:companies|firms|ipps?|independent power producers|utilities|developers)\b|\bwhich (?:stocks?|shares|equities|tickers)\b"),
     "the ERW answers from what was published, not forecasts, and gives figures, not advice; which company stands to gain is neither. Held: the statement lines companies filed with the SEC (revenue, net income, capital spending, debt; equity_fundamentals_quarterly), which no written answer reads yet; no share prices"),
    (re.compile(r"\bdry powder\b|\bfund ?raising\b|\bfund sizes?\b|\b(?:limited partners|lps)\b|"
                r"\b(?:climate|venture|vc|growth|infrastructure|private equity|pe|impact) funds?\b[a-z0-9 ,-]{0,40}\b(?:left|raise|raises|raised|raising|size|sizes|"
                r"deploy\w*|commit\w*|capital|most|biggest|largest)\b"),
     "no figure of investment funds is held (their size, the capital they raised or have left to invest); the ERW's deals tracker rests on news "
     "outlets' text and is held until they permit it (license needed)"),
]

# chain 910 (session 23131, the thirteenth thirty's od04, a data center developer's "How many large-load projects does ERCOT's latest report
# list, and how many MW do they request in all?", given no answer: the large-load answer leaves a count of projects aside). ERCOT's Large Load
# Interconnection Status Update shows its queue by status (the count of requests and the MW they ask for) only as a picture of a chart, and
# the ERW reads no number off a picture (the header of ercot_large_load_status says so); what each report states in words is held, and the
# reason names it, without figures, so that it stays true as reports are added
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"^(?=.*\b(?:ercot|texas)\b)(?=.*\blarge[- ]loads?\b)(?:.*\b(?:how many|number of|count of)\b[a-z0-9 ,'-]{0,40}"
                r"\b(?:projects|requests|applications|submissions|customers|sites)\b|.*\bmw (?:do|did|does) (?:they|those|these|the projects|the requests) "
                r"(?:request|ask|seek)|.*\b(?:requested|request in all|in the queue)\b)"),
     "ERCOT's large-load reports show their queue (the count of requests and the MW they ask for) only as a picture of a chart, and the ERW "
     "reads no number off a picture. Held, from each monthly report's own words: the MW of large load approved to energize and the MW observed "
     "running (ercot_large_load_status), asked as \"How many MW of large load had ERCOT approved to energize, and how many were observed "
     "running, in its latest report held?\""),
]

# chain 910 (session 23157, the fourteenth thirty's pe05, a trader's "Where will ERCOT North's August 2026 on-peak forward settle?", and pf05, a
# data center developer's "Which Texas county will approve a 400 MW campus's permits fastest?", each refused naming nothing: the forecast check
# reads "will" only before a short list of verbs, and neither "settle" nor "approve" is on it). No power forward, futures or swap price is held
# (checked against the coverage file on 15 December 2026: the only futures held are EIA's NYMEX closes of crude oil, heating oil, gasoline and
# natural gas, which EIA stopped publishing after 5 April 2024), and no county's permits, zoning or approval times are held (the county tables
# held are Census population and EIA's county-to-region map). Each reason names what is held instead
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\b(?:on-? ?peak|off-? ?peak|power|electricity|electric|hub|mwh|ercot|pjm|caiso|spp|miso|nyiso|isone|iso-ne|north|houston|south|west|"
                r"np15|sp15|zp26|mid-c|palo verde)\b[a-z0-9 %-]{0,40}\b(?:forwards?|futures|swaps?|forward curve)\b|"
                r"\b(?:forwards?|futures|swaps?)\b[a-z0-9 %-]{0,30}\b(?:on-? ?peak|off-? ?peak|power|electricity|mwh)\b|"
                r"\bwill\b[a-z0-9 %-]{0,60}\bsettle\b"),
     "no power forward, futures or swap price is held, and the ERW forecasts none. Held: the day-ahead and real-time "
     "prices the grids settled (ERCOT's hubs among them, by hour); the only futures held are EIA's NYMEX closes of crude oil, heating oil, "
     "gasoline and natural gas, a closed history that ends on 5 April 2024"),
    (re.compile(r"\bpermits?\b|\bpermitting\b|\bzoning\b|\bre-?zon\w*\b|\bsite plan approvals?\b|"
                r"\b(?:county|counties|city|cities|town|towns|municipalit\w*)\b[a-z0-9 %-]{0,60}\bapprov\w*\b[a-z0-9 %-]{0,60}\b(?:fastest|quickest|soonest|fast)\b"),
     "no table of permits, zoning or local approval times is held, by county or city, and the ERW forecasts none. "
     "Held for Texas: ERCOT's large-load reports, the MW of large load approved to energize and observed running across ERCOT "
     "(ercot_large_load_status), not by county"),
]


# chain 910 (session 23173, the fifteenth thirty's qc05, a growth investor's "Which battery storage developers are the best acquisition targets
# right now?", and qd05, an early-stage investor's "Which seed-stage grid startups have the strongest founding teams?", each refused naming
# nothing). Which company is the best to buy or back, or whose people are the strongest, is a judgment and advice, which the ERW does not
# give and no table holds (checked against the coverage file on 15 December 2026: no table of private companies, their founders or teams;
# companies' filed statement lines are held, equity_fundamentals_quarterly, and the deals tracker is held by license)
JUDGED_173 = ("the ERW gives figures, not advice or a judgment of companies or their people: which company is the best to buy or back, or whose "
              "team is the strongest, is neither a figure nor held. Held: the statement lines listed companies filed with the SEC (revenue, net "
              "income, capital spending, debt; equity_fundamentals_quarterly); no table of private companies, their founders or their teams. "
              + _TRACKERS[0].upper() + _TRACKERS[1:])
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\b(?:acquisition|takeover|buyout|m ?a|merger) (?:targets?|candidates?)\b|\b(?:best|top|most attractive|ideal) targets?\b|"
                r"\b(?:best|top|most attractive|most promising|smartest) (?:[a-z-]+ ){0,4}?(?:companies|firms|developers|startups|start-ups|teams|bets|founders) "
                r"(?:to|for) (?:buy|acquire|back|invest in|fund|own|bet on)\b|"
                r"\b(?:strongest|best|most experienced|weakest|top) (?:founding |management |leadership |executive )?(?:teams?|founders|management|leadership)\b|"
                r"\bmost promising (?:[a-z-]+ ){0,3}?(?:startups|start-ups|companies|firms|developers)\b|\b(?:are|is) the (?:most promising|best bets?|strongest bets?)\b"),
     JUDGED_173),
]

# chain 910 (session 23173, the fifteenth thirty's qf05, a data center developer's "How long will it take the local utility to connect a 500 MW
# data center near Dallas?", refused for naming Dallas): how long one connection will take is a forecast, which the ERW does not make. The
# reason names what is held: the waits public filings state for large loads (q_large_load_waits_stated), as each states it. "How long does
# it take" and "how long did" are left to the answers that read stated waits and the queue's past durations (and "how long would", session 23173: thirty_d_c910's fc08, "How long would a 150 MW load wait for a grid connection in Texas?", stays with the stated waits)
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\bhow (?:long|many (?:months|years|weeks)) (?:will|is going to|are going to) (?:it|they|we|the [a-z ]{1,40}?) (?:take|need|wait)\b|"
                r"\bhow (?:long|many (?:months|years|weeks)) (?:is it|are they|are we) going to (?:take|need|wait)\b|"
                r"\bhow (?:long|soon) (?:will|until|before) (?:it|they|we|a|an|the|our|my)\b[a-z0-9 ,'-]{0,60}\b(?:connect\w*|interconnect\w*|energi[sz]\w*|"
                r"hook\w* up|powered|online|on line|in service)\b|\bwhen will (?:it|they|we|a|an|the|our|my)\b[a-z0-9 ,'-]{0,60}\b(?:be )?(?:connected|energi[sz]ed|"
                r"hooked up|powered|online|in service)\b"),
     "how long a connection will take is a forecast, which the ERW does not make. Held: the waits for a grid connection that public filings "
     "state for large loads in ERCOT, in CAISO and in the Southwest Power Pool, each as written, asked as \"What waits for a grid connection do "
     "public filings state for large loads in ERCOT?\", and how long projects took from interconnection request to operation, by grid"),
]


# chain 910 (session 23190, the sixteenth thirty's rb05, "Where will the 10-year Treasury yield end 2026?", refused as "2026 is not over", and
# re05, "Which way will the West hub's basis to ERCOT North move this winter?", sent to the planner). Both ask what will be: the engine's
# forecast words (chain 840) named "will ... be, cost, reach, rise, fall, average, look" and missed "will ... end" and "will ... move". The
# other verbs of a level to come are named here, with the engine's own reason, so that such a question is refused as a forecast before any
# answer reads it. Only "will" is read here: "going to" is also a share going to a use ("the share going to data centers ... change")
FORECAST_190 = "the ERW answers from what was published, not forecasts"
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\bwill\b.*\b(?:end|ends|move|moves|go|change|climb|drop|close|finish|settle|land|peak|hit|trend|head|"
                r"widen|narrow|increase|decrease|grow|decline|turn|shift|swing|top|bottom|stand)\b"),
     FORECAST_190),
]

# chain 910 (session 23190, the sixteenth thirty's rd05, a founder's "Which climate tech accelerators turn out the most successful grid
# startups?", sent to the planner, naming nothing). Which accelerator or incubator does best is a judgment, and no table holds accelerators,
# their startups or how those fared (checked against the coverage file on 15 December 2026)
ACCELERATORS_190 = ("the ERW holds no table of startup accelerators or incubators, of the startups they took in or of how those fared, and which "
                    "turns out the most successful is a judgment, not a figure. " + _TRACKERS[0].upper() + _TRACKERS[1:])
NOT_HELD_RE = NOT_HELD_RE + [
    (re.compile(r"\b(?:startup |start-up |venture |climate tech |climatetech |cleantech )?(?:accelerators?|incubators?)\b"
                r"(?![a-z0-9 ,-]{0,30}\b(?:mw|mwh|price|load|demand|plant|reactor|power|electricity)\b)"), ACCELERATORS_190),
]
