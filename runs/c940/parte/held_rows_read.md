# Part E: the held commission rows, read by eye (chain 940, session 26017)

`runs/c940/parte/read_held.py` ran the SEC table's reader over the commission documents the ERW holds on the data
machine (`warehouse/raw/large_load_statements/W3/text/`): 92 rows (`held_rows.csv`). Each row of a utility of 300 MW
or more in Pennsylvania and California was read in its sentence. Kept (`new_facts.csv`): six, all Pennsylvania.

Not kept, and why:

- PPL Electric, 1875751: 7.5 GW is PPL Electric's current summer peak, not load asking (a reader fault: "summer peak
  is" was not a peak to it; mended in round 12).
- PPL Electric, 1882402: 25 GW and 80 GW are a consultant's national forecast the comments quote ("According to
  McKinsey analysis"), not PPL's load.
- FirstEnergy Pennsylvania, 1882403: 65, 480 and 1,500 MW are another utility's agreement (Dayton, in Ohio) quoted
  as an example; 100 MW and 20,100 are a typical data center's size and an address's characters; 1,000 MW is the
  size an application may scale to, as an example.
- PPL Electric, 1884166: 2,500 MW is a threshold other parties proposed.
- PG&E, 604598933: 25,241 MW is the California Energy Commission's total, not PG&E's load.
- The Texas rows (project 58481) and the rest of Pennsylvania's: thresholds ("equal to or exceeds 75 MW", "at or
  over 50 MW", "no less than 200 MW"), study fees and sizes in proposed rules; none is a utility's load.
- California's other rows (584972803): a party's brief, its sizes are examples of requests above a capacity.
