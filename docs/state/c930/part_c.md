# Part C: what the window's writer did that the tool's does not, as changes on `wip/c930-thesis` (chain 930)

Each item: what was seen (the try and the words), the change under `warehouse/thesis/`, its test. No model call; every
test runs with no key. Kept current as the tries go.

| # | Seen | Change | Test |
|---|---|---|---|
| C1 | Queue try 1: "Source: CAISO, ERCOT and SPP, via ERW table iso_queue_snapshot_summary" under requests withdrawn from CAISO's queue (entity `iso_queue:caiso`) | `run.py` `series_line`: a publisher named by any part of the entity after the table's prefix is the one named | `tests/test_session22200_agent_writer.py` |
| C7 | LNG tries 9 and 10 (both readers), curtailment 1 and 2, storage 2 and 3: investors and lenders "not disclosed" where the event's pages name them. The LNG store held Caturus's page of 10 June 2026 naming Commonwealth LNG's twenty banks; `events.register` dropped it as a source because it does not repeat the amount, so the tool's writer never saw them | `events.py`: `payer_passage` (the line of a page or passage that names who pays), `money_event`; `register` keeps a page that names who pays even without the amount, reads that passage first, and carries it with the event; `notes_block` prints it after the event's line ("Who pays, in its page's words: ...") | `tests/test_session22200_agent_writer.py`, `WhoPays`; the three events test files (101 pass) |
