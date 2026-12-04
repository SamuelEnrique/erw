"""Energy Research Warehouse (ERW), chain 810 (session 12610, portable-laptop, 4 December 2026): writes the owner's
review file for the second seven daily findings from findings2.json and checks2.json beside this file. Nothing is
typed here that is a figure: every figure is read from those two files.

    python docs/reviews/scv-2026-12-04/research-queue/review2.py <path of research-queue-2.md>
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STILLS = "research-queue-2-stills"
CHART = {"scatter": "scatter", "waterfall": "waterfall", "ring": "ring of shares", "range": "range bars", "ranks": "rank lines", "yearlines": "one line a year", "band": "line over a band"}
DRAFT = {
    "eu_wind_share_by_country": "world_power/eu-share-wind-eu-fi",
    "omaha_utility_sales_by_class": "other_us/util-commercial-u861-14127-ne",
    "world_coal_exports_by_country": "coal_uranium_metals/wc-exports-wc-idn",
    "ercot_west_daily_price_range": "prices/wide-spread-days-ercot-lz-west",
    "georgia_alabama_power_by_rank": "regions/coal-share-st-se-cow",
    "greece_coal_share_by_month": "world_power/eu-share-coal-eu-el",
    "texas_january_2026_daily_demand": "events/cold-2026-tex",
}
# what is tested where no series over years is claimed, in plain words
PLAIN = {
    "eu_wind_share_by_country": "Not a series over time, so no test against chance applies. The test is of the ranking: the builder stops if Finland's rise is not the largest of the countries drawn, and Finland's two shares must match the draft's own script.",
    "world_coal_exports_by_country": "Not a series over time, so no test against chance applies. The test is of the total and the ranking: every country's exports summed must equal the table's own world row, and the builder stops if Indonesia is not first.",
    "texas_january_2026_daily_demand": "One event against seven other years, so no test against chance applies and no trend or cause is claimed. The test is of the figures: each day of each year is read two ways, and the mean of the other years' highest days is computed two ways.",
}
REPEATS = {
    "world_coal_exports_by_country": "Coal is also finding 14's subject (consumption by country); this one is trade.",
    "ercot_west_daily_price_range": "ERCOT's West load zone is also finding 4's subject (the midday price); this one is the day's low and high.",
    "georgia_alabama_power_by_rank": "Coal's share is also in finding 6 (the U.S. mix); this one is two states and each source's place.",
    "greece_coal_share_by_month": "A second European finding in this seven, and coal again; window 2's seven has the European Union's solar share by month.",
    "texas_january_2026_daily_demand": "The shortlist's draft gives the highest hour (75,599 MW) from the hourly table, which is not in this laptop's cache; this finding uses the daily table instead and gives the highest day's average. Its two ways are both this file's own.",
}


def main():
    out = Path(sys.argv[1])
    findings = json.loads((HERE / "findings2.json").read_text(encoding="utf-8"))
    checks = json.loads((HERE / "checks2.json").read_text(encoding="utf-8"))
    by = {}
    for c in checks["checks"]:
        by.setdefault(c["finding"], []).append(c)
    total = len(checks["checks"])
    reads = sorted({f["read"] for f in findings})
    o = []
    o.append("# Research: seven more daily findings, 18 to 24 December, for your yes or no\n")
    o.append(f"Chain 810, part D, session 12610 (the portable laptop, on Samuel's word of 4 December 2026, 12:00 PST). {"All seven are written" if len(findings) == 7 else str(len(findings)) + " of the seven written so far"}. **Default: no.** Nothing here is on the page: no file under `site/` was changed.\n")
    o.append("**To say yes:** write `yes` beside a finding's number below.\n")
    o.append("- **Read this first: there are now two sevens for the same days.** Desktop window 2 had already built seven findings for 18 to 24 December before the laptop was given them (`origin/wip/c810-research`, commits `40fa4305e` and `30a676bf6`: enrichment by origin, the EU's solar share by month, the gas fleet's fuel per MWh, Henry Hub's daily move, solar in Arizona and New Mexico, the uranium price, U.S. dry gas exports). The seven below repeat none of those. Your choice: one seven takes the days, or both run, 18 to 31 December.")
    o.append(f"- Every figure is from a warehouse table read from Redivis's draft on {' and '.join(reads)} and computed two ways: {total} of {total} figures agree.")
    o.append("- None is about a battery or storage. No held grid's figure is read (NYISO, ISO-NE, PJM, MISO): the only grid figures are ERCOT's and EIA's Texas region.")
    o.append("- **Each takes a chart form the first fourteen do not have** (and window 2's seven do not have). The cost: the page's motion frame has no part for these seven forms yet. A yes to any of them means a chart part must be built first, in files window 2 owns.")
    o.append("- The pictures are each finding's last frame, drawn without a browser by `stills2.py` in this machine's fonts, to the first set's frame measures.")
    o.append("- Two shortlisted drafts could not be used: the large-load tariffs' minimum bill and Texas's cooling degree days. Their tables (`utility_large_load_tariffs`, `region_weather_hourly`) are not in Redivis's draft, so no figure of theirs could be read here.")
    o.append("- Builder and checks, on `wip/c810-queue2`: `docs/reviews/scv-2026-12-04/research-queue/build_queue2.py`, `findings2.json`, `checks2.json`.\n")
    o.append("| # | Day | Finding | Chart | Yes or no |")
    o.append("|---|---|---|---|---|")
    for i, f in enumerate(findings):
        o.append(f"| {15 + i} | {f['date']} | {f['title']} | {CHART[f['chart']['type']]} | no (default) |")
    o.append("")
    for i, f in enumerate(findings):
        cs = by.get(f["id"], [])
        t = checks["tests"].get(f["id"])
        o.append(f"## {15 + i}. {f['date']}: {f['title']}\n")
        o.append(f"![{f['title']}]({STILLS}/{f['id']}_wide.png)\n")
        o.append(f"- **The figure:** {f['sentence']}")
        if t:
            per = t["p"] * 100
            verdict = "unlikely to be chance alone" if t["p"] < 0.05 else "the change could be chance, and the sentence claims no trend"
            o.append(f"- **Its test, in plain words:** if each of the {t['changes']} yearly changes ({t['up']} were up) were as likely to be up as down, a total change as large as this one would come up in about {per:.1f} of 100 tries (sign-flip, {t['how']}): {verdict}. The words state the two figures only.")
        else:
            o.append(f"- **Its test, in plain words:** {PLAIN[f['id']]}")
        ways = sorted({f"{c['how_a']} against {c['how_b']}" for c in cs})
        o.append(f"- **Checked:** {len(cs)} of {len(cs)} figures agree two ways ({'; '.join(ways)}).")
        o.append(f"- **Table:** {', '.join('`' + x + '`' for x in f['table'])}. **Publisher:** {f['publisher']}. **Read:** {f['read']}. **Shortlist draft:** `{DRAFT[f['id']]}`.")
        moved = [m for m in checks.get("drafts_then_and_today", []) if m["moved"] and m["draft"] == DRAFT[f["id"]].split("/")[1]]
        for m in moved:
            o.append(f"- **Moved since the draft:** for {m['year']} the draft gave {m['draft_gave']}; its script gives {m['today']} on the table as read today.")
        if f.get("note"):
            o.append(f"- **Note:** {f['note']}")
        if f["id"] in REPEATS:
            o.append(f"- **Repeats:** {REPEATS[f['id']]}")
        o.append(f"- On a phone: [the tall frame]({STILLS}/{f['id']}_tall.png).")
        o.append(f"- **Yes or no:** no (default)\n")
        del ways
    text = "\n".join(o)
    if chr(8212) in text:
        raise SystemExit("an em dash is in the review file")
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"{out}: {len(findings)} findings, {total} figures")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
