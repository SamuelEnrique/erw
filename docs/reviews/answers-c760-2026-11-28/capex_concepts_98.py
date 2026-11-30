"""Chain 760, five-tools data request 98 (the equities audit's finding 4): for BSIN, EGY (VAALCO), PROP, EONR and SPRU, the
capital-spending concepts each 10-Q and 10-K of 2025 and 2026 carries in the SEC's company-facts files saved on the desktop
(warehouse/raw/sec_edgar/facts/, no request made), so one definition can be readied. A concept is listed when its name
reads as a payment for or an acquisition of property, plant, equipment, oil and gas property or productive assets, or as
capital expenditure; each with the filing's form, period end, duration in months and value (USD). The connector's own
list (sec_edgar.py CONCEPTS["capex_usd"]) is marked, and which of them it took (the first held). Prints and writes OUT.

    python runs/c760/capex_concepts_98.py OUT
"""
import gzip
import json
import re
import sys
from datetime import date

FACTS = r"C:\Users\Shared\Documents\erw\warehouse\raw\sec_edgar\facts"
CO = {"BSIN": "0000101594", "EGY": "0000894627", "PROP": "0001162896", "EONR": "0001842556", "SPRU": "0001772720"}
LIST = ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets",
        "PaymentsToAcquireOilAndGasPropertyAndEquipment", "PaymentsToAcquireOilAndGasProperty"]
LIKE = re.compile(r"^(PaymentsTo(Acquire|Develop|Explore)\w*|\w*CapitalExpenditure\w*|PaymentsForCapitalImprovements\w*|"
                  r"PaymentsFor\w*(Property|Equipment|OilAndGas|Drilling|Wells)\w*)$")


def months(a, b):
    d0, d1 = date.fromisoformat(a), date.fromisoformat(b)
    return round((d1 - d0).days / 30.44)


out = []
for t, cik in CO.items():
    with gzip.open(f"{FACTS}\\CIK{cik}.json.gz", "rt", encoding="utf-8") as fh:
        f = json.load(fh)
    gaap = f.get("facts", {}).get("us-gaap", {})
    by_filing = {}
    for concept, body in gaap.items():
        if not LIKE.match(concept):
            continue
        for v in body.get("units", {}).get("USD", []):
            if v.get("form") not in ("10-Q", "10-K") or "start" not in v or v.get("fy", 0) < 2025:
                continue
            by_filing.setdefault((v["accn"], v["form"], v.get("filed", "")), []).append(
                (concept, v["end"], months(v["start"], v["end"]), v["val"]))
    out.append(f"== {t} (CIK {cik}, {f.get('entityName')})")
    for (accn, form, filed), facts in sorted(by_filing.items(), key=lambda z: z[0][2]):
        # the facts of the filing's own period: the newest end it reports
        end = max(e for _, e, _, _ in facts)
        own = sorted({(c, m, val) for c, e, m, val in facts if e == end}, key=lambda z: (z[1], z[0]))
        took = next((c for c in LIST if any(c == x for x, _, _ in own)), None)
        out.append(f"  {form} {accn} filed {filed}, period to {end}; the connector's list takes: {took or 'none'}")
        for c, m, val in own:
            mark = " (in the connector's list)" if c in LIST else ""
            out.append(f"    {c}{mark}: {m} months, {val:,}")
text = "\n".join(out) + "\n"
open(sys.argv[1], "w", encoding="utf-8").write(text)
print(text)
