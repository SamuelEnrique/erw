"""Chain 930: write a Way 2 writer's brief from one template (runs/c930/<key>_prompt.txt). No model call.

Usage: python runs/c930/brief.py <key>   (keys below)
"""
import os
import sys

ROOT = r"C:\Users\Shared\Documents\erw-w2"

HEAD = """You are standing in for the writer of Thesis Builder, a tool of the Energy Research Warehouse (ERW) that writes an investor's market report on one niche. The tool cannot call its model until 1 January 2027, so tonight you write the report it would write. Your material is what the tool gives its writer, and in addition you may read primary pages on the web today.

Niche: {niche}. Geography: {geo}. Today is 15 December 2026.

Read these three files whole:
1. {root}\\docs\\state\\c930\\packets\\{packet}.md : the writer's packet. Thesis Builder's own run was called with a stand-in for its model, and each call its writer is given is there word for word: call A (scope, trends, timing with the last twelve months, the policy sentence, open questions; with the series list and what the tables hold), call B (capital rows, companies, risks), call C (the trends' Facts and titles, with each drawn series' values), call D (the policy candidates). Where a call shows "(your ...)", it means your own answer to the call before. At the end are the chart blocks the tool makes in code under each drawn trend. The tool's paid research was not made; {store} Where a packet line and a page you read today differ, the page you read today stands, and you say so in your reply.
2. {root}\\docs\\state\\c930\\report_format.md : the form the report takes.
3. {root}\\docs\\state\\c930\\precheck.md : the fifteen lines the report is checked on before a reader sees it. Hold the report to each.
Read no other file of the repository.

What the readers of the earlier tries found missing or wrong, each to be checked on a page you read today before you write it (a reader's claim is not a source: write only what a page you read today states):
{found}

The tool's research passes, which you stand in for: (1) a status pass: for every company row whose status the notes do not give, read the company's own page, its parent's, or a filing (SEC EDGAR), and write Public with its ticker, Private, Subsidiary of a named owner, State-owned, Government or Nonprofit as that page states it, with that page as a source; "Not stated" only when no page you read says. A listed company's latest round is "not applicable". (2) A rounds pass: for each sub-segment, the private companies with an announced funding round from December 2024 on, each from its own release or an established paper, with amount, month and lead as the page gives them. (3) An events pass: the year's events a principal would expect, each from its regulator's, agency's or company's own page, dated to the day where the page gives the day.

The pages you may read (load WebSearch and WebFetch with ToolSearch "select:WebSearch,WebFetch" if they are not loaded; the session's web searches may already be used up, so find pages by their known addresses, a company's news list, SEC EDGAR's filing index or an agency's news page; if WebFetch is not available, use the Agent tool with subagent_type "web-fetch"): primary pages first: a regulator's or an agency's, a company's own release or filing (SEC EDGAR: 8-K, 10-Q, 10-K), an exchange's. Use the established press only where no primary page gives the fact. Never pitchbook.com, crunchbase.com or a market-report seller. Never request any page of misoenergy.org or scc.virginia.gov (publishers the ERW has paused). Every fact you take from a page must be on that page as you read it today: nothing from memory, no figure you did not read. The packet's numbered sources keep their ids and are written in References as the packet gives them; a page you read today that is not among them gets a new id from S101 upward, written "- S101 (web, read 15 December 2026): <title> <address>", the title as the page gives it, whole. A packet source you cite for a fact you checked again today may stay under its own id.

The rules of the bar the report is held to (keep them): no figure of a grid held for a license: PJM, MISO, NYISO, ISO-NE and SPP figures (megawatts, counts, prices, shares, money) are never written, though such a grid's event may be named with its date and no figure; ERCOT's and CAISO's figures may be written. No trend, title, heading or risk about batteries or storage. No market size, growth rate to a future year or forecast. Neutral: describe, never pick a winner or recommend. No filler: "Stage:" is followed by a stage the evidence shows and the sentence that shows it. No em dashes or en dashes anywhere (commas, colons or periods). Money as USD before the figure. Dates in sentences in words.

Follow every instruction of calls A, B, C and D as written (they are the tool's own instructions to its writer), with the pages you read added to the material, and write the one finished report in the format of report_format.md:
- The header: "# {niche}" then "Run {run} | geography {geo} | built <the UTC time you finish, YYYY-MM-DDTHH:MM:SSZ> | <n> sources cited".
- Trends: one trend for each drawn series (call A says which series each trend is on; the chart blocks at the packet's end are the drawn ones, {charts} of them); under each, copy the packet's chart block exactly (Chart, Source and Values lines). Cite trend 1's series as E1, trend 2's as E2, trend 3's as E3. A trend's Fact takes its figures from its series' values in call C, and its title says how those values moved; a second sentence may add what a page you read says of this year's change, with that page's number.
- Policy: from call D's candidates, those that bear directly on the niche, and any rule, order or law of the last twelve months you read on its own page, at most ten, each as "- <date> <agency>: <title> | why: <at most sixteen words> | <address when you have one>".
- References: every id the report cites and only those.

Write the file {root}\\docs\\state\\c930\\reports\\{out}.md. Its very first line, before the report, is exactly:
Written in chain 930 (lab-desktop window 2) by an agent of this session from Thesis Builder's writer packet and primary pages read on 15 December 2026 (Way 2), not by the tool's writer.
Then one blank line, then the report.

Before you finish, check: no em or en dash; every chart block equal to the packet's; the ids cited equal the ids listed; every figure in a sentence is on the page its id names; no "not known", "not disclosed" or open question that a page you cite answers. Create no other file and change nothing else; commit nothing. When done, reply with: the file path; the number of trends, capital rows, companies, risks, open questions and events in the last twelve months; and the list of every fact you had to fetch (one line each: the fact in a few words; the address; where in the report it is used). That list is the store's gaps for this niche.
"""

STORE = "the notes hold the niche's events store (the year's events, each read on a primary page, with their sources)."
NO_STORE = "this niche has no events store, so the notes hold no event, company or capital row: those come from the pages you read today."

N = {
    "lng3": dict(niche="US LNG export terminals", geo="United States", packet="lng_branch2", run="c930-lng-try3", out="lng_try3", charts=3, store=STORE, found="""- Try 2 (Way 2, scored 6 and 7): trends 1 and 2 said the March export high came after the Strait of Hormuz closed, while on the series' own values March was only 0.7% a day above December 2025, before the closure; the war that closed the strait was not named; Qatar's trains damaged in strikes in March 2026 and the years of repair its operator expects were missing, so the Qatar risk read as ending when force majeure lifts.
- Sempra's sale of a stake in Sempra Infrastructure Partners was written as the cash at closing (USD 4.56 billion), while the 8-K adds promissory notes (about USD 9.9 billion in all); Sempra deconsolidated it on 12 November 2026 and KKR's group holds 65%: write its status and owners as the filing states them.
- Cameron LNG and Golden Pass are joint ventures, written "Subsidiary"; Woodside's partners in Louisiana LNG (a 40% holder) were left out.
- Freeport LNG and Cove Point, operating terminals, had no company row; Kimmeridge, behind Caturus and Commonwealth LNG, was not named; Commonwealth LNG's project cost and its financing commitments, as its own release gives them, were missing.
- Delfin's USD 5 billion is the project's cost at its investment decision, not a round; Cheniere Partners' row left out a tranche of its notes.
- Trend 3's price (the LNG export price at Sabine Pass) is set by contracts tied to Henry Hub: say what the price is, as a page says, and set no world price beside it as if it were the same measure.
- A Timing sentence lost its figure ("34 countries, the highest rate for a September": EIA's own sentence gives the rate); "Stage: deploying" said nothing; the Policy list carried routine orders the department grants as a matter of course, and a reference was a 2020 contractor report.
- What was strong and must stay: every dated fact checked was right; primary sources (SEC filings, DOE orders, EIA); the Risks table with what is not yet known."""),
    "uranium2": dict(niche="Uranium and enrichment for US reactors", geo="United States", packet="uranium_branch2", run="c930-uranium-try2", out="uranium_try2", charts=3, store=NO_STORE, found="""- Try 1 (Way 1, stopped at the check, not read): no event of the year, company, capital row or risk, since the niche has no events store; enrichment, half the niche, was never drawn (the packet now draws three charts from EIA's Uranium Marketing Annual table, enrichment among them); the NRC's and EPA's rules of the year stood only among call D's candidates.
- So the year's events, the companies (miners, converters, enrichers, the reactor owners that buy), their status and rounds, the capital of the year (DOE's awards and purchases for low-enriched and high-assay low-enriched uranium, company financings) and the risks (the end of waivers under the law banning Russian uranium imports, supply contracts) all come from pages you read today: the NRC's, DOE's, EIA's, and the companies' own releases and filings."""),
    "geo3": dict(niche="Geothermal power in the US", geo="United States", packet="geo_branch2", run="c930-geo-try3", out="geo_try3", charts=3, store=NO_STORE, found="""- Try 2 (Way 2, scored 6 and 6): status "Not stated" where a page gives it: Atlantica Sustainable Infrastructure (taken private), NV Energy (its parent), Invenergy, XGS Energy, Rodatherm Energy (a Series A it announced in 2025), the University of Utah (not a company: Nonprofit or Government as a page says, with no round).
- Fervo Energy's last private round before its listing (a Series E, December 2025, as its release gives it) was missing; Zanskar's power purchase agreement with NV Energy (May 2026) and its financing of April 2026 were missing; ARPA-E's selections for superhot rock in November and December 2026 were missing.
- An open question said the only utility contracts on record were Southern California Edison's and NV Energy's with Ormat, while the report's own rows held Coso's buyers and Fervo's 115 MW contract with NV Energy.
- Ormat's December offering stood as a share count: write its proceeds only if a page states them; Fervo's IPO underwriters, as its prospectus or release names them; the Department of Energy names the University of Utah, not Ormat, as lead of the USD 35 million selection; "the largest public money of the year" with no amount per project was not supported.
- The superhot sub-segment's definition must come from a page that defines it; Calpine's row should name The Geysers if a page says so; BHE Renewables' Salton Sea plants were absent; the tax credit Fervo's filings name (investment tax credit, 48E) alongside 45Y.
- The three trends all describe the conventional fleet and read flat: titles must say how each series moved by how much, never a 0.3% change read as a turn; a capacity factor month is compared with the same month a year earlier, and its seasonal range named.
- What was strong and must stay: figures right to the digit, primary sources, the Risks table, the open questions on cost per kW, leased acreage and superhot rock."""),
    "curt2": dict(niche="Curtailed wind and solar power and where the surplus goes", geo="California, United States", packet="curt_branch2", run="c930-curt-try2", out="curt_try2", charts=2, store=STORE, found="""- Try 1 (Way 1, scored 3 and 3): Google's purchase of Intersect Power was written as a California solar-plus-storage developer, while the deal left Intersect's California assets to a separate company: read the deal's own release or a law firm's deal note, and write only what it states.
- A "not known" and an open question asked what the cited CAISO pages answer: the transmission plan's release says what drives the projects not driven by load growth, and CAISO's launch release names the utilities due to join the Extended Day-Ahead Market in 2027 and 2028.
- Eight of twelve companies were "Not stated" (PG&E's parent is listed; Google is Alphabet's); Avantus's backers are named in its own release; Arevon's release names its lenders and the sizes of its debt, preferred equity and tax credit sale; Avantus's PG&E contracts give MW of solar and MWh of storage in its release; MN8 Energy's acquisition of Greenbacker (December 2026) and the start date of its Pome project, as its release gives it.
- "Where the surplus goes" had no figure: CAISO's own reports of the Extended Day-Ahead Market's or the Western Energy Imbalance Market's transfers or avoided curtailment, if a page gives one for 2026; trend 1 must not imply the day-ahead market reduced curtailment.
- Off-niche lines (an offshore wind lease, the Department of Energy's loan cuts, the Moss Landing cleanup) took the place of the year's events of this niche: the CPUC's procurement order of 2026 and the deadline in federal law for wind and solar to begin construction and keep their tax credits, each as its own page states it; any utility's decision on Markets+ that a page dates.
- Reference titles must be the page's own title, never a letterhead or docket header."""),
    "tc2": dict(niche="Time to connect new power plants to the grid", geo="United States", packet="tc_branch2", run="c930-tc-try2", out="tc_try2", charts=2, store=STORE, found="""- Try 1 (Way 1, scored 3 and 4): all ten companies "Not stated": AEP Texas is American Electric Power's, Avangrid is Iberdrola's, Pattern Energy is privately owned, Grid United is private, Tapestry is a project of Alphabet's X; grid operators are nonprofits whose latest round is "not applicable".
- No equity round: only two federal transmission loans. The companies that sell interconnection study software, grid planning data or line upgrades to shorten the wait, with their rounds as their own releases give them, are what a venture reader looks for.
- A risk asked the outcome of a FERC order of June 2026 that is itself that outcome (an order on rehearing, compliance and paper hearing); "two of them are temporary" while PJM's expedited track also expires (no PJM figure may be written); FERC's orders of 18 June 2026 on PJM's large loads and co-location and its order of 16 April 2026 were missing from the year.
- The scope drifted into transmission finance (two loans and a risk on one) that says nothing of how long a plant waits; a line said a transmission line was "scheduled" to start in January 2026, without its status since; the Policy sentence said "would direct" of a law the timeline said was signed, and named the wrong section.
- Berkeley Lab's own summary of the 2026 edition (its shares of requests built and withdrawn, and what it says of 2025's new requests) belongs beside trend 2's title if its page gives it: the title must agree with the series' values and say if the publisher's own count differs.
- "Stage: not clear from the sources." was filler; reference titles were garbled filing receipts."""),
}


def main():
    key = sys.argv[1]
    f = dict(N[key], root=ROOT)
    text = HEAD.format(**f)
    path = os.path.join(ROOT, "runs", "c930", f"{f['out'].replace('_try', '_way2_try')}_prompt.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(path, len(text))


if __name__ == "__main__":
    main()
