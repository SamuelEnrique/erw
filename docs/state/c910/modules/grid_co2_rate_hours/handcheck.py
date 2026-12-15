"""Chain 910, session 23041: a hand check of the hours-of-the-day reading of q_grid_co2_rate, by another route.

    python runs/c910/handcheck_grid_co2_rate_hours.py

The csv module only: no pandas, no code shared with the module. It reads carbon_intensity_hourly.csv row by row from the read-only in-dir
(GCH_IN, default <repo>/runs/c910/in), keeps the rows of eia930:CISO and eia930:ERCO, intensity_demand, whose hour
starts in the UTC year 2025 (the last row of an hour written twice), turns each UTC hour into the grid's local standard hour with datetime
arithmetic (UTC-8 for CAISO, UTC-6 for ERCOT), and takes the plain mean of the rates in each of the 24 hours of the day. It then prints each
figure beside the card's own (the card JSONs written by runs/c910/gch_ask.py): the fifth thirty's gd02 (CAISO 2025), ERCOT 2025, and the
two grids over the hours both hold. Exit 1 if any figure differs at four decimals, or at the one decimal the card prints.

Below the check, and on no card: the same 24 means from intensity_generation (to see which way the clock runs: solar pulls the generated
rate down in the middle of the local day), and, month by month, CAISO's cleanest hour of the day.
"""
import csv
import datetime as dt
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
IN = os.environ.get("GCH_IN", "<repo>/runs/c910/in")
YEAR = 2025
OFFSET = {"CAISO": -8, "ERCOT": -6}
ENTITY = {"eia930:CISO": "CAISO", "eia930:ERCO": "ERCOT"}
FLOOR = 0.95
CARDS = {"CAISO alone (gd02)": (["CAISO"], os.path.join(WT, "docs", "state", "c910", "modules", "grid_co2_rate_hours", "grid_co2_rate.json")),
         "ERCOT alone": (["ERCOT"], os.path.join(WT, "runs", "c910", "gch_out", "ercot", "grid_co2_rate.json")),
         "ERCOT and CAISO, the hours both hold": (["ERCOT", "CAISO"], os.path.join(WT, "runs", "c910", "gch_out", "two", "grid_co2_rate.json"))}

lo, hi = f"{YEAR}-01-01T00:00:00Z", f"{YEAR + 1}-01-01T00:00:00Z"
rate = {"CAISO": {}, "ERCOT": {}}            # intensity_demand: {grid: {UTC hour: kg per MWh}}
generated = {"CAISO": {}, "ERCOT": {}}       # intensity_generation, for the clock's direction only
rows_read = 0
with open(os.path.join(IN, "carbon_intensity_hourly.csv"), encoding="utf-8", newline="") as f:
    reader = csv.reader(line for line in f if not line.startswith("#"))
    head = next(reader)
    ie, iv, it, ix = head.index("entity"), head.index("variable"), head.index("ts_utc"), head.index("value")
    for r in reader:
        rows_read += 1
        g = ENTITY.get(r[ie])
        if g is None or r[ix] == "" or not (lo <= r[it] < hi):
            continue
        if r[iv] == "intensity_demand":
            rate[g][r[it]] = float(r[ix])
        elif r[iv] == "intensity_generation":
            generated[g][r[it]] = float(r[ix])
print(f"read {rows_read:,} rows of carbon_intensity_hourly.csv; {YEAR} on the UTC clock:",
      ", ".join(f"{g} {len(v):,} hours with intensity_demand" for g, v in rate.items()))


def local_hour(ts, grid):
    t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(hours=OFFSET[grid])
    return t.hour


def by_hour(series, grid, hours):
    """{hour of the day: (count, sum)} over the UTC hours given."""
    out = {k: [0, 0.0] for k in range(24)}
    for ts in hours:
        k = local_hour(ts, grid)
        out[k][0] += 1
        out[k][1] += series[ts]
    return out


period = (dt.date(YEAR + 1, 1, 1) - dt.date(YEAR, 1, 1)).days * 24
days = period // 24
bad = 0


def beside(label, mine, card, places):
    global bad
    same = card is not None and round(float(mine), places) == round(float(card), places)
    bad += not same
    print(f"    {label:38s} hand {mine:>12}   card {card!s:>12}   {'same' if same else 'DIFFERENT'}")


for title, (grids, path) in CARDS.items():
    with open(path, encoding="utf-8") as f:
        card = json.load(f)
    n = card["numbers"]
    hours = None
    for g in grids:
        hours = set(rate[g]) if hours is None else hours & set(rate[g])
    hours = sorted(hours)
    print(f"\n{title}: {len(hours):,} of the period's {period:,} hours ({len(hours) / period * 100:.1f}%)")
    print("  the card's first sentence:", card["subtitle"])
    beside("hours counted", len(hours), n.get("hours"), 0)
    beside("hours of the period", period, n.get("hours_period"), 0)
    for g in grids:
        k = g.lower()
        cells = by_hour(rate[g], g, hours)
        means = {h: round(round(s, 4) / c, 4) for h, (c, s) in cells.items() if c}      # the sum as the file holds it, to four decimals
        ranked = {h: m for h, m in means.items() if cells[h][0] >= FLOOR * days}
        cleanest = min(ranked, key=lambda h: (ranked[h], h))
        dirtiest = max(ranked, key=lambda h: (ranked[h], -h))
        print(f"  {g}, local standard time UTC{OFFSET[g]}: {len(ranked)} of 24 hours of the day held on at least 95 percent of {days} days "
              f"(fewest days in an hour of the day: {min(c for c, _ in cells.values())})")
        beside(f"{g} mean of every hour counted", f"{sum(rate[g][ts] for ts in hours) / len(hours):.4f}", n.get(f"{k}_kg_mwh"), 3)
        for h in range(24):
            beside(f"{g} {h:02d}:00 ({cells[h][0]} days)", f"{means[h]:.4f}", n.get(f"{k}_h{h:02d}_kg_mwh"), 4)
        beside(f"{g} hours of the day ranked", len(ranked), n.get(f"{k}_hours_of_day_ranked"), 0)
        beside(f"{g} cleanest hour", cleanest, n.get(f"{k}_cleanest_hour"), 0)
        beside(f"{g} cleanest kg per MWh", f"{ranked[cleanest]:.4f}", n.get(f"{k}_cleanest_kg_mwh"), 4)
        beside(f"{g} dirtiest hour", dirtiest, n.get(f"{k}_dirtiest_hour"), 0)
        beside(f"{g} dirtiest kg per MWh", f"{ranked[dirtiest]:.4f}", n.get(f"{k}_dirtiest_kg_mwh"), 4)
        beside(f"{g} kg apart", f"{ranked[dirtiest] - ranked[cleanest]:.4f}", n.get(f"{k}_cleanest_dirtiest_kg_apart"), 4)
        # to the one decimal the card prints, read in the card's own sentence
        for what, v in (("cleanest", ranked[cleanest]), ("dirtiest", ranked[dirtiest]), ("apart", ranked[dirtiest] - ranked[cleanest])):
            shown = f"{v:,.1f} kg"
            ok = shown in card["subtitle"]
            bad += not ok
            print(f"    {g} {what} as the card prints it: {shown:>10}   {'in the first sentence' if ok else 'NOT in the first sentence'}")
        for what, h in (("cleanest", cleanest), ("dirtiest", dirtiest)):
            ok = f"{h:02d}:00" in card["subtitle"]
            bad += not ok
            print(f"    {g} {what} hour as the card prints it: {h:02d}:00   {'in the first sentence' if ok else 'NOT in the first sentence'}")

print("\nOn no card. Which way the clock runs: the 24 means of intensity_generation (CO2 generated over net generation), every hour held in "
      f"{YEAR}, on the same local standard clock")
for g in ("CAISO", "ERCOT"):
    cells = by_hour(generated[g], g, sorted(generated[g]))
    means = {h: s / c for h, (c, s) in cells.items() if c}
    print(f"  {g} ({len(generated[g]):,} hours): lowest at {min(means, key=means.get):02d}:00, highest at {max(means, key=means.get):02d}:00")
    print("   ", " ".join(f"{h:02d}:{means[h]:.0f}" for h in sorted(means)))
print("\nOn no card. Month by month (local standard months): the hour of the day with the lowest and the highest mean intensity_demand, and the mean at 12:00")
for g in ("CAISO", "ERCOT"):
    months = {}
    for ts, v in rate[g].items():
        t = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(hours=OFFSET[g])
        c = months.setdefault(t.strftime("%Y-%m"), {}).setdefault(t.hour, [0, 0.0])
        c[0] += 1
        c[1] += v
    for m in sorted(months):
        means = {h: s / c for h, (c, s) in months[m].items()}
        a, b = min(means, key=means.get), max(means, key=means.get)
        noon = f"{means[12]:.1f}" if 12 in means else "not held"
        print(f"  {g} {m}: lowest {a:02d}:00 {means[a]:.1f}, highest {b:02d}:00 {means[b]:.1f}, at 12:00 {noon} "
              f"({sum(c for c, _ in months[m].values())} hours)")
print(f"\nfigures that differ: {bad}")
sys.exit(1 if bad else 0)
