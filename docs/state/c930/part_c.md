# Part C: what the window's writer did that the tool's does not, as changes on `wip/c930-thesis` (chain 930)

Each item: what was seen (the try and the words), the change under `warehouse/thesis/`, its test. No model call; every
test runs with no key. Kept current as the tries go.

| # | Seen | Change | Test |
|---|---|---|---|
| C1 | Queue try 1: "Source: CAISO, ERCOT and SPP, via ERW table iso_queue_snapshot_summary" under requests withdrawn from CAISO's queue (entity `iso_queue:caiso`) | `run.py` `series_line`: a publisher named by any part of the entity after the table's prefix is the one named | `tests/test_session22200_agent_writer.py` |
