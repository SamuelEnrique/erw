"""Chain 910, session 23003 (14 December 2026): the reader's grades of the 60 sampled facilities, written as the CSV
docs/reviews/extraction-read-2026-12-14/facilities_60.csv, and of the 32 rows extracted after 6 November (outside the
sample) as runs/c910/facilities_supplement_32.csv.

    .venv\\Scripts\\python.exe runs/c910/facilities_grades.py

The grades are a person's-eye read of each row against its stories' title and summary only (runs/c910/
facilities_read.txt), with the rubric of docs/reviews/deals-audit-2026-11-06/README.md. Only what is not the default
is typed below: the default is a facility (not_a_facility 0) with every field ok, mw_basis na, confidence_fit ok,
join ok. `changed_since` is computed: the rubric columns whose grade differs from the first read of 6 November
(sample_facilities.csv), as "column then>now".

Tags in a note, counted by facilities_tally.py (the rubric of 6 November has no column for them):
  [country not stored: X]   the words name the country X and neither table stores a country or a US state for the row
  [two places folded]       the row holds stories of two or more places
  [stored basis unstated, words say Y]   the stored mw_basis is unstated where the words give a tenant's share or a phase
"""
import csv
import json
import os

READ = "runs/c910/facilities_read.json"
OLD = "docs/reviews/deals-audit-2026-11-06/sample_facilities.csv"
OUT_DIR = "docs/reviews/extraction-read-2026-12-14"
RUBRIC = ["not_a_facility", "operator", "site", "state", "mw", "mw_basis", "status", "power_source", "utility",
          "timeline", "confidence_fit"]
DEFAULT = {"not_a_facility": "0", "operator": "ok", "site": "ok", "state": "ok", "mw": "ok", "mw_basis": "na",
           "status": "ok", "power_source": "ok", "utility": "ok", "timeline": "ok", "confidence_fit": "ok", "join": "ok"}
U = {"mw_basis": "unstated"}

G = {
 "G001": dict(note="Clean: 'Google Plans to Spend $17 Billion on Wyoming Data Center'."),
 "G002": dict(operator="missed", note="Operator missed: 'the Sky Data Centers site in Santa Rosa' is kept as the site's name only."),
 "G003": dict(**U, note="Clean on the rubric: '1GW data centre complex'. [country not stored: Australia] 'in Western Australia', no place on the row."),
 "G004": dict(note="Clean: 'Ohio Prometheus data center campus, with first phase live'."),
 "G005": dict(**U, note="Clean on the rubric: '225MW off-grid data center in Zaragoza, Spain'. [country not stored: Spain]"),
 "G006": dict(**U, note="'Nebius signs on for 50MW at Neom's Oxagon data center': a tenant's share kept as the facility's MW. [stored basis unstated, words say tenant] [country not stored: Saudi Arabia]"),
 "G007": dict(note="Clean on the rubric: 'data centers in Roubaix, France', 'operational phase'. [country not stored: France]"),
 "G008": dict(note="Clean on the rubric: 'tops out latest data center in Espoo, Finland'. [country not stored: Finland]"),
 "G009": dict(**U, note="Clean: '400MW data center eyed at old Navy cyber site in San Diego, California'; no status word."),
 "G010": dict(state="missed", status="missed", timeline="wrong", note="State and status missed: 'Indiana utility NiSource for planned data center in the state'. Year wrong: planned_year 2028 is the power deal's, 'Will commence in 2028'."),
 "G011": dict(note="Clean: 'Stack files for second building at Lancaster campus, Texas'."),
 "G012": dict(**U, note="Clean: 'pivot 18MW site into an AI data center' in 'Youngstown, Ohio'."),
 "G013": dict(status="missed", note="Status missed: 'GreenSquare launches first phase of data center campus'. [country not stored: Australia]"),
 "G014": dict(**U, note="Clean on the rubric: 'Work starts on 64MW facility', 'Mumbai campus, India'. [country not stored: India]"),
 "G015": dict(operator="missed", note="Developers missed: 'Brookfield, NextEra to Build $100 Billion AI Hub'; neither is on the row."),
 "G016": dict(**U, note="Clean: 'Soluna files to build 112MW data center building in Willacy, Texas'."),
 "G017": dict(**U, confidence_fit="too_low", note="One site, read as a facility: 'proposed 6MW data center acquisition', 'Site has the potential to expand'; clean row at 0.5. [country not stored: United States] 'enter US market'."),
 "G018": dict(**U, status="missed", timeline="missed", note="Status and year missed: 'build-out of Project Matador campus', 'due to be delivered next year'. [stored basis unstated, words say phase] 'first 222MW data center'."),
 "G019": dict(confidence_fit="too_low", note="Clean row at 0.4: 'Scaleway to build AMD-powered AI supercomputer in Sweden'. [country not stored: Sweden]"),
 "G020": dict(note="Clean on the rubric: 'Edge data center will be deployed in Swanbank'. [country not stored: Australia] 'in Queensland, Australia'."),
 "G021": dict(note="Clean on the rubric: 'lease capacity from the \"AI Gigafactory\" in the Port of Rotterdam'. [country not stored: Netherlands]"),
 "G022": dict(note="Clean: 'Cipher extends Barber Lake data center lease commitments'; no place in the words."),
 "G023": dict(**U, note="Clean on the rubric: 'begins work on KIX15 data center in Japan', 'adds 24MW'. [country not stored: Japan]"),
 "G024": dict(note="No status word in 'Yandex's data center in Kaluga has taken a hit', so the empty status is read as right. [country not stored: Russia] 'drone strikes in Russia'."),
 "G025": dict(**U, note="Clean on the rubric: 'KT Cloud plans 50MW data center project in Incheon, South Korea'. [country not stored: South Korea]"),
 "G026": dict(note="Clean on the rubric: 'additional $1bn investment in data center campus in Inzai, Japan'. [country not stored: Japan]"),
 "G027": dict(site="missed", note="Township missed: 'Newport Township, Luzerne County, Pennsylvania'; the county alone is stored. The visible words state no year for the facility."),
 "G028": dict(operator="wrong", note="Operator wrong: 'Axe Compute acquires full ownership of AI cluster', 'Duos still owns facility'; the row names Axe Compute for the facility."),
 "G029": dict(note="Clean: 'acquiring IBM's Almaden Research Center in San Jose'; the words name no state ('Silicon Valley'), so the empty state is read as right."),
 "G030": dict(**U, note="Clean on the rubric: '75MW data center in Salo, Finland', 'First phase to go live in 2028'. [country not stored: Finland]"),
 "G031": dict(note="Clean on the rubric; the row keeps Maine only of 'off remote coastlines in Maine and Alaska'."),
 "G032": dict(state="missed", status="missed", power_source="missed", note="State, status and power missed: 'NJ data center polluted for a year', 'DataOne's unpermitted generator fleet'; the row holds the operator only."),
 "G033": dict(note="Clean on the rubric: 'Castle IT to open new data center in Saint-Omer, France'. [country not stored: France]"),
 "G034": dict(note="Clean: 'Skybox & Prologis file for fourth data center in Hutto, Texas'."),
 "G035": dict(status="wrong", note="Status wrong: stored under_construction; 'First project planned for power plant at Chiba'. [country not stored: Japan] 'AI infrastructure in Japan'."),
 "G036": dict(operator="missed", status="missed", note="Operator and status missed: 'Balearic Islands launches new data center for critical government systems'; the row holds a city only."),
 "G037": dict(note="Clean: 'Google named as customer for Crusoe's data center campus in Amarillo, Texas'."),
 "G038": dict(**U, note="Clean on the rubric: 'Goodman withdraws application for 90MW data center campus in Sydney, Australia'. [country not stored: Australia]"),
 "G039": dict(confidence_fit="too_low", note="Clean row at 0.5: 'Pauses Wyoming Site'; a pause has no word in the status vocabulary, the empty status is read as right."),
 "G040": dict(not_a_facility="1", note="Not one facility: 'Plow $52 Billion Into French Data Centers', 'build up AI data centres in France'; a country, no site."),
 "G041": dict(status="missed", note="Status missed: 'on track to go live in mid-2026'. [country not stored: India] 'biggest India data center'."),
 "G042": dict(confidence_fit="too_low", note="Clean row at 0.5: 'Amazon's Chile data center moves ahead'. [country not stored: Chile]"),
 "G043": dict(confidence_fit="too_low", note="Clean row at 0.5: 'Compass Pulls Out of Massive Virginia Data Center'."),
 "G044": dict(note="Clean on the rubric: 'Microsoft Takes Over Stargate Norway Data Center From OpenAI'. [country not stored: Norway]"),
 "G045": dict(note="Clean: 'Meta Is Transforming Rural Louisiana With a $200 Billion Data Center'; no status word."),
 "G046": dict(state="missed", note="State missed: 'Microsoft to rent Texas data center dropped by Oracle and OpenAI'."),
 "G047": dict(note="Clean: 'Amazon plans $12 billion Louisiana data center buildout'."),
 "G048": dict(not_a_facility="1", note="Not one facility: 'WEC Energy boosts spending by $1 billion as Microsoft data centers expand in Wisconsin'; several sites of a state, none named."),
 "G049": dict(**U, status="missed", note="Status missed: 'to invest $11 billion in 2.5 GW data centre park in Maharashtra'. [country not stored: India] 'India's Lodha Developers'."),
 "G050": dict(operator="wrong", note="Operator wrong: 'TikTok owner weighs data center project in Brazil'; the row names TikTok. [country not stored: Brazil]"),
 "G051": dict(status="wrong", note="Status wrong: stored announced on a Memphis row whose site 'increased Tennessee gas turbines'; the plan is the 'Mississippi data center'. [two places folded]"),
 "G052": dict(confidence_fit="too_low", note="One site, read as a facility: 'Huge AI Data Center Planned for Pennsylvania Coal Plant Site'; a state only, clean row at 0.5."),
 "G053": dict(status="wrong", note="Status wrong: stored cancelled from 'OpenAI halts Stargate UK data centre project' on a row with 'First Stargate Site' and 'Stargate Sites'. [two places folded]"),
 "G054": dict(status="missed", note="Status missed: 'SoftBank, OpenAI to build AI data centre in Japan'. [country not stored: Japan]"),
 "G055": dict(not_a_facility="1", state="missed", note="Not said to be a data center: 'Super Micro to Build Third California Campus'; California is not stored either."),
 "G056": dict(status="missed", note="Status missed: 'Launches Infrastructure Region in Mexico'; the same row holds 'UAE data center struck by objects'. [two places folded] [country not stored: Mexico and UAE]"),
 "G057": dict(not_a_facility="1", note="Not a facility: 'TeraWulf jumps on $19 billion data center lease deal with Anthropic'; a lease, no site or place."),
 "G058": dict(note="Clean: 'QTS terminates Digital Gateway data center project in Virginia'."),
 "G059": dict(status="missed", note="Status missed: 'Vultr to Build $1 Billion Chip Cluster in Ohio for AI'."),
 "G060": dict(note="Clean: 'submitted a right-of-way application for a data center project on federal lands in Idaho', 'Gas-Powered', 'Ada County, Idaho'."),
}

# The 32 rows extracted after 6 November (fields_version 2236), outside the sample: the same rubric, the same reader.
X = {
 "X01": dict(read="0", note="Not read: the story is not in today's news_stories.csv; evidence 'Syntys breaks ground on 20MW data center in Qatar'."),
 "X02": dict(read="0", note="Not read: the story is not in today's news_stories.csv; evidence 'Insite DC files for four-building data center campus outside Melbourne, Australia'."),
 "X03": dict(note="Clean: 'Forest County Potawatomi Community seeks to expand Milwaukee data center'."),
 "X04": dict(**U, note="Clean: 'CDC files to develop 1.4GW data center campus in Kemps Creek, Australia'; stored basis total by the vocabulary's 'a campus of N GW'."),
 "X05": dict(note="Clean: 'Developers propose \"inference point facility\" in Swansea, Massachusetts'."),
 "X06": dict(confidence_fit="too_low", note="Clean row at 0.5: 'geothermal power in Utah ... for a proposed campus'; the 396 MW of power is rightly not the facility's MW."),
 "X07": dict(note="Clean: 'Z Squared Advances Debt-Free Arkansas AI Campus'."),
 "X08": dict(utility="wrong", note="Utility wrong: 'inks MoU with Blue Whale Energy to explore feasibility of a distributed virtual power plant'; a study partner, not a supplier."),
 "X09": dict(**U, note="Clean: 'L&T breaks ground on second Chennai data center', '52MW facility to support firm's cloud unit, Vyoma'."),
 "X10": dict(site="missed", note="Site missed: 'Hyundai to develop data center in Saemangeum'; the row has the country only."),
 "X11": dict(**U, note="Clean: '700MW data center project proposed outside Lansing, Michigan'."),
 "X12": dict(**U, note="Clean: 'OneQode leases 14MW from AdaniConneX in India'; stored basis tenant, as the words say."),
 "X13": dict(status="wrong", note="Status wrong: stored cancelled; 'Quantum DC cancels Australian data center community meeting', the meeting and not the project."),
 "X14": dict(mw_basis="total", note="Clean: 'contracted large loads ... a 10.4-GW data center in Ohio being developed by SB Energy'."),
 "X15": dict(**U, mw="wrong", note="MW doubtful: 'reserved combined cycle turbines for a 1.2-GW data center-focused project in West Virginia' reads as the generation project's size."),
 "X16": dict(**U, site="missed", note="Site missed: 'Docklands office campus in UK', 'next to existing London campus'; the row has the country only."),
 "X17": dict(note="Clean: 'Volta acquires Reynolds House data center site in Manchester'."),
 "X18": dict(confidence_fit="too_low", note="Clean row at 0.5: 'Banks Shelve Bond Sale for Anthropic-Tied Texas Data Center'; the operator is read from 'Anthropic-Tied'."),
 "X19": dict(power_source="missed", note="Power missed: 'Gigawatt-scale off-grid data center campus proposed in Western Australia'."),
 "X20": dict(note="Clean: 'US Signal acquires data center in Hillsboro, Oregon'."),
 "X21": dict(site="missed", note="Site missed: 'proposed outside Adelaide, Australia'; the row has the country only."),
 "X22": dict(**U, note="Clean: '520MW data center planned in Eatonton, Georgia'."),
 "X23": dict(**U, operator="missed", status="wrong", note="Owner missed: 'leasing 22.5MW from atNorth data center in Denmark'. Status wrong: stored announced; 'Company goes live', and 'plans' is the 'global backbone expansion'."),
 "X24": dict(note="Clean: 'OpenAI applies for federal permit to build portion of Effingham County, Georgia, data center'."),
 "X25": dict(note="Clean: 'AirTrunk Secures $3 Billion Green Loan for Sydney Data Center'."),
 "X26": dict(note="Clean: 'Cadence unveils Nvidia-powered AI data center in Munich, Germany'."),
 "X27": dict(**U, note="Clean: 'launching with 30MW at group's planned Cambridge development'."),
 "X28": dict(note="Clean: 'Reserve Bank of India launches data center in Bhubaneswar, Odisha', stored operating."),
 "X29": dict(status="wrong", note="Status wrong: stored permitted; 'Google ordered to suspend site work at two data centers', and 'cleared' is '250,000 trees were cleared'."),
 "X30": dict(note="Clean: 'AWS plans to expand data center footprint in Montgomery County, Missouri'."),
 "X31": dict(note="Clean: 'open house to discuss plans in Posey County, Indiana', its own row beside the Missouri one."),
 "X32": dict(note="Clean: 'Microsoft acquires 37 acres in Licking County, Ohio', 'expand its data center footprint'."),
}


def main():
    d = json.load(open(READ, encoding="utf-8"))
    old = {r["n"]: r for r in csv.DictReader(open(OLD, encoding="utf-8"))}
    rows = []
    for x in d["sample"]:
        g = {**DEFAULT, **G[x["n"]]}
        then = old.get(x["earlier_n"])
        changed = ""
        if then:
            assert then["entity_id"] == x["project_id"], x["n"]
            changed = "; ".join(f"{c} {then[c]}>{g[c]}" for c in RUBRIC if then[c] != g[c])
        pf = x["projects"][0]["fields"]
        assert pf["fields_version"] == "upgraded" and pf["extracted_at"][:10] <= "2026-11-05", x["n"]
        assert len(g["note"]) < 300, (x["n"], len(g["note"]))
        rows.append({"n": x["n"], "entity_id": x["entity_id"], "earlier_n": x["earlier_n"], **{c: g[c] for c in RUBRIC},
                     "join": g["join"], "changed_since": changed, "note": g["note"]})
    assert len(rows) == 60 and set(G) == {r["n"] for r in rows}
    os.makedirs(OUT_DIR, exist_ok=True)
    cols = ["n", "entity_id", "earlier_n"] + RUBRIC + ["join", "changed_since", "note"]
    text = []
    for path, body, cs in [(os.path.join(OUT_DIR, "facilities_60.csv"), rows, cols)]:
        with open(path, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cs, lineterminator="\n")
            w.writeheader()
            w.writerows(body)
        text.append(open(path, encoding="utf-8").read())
    sup = []
    for x in d["outside_sample"]["extracted_after_6_november"]:
        g = {**DEFAULT, "read": "1", **X[x["n"]]}
        assert len(g["note"]) < 300, (x["n"], len(g["note"]))
        pf = x["projects"][0]["fields"]
        sup.append({"n": x["n"], "entity_id": x["entity_id"], "first_story_at": pf["first_story_at"][:10],
                    "extracted_at": pf["extracted_at"][:10], "read": g["read"], **{c: g[c] for c in RUBRIC},
                    "join": g["join"], "note": g["note"]})
    assert len(sup) == 32 and set(X) == {r["n"] for r in sup}
    path = "runs/c910/facilities_supplement_32.csv"
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(sup[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(sup)
    text.append(open(path, encoding="utf-8").read())
    assert not any(chr(0x2014) in t for t in text), "an em dash in a written file"
    print("facilities_60.csv:", len(rows), "rows;", sum(1 for r in rows if r["changed_since"]), "with a grade that differs from 6 November")
    print("facilities_supplement_32.csv:", len(sup), "rows;", sum(r["read"] == "1" for r in sup), "read")


if __name__ == "__main__":
    main()
