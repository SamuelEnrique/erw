# Running a ready niche when the key returns (chain 906, Part D)

Written by `runs/c906/run_commands.py`; nothing here has been run. Each line is chain 905's run script
(`runs/c905/run_local.sh`: the tables read in place from the data machine's checkout, the corrected copies of
`runs/c875/tables` until row 58 of window 2's landing file lands, a cap of USD 1.00 a run) with the niche and
geography of the niche's ready list, and chain 905's events store where one exists.

Before the first line: the chain that runs them writes its own spend ledger and cap, and puts its own spend script
in place of `runs/c905/spend.py` in a copy of the run script (chain 905's cap of USD 20 is its own). `SESSION`
is that chain's session number for the run.

## 01_lng_exports

```bash
bash runs/c905/run_local.sh "US LNG export terminals" "United States" SESSION --events-from runs/c905/events/events_us-lng-export-terminals-united-states.json
```

Events store: `runs/c905/events/events_us-lng-export-terminals-united-states.json` (its block for today: `01_lng_exports/events_offered.txt`).

## 02_queue_withdrawals

```bash
bash runs/c905/run_local.sh "Projects that leave the interconnection queue" "United States" SESSION
```

No events store: the run's research finds the year's events itself (paid calls).

## 03_ev_fast_charging

```bash
bash runs/c905/run_local.sh "Public EV fast charging in the US" "United States" SESSION
```

No events store: the run's research finds the year's events itself (paid calls).

## 04_rng_transport

```bash
bash runs/c905/run_local.sh "Renewable natural gas for transport (D3 RINs)" "United States" SESSION
```

No events store: the run's research finds the year's events itself (paid calls).

## 05_geothermal_power

```bash
bash runs/c905/run_local.sh "Geothermal power in the US" "United States" SESSION
```

No events store: the run's research finds the year's events itself (paid calls).

## 06_generator_time_to_connect

```bash
bash runs/c905/run_local.sh "Time to connect new power plants to the grid" "United States" SESSION --events-from runs/c905/events/events_time-to-connect-new-power-plants-to-the-grid-united-states.json
```

Events store: `runs/c905/events/events_time-to-connect-new-power-plants-to-the-grid-united-states.json` (its block for today: `06_generator_time_to_connect/events_offered.txt`).

## 07_curtailment_surplus

```bash
bash runs/c905/run_local.sh "Curtailed wind and solar power and where the surplus goes" "California, United States" SESSION --events-from runs/c905/events/events_curtailed-wind-and-solar-power-and-where-the-surplus-goes-california-u.json
```

Events store: `runs/c905/events/events_curtailed-wind-and-solar-power-and-where-the-surplus-goes-california-u.json` (its block for today: `07_curtailment_surplus/events_offered.txt`).

## 08_wood_pellets

```bash
bash runs/c905/run_local.sh "US wood pellet production for export" "United States" SESSION
```

No events store: the run's research finds the year's events itself (paid calls).

## 09_uranium_fuel

```bash
bash runs/c905/run_local.sh "Uranium and enrichment for US reactors" "United States" SESSION
```

No events store: the run's research finds the year's events itself (paid calls).
