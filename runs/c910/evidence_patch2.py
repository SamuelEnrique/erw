"""Chain 910: the evidence file after the cold read (docs/state/c910/evidence_cold_read.md) and the register of 12:28 UTC.

    .venv\\Scripts\\python.exe runs\\c910\\evidence_patch2.py [--dry]

1. Lines 1 to 123 (the head, section 0, sections 1.1 and 1.2) are replaced by runs/c910/evidence_top.md.
2. Each pair below is (old text, new text); every old text must be in the rest of the file exactly once, or nothing is
   written and the pairs that failed are printed.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = os.path.join(ROOT, "docs", "accelerator", "evidence_2026-12-14.md")
with open(P, encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
cut = s.index("### 1.3 What other projects publish at this phase, and where they are ahead")
with open(os.path.join(ROOT, "runs", "c910", "evidence_top.md"), encoding="utf-8") as f:
    top = f.read().replace("\r\n", "\n").rstrip("\n") + "\n\n"
rest = s[cut:]

PAIRS = [
    # 1.3
    ("| Halcyon (Halcyon Carbon Inc.) | Its own pages are not quoted: its terms forbid access by any tool but a browser (section 4). From search summaries only, pages not read, to be confirmed by a person in a browser: regulatory filings of the 50 state commissions, FERC, ISOs and RTOs; trackers refreshed monthly | Not established |",
     "| Halcyon | Its own pages are not quoted: its terms forbid access by any tool but a browser (section 4). From search summaries only, pages not read in a browser by a person: its catalog draws on the 50 state commissions, FERC, ISOs and RTOs; trackers refreshed monthly | Not established |"),
    ("| The Stanford integrated platform | Planned, in the page's future tense: \"integrating data",
     "| The Stanford integrated platform | The page says, in the future tense: \"integrating data"),
    ("The ERW shows four publishers' grid data (ERCOT, CAISO, SPP and EIA's); NYISO, ISO-NE and MISO are held as \"license needed\" and PJM is internal (section 1.1).",
     "The ERW publishes the operators' own data for ERCOT, CAISO and SPP; the tables of NYISO, ISO-NE and MISO are held as \"license needed\" and PJM's own are internal; EIA's public tables carry all seven for demand, generation and interchange (section 1.2)."),
    ("Of the ERW's 159 public tables of daily or finer data, 70 are within a week as of today and 30 within two days [C2].",
     "Of the ERW's 160 tables of daily or finer data flagged public, 70 are within a week as of today and 30 within two days [C2]."),
    ("542 tables public by verdict, 59 unsettled, 117 internal [L8.2].", "544 tables public by verdict, 59 unsettled, 117 internal [L8.2]."),
    ("The ERW keeps each write in its own archive (section 1.1); no DOI is on a raw input.",
     "The ERW keeps each write in its own archive (section 1.1); `warehouse/archive/README.md` and `ARCHITECTURE.md`, section 1a, name no DOI for a raw input."),
    ("The ERW holds 718 tables and 201.3 million rows (section 1.1).", "The ERW holds 720 tables and 201.4 million rows (section 1.1)."),
    ("The ERW's `policy_actions` holds 2,219 rows from 5 sources in the register of 11 December (`coverage.csv`); one state commission is paused (section 1.1).",
     "The ERW's `policy_actions` holds 2,219 rows from 5 sources, two of them state commissions' news pages, California's and Texas's (`coverage.csv`, the table's last run of 11 December; `sources.csv`); one state commission is paused (section 1.1)."),
    ("with nothing built, there is no count to set beside the ERW's.", "the pages read give no count to set beside the ERW's."),
    ("Ask the Grid says source and vintage are on \"every field on an asset profile\" [A2]; that is a statement",
     "Ask the Grid says \"Every field on an asset profile carries the source and vintage that established it\" [A2]; that is a statement"),
    # 2.1
    ("every number in an answer must appear in a tool result (`warehouse/chat/README.md`).",
     "every number in an answer must appear in a tool result, in the question, or in a tool argument (`warehouse/chat/README.md`, \"The post-check\")."),
    ("and not released: 542 warehouse tables, 171,770,566 rows, 35.49 GB, each described,",
     "and not released: the draft held 546 tables and 35.49 GB (542 warehouse tables with 171,770,566 rows, the v1.0 starter table and three metadata tables), each described,"),
    ("`package/llms.txt`, the briefing for AI assistants: 1,581 lines [K4].", "`package/llms.txt`, the briefing for AI assistants: 1,583 lines [K4]."),
    ("The sixty were not asked again as a whole after that; the summary block above is the only full run.",
     "The repository holds one outcomes file for the sixty, `site/data/research/sixty_c840.json`, in which 57 were asked."),
    # 2.2: six lines the cold read found missing
    ("- **\"Each row carries its license.\"** Three tables have a license column [T].",
     "- **\"Each row carries its license.\"** Three tables have a license column [T].\n"
     "- **\"Users\", \"customers\" or \"a team\".** \"No customers, no revenue, no service level. Nothing in this repository records any of the three.\" (`docs/positioning.md`, section 7); of users and funders it can name, \"The ERW can name none\" (section 3a.5).\n"
     "- **\"More accurate\" than another project.** \"No number of the ERW was compared with a number of either company for this document.\" (`docs/positioning.md`, section 7.) None was compared today either.\n"
     "- **\"13,252 tests pass.\"** They are counted `def test_` lines; no test was run for this file. The package's own tests failed 150 of 801 on the code machine on 6 November 2026, by its files being older than the record (`package/README.md`, \"Tests\").\n"
     "- **\"The release has a DOI\", of v1.0.** The DOI is the dataset's; \"v1.0's own DOI field is empty\" (`docs/reviews/review-2026-12-11-release.md`, section E).\n"
     "- **\"The Redivis record is kept current by the daily run.\"** \"the daily run uploads to the old account's dataset, not to this one. Nothing scheduled writes this draft\" (the same file, section E).\n"
     "- **\"The staged release is clean as it stands.\"** On 12 and 13 December the daily run's check found identifiers of internal tables in the staged release's files; they were taken out in the repository today (`docs/state/progress_c900.md` on `origin/wip/c900-notes`). Redivis was not read today, so the draft's own text is not known."),
    # 2.3
    ("| The Stanford integrated platform | Planned: \"a near-real-time visualization and decision-support tool\" [S5]",
     "| The Stanford integrated platform | The page says, in the future tense: \"The platform will serve as a near-real-time visualization and decision-support tool\" [S5]"),
    ("The ERW has none: its AI readers are its own pages, in review or internal (section 2.2).",
     "The ERW has none: its AI readers are its own, each in review or internal (`docs/architecture/three-phases.md`, section 2.3)."),
    ("The ERW's dataset has a DOI and one released table; the full release is staged, not released (section 2.1).",
     "The ERW's dataset has a DOI and one released table; the full release is staged, not released (`package/README.md`; `docs/reviews/review-2026-12-11-release.md`, section A)."),
    ("The ERW's `llms.txt` and codebook give units, periods, licenses and method notes (section 2.1); they hold no aggregation rules.",
     "The ERW's `llms.txt` gives each public table's \"one-line description, unit, period, granularity, license, method note and download address\" (`package/README.md`, \"The tables\"); a rule for aggregating a table was not found in it (a search for \"aggregat\" finds 10 lines; those read are table descriptions)."),
    ("- **Installed where people already work.**", "- **Listed in assistants' directories.**"),
    ("Not found for any of the six (`docs/state/c910/others_read.md`, section 8).",
     "Not found on the pages read of the five projects whose pages were read; Halcyon's were not read (`docs/state/c910/others_read.md`, section 8)."),
    ("and says \"The agent's answers and the grid data may be incomplete, delayed, or wrong.\" [A4]",
     "and says \"The agent's answers and the grid data may be incomplete, delayed, or wrong.\" [A4] [A5]"),
    # 3.1
    ("the average-rate tons are \"not the CO2 the plant displaces\" |",
     "the average-rate tons are \"not the CO2 the plant displaces\" (`docs/methods/battery_carbon.md`, section 6) |"),
    ("- The battery's default case (ERCOT, 4 hours): 47.2 t of CO2 per MW avoided at the average rate and 99.4 t per MW added at the marginal rate:",
     "- The battery's default case (ERCOT, 4 hours), over the 359 days counted of twelve months: 47.2 t of CO2 per MW avoided at the average rate and 99.4 t per MW added at the marginal rate:"),
    ("The Stata files have not been run: no machine of the ERW has Stata (`docs/methods/datacenter_pays_algorithm.md`).",
     "The Stata files have not been run: Stata is on neither the data machine nor the code machine (`docs/methods/datacenter_pays_algorithm.md`; `docs/methods/research_typed_questions.md`)."),
    ("both built on 10 December 2026 by `warehouse/derived/decision_records.py`; \"no figure is typed by hand\" [P].",
     "both built on 10 December 2026 by `warehouse/derived/decision_records.py` [P]; \"No figure is typed by hand.\" (`docs/methods/decision_record.md`)."),
    ("- As the page computes them, printed today by `site/scripts/c820-decisions-print.mjs` [P]:",
     "- Dollars and tons at the average rate as the page computes them, printed today by `site/scripts/c820-decisions-print.mjs`; the marginal column from the two files (records 1 and 3) and from the method notes (records 2 and 4) [P]:"),
    ("| +397 t: the sign turns,", "| +398 t: the sign turns,"),
    ("A sixth set of twenty has no results file on main.",
     "A sixth file of twenty questions has no results file in the checkout; the method note records sixteen answered and four refused."),
    ("Its cost was USD 0.1038 a question on average in the sixty, as that file records it,",
     "Its cost was USD 0.1038 on average for the 44 questions of the sixty that reached the planner, as that file records it,"),
    ("a run stops at USD 1.00 in the code (`warehouse/thesis/run.py`) [P].",
     "a run stops at USD 1.00 in the code (`warehouse/thesis/run.py`; `docs/state/c910/phase3_facts.md`, section 5.1)."),
    # 3.2
    ("The ones a reader is most likely to reach for:", "Fifteen of them:"),
    ("- **\"About 9,900 t\" for a 100 MW battery as a settled figure.** The audit gives a range of about 8,500 to 12,000 t, as little as 800 to 3,300 t under another reading, and near zero at a long-run rate.",
     "- **\"About 9,900 t\" of CO2 added a year by a 100 MW battery, as a settled figure.** The audit gives about 8,500 to 12,000 t a year at the latest published fossil rates, 14,000 to 15,000 t at the hourly rates measured in 2006 to 2011, as little as 800 to 3,300 t if the hours it charges at a zero or negative price are met by surplus wind and solar, and near zero at a long-run rate (`docs/reviews/carbon-audit-2026-12-11.md`)."),
    ("- **A count of three worked records.** The files hold four.",
     "- **A count of three worked records.** The files hold four.\n"
     "- **\"Research's stored answers are findings\", or \"each card gives its true read day\".** Of the ten stored answers none has a comparison from the reader's world or a person in it, two give a read day false on its face, and three rest on a table last read in October; asked again today, one changed sign against a year before (`docs/reviews/research-editor-read-2026-12-14.md`)."),
    # 3.3
    ("| The Stanford integrated platform | Planned: \"the platform will generate new metrics",
     "| The Stanford integrated platform | The page says, in the future tense: \"the platform will generate new metrics"),
    ("Its caution: \"The service informs decisions; it does not make them.\" [A5] |", "Its caution: \"The service informs decisions; it does not make them.\" [A4] [A5] |"),
    ("- **In use, by anyone.**", "- **Open on a free account.**"),
    ("The ERW holds ERCOT node price tables (`ercot_node_prices_hourly`, `ercot_rtm_node_prices`, in `coverage.csv`),",
     "The ERW holds ERCOT node price tables (`ercot_rtm_node_prices`, public; `ercot_node_prices_hourly`, internal; `coverage.csv`),"),
    ("- **Used to finance assets.** Modo Energy says its curves \"priced $3.5Bn+ of transactions\" [M7].",
     "- **Curves its page says priced transactions.** Modo Energy says its curves \"priced $3.5Bn+ of transactions\", a volume its page calls estimated [M7]."),
    ("Grid Status's Markets team and Modo Energy's \"more than 70\" analysts write daily and take calls [G25] [M1].",
     "Grid Status's Markets team writes daily analysis and takes advisory calls [G25] [G21]. Modo Energy says its team is \"more than 70 power market analysts, data scientists, and engineers\" [M1] and offers written research and advisory [M9] [M2]."),
    ("Ask the Grid's regulatory record and, from search summaries only, Halcyon's trackers cover the 50 state commissions [A13]. The ERW's policy monitor holds five sources.",
     "Ask the Grid says it holds \"every energy case at the 50 state utility commissions\" [A13]; from search summaries only, pages not read, Halcyon's catalog draws on all 50 state commissions. The ERW's `policy_actions` reads 5 sources, two of them state commissions' news pages, California's and Texas's (`sources.csv`)."),
    ("In what it plans to measure: \"electricity not served during outages\", and equity across regions [S5]. Neither is among the figures of the tools in section 3.1; the register does hold `generation_outages_hourly` and `census_county_population`.",
     "The page says the platform will give \"estimates of electricity not served during outages\" and names equity across regions [S5]. Neither is among the figures of the tools in section 3.1. The register holds `generation_outages_hourly` (generating capacity out of service as CAISO and SPP report it, not electricity not served) and `census_county_population` (population); outages and equity are what \"the ERW does not measure\" (`docs/architecture/three-phases.md`, section 4.3)."),
    ("the Stanford page plans assessments of investments that \"lower emissions\" [S5].",
     "the Stanford page says the platform will give \"assessments of investments that can improve reliability, reduce costs, lower emissions, and strengthen resilience\" [S5]."),
    ("Three of the six projects have more pages than were read, and Halcyon's own pages were not read at all.",
     "Every project has more pages than were read, and Halcyon's own pages were not read at all."),
    # 4
    ("Nothing from those copies is quoted or used in this file. What is said of Halcyon above is from search summaries, each marked, and needs a person's reading in a browser.",
     "Nothing from those copies is quoted or used in this file except this one sentence of the terms page (`https://halcyon.io/terms-of-service`). What is said of Halcyon above is from search summaries, each marked; its pages were not read in a browser by a person."),
]
bad = [(o[:70], rest.count(o)) for o, _ in PAIRS if rest.count(o) != 1]
if bad:
    print("NOT WRITTEN;", len(bad), "pairs did not match exactly once:")
    for b in bad:
        print("  ", b)
    sys.exit(1)
for o, n in PAIRS:
    rest = rest.replace(o, n)
out = top + rest
print("pairs applied:", len(PAIRS), "| em dashes:", out.count(chr(0x2014)), "| lines:", out.count("\n"))
if "--dry" not in sys.argv:
    with open(P, "w", encoding="utf-8", newline="") as f:
        f.write(out.replace("\n", nl))
    print("written")
