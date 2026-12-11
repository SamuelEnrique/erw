"""Research by typed question: the places and measures a question can name (chain 825, the laptop's rows FV7 and FV8).

engine.pick reads them before a module is picked: a held grid's place is refused with the held sentence, PJM's places
and the subjects not held with theirs, and a module is refused when the question names a place or a measure outside its
PLACES and COVERS. Words are matched whole (padded with spaces), on the question in lower case with its punctuation
removed, so that "ny" is the word, not a part of "any".
"""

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
        "wisconsin": "MISO", "iowa": "MISO",
        # chain 890 (row RT8, the red team's R1 to R9): the hubs, zones and short names a person types for them. Not the
        # state Louisiana: questions about Henry Hub name it
        "iso ne": "ISO-NE", "nepool": "ISO-NE", "mass hub": "ISO-NE", "zone j": "NYISO", "albany": "NYISO",
        "indiana hub": "MISO", "louisiana hub": "MISO"}

# subjects not held as an answerable measure; a key ending in * matches a word that begins with it
NOT_HELD = {"pjm": "PJM's prices and queues are not in the tables the ERW answers from", "chicago": "Chicago is in PJM, whose prices are not held",
            "philadelphia": "Philadelphia is in PJM, whose prices are not held", "pittsburgh": "Pittsburgh is in PJM, whose prices are not held",
            # chain 890 (row RT8, the red team's R6): PJM without its name. Not "western hub": a question that names PJM's
            # Western Hub with PJM already has its refusal, and "west hub" is ERCOT's too
            "mid-atlantic": "the Mid-Atlantic is PJM's, whose prices are not held", "mid atlantic": "the Mid-Atlantic is PJM's, whose prices are not held",
            "hydrogen": "no hydrogen price or volume series", "europe": "the answer modules cover the US only",
            "forecast*": "the ERW answers from what was published, not forecasts", "predict*": "the ERW answers from what was published, not forecasts",
            "2030": "the ERW answers from what was published, not forecasts", "2035": "the ERW answers from what was published, not forecasts",
            # chain 840 (part D2, the twenty's p10): a company's accounts and share prices, refused before any model is asked
            "net income": "no company's accounts or share prices are held", "ebitda": "no company's accounts or share prices are held",
            "earnings per share": "no company's accounts or share prices are held", "share price": "no company's accounts or share prices are held",
            "stock price": "no company's accounts or share prices are held", "market cap*": "no company's accounts or share prices are held",
            "dividend*": "no company's accounts or share prices are held"}

# a place a module may not cover: the states, some cities and the grids
PLACES_NAMED = ALL_STATES | {"houston", "dallas", "austin", "san antonio", "los angeles", "san francisco", "san diego", "phoenix", "atlanta",
                             "seattle", "denver", "new orleans", "miami", "las vegas", "portland", "ercot", "caiso", "spp", "southwest power pool",
                             "ohio", "canada", "mexico", "quebec", "ontario", "alberta", "lower 48"}

# a measure a module may not give, matched at a word's start ("emission" covers "emissions")
MEASURES = ["emission", "carbon intensit", "pay", "cost", "bill", "wait", "how long", "delay", "4-hour", "4 hour", "four-hour", "four hour",
            "8-hour", "8 hour", "price", "revenue", "earn", "profit", "spend", "jobs", "employ", "load", "demand"]


# chain 840 (window 2's row BW62): the District of Columbia and the territories are places a module may not cover
PLACES_NAMED = PLACES_NAMED | {"district of columbia", "washington dc", "washington d c", "puerto rico", "guam", "virgin islands", "american samoa"}

