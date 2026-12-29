#!/usr/bin/env python3
"""Which states get local property taxes by default in JEDI's land-based wind model (chain 1010, item IMP-02).

Energy Research Warehouse (ERW), tool 17. /impact's wind jobs are JEDI's, per MW and by state (nlr_jedi_multipliers).
JEDI's wind workbook holds property tax defaults for some states and none for others, and where it holds them its
operating results count the jobs the tax's spending supports. This script reads those defaults from the workbook the
connector keeps (warehouse/raw/nlr_jedi/, never changed) and writes, for each state, the workbook's own defaults and
whether its formulas give local property taxes from them. Nothing is estimated.

The workbook's rule (sheet DefaultData, cell D100, "Local Taxes"):
    =IF($D96="NA",IF(D99="NA","NA",$D99*$E5),(D98/1000)*D95)
D96 the assessment ratio (row 154 of the location picked), D95 the average millage rate (row 155), D99 the taxes per MW
(row 138; D141 reads a 0 or an empty cell as "NA"), D98 the taxable value. So a state has local property taxes by
default when its ratio and millage are numbers above 0, or when its ratio is "NA" and it has taxes per MW.

    python warehouse/forecast/jedi_wind_property_tax.py [--workbook <path>]          writes the file
    python warehouse/forecast/jedi_wind_property_tax.py [--workbook <path>] --check  exit 1 if the file on disk differs

Writes site/data/forecast/jedi_wind_property_tax.json (a site file, not a warehouse table: no data lock). The formulas
and the quoted words are checked before anything is written. Exit 0 written or the same, 1 differs, 2 bad input.
"""
import json
import os
import sys

import openpyxl

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
W = os.path.join(ROOT, "warehouse", "raw", "nlr_jedi", "01d-jedi-land-based-wind-model-rel-w6-28-19.xlsm")
OUT = os.path.join(ROOT, "site", "data", "forecast", "jedi_wind_property_tax.json")
CODES = {"Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
         "District of Columbia": "DC", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
         "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN",
         "Mississippi": "MS", "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
         "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR",
         "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT",
         "Vermont": "VT", "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"}
NOT_PLACES = {"MyCounty", "MyRegion", "United States"}


def is_na(v):
    return isinstance(v, str) and v.strip().upper() == "NA"


def build(workbook=W):
    wb = openpyxl.load_workbook(workbook, read_only=True, data_only=False, keep_vba=False)
    ws = wb["DefaultData"]
    rows, cells = {}, {}
    for i, row in enumerate(ws.iter_rows(min_row=1, max_row=160), start=1):
        if i in (137, 138, 153, 154, 155):
            rows[i] = [c.value for c in row]
        for c in row:
            if c.value is not None and c.coordinate in ("D100", "D141"):
                cells[c.coordinate] = c.value
    quote = None
    for row in wb["ProjectData"].iter_rows(min_row=13, max_row=13):
        for c in row:
            if c.value is not None and c.coordinate == "D13":
                quote = c.value
    assert cells["D100"] == '=IF($D96="NA",IF(D99="NA","NA",$D99*$E5),(D98/1000)*D95)', cells["D100"]
    assert cells["D141"] == '=IF(D140=0,"NA",D140)', cells["D141"]
    assert quote and "JEDI does not currently have default data for taxes per MW; impacts from these payments are not currently included in results" in quote, quote
    assert [n for n in rows[137] if isinstance(n, str)] == [n for n in rows[153] if isinstance(n, str)]
    states = {}
    for j, name in enumerate(rows[137]):
        if not isinstance(name, str) or not name.strip() or name in NOT_PLACES:
            continue
        per_mw, ratio, mill = rows[138][j], rows[154][j], rows[155][j]
        if is_na(ratio):
            by = "taxes_per_mw" if (isinstance(per_mw, (int, float)) and per_mw != 0) else None
        else:
            by = "ratio_and_millage" if (isinstance(ratio, (int, float)) and isinstance(mill, (int, float)) and ratio * mill > 0) else None
        states[CODES[name]] = {"name": name, "taxes_per_mw_usd": per_mw if isinstance(per_mw, (int, float)) else None,
                               "assessment_ratio": ratio if isinstance(ratio, (int, float)) else ("NA" if is_na(ratio) else None),
                               "millage_per_1000": mill if isinstance(mill, (int, float)) else ("NA" if is_na(mill) else None),
                               "local_taxes_by": by}
    assert len(states) == 51, len(states)
    return {
        "about": "Which states get local property taxes by default in the JEDI land-based wind model, the model behind /impact's wind jobs. Where the model has them, its results count the jobs their spending supports; where it has none, it counts none (the model's own words, quoted). So a wind plant's operating jobs are not on the same footing in every state.",
        "source": "National Laboratory of the Rockies (NLR, formerly NREL), JEDI Land-based Wind Model, release W9.14.18 (workbook 01d-jedi-land-based-wind-model-rel-w6-28-19.xlsm), sheet DefaultData: rows 137 and 138 (taxes per MW by location), rows 153 to 155 (property assessment ratio and average millage rate by location), cells D95 to D100 and D141 (the formulas); sheet ProjectData, cell D13 (the words quoted)",
        "source_url": "https://www.nlr.gov/docs/libraries/analysis/01d-jedi-land-based-wind-model-rel-w6-28-19.xlsm?sfvrsn=e1d95728_2",
        "read": "2026-12-29, chain 1010 (item IMP-02), from the copy of the workbook the warehouse's connector kept on 2026-11-26; no request made",
        "rule": "Local taxes (DefaultData D100) = IF(assessment ratio = \"NA\", IF(taxes per MW = \"NA\", \"NA\", taxes per MW x MW), taxable value / 1000 x millage rate); a 0 or an empty taxes per MW reads \"NA\" (D141). A state has local property taxes by default when its ratio and millage are numbers above 0, or when its ratio is \"NA\" and it has taxes per MW. A state with taxes per MW and a ratio of 0 gets none: the formula takes the ratio's branch.",
        "quote": "JEDI does not currently have default data for taxes per MW; impacts from these payments are not currently included in results",
        "quote_cell": "ProjectData D13, shown when the taxes per MW of the location picked read \"NA\"",
        "states": dict(sorted(states.items())),
    }


def text(d):
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    book = sys.argv[sys.argv.index("--workbook") + 1] if "--workbook" in sys.argv[:-1] else W
    if not os.path.exists(book):
        print("the workbook is not at", book)
        sys.exit(2)
    d = build(book)
    with_tax = [k for k, v in d["states"].items() if v["local_taxes_by"] and k != "DC"]
    none = [k for k, v in d["states"].items() if not v["local_taxes_by"] and k != "DC"]
    print("states with local property taxes by default:", len(with_tax), "| with none:", len(none), "| DC:", d["states"]["DC"]["local_taxes_by"])
    if "--check" in sys.argv:
        same = os.path.exists(OUT) and open(OUT, encoding="utf-8").read() == text(d)
        print("same" if same else "differs")
        sys.exit(0 if same else 1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text(d))
    print("wrote", os.path.normpath(OUT))
