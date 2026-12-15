"""Chain 906, Part C: the how-to docs/private_data.md brought to the large-load run and to the meter run's first run
on the real table. Exact replacements; each old text must occur once."""
import sys

PATH = "docs/private_data.md"
EDITS = [
    ("The third is for the meter run only: ERCOT's hub prices by 15-minute interval.",
     "The third is for the meter run and the large-load run: ERCOT's hub prices by 15-minute interval."),
    ("What this step tells the other side: that your machine asked for a named public table.",
     "The large-load run reads four more, each public and each for Texas: the grid's average carbon rate by hour, "
     "AVERT's marginal rate, Berkeley Lab's months from request to operation for the grid's projects, and ERCOT's "
     "large load status reports:\n\n"
     "```\n"
     "python -m erw.private pull carbon_intensity_hourly --start 2026-01-01\n"
     "python -m erw.private pull epa_avert_marginal_co2_hourly\n"
     "python -m erw.private pull interconnection_durations_summary\n"
     "python -m erw.private pull ercot_large_load_status\n"
     "```\n\n"
     "Name the first day of your load's intervals with `--start` for the first; copy the other three whole.\n\n"
     "What this step tells the other side: that your machine asked for a named public table."),
    ("python -m erw.private meter --label home\n```",
     "python -m erw.private meter --label home\n"
     "python -m erw.private large --label site1\n```"),
    ("and an interval the price table does not hold whole is counted and left out.\n",
     "and an interval the price table does not hold whole is counted and left out. `large` takes a large load's own "
     "intervals (a meter file typed with `--kind meter --state TX`) and its contract (a terms file under the same "
     "label, with `contract_price` and `contract_share`). In each interval it sets the energy at ERCOT's hub price "
     "beside the same energy on the contract, by the terms in force at the interval's start. It gives the CO2 of the "
     "same energy at the grid's average rate of the hour and at AVERT's marginal rate, and beside them what the public "
     "record holds of the wait to connect in Texas, which is not a load's own wait.\n"),
    ("- A large load that turns off or moves its energy in answer to the price. The load run is a flat load's, and Texas only.",
     "- A large load that turns off or moves its energy in answer to the price. The load run is a flat load's, and Texas only; the large-load run prices the shape its own intervals hold and models no other."),
    ("- **The meter run on the real price table.** It has been made on a fixture only: the laptop that wrote it could not read `ercot_all_hub_prices_history`. Interval prices outside Texas are not under a public license.",
     "- **A real meter or contract.** The meter run and the large-load run have been made on the real public tables on 14 December 2026 (chain 906), with the example meter and contract only, so their answers said they were made up. Interval prices, both carbon rates and the waits outside Texas are not under a public license together."),
]
text = open(PATH, encoding="utf-8").read()
bad = 0
for old, new in EDITS:
    n = text.count(old)
    if n != 1:
        print(f"{n} of {old[:70]!r}")
        bad += 1
        continue
    text = text.replace(old, new)
print("dashes:", text.count(chr(0x2014)), text.count(chr(0x2013)))
if bad:
    sys.exit(1)
open(PATH, "w", encoding="utf-8", newline="").write(text)
print("written")
