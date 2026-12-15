# Part D: the niches that fit, ready for their writer (chain 906, 2026-12-15)

Written by `runs/c906/ready_series.py` with no model call, on the tables of the data machine read in place and the corrected copies of `runs/c875/tables` (as chain 905's runs read them). For each niche the fit check passes: the series a run offers its writer, in its order and word for word, and each chart a run can draw, read again and compared with chain 905's build (`docs/state/c905/ready/`).

| # | Niche | Drawable | Charts ready | Series offered | Own series | Events store | Folder |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | US LNG export terminals | 3 | 3 | 80 | 3 | yes | `01_lng_exports/` |
| 2 | Projects that leave the interconnection queue | 3 | 3 | 82 | 5 | no | `02_queue_withdrawals/` |
| 3 | Public EV fast charging in the US | 3 | 3 | 81 | 3 | no | `03_ev_fast_charging/` |
| 4 | Renewable natural gas for transport (D3 RINs) | 2 | 2 | 82 | 2 | no | `04_rng_transport/` |
| 5 | Geothermal power in the US | 2 | 2 | 80 | 2 | no | `05_geothermal_power/` |
| 6 | Time to connect new power plants to the grid | 2 | 2 | 81 | 2 | yes | `06_generator_time_to_connect/` |
| 7 | Curtailed wind and solar power and where the surplus goes | 2 | 2 | 80 | 3 | yes | `07_curtailment_surplus/` |
| 8 | US wood pellet production for export | 2 | 2 | 80 | 3 | no | `08_wood_pellets/` |
| 9 | Uranium and enrichment for US reactors | 2 | 2 | 80 | 4 | no | `09_uranium_fuel/` |

Refused by the fit check today (5): Merchant battery storage in ERCOT; Datacenter time to power; Gas plants beside data centers; Large-load waits for power, where they are measured; Nuclear restarts and uprates. Their refusals are in chain 905's build.

The offered series are the run's own code (`warehouse/thesis/run.py`, execute_market, characters 127019 to 130949 of its source), run here with the small call for the series' words replaced by the run's answer when that call fails.

Checked apart by `runs/c906/check_offered.py` (its output beside it, `runs/c906/check_offered*.out`): for each niche, `execute_market` itself is called with a stand-in for the model that refuses the small call and stops the run at its first research call, capturing its text; nothing is sent. The series list the run gives must be the list in `series_offered.txt`, line for line.

Each chart's own Python file (`chart_N.py`: the table alone, no ERW code) is run on its table by `runs/c906/repro_charts.py` (output `runs/c906/repro_charts.out`) and must give its `chart_N.csv` byte for byte; a chart read from an outside API needs that API's key and is not run.

What a run still needs when the key returns: its writer (the two structure calls and the checks that call the model), the small call for the series' words (it may add series after the niche's own), and its research. 3 of the niches have an events store from chain 905; the rest have none, and building one is paid calls too.

The command that runs each niche, written out and not run: `run_commands.md` (by `runs/c906/run_commands.py`). The events block a run would give its writer today, for the niches with a store: `NN_key/events_offered.txt` (by `runs/c906/ready_events.py`).
