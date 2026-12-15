"""Chain 906, session 22113: the how-to's and the package README's words for the battery revenue run."""
from pathlib import Path


def edit(path, pairs):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80])
        s = s.replace(a, b)
    assert chr(0x2014) not in s and chr(0x2013) not in s
    p.write_text(s, encoding="utf-8", newline="\n")


edit("docs/private_data.md", [
    ("Keep them anywhere outside the repository. Three plain forms.",
     "Keep them anywhere outside the repository. Four plain forms."),
    ("`from` is the date the term holds from. When a rate changed, write the term twice with its two dates.\n",
     "`from` is the date the term holds from. When a rate changed, write the term twice with its two dates.\n\n"
     "**A battery's statements**, one row an interval (15, 30 or 60 minutes), the lines you copy from your "
     "statements:\n\n"
     "```\nstart,discharged_mwh,charged_mwh,energy_usd,as_usd,regup_mw,regdn_mw,rrs_mw,ecrs_mw,nonspin_mw\n```\n\n"
     "The first four columns are needed: `start` as for a meter, the energy delivered to the grid and the energy "
     "drawn from it in MWh (both zero or more), and the interval's energy amount in USD (paid to you positive, paid by "
     "you negative). The others are optional: the interval's ancillary service amount in USD and the megawatts held "
     "in each service. Leave a cell empty when the statement gives no such line for that interval. **No other "
     "column**: not the resource's name, not the account.\n"),
    ("A fourth kind, `standard`, takes a file already in one of the ERW's shapes",
     "A fifth kind, `standard`, takes a file already in one of the ERW's shapes"),
    ("python -m erw.private add contract.csv --label site1 --kind terms --state TX\n```",
     "python -m erw.private add contract.csv --label site1 --kind terms --state TX\n"
     "python -m erw.private add statements.csv --label bess1 --kind statements --tz America/Chicago --state TX\n```"),
    ("Name the first day of your load's intervals with `--start` for the first; copy the other three whole.\n",
     "Name the first day of your load's intervals with `--start` for the first; copy the other three whole.\n\n"
     "The battery revenue run reads the carbon rates' two tables above and two more, each public and each for Texas: "
     "ERCOT's real-time prices at every storage resource's settlement point, the hubs and the load zones by 15-minute "
     "interval, and the day-ahead clearing prices of the ancillary services by hour:\n\n"
     "```\npython -m erw.private pull ercot_rtm_node_prices --start 2026-10-01\n"
     "python -m erw.private pull ercot_as_prices --start 2026-10-01\n```\n\n"
     "Name the first day of your statements with `--start` for both. The first is a long table: ERCOT lists seven "
     "days of these prices, and the ERW keeps what it read from 28 September 2026 on, so statements of an earlier day "
     "cannot be priced. The second is needed only when your statements hold a service.\n"),
    ("python -m erw.private large --label site1\n```",
     "python -m erw.private large --label site1\npython -m erw.private revenue --label bess1 --node ADL_RN\n```"),
    ("which is not a load's own wait.\n",
     "which is not a load's own wait. `revenue` takes a battery's statements (typed with `--kind statements --state "
     "TX`) and its settlement point as ERCOT writes it (`--node`; the name stays on your machine). In each interval it "
     "sets the statement's energy amount beside the same net energy at the point's real-time price and at the hub's, "
     "the megawatts held in each service beside the day-ahead clearing price of the hour, and the CO2 the battery "
     "moved at the grid's average rate of the hour and at AVERT's marginal rate. The difference between your "
     "statements and the point's price is what the real-time price does not explain (the day-ahead settlement, "
     "charges, adjustments): the run states it and does not split it. A day with a charge or a discharge in an hour "
     "without the average rate is left out of the CO2 sums whole, and named.\n"),
    ("- **A real meter or contract.** The meter run and the large-load run have been made on the real public tables "
     "on 14 December 2026 (chain 906), with the example meter and contract only, so their answers said they were made "
     "up.",
     "- **A real meter, contract or statement.** The meter run and the large-load run have been made on the real "
     "public tables on 14 December 2026 (chain 906), with the example meter and contract only, so their answers said "
     "they were made up. The battery revenue run was made on them on 15 December 2026 with made-up statements only. "
     "Its columns are its own, not a settlement statement's layout: you type your statement's lines into them."),
])

edit("package/README.md", [
    ("python -m erw.private large --label site1                          # a large load's intervals on its contract, "
     "CO2 at two rates, waits; sealed\n",
     "python -m erw.private large --label site1                          # a large load's intervals on its contract, "
     "CO2 at two rates, waits; sealed\n"
     "python -m erw.private revenue --label bess1 --node ADL_RN          # a battery's statements beside its point's "
     "prices, services, CO2; sealed\n"),
])
