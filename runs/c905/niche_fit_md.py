"""Chain 905: docs/state/c905/niche_fit.md, written from the fit check's own ranking (warehouse/thesis/fit.py), no model
call, no request. The notes column is the window's, written by hand beside the check's arithmetic.

Usage: python runs/c905/niche_fit_md.py TABLE_DIR OUT.md
"""
import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "warehouse", "thesis"))
import fit as ft  # noqa: E402

NOTES = {
    "ercot_merchant_storage": "Three tables: the fleet (EIA-860M), what it earned day-ahead (ERCOT's 60-day disclosures, December 2025 to September 2026) and the reserve prices it sells into. Bar line 7 names \"a trend or title about batteries or storage\": every reader of the six storage tries of 10 December recorded it and did not count it for a storage niche; it stays a risk",
    "generator_time_to_connect": "Berkeley Lab's yearly summaries end with 2025; ERCOT's and CAISO's own queues add MW entered. The writer drew power plants' waits for the datacenter niche, where readers failed them as a neighbour; here they are the niche's own",
    "queue_withdrawals": "Two series new on 14 December: Berkeley Lab's withdrawals by year of withdrawal (a third of withdrawn requests carry no date and are in no year) and CAISO's own withdrawals and completions by year (to 2025)",
    "curtailment_surplus": "CAISO only: SPP is a held grid, and ERCOT's output below its limits is held from September 2026 (two months, too short). The surplus side is CAISO's batteries charging (September 2025 on); exports are not held as a series",
    "lng_exports": "Strong series, but the companies are mostly listed (Cheniere, Venture Global, NextDecade): bar line 3's rounds are few",
    "ev_fast_charging": "Yearly to 2025 (DOE AFDC, counted near each December's end): the newest year is a year back",
    "rng_transport": "EPA moved renewable natural gas from fuel category 190 to 215 in 2025, so the yearly series by category break; the monthly D3 total and the LCFS price fit",
    "geothermal_power": "EIA's US geothermal generation (an outside series, read at the run) and the fleet's capacity factor; the fleet's capacity is level since 2025 and does not fit. Next-generation geothermal has no series of its own",
    "wood_pellets": "One table (EIA's monthly densified biomass survey): two charts at most",
    "uranium_fuel": "One table, yearly to 2025 (EIA's Uranium Marketing Annual): two charts at most",
    "datacenter_time_to_power": "Refused: no series counts the months a data center waits. ERCOT's large-load report counts loads approved and their peaks (to 19 June 2026 in the warehouse); the ERW's own table of waits is internal",
    "gas_beside_datacenters": "Refused: the generator inventory and the data center tables are snapshots; no series pairs a gas plant with a data center site",
    "large_load_waits": "Refused, as datacenter time to power: where waits are measured, the ERW holds them only in an internal table (large_load_waits)",
    "nuclear_restarts_uprates": "Refused: the NRC's approved uprates are level since 2021, so they measure no change of the last years; restarts have no series. What readers failed in nine tries",
}


def main():
    table_dir, out = sys.argv[1], sys.argv[2]
    today = dt.datetime.now(dt.timezone.utc).date()
    cat = ft.sr.catalog(table_dir)
    res = ft.rank(cat, today, table_dir)
    L = ["# Niches ranked by fit to the warehouse (chain 905, 14 December 2026)", "",
         "Written by `runs/c905/niche_fit_md.py` from the fit check's own ranking (`warehouse/thesis/fit.py --rank`), no model call and",
         "no request: the tables on the data machine as they stood today, under `coverage.csv` as committed there today (`1319ce38b`,",
         "02:35 PST). A niche fits when at least two current, moving series that measure its own question can be drawn by a run",
         "(one a measure, at most two from one table). Its question and the series that answer it are written in `fit.py`, judged",
         "from each table's header and rows; the count is the check's. Best fit first: series a run can draw, then tables, then",
         "the latest value.", "",
         "| # | Niche | Its own question | Series a run can draw | Tables | Latest value | Fit | Notes |",
         "|---:|---|---|---:|---:|---|---|---|"]
    for i, r in enumerate(res, 1):
        tables = len({f.get("table") or f["id"] for f in r["drawable"]})
        latest = max([ft._last_period(f["span"]) for f in r["drawable"]] or [""]) or "none"
        L.append(f"| {i} | {r['name']} | {r['question']} | {len(r['drawable'])} | {tables} | {latest[:7]} | {'fits' if r['ok'] else 'refused'} | {NOTES.get(r['key'], '')} |")
    L += ["", "## Each niche's series", ""]
    for i, r in enumerate(res, 1):
        L.append(f"### {i}. {r['name']} ({'fits' if r['ok'] else 'refused'})")
        L.append("")
        for f in r["drawable"]:
            L.append(f"- Drawn: `{f['id']}` ({f['span']}): {f['what']}")
        for f in [f for f in r["fits"] if f not in r["drawable"]]:
            L.append(f"- Fits, not drawn with the others (a measure counted already, or a third chart of one table): `{f['id']}`")
        for u in r["unfit"]:
            L.append(f"- Does not fit: `{u.get('id') or u.get('rule')}`: {u['why']}")
        for x in r["near"]:
            L.append(f"- Held nearest: `{x['id']}` ({x['span']}): {x['what']}")
        if r["refusal"]:
            L.append(f"- The refusal a run gives: {r['refusal']}")
        L.append("")
    L += ["## What Part C takes from this", "",
          "- The order of Part C is this table's order among the niches that fit: one niche until two fresh readers each give 7 or",
          "  more, or three failures, then the next.",
          "- The four refused niches are not written; each refusal is what a run of it now prints, before any call is paid for.", ""]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"{len(res)} niches written to {out}")


if __name__ == "__main__":
    main()
